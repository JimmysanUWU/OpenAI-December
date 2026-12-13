"""Checks for Vojta section 8 (rational points and logarithmic Jacobians).
Self-written; standard library only; reads nothing from the release.
Run: python3 -I tools/vojta_switch_check.py"""
import cmath, math, random
from fractions import Fraction as F
R = random.Random(8)
ok = True
def rep(name, cond):
    global ok
    ok &= bool(cond); print(f"{name}: {'True' if cond else 'FALSE'}")

def pmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] += x*y
    return r
def peval(a, x):
    s = 0
    for c in reversed(a): s = s*x + c
    return s
def pder(a): return [i*a[i] for i in range(1, len(a))]
def vp(x, p):
    x = F(x)
    if x == 0: return math.inf
    v, n, d = 0, x.numerator, x.denominator
    while n % p == 0: n //= p; v += 1
    while d % p == 0: d //= p; v -= 1
    return v

# 1. lem:sw-root at infinity: max |P^{(j+1)}/P^{(j)}(u)| >= (1/2)/|u-beta|
good = True; worst = math.inf
for _ in range(20000):
    m = R.randint(1, 7)
    roots = [complex(R.gauss(0, 3), R.gauss(0, 3)) for _ in range(m)]
    P = [1]
    for r in roots: P = pmul(P, [-r, 1])
    sc = complex(R.gauss(0, 1), R.gauss(0, 1)); P = [c*sc for c in P]   # one common scalar keeps the roots
    beta = roots[0]; u = beta + cmath.rect(10**R.uniform(-4, 1), R.uniform(0, 6.3))
    ders = [P]
    for _ in range(m): ders.append(pder(ders[-1]))
    vals = [peval(d, u) for d in ders]
    if any(abs(v) < 1e-300 for v in vals): continue
    B = max(abs(vals[j+1]/vals[j]) for j in range(m))
    worst = min(worst, B*abs(u-beta)); good &= B*abs(u-beta) >= 0.5
rep(f"sw-root at infinity: min B|u-beta| = {worst:.3f} >= 1/2 (ln 2 expected)", good)

# 2. lem:sw-root at p: max |P^{(j+1)}/P^{(j)}(u)|_p >= c_{m,p}/|u-beta|_p, c = min |j!|_p^{1/j}
good = True; tight = 0
for _ in range(20000):
    p = R.choice([2, 3, 5, 7]); m = R.randint(1, 8)
    roots = [F(R.randint(-50, 50), R.choice([1, 1, 2, 3, 5])) for _ in range(m)]
    P = [F(1)]
    for r in roots: P = pmul(P, [-r, 1])
    beta = roots[0]; u = beta + F(p**R.randint(0, 6))*R.choice([1, -1, 2, 3, 4])
    ders = [P]
    for _ in range(m): ders.append(pder(ders[-1]))
    vals = [peval(d, u) for d in ders]
    if any(v == 0 for v in vals): continue
    logB = max(-vp(vals[j+1]/vals[j], p) for j in range(m))         # log_p of the max norm
    logc = min(-vp(math.factorial(j), p)/j for j in range(1, m+1))  # log_p c_{m,p}
    good &= logB >= logc + vp(u-beta, p) - 1e-12
    tight += abs(logB - (logc + vp(u-beta, p))) < 1e-12
rep(f"sw-root at finite p (2,3,5,7), {tight} cases with equality", good)

# 3. eq:rat-radius at infinity: |c_i| R^i <= 2^(2d-1) |P'(f)| R, alpha nearest among 0 and roots of P'
good = True; ratio = 0
import itertools
def roots_of(poly):  # Durand-Kerner
    n = len(poly)-1; a = [c/poly[-1] for c in poly]
    z = [complex(0.4, 0.9)**k for k in range(n)]
    for _ in range(500):
        z = [zi - peval(a, zi)/math.prod((zi-zj) for j, zj in enumerate(z) if j != i) for i, zi in enumerate(z)]
    return z
for _ in range(3000):
    d = R.randint(2, 6)
    rts = [complex(R.gauss(0, 2), R.gauss(0, 2)) for _ in range(d)]
    P = [1]
    for r in rts: P = pmul(P, [-r, 1])
    f = rts[0]
    cand = [0j] + (roots_of(pder(P)) if d > 1 else [])
    alpha = min(cand, key=lambda c: abs(f-c)); Rr = abs(f-alpha)
    # coefficients of P(alpha+T)
    c = [0j]*(d+1)
    for i, a in enumerate(P):
        for k in range(i+1): c[k] += a*math.comb(i, k)*alpha**(i-k)
    lhs = max(abs(c[i])*Rr**i for i in range(d+1)); rhs = abs(peval(pder(P), f))*Rr
    ratio = max(ratio, lhs/rhs/2**(2*d-1)); good &= lhs <= 2**(2*d-1)*rhs*(1+1e-9) and 0 < Rr <= abs(f)+1e-12
rep(f"rat-radius at infinity: worst ratio to the bound {ratio:.3f} <= 1", good)

# 4. affine chart interpolation identities, exact over Q
good = True
for _ in range(3000):
    A, D, X1 = F(R.randint(-30, 30)), F(R.randint(1, 30)), F(R.randint(-40, 40), R.randint(1, 9))
    L0 = D - A + A*X1; M0 = A + (D-A)*X1
    if L0 == 0: continue
    h = F(1, 10**6)
    X1h = X1 + h; dY = ((A+(D-A)*X1h)/(D-A+A*X1h) - M0/L0)/h
    exact = D*(D-2*A)/L0**2
    good &= abs(dY-exact) <= abs(exact)*F(1, 1000) + F(1, 10**4) and M0+L0 == D*(1+X1) and M0-L0 == (D-2*A)*(X1-1)
    good &= (A == 0) <= (M0/L0 == X1)
rep("affine chart: dY1/dX1 = D(D-2A)/L0^2, M0+L0 = D(1+X1), M0-L0 = (D-2A)(X1-1)", good)
lam0 = lambda t: F(4*t, (1+t)**2); lam1 = lambda t: F(t*t, (2-t)**2)
big = 10**12
rep("lambda_0: 0,1 at t=0,1 and -> 0 at infinity; lambda_1: 0,1 and -> 1",
    lam0(0) == 0 and lam0(1) == 1 and lam0(big) < F(1, 10**11) and lam1(0) == 0 and lam1(1) == 1 and abs(lam1(big)-1) < F(1, 10**11))

# 5. Arnold's relation as an identity of 2-forms in (dU, dalpha, dbeta)
good = True
for _ in range(1000):
    U, a, b = [F(R.randint(-99, 99), R.randint(1, 9)) for _ in range(3)]
    s, t = U-a, U-b
    if s == 0 or t == 0 or s == t: continue
    ds, dt, dts = (1, -1, 0), (1, 0, -1), (0, 1, -1)   # coefficients on dU, da, db
    wedge = lambda x, y: (x[0]*y[1]-x[1]*y[0], x[0]*y[2]-x[2]*y[0], x[1]*y[2]-x[2]*y[1])
    lhs = [c/(s*t) for c in wedge(ds, dt)]
    w1 = tuple(ds[i]/s - dt[i]/t for i in range(3)); w2 = tuple(c/(t-s) for c in dts)
    good &= lhs == list(wedge(w1, w2))
rep("Arnold relation dlog s ^ dlog t = (dlog s - dlog t) ^ dlog(t-s)", good)

# 6. Riemann-Hurwitz count for the Belyi step on random split examples: #E - 2 = deg R (#S - 2)
good = True
for _ in range(300):
    n = R.randint(2, 6)
    # R(U) = prod (U - r_i) with distinct integer roots; S = {0, infinity} + finite critical values
    rts = R.sample(range(-20, 20), n); P = [1]
    for r in rts: P = pmul(P, [-r, 1])
    crit = roots_of([F(c) for c in pder(P)]) if n > 1 else []
    cv = []
    for c in crit:
        v = peval(P, c)
        if all(abs(v-w) > 1e-6 for w in cv) and abs(v) > 1e-6: cv.append(v)
    Sset = [0] + cv                           # finite part of S, plus infinity
    pre = 1                                    # the single preimage of infinity
    for v in Sset:
        q = [complex(c) for c in P]; q[0] -= v
        r = roots_of(q); distinct = []
        for z in r:
            if all(abs(z-w) > 1e-4 for w in distinct): distinct.append(z)
        pre += len(distinct)
    good &= pre - 2 == n*(len(Sset)+1-2)
rep("Riemann-Hurwitz for polynomial Belyi steps: #E - 2 = deg R (#S - 2)", good)

print("ALL PASS" if ok else "SOME FAILED")
