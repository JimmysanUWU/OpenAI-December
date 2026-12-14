"""Round 99: AC sec C8 (gluing estimate, reflection formula, local primitive). numpy only."""
import numpy as np
rng = np.random.default_rng(99)
ok = True
def rep(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info)

# 1. Layers: widths r_j = eps' h/(1+j)^2 fit in a band of width eps h; holes O((h/r_j)^2); total sum finite
eps = 0.1; epsp = eps / (np.pi**2 / 6 - 1)
rep("1a subbands fit: sum r_j = eps' h (pi^2/6 - 1) <= eps h", epsp * (np.pi**2/6 - 1) <= eps + 1e-15)
for p in (0.5, 0.9, 0.99):
    j = np.arange(1, 20001); S = np.cumsum((1 + j)**4 * p**(2*(j - 1)))
    rep(f"1b layer sum converges, p={p}", abs(S[-1] - S[len(S)//2]) < 1e-9 * S[-1], f"{S[-1]:.3e}")
j = np.arange(1, 10**6); rep("1c control: r_j ~ 1/(1+j) does not fit (harmonic sum diverges)", np.sum(1/(1 + j)) > 10)

# 1d scale invariance of the per-layer hit probability (Brownian Monte Carlo at two scales)
def hit_prob(r, M=3000):
    # strip 0<y<r; disks of radius 0.15 r on the line y = r/2 at spacing 0.5 r; start at y = r/2 - 0.25 r
    z = np.column_stack([rng.uniform(0, 0.5*r, M), np.full(M, 0.25*r)]); alive = np.ones(M, bool); hit = np.zeros(M, bool)
    dt = (0.01*r)**2
    while alive.any():
        z[alive] += np.sqrt(dt) * rng.normal(size=(alive.sum(), 2))
        xm = np.mod(z[:, 0], 0.5*r) - 0.25*r; d = np.hypot(xm, z[:, 1] - 0.5*r)
        h = alive & (d <= 0.15*r); ex = alive & ((z[:, 1] <= 0) | (z[:, 1] >= r))
        hit |= h; alive &= ~(h | ex)
    return hit.mean()
p1, p2 = hit_prob(1.0), hit_prob(1e-3)
rep("1d hit probability before leaving the subband is scale free and positive", p1 > 0.2 and abs(p1 - p2) < 0.05, f"{p1:.3f} vs {p2:.3f}")

# 2. Switch counts. Unit square cut into tiles of side A h, each tile edge into A short edges.
for A, h in [(4, 1/64), (8, 1/256), (16, 1/1024)]:
    tiles = round(1/(A*h))**2; switches = tiles * 2 * A          # two new tile edges per tile (shared), A short pieces each
    total = switches * h**2                                       # times L^2 h^2 per switch, L = 1
    rep(f"2a tile switches A={A}: total error ~ 2/A", abs(total - 2/A) < 1e-12, f"{total:.4f}")
for m in (8, 64, 512):
    rep(f"2b re-pairing m={m}: O(m) switches at (1/m)^2 each = O(1/m)", abs(3*m * (1/m)**2 - 3/m) < 1e-15)

# 3. Cutoff near a hole of radius rho: energy of interpolating l(x) = L x_1 to its centre value on rho<|x|<2rho is O(L^2 rho^2)
def cutoff_energy(rho, L=1.0, n=801):
    xs = np.linspace(-2.2*rho, 2.2*rho, n); X, Y = np.meshgrid(xs, xs); R = np.hypot(X, Y)
    chi = np.clip(2 - R/rho, 0, 1)                    # 1 inside rho, 0 outside 2rho
    u = (1 - chi) * L * X                             # centre value 0
    gx, gy = np.gradient(u, xs, xs); e = 0.5*(gx**2 + gy**2)
    return np.sum(e[R < 2*rho]) * (xs[1]-xs[0])**2   # energy inside the 2rho ball (inner disk contributes 0)
es = [cutoff_energy(r) / r**2 for r in (1.0, 0.1, 0.01)]
rep("3 cutoff energy / rho^2 constant (so O(L^2 c^{2a'}/A^2) per hole, O(L^2 c^{2a'}) per tile)", np.ptp(es) < 1e-3 * es[0], " ".join(f"{x:.4f}" for x in es))

# 4. Energy density for q_f + eps g0: bounded on (0,1], tends to sqrt(mu1 mu2) also at rank <= 1, and >= area density
def dens(m1, m2, e): return 0.5*(m1/(m1+e) + m2/(m2+e)) * np.sqrt((m1+e)*(m2+e))
bad = 0
for _ in range(2000):
    m1, m2 = rng.exponential(2, 2) * (rng.uniform(size=2) > 0.2)
    es_ = np.logspace(-10, 0, 40); d = dens(m1, m2, es_)
    bad += not (np.all(d <= 0.5*2*np.sqrt((m1+1)*(m2+1)) + 1e-12) and abs(d[0] - np.sqrt(m1*m2)) < 1e-4*(1 + np.sqrt(m1*m2) + np.sqrt(max(m1, m2)))
                and np.all(d >= np.sqrt(m1*m2) - 1e-12))
rep("4 density bounded, limit sqrt(mu1 mu2) incl. rank <= 1, never below area", bad == 0, f"violations {bad}")
# check the formula itself against |df|_g^2 sqrt(det g)/2 for random q_f, g0 = I
bad = 0
for _ in range(500):
    D = rng.normal(size=(3, 2)); q = D.T @ D; e = rng.uniform(1e-3, 1)
    g = q + e*np.eye(2); direct = 0.5*np.trace(np.linalg.solve(g, q)) * np.sqrt(np.linalg.det(g))
    mu = np.linalg.eigvalsh(q); bad += abs(direct - dens(mu[0], mu[1], e)) > 1e-9*(1+direct)
rep("4b formula = (1/2)|df|_g^2 sqrt(det g) for g = q_f + eps g0", bad == 0)

# 5. Farkas for a box: Ax = b with |x_T| <= a_T is solvable iff y.b <= sum_T a_T |(A^T y)_T| for all y.
def proj_solve(A, b, a, it=20000):
    x = np.zeros(A.shape[1]); Lp = np.linalg.norm(A, 2)**2
    for _ in range(it):
        x = np.clip(x - A.T @ (A @ x - b) / Lp, -a, a)
    return x
agree = 0; tot = 0
for _ in range(60):
    m, n = rng.integers(2, 5), rng.integers(4, 9)
    A = rng.choice([-1, 0, 1], size=(m, n)).astype(float); a = rng.uniform(.2, 2, n)
    feas = rng.uniform() < 0.5
    b = A @ (rng.uniform(-1, 1, n) * a) if feas else A @ (rng.uniform(-1, 1, n) * a) + 3 * rng.normal(size=m) * a.sum()
    x = proj_solve(A, b, a); res = A @ x - b
    solvable = np.linalg.norm(res) < 1e-6
    y = -res                                         # KKT certificate when not solvable
    cert = (y @ b) - np.sum(a * np.abs(A.T @ y)) > 1e-9 * (1 + np.linalg.norm(y)*np.linalg.norm(b))
    # and for solvable b no y from a random sample violates the criterion
    if solvable:
        Y = rng.normal(size=(500, m)); viol = np.any(Y @ b > np.abs(Y @ A) @ a + 1e-9)
        agree += not viol
    else:
        agree += cert
    tot += 1
rep("5 box Farkas: feasible <=> no separating functional (certificate from the residual)", agree == tot, f"{agree}/{tot}")

# 6. Cancelling opposite pairs: on an isolated double beta_cl = 0 forces the combined sum bound sum |n_T| area(T)
# (combinatorial check: the support function of the box at n equals sum |n_T| a_T)
bad = 0
for _ in range(200):
    n = rng.integers(-3, 4, 7).astype(float); a = rng.uniform(0, 1, 7)
    corners = np.array(np.meshgrid(*[[-1, 1]]*7)).reshape(7, -1).T * a
    bad += abs(np.max(corners @ n) - np.sum(np.abs(n) * a)) > 1e-12
rep("6 support function of the area box = sum |n_T| area(T)", bad == 0)
print("ALL PASS" if ok else "SOME FAIL")
