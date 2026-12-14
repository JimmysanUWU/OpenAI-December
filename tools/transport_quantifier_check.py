"""Round 72: quantifiers in AC §F13 (prop:Fclassical and the choice of H) and
§§G9-G10b (horizontal Schwarz constant, exponential error tolerance, the band
for moving frames).

1 Schwarz constant: c_d = min ||[R,R*]||^2 / ||R||^4 over nonzero nilpotent R
  of size d is positive for each d (so C_d = (2 c_d)^{-1/2} depends only on the
  rank, as stated), equals 2 at d = 2, and tends to zero like d^{-3}: it is the
  weighted shift value 1/(1^T L^{-1} 1) for the Dirichlet path Laplacian L,
  which equals 12/(d(d^2-1)) (observed numerically; not used by the paper).
  So no bound uniform in the rank exists, and the paper claims none.
2 Exponential tolerance: an O(e^{-Ck}) gate error gives displacement
  O(e^{(C_1 - C)k}), which vanishes for C > C_1 and blows up for C < C_1;
  C is chosen from the grid range and the number of wires only.
3 Moving frames: shifts |s| log 2 <= L r move macroscopic labels by at most L,
  so a band of radius R > rho + L contains every shifted copy of the common band
  of radius rho for every k; a band of radius rho + L/2 fails at the extreme shift.
4 prop:Fclassical bookkeeping: with P the power of two nearest sqrt k,
  2 log P - log k is bounded; the reading identity
  {s} + (n + beta - f)/P = (S + beta - b)/P mod Z^2 holds exactly
  (S = a + n, P s + b = a + f mod N, P | N) and is unchanged by S -> S + N;
  the chain rule H(S|S_0) = H(S) - H(S_0) + H(S_0|S) on exact laws, and
  H(S) - H(S_0) = 2 log P for a uniform S read to P^2 times finer cells.
5 Choice of H: if C(H) is any finite increasing function, H(k) = max{H : C(H) <= k}
  tends to infinity and C(H(k))/k^2 <= 1/k, independently of the levels.
"""
import math
from fractions import Fraction
import numpy as np

rng = np.random.default_rng(72)
ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)

# ---------- 1 Schwarz constant ----------
def ratio(T):
    C = T @ T.conj().T - T.conj().T @ T
    return np.sum(np.abs(C)**2)/np.sum(np.abs(T)**2)**2
def shift_value(d):
    n = d - 1
    L = 2*np.eye(n) - np.eye(n, k=1) - np.eye(n, k=-1)
    one = np.ones(n)
    return 1/(one @ np.linalg.solve(L, one))
def minimize(d, restarts=12, iters=3000):
    best = np.inf
    iu = np.triu_indices(d, 1)
    m = len(iu[0])
    for _ in range(restarts):
        x = rng.normal(size=2*m)
        lr = 0.05
        def f(x):
            T = np.zeros((d, d), complex); T[iu] = x[:m] + 1j*x[m:]
            return ratio(T)
        fx = f(x)
        for _ in range(iters):
            g = np.zeros_like(x); h = 1e-6
            for i in range(len(x)):
                e = np.zeros_like(x); e[i] = h
                g[i] = (f(x + e) - f(x - e))/(2*h)
            xn = x - lr*g*np.linalg.norm(x)**2
            fn = f(xn)
            if fn < fx: x, fx = xn, fn; lr *= 1.1
            else: lr *= 0.5
            if lr < 1e-12: break
        best = min(best, fx)
    return best
c1 = True; rows = []
for d in range(2, 6):
    mn = minimize(d, restarts=6, iters=800)
    sv = shift_value(d)
    rows.append((d, round(float(mn), 4), round(float(sv), 4)))
    c1 &= mn > 0 and mn >= sv*(1 - 1e-3) and abs(mn - sv) < 2e-2*sv
c1 &= abs(shift_value(2) - 2) < 1e-12
big = [(d, float(shift_value(d))*d**3) for d in (10, 40, 160, 640)]
c1 &= all(abs(shift_value(d) - 12/(d*(d*d - 1))) < 1e-12 for d in range(2, 30))
c1 &= all(abs(v - 12) < 12*0.5 for _, v in big) and abs(big[-1][1] - 12) < 0.1
check(f"1 c_d > 0 for each rank, c_2 = 2, minimum = weighted shift value {rows}; c_d d^3 -> 12 {[(d, round(v, 3)) for d, v in big]}, equal to 12/(d(d^2-1)) for d < 30, so the constant depends on the rank only and cannot be uniform in it", c1)

# ---------- 2 exponential tolerance ----------
c2 = True
C1 = 3.7
for C in (C1 + 0.1, C1 + 1, 2*C1):
    vals = [math.exp((C1 - C)*k) for k in (10, 100, 1000)]
    c2 &= vals[-1] < 1e-40 and vals[0] > vals[1] > vals[2]
ctrl = math.exp((C1 - (C1 - 0.1))*1000) > 1e40
check("2 displacement e^((C1-C)k) vanishes iff C > C1 (control: C = C1 - 0.1 blows up)", c2 and ctrl)

# ---------- 3 band nesting for moving frames ----------
c3 = True; ctrl3 = False
for k in (1e2, 1e6, 1e20, 1e60):
    r = math.log(k)
    for Lc in (0.5, 2.0, 5.0):
        smax = int(Lc*r/math.log(2))
        rho = 3.0
        for s in (-smax, -smax//2, 0, smax//2, smax):
            shift = s*math.log(2)/r
            c3 &= abs(shift) <= Lc + 1e-12
            R = rho + Lc + 0.01
            c3 &= (-R + shift <= -rho) and (R + shift >= rho)   # preimage band contains the common band
            if s == smax and smax > 0:
                ctrl3 |= (rho + Lc/2) - abs(shift) < rho   # the smaller band misses part of the shifted common band
check("3 shifts |s| log 2 <= L r move bands by <= L; radius rho + L suffices for every k (control: rho + L/2 fails at the extreme shift)", c3 and ctrl3)

# ---------- 4 prop:Fclassical bookkeeping ----------
c4 = True
for k in (4, 10, 1e3, 1e9, 1e30):
    P = 2**round(math.log2(math.sqrt(k)))
    c4 &= abs(2*math.log(P) - math.log(k)) <= math.log(2) + 1e-12
for _ in range(3000):
    Pexp = int(rng.integers(0, 4)); P = 2**Pexp
    N = P*2**int(rng.integers(1, 5))
    M = 2**int(rng.integers(1, 4))
    b = (Fraction(N, 3), Fraction(0))
    s = tuple(Fraction(int(rng.integers(0, N//P*P*M)), P*M) for _ in range(2))
    val = tuple(P*s[i] + b[i] for i in range(2))
    a = tuple(int(math.floor(v)) % N for v in val)
    f = tuple(v - math.floor(v) for v in val)
    n = tuple(int(rng.integers(-20, 21)) for _ in range(2))
    beta = (Fraction(31, 100), Fraction(17, 100))
    S = tuple((a[i] + n[i]) % N for i in range(2))
    for shiftS in (0, N, -N):
        for i in range(2):
            lhs = (s[i] - math.floor(s[i])) + (n[i] + beta[i] - f[i])/P
            rhs = (S[i] + shiftS + beta[i] - b[i])/P
            dlt = lhs - rhs
            c4 &= dlt.denominator == 1
# chain rule on exact laws: S0 a function of S
pS = rng.dirichlet(np.ones(64))
S0 = np.arange(64)//4
def H(p): p = p[p > 0]; return -np.sum(p*np.log(p))
pS0 = np.array([pS[S0 == j].sum() for j in range(16)])
# H(S|S0) computed directly from conditional laws equals H(S) - H(S0) + H(S0|S) with H(S0|S) = 0
HS_given_S0 = sum(pS0[j]*H(pS[S0 == j]/pS0[j]) for j in range(16))
c4 &= abs(HS_given_S0 - (H(pS) - H(pS0))) < 1e-12
uni = np.ones(64)/64; c4 &= abs(H(uni) - H(np.ones(16)/16) - 2*math.log(2)) < 1e-12
check("4 2 log P = log k + O(1); reading identity {s} + (n+beta-f)/P = (S+beta-b)/P mod Z^2 exact on 3000 cases and stable under S -> S +- N; chain rule with H(S0|S) = 0", c4)

# ---------- 5 choice of H ----------
c5 = True
for Cfun in (lambda H: math.exp(H), lambda H: math.exp(math.exp(H)), lambda H: H**10):
    Hs = []
    for k in (1e2, 1e4, 1e8, 1e16, 1e32):
        H = 0
        while Cfun(H + 1) <= k: H += 1
        Hs.append(H)
        c5 &= Cfun(H)/k**2 <= 1/k
    c5 &= Hs[-1] > Hs[0] or Hs[-1] >= 3
check("5 H(k) = max{H : C(H) <= k} grows and gives C(H)/k^2 <= 1/k for fast-growing C(H)", c5)

print("ALL PASS" if ok else "SOME FAIL")
