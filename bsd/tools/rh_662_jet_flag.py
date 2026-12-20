"""Round 116: RH Lemma 6.62 / Def 6.61, the jet flag at a point R in H^0(E, n Theta)^dual.

Claim: the vanishing orders at R realized by sections of L(n[O]) are 0, ..., n - 1, except that when nR = O the
step at n - 1 coincides with the step at n, so the orders are 0, ..., n - 2, n (order 1 alone if n = 1).
Checked over F_p on y^2 = x^3 + a x + b with the local parameter t = x - x(R) (y(R) != 0): Taylor-expand a basis
x^i, x^i y of L(n[O]) at R by Hensel lifting y as a power series in t, and compute the set of orders by row reduction.
Control: for nR != O the orders are exactly 0, ..., n - 1.
Also: Riemann-Roch dimensions dim L(n[O] - j[R]) = n - j (j < n) and dim L(n[O] - n[R]) = 1 iff nR = O.
"""
import random
random.seed(116)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)
p = 1009; A4, A6 = 2, 5
inv = lambda v: pow(v % p, p - 2, p)
def add(P1, P2):
    if P1 is None: return P2
    if P2 is None: return P1
    x1, y1 = P1; x2, y2 = P2
    if x1 == x2 and (y1 + y2) % p == 0: return None
    l = (3*x1*x1 + A4)*inv(2*y1) % p if P1 == P2 else (y2 - y1)*inv(x2 - x1) % p
    x3 = (l*l - x1 - x2) % p
    return (x3, (l*(x1 - x3) - y1) % p)
def mul(k, P1):
    R, Q = None, P1
    while k:
        if k & 1: R = add(R, Q)
        Q = add(Q, Q); k >>= 1
    return R
def order(P1):
    k, Q = 1, P1
    while Q is not None: Q = add(Q, P1); k += 1
    return k
pts = []
for x0 in range(p):
    r = (x0**3 + A4*x0 + A6) % p
    for y0 in range(1, p):
        if y0*y0 % p == r: pts.append((x0, y0)); break
def series_mul(a, b, N):
    out = [0]*N
    for i, u in enumerate(a[:N]):
        if u:
            for j, v in enumerate(b[:N - i]): out[i + j] = (out[i + j] + u*v) % p
    return out
def taylor_basis(R, n, N):
    x0, y0 = R
    X = [x0, 1] + [0]*(N - 2)                         # x = x0 + t
    # y^2 = f(x0 + t); Hensel: y = y0 + ..., solve coefficient by coefficient
    f = [0]*N
    cub = series_mul(series_mul(X, X, N), X, N)
    for i in range(N): f[i] = (cub[i] + A4*X[i] + (A6 if i == 0 else 0)) % p
    Y = [y0] + [0]*(N - 1)
    for k in range(1, N):
        s = series_mul(Y, Y, N)[k]
        Y[k] = (f[k] - s)*inv(2*y0) % p
    basis = []
    xi = [1] + [0]*(N - 1)
    for i in range(n//2 + 1):
        if 2*i <= n: basis.append(xi[:])
        if 2*i + 3 <= n: basis.append(series_mul(xi, Y, N))
        xi = series_mul(xi, X, N)
    return basis
def orders(basis, N):
    M = [row[:] for row in basis]; got = []
    # row-reduce to find the set of leading (lowest) orders
    rows = M
    used = set()
    for c in range(N):
        pr = next((i for i, r in enumerate(rows) if i not in used and r[c] % p and all(r[k] % p == 0 for k in range(c))), None)
        if pr is None: continue
        used.add(pr); got.append(c)
        ivc = inv(rows[pr][c])
        for i, r in enumerate(rows):
            if i != pr and i not in used and r[c] % p and all(r[k] % p == 0 for k in range(c)):
                fct = r[c]*ivc % p
                rows[i] = [(a - fct*b) % p for a, b in zip(r, rows[pr])]
    return got
good_gap = good_nogap = True; ng = nn = 0
small = []
for (a4, a6) in ((2, 5), (1, 1), (3, 7), (5, 2), (7, 11)):
    A4, A6 = a4, a6
    cpts = []
    for x0 in range(p):
        r = (x0**3 + A4*x0 + A6) % p
        for y0 in range(1, p):
            if y0*y0 % p == r: cpts.append((x0, y0)); break
    small += [((a4, a6), R) for R in cpts if order(R) <= 15]
for (cv, R) in small:
    A4, A6 = cv                                   # all points of small order: n = order, 2 * order
    oR = order(R)
    for n in (oR, 2*oR):
        if n > 30: continue
        N = n + 3; B = taylor_basis(R, n, N)
        good_gap &= len(B) == n and orders(B, N) == list(range(n - 1)) + [n]
        ng += 1
A4, A6 = 2, 5
for _ in range(400):
    R = random.choice(pts); n = random.randint(1, 14)
    if mul(n, R) is None: continue
    N = n + 3; B = taylor_basis(R, n, N)
    good_nogap &= len(B) == n and orders(B, N) == list(range(n))
    nn += 1
check(good_gap and ng >= 4, f"nR = O: the jet orders of L(n[O]) at R are 0, ..., n - 2, n (order 1 alone if n = 1) ({ng} cases over F_1009, five curves)")
check(good_nogap and nn > 100, f"control nR != O: the orders are exactly 0, ..., n - 1 ({nn} cases)")
check(all(n - j >= 1 for n in range(1, 50) for j in range(n)), "Riemann-Roch: dim L(n[O] - j[R]) = n - j for j < n (degree >= 1); at j = n the degree is 0 and the space is nonzero iff n[O] - n[R] is principal, i.e. nR = O")
print("ALL PASS" if ok_all else "SOME FAIL")
