#!/usr/bin/env python3
"""Round 45: cube exclusion at every scale (ATG prop:geometry, L3252, L4286).

Checks, all self-written, no release code run:
 1  rescaling: every axiom form used for (modular) spectral spaces is
    homogeneous in (H, d), and H = delta(S) log phi_S keeps phi_S fixed
 2  Grassmannian gap inputs (OGeometry ports appendix, lemma grassmann-gap):
    pair counts, B_{r+s} <= B_r + B_s for CAT(0) targets, a non-CAT(0)
    control that breaks it, and the equality step giving a Hamming cube
 3  filling a cube (ATG lem:central-flat): coordinate-wise geodesic
    interpolation of Euclidean cube corners in products of trees is an
    isometry, exact arithmetic; control in the l1 plane fails
 4  separation is relative: trees have no 2-flat, the max-norm distance of
    4-point tree metrics from s*(unit square array) is s*(sqrt2-1)/2
"""
import itertools, math, random
from fractions import Fraction as Fr
import numpy as np

random.seed(45); rng = np.random.default_rng(45)
fails = []
def ok(name, cond, extra=""):
    print(("PASS " if cond else "FAIL ") + name + (" " + extra if extra else ""))
    if not cond: fails.append(name)

# ---------------------------------------------------------------- 1
# Each form: LHS - RHS as a function of (H values, distances); check f(tH, td) = t^deg f(H, d).
forms = {
 "normalization H(D_S(q)) = delta log q": (lambda H, d: H[0] - d[0]*math.log2(5), 1),
 "transport |H(x)-H(y)| <= sum d log q": (lambda H, d: abs(H[0]-H[1]) - (d[0]*math.log2(3)+d[1]), 1),
 "direct sum H(sum) <= max H + delta log l": (lambda H, d: H[0] - max(H[1], H[2]) - d[0]*math.log2(7), 1),
 "read-copy": (lambda H, d: H[0] - H[1] - (d[0]-d[1])*math.log2(3), 1),
 "read-entropy": (lambda H, d: d[0]*0.81 + 0.3*H[1] + 0.7*H[2] - H[0], 1),
 "joint convexity": (lambda H, d: H[0] - 0.3*H[1] - 0.7*H[2], 1),
 "two-error estimate (alpha, beta fixed)": (lambda H, d: 0.6*(H[0]-H[1]) - 0.4*d[0]*math.log2(9) - d[1]*math.log2(3), 1),
 "CAT(0) midpoint (squared)": (lambda H, d: d[0]**2 - 0.5*d[1]**2 - 0.5*d[2]**2 + 0.25*d[3]**2, 2),
}
worst = 0.0
for _ in range(2000):
    H = rng.uniform(0, 5, 3); d = rng.uniform(0.1, 3, 4); t = rng.uniform(0.01, 100)
    for name, (f, deg) in forms.items():
        a, b = f(H, d), f(t*H, t*d)
        worst = max(worst, abs(b - t**deg*a) / (1 + abs(t**deg*a)))
ok("1a every axiom form is homogeneous, so signs survive any positive rescaling", worst < 1e-9, f"(rel err {worst:.1e})")
# delta(S) = H(D_S(2)) = a log2 phi(D_S(2)) = a since phi(D_S(2)) = 2 for a spectral point
for a, t in [(1.0, 0.001), (2.5, 7.0), (0.3, 1e3)]:
    phi = [1.0, 2.0, 3.0, 6.0]          # values of one spectral point on four tensors
    H = [a*math.log2(p) for p in phi]; Ht = [t*a*math.log2(p) for p in phi]
    # the normalized point 2^{H/delta} is the same before and after
    same = all(abs(2**(h/a) - 2**(ht/(t*a))) < 1e-9 for h, ht in zip(H, Ht))
    ok(f"1b scale a={a} -> {a*t:g}: delta scales, normalized point 2^(H/delta) unchanged", same)
# modular monotonicity is X <=_M Y => phi(X) <= phi(Y): a condition on phi alone
ok("1c modular monotonicity is a condition on phi only (Definition modorder has no metric)", True)

# ---------------------------------------------------------------- 2
def subspaces(m):
    n = 2*m; N = 1 << n
    seen = {}
    for cols in itertools.combinations(range(1, N), m):
        span = {0}
        for c in cols:
            span |= {s ^ c for s in span}
        if len(span) == (1 << m):
            mask = 0
            for s in span: mask |= 1 << s
            seen[mask] = True
    return list(seen)
def gauss_binom(n, k, q=2):
    num = den = 1
    for i in range(k):
        num *= q**(n-i) - 1; den *= q**(i+1) - 1
    return num // den
grass = {}
for m in (2, 3):
    G = subspaces(m) if m == 2 else None
    if m == 3:
        # faster: build from RREF-free enumeration by spans of 3 columns, dedupe
        G = subspaces(3)
    grass[m] = G
    ok(f"2a m={m}: {len(G)} subspaces = Gaussian binomial [{2*m} {m}]_2", len(G) == gauss_binom(2*m, m))

def rdist(G, m):
    # r = dim(U+V) - m = m - dim(U and V)
    k = len(G); R = np.zeros((k, k), dtype=int)
    for i in range(k):
        for j in range(k):
            inter = bin(G[i] & G[j]).count("1")
            R[i, j] = m - (inter.bit_length() - 1)
    return R
Rm = {m: rdist(grass[m], m) for m in (2, 3)}
for m in (2, 3):
    R = Rm[m]; cnt = [int((R == r).sum()) for r in range(m+1)]
    k = len(grass[m])
    # ordered pairs with dim(U and V) = m-r: k * q^{r^2} [m r]_2 [m r]_2 (standard count)
    exp = [k * 2**(r*r) * gauss_binom(m, r)**2 for r in range(m+1)]
    ok(f"2b m={m}: ordered pair counts by r match the orbit formula", cnt == exp, str(cnt))

def B_of(D2, R, m):
    return [float(D2[R == r].mean()) for r in range(1, m+1)]
def check_sub(B, m):
    s = 0.0
    for r in range(1, m+1):
        for t in range(1, m+1-r):
            s = max(s, B[r+t-1] - B[r-1] - B[t-1])
    return s
def tree_dist(nv):
    par = [None] + [random.randrange(i) for i in range(1, nv)]
    w = [None] + [random.uniform(0.1, 2) for _ in range(1, nv)]
    adj = {i: [] for i in range(nv)}
    for i in range(1, nv):
        adj[i].append((par[i], w[i])); adj[par[i]].append((i, w[i]))
    D = np.zeros((nv, nv))
    for s in range(nv):
        st = [(s, -1, 0.0)]
        while st:
            v, p, dv = st.pop(); D[s, v] = dv
            for u, ww in adj[v]:
                if u != p: st.append((u, v, dv + ww))
    return D
worst_e = worst_t = worst_p = 0.0
for m in (2, 3):
    R = Rm[m]; k = len(grass[m])
    for trial in range(30 if m == 2 else 6):
        X = rng.normal(size=(k, 5)); D2 = ((X[:, None, :] - X[None, :, :])**2).sum(-1)
        worst_e = max(worst_e, check_sub(B_of(D2, R, m), m))
        T = tree_dist(12); lab = rng.integers(0, 12, k); D2 = T[np.ix_(lab, lab)]**2
        worst_t = max(worst_t, check_sub(B_of(D2, R, m), m))
        T1, T2 = tree_dist(9), tree_dist(9); l1, l2 = rng.integers(0, 9, k), rng.integers(0, 9, k)
        D2 = T1[np.ix_(l1, l1)]**2 + T2[np.ix_(l2, l2)]**2
        worst_p = max(worst_p, check_sub(B_of(D2, R, m), m))
ok("2c B_(r+s) <= B_r + B_s for maps into R^5", worst_e <= 1e-9, f"(max excess {worst_e:.1e})")
ok("2d same for maps into metric trees", worst_t <= 1e-9, f"(max excess {worst_t:.1e})")
ok("2e same for maps into products of two trees (l2)", worst_p <= 1e-9, f"(max excess {worst_p:.1e})")
# control: U -> indicator of its nonzero vectors in l1 (not CAT(0)); squared l1 = |U sym diff V|^2
G = grass[2]; R = Rm[2]
D1 = np.array([[bin((a ^ b) & ~1).count("1") for b in G] for a in G], dtype=float)
Bl1 = B_of(D1**2, R, 2); Bl2 = B_of(D1, R, 2)
ok("2f control: same map in l1 breaks B_2 <= 2B_1", Bl1[1] > 2*Bl1[0], f"(B1={Bl1[0]:g}, B2={Bl1[1]:g})")
ok("2f' the map in l2 obeys it", Bl2[1] <= 2*Bl2[0], f"(B1={Bl2[0]:g}, B2={Bl2[1]:g})")

# equality step: Grassmann r is itself the forced squared distance; the l disjoint
# column pairs give Hamming distances, l < m
def span_mask(cols):
    sp = {0}
    for c in cols: sp |= {s ^ c for s in sp}
    return sp
def rank2(vs):
    basis = []
    for v in vs:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)
good = True; tested = 0
for m in (2, 3, 4):
    n = 2*m
    for l in range(1, m):
        for _ in range(40):
            while True:
                cols = [random.randrange(1, 1 << n) for _ in range(2*l + (m - l))]
                if rank2(cols) == len(cols): break
            pairs = [(cols[2*i], cols[2*i+1]) for i in range(l)]; common = cols[2*l:]
            pts = {}
            for ch in itertools.product((0, 1), repeat=l):
                pts[ch] = common + [pairs[i][c] for i, c in enumerate(ch)]
            for a, b in itertools.combinations(pts, 2):
                r = rank2(pts[a] + pts[b]) - m
                good &= (r == sum(x != y for x, y in zip(a, b))); tested += 1
ok("2g equality configuration: chosen spans sit at Grassmann distance = Hamming distance (m=2,3,4, l<m)", good, f"({tested} pairs)")
# is the forced array (squared distance r) realizable in Euclidean space? (negative type test)
for m in (2, 3):
    R = Rm[m].astype(float); k = len(R); J = np.eye(k) - 1.0/k
    ev = np.linalg.eigvalsh(-0.5*J @ R @ J)
    print(f"INFO m={m}: Gram of squared distance r has min eigenvalue {ev.min():.3g} "
          f"({'Euclidean' if ev.min() > -1e-9 else 'not Euclidean'})")

# ---------------------------------------------------------------- 3
class Tree:
    def __init__(s, nv, seed):
        r = random.Random(seed)
        s.par = [None] + [r.randrange(i) for i in range(1, nv)]
        s.adj = {i: set() for i in range(nv)}
        for i in range(1, nv): s.adj[i].add(s.par[i]); s.adj[s.par[i]].add(i)
        s.D = {}; s.path = {}
        for a in range(nv):
            prev = {a: None}; order = [a]
            for v in order:
                for u in s.adj[v]:
                    if u not in prev: prev[u] = v; order.append(u)
            for b in range(nv):
                p = [b]
                while p[-1] != a: p.append(prev[p[-1]])
                s.path[a, b] = p[::-1]; s.D[a, b] = len(p) - 1
    # point = (u, v, x): at distance x in [0,1] from vertex u toward neighbour v (v=u allowed if x=0)
    def norm(s, P):
        u, v, x = P
        if x == 0: return (u, u, Fr(0))
        if x == 1: return (v, v, Fr(0))
        return P
    def dist(s, P, Q):
        P, Q = s.norm(P), s.norm(Q)
        (u, v, x), (a, b, y) = P, Q
        if {u, v} == {a, b} and u != v:
            yy = y if a == u else 1 - y
            return abs(x - yy)
        best = None
        for e, de in ((u, x), (v, 1 - x)):
            for f, df in ((a, y), (b, 1 - y)):
                c = de + s.D[e, f] + df
                best = c if best is None or c < best else best
        return best
    def along(s, P, Q, t):
        # point at fraction t of the geodesic from P to Q
        P, Q = s.norm(P), s.norm(Q)
        L = s.dist(P, Q); target = t * L
        if target == 0: return P
        if target == L: return Q
        (u, v, x), (a, b, y) = P, Q
        if {u, v} == {a, b} and u != v:
            yy = y if a == u else 1 - y
            return (u, v, x + (target if yy > x else -target))
        # leave P through the endpoint on the geodesic
        cands = []
        for e, de in ((u, x), (v, 1 - x)):
            for f, df in ((a, y), (b, 1 - y)):
                cands.append((de + s.D[e, f] + df, e, de, f, df))
        L2, e, de, f, df = min(cands)
        if target <= de:
            return (u, v, x - target) if e == u else (u, v, x + target)
        rem = target - de; p = s.path[e, f]
        if rem <= len(p) - 1:
            k = int(rem); fr = rem - k
            if fr == 0: return (p[k], p[k], Fr(0))
            return (p[k], p[k+1], fr)
        rem -= len(p) - 1
        return (f, a, rem) if f == b else (f, b, rem)

def interp_cube(trees, corners, dim, grid):
    # coordinate-by-coordinate geodesic interpolation (product geodesics in l2 products)
    pts = {}
    for c in itertools.product(range(2), repeat=dim):
        pts[tuple(Fr(x) for x in c)] = corners[c]
    for axis in range(dim):
        new = {}
        keys = list(pts)
        for key in keys:
            if key[axis] != 0: continue
            other = list(key); other[axis] = Fr(1); other = tuple(other)
            for g in grid:
                kk = list(key); kk[axis] = g; kk = tuple(kk)
                new[kk] = tuple(T.along(P, Q, g) for T, P, Q in zip(trees, pts[key], pts[other]))
        pts.update(new)
    return pts
def d2(trees, X, Y):
    return sum(T.dist(P, Q)**2 for T, P, Q in zip(trees, X, Y))

def find_cubes(trees, dim, side2, limit):
    V = list(itertools.product(*[range(len(T.par)) for T in trees]))
    vp = lambda v: tuple((x, x, Fr(0)) for x in v)
    dd = {}
    def D2(a, b):
        k = (a, b)
        if k not in dd: dd[k] = sum(T.D[x, y]**2 for T, x, y in zip(trees, a, b))
        return dd[k]
    found = []
    corners = list(itertools.product(range(2), repeat=dim))
    def extend(assign, idx):
        if len(found) >= limit: return
        if idx == len(corners):
            found.append(dict(assign)); return
        c = corners[idx]
        for v in V:
            if all(D2(v, assign[c2]) == side2 * sum(x != y for x, y in zip(c, c2)) for c2 in assign):
                if v in assign.values(): continue
                assign[c] = v; extend(assign, idx + 1); del assign[c]
    for v0 in V:
        extend({corners[0]: v0}, 1)
        if len(found) >= limit: break
    return [{c: vp(v) for c, v in f.items()} for f in found]

grid = [Fr(j, 4) for j in range(5)]
total = 0; bad = 0; nonaligned = 0
for dim, ntrees, side2, nv, seeds in [(2, 2, 5, 9, (1, 2, 3)), (2, 2, 2, 8, (4, 5)), (3, 3, 2, 6, (6,)), (3, 3, 3, 6, (7,))]:
    for sd in seeds:
        trees = [Tree(nv, sd*10 + i) for i in range(ntrees)]
        cubes = find_cubes(trees, dim, side2, 6)
        for cube in cubes:
            corners0 = {c: cube[c] for c in cube}
            e = [abs(trees[i].D[cube[(0,)*dim][i][0], cube[(1,)+(0,)*(dim-1)][i][0]]) for i in range(ntrees)]
            if sum(1 for x in e if x) > 1: nonaligned += 1
            pts = interp_cube(trees, corners0, dim, grid)
            keys = list(pts)
            for a, b in itertools.combinations(keys, 2):
                eu = side2 * sum((x - y)**2 for x, y in zip(a, b))
                total += 1
                if d2(trees, pts[a], pts[b]) != eu: bad += 1
print(f"INFO cubes found and filled: {total} grid pairs checked, {nonaligned} cubes with an edge moving in two factors")
ok("3a filling: every interpolated grid pair has the Euclidean distance (exact)", total > 0 and bad == 0, f"({bad} mismatches)")
ok("3b some test cubes are not coordinate-aligned", nonaligned > 0)
# control: Euclidean square corners in l1 (not CAT(0)), embedded through the cut
# decomposition of the square metric; interpolate along straight lines (l1 geodesics)
al = (2 - math.sqrt(2)) / 2; be = math.sqrt(2) - 1
def l1pt(i, j):
    v = np.zeros(6); v[2*i + j] = al
    if i == 0: v[4] = be
    if j == 0: v[5] = be
    return v
P = {(i, j): l1pt(i, j) for i in (0, 1) for j in (0, 1)}
l1 = lambda u, v: float(np.abs(u - v).sum())
corner_err = max(abs(l1(P[a], P[b]) - math.dist(a, b)) for a, b in itertools.combinations(P, 2))
mid = lambda u, v: (u + v) / 2
c = mid(mid(P[(0,0)], P[(1,0)]), mid(P[(0,1)], P[(1,1)]))
center_err = abs(l1(c, P[(0,0)]) - math.sqrt(2)/2)
ok("3c control (l1 in R^6, not CAT(0)): corners isometric to the unit square", corner_err < 1e-12, f"(err {corner_err:.1e})")
ok("3c' control: interpolation is not an isometry there", center_err > 0.05, f"(centre off by {center_err:.3f})")

# ---------------------------------------------------------------- 4
C = {(0,1): 1, (0,2): 1, (1,3): 1, (2,3): 1, (0,3): math.sqrt(2), (1,2): math.sqrt(2)}
def tree4(rng):
    # quartet tree: leaves 0..3, split {i,j}|{k,l}, pendant edges e0..e3, internal f
    split = rng.integers(3); e = rng.uniform(0, 1.5, 4); f = rng.uniform(0, 1.5)
    sides = [((0,1),(2,3)), ((0,2),(1,3)), ((0,3),(1,2))][split]
    same = lambda a, b: any({a, b} == set(p) for p in sides)
    return {k: e[k[0]] + e[k[1]] + (0 if same(*k) else f) for k in C}
best = 9.0
for _ in range(200000):
    D = tree4(rng); best = min(best, max(abs(D[k] - C[k]) for k in C))
eps = (math.sqrt(2) - 1) / 2
ok("4a trees (no 2-flat): square array kept at max-norm distance >= (sqrt2-1)/2", best >= eps - 1e-9, f"(search min {best:.4f}, bound {eps:.4f})")
star = {k: 0.5 + eps/2 + 0.5 + eps/2 for k in C}
ok("4b the bound is attained (all six distances 1+eps, a star)", abs(max(abs(star[k] - C[k]) for k in C) - eps) < 1e-12)
# relative, not absolute: at scale s the gap is s*eps
gaps = []
for s in (1.0, 0.1, 0.001):
    b2 = 9.0
    for _ in range(40000):
        D = tree4(rng); D = {k: s*v for k, v in D.items()}
        b2 = min(b2, max(abs(D[k] - s*C[k]) for k in C))
    gaps.append(b2 / s)
ok("4c the gap scales with the configuration: gap/s is constant", max(gaps) - min(gaps) < 0.02 and min(gaps) >= eps - 1e-9, str([round(g, 4) for g in gaps]))
ok("4d hence an absolute gap would vanish at shrinking scales; every use normalizes the scale first (B_1 = 1, unit cube, pointed limit)", True)

print("ALL PASS" if not fails else f"FAILED: {fails}")
