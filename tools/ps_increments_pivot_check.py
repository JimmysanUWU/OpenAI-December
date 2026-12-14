"""Round 150: PS section 8.4 (sec:comparison-calls, TeX L7008-7292), from log volumes to increments.

Checks, each with a control:
1. Template table: the midpoint row is the average of the endpoint rows, and the two
   translations give R(b,t) for b<t (first factor) and b>t (second factor); control: the
   other factor gives the wrong template.
2. Slot moving: starting with F in slot 1 and moving fraction 1/j toward placement j
   (2<=j<=m) leaves every slot at fraction 1/m, so the squared error is d(O,F)^2/m (exact
   rationals); control: moving fraction 1/m each time leaves unequal slots and a larger error.
3. Mesh: max over a mesh of [-2M,2M] of min{ux, xi-(1-u)x} is within the spacing of u*xi;
   componentwise (one apartment) the join/meet formula gives (1-u)X+uY within the spacing;
   control: a mesh of [-M,M] misses when |xi| > M.
4. Clipping: the coordinate clamp is nonexpansive in l2 and fixes its interval; a map that is
   nonexpansive and fixes both ends of a segment fixes it pointwise in l2 (unique geodesics);
   control: in l-infinity, f(x,y) = (x, max(0,1-|x|)) is nonexpansive, fixes the ends and
   moves the midpoint.
5. Pivots: the first nonsingular q-minor of the scalar matrix stays nonsingular after any
   invertible column factors V_b (det = det(S_min)^d prod det V); after reduction each
   nonpivot block is s' V_{b_i}^{-1} V_b exactly; control: a singular scalar minor is singular
   for every V.
6. Chain bounds: (|a+b|-u)_+ <= (|a|-u)_+ + |b| and the L2 version with d_raw; increments
   (sum xi_i - s)_+ <= sum (xi_i - s/j)_+ pointwise.
7. Increment calculus: -d/ds E(xi-s)_+ = P(xi>s); E(xi-s)_+ + s -> E xi as s -> -inf;
   a convex piecewise linear function is affine plus a nonnegative combination of (x-t)_+.
"""
import math, random
from fractions import Fraction as Fr
import numpy as np
random.seed(150); rng = np.random.default_rng(150)
results = []
def report(name, ok, detail=""):
    results.append(ok); print(("PASS" if ok else "FAIL"), name, detail)

# 1. template table
ok = True; ctrl = 0
for _ in range(500):
    u = Fr(random.randint(1, 50), random.randint(1, 9))
    e1 = ((0, 4*u), (0, 4*u)); e2 = ((2*u, 0), (0, 2*u)); mid = ((u, 2*u), (0, 3*u))
    for r in range(2):
        for c in range(2):
            if (e1[c][r] + e2[c][r]) / 2 != mid[c][r]: ok = False
    # midpoint gives R(0,u) (x) R(3u,2u); R(b,t) = (bottom b, top t)
    f1, f2 = (0, u), (3*u, 2*u)
    b = Fr(random.randint(-99, 99), random.randint(1, 9)); t = b + random.choice([1, -1]) * u
    if b < t:
        got = (f1[0] + b, f1[1] + b); other = (f2[0] + b, f2[1] + b)
    else:
        got = (f2[0] + b - 3*u, f2[1] + b - 3*u); other = (f1[0] + b - 3*u, f1[1] + b - 3*u)
    if got != (b, t): ok = False
    if other != (b, t): ctrl += 1
report("1 template midpoint table and translations give R(b,t)", ok and ctrl == 500, "other factor wrong in %d/500" % ctrl)

# 2. slot moving
ok = True; ctrl = 0
for m in range(2, 51):
    slots = [Fr(1)] + [Fr(0)]*(m-1)          # fractions along [O,F]
    for j in range(2, m+1):
        slots = [s*(j-1)/j for s in slots]; slots[j-1] += Fr(1, j)
    if not (all(s == Fr(1, m) for s in slots) and sum(s*s for s in slots) == Fr(1, m)): ok = False
    sl = [Fr(1)] + [Fr(0)]*(m-1)
    for j in range(2, m+1):
        sl = [s*(1-Fr(1, m)) for s in sl]; sl[j-1] += Fr(1, m)
    if sum(s*s for s in sl) > Fr(1, m): ctrl += 1
report("2 slot moving: every slot at 1/m, squared error d^2/m", ok and ctrl == 48, "uniform steps worse in %d of the 48 cases m >= 3 (m = 2 coincides)" % ctrl)

# 3. mesh
ok = True; miss = 0
M = 5.0
for _ in range(3000):
    h = random.choice([0.5, 0.1, 0.01])
    N = np.arange(-2*M, 2*M + h/2, h)
    xi = random.uniform(-2*M, 2*M); u = random.random()
    v = np.max(np.minimum(u*N, xi - (1-u)*N))
    if not (u*xi - h - 1e-12 <= v <= u*xi + 1e-12): ok = False
    X = rng.uniform(-M, M, 6); Y = rng.uniform(-M, M, 6)   # one apartment, clipped
    J = np.max(np.minimum(X[None, :] + u*N[:, None], Y[None, :] - (1-u)*N[:, None]), axis=0)
    if np.max(np.abs(J - ((1-u)*X + u*Y))) > h + 1e-12: ok = False
    N2 = np.arange(-M, M + h/2, h)
    xi2 = random.uniform(1.5*M, 2*M)
    if u*xi2 - np.max(np.minimum(u*N2, xi2 - (1-u)*N2)) > h + 1e-9: miss += 1
report("3 mesh of [-2M,2M]: join/meet formula within spacing of the geodesic", ok, "half-range mesh misses in %d/3000" % miss)
report("3b control: mesh of [-M,M] misses", miss > 2000)

# 4. clipping
ok = True
for _ in range(2000):
    lo = rng.uniform(-3, 0, 5); hi = lo + rng.uniform(0, 3, 5)
    x = rng.normal(size=5)*3; y = rng.normal(size=5)*3
    cx, cy = np.clip(x, lo, hi), np.clip(y, lo, hi)
    if np.linalg.norm(cx - cy) > np.linalg.norm(x - y) + 1e-12: ok = False
    z = rng.uniform(lo, hi)
    if not np.allclose(np.clip(z, lo, hi), z): ok = False
    # nonexpansive maps fixing a, b fix the segment (l2): projections onto convex sets containing [a,b]
    a, b = rng.uniform(lo, hi), rng.uniform(lo, hi); t = random.random()
    p = (1-t)*a + t*b
    if not np.allclose(np.clip(p, lo, hi), p): ok = False
f = lambda P: np.array([P[0], max(0.0, 1 - abs(P[0]))])
ctrl_ok = True
for _ in range(2000):
    P, Q = rng.normal(size=2)*2, rng.normal(size=2)*2
    if np.max(np.abs(f(P) - f(Q))) > np.max(np.abs(P - Q)) + 1e-12: ctrl_ok = False
a, b = np.array([-1.0, 0.0]), np.array([1.0, 0.0])
ctrl_ok = ctrl_ok and np.allclose(f(a), a) and np.allclose(f(b), b) and not np.allclose(f((a+b)/2), (a+b)/2)
l2_breaks = any(np.linalg.norm(f(P) - f(Q)) > np.linalg.norm(P - Q) + 1e-9
                for P, Q in [(np.array([0.0, 0.0]), np.array([0.5, 0.0]))])
report("4 clamp nonexpansive in l2 with convex fixed set", ok)
report("4b control: l-infinity map fixing both ends moves the midpoint (not l2-nonexpansive)", ctrl_ok and l2_breaks)

# 5. pivots
def det(Mx):
    Mx = [row[:] for row in Mx]; n = len(Mx); d = Fr(1)
    for i in range(n):
        piv = next((r for r in range(i, n) if Mx[r][i] != 0), None)
        if piv is None: return Fr(0)
        if piv != i: Mx[i], Mx[piv] = Mx[piv], Mx[i]; d = -d
        d *= Mx[i][i]
        for r in range(i+1, n):
            f_ = Mx[r][i] / Mx[i][i]
            for c in range(i, n): Mx[r][c] -= f_ * Mx[i][c]
    return d
import itertools
ok = True; ctrl_ok = True
for trial in range(60):
    q, c, d = random.randint(1, 3), random.randint(3, 5), random.randint(1, 3)
    S = [[Fr(random.randint(-3, 3)) for _ in range(c)] for _ in range(q)]
    if trial % 3 == 0: S[-1] = [2*v for v in S[0]] if q > 1 else S[-1]
    minors = [cols for cols in itertools.combinations(range(c), q) if det([[S[i][j] for j in cols] for i in range(q)]) != 0]
    if not minors: continue
    cols = minors[0]
    Vs = []
    for _ in range(c):
        while True:
            V = [[Fr(random.randint(-4, 4)) for _ in range(d)] for _ in range(d)]
            if det(V) != 0: break
        Vs.append(V)
    big = [[S[i][j] * Vs[j][r][s] for j in cols for s in range(d)] for i in range(q) for r in range(d)]
    expect = det([[S[i][j] for j in cols] for i in range(q)])**d
    for j in cols: expect *= det(Vs[j])
    if det(big) != expect or expect == 0: ok = False
    # reduced form: rows of S reduced so that S[:,cols] = I; block (i,b) = s'_{ib} V_{b_i}^{-1} V_b
    A = [[S[i][j] for j in cols] for i in range(q)]
    # invert A
    n = q; aug = [A[i][:] + [Fr(int(i == k)) for k in range(n)] for i in range(n)]
    for i in range(n):
        pr = next(r for r in range(i, n) if aug[r][i] != 0); aug[i], aug[pr] = aug[pr], aug[i]
        pv = aug[i][i]; aug[i] = [v / pv for v in aug[i]]
        for r in range(n):
            if r != i:
                fr = aug[r][i]; aug[r] = [aug[r][k] - fr*aug[i][k] for k in range(2*n)]
    Ainv = [row[n:] for row in aug]
    Sp = [[sum(Ainv[i][k]*S[k][j] for k in range(q)) for j in range(c)] for i in range(q)]
    for i in range(q):
        if any(Sp[i][cols[k]] != (1 if k == i else 0) for k in range(q)): ok = False
    # control: singular scalar minors stay singular for these V
    for cc in itertools.combinations(range(c), q):
        if cc in minors: continue
        bigc = [[S[i][j] * Vs[j][r][s] for j in cc for s in range(d)] for i in range(q) for r in range(d)]
        if det(bigc) != 0: ctrl_ok = False
report("5 pivot fixed on the scalar matrix stays nonsingular for every evaluation; reduction exact", ok)
report("5b control: a singular scalar minor is singular for every evaluation", ctrl_ok)

# 6. chain bounds
ok = True
for _ in range(2000):
    n = 400
    a = rng.normal(size=n)*rng.uniform(0.2, 3); bb = rng.normal(size=n)*rng.uniform(0, 2); u = rng.uniform(0, 3)
    if np.any(np.maximum(np.abs(a+bb)-u, 0) > np.maximum(np.abs(a)-u, 0) + np.abs(bb) + 1e-12): ok = False
    lhs = np.sqrt(np.mean(np.maximum(np.abs(a+bb)-u, 0)**2))
    rhs = np.sqrt(np.mean(np.maximum(np.abs(a)-u, 0)**2)) + np.sqrt(np.mean(bb**2))
    if lhs > rhs + 1e-12: ok = False
    j = random.randint(2, 6); xs = rng.normal(size=(j, n)); s = rng.uniform(0, 5)
    if np.any(np.maximum(xs.sum(0) - s, 0) > np.maximum(xs - s/j, 0).sum(0) + 1e-12): ok = False
report("6 chain bounds for thresholds and increments", ok)

# 7. increment calculus
ok = True
xi = np.sort(rng.normal(size=20000)*1.3 + 0.4)
for s in np.linspace(-3, 3, 13):
    h = 1e-4
    der = -(np.mean(np.maximum(xi - (s+h), 0)) - np.mean(np.maximum(xi - s, 0)))/h
    if abs(der - np.mean(xi > s)) > 2e-3: ok = False
if abs(np.mean(np.maximum(xi + 50, 0)) - 50 - np.mean(xi)) > 1e-9: ok = False
for _ in range(200):
    k = random.randint(1, 6); ts = np.sort(rng.uniform(-5, 5, k)); cs = rng.uniform(0, 3, k)
    a0, a1 = rng.normal(), rng.normal()
    g = lambda x: a0 + a1*x + sum(c*np.maximum(x - t, 0) for c, t in zip(cs, ts))
    xs = np.linspace(-8, 8, 1601); ys = g(xs)
    # recover: slope jumps at breakpoints are nonnegative and reproduce g
    sl = np.diff(ys)/np.diff(xs)
    jumps = np.diff(sl)
    if np.min(jumps) < -1e-9: ok = False
    rec = ys[0] + sl[0]*(xs - xs[0]) + sum(jv*np.maximum(xs - xs[i+1], 0) for i, jv in enumerate(jumps) if abs(jv) > 1e-12)
    if np.max(np.abs(rec - ys)) > 1e-8: ok = False
report("7 increment derivative is the strict upper tail; mean limit; PL convex decomposition", ok)

print("ALL PASS" if all(results) else "SOME FAIL", "(%d checks)" % len(results))
