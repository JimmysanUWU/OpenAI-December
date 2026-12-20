"""Round 163: Sha §21.5 (Definition 21.11, the mean flag by averaging over scales) in a non-flat CAT(0) cone.

Model: the Euclidean cone over a circle of length 3*pi (CAT(0) since the length is >= 2*pi), as in round 126.
Checks:
 1. Busemann convexity used for "convexity of distance at the root of a common tree":
    d(m(x,y), m(x',y')) <= (d(x,x') + d(y,y'))/2 for geodesic midpoints; control: on the unit sphere it fails.
 2. barycenters (minimizers of a weighted mean squared distance) are unique (many starts agree), satisfy the
    variance inequality sum w_i d(z,p_i)^2 >= sum w_i d(b,p_i)^2 + d(z,b)^2, and lie in a convex sector containing
    the points.
 3. barycenters of matched point lists satisfy d(b(P), b(Q)) <= sum w_i d(p_i, q_i) (the bound passed to the means).
 4. homogeneity bookkeeping: with |lambda_s| <= s R and d(lambda_s, lambda_t) <= (t - s) R the rescaled flags satisfy
    d(lambda_s/s, lambda_t/t) <= 2 R (1 - s/t), in the cone with lambda_s a random R-Lipschitz curve from the apex.
 5. translation invariance of the grid means: on the m-th grid (m^2 points spaced 1/m in log s) the average of a
    bounded uniformly continuous function of log s and of its translate by a fixed a differ by O(1/m).
 6. the bad-scale weight: the proportion with u_s > 21 is at most (average of u_s)/21 <= 2/21 < 1/10.
"""
import math, random
import numpy as np
from scipy.optimize import minimize
random.seed(163); rng = np.random.default_rng(163)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)
LEN = 3*math.pi
def cang(a, b):
    d = (a - b) % LEN; return min(d, LEN - d)
def dist(p, q):
    (r1, a1), (r2, a2) = p, q
    th = cang(a1, a2)
    if th >= math.pi: return r1 + r2
    return math.sqrt(max(r1*r1 + r2*r2 - 2*r1*r2*math.cos(th), 0))
def geod(p, q, t):
    (r1, a1), (r2, a2) = p, q
    th = cang(a1, a2)
    if r1 == 0 or r2 == 0 or th >= math.pi:
        D = r1 + r2; s = t*D
        return (r1 - s, a1) if s <= r1 else (s - r1, a2)
    sgn = 1 if (a2 - a1) % LEN <= LEN/2 else -1
    P = np.array([r1, 0.0]); Q = np.array([r2*math.cos(th), r2*math.sin(th)])
    X = (1 - t)*P + t*Q
    return (float(np.hypot(*X)), (a1 + sgn*math.atan2(X[1], X[0])) % LEN)
def rpt(R=3): return (rng.uniform(0, R), rng.uniform(0, LEN))
ok1 = True; ctrl = 0
for _ in range(20000):
    x, y, x2, y2 = rpt(), rpt(), rpt(), rpt()
    ok1 &= dist(geod(x, y, .5), geod(x2, y2, .5)) <= (dist(x, x2) + dist(y, y2))/2 + 1e-9
# control on the unit sphere
def sph():
    v = rng.normal(size=3); return v/np.linalg.norm(v)
def sd(u, v): return math.acos(max(-1, min(1, float(u @ v))))
def smid(u, v):
    m = u + v; return m/np.linalg.norm(m)
for _ in range(20000):
    x, y, x2, y2 = sph(), sph(), sph(), sph()
    if sd(x, y) < 3 and sd(x2, y2) < 3:
        ctrl += sd(smid(x, y), smid(x2, y2)) > (sd(x, x2) + sd(y, y2))/2 + 1e-9
report("Busemann convexity of midpoints in the 3pi cone (20000 quadruples)", ok1)
report("control: midpoints on the sphere violate it (%d times)" % ctrl, ctrl > 0)

def bary(P, w, starts=8):
    f = lambda z: sum(wi*dist((abs(z[0]), z[1] % LEN), p)**2 for wi, p in zip(w, P))
    best = []
    for _ in range(starts):
        z0 = [rng.uniform(0, 3), rng.uniform(0, LEN)]
        res = minimize(f, z0, method="Nelder-Mead", options=dict(xatol=1e-10, fatol=1e-12, maxiter=4000))
        best.append(((abs(res.x[0]), res.x[1] % LEN), res.fun))
    return best, f
ok2 = True; spread = 0
for _ in range(25):
    k = random.randint(2, 6); P = [rpt() for _ in range(k)]; w = rng.dirichlet(np.ones(k))
    cands, f = bary(P, w)
    bval = min(v for _, v in cands); b = min(cands, key=lambda z: z[1])[0]
    # uniqueness: every start within tolerance of the optimum value is close to b
    for z, v in cands:
        if v < bval + 1e-9: spread = max(spread, dist(z, b))
    for _ in range(50):
        z = rpt(4)
        ok2 &= f(z) >= bval + dist(z, b)**2 - 1e-6
    # convex sector: points with angles in [a0, a0 + pi/2]
    a0 = rng.uniform(0, LEN); Ps = [(rng.uniform(0.2, 3), (a0 + rng.uniform(0, math.pi/2)) % LEN) for _ in range(k)]
    cs, fs = bary(Ps, w); bs = min(cs, key=lambda z: z[1])[0]
    ok2 &= ((bs[1] - a0) % LEN) <= math.pi/2 + 1e-4 or bs[0] < 1e-6
ok2 &= spread < 1e-3
report("barycenters unique (spread %.1e), variance inequality, stay in convex sectors" % spread, ok2)

ok3 = True
for _ in range(25):
    k = random.randint(2, 5); P = [rpt() for _ in range(k)]
    Q = [geod(p, rpt(), rng.uniform(0, 0.4)) for p in P]; w = rng.dirichlet(np.ones(k))
    bp = min(bary(P, w)[0], key=lambda z: z[1])[0]; bq = min(bary(Q, w)[0], key=lambda z: z[1])[0]
    ok3 &= dist(bp, bq) <= sum(wi*dist(p, q) for wi, p, q in zip(w, P, Q)) + 1e-4
report("barycenters contract matched lists: d(b(P), b(Q)) <= sum w_i d(p_i, q_i)", ok3)

ok4 = True
for _ in range(300):
    R = rng.uniform(0.5, 2)
    # R-Lipschitz curve from the apex: lam_s at radius s*R*rho(s), angle varying
    ts = np.sort(rng.uniform(0.01, 1, 40)); lam = []; cur = (0.0, rng.uniform(0, LEN)); prev = 0.0
    for t in ts:
        step = (t - prev)*R
        tgt = (rng.uniform(0, t*R), rng.uniform(0, LEN))
        dd = dist(cur, tgt)
        cur = geod(cur, tgt, min(1, step/dd)) if dd > 0 else cur
        lam.append(cur); prev = t
    for i in range(len(ts)):
        for j in range(i, len(ts)):
            s, t = ts[i], ts[j]
            Zs = (lam[i][0]/s, lam[i][1]); Zt = (lam[j][0]/t, lam[j][1])
            ok4 &= lam[i][0] <= s*R + 1e-9 and dist(Zs, Zt) <= 2*R*(1 - s/t) + 1e-9
report("homogeneity bound d(Z_s, Z_t) <= 2R(1 - s/t) for R-Lipschitz flags from the apex", ok4)

ok5 = True; errs = []
for m in (10, 40, 160):
    g = np.arange(m*m)/m
    e = 0
    for _ in range(50):
        c = rng.normal(size=5); a = rng.uniform(-2, 2)
        h = lambda x: np.tanh(np.sum([c[i]*np.sin((i + 1)*0.3*x) for i in range(5)], axis=0))
        e = max(e, abs(h(g).mean() - h(g + a).mean()))
    errs.append(e)
ok5 = errs[0] > errs[1] > errs[2] and errs[2] < 0.05
report("translation invariance of grid means: errors %s at m = 10, 40, 160" % ", ".join("%.4f" % e for e in errs), ok5)

ok6 = True
for _ in range(2000):
    u = rng.exponential(rng.uniform(0.2, 2), 500)
    ok6 &= np.mean(u > 21) <= u.mean()/21 + 1e-12
ok6 &= 2/21 < 1/10
report("bad-scale weight <= average/21 <= 2/21 < 1/10", ok6)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
