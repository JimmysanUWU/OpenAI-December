"""Round 98: AC sec C4 (comparison, W disks, flats, convexity in log radii). numpy only."""
import numpy as np
rng = np.random.default_rng(98)
ok = True
def rep(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info)

# 1. int_0^alpha q = inf_r (alpha r + E(X - r)_+), q the decreasing quantile (discrete uniform laws)
err = 0
for _ in range(300):
    n = rng.integers(2, 40); X = rng.normal(size=n) * rng.uniform(0.1, 3)
    q = np.sort(X)[::-1]
    for alpha in rng.uniform(0.01, 1, 5):
        # left side: integral of the step quantile over [0, alpha]
        k = int(np.floor(alpha * n)); lhs = q[:k].sum() / n + (alpha - k / n) * (q[k] if k < n else 0)
        rs = np.concatenate([X, [X.min() - 1, X.max() + 1]])
        rhs = min(alpha * r + np.mean(np.maximum(X - r, 0)) for r in rs)   # convex piecewise linear: min at a data point
        err = max(err, abs(lhs - rhs))
rep("1 top-fraction integral = inf_r (alpha r + F(r))", err < 1e-12, f"max err {err:.1e}")

# 2. majorization: partial sums of q0 <= those of qbar, equal total => ||q0|| <= ||qbar|| <= avg ||q_z||
bad = 0
for _ in range(500):
    n, m = 30, rng.integers(2, 8)
    qz = [np.sort(rng.normal(size=n) * rng.uniform(.2, 3) + rng.normal())[::-1] for _ in range(m)]
    qbar = np.mean(qz, axis=0)
    # random doubly stochastic P (mixture of permutations) applied to qbar gives a law majorized by qbar
    w = rng.dirichlet(np.ones(5)); P = sum(wi * np.eye(n)[rng.permutation(n)] for wi in w)
    q0 = np.sort(P @ qbar)[::-1]
    ps0, psb = np.cumsum(q0), np.cumsum(qbar)
    assert np.all(ps0 <= psb + 1e-9) and abs(ps0[-1] - psb[-1]) < 1e-9
    bad += not (q0 @ q0 <= q0 @ qbar + 1e-9 and np.linalg.norm(q0) <= np.mean([np.linalg.norm(x) for x in qz]) + 1e-9)
rep("2a ||q0||^2 <= <q0,qbar> and ||q0|| <= boundary average", bad == 0, f"violations {bad}")
q0 = -5 * np.ones(30); qbar = np.zeros(30)
rep("2b control: without equality at alpha = 1 the norm bound fails",
    np.all(np.cumsum(q0) <= np.cumsum(qbar)) and np.linalg.norm(q0) > np.linalg.norm(qbar))

# 3. Kiselman: inf_r of a psh function of (z, w) depending on Re w only is subharmonic
th = np.linspace(0, 2 * np.pi, 400, endpoint=False); rs = np.linspace(-30, 30, 6001)
def G(z, g, h, c):   # inf_r log(|g|^2 + e^{2r}|h|^2) - c r, exact
    A, Bv = abs(g(z))**2, abs(h(z))**2
    return np.min(np.log(A + np.exp(2 * rs) * Bv) - c * rs)
bad = 0
for _ in range(60):
    a = rng.normal(size=3) + 1j*rng.normal(size=3); b = rng.normal(size=3) + 1j*rng.normal(size=3)
    g = lambda z: a[0] + a[1]*z + a[2]*z*z; h = lambda z: b[0] + b[1]*z + b[2]*z*z
    c = rng.uniform(0.2, 1.8); z0 = complex(*rng.normal(size=2) * .3)
    mean = np.mean([G(z0 + .5*np.exp(1j*t), g, h, c) for t in th])
    bad += mean < G(z0, g, h, c) - 1e-3
rep("3a Kiselman minimum principle instance", bad == 0, f"violations {bad}")
# control: subharmonic in z for each r but not jointly psh: r^2 + 2 r s(z), s harmonic -> inf = -s^2
s = lambda z: (z * z).real
val = lambda z: np.min(rs**2 + 2 * rs * s(z))
mean = np.mean([val(.5*np.exp(1j*t) + .2) for t in th])
rep("3b control: separately subharmonic only, the infimum fails sub-mean", mean < val(.2) - 1e-3, f"{mean:.4f} < {val(.2):.4f}")

# 4. Exterior holes for W disks: geometry and the logarithmic barrier
okg = True
for eps in [0.1, 0.03, 0.01, 0.003]:
    N = int(np.floor(2 * np.pi / (1.5 * eps)))           # spacing 2pi/N in [eps, 2eps]
    sp = 2 * np.pi / N; okg &= eps <= sp <= 2 * eps
    cen = (1 + eps) * np.exp(1j * sp * np.arange(N))
    okg &= np.min(abs(cen - np.roll(cen, 1))) > 2 * eps / 10           # disjoint holes
    okg &= np.min(abs(cen)) - eps / 10 > 1                               # outside the closed unit disk
    pts = np.exp(1j * rng.uniform(0, 2 * np.pi, 2000))
    okg &= np.max(np.min(abs(pts[:, None] - cen[None, :]), axis=1)) <= 2 * eps   # a hole within 2 eps
rep("4a holes disjoint, outside the disk, one within 2 eps of every boundary point", okg)
R0 = 0.5
bnd = [np.log(2 * eps / (eps / 10)) / np.log(R0 / (eps / 10)) for eps in [1e-2, 1e-4, 1e-8, 1e-16]]
rep("4b escape bound log 20 / log(10 R0/eps) = O(1/|log eps|) -> 0", bnd[-1] < 0.1 and all(np.diff(bnd) < 0),
    " ".join(f"{x:.3f}" for x in bnd))
ctrl = [np.log(2 * eps / eps**2) / np.log(R0 / eps**2) for eps in [1e-2, 1e-4, 1e-8, 1e-16]]
rep("4c control: holes of radius eps^2 give escape bound -> 1/2, not 0", abs(ctrl[-1] - 0.5) < 0.03,
    " ".join(f"{x:.3f}" for x in ctrl))
# 4d escape probability formula log(r0/a)/log(b/a) by Brownian Monte Carlo
a_, b_, r0 = 0.1, 2.0, 0.4; M = 4000
z = np.full(M, r0 + 0j); alive = np.ones(M, bool); out = np.zeros(M, bool); dt = 2e-4
while alive.any():
    z[alive] += np.sqrt(dt) * (rng.normal(size=alive.sum()) + 1j * rng.normal(size=alive.sum()))
    hitb = alive & (abs(z) >= b_); hita = alive & (abs(z) <= a_)
    out |= hitb; alive &= ~(hitb | hita)
p_mc, p_th = out.mean(), np.log(r0 / a_) / np.log(b_ / a_)
rep("4d annulus escape probability (Monte Carlo)", abs(p_mc - p_th) < 0.03, f"{p_mc:.3f} vs {p_th:.3f}")

# 5. Flats and parallel sets
e = np.array([1.0, 0.0]); x = rng.normal(size=2)
t = 1e6; bus = (np.linalg.norm(x - t*e)**2 - t*t) / (2*t)
rep("5a Euclidean Busemann limit = -<x,e>; opposite sum 0", abs(bus + x @ e) < 1e-5 and
    abs((np.linalg.norm(x - t*e) - t) + (np.linalg.norm(x + t*e) - t)) < 1e-5)
# tripod tree (CAT(0)): rays 1, 2 form the line; a point at height s on ray 3 has opposite Busemann sum 2s
def tripod_d(p, q):   # points (ray, dist)
    return abs(p[1] - q[1]) if p[0] == q[0] or p[1] == 0 or q[1] == 0 else p[1] + q[1]
T = 1e6; sums = [(tripod_d((3, s), (1, T)) - T) + (tripod_d((3, s), (2, T)) - T) for s in [0, .5, 2]]
rep("5b tree: opposite Busemann sum vanishes exactly on the line", sums == [0, 1.0, 4.0], str(sums))

# 6. Rescaling the disks multiplies the graph entry (exponent -l on disk j -> exponent m on disk i) by rho_i^m rho_j^l
def taylor_coeffs(f, c, r, K):  # coefficients of f in (z - c) via FFT on a circle
    N = 256; w = r * np.exp(2j*np.pi*np.arange(N)/N); F = np.fft.fft(f(c + w)) / N
    return F[:K] / r**np.arange(K)
ci, cj = 0.0, 1.2; bad = 0
for l in (1, 2, 3):
    for _ in range(5):
        ri, rj = rng.uniform(.8, 1.2) * np.exp(1j*rng.uniform(0, 6)), rng.uniform(.8, 1.2)*np.exp(1j*rng.uniform(0, 6))
        # old entries: coefficient of (z-ci)^m in (z-cj)^(-l); new: coefficient of wi~^m in (wj~)^(-l), wi = ri wi~, wj = rj wj~
        old = taylor_coeffs(lambda z: (z - cj)**(-l), ci, .3, 6)
        new = taylor_coeffs(lambda z: ((z - cj) / rj)**(-l), ci, .3, 6) * ri**np.arange(6)
        bad += not np.allclose(new, old * ri**np.arange(6) * rj**l, rtol=1e-8, atol=1e-12)
rep("6a graph entry scales by rho_i^m rho_j^l", bad == 0)
# 6b subharmonic in complex log radius and independent of its argument => convex in log|rho|
# rows of a rectangular rescaled graph: log volume = 1/2 log det(M M*), a sum of |minors|^2 with different exponents
M_ = rng.normal(size=(2, 5)) + 1j*rng.normal(size=(2, 5)); ex = np.array([0, 2]); ey = np.array([-1, 0, 1, 3, 4])
fam = lambda rho: 0.5*np.log(np.linalg.det((M_ * np.outer(rho**ex, rho**ey)) @ (M_ * np.outer(rho**ex, rho**ey)).conj().T).real)
vals = [fam(np.exp(x)) for x in np.linspace(-1, 1, 9)]
rep("6b row log volume of a rescaled graph is convex in log radius, phase-free", np.all(np.diff(vals, 2) >= -1e-9) and np.max(np.diff(vals, 2)) > 1e-3 and
    abs(fam(np.exp(.3 + 1.1j)) - fam(np.exp(.3))) < 1e-9)
print("ALL PASS" if ok else "SOME FAIL")
