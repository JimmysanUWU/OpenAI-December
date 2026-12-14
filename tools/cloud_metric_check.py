"""Round 93: AC section B3 (L2347-2656): relative laws, lem:cloud-distance,
lem:cloud-chains, thm:cloud-metric, prop:cloud-contraction, row actions.
numpy only; exact arithmetic over GF(p) for the two-chain lattice step.

1. Reflection F_AC(s) - F_CA(-s) = EX - s and (1/2) d^2 = int_0^inf (F_AC + F_CA).
2. Infimal convolution: inf_{s+t=a} [E(X-s)+ + E(Y-t)+] = E(X+Y-a)+ for the
   quantile (comonotone) coupling.  Control: the independent coupling has a
   strictly smaller tail integral somewhere.
3. Convex order: a law with the same mean and tail integrals below those of the
   comonotone sum has second moment at most ||X||+||Y|| squared, and the
   truncated tail bound of the proof holds.
4. Two chains over GF(p): adding cell (i,j) to a downset of the grid of
   a_i ^ c_j, the meet with the earlier join is (a_{i-1}^c_j) v (a_i^c_{j-1}).
   Control: three lines in a plane are not distributive.
5. Geodesic: sup over (1-u)s+ut=0 of min(s, xi+t) is u xi; mixture quantile is
   s + u xi for |s| <= L/2 when L > 4 max|xi|.
6. The integral of l: int_{-L}^{L}(F_DZ - F_DA) = L(EX_DZ - EX_DA) + (EX_DZ^2 - EX_DA^2)/2,
   and the substitution gives exactly the CN inequality with -u(1-u)d^2.
7. Joint contraction in the function model, pointwise and integrated.
8. Row actions: tail integral from Gram I + e^{-2s/lambda} g g* is within
   (lambda/2) log 2 of the empirical one; rank(g - I) = r moves at most 2r
   singular values off 1 (control: more than r can move).
"""
import numpy as np, itertools
rng = np.random.default_rng(93)
fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1
def tail(x, s): return np.maximum(x[None, :] - np.asarray(s)[:, None], 0).mean(1)

# 1
ok = True
for _ in range(100):
    X = rng.normal(size=400) * rng.uniform(0.2, 2) + rng.normal()
    s = np.linspace(-5, 5, 41)
    ok &= np.allclose(tail(X, s) - tail(-X, -s), X.mean() - s)
    grid = np.linspace(0, 12, 24001)
    half = np.trapezoid(tail(X, grid) + tail(-X, grid), grid)
    ok &= abs(half - 0.5 * (X**2).mean()) < 1e-4
check("1 reflection identity and (1/2)d^2 = int_0^inf (F_AC + F_CA)", ok)

# 2 infimal convolution = comonotone stop-loss
ok = True; ctrl = False
for _ in range(60):
    n = 200; X = np.sort(rng.normal(size=n) * 1.3); Y = np.sort(rng.exponential(size=n) - 1)
    for a in np.linspace(-3, 3, 7):
        best = min(  # piecewise linear in t: breakpoints suffice
            tail(X, [a - t])[0] + tail(Y, [t])[0] for t in np.unique(np.concatenate([Y, a - X])))
        como = np.maximum(X + Y - a, 0).mean()
        ok &= abs(best - como) < 1e-9
        ind = np.maximum(X[:, None] + Y[None, :] - a, 0).mean()   # independent coupling
        ctrl |= ind < como - 1e-3
check("2 inf over s+t=a of the two tail integrals = tail integral of the comonotone sum", ok)
check("2c control: the independent coupling has a strictly smaller tail integral", ctrl)

# 3 convex order -> second moment bound and truncated tail bound
ok = True
for _ in range(100):
    n = 240; X = np.sort(rng.normal(size=n)); Y = np.sort(rng.normal(size=n) * 0.7 + 0.3)
    S = X + Y
    k = rng.integers(2, 12); Z = S.copy()   # mean-preserving contraction: average over random blocks
    cuts = np.sort(rng.choice(np.arange(1, n), k, replace=False))
    for blk in np.split(np.arange(n), cuts): Z[blk] = S[blk].mean()
    sg = np.linspace(-6, 6, 61)
    dom = (tail(Z, sg) <= tail(S, sg) + 1e-12).all() and abs(Z.mean() - S.mean()) < 1e-12
    ok &= dom and np.sqrt((Z**2).mean()) <= np.sqrt((X**2).mean()) + np.sqrt((Y**2).mean()) + 1e-12
    for s0 in [0, 0.5, 1.5]:
        lhs = np.sqrt((np.maximum(np.abs(Z) - s0, 0)**2).mean())
        ok &= lhs <= np.sqrt((np.maximum(np.abs(X) - s0, 0)**2).mean()) + np.sqrt((Y**2).mean()) + 1e-12
check("3 tail domination + equal means -> ||Z||_2 <= ||X||_2 + ||Y||_2 and the truncated tail bound", ok)

# 4 two chains in the subspace lattice of GF(p)^n
p = 5
def rref(M):
    M = M.copy() % p; r = 0
    for c in range(M.shape[1]):
        piv = [i for i in range(r, M.shape[0]) if M[i, c]]
        if not piv: continue
        M[[r, piv[0]]] = M[[piv[0], r]]
        M[r] = M[r] * pow(int(M[r, c]), p - 2, p) % p
        for i in range(M.shape[0]):
            if i != r and M[i, c]: M[i] = (M[i] - M[i, c] * M[r]) % p
        r += 1
        if r == M.shape[0]: break
    return M[:r]
def join(U, W): return rref(np.vstack([U, W])) if len(U) + len(W) else U
def nullspace(M, n):
    R = rref(M) if len(M) else np.zeros((0, n), int)
    piv = []; 
    for row in R: piv.append(int(np.nonzero(row)[0][0]))
    free = [c for c in range(n) if c not in piv]; basis = []
    for f in free:
        v = np.zeros(n, int); v[f] = 1
        for row, pc in zip(R, piv): v[pc] = (-row[f]) % p
        basis.append(v)
    return np.array(basis, int).reshape(-1, n)
def meet(U, W, n):
    if len(U) == 0 or len(W) == 0: return np.zeros((0, n), int)
    K = nullspace(np.vstack([U, (-W) % p]).T, len(U) + len(W))
    return rref((K[:, :len(U)] @ U) % p) if len(K) else np.zeros((0, n), int)
def eq(U, W, n): return len(U) == len(W) == len(join(U, W)) if (len(U) or len(W)) else True
n = 6; ok = True; trials = 0
for _ in range(40):
    A0 = rng.integers(0, p, (n, n)); C0 = rng.integers(0, p, (n, n))
    da = sorted(rng.choice(range(1, n), 2, replace=False)); dc = sorted(rng.choice(range(1, n), 2, replace=False))
    a = [np.zeros((0, n), int)] + [rref(A0[:k]) for k in da] + [np.eye(n, dtype=int)]
    c = [np.zeros((0, n), int)] + [rref(C0[:k]) for k in dc] + [np.eye(n, dtype=int)]
    cells = [(i, j) for i in range(1, 4) for j in range(1, 4)]
    for _ in range(6):
        D = set()
        for (i, j) in cells:   # random downset
            if rng.random() < 0.5 and all((i2, j2) in D for i2 in range(1, i+1) for j2 in range(1, j+1) if (i2, j2) != (i, j)):
                D.add((i, j))
        add = [(i, j) for (i, j) in cells if (i, j) not in D and all((i2, j2) in D for i2 in range(1, i+1) for j2 in range(1, j+1) if (i2, j2) != (i, j))]
        for (i, j) in add:
            J = np.zeros((0, n), int)
            for (i2, j2) in D: J = join(J, meet(a[i2], c[j2], n))
            lhs = meet(J, meet(a[i], c[j], n), n)
            rhs = join(meet(a[i-1], c[j], n), meet(a[i], c[j-1], n))
            ok &= eq(lhs, rhs, n); trials += 1
check("4 two chains: meet of the new cell with the downset join = (a_{i-1}^c_j) v (a_i^c_{j-1}) (%d cases)" % trials, ok and trials > 100)
x, y = np.array([[1, 0]]), np.array([[0, 1]]); z = np.array([[1, 1]])
lhs = meet(x, join(y, z), 2); rhs = join(meet(x, y, 2), meet(x, z, 2))
check("4c control: three lines in a plane break distributivity", len(lhs) == 1 and len(rhs) == 0)

# 5 geodesic formulas
ok = True
for _ in range(200):
    u = rng.uniform(0.05, 0.95); xi = rng.normal() * 2
    s = np.linspace(-20, 20, 400001); t = -(1 - u) * s / u
    ok &= abs(np.minimum(s, xi + t).max() - u * xi) < 1e-3
    L = 4.5 * abs(xi) + 1; r = rng.uniform(0.25, 0.75); sr = -L + 2 * L * r
    # mixture of U[-L,L] (weight 1-u) and U[-L+xi, L+xi] (weight u): solve CDF = r
    grid = np.linspace(-L - abs(xi), L + abs(xi), 200001)
    cdf = (1 - u) * np.clip((grid + L) / (2 * L), 0, 1) + u * np.clip((grid + L - xi) / (2 * L), 0, 1)
    ok &= abs(grid[np.searchsorted(cdf, r)] - (sr + u * xi)) < 1e-3
check("5 sup min = u xi; mixture quantile = s + u xi on the middle half of the ranks", ok)

# 6 integral of l and the CN substitution
ok = True
for _ in range(100):
    Xz = rng.normal(size=300) + 0.4; Xa = rng.normal(size=300) * 0.6 - 0.2
    L = 4 * max(np.abs(Xz).max(), np.abs(Xa).max())
    s = np.linspace(-L, L, 40001)
    I = np.trapezoid(tail(Xz, s) - tail(Xa, s), s)
    ok &= abs(I - (L * (Xz.mean() - Xa.mean()) + 0.5 * ((Xz**2).mean() - (Xa**2).mean()))) < 1e-3
    # substitution: with J(D) = L c + (dDZ^2 - dDA^2)/2, J(I) <= (1-u)J(A) + uJ(C), dIA = u dAC
    u = rng.uniform(0.1, 0.9); dAZ, dCZ, dAC = rng.uniform(0.1, 3, 3); dIZ2 = rng.uniform(0, 10)
    lhs = 0.5 * (dIZ2 - (u * dAC)**2); rhs = (1 - u) * 0.5 * dAZ**2 + u * 0.5 * (dCZ**2 - dAC**2)
    cn = (1 - u) * dAZ**2 + u * dCZ**2 - u * (1 - u) * dAC**2
    ok &= (lhs <= rhs + 1e-12) == (dIZ2 <= cn + 1e-12)
check("6 int of l over [-L,L] identity; the substitution is exactly the CN inequality", ok)

# 7 joint contraction in the function model
ok = True
for _ in range(200):
    a, b, c, d = rng.normal(size=(4, 300)) * rng.uniform(0.3, 2, (4, 1))
    F = lambda P, Q, s: np.maximum(P, Q - s).mean() - P.mean()
    for s in np.linspace(-3, 3, 13):
        ok &= F(np.maximum(a, b), np.maximum(c, d), s) + F(np.minimum(a, b), np.minimum(c, d), s) <= F(a, c, s) + F(b, d, s) + 1e-12
    ok &= ((np.maximum(a, b) - np.maximum(c, d))**2 + (np.minimum(a, b) - np.minimum(c, d))**2 <= (a - c)**2 + (b - d)**2 + 1e-12).all()
check("7 joint contraction: tail integrals and squared distances (function model)", ok)

# 8 row actions
ok = True
for _ in range(30):   # the Gram determinant factors over singular values (moderate scale)
    dd = 8; g = rng.normal(size=(dd, dd)); c = np.exp(rng.uniform(-3, 3))
    sig = np.linalg.svd(g, compute_uv=False)
    ok &= abs(np.linalg.slogdet(np.eye(dd) + c * g @ g.T)[1] - np.log1p(c * sig**2).sum()) < 1e-8
for lam in [0.3, 0.1, 0.03, 0.003]:
    for _ in range(30):   # stable form: (lambda/2d) sum log(1 + e^{2(l_i - s)/lambda}), l_i = lambda log sigma_i
        ls = rng.normal(size=8) * rng.uniform(0.2, 2)
        for s_ in np.linspace(-3, 3, 13):
            vol = lam / 2 * np.logaddexp(0, 2 * (ls - s_) / lam).mean()
            emp = np.maximum(ls - s_, 0).mean()
            ok &= -1e-12 <= vol - emp <= lam / 2 * np.log(2) + 1e-12
check("8a row action: Gram volume within (lambda/2) log 2 of the empirical tail integral", ok)
ok = True; ctrl = False
for _ in range(200):
    dd = 12; r = rng.integers(1, 4)
    K = rng.normal(size=(dd, r)) @ rng.normal(size=(r, dd))
    sig = np.linalg.svd(np.eye(dd) + K, compute_uv=False)
    moved = (np.abs(sig - 1) > 1e-8).sum()
    ok &= moved <= 2 * r; ctrl |= moved > r
check("8b rank(g-I) = r moves at most 2r singular values off 1 (o(d) when r = o(d))", ok)
check("8c control: more than r can move, so the bound needs 2r", ctrl)
print("ALL PASS" if fails == 0 else "FAILS: %d" % fails)
