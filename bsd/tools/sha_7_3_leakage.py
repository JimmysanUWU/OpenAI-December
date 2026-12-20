"""Round 169: Sha §7.3.7 (imported by BSD as [34, Section 7.3.7] 8 times, and within [34, Section 7.3] ~25 times):
leakage, approximately commutative squares, grading, integrated and truncated leakage, truncated distance, clipping.

Exact linear algebra over F_2 (dimensions <= 5). Flags are chains with real scores; X[t] = the cut of scores > t.
Checks:
 1. Def 7.24: r(fA|B) = |fA + B| - |B| = |A| - |A n f^-1 B|; D_f(A,B) = rho(fA,B) + k_f - |A n ker f| + e_f; rho(fA,B) + e_f <= D_f
    <= rho(fA,B) + 2 e_f; both leakages unchanged under (f^T, B^perp, A^perp).
 2. joint submodularity of r and D on the product lattice.
 3. approximately commutative squares: D_g(uA, vB) <= D_f(A,B) + 2s + 2e_g with s = rank(gu - vf); and the dual form
    D_f(u^-1 A', v^-1 B') <= D_g(A', B') + 2s + 2e_f.
 4. Def 7.25 grading by ordered summands: |gr A| = |A|; neither leakage increases under grading for componentwise f;
    rho(A, gr A) <= 2 sum_j r(E_j A | A) with summands labelled by bit strings.
 5. integrated leakage (Def 7.26): independent of the interval, 1-Lipschitz in each flag for d1, L_f(X,X) = d1(fX, X)/2
    for automorphisms; truncated leakage (Def 7.27) <= c rank f, composition L_gf <= L_f + L_g.
 6. truncated distance (Def 7.29): the sum of the two truncated leakages of the identity equals int min{c, |x-y|} dmu
    (pair law by inclusion-exclusion), the triangle inequality; clipping (Def 7.30): d1(C_Z X, C_Z Y) <= d_{1,c}(X, Y).
"""
import itertools, random
import numpy as np
random.seed(169); rng = np.random.default_rng(169)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)

def basis(vecs):
    out = []
    for v in vecs:
        for b in out: v = min(v, v ^ b)
        if v: out.append(v)
    return out
def dim(U): return len(basis(list(U)))
def span(U):
    S = {0}
    for v in basis(list(U)): S |= {s ^ v for s in S}
    return frozenset(S)
def plus(U, W): return span(list(U) + list(W))
def meet(U, W): return frozenset(U) & frozenset(W)
def rho(U, W): return dim(plus(U, W)) - dim(meet(U, W))
def app(M, x, n):  # M: list of images of basis vectors e_0..e_{n-1}
    y = 0
    for i in range(n):
        if x >> i & 1: y ^= M[i]
    return y
def img(M, A, n): return span([app(M, x, n) for x in A])
def pre(M, B, n): return frozenset(x for x in range(2**n) if app(M, x, n) in B)
def rk(M, n): return dim([app(M, 1 << i, n) for i in range(n)])
def ker(M, n): return pre(M, frozenset({0}), n)
def rsub(n): return span([random.getrandbits(n) for _ in range(random.randint(0, n))])
def rmap(n, m): return [random.getrandbits(m) for _ in range(n)]
def compose(G, F, n, m):  # G o F, F: n -> m
    return [app(G, F[i], m) for i in range(n)]
def transpose(M, n, m):  # M: F_2^n -> F_2^m given by columns; transpose: F_2^m -> F_2^n
    return [sum(((M[i] >> j) & 1) << i for i in range(n)) for j in range(m)]
def perp(U, n): return frozenset(x for x in range(2**n) if all(bin(x & u).count("1") % 2 == 0 for u in U))
def r_leak(M, A, B, n): return dim(plus(img(M, A, n), B)) - dim(B)
def D_leak(M, A, B, n, m):
    k = dim(ker(M, n)); e = k + (m - rk(M, n))
    return 2*r_leak(M, A, B, n) + dim(B) - dim(A) + k + e
ok1 = True
for _ in range(1500):
    n, m = random.randint(1, 4), random.randint(1, 4); M = rmap(n, m); A, B = rsub(n), rsub(m)
    r = r_leak(M, A, B, n)
    ok1 &= r == dim(A) - dim(meet(A, pre(M, B, n)))
    k = dim(ker(M, n)); e = k + m - rk(M, n); D = D_leak(M, A, B, n, m)
    ok1 &= D == rho(img(M, A, n), B) + k - dim(meet(A, ker(M, n))) + e
    ok1 &= rho(img(M, A, n), B) + e <= D <= rho(img(M, A, n), B) + 2*e
    Mt = transpose(M, n, m); Bp, Ap = perp(B, m), perp(A, n)
    ok1 &= r_leak(Mt, Bp, Ap, m) == r and D_leak(Mt, Bp, Ap, m, n) == D
report("Def 7.24 formulas, bounds and duality under (f^T, B^perp, A^perp) (1500 cases)", ok1)

ok2 = True
for _ in range(1500):
    n, m = random.randint(1, 4), random.randint(1, 4); M = rmap(n, m)
    A1, A2, B1, B2 = rsub(n), rsub(n), rsub(m), rsub(m)
    for L in (lambda A, B: r_leak(M, A, B, n), lambda A, B: D_leak(M, A, B, n, m)):
        ok2 &= L(plus(A1, A2), plus(B1, B2)) + L(meet(A1, A2), meet(B1, B2)) <= L(A1, B1) + L(A2, B2)
report("joint submodularity of both leakages", ok2)

ok3 = True; tight = 0; no_s = 0
for _ in range(1500):
    n, m, n2, m2 = [random.randint(1, 3) for _ in range(4)]
    f, u, v, g = rmap(n, m), rmap(n, n2), rmap(m, m2), rmap(n2, m2)
    gu = compose(g, u, n, n2); vf = compose(v, f, n, m)
    s = rk([a ^ b for a, b in zip(gu, vf)], n)
    eg = dim(ker(g, n2)) + m2 - rk(g, n2)      # e = kernel length + cokernel length
    ef = dim(ker(f, n)) + m - rk(f, n)
    A, B = rsub(n), rsub(m)
    lhs = D_leak(g, img(u, A, n), img(v, B, m), n2, m2); rhs = D_leak(f, A, B, n, m) + 2*s + 2*eg
    ok3 &= lhs <= rhs; tight += lhs == rhs; no_s += lhs > D_leak(f, A, B, n, m) + 2*eg
    A2, B2 = rsub(n2), rsub(m2)
    ok3 &= D_leak(f, pre(u, A2, n), pre(v, B2, m), n, m) <= D_leak(g, A2, B2, n2, m2) + 2*s + 2*ef
report("approximately commutative squares, both directions (1500 squares, %d tight)" % tight, ok3)
report("control: dropping the 2s term breaks the square bound (%d of 1500)" % no_s, no_s > 0)

# 4. grading by ordered summands: V = V_0 (+) V_1 (+) V_2 (+) V_3, each of dimension 1, bit labels 00, 01, 10, 11
ok4 = True
def gr(A, dims):
    """grading by ordered summands with given dimensions (summand i occupies a block of bits)"""
    offs = np.cumsum([0] + dims); comps = []
    for i in range(len(dims)):
        hi_mask = sum(((1 << dims[j]) - 1) << offs[j] for j in range(i, len(dims)))
        lo_mask = ((1 << offs[-1]) - 1) ^ hi_mask
        Vi_mask = ((1 << dims[i]) - 1) << offs[i]
        sub = [a for a in A if a & lo_mask == 0]
        comps += [a & Vi_mask for a in sub]
    return span(comps)
for _ in range(600):
    dims = [1, 1, 1, 1]; n = 4
    # componentwise map: diagonal with a random 0/1 on each summand
    diag = [random.randint(0, 1) for _ in range(4)]
    f = [(1 << i) if diag[i] else 0 for i in range(4)]
    A, B = rsub(n), rsub(n)
    gA, gB = gr(A, dims), gr(B, dims)
    ok4 &= dim(gA) == dim(A)
    ok4 &= r_leak(f, gA, gB, n) <= r_leak(f, A, B, n) and D_leak(f, gA, gB, n, n) <= D_leak(f, A, B, n, n)
    # E_j: projection onto the summands whose j-th bit (of the 2-bit label, j = 1 most significant) is zero
    E1 = [(1 << i) if ((i >> 1) & 1) == 0 else 0 for i in range(4)]
    E2 = [(1 << i) if (i & 1) == 0 else 0 for i in range(4)]
    ok4 &= rho(A, gA) <= 2*(r_leak(E1, A, A, n) + r_leak(E2, A, A, n))
report("grading: lengths kept, leakages do not increase, rho(A, gr A) <= 2 sum_j r(E_j A | A) (600 cases)", ok4)

# flags: list of (subspace, score), chain increasing in subspace with decreasing scores; X[t] = largest cut with score > t
def rand_flag(n):
    vs = [random.getrandbits(n) for _ in range(n + 2)]; ch = []; cur = []
    for v in vs:
        nb = basis(cur + [v])
        if len(nb) > len(cur): cur = nb; ch.append(span(cur))
    full = span([1 << i for i in range(n)])
    if not ch or ch[-1] != full: ch.append(full)
    sc = sorted(rng.uniform(-3, 3, len(ch)), reverse=True)
    return list(zip(ch, sc))
def cut(X, t):
    best = frozenset({0})
    for C, s in X:
        if s > t: best = C
    return best
def push(M, X, n): return [(img(M, C, n), s) for C, s in X]
def integrate(fn, pts):
    pts = sorted(set(pts)); tot = 0.0
    for a, b in zip(pts, pts[1:]): tot += fn((a + b)/2)*(b - a)
    return tot
def scores(*Fs, c=0.0):
    out = []
    for F in Fs:
        for _, s in F: out += [s, s - c, s + c]
    return out
def d1(X, Y): return integrate(lambda t: rho(cut(X, t), cut(Y, t)), scores(X, Y) + [-10, 10])
def Lf(M, X, Y, n): return integrate(lambda t: r_leak(M, cut(X, t), cut(Y, t), n), scores(X, Y) + [-10, 10])
def Ltr(M, X, Y, n, c):
    return integrate(lambda t: dim(plus(img(M, cut(X, t), n), plus(cut(Y, t), img(M, cut(X, t + c), n)))) -
                     dim(plus(cut(Y, t), img(M, cut(X, t + c), n))), scores(X, Y, c=c) + [-10, 10])
ok5 = True
for _ in range(300):
    n, m = random.randint(1, 3), random.randint(1, 3); M = rmap(n, m)
    X, X2, Y = rand_flag(n), rand_flag(n), rand_flag(m)
    a = Lf(M, X, Y, n)
    ok5 &= abs(a - integrate(lambda t: r_leak(M, cut(X, t), cut(Y, t), n), scores(X, Y) + [-20, 20])) < 1e-9
    ok5 &= abs(Lf(M, X, Y, n) - Lf(M, X2, Y, n)) <= d1(X, X2) + 1e-9
    c = rng.uniform(0, 3)
    ok5 &= Ltr(M, X, Y, n, c) <= c*rk(M, n) + 1e-9
    # automorphism: L_f(X, X) = d1(fX, X)/2
    while True:
        P = rmap(n, n)
        if rk(P, n) == n: break
    ok5 &= abs(Lf(P, X, X, n) - d1(push(P, X, n), X)/2) < 1e-9
    # composition of truncated leakages
    k = random.randint(1, 3); G = rmap(m, k); Z = rand_flag(k)
    GF = compose(G, M, n, m)
    ok5 &= Ltr(GF, X, Z, n, c) <= Ltr(M, X, Y, n, c) + Ltr(G, Y, Z, m, c) + 1e-9
report("integrated leakage: interval-free, 1-Lipschitz for d1, L(X,X) = d1(fX,X)/2; truncated <= c rank f, composition", ok5)

def pairlaw(X, Y):
    """joint masses of score pairs from |X_i n Y_j| by inclusion-exclusion over the two chains"""
    xs = [s for _, s in X]; ys = [s for _, s in Y]; out = []
    for i in range(len(X)):
        for j in range(len(Y)):
            def cnt(a, b): return dim(meet(X[a][0], Y[b][0])) if a >= 0 and b >= 0 else 0
            mass = cnt(i, j) - cnt(i - 1, j) - cnt(i, j - 1) + cnt(i - 1, j - 1)
            if mass: out.append((xs[i], ys[j], mass))
    return out
def d1c(X, Y, c): return sum(m*min(c, abs(x - y)) for x, y, m in pairlaw(X, Y))
ident = lambda n: [1 << i for i in range(n)]
ok6 = True
for _ in range(300):
    n = random.randint(1, 3); X, Y, W = rand_flag(n), rand_flag(n), rand_flag(n); c = rng.uniform(0.1, 3)
    I = ident(n)
    via_leak = Ltr(I, X, Y, n, c) + Ltr(I, Y, X, n, c)
    ok6 &= abs(via_leak - d1c(X, Y, c)) < 1e-9
    ok6 &= abs(d1(X, Y) - d1c(X, Y, 100.0)) < 1e-9
    ok6 &= d1c(X, W, c) <= d1c(X, Y, c) + d1c(Y, W, c) + 1e-9
    # clipping around Z: C_Z(X)[t] = (X[t] + (Z - c/2)[t]) n (Z + c/2)[t], (Z + a)[t] = Z[t - a]
    Zf = rand_flag(n)
    def CZ(Xf):
        return lambda t: meet(plus(cut(Xf, t), cut(Zf, t + c/2)), cut(Zf, t - c/2))
    pts = scores(X, Y, Zf, c=c) + [s + c/2 for _, s in Zf] + [s - c/2 for _, s in Zf] + [-10, 10]
    cx, cy = CZ(X), CZ(Y)
    dclip = integrate(lambda t: rho(cx(t), cy(t)), pts)
    ok6 &= dclip <= d1c(X, Y, c) + 1e-9
report("truncated distance = sum of the two truncated leakages of the identity; triangle inequality; clipping contracts to d_{1,c}", ok6)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
