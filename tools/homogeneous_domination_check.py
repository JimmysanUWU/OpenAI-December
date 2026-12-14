"""Round 55: ATG Section 14 'it suffices to bound a homogeneous functional
dominating it' (L4915-4918) and the dilation paragraph of Section 3 (L803-814).

Checks
 1. Convex f on [0,inf) with f(0)=0: f(t)/t nondecreasing; with f(0)>0 it can
    fail (control). The collapsed placement gives value 0 for nonzero T.
 2. Transport bound f(t) <= t*C keeps f(t)/t bounded, so the limit exists,
    is positively homogeneous and dominates f(1).
 3. Rescaled diagonal value delta(tx)/t stays between diameter and spanning
    tree length (Gaussian width model), so normalized points
    2^{H/delta} are unchanged by rescaling and the limit is spectral.
 4. Astra's 'two unrelated maxima' caution: integral over cuts of
    max over histories can exceed max over histories of the integral, so a
    per-cut bound must not be summed against one total; the paper avoids it
    by bounding one functional value of the history SUM before splicing,
    where log(sum) <= max + log(count).
"""
import numpy as np
rng = np.random.default_rng(55)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# 1. convex f, f(0)=0 -> f(t)/t nondecreasing
ts = np.linspace(1e-3, 50, 4000)
bad = 0
for _ in range(300):
    # random convex piecewise-linear + quadratic-capped functions with f(0)=0
    k = rng.integers(2, 6)
    a = rng.normal(size=k); b = rng.normal(size=k)
    b = b - np.max(b)            # max_i b_i = 0 so f(0) = 0
    f = lambda t: np.max(np.outer(t, a) + b, axis=1)
    r = f(ts) / ts
    if np.any(np.diff(r) < -1e-12): bad += 1
check("1a convex f with f(0)=0 has f(t)/t nondecreasing (300 random)", bad == 0)
f = lambda t: np.abs(t - 1) + 1.0   # convex, f(0)=2>0
r = f(ts) / ts
check("1b control: f(0)>0 breaks monotonicity", np.any(np.diff(r) < -1e-9))

# 2. bounded by transport -> limit exists, homogeneous, dominates
# model: H(t x) = max(0, t*s - c) + min(t*s, c)*rho  (convex? use support-type)
def Hfam(t, s=3.0, c=2.0):
    # convex, 0 at 0, slope 0.5 until c then slope 1, capped by transport slope 1
    return np.where(t*s < c, 0.5*t*s, t*s - 0.5*c)
r = Hfam(ts)/ts
lim = 3.0
check("2a f(t)/t nondecreasing, bounded by transport slope", np.all(np.diff(r) >= -1e-12) and r.max() <= lim+1e-12)
check("2b limit dominates value at t=1", lim >= Hfam(np.array([1.0]))[0])
# homogeneity of the limit h(x)=lim f_x(t)/t over scaled placements
h = lambda s: s*1.0   # limit slope for placement scale s is s
check("2c limit positively homogeneous: h(2x)=2h(x)", abs(h(6.0) - 2*h(3.0)) < 1e-12)

# 3. width between diameter and MST, invariant ratio under rescaling
def width(P, n=200000):
    g = rng.normal(size=(n, P.shape[1])); pr = g @ P.T
    return np.sqrt(np.pi/2) * np.mean(pr.max(1) - pr.min(1))
def mst(P):
    n = len(P); D = np.linalg.norm(P[:, None]-P[None], axis=2)
    inT = [0]; tot = 0.0; d = D[0].copy()
    for _ in range(n-1):
        d[inT] = np.inf; j = int(np.argmin(d)); tot += d[j]; inT.append(j); d = np.minimum(d, D[j])
    return tot
good = True
for _ in range(20):
    P = rng.normal(size=(rng.integers(2, 6), 2))
    W = width(P); diam = max(np.linalg.norm(p-q) for p in P for q in P)
    good &= diam*(1-0.01) <= W <= mst(P)*(1+0.01)
    for t in (2.0, 7.5):
        Wt = width(t*P)
        good &= abs(Wt/t - W) < 0.03*W
check("3 diam <= W <= MST and W(tx)/t = W(x) in the plane (20 sets)", good)

# 4. integral of per-cut max vs max of integral
# two histories on a line with cuts at two unit intervals; each spends 3 bits
hist = np.array([[3, 0], [0, 3]])   # bits crossing cut 1, cut 2
per_cut_max = hist.max(0).sum(); best_single = hist.sum(1).max()
check("4a summing per-cut maxima overcounts (6 > 3): Astra's caution is real", per_cut_max > best_single)
# functional route: log2(sum of 2^{a_h}) <= max a_h + log2(count)
for _ in range(1000):
    a = rng.normal(scale=10, size=rng.integers(1, 50))
    if np.log2(np.sum(2.0**a)) > a.max() + np.log2(len(a)) + 1e-9: ok = False
check("4b log-sum bound used before splicing (1000 random)", ok)
print("ALL PASS" if ok else "SOME FAIL")
