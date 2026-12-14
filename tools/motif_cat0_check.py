"""Round 26: the six-point motif inequality used by the cube exclusion step
(ATG eq:motif-metric with J = 31/16, from Nov 24 Lemma 12.2):
  (1/3)AB^2 + CD^2 <= (1/2)AC^2 + (1/4)AM^2 + (5/6)CM^2 + DN^2
                     + (1/2)BC^2 + (1/4)BN^2 + (5/6)CN^2 + DM^2
in every CAT(0) space.  numpy only.  Checks:
 1. Euclidean space (any dimension): the generalized eigenvalue is exactly 1, so
    the inequality holds and is tight (J = 31/16 cannot be lowered).
 2. Metric trees (random trees, random positions), the hyperbolic plane, stars
    with hill climbing, and L2 products of two stars: ratio never exceeds 1.
 3. Control: a non-CAT(0) metric (the four-cycle graph, ratio 8/7) breaks it,
    so the test can fail.
"""
import itertools
import numpy as np

rng = np.random.default_rng(1)
fails = []
P = "ABCDMN"; ix = {c: i for i, c in enumerate(P)}
g = (1 / 2, 1 / 4, 5 / 6, 1)
dem_e = [("AB", 1 / 3), ("CD", 1)]
sup_e = list(zip(["AC", "AM", "CM", "DN"], g)) + list(zip(["BC", "BN", "CN", "DM"], g))


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


def ratio(d):
    num = sum(w * d(a, b) ** 2 for (a, b), w in dem_e)
    den = sum(w * d(a, b) ** 2 for (a, b), w in sup_e)
    return num / den if den > 1e-12 else 0.0


def lap(edges):
    L = np.zeros((6, 6))
    for (a, b), w in edges:
        i, j = ix[a], ix[b]; L[i, i] += w; L[j, j] += w; L[i, j] -= w; L[j, i] -= w
    return L


U = np.linalg.svd(np.ones((6, 1)))[0][:, 1:]
A = U.T @ lap(dem_e) @ U; B = U.T @ lap(sup_e) @ U
lam = max(np.linalg.eigvals(np.linalg.solve(B, A)).real)
check(f"Euclidean: largest generalized eigenvalue {lam:.12f} = 1 (holds, tight)", abs(lam - 1) < 1e-9)

# trees
best = 0.0
for _ in range(6000):
    n = int(rng.integers(2, 10))
    par = [None] + [int(rng.integers(0, i)) for i in range(1, n)]
    depth = [0.0] * n
    for i in range(1, n):
        depth[i] = depth[par[i]] + rng.exponential()
    paths = []
    for i in range(n):
        p = [i]
        while par[p[-1]] is not None:
            p.append(par[p[-1]])
        paths.append(p)

    def dist(i, j):
        si = set(paths[i]); lca = next(x for x in paths[j] if x in si)
        return depth[i] + depth[j] - 2 * depth[lca]
    lab = {c: int(rng.integers(0, n)) for c in P}
    best = max(best, ratio(lambda a, b: dist(lab[a], lab[b])))
check(f"random metric trees: max ratio {best:.4f} <= 1", best <= 1 + 1e-12)

# hyperbolic plane
best = 0.0
for _ in range(6000):
    s = rng.choice([0.1, 1, 3, 6])
    X = {}
    for c in P:
        r, th = abs(rng.normal()) * s, rng.uniform(0, 2 * np.pi)
        X[c] = np.array([np.cosh(r), np.sinh(r) * np.cos(th), np.sinh(r) * np.sin(th)])
    d = lambda a, b: np.arccosh(max(1.0, X[a][0] * X[b][0] - X[a][1] * X[b][1] - X[a][2] * X[b][2]))
    best = max(best, ratio(d))
check(f"hyperbolic plane: max ratio {best:.4f} <= 1", best <= 1 + 1e-12)


def star(leg, x):
    return lambda a, b: (abs(x[ix[a]] - x[ix[b]]) if leg[ix[a]] == leg[ix[b]] else x[ix[a]] + x[ix[b]])


best = 0.0
for leg in itertools.product(range(3), repeat=6):
    if leg[0] != 0:
        continue
    x = rng.uniform(0, 1, 6); r = ratio(star(leg, x)); step = 0.3
    for _ in range(200):
        y = np.abs(x + rng.normal(size=6) * step); ry = ratio(star(leg, y))
        if ry > r:
            x, r = y, ry
        else:
            step *= 0.98
    best = max(best, r)
check(f"three-leg stars, hill climbing: max ratio {best:.6f} <= 1 (approaches 1)", best <= 1 + 1e-9)

best = 0.0
for _ in range(800):
    l1, l2 = rng.integers(0, 3, 6), rng.integers(0, 3, 6)
    x1, x2 = rng.uniform(0, 1, 6), rng.uniform(0, 1, 6)
    f = lambda y1, y2: ratio(lambda a, b: np.hypot(star(l1, y1)(a, b), star(l2, y2)(a, b)))
    r = f(x1, x2); step = 0.3
    for _ in range(100):
        y1, y2 = np.abs(x1 + rng.normal(size=6) * step), np.abs(x2 + rng.normal(size=6) * step)
        ry = f(y1, y2)
        if ry > r:
            x1, x2, r = y1, y2, ry
        else:
            step *= 0.97
    best = max(best, r)
check(f"L2 products of two stars: max ratio {best:.4f} <= 1", best <= 1 + 1e-9)

# control: the four-cycle graph metric (not CAT(0)), A=0, B=2, C=1, D=3, M=0, N=2
cyc = dict(zip(P, (0, 2, 1, 3, 0, 2)))
dc = lambda a, b: min(abs(cyc[a] - cyc[b]), 4 - abs(cyc[a] - cyc[b]))
check(f"control: four-cycle graph metric gives ratio {ratio(dc):.4f} > 1", ratio(dc) > 1)

print("ALL PASS" if not fails else f"{len(fails)} FAIL")
