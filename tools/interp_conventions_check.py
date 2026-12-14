"""Round 97: AC sec C1-C2 (interpolation conventions, arrays, maximum principle).
Checks with controls; numpy only."""
import numpy as np
rng = np.random.default_rng(97)
ok = True
def rep(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info)

# 1. Annulus normalization: u = A + (C-A) log r / a on 1<=|z|<=e^a, energy 1/2 int |grad u|^2 = pi d^2/a
for a, d in [(0.5, 1.0), (2.0, 3.0), (7.0, 0.4)]:
    r = np.exp(np.linspace(0, a, 20001))
    du = d / (a * r)                     # |grad u| = |du/dr|
    E = 0.5 * np.trapezoid(du**2 * 2 * np.pi * r, r)
    rep(f"1a annulus energy a={a}", abs(E - np.pi * d**2 / a) < 1e-6 * E, f"{E:.6f} vs {np.pi*d*d/a:.6f}")
# 1b linear-in-log r minimizes among radial maps with same ends (perturbations raise energy)
a, d = 1.3, 2.0; t = np.linspace(0, a, 4001)
base = 0.5 * 2 * np.pi * np.trapezoid((d / a) ** 2 * np.ones_like(t), t)   # cylinder coords
worse = True
for k in range(1, 6):
    for eps in (0.05, -0.2):
        u = d * t / a + eps * np.sin(k * np.pi * t / a)
        e = 0.5 * 2 * np.pi * np.trapezoid(np.gradient(u, t) ** 2, t)
        worse &= e > base
rep("1b geodesic at constant log-speed minimizes", worse)

# 2. CAT(0) conventions in the hyperboloid model of H^2 (curvature -1), control on S^2
def hdist(x, y):
    b = x[0]*y[0] - x[1]*y[1] - x[2]*y[2]
    return np.arccosh(max(b, 1.0))
def hpt():
    v = rng.normal(size=2) * 1.5
    return np.array([np.sqrt(1 + v @ v), v[0], v[1]])
def sdist(x, y): return np.arccos(np.clip(x @ y, -1, 1))
def spt():
    v = rng.normal(size=3); return v / np.linalg.norm(v)
worst = 0; cnt = 0
for _ in range(4000):
    x, xp, y, yp = hpt(), hpt(), hpt(), hpt()
    m = 0.5*(hdist(xp,yp)**2 - hdist(x,yp)**2 - hdist(xp,y)**2 + hdist(x,y)**2)
    worst = max(worst, abs(m) / (hdist(x,xp)*hdist(y,yp)))
rep("2a mixed difference of 1/2 d^2 <= product of displacements (H^2)", worst <= 1 + 1e-9, f"max ratio {worst:.4f}")
worst = 0
for _ in range(4000):
    x, xp, y, yp = spt(), spt(), spt(), spt()
    m = 0.5*(sdist(xp,yp)**2 - sdist(x,yp)**2 - sdist(xp,y)**2 + sdist(x,y)**2)
    worst = max(worst, abs(m) / (sdist(x,xp)*sdist(y,yp)))
rep("2b control: fails on S^2 (positive curvature)", worst > 1, f"max ratio {worst:.3f}")

# 2c first variation: d/dt 1/2 d(g(t),y)^2 at 0+ = -<V, log_x y> in H^2
def hlog(x, y):
    b = x[0]*y[0] - x[1]*y[1] - x[2]*y[2]; dd = np.arccosh(max(b,1))
    if dd < 1e-6: return np.zeros(3)         # log_x x = 0 (avoid 0/0 near the point)
    w = y - b * x                       # tangent component (Minkowski)
    nw = np.sqrt(max(-(w[0]**2) + w[1]**2 + w[2]**2, 1e-300))
    return dd * w / nw
def hexp(x, v, t):
    nv = np.sqrt(-(v[0]**2) + v[1]**2 + v[2]**2)
    return np.cosh(t*nv) * x + np.sinh(t*nv) * v / nv
def mink(u, v): return -u[0]*v[0] + u[1]*v[1] + u[2]*v[2]
err = 0
for _ in range(300):
    x, y, z = hpt(), hpt(), hpt()
    V = hlog(x, z)
    h = 1e-6
    der = (0.5*hdist(hexp(x,V,h),y)**2 - 0.5*hdist(x,y)**2) / h
    err = max(err, abs(der + mink(V, hlog(x, y))) / (1 + abs(der)))
rep("2c first variation formula in H^2", err < 1e-4, f"rel err {err:.2e}")

# 2d variance inequality at the barycenter: E d(z,Y)^2 >= E d(b,Y)^2 + d(z,b)^2 (H^2); control S^2
def hbary(P):
    b = sum(P) / len(P); b = b / np.sqrt(b[0]**2 - b[1]**2 - b[2]**2)   # start off the data points
    for _ in range(3000):
        g = sum(hlog(b, p) for p in P) / len(P)
        if mink(g, g) < 1e-26: break
        b = hexp(b, g, 0.5)
        b = b / np.sqrt(b[0]**2 - b[1]**2 - b[2]**2)
    return b, np.sqrt(abs(mink(g, g)))
bad = 0; res = 0
for _ in range(40):
    P = [hpt() for _ in range(6)]; b, g = hbary(P); res = max(res, g)
    vb = np.mean([hdist(b,p)**2 for p in P])
    for _ in range(20):
        z = hpt(); vz = np.mean([hdist(z,p)**2 for p in P])
        bad += vz < vb + hdist(z,b)**2 - 1e-7
rep("2d variance inequality at barycenter (H^2)", bad == 0 and res < 1e-10, f"violations {bad}, residual gradient {res:.1e}")
# control on S^2: two antipodal-ish clusters, barycenter on the equator; the inequality fails
P = [np.array([np.cos(0.0), 0, np.sin(1.2)]), np.array([np.cos(0.0), 0, -np.sin(1.2)])]
P = [p/np.linalg.norm(p) for p in P]; b = np.array([1.0, 0, 0])
vb = np.mean([sdist(b,p)**2 for p in P])
z = np.array([np.cos(0.6), np.sin(0.6), 0.0])
vz = np.mean([sdist(z,p)**2 for p in P])
rep("2e control: variance inequality fails on S^2", vz < vb + sdist(z,b)**2, f"{vz:.4f} < {vb + sdist(z,b)**2:.4f}")

# 3. Interleaving and L2 distance for bounded points (relative laws in [-2R,2R])
viol = 0
for _ in range(2000):
    R = rng.uniform(0.2, 3)
    qa = np.sort(rng.uniform(-R, R, 500)); qc = np.sort(rng.uniform(-R, R, 500))
    X = qc - qa                                   # two-chain (comonotone) relative law
    d = np.sqrt(np.mean(X**2)); m = np.mean(np.abs(X))
    gp, gm = np.mean(np.maximum(X,0)), np.mean(np.maximum(-X,0))
    viol += not (m <= d + 1e-12 and d**2 <= 2*R*m + 1e-12 and abs(gp+gm-m) < 1e-12)
    viol += not (np.max(np.abs(X)) <= 2*R + 1e-12)
rep("3a E|X| <= d <= sqrt(2R E|X|), gaps sum to E|X|", viol == 0, f"violations {viol}")
# 3b control: without the bound the second inequality fails (heavy tail, small mean)
X = np.where(rng.uniform(size=10**6) < 1e-3, 100.0, 0.0)
rep("3b control: unbounded law, d^2 > 2R E|X| for R=1", np.mean(X**2) > 2*np.mean(np.abs(X)))
# 3c d_inf = ess sup |X|: A <= C[a] iff X >= -a pointwise in the quantile coupling
qa = np.sort(rng.normal(size=1000)); qc = np.sort(rng.normal(size=1000) + 0.3)
X = qc - qa; a = np.max(np.abs(X))
rep("3c interleaving = ess sup |X|", np.all(qa <= qc + a + 1e-12) and np.all(qc <= qa + a + 1e-12)
    and not (np.all(qa <= qc + 0.999*a) and np.all(qc <= qa + 0.999*a)))
# 3d clipping: W2 convergence to a bounded law makes clip distance -> 0
R = 1.0; ds = []
for n in [10, 100, 1000, 10000]:
    q = np.sort(np.clip(rng.normal(size=20000)*0.3, -R, R) + rng.standard_t(3, 20000)/n)
    ds.append(np.sqrt(np.mean((q - np.clip(q, -R, R))**2)))
rep("3d distance to clip -> 0", ds[-1] < ds[0] and ds[-1] < 1e-3, " ".join(f"{x:.1e}" for x in ds))

# 4. Amplification cost lambda*log p with lambda = B^-1/2: -> 0 for polynomial p, not for p = e^sqrt(B)
Bs = np.array([1e2, 1e4, 1e6, 1e8])
poly = Bs**-0.5 * np.log(Bs**3)
expo = Bs**-0.5 * np.sqrt(Bs)
# soft-max over p equal copies at temperature lambda moves by exactly lambda log p
lam, p, x = 0.07, 37, 1.3
sm = lam * np.log(p * np.exp(x / lam))
rep("4a p identical copies: soft-max shift = lambda log p", abs(sm - x - lam*np.log(p)) < 1e-12)
rep("4b polynomial p: cost -> 0", poly[-1] < 0.01 and np.all(np.diff(poly) < 0), " ".join(f"{v:.1e}" for v in poly))
rep("4c control p = e^sqrt(B): cost stays 1", np.allclose(expo, 1))

# 5. Maximum principle: log volume of holomorphic rows is subharmonic (sub-mean value)
def logvol(M): return 0.5*np.log(np.linalg.det(M @ M.conj().T).real)
bad = 0; th = np.linspace(0, 2*np.pi, 512, endpoint=False)
for _ in range(200):
    k, n, deg = rng.integers(1,4), 5, rng.integers(1,4)
    Cs = rng.normal(size=(deg+1,k,n)) + 1j*rng.normal(size=(deg+1,k,n))
    M = lambda z: sum(Cs[j]*z**j for j in range(deg+1))
    z0 = complex(*rng.normal(size=2)*0.5); r = rng.uniform(0.1,1)
    mean = np.mean([logvol(M(z0 + r*np.exp(1j*t))) for t in th])
    bad += mean < logvol(M(z0)) - 1e-9
rep("5a log volume of holomorphic rows sub-mean", bad == 0, f"violations {bad}")
# control: rows depending on |z|^2 (not holomorphic) can violate it
M = lambda z: np.array([[1 - abs(z)**2, 0, 0], [0, 1, 0]], dtype=complex)
mean = np.mean([logvol(M(0.9*np.exp(1j*t))) for t in th])
rep("5b control: non-holomorphic rows violate sub-mean", mean < logvol(M(0)), f"{mean:.3f} < {logvol(M(0)):.3f}")
# 5c fixed equations: output volume = (rows log vol) - const, so the same holds
# 5d harmonic shift: holomorphic scalar of modulus exp(s/lambda), s = c log|z|; branches differ by phases
lam, c = 0.3, 0.71; z = 1.7*np.exp(0.4j)
h0 = np.exp(c*np.log(z)/lam); h1 = np.exp(c*(np.log(z)+2j*np.pi)/lam)
rep("5d modulus exp(s/lambda) on both branches", abs(abs(h0) - np.exp(c*np.log(abs(z))/lam)) < 1e-9*abs(h0)
    and abs(abs(h1) - abs(h0)) < 1e-9*abs(h0))
# 5e phases per output block leave the join's Gram determinant unchanged; a modulus change does not
bad = 0
for _ in range(200):
    r1 = rng.normal(size=(2,6)) + 1j*rng.normal(size=(2,6)); r2 = rng.normal(size=(2,6)) + 1j*rng.normal(size=(2,6))
    J = np.vstack([r1, r2]); Jp = np.vstack([np.exp(1j*rng.uniform(0,7))*r1, np.exp(1j*rng.uniform(0,7))*r2])
    bad += abs(logvol(J) - logvol(Jp)) > 1e-9
J2 = np.vstack([2*r1, r2])
rep("5e block phases do not change join volume", bad == 0)
rep("5f control: modulus 2 on one block shifts by 2 log 2", abs(logvol(J2) - logvol(J) - 2*np.log(2)) < 1e-9)

# 6. Distances between harmonic maps into R^n are subharmonic (sub-mean)
bad = 0
for _ in range(200):
    a = rng.normal(size=(4,3)) + 1j*rng.normal(size=(4,3))
    u = lambda z: np.real(sum(a[j]*z**j for j in range(4)))
    b = rng.normal(size=(4,3)) + 1j*rng.normal(size=(4,3))
    v = lambda z: np.real(sum(b[j]*z**j for j in range(4)))
    z0 = complex(*rng.normal(size=2)*0.3); r = 0.4
    mean = np.mean([np.linalg.norm(u(z0+r*np.exp(1j*t)) - v(z0+r*np.exp(1j*t))) for t in th])
    bad += mean < np.linalg.norm(u(z0)-v(z0)) - 1e-9
rep("6 distance between harmonic maps sub-mean", bad == 0, f"violations {bad}")
print("ALL PASS" if ok else "SOME FAIL")
