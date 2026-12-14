"""Round 49: proves-too-much test of ATG Thm 5.8 / Cor. modular:cor:hilbert on graph tensors.

For a graph G on k points of a Euclidean flat, put an EPR pair of dimension q on each edge.
H is additive on tensor products and H(D_{xy}(q)) = d(x,y) log q, so the spectral point at S is
    phi_S(G_q) = q^{ sum_{edges} d_ij / delta(S) },  delta(S) = W(S) = sqrt(2 pi) E max <G, x_i>
(flat diagonal law). Any spectral point lies between the asymptotic subrank and the asymptotic rank.
Subrank <= min-cut flattening rank q^{lambda(G)}; asymptotic rank >= max-cut flattening q^{maxcut(G)}.
So the theorem would prove too much if sum d / W could leave [lambda(G), maxcut(G)].
Claim checked here: for every placement in every dimension, lambda(G) <= sum_edges d / W <= maxcut(G),
because both sides are Gaussian averages of one-dimensional projections, and on a line
sum_edges |x_i - x_j| = sum over consecutive gaps of (edges crossing that threshold cut) * gap.
"""
import itertools, math
import numpy as np

rng = np.random.default_rng(49)
fails = []
def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails.append(name)

def cut_sizes(k, E):
    vals = []
    for m in range(1, 2 ** (k - 1)):
        A = {i for i in range(k) if m >> i & 1}
        vals.append(sum((i in A) != (j in A) for i, j in E))
    return min(vals), max(vals)

def line_sum(x, E):
    return sum(abs(x[i] - x[j]) for i, j in E)

# 1. one-dimensional identity: sum of |x_i-x_j| over edges = sum_gaps (threshold cut size) * gap
ok = True; okb = True
for _ in range(3000):
    k = int(rng.integers(2, 8))
    E = [e for e in itertools.combinations(range(k), 2) if rng.random() < 0.6] or [(0, 1)]
    x = rng.normal(size=k)
    if rng.random() < 0.3: x[rng.integers(k)] = x[rng.integers(k)]  # ties allowed
    order = np.argsort(x); xs = x[order]
    tot = 0.0
    for t in range(k - 1):
        A = set(order[:t + 1].tolist())
        tot += sum((i in A) != (j in A) for i, j in E) * (xs[t + 1] - xs[t])
    ok &= abs(tot - line_sum(x, E)) < 1e-9
    lam, mc = cut_sizes(k, E)
    # lambda counts only nontrivial cuts of all k points; isolated vertices give lam = 0, still valid
    r = xs[-1] - xs[0]
    okb &= lam * r - 1e-9 <= line_sum(x, E) <= mc * r + 1e-9
check("1a line identity: edge sum = sum over gaps of threshold-cut size times gap (3000 cases, ties)", ok)
check("1b on a line, lambda(G)*range <= edge sum <= maxcut(G)*range", okb)

# 2. Gaussian averaging: d = sqrt(pi/2) E|<G,v>|, W = sqrt(pi/2) E(max-min) per draw
for dim in (2, 3, 5):
    G = rng.normal(size=(400000, dim))
    v = rng.normal(size=dim)
    est = math.sqrt(math.pi / 2) * np.mean(np.abs(G @ v))
    check(f"2a dim {dim}: sqrt(pi/2) E|<G,v>| = |v| (rel err {abs(est/np.linalg.norm(v)-1):.1e})",
          abs(est / np.linalg.norm(v) - 1) < 5e-3)
    P = rng.normal(size=(6, dim)); proj = G @ P.T
    w1 = math.sqrt(2 * math.pi) * np.mean(proj.max(1))
    w2 = math.sqrt(math.pi / 2) * np.mean(proj.max(1) - proj.min(1))
    check(f"2b dim {dim}: sqrt(2pi) E max = sqrt(pi/2) E range (rel {abs(w1/w2-1):.1e})", abs(w1 / w2 - 1) < 5e-3)

# exact planar width: W = half perimeter of hull
def hull_perim(P):
    pts = sorted(map(tuple, P))
    cr = lambda o, a, b: (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    h = lo[:-1] + up[:-1]
    if len(h) == 1: return 0.0
    return sum(math.dist(h[i], h[(i + 1) % len(h)]) for i in range(len(h)))
G2 = rng.normal(size=(400000, 2)); P = rng.normal(size=(7, 2))
w = math.sqrt(2 * math.pi) * np.mean((G2 @ P.T).max(1))
check(f"2c plane: Gaussian width = half hull perimeter (rel {abs(w/(hull_perim(P)/2)-1):.1e})",
      abs(w / (hull_perim(P) / 2) - 1) < 5e-3)

# 3. exact planar quadrature: ratio = int sum|proj| / int range over directions, per-direction bounds
def planar_ratio(P, E, n=4096):
    th = (np.arange(n) + 0.5) * math.pi / n
    U = np.stack([np.cos(th), np.sin(th)], 1); pr = P @ U.T
    num = sum(np.abs(pr[i] - pr[j]) for i, j in E).mean()
    den = (pr.max(0) - pr.min(0)).mean()
    exact = sum(np.linalg.norm(P[i] - P[j]) for i, j in E) / (hull_perim(P) / 2)
    return num / den, exact
ok = True; okq = True; worst = 0
for _ in range(2000):
    k = int(rng.integers(2, 8))
    E = [e for e in itertools.combinations(range(k), 2) if rng.random() < 0.7] or [(0, 1)]
    P = rng.normal(size=(k, 2))
    q, ex = planar_ratio(P, E)
    worst = max(worst, abs(q / ex - 1)); okq &= abs(q / ex - 1) < 1e-4
    lam, mc = cut_sizes(k, E)
    ok &= lam - 1e-9 <= ex <= mc + 1e-9
check(f"3a planar quadrature reproduces sum d / (perimeter/2) (worst rel {worst:.1e})", okq)
check("3b 2000 random planar graphs: lambda(G) <= sum d / W <= maxcut(G)", ok)

# 4. higher dimensions, Monte Carlo width; and adversarial search on complete graphs
ok = True
for dim in (3, 5):
    G = rng.normal(size=(200000, dim))
    for _ in range(60):
        k = int(rng.integers(3, 7)); E = list(itertools.combinations(range(k), 2))
        P = rng.normal(size=(k, dim)) * rng.exponential(size=(k, 1))
        W = math.sqrt(2 * math.pi) * np.mean((G @ P.T).max(1))
        s = sum(np.linalg.norm(P[i] - P[j]) for i, j in E)
        ok &= (k - 1) * (1 - 1e-2) <= s / W <= (k // 2) * ((k + 1) // 2) * (1 + 1e-2)
check("4a dims 3, 5: complete graphs, k-1 <= sum d / W <= floor(k^2/4) (MC, 1% slack)", ok)

def search(k, sign, iters=500, starts=120):
    E = list(itertools.combinations(range(k), 2)); best = None
    for _ in range(starts):
        P = rng.normal(size=(k, 2)); r = planar_ratio(P, E, 8)[1]; step = 0.3
        for it in range(iters):
            Q = P + rng.normal(size=P.shape) * step * rng.integers(0, 2, size=(k, 1))
            rq = planar_ratio(Q, E, 8)[1]
            if sign * rq < sign * r: P, r = Q, rq
            elif it % 100 == 99: step *= 0.6
        if best is None or sign * r < sign * best: best = r
    return best
ok = True
for k in (3, 4, 5, 6):
    lo, hi = search(k, 1), search(k, -1)
    print(f"INFO k={k}: searched min {lo:.5f} (k-1 = {k-1}), max {hi:.5f} (floor(k^2/4) = {k*k//4})")
    ok &= k - 1 - 1e-9 <= lo < k - 1 + 0.05 and k * k // 4 - 0.05 < hi <= k * k // 4 + 1e-9
check("4b planar search: both bounds approached, never crossed (k = 3..6)", ok)

# 5. the extremes are the flattening functionals: two clusters on a line give exactly the cut size
ok = True
for _ in range(500):
    k = int(rng.integers(2, 8))
    E = [e for e in itertools.combinations(range(k), 2) if rng.random() < 0.7] or [(0, 1)]
    A = rng.random(k) < 0.5
    if A.all() or not A.any(): A[0] = not A[0]
    P = np.zeros((k, 2)); P[A, 0] = 1.0
    ok &= abs(planar_ratio(P, E)[1] - sum(A[i] != A[j] for i, j in E)) < 1e-12
check("5 two-point placements reproduce the flattening rank of that cut exactly (500 graphs)", ok)

print("ALL PASS" if not fails else f"FAILURES: {fails}")
