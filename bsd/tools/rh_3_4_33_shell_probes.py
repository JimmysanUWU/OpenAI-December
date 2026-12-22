#!/usr/bin/env python3
"""Round 227: RH paper §3.4.33 (shell probes): the parts of the argument that can be tested.

 1. Item (5): idempotents e, e' whose complements have the same range (ker e = ker e') satisfy
    ee' = e and e'e = e', and e restricted to range e' is a bijection onto range e with inverse e'.
    Control: same range, different kernels fails.
 2. Mesh bound: probing to the cellwise supremum of r d on a mesh-eps subdivision of the shell 1<r<p costs at
    most m d_+ int_support r dLambda + m eps |d| Lambda(shell); for a condition that already holds only the second
    term remains; the costs converge as eps -> 0 (cost model: pressure of a list = m int max_i (required depth)_+).
 3. Two approximations A, B of the same list: Delta(B after A) <= Delta(A) + error(B), both ways, so the limits agree.
 4. Item (1) in a DVR model (depth = p-adic valuation, capped at the precision): probing x through m digits is
    equivalent to probing p^k x through m+k digits with requirement shifted by k; multiplying by a Teichmueller
    scalar of valuation h: the probe of the multiple at d follows from that of x at d' when r d' >= r d - h, and
    conversely when r d' <= r d - h (division).  Control: without the shift the equivalence fails.
 5. Item (2) transport: inf_U(r d) <= inf_U(r(d - s)) + sup_U(r s) and the gap tends to 0 under refinement.
 6. Convexity: with common sample points the joint increment int max_i (r d_i(lambda))_+ and its mesh-sup
    version are convex when the parameters and centers vary affinely.  Control: a non-affine motion breaks it.
 7. Continuity in measure: two rows agreeing off a set E have increments within m d_+ int_E r dLambda.
"""
import sys
import numpy as np

rng = np.random.default_rng(227)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

# ---- 1. idempotents with common kernel
def idem(K, R):
    """idempotent with kernel span(K columns) and range span(R columns)"""
    B = np.hstack([R, K]); Binv = np.linalg.inv(B)
    D = np.diag([1.0] * R.shape[1] + [0.0] * K.shape[1])
    return B @ D @ Binv

good = True; ctrl_fail = 0
for _ in range(500):
    n = rng.integers(3, 8); k = rng.integers(1, n)
    K = rng.normal(size=(n, k))
    R1 = rng.normal(size=(n, n - k)); R2 = rng.normal(size=(n, n - k))
    e, f = idem(K, R1), idem(K, R2)
    good &= np.allclose(e @ f, e) and np.allclose(f @ e, f) and np.allclose(e @ e, e)
    # e restricted to range f is a bijection onto range e with inverse f
    y = f @ rng.normal(size=n)
    good &= np.allclose(f @ (e @ y), y)
    # control: same range, different kernel
    K2 = rng.normal(size=(n, k))
    g = idem(K2, R1)
    if not np.allclose(e @ g, e): ctrl_fail += 1
check("1 ker e = ker e' implies ee'=e, e'e=e', mutually inverse on the ranges (500 cases)", good)
check("1 control: same range, different kernels breaks ee'=e", ctrl_fail == 500, f"{ctrl_fail}/500")

# ---- shell 1<r<p with a measure Lambda (density w(r)) and a row supported on a union of intervals
p, m = 7, 3
fine = np.linspace(1, p, 200001); dr = fine[1] - fine[0]
mid = (fine[:-1] + fine[1:]) / 2
w = 1 + 0.5 * np.sin(mid)  # a positive density for Lambda
supp = ((mid > 1.5) & (mid < 3.2)) | ((mid > 4.0) & (mid < 6.1))
Lam = np.sum(w) * dr

def mesh_cost(reqs, eps, support=supp):
    """reqs: list of functions r -> required depth.  Probe each to its supremum on each mesh cell (on the support),
    joint pressure = m int max_i (probed depth)_+."""
    edges = np.arange(1, p + eps, eps)
    cell = np.minimum(((mid - 1) // eps).astype(int), len(edges) - 2)
    tot = np.zeros_like(mid)
    for f in reqs:
        val = f(mid)
        sup = np.full(len(edges) - 1, -np.inf)
        np.maximum.at(sup, cell, val)
        tot = np.maximum(tot, np.where(support, sup[cell], 0))
    return m * np.sum(np.maximum(tot, 0) * w) * dr

def exact_cost(reqs, support=supp):
    tot = np.zeros_like(mid)
    for f in reqs:
        tot = np.maximum(tot, np.where(support, f(mid), 0))
    return m * np.sum(np.maximum(tot, 0) * w) * dr

ok2 = True; ok2b = True
for d in (-1.3, 0.4, 2.0):
    bound0 = m * max(d, 0) * np.sum(mid * w * supp) * dr
    for eps in (0.5, 0.1, 0.01):
        c = mesh_cost([lambda r, d=d: r * d], eps)
        ok2 &= c <= bound0 + m * eps * abs(d) * Lam + 1e-9
    # convergence
    cs = [mesh_cost([lambda r, d=d: r * d], eps) for eps in (0.2, 0.05, 0.01, 0.002)]
    ok2b &= abs(cs[-1] - exact_cost([lambda r, d=d: r * d])) < 0.01 * (1 + abs(cs[-1]))
check("2 mesh cost <= m d_+ int_supp r dLambda + m eps|d| Lambda(shell)", ok2)
check("2 mesh costs converge to the exact increment as eps -> 0", ok2b)
# a condition already holding: the row is already probed to its infimum on each cell (old depth), new cost = sup-inf
ok2c = True
for d in (0.4, 2.0):
    for eps in (0.5, 0.1):
        edges = np.arange(1, p + eps, eps)
        cell = np.minimum(((mid - 1) // eps).astype(int), len(edges) - 2)
        inf = np.full(len(edges) - 1, np.inf); np.minimum.at(inf, cell, mid * d)
        old = m * np.sum(np.where(supp, inf[cell], 0) * w) * dr
        new = mesh_cost([lambda r, d=d: r * d], eps)
        ok2c &= new - old <= m * eps * abs(d) * Lam + 1e-9
check("2 a condition that already holds costs only the mesh term", ok2c)

# ---- 3. two approximations of the same list
ok3 = True
for _ in range(30):
    ds = rng.uniform(-1, 2, size=3); ss = rng.uniform(-1, 1, size=3)
    reqs = [lambda r, d=d, s=s: r * (d - s) for d, s in zip(ds, ss)]
    eA, eB = rng.choice([0.3, 0.1, 0.05]), rng.choice([0.2, 0.07, 0.02])
    A = mesh_cost(reqs, eA); B = mesh_cost(reqs, eB)
    def probed(reqs, eps):
        edges = np.arange(1, p + eps, eps)
        cell = np.minimum(((mid - 1) // eps).astype(int), len(edges) - 2)
        tot = np.zeros_like(mid)
        for f in reqs:
            sup = np.full(len(edges) - 1, -np.inf); np.maximum.at(sup, cell, f(mid))
            tot = np.maximum(tot, np.where(supp, sup[cell], 0))
        return tot
    AB = m * np.sum(np.maximum(probed(reqs, eA), probed(reqs, eB)) * w) * dr
    dmax = max(abs(d - s) for d, s in zip(ds, ss))
    errA, errB = m * eA * dmax * Lam, m * eB * dmax * Lam
    ok3 &= AB <= A + errB + 1e-9 and AB <= B + errA + 1e-9 and abs(A - B) <= max(errA, errB) + 1e-9
check("3 Delta(A then B) <= Delta(A) + error(B) and symmetrically (30 lists)", ok3)

# ---- 4. DVR model of item (1)
def v(x, P):
    if x % P == 0: return 10 ** 9
    c = 0
    while x % p == 0: x //= p; c += 1
    return c
def probe(x, prec, D):
    """depth of x mod p^prec at least D (requirement capped at the precision; nonpositive D imposes nothing)"""
    P = p ** prec
    return D <= 0 or min(v(x % P, P), prec) >= min(D, prec)
ok4 = True; ok4c = True; ctrl = 0; tot = 0
for _ in range(4000):
    prec = int(rng.integers(1, 5)); k = int(rng.integers(1, 4)); D = int(rng.integers(-1, prec + 2))
    x = int(rng.integers(0, p ** prec))
    a = probe(x, prec, D); b = probe(p ** k * x, prec + k, D + k)
    ok4 &= (a == b)
    if a != probe(p ** k * x, prec + k, D): ctrl += 1
    tot += 1
    # Teichmueller scalar of valuation h: u * p^h with u a unit
    h = int(rng.integers(0, 3)); u = int(rng.integers(1, p)); s_ = u * p ** h
    big = prec + 3
    Dp = int(rng.integers(-1, big + 1))     # x probed at depth Dp
    Dn = int(rng.integers(-1, big + 1))     # required depth for the multiple
    if probe(x, big + h, Dp) and Dp >= Dn - h:
        ok4 &= probe(s_ * x, big + h, Dn)
    if probe(s_ * x, big + h, Dn) and Dp <= Dn - h and Dn < big:
        ok4c &= probe(x, big + h, Dp)
check("4 DVR model: x through m digits at D <=> p^k x through m+k digits at D+k (4000 cases)", ok4)
check("4 Teichmueller multiple: probe at d' with rd' >= rd - h implies the multiple's probe; division gives the converse", ok4c)
check("4 control: without the shift by k the equivalence fails", ctrl > 0, f"{ctrl}/{tot} differ")

# ---- 5. transport between centers
ok5 = True; gaps = []
for _ in range(2000):
    lo = rng.uniform(1, p - 0.01); hi = rng.uniform(lo, min(p, lo + 2)); d = rng.uniform(-3, 3); s = rng.uniform(-3, 3)
    rs = np.linspace(lo, hi, 101)
    ok5 &= np.min(rs * d) <= np.min(rs * (d - s)) + np.max(rs * s) + 1e-12
    # converse direction on the same cell
    ok5 &= np.min(rs * (d - s)) <= np.min(rs * d) + np.max(-rs * s) + 1e-12
    gaps.append(np.min(rs * (d - s)) + np.max(rs * s) - np.min(rs * d))
# refinement: on cells of width eps the total gap integrated over the shell is O(eps)
def gap_on_mesh(eps, d=1.3, s=0.7):
    edges = np.arange(1, p + eps, eps); g = 0
    for a, b in zip(edges[:-1], edges[1:]):
        rs = np.linspace(a, min(b, p), 11)
        g += (np.min(rs * (d - s)) + np.max(rs * s) - np.min(rs * d)) * (min(b, p) - a)
    return g
gm = [gap_on_mesh(e) for e in (0.5, 0.05, 0.005)]
check("5 transport: inf_U(rd) <= inf_U(r(d-s)) + sup_U(rs), both directions", ok5)
check("5 the transport loss vanishes under refinement (linearly in the mesh)", gm[2] < gm[1] < gm[0] and abs(gm[0]/gm[1] - 10) < 0.5 and abs(gm[1]/gm[2] - 10) < 0.5, " ".join(f"{g:.4f}" for g in gm))

# ---- 6. convexity under affine motion
def joint(lam, motion, eps=None):
    reqs = [lambda r, i=i: r * motion(lam, i) for i in range(3)]
    return exact_cost(reqs) if eps is None else mesh_cost(reqs, eps)
d0, d1 = rng.uniform(-1, 2, 3), rng.uniform(-1, 2, 3)
c0, c1 = rng.uniform(-1, 1, 3), rng.uniform(-1, 1, 3)
affine = lambda lam, i: (1 - lam) * (d0[i] - c0[i]) + lam * (d1[i] - c1[i])
lams = np.linspace(0, 1, 21)
ok6 = True
for eps in (None, 0.3, 0.05):
    vals = np.array([joint(l, affine, eps) for l in lams])
    ok6 &= np.all(vals[1:-1] <= (vals[:-2] + vals[2:]) / 2 + 1e-9)
check("6 joint increment (exact and mesh-sup) convex under affine variation of d and centers", ok6)
nonaff = lambda lam, i: 2.0 * np.sin(3 * np.pi * lam) + 0.1 * i
vals = np.array([joint(l, nonaff) for l in lams])
check("6 control: a non-affine motion breaks convexity", np.any(vals[1:-1] > (vals[:-2] + vals[2:]) / 2 + 1e-6))

# ---- 7. continuity in measure
ok7 = True
for _ in range(50):
    d = rng.uniform(0.1, 2)
    E = (mid > rng.uniform(1, 6)) & (mid < rng.uniform(1, 7))
    supp2 = supp ^ E
    c1_ = exact_cost([lambda r: r * d]); c2_ = exact_cost([lambda r: r * d], support=supp2)
    ok7 &= abs(c1_ - c2_) <= m * d * np.sum(mid * w * E) * dr + 1e-9
check("7 rows agreeing off E: increments differ by at most m d_+ int_E r dLambda", ok7)

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
