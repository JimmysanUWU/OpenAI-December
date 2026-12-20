"""Round 152: BSD Def 13.1 (dual jets at a point) on actual elliptic curves over F_p, plus §12.14 bookkeeping.

For L = O(b O) on E: y^2 = x^3 + A x + B over F_p, H^0 = span{x^i y^j : j in {0,1}, 2i + 3j <= b} (dimension b for
b >= 1). At an affine point P with y_P != 0 the local parameter is t = x - x_P, and y is a power series in t. The
jet map of order < k sends f to its first k Taylor coefficients in t.
Checks:
 1. Def 13.1's separation: for P != Q (not 2-torsion) and k + l < b, the joint jet map to J_P^k + J_Q^l has full
    rank k + l, so the dual jets have zero intersection.
 2. The equality case: for k + l = b the rank is k + l - 1 exactly when kP + lQ = O in the group law, and k + l
    otherwise (Riemann-Roch: L(bO - kP - lQ) has degree 0). In particular b = 2, Q = -P gives coinciding dual
    evaluation lines, the paper's example with L = O(P + Q) = O(2O).
 3. Hence for 2k < b the dual jets at kP determine P (any nonzero subspace meets no other point's jets).
 4. §12.14: the real pairing Re(s conj(e_j)) of a quaternion s with the basis 1, i, j, ij gives its coordinates.
"""
import random
import numpy as np
random.seed(152)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1

def inv(a, p): return pow(a % p, p - 2, p)
def rank_mod(M, p):
    M = [[v % p for v in r] for r in M]; rk = 0; nc = len(M[0]) if M else 0
    for c in range(nc):
        piv = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; iv = inv(M[rk][c], p)
        M[rk] = [v*iv % p for v in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c]:
                f = M[i][c]; M[i] = [(a - f*b) % p for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk
def points(A, B, p):
    pts = []
    for x in range(p):
        r = (x**3 + A*x + B) % p
        for y in range(p):
            if y*y % p == r: pts.append((x, y))
    return pts
def add(P, Q, A, p):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and (y1 + y2) % p == 0: return None
    if P == Q: lam = (3*x1*x1 + A) * inv(2*y1, p) % p
    else: lam = (y2 - y1) * inv(x2 - x1, p) % p
    x3 = (lam*lam - x1 - x2) % p
    return (x3, (lam*(x1 - x3) - y1) % p)
def mul(k, P, A, p):
    R = None
    for _ in range(k): R = add(R, P, A, p)
    return R
def series_y(P, A, B, p, n):
    """power series of y at P in t = x - x_P, n terms, by Newton on y^2 = f(x_P + t)"""
    x0, y0 = P
    f = [(x0**3 + A*x0 + B) % p, (3*x0*x0 + A) % p, (3*x0) % p, 1] + [0]*n
    f = f[:n]
    y = [y0] + [0]*(n - 1)
    for m in range(1, n):
        # coefficient m of y^2 must equal f[m]: 2 y0 y_m + sum_{i=1}^{m-1} y_i y_{m-i} = f[m]
        s = sum(y[i]*y[m - i] for i in range(1, m)) % p
        y[m] = (f[m] - s) * inv(2*y0, p) % p
    return y
def mulser(a, b, p, n):
    c = [0]*n
    for i, ai in enumerate(a):
        if ai == 0: continue
        for j, bj in enumerate(b[:n - i]):
            c[i + j] = (c[i + j] + ai*bj) % p
    return c
def basis(b):
    return [(i, j) for j in (0, 1) for i in range(b + 1) if 2*i + 3*j <= b]
def jet_rows(P, b, k, A, B, p):
    n = max(k, 1)
    xs = [P[0] % p, 1] + [0]*(n)
    xs = xs[:n]
    ys = series_y(P, A, B, p, n)
    cols = []
    for (i, j) in basis(b):
        s = [1] + [0]*(n - 1)
        for _ in range(i): s = mulser(s, xs, p, n)
        if j: s = mulser(s, ys, p, n)
        cols.append(s[:k])
    return [[cols[c][r] for c in range(len(cols))] for r in range(k)]   # k rows, b columns

ok1 = True; ok2 = True; n1 = 0; n2 = 0; deficient = 0
for (p, A, B) in [(101, 2, 3), (103, 1, 7), (107, -3, 5), (109, 5, 11)]:
    if (4*A**3 + 27*B**2) % p == 0: continue
    pts = [P for P in points(A, B, p) if P[1] != 0]
    assert all(len(basis(b)) == b for b in range(1, 12))
    for trial in range(120):
        P, Q = random.sample(pts, 2)
        if random.random() < 0.3: Q = (P[0], (-P[1]) % p)        # force Q = -P sometimes
        if Q == P: continue
        for b in range(2, 10):
            for k in range(1, b):
                for l in range(1, b - k + 1):
                    if k + l > b: continue
                    if max(k, l) >= p: continue
                    M = jet_rows(P, b, k, A, B, p) + jet_rows(Q, b, l, A, B, p)
                    r = rank_mod(M, p)
                    if k + l < b:
                        ok1 &= r == k + l; n1 += 1
                    else:
                        trivial = add(mul(k, P, A, p), mul(l, Q, A, p), A, p) is None
                        ok2 &= r == k + l - (1 if trivial else 0); n2 += 1; deficient += trivial
report("Def 13.1: for P != Q and k + l < b the joint jet map has rank k + l (%d cases on 4 curves)" % n1, ok1)
report("equality k + l = b: rank drops by one exactly when kP + lQ = O (%d cases, %d deficient)" % (n2, deficient),
       ok2 and deficient > 0)

# 3: for 2k < b, dual jets at P meet dual jets at any Q != P only in 0 (rank 2k)
ok = True; cnt = 0
p, A, B = 101, 2, 3
pts = [P for P in points(A, B, p) if P[1] != 0]
for trial in range(300):
    P, Q = random.sample(pts, 2); b = random.randint(3, 10); k = (b - 1)//2
    if k < 1: continue
    ok &= rank_mod(jet_rows(P, b, k, A, B, p) + jet_rows(Q, b, k, A, B, p), p) == 2*k; cnt += 1
report("2k < b: dual k-jets at distinct points are independent (%d cases)" % cnt, ok)

# 4
def qmul(a, b):
    a1, a2, a3, a4 = a; b1, b2, b3, b4 = b
    return np.array([a1*b1 - a2*b2 - a3*b3 - a4*b4, a1*b2 + a2*b1 + a3*b4 - a4*b3,
                     a1*b3 - a2*b4 + a3*b1 + a4*b2, a1*b4 + a2*b3 - a3*b2 + a4*b1])
conj = lambda a: np.array([a[0], -a[1], -a[2], -a[3]])
ok = True
rng = np.random.default_rng(152)
for t in range(200):
    s = rng.standard_normal(4)
    for jdx in range(4):
        e = np.zeros(4); e[jdx] = 1
        ok &= np.isclose(qmul(s, conj(e))[0], s[jdx])
report("§12.14: Re(s conj(e_j)) = s_j for e = 1, i, j, ij", ok)

print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
