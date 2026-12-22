#!/usr/bin/env python3
"""Round 236: RH paper §§3.4.5-3.4.8 (mask comparison; uniform height bound; ordered limits; equidistributed residues).

 1. Mask comparison by graphs.  A read is a family of paths between two terminals, each edge (summand) with an
    intercept; g = max over paths of the minimum intercept.  The mask adds a path of k+1 clauses with intercepts
    >= f.  At threshold theta keep the edges of intercept >= theta.  Then
        rank(old + new path) - rank(old) - rank(isolated cycle) = 1 exactly when g < theta <= f,
    so the integral over thresholds of the rank difference is (f - g)_+  (graphic matroid ranks, random multigraphs).
    Also: in a maximum spanning tree the terminal path has minimum intercept = g (bottleneck), and every non-tree
    edge has intercept below every edge on its tree path (strict model).
 2. Example 3.62: the substitution z1 = -w multiplies the degree-j coefficient by (-1)^j.
 3. §3.4.6: raising both tent intercepts by eta changes the positive part only on (a - eta/s, b + eta/s), and the
    change integrated against nu_t is <= eta (1/(a - eta/s) - 1/(b + eta/s)) -> eta (1/a - 1/b); raising only A:
    min(A + eta, B) + (A + eta - B)_+ = A + eta; the bound for I/(Nt) is 1/a.
 4. §3.4.8: a read to g(r) gives one to q g(r/q) (x^q = x in F_q): starting from d r on [a, qa] one covers
    [q^j a, q^{j+1} a]; d log q = int_a^{qa} d r dr/r^2; the remaining integral leaves int f_+ dr/r^2; the entropy
    term int_a^b dr/r = log(b/a); x^q = x and Vandermonde interpolation in F_q (q = 2, 3, 5, 7).
"""
import math, sys, itertools
import numpy as np

rng = np.random.default_rng(236)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

# ---- union-find graphic rank
def grank(nv, edges):
    par = list(range(nv))
    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]; x = par[x]
        return x
    r = 0
    for u, v in edges:
        a, b = find(u), find(v)
        if a != b: par[a] = b; r += 1
    return r

def random_read(npaths):
    """terminals 0, 1; each path gets its own internal vertices; returns (nv, edges with intercepts, path list)"""
    nv = 2; edges = []; paths = []
    for _ in range(npaths):
        k = int(rng.integers(1, 4))  # summands
        verts = [0] + [nv + i for i in range(k - 1)] + [1]; nv += k - 1
        pe = []
        for i in range(k):
            for _ in range(int(rng.integers(1, 3))):  # parallel edges = several pairs of one summand
                c = float(rng.uniform(-3, 3)); edges.append((verts[i], verts[i + 1], c)); pe.append(c)
        paths.append((verts, pe))
    return nv, edges, paths

def bottleneck(nv, edges):
    # max over thresholds theta such that terminals connected using edges >= theta
    for th in sorted({c for _, _, c in edges}, reverse=True):
        es = [(u, v) for u, v, c in edges if c >= th]
        if connected(nv, es, 0, 1):
            return th
    return -math.inf
def connected(nv, es, s, t):
    par = list(range(nv))
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for u, v in es: par[find(u)] = find(v)
    return find(s) == find(t)

ok1 = True; ok1b = True; ok1c = True
for _ in range(400):
    nv, edges, paths = random_read(int(rng.integers(1, 4)))
    g = bottleneck(nv, edges)
    k1 = int(rng.integers(1, 4))  # mask path with k1 clauses
    f = float(rng.uniform(-2, 4))
    clause = [f + float(rng.uniform(0, 2)) for _ in range(k1)]  # clause intercepts, min = f
    clause[int(rng.integers(k1))] = f
    newverts = [0] + [nv + i for i in range(k1 - 1)] + [1]
    new_edges = [(newverts[i], newverts[i + 1], clause[i]) for i in range(k1)]
    # isolated cycle: the same path with its ends identified
    cyc_nv = k1  # vertices 0..k1-1, edges i -> i+1 mod k1
    cyc_edges = [(i, (i + 1) % k1, clause[i]) for i in range(k1)]
    ths = np.linspace(-6, 7, 2601)
    diff = []
    for th in ths:
        old = [(u, v) for u, v, c in edges if c >= th]
        new = old + [(u, v) for u, v, c in new_edges if c >= th]
        cyc = [(u, v) for u, v, c in cyc_edges if c >= th]
        diff.append(grank(nv + k1 - 1, new) - grank(nv + k1 - 1, old) - grank(cyc_nv, cyc))
    diff = np.array(diff)
    want = ((ths > g) & (ths <= f)).astype(int)
    ok1 &= np.array_equal(diff, want)
    integral = np.sum(diff) * (ths[1] - ths[0])
    ok1 &= abs(integral - max(f - g, 0)) < 3 * (ths[1] - ths[0])
    # maximum spanning tree: Kruskal on decreasing intercepts
    order = sorted(range(len(edges)), key=lambda i: -edges[i][2])
    par = list(range(nv)); tree = []
    def find(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for i in order:
        u, v, c = edges[i]
        if find(u) != find(v): par[find(u)] = find(v); tree.append(i)
    # tree path between terminals and its minimum
    adj = {x: [] for x in range(nv)}
    for i in tree:
        u, v, c = edges[i]; adj[u].append((v, c)); adj[v].append((u, c))
    def path_min(s, t):
        stack = [(s, -1, math.inf)]; seen = {s}
        while stack:
            x, p, mn = stack.pop()
            if x == t: return mn
            for y, c in adj[x]:
                if y not in seen: seen.add(y); stack.append((y, x, min(mn, c)))
        return None
    pm = path_min(0, 1)
    ok1b &= pm is not None and abs(pm - g) < 1e-12
    for i in range(len(edges)):
        if i in tree: continue
        u, v, c = edges[i]
        m = path_min(u, v)
        ok1c &= (m is not None and c <= m + 1e-12)
check("1 rank difference = 1 exactly for g < theta <= f, so the increment bound integrates (f - g)_+ (400 reads)", ok1)
check("1 maximum spanning tree terminal path has minimum intercept g (bottleneck)", ok1b)
check("1 every non-tree edge has intercept <= every edge on its tree path (strict model)", ok1c)

# 2. Example 3.62 sign
import sympy as sp
w_, t_ = sp.symbols('w t')
ok2 = True
for _ in range(10):
    coeffs = [int(c) for c in rng.integers(-5, 6, size=7)]
    P = sum(c * (-w_) ** j for j, c in enumerate(coeffs))
    ok2 &= all(sp.expand(P).coeff(w_, j) == (-1) ** j * coeffs[j] for j in range(7))
check("2 z1 = -w multiplies the degree-j coefficient by (-1)^j", ok2)

# 3. tent variations against nu_t
def rho_t(r, t):
    r = np.abs(r)
    return 1 / (2 * t * np.sinh(r / (2 * t))) ** 2
ok3 = True; lim = []
for (a, b, s) in ((1.0, 1.8, 1.0), (0.5, 0.9, 3.0), (2.0, 3.5, 0.4)):
    for eta in (0.1, 0.01, 0.001):
        rs = np.linspace(0.01, 20, 800001)
        tent = lambda r, e: np.maximum(np.minimum(s * (r - a) + e, s * (b - r) + e), 0)
        change = tent(rs, eta) - tent(rs, 0)
        supp = rs[change > 1e-15]
        ok3 &= supp.min() >= a - eta / s - 1e-4 and supp.max() <= b + eta / s + 1e-4
        for t in (5.0, 50.0):
            inc = np.sum(change * rho_t(rs, t)) * (rs[1] - rs[0])
            ok3 &= inc <= eta * (1 / (a - eta / s) - 1 / (b + eta / s)) + 1e-9
        if eta == 0.001:
            lim.append(np.sum(change * rho_t(rs, 1e4)) * (rs[1] - rs[0]) / eta / (1 / a - 1 / b))
AB = rng.uniform(-5, 5, size=(10000, 3))
ok3 &= np.allclose(np.minimum(AB[:, 0] + np.abs(AB[:, 2]), AB[:, 1]) + np.maximum(AB[:, 0] + np.abs(AB[:, 2]) - AB[:, 1], 0), AB[:, 0] + np.abs(AB[:, 2]))
check("3 support (a - eta/s, b + eta/s); increment <= eta(1/(a-eta/s) - 1/(b+eta/s)); min(A+eta,B) + (A+eta-B)_+ = A+eta", ok3)
check("3 the secant tends to 1/a - 1/b (t -> infinity, eta -> 0)", all(abs(x - 1) < 0.02 for x in lim), " ".join(f"{x:.4f}" for x in lim))
import mpmath as mp
check("3 I/(Nt) bound: int_a^inf dr/r^2 = 1/a", abs(mp.quad(lambda r: 1 / r ** 2, [1.7, mp.inf]) - 1 / 1.7) < 1e-15)

# 4. §3.4.8
ok4 = True
for q in (2, 3, 5, 7):
    a, d = 1.3, 0.7
    # q g(r/q) for g = d r on [a, qa] is d r on [qa, q^2 a]
    rs = np.linspace(q * a, q * q * a, 1001)
    ok4 &= np.allclose(q * d * (rs / q), d * rs)
    ok4 &= abs(d * math.log(q) - d * (math.log(q * a) - math.log(a))) < 1e-12
    # int_a^{qa} d r dr/r^2 = d log q
    rr = np.linspace(a, q * a, 2_000_001); integ = np.sum(d * rr / rr ** 2) * (rr[1] - rr[0])
    ok4 &= abs(integ - d * math.log(q)) < 1e-5
    # with a profile f, f_+ <= d r on [a, qa]: d log q - int (d r - f_+) dr/r^2 = int f_+ dr/r^2
    f = lambda r: np.maximum(np.minimum(2.0 * (r - a * 1.1), 0.5 * (q * a * 0.95 - r)), 0)
    lhs = d * math.log(q) - np.sum((d * rr - np.minimum(f(rr), d * rr)) / rr ** 2) * (rr[1] - rr[0])
    rhs = np.sum(np.minimum(f(rr), d * rr) / rr ** 2) * (rr[1] - rr[0])
    ok4 &= abs(lhs - rhs) < 1e-5
    # x^q = x and Vandermonde
    ok4 &= all(pow(x, q, q) == x % q for x in range(q))
    V = sp.Matrix([[pow(x, j, q) for j in range(q)] for x in range(q)])
    ok4 &= (V.det() % q) != 0
check("4 Frobenius scaling of reads, d log q = int d r dr/r^2, the residual leaves int f_+ dr/r^2, Vandermonde in F_q", ok4)
check("4 entropy term int_a^b dr/r = log(b/a)", abs(np.sum(1 / np.linspace(1.0, 1.9, 1_000_001)) * 0.9 / 1_000_000 - math.log(1.9)) < 1e-5)

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
