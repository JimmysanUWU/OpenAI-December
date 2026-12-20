#!/usr/bin/env python3
"""Round 68: RH §§6.24-6.25 (inside Prop 6.123's proof): multiplication by sections with prescribed divisors
and testing vanishing by evaluation at points. Classical algebraic geometry on E^g, checked concretely.

 S1. (6.86): for A > 0 and primitive integral v_i orthogonal for A^{-1}, a_i = (v_i^t A^{-1} v_i)^{-1}:
     A = sum a_i v_i v_i^t and b prod a_i = det A with b = det(v)^2;
 S2. the isogeny y -> (v_i^t y) of E^g has degree det(V)^2 = b (kernel count on E[N]^g = (Z/N)^{2g});
 S3. multiplier b prod (n a_i - m0)/n^g -> det A;
 S4. Riemann-Roch on an actual elliptic curve: for the line O(N.O) the orders of vanishing of sections at a
     point P are {0, ..., N-2} together with N-1, or with N exactly when N.P ~ N.O (P of order dividing N);
     this is the "possible difference of one at the last index";
 S5. Lemma 6.125's grid: more than 2gc/eps points with jets of length floor(eps n / g) exceed the degree nc
     for large n, while using only Taylor orders < eps n;
 S6. weighted order (Def 6.126) is additive on products (lowest-weight forms multiply in a domain).
"""
import itertools, math, random
from fractions import Fraction as Fr
random.seed(68)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

def det(M):
    n = len(M); m = [[Fr(x) for x in r] for r in M]; d = Fr(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if m[r][c] != 0), None)
        if piv is None: return Fr(0)
        if piv != c: m[c], m[piv] = m[piv], m[c]; d = -d
        d *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            for cc in range(c, n): m[r][cc] -= f * m[c][cc]
    return d
def inv(M):
    n = len(M); m = [[Fr(x) for x in r] + [Fr(int(i == j)) for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        piv = next(r for r in range(c, n) if m[r][c] != 0)
        m[c], m[piv] = m[piv], m[c]
        p = m[c][c]; m[c] = [x / p for x in m[c]]
        for r in range(n):
            if r != c and m[r][c] != 0:
                f = m[r][c]; m[r] = [x - f * y for x, y in zip(m[r], m[c])]
    return [r[n:] for r in m]
def mv(M, v): return [sum(a * b for a, b in zip(r, v)) for r in M]
def dot(u, v): return sum(a * b for a, b in zip(u, v))

# S1, S3
good1 = good3 = True
for _ in range(200):
    g = random.randint(1, 4)
    B = [[Fr(random.randint(-3, 3)) for _ in range(g)] for _ in range(g)]
    A = [[sum(B[k][i] * B[k][j] for k in range(g)) + (Fr(random.randint(1, 4)) if i == j else 0) for j in range(g)] for i in range(g)]
    Ai = inv(A)
    # start from a random integral frame and orthogonalize for A^{-1}
    vs = []
    for i in range(g):
        while True:
            v = [Fr(random.randint(-3, 3)) for _ in range(g)]
            for u in vs:
                v = [a - dot(v, mv(Ai, u)) / dot(u, mv(Ai, u)) * b for a, b in zip(v, u)]
            if any(x != 0 for x in v): break
        den = 1
        for x in v: den = den * x.denominator // math.gcd(den, x.denominator)
        v = [x * den for x in v]; gg = 0
        for x in v: gg = math.gcd(gg, int(x))
        v = [x / gg for x in v]
        vs.append(v)
    V = [[vs[j][i] for j in range(g)] for i in range(g)]
    if det(V) == 0: continue
    a = [1 / dot(v, mv(Ai, v)) for v in vs]
    S = [[sum(a[k] * vs[k][i] * vs[k][j] for k in range(g)) for j in range(g)] for i in range(g)]
    b = det(V) ** 2
    if S != A or b * math.prod(a) != det(A): good1 = False
    n = 10 ** 12
    lim = b * math.prod(n * x - 7 for x in a) / Fr(n) ** g     # exact
    # relative error is about m0 * sum 1/(n a_i); a_i can be ~1e-9 for long primitive v_i, so bound it that way
    if abs(lim / det(A) - 1) > 2 * 7 * sum(1 / (n * x) for x in a): good3 = False
check("S1: A = sum a_i [v_i] and b prod a_i = det A for primitive A^{-1}-orthogonal frames (200 cases, exact)", good1)
check("S3: b prod (n a_i - m0)/n^g -> det A, relative error <= 2 m0 sum 1/(n a_i)", good3)

# S2 isogeny degree via kernel on E[N]^g ~ (Z/N)^{2g}: M acts on each of the two coordinates
def kernel_size(M, N):
    g = len(M); cnt = 0
    for y in itertools.product(range(N), repeat=g):
        if all(sum(M[i][j] * y[j] for j in range(g)) % N == 0 for i in range(g)): cnt += 1
    return cnt
good = True
for _ in range(40):
    g = random.randint(1, 2)
    M = [[random.randint(-3, 3) for _ in range(g)] for _ in range(g)]
    d = int(det(M))
    if d == 0: continue
    N = abs(d) * random.choice([1, 2])
    k1 = kernel_size(M, N)           # kernel on (Z/N)^g
    if k1 ** 2 != d * d: good = False  # E[N] = (Z/N)^2, so kernel on E^g[N] is k1^2 = deg
check("S2: degree of y -> My on E^g is det(M)^2 (kernel counted on E[N]^g)", good)

# S4 Riemann-Roch orders on y^2 = x^3 + 1 (torsion Z/6) and y^2 = x^3 - 2 (P = (3,5) of infinite order)
def series_y(xP, yP, a, b, prec):
    """y as a power series in t = x - xP near P with y(P) = yP != 0: y^2 = f(xP + t)"""
    # f(xP+t) coefficients
    f = [xP ** 3 + a * xP + b, 3 * xP ** 2 + a, 3 * xP, 1] + [0] * prec
    f = [Fr(c) for c in f[:prec]]
    y = [Fr(0)] * prec; y[0] = Fr(yP)
    for k in range(1, prec):
        s = sum(y[i] * y[k - i] for i in range(1, k))
        y[k] = (f[k] - s) / (2 * y[0])
    return y
def smul(u, v, prec):
    w = [Fr(0)] * prec
    for i, a in enumerate(u):
        if a == 0: continue
        for j in range(prec - i):
            w[i + j] += a * v[j]
    return w
def orders(N, xP, yP, a, b):
    """vanishing orders at P of the sections of O(N.O): basis x^i y^e with 2i+3e <= N"""
    prec = N + 3
    X = [Fr(xP), Fr(1)] + [Fr(0)] * (prec - 2)
    Y = series_y(xP, yP, a, b, prec)
    basis = []
    for i in range(N + 1):
        for e in (0, 1):
            if 2 * i + 3 * e <= N:
                s = [Fr(1)] + [Fr(0)] * (prec - 1)
                for _ in range(i): s = smul(s, X, prec)
                if e: s = smul(s, Y, prec)
                basis.append(s)
    assert len(basis) == max(N, 1)
    # orders: dimension of the subspace vanishing to order >= j, via rank of the first j coefficients
    def rank(rows):
        m = [r[:] for r in rows]; rk = 0
        if not m or not m[0]: return 0
        for c in range(len(m[0])):
            piv = next((r for r in range(rk, len(m)) if m[r][c] != 0), None)
            if piv is None: continue
            m[rk], m[piv] = m[piv], m[rk]
            for r in range(len(m)):
                if r != rk and m[r][c] != 0:
                    f = m[r][c] / m[rk][c]; m[r] = [x - f * y for x, y in zip(m[r], m[rk])]
            rk += 1
        return rk
    dims = [len(basis) - rank([s[:j] for s in basis]) if j > 0 else len(basis) for j in range(N + 2)]
    return sorted(j for j in range(N + 1) if dims[j] > dims[j + 1])
res = {}
for N in range(2, 9):
    o_tors = orders(N, 0, 1, 0, 1)        # P = (0,1) has order 3 on y^2 = x^3 + 1
    o_free = orders(N, 3, 5, 0, -2)       # P = (3,5) infinite order on y^2 = x^3 - 2
    exp_free = list(range(N - 1)) + [N - 1]
    exp_tors = list(range(N - 1)) + [N if N % 3 == 0 else N - 1]
    res[N] = (o_tors == exp_tors, o_free == exp_free)
check("S4: orders at a non-torsion point are 0..N-1 (N = 2..8)", all(r[1] for r in res.values()))
check("S4: at a point of order 3 the last order jumps to N exactly when 3 | N (N = 2..8)", all(r[0] for r in res.values()))

# S5 grid count
good = True
for g in [1, 2, 3]:
    for c in [1, 3, 7]:
        for eps in [0.5, 0.1, 0.03]:
            pts = math.floor(2 * g * c / eps) + 1
            n = 10 ** 6
            total = pts * math.floor(eps * n / g)
            if not (total > n * c and math.floor(eps * n / g) * g <= eps * n): good = False
check("S5: > 2gc/eps grid points with jets of length floor(eps n/g) exceed degree nc, orders < eps n", good)

# S6 weighted order additive
def word(poly, gam):
    return min(sum(gi * ji for gi, ji in zip(gam, mono)) for mono, c in poly.items() if c)
def pm(f, g):
    h = {}
    for a, c in f.items():
        for b, e in g.items():
            m = tuple(x + y for x, y in zip(a, b)); h[m] = h.get(m, 0) + c * e
    return {m: c for m, c in h.items() if c}
good = True
for _ in range(2000):
    d = random.randint(1, 3); gam = [random.choice([1, 2, random.uniform(0.3, 3)]) for _ in range(d)]
    def rp():
        return {tuple(random.randint(0, 4) for _ in range(d)): random.randint(-3, 3) or 1 for _ in range(random.randint(1, 5))}
    f, g = rp(), rp(); fg = pm(f, g)
    if fg and abs(word(fg, gam) - word(f, gam) - word(g, gam)) > 1e-9: good = False
check("S6: weighted order additive on products (2000 random polynomials, real weights)", good)
# S7 (§6.26, (6.91)): det(A - s[v] - t[v']) is affine in s and in t, mixed coefficient k0 = det A * Gram_{A^{-1}}(v, v'),
#     and |U(s)|+|V(t)|-|U(s)+V(t)| (ranks w(det A - det(...))) is exactly w k0 s t
good = True
for _ in range(300):
    g = random.randint(2, 4)
    B = [[Fr(random.randint(-3, 3)) for _ in range(g)] for _ in range(g)]
    A = [[sum(B[k][i] * B[k][j] for k in range(g)) + (Fr(random.randint(1, 5)) if i == j else 0) for j in range(g)] for i in range(g)]
    v = [Fr(random.randint(-2, 2)) for _ in range(g)]; vp = [Fr(random.randint(-2, 2)) for _ in range(g)]
    s_, t_ = Fr(random.randint(0, 5), 7), Fr(random.randint(0, 5), 11)
    D = lambda s, t: det([[A[i][j] - s * v[i] * v[j] - t * vp[i] * vp[j] for j in range(g)] for i in range(g)])
    Ai = inv(A)
    G = [[dot(x, mv(Ai, y)) for y in (v, vp)] for x in (v, vp)]
    k0 = det(A) * (G[0][0] * G[1][1] - G[0][1] ** 2)
    mixed = D(0, 0) - D(s_, 0) - D(0, t_) + D(s_, t_)
    if mixed != k0 * s_ * t_: good = False
    # affine in s: second difference zero
    if D(2 * s_, t_) - 2 * D(s_, t_) + D(0, t_) != 0: good = False
check("S7: det(A - s[v] - t[v']) affine in each variable; mixed term = det A * Gram det * s t (exact)", good)
# independence of primitive v, v' whose sum is primitive
def prim(u): 
    gg = 0
    for x in u: gg = math.gcd(gg, abs(x))
    return gg == 1
good = all(not (prim(v) and prim([a + b for a, b in zip(v, w)]) and w in (v, [-x for x in v]))
           for v in [[random.randint(-3, 3) for _ in range(3)] for _ in range(300)] for w in [v, [-x for x in v]])
check("S7: v' = +-v is excluded when v, v', v+v' are all primitive", good)
# S8 monomial divisibility (6.93)
good = True
for _ in range(2000):
    N = random.randint(1, 50); a, b = Fr(random.randint(1, 20), 10), Fr(random.randint(1, 20), 10)
    Tp = a + b + Fr(random.randint(0, 5), 10)
    for al in range(0, int(N * Tp) + 3):
        be = max(0, math.ceil(N * Tp) - al)
        if al + be >= N * Tp and not (al >= N * a or be >= N * b): good = False
check("S8: every f1^alpha f2^beta with alpha+beta >= N T' (a+b <= T') is divisible by f1^{Na} or f2^{Nb}", good)
# S9 upper and lower area estimates
T = 1.0
for mesh in [10, 100, 1000]:
    up = sum((1 / mesh) * (T - i / mesh) for i in range(mesh))
    lo = sum((1 / mesh) * (T - (i + 1) / mesh) for i in range(mesh))
check("S9: strip upper sums and staircase unions both -> T^2/2 (%.5f, %.5f)" % (up, lo), abs(up - 0.5) < 1e-3 and abs(lo - 0.5) < 1e-3)
# S10 simultaneous splitting: coordinates with levels (alpha, beta) of density k'; a coordinate is excluded
# by U'_a + V'_b iff alpha < a and beta < b; excluded by all conditions in a list = union of rectangles
random.seed(610)
pts = [(random.uniform(0, 2), random.uniform(0, 2)) for _ in range(200000)]
conds = [(a / 10, (8 - a) / 10) for a in range(1, 8)]          # a + b = 0.8 = T'
excl = sum(1 for (x, y) in pts if any(x < a and y < b for a, b in conds)) / len(pts) * 4
area = 0.0
xs = sorted(set([0.0] + [a for a, b in conds]))
for i in range(len(xs) - 1):
    x0, x1 = xs[i], xs[i + 1]
    area += (x1 - x0) * max(b for a, b in conds if a >= x1)
check("S10: excluded coordinates = k' * area of the union of rectangles (MC %.4f vs %.4f; triangle 0.32)" % (excl, area),
      abs(excl - area) < 0.01)

print("ALL PASS" if ok else "SOME FAIL")
