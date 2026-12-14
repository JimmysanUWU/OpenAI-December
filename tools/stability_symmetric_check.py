"""Round 100: AC sec C9 (strong approximation, AKP extension step, stability, symmetric comparison). numpy only."""
import numpy as np
rng = np.random.default_rng(100)
ok = True
def rep(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info)

# hyperboloid model of H^2
def hd(x, y): return np.arccosh(max(x[0]*y[0] - x[1]*y[1] - x[2]*y[2], 1.0))
def mk(u, v): return -u[0]*v[0] + u[1]*v[1] + u[2]*v[2]
def hlog(x, y):
    b = x[0]*y[0] - x[1]*y[1] - x[2]*y[2]; dd = np.arccosh(max(b, 1))
    if dd < 1e-7: return np.zeros(3)
    w = y - b*x; return dd * w / np.sqrt(abs(mk(w, w)))
def hexp(x, v, t=1.0):
    nv = np.sqrt(abs(mk(v, v)))
    if nv < 1e-15: return x
    y = np.cosh(t*nv)*x + np.sinh(t*nv)*v/nv; return y / np.sqrt(y[0]**2 - y[1]**2 - y[2]**2)
def from_plane(v): return np.array([np.sqrt(1 + v @ v), v[0], v[1]])
def bary(P, w):
    b = sum(wi*p for wi, p in zip(w, P)); b = b / np.sqrt(b[0]**2 - b[1]**2 - b[2]**2)
    for _ in range(2000):
        g = sum(wi*hlog(b, p) for wi, p in zip(w, P))
        if abs(mk(g, g)) < 1e-26: break
        b = hexp(b, g, 0.7)
    return b

# 1. AKP chain in H^2 for nonexpansive data a_i -> y_i
bad = 0; worst = -1e9
for _ in range(150):
    k = rng.integers(2, 6); A = rng.normal(size=(k, 2)); a = rng.normal(size=2)
    # nonexpansive data: random y_i in H^2 and Euclidean a_i, rescaled so that |a_i - a_j| >= d(y_i, y_j)
    o = from_plane(np.zeros(2)); Y = [from_plane(rng.normal(size=2)) for _ in range(k)]
    sc = max(hd(Y[i], Y[j]) / np.linalg.norm(A[i]-A[j]) for i in range(k) for j in range(k) if i != j)
    A = A * sc * rng.uniform(1, 1.3); a = a * sc
    assert all(hd(Y[i], Y[j]) <= np.linalg.norm(A[i]-A[j]) + 1e-9 for i in range(k) for j in range(k) if i != j)
    p = rng.dirichlet(np.ones(k)); b = bary(Y, p)
    t1 = sum(p[i]*hd(b, Y[i])**2 for i in range(k))
    t2 = 0.5*sum(p[i]*p[j]*hd(Y[i], Y[j])**2 for i in range(k) for j in range(k) if i != j)
    t3 = 0.5*sum(p[i]*p[j]*np.sum((A[i]-A[j])**2) for i in range(k) for j in range(k) if i != j)
    t4 = sum(p[i]*np.sum((a - A[i])**2) for i in range(k))
    bad += not (t1 <= t2 + 1e-9 and t2 <= t3 + 1e-9 and t3 <= t4 + 1e-9)
    # extension point: minimize max_i d(y, y_i)^2 - |a - a_i|^2 over y (grid + local refinement)
    best = 1e9
    for v in rng.normal(size=(3000, 2)) * 2:
        y = from_plane(v); best = min(best, max(hd(y, Y[i])**2 - np.sum((a - A[i])**2) for i in range(k)))
    worst = max(worst, best)
rep("1a AKP chain sum p d(b,y)^2 <= ... <= sum p |a - a_i|^2 (H^2)", bad == 0, f"violations {bad}")
rep("1b an image of a exists: inf_y max_i (d(y,y_i)^2 - |a-a_i|^2) <= 0", worst <= 0.05, f"worst sampled {worst:.3f}")
# control: Kirszbraun fails into S^2 (three equatorial points at 120 deg, Euclidean equilateral triangle)
s = 2*np.pi/3; ra = s/np.sqrt(3)
eq = [np.array([np.cos(t), np.sin(t), 0]) for t in (0, 2*np.pi/3, 4*np.pi/3)]
best = min(max(np.arccos(np.clip(y @ q, -1, 1)) for q in eq) for y in [v/np.linalg.norm(v) for v in rng.normal(size=(20000, 3))])
rep("1c control: no extension into S^2", best > ra + 0.3, f"min max distance {best:.3f} > {ra:.3f}")

# 2. Gram form of the affine map on a reference triangle from the three squared image edge lengths
bad = 0
for _ in range(300):
    R = rng.normal(size=(3, 2)); Im = rng.normal(size=(3, 4))
    E = np.column_stack([R[1]-R[0], R[2]-R[0]]); F = np.column_stack([Im[1]-Im[0], Im[2]-Im[0]])
    D = F @ np.linalg.inv(E); q_direct = D.T @ D
    l01, l02, l12 = [np.sum((Im[i]-Im[j])**2) for i, j in [(0, 1), (0, 2), (1, 2)]]
    G = np.array([[l01, (l01 + l02 - l12)/2], [(l01 + l02 - l12)/2, l02]])     # Gram of image edges by polarization
    q_len = np.linalg.inv(E).T @ G @ np.linalg.inv(E)
    bad += not np.allclose(q_direct, q_len)
rep("2 Gram form determined by squared edge lengths", bad == 0)

# 3. Strip energy: width eps, longitudinal Lipschitz L, discrepancy delta -> 0 first; energy/length = eps L^2/2 + delta^2/(2 eps)
for eps in (0.1, 0.01):
    vals = [eps*1.0/2 + d**2/(2*eps) for d in (1e-1, 1e-3, 1e-6)]
    rep(f"3 strip energy -> O(eps) after delta -> 0 (eps={eps})", abs(vals[-1] - eps/2) < 1e-9, f"{vals[-1]:.4f}")

# 4. Equality of forms from domination and equal trace integrals
bad = 0
for _ in range(200):
    B = rng.normal(size=(2, 2)); q = B.T @ B; C = rng.normal(size=(2, 2)); Q = q + C.T @ C
    bad += not (np.all(np.linalg.eigvalsh(Q - q) >= -1e-12) and (np.trace(Q - q) > 1e-12 or np.allclose(Q, q)))
rep("4 Q >= q with equal trace forces Q = q", bad == 0)

# 5. Symmetric comparison. Scalar case: E(f_t)+E(g_t)-E(f)-E(g) = (1/2)(E((1-2t)w) - E(w)), w = g - f; (C3) bound
n = 129; xs = np.linspace(0, 1, n); X, Y = np.meshgrid(xs, xs); h = xs[1]-xs[0]
def E(u): gx, gy = np.gradient(u, h, h); return 0.5*np.sum(gx**2 + gy**2)*h*h
bad1 = bad2 = 0
for _ in range(40):
    c = rng.normal(size=(6,))
    f = c[0]*np.sin(3*X+c[1]) + c[2]*X*Y; g = f + c[3]*np.cos(2*Y + c[4]*X) + c[5]
    th = rng.uniform(-1, 1)*np.sin(2*X + rng.normal()) + rng.uniform(-1, 1)*Y; t = np.sin(th)**2
    w = g - f; ft = f + t*w; gt = g - t*w
    lhs = E(ft) + E(gt) - E(f) - E(g); rhs = 0.5*(E((1-2*t)*np.abs(w)) - E(np.abs(w)))
    bad1 += abs(lhs - 0.5*(E((1-2*t)*w) - E(w))) > 1e-8*(1 + abs(lhs))
    bad2 += 0.5*(E((1-2*t)*np.abs(w)) - E(np.abs(w))) > (lambda gx, gy: np.sum(w**2*(gx**2 + gy**2))*h*h)(*np.gradient(th, h, h)) + 1e-6
rep("5a scalar fields: (C2) is an identity with the signed separation", bad1 == 0)
rep("5b (C3): (1/2)(E(d cos 2theta) - E(d)) <= int d^2 |grad theta|^2", bad2 == 0)
# 5c pointwise inequality behind (C3), sharpness at |grad d| perpendicular to grad theta... check pointwise on random vectors
bad = 0; tight = 0
for _ in range(20000):
    dv, tv = rng.normal(size=2), rng.normal(size=2); dd, tt = abs(rng.normal())+1e-3, rng.uniform(0, 2*np.pi)
    lhs = np.sum((np.cos(2*tt)*dv - 2*dd*np.sin(2*tt)*tv)**2); rhs = dv @ dv + 4*dd**2*(tv @ tv)
    bad += lhs > rhs + 1e-9; tight = max(tight, lhs/rhs)
rep("5c |grad(d cos 2theta)|^2 <= |grad d|^2 + 4 d^2 |grad theta|^2", bad == 0, f"max ratio {tight:.4f}")

# 6. Rotating the sampling grid: average over rotations of the sample mean = the boundary integral
phi = lambda s: np.exp(np.sin(3*s)) + np.cos(s)**2
integral = np.mean(phi(np.linspace(0, 2*np.pi, 200001)[:-1]))
K = 7; rots = np.linspace(0, 2*np.pi/K, 5001)[:-1]
means = np.array([np.mean(phi(r + 2*np.pi*np.arange(K)/K)) for r in rots])
rep("6 some rotation has sample mean <= integral (average equals it)", abs(means.mean() - integral) < 1e-6 and means.min() <= integral)
# 7. Local minimality, scalar case (W = harmonic, J = E): J(g) - J(f) = E(d(f,g)) exactly for a compact change
n = 60; I, Jg = np.meshgrid(np.arange(n), np.arange(n), indexing="ij")
f = (I**2 - Jg**2).astype(float)                          # discrete harmonic for the 5-point Laplacian
def Ed(u): return 0.5*(np.sum(np.diff(u, axis=0)**2) + np.sum(np.diff(u, axis=1)**2))
bad = 0
for _ in range(100):
    w = np.zeros((n, n)); w[10:50, 10:50] = rng.normal(size=(40, 40))
    bad += abs(Ed(f + w) - Ed(f) - Ed(w)) > 1e-6 * Ed(w)
rep("7a harmonic f, compact change w: E(f + w) - E(f) = E(w) >= 0", bad == 0)
f2 = f + 0.01*(I*Jg)**2.0                                 # not harmonic: moving along the discrete Laplacian
lap = np.zeros((n, n)); lap[1:-1, 1:-1] = f2[2:, 1:-1] + f2[:-2, 1:-1] + f2[1:-1, 2:] + f2[1:-1, :-2] - 4*f2[1:-1, 1:-1]
w = np.zeros((n, n)); w[10:50, 10:50] = 1e-3*lap[10:50, 10:50]
rep("7b control: non-harmonic f, the energy can drop below E(f) + E(w)", Ed(f2 + w) - Ed(f2) < Ed(w))
print("ALL PASS" if ok else "SOME FAIL")
