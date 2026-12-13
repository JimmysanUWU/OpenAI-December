"""Exact checks of the size bookkeeping behind the fixed line test (cor:fixedline),
the mean order bound (prop:P34mean) and the period orbit bound (thm:period-orbit).
Sizes follow (L3): size L(V,F;G) = 2R dim V - wt(V) + 2 eta h(F) + 2(1-eta) h(G)."""
import random, itertools
from fractions import Fraction as Fr

ok = True
def check(name, cond, extra=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (("  " + extra) if extra else ""))

def size(R, dim, wt, eta, hF, hG):
    return 2*R*dim - wt + 2*eta*hF + 2*(1-eta)*hG

rng = random.Random(3)
bad = {"P34": 0, "wire": 0, "chain": 0, "thr1": 0, "orbit": 0, "thr2": 0, "YleX": 0}
for trial in range(20000):
    a = rng.randint(1, 6); q = rng.randint(1, 8); R = rng.randint(10, 10**6)
    eta0 = Fr(rng.randint(1, 99), 100)
    etas = [eta0 + (1-eta0)*Fr(rng.randint(0, 100), 100) for _ in range(q+1)]
    # weights of Q: each weight in [-a, a]; Hodge symmetry: 2 h(G') = wt(Q)
    wts = [rng.randint(-a, a) for _ in range(q)]; wtQ = sum(wts); hG = Fr(wtQ, 2)
    hF = rng.randint(0, 60)
    # P34source
    s0 = size(R, q, wtQ, etas[0], hF, hG)
    if s0 != 2*R*q + etas[0]*(2*hF - wtQ): bad["P34"] += 1
    # receiving single wire: weight -a, active index 0, dormant index a
    for i in range(1, q+1):
        if size(R, 1, -a, etas[i], 0, a) != 2*R + (3-2*etas[i])*a: bad["wire"] += 1
    # chain: s0 <= sum_i (2R+(3-2 eta_i)a) <= 2Rq+(3-2eta0)aq  ==>  2hF/q <= (3-eta0)a/eta0
    upper = sum(2*R + (3-2*etas[i])*a for i in range(1, q+1))
    if upper > 2*R*q + (3-2*eta0)*a*q: bad["chain"] += 1
    if s0 <= upper and not (Fr(2*hF, q) <= (3-eta0)*a/eta0): bad["chain"] += 1
    # threshold of the fixed line test (Q = U, q = dim U): any n with 2n > (3-eta0) a q/eta0 violates
    n = int((3-eta0)*a*q/(2*eta0)) + 1
    if size(R, q, a*q, etas[0], n, Fr(a*q, 2)) <= 2*R*q + (3-2*eta0)*a*q:
        bad["thr1"] += 1   # worst case wt(Q)=aq, all receiving eta_i = eta0
    # orbit-bound route: Y pure weight a, dormant -a, active line index n, on Q of dim q
    n2 = int(3*a*q/eta0) + 1
    for eta in (eta0, etas[0], Fr(1)):
        sY = size(R, q, a*q, eta, n2, -a*q)
        if sY != 2*R*q - a*q + 2*eta*n2 - 2*(1-eta)*a*q: bad["orbit"] += 1
        if sY < 2*R*q - 3*a*q + 2*eta0*n2: bad["orbit"] += 1
        if not sY > (2*R + 3*a)*q: bad["thr2"] += 1
    # Y <= X_U in size when X has weights <= a and dormant indices >= -a (same eta, same active flag)
    hGX = Fr(rng.randint(-a*q, a*q), 1)
    if size(R, q, a*q, etas[0], n2, -a*q) > size(R, q, wtQ, etas[0], n2, max(hGX, Fr(-a*q))): bad["YleX"] += 1
for k, v in bad.items():
    check(f"exact bookkeeping [{k}] over 20000 random parameter sets", v == 0, f"failures {v}")

# tightness: just below the thresholds the contradiction disappears (worst case)
a, q, R = 3, 4, 1000; eta0 = Fr(1, 7)
nlow = (3-eta0)*a*q/(2*eta0)
check("fixed line threshold is exact: n = (3-eta0)aq/(2 eta0) gives equality, no contradiction",
      size(R, q, a*q, eta0, nlow, Fr(a*q, 2)) == 2*R*q + (3-2*eta0)*a*q)
n2 = 3*a*q/eta0
check("orbit-bound threshold is exact: n = 3aq/eta0 gives equality with the upper bound",
      2*R*q - 3*a*q + 2*eta0*n2 == (2*R+3*a)*q)
check("the orbit-bound route needs a larger n than the mean order route (3/eta0 > (3-eta0)/(2 eta0))",
      all(3/e > (3-e)/(2*e) for e in [Fr(i, 100) for i in range(1, 101)]))

# joint kernel of q integral rows on (Z/2^j)^q has order 2^{sum min(j, v_l)} (one real copy)
def smith_2adic_vals(Mx):
    # 2-adic valuations of elementary divisors via gcd of minors (small matrices)
    from math import gcd
    n = len(Mx)
    def det(m):
        if len(m) == 1: return m[0][0]
        return sum((-1)**c*m[0][c]*det([row[:c]+row[c+1:] for row in m[1:]]) for c in range(len(m)))
    def v2(x):
        if x == 0: return 99
        v = 0
        while x % 2 == 0: x //= 2; v += 1
        return v
    d = [1]
    for k in range(1, n+1):
        g = 0
        for rows in itertools.combinations(range(n), k):
            for cols in itertools.combinations(range(n), k):
                g = gcd(g, det([[Mx[r][c] for c in cols] for r in rows]))
        d.append(g)
    return [v2(d[k]) - v2(d[k-1]) if d[k] else 99 for k in range(1, n+1)]
badk = 0
for trial in range(150):
    qq = rng.choice([2, 3])
    Mx = [[rng.choice([0, 1, 2, 4, -2, 3, 8]) for _ in range(qq)] for _ in range(qq)]
    vals = smith_2adic_vals(Mx)
    for j in (1, 2, 3):
        mod = 2**j
        cnt = sum(1 for x in itertools.product(range(mod), repeat=qq)
                  if all(sum(Mx[r][c]*x[c] for c in range(qq)) % mod == 0 for r in range(qq)))
        if cnt != 2**sum(min(j, v) for v in vals): badk += 1
check("kernel order on j digits = 2^(sum min(j, v_l)) (brute force, 150 matrices, j=1..3)", badk == 0, f"failures {badk}")

# descent step: polynomials of degree <= d vanishing on a torus G are the annihilator of the
# span of monomial vectors at points g^{-T}; check dimensions for the CM torus and the split torus
from math import comb
def rank(rows):
    rows = [list(r) for r in rows]; r = 0; ncol = len(rows[0])
    for c in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] != 0), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                f = rows[i][c]/rows[r][c]
                rows[i] = [x - f*y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r
def monos(d, nv=4):
    return [e for e in itertools.product(range(d+1), repeat=nv) if sum(e) <= d]
for name, param in (("CM torus a+bi", lambda s, t: [[s, -t], [t, s]]), ("split torus", lambda s, t: [[s, 0], [0, t]])):
    for d in (1, 2, 3):
        pts = []
        for _ in range(3*comb(d+4, 4)):
            s, t = Fr(rng.randint(1, 9), rng.randint(1, 9)), Fr(rng.randint(1, 9), rng.randint(1, 9))
            g = param(s, t); det = g[0][0]*g[1][1]-g[0][1]*g[1][0]
            if det == 0: continue
            git = [[g[1][1]/det, -g[1][0]/det], [-g[0][1]/det, g[0][0]/det]]  # inverse transpose
            x = [git[0][0], git[0][1], git[1][0], git[1][1]]
            pts.append([x[0]**e[0]*x[1]**e[1]*x[2]**e[2]*x[3]**e[3] for e in monos(d)])
        rk = rank(pts)
        check(f"{name}, degree <= {d}: span of orbit vectors has dim C(d+2,2) (annihilator = ideal of G)",
              rk == comb(d+2, 2), f"rank {rk}, expected {comb(d+2, 2)}, ambient {comb(d+4, 4)}")

# packet mass and transport depth (eq:M1 and the choice of packets)
def gl_order(n, m):  # |GL_n(Z/2^m)| = 2^{(m-1)n^2} |GL_n(F_2)|
    o = 1
    for i in range(n): o *= (2**n - 2**i)
    return 2**((m-1)*n*n)*o
check("|GL_n(Z/2^m)| < 2^{m n^2} for n<=6, m<=8 (orbit of a marking)",
      all(gl_order(n, m) < 2**(m*n*n) for n in range(1, 7) for m in range(1, 9)))
import math
for (eps, r0, alpha, deg) in ((0.01, 4, 0.5, 10), (0.001, 10, 0.2, 100)):
    assert eps*r0*r0 < alpha
    good = True
    for k in (10**60, 10**200, 10**600):
        m = int(eps*math.log2(k)); delta = 2.0**(-m*r0*r0)/deg
        lhs = 1 + 5 + math.log(k)          # bounded height 5
        good &= math.log(lhs) - math.log(delta) <= alpha*math.log(k)
    check(f"(1+h+log k) <= delta k^alpha once k is large (eps r0^2={eps*r0*r0:g} < alpha={alpha})", good)
for R, eps in ((3, 0.1), (10, 0.01)):
    good = True
    # the slack eps*log2(k)*(1-2R/(eps N)) grows linearly, so rounding is absorbed for large k
    for L2 in (10**5, 10**7):               # log2 k
        digits = 2*R*L2; N = int(2*R/eps)+1; m = int(eps*L2)
        good &= math.ceil(digits/N) <= m
    check(f"> 2R/eps subbands each have <= m digits for large k (R={R}, eps={eps}, r=log k)", good)
print("INFO with N = floor(2R/eps)+1 the rounding needs log2 k of order 10^4 at R=3, eps=0.1 (asymptotic only, as stated)")
for alpha in (0.1, 0.5, 0.9, 0.99):
    lo = max(0.7, (1+alpha)/2)
    check(f"beta window (max(7/10,(1+a)/2), 1) nonempty at alpha={alpha}", lo < 1)
print("ALL PASS" if ok else "SOME FAIL")
