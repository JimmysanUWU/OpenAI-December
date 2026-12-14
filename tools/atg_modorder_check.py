"""Round 144: ATG section 5.1 (modular:lem:modorder, modular:lem:strict, modular:lem:radix): the flattening-rank
argument for the dyadic order (odd determinant mod 2, Weyl count, determinant contradiction with base-two logs),
Bezout units, batching n = jt + r, and the even-radix rounding (with an odd-radix control). C, 2026-12-14."""
import math, itertools
from fractions import Fraction as Fr
import random
import numpy as np
PRNG = random.Random(144)
rng = np.random.default_rng(144)
ok_all = True
def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))
v2 = lambda N: (abs(N) & -abs(N)).bit_length() - 1 if N else 10**9
def det_frac(M):
    M = [row[:] for row in M]; n = len(M); d = Fr(1)
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c] != 0), None)
        if piv is None: return Fr(0)
        if piv != c: M[c], M[piv] = M[piv], M[c]; d = -d
        d *= M[c][c]
        for i in range(c + 1, n):
            f = M[i][c] / M[c][c]
            if f: M[i] = [a - f * b for a, b in zip(M[i], M[c])]
    return d
def kron_pow(A, n):
    R = np.array([[1]], dtype=object)
    for _ in range(n): R = np.kron(R, np.array(A, dtype=object))
    return R

# 1. M = A^{(x)n} + 2^{cn} N with c > v_2(det A): A^{-(x)n} M = I mod 2 over Z_(2), so det M is a nonzero integer
ok1 = True; info = []
for trial in range(40):
    r = int(rng.integers(2, 4)); n = 2 if r == 3 else int(rng.integers(1, 4))
    while True:
        A = rng.integers(-4, 5, size=(r, r)).tolist(); dA = round(np.linalg.det(np.array(A, float)))
        if dA != 0 and det_frac([[Fr(x) for x in row] for row in A]) != 0: break
    dA = int(det_frac([[Fr(x) for x in row] for row in A])); c = v2(dA) + 1
    An = kron_pow(A, n); Nn = rng.integers(-3, 4, size=An.shape).astype(object)
    M = An + (2 ** (c * n)) * Nn
    Ainv = [[Fr(x) for x in row] for row in np.array(np.linalg.inv(np.array(A, float)) * dA).round().astype(int).tolist()]
    Ainv = [[x / dA for x in row] for row in Ainv]
    Ainvn = kron_pow(Ainv, n)
    P = (Ainvn.dot(M))
    for i in range(P.shape[0]):
        for j in range(P.shape[1]):
            x = Fr(P[i, j]) - (1 if i == j else 0)
            ok1 &= x.denominator % 2 == 1 and x.numerator % 2 == 0          # = I mod 2 in Z_(2)
    dM = det_frac([[Fr(int(x)) for x in row] for row in M.tolist()])
    ok1 &= dM != 0 and dM.denominator == 1
    info.append(r ** n)
check("1 A^{-(x)n}(A^{(x)n} + 2^{cn}N) = I mod 2 over Z_(2) when c > v_2(det A), so det M is a nonzero integer", ok1, "sizes up to %d" % max(info))

# 2. Weyl: if M is within entrywise e of a rank-k matrix, all but k singular values are <= (size) e
ok2 = True
for trial in range(300):
    m = int(rng.integers(4, 30)); k = int(rng.integers(1, m)); e = 10 ** rng.uniform(-6, -1)
    Lr = rng.normal(size=(m, k)) @ rng.normal(size=(k, m)); E = rng.uniform(-e, e, size=(m, m))
    sv = np.linalg.svd(Lr + E, compute_uv=False)
    ok2 &= np.all(sv[k:] <= m * e + 1e-12)
check("2 all but rank-many singular values are below the operator bound size * entrywise error", ok2)

# 3. determinant contradiction: log2|det M| <= R_n [rho_n B n + (1 - rho_n) n (log2 r - c)] with rho_n = 2^{eps n} s^n / r^n;
#    with base-two logs, c > 1 + log2 r makes it negative for large n; with natural logs (c > 1 + ln r) it can fail
def bound(r, s, eps, c, B, n):
    rho = (2 ** eps * s / r) ** n
    return n * (rho * B + (1 - rho) * (math.log2(r) - c))
ok3 = True; ctrl = False
for r, s in ((2, 1), (5, 4), (100, 97), (1000, 900)):
    eps = math.log2(r / s) / 2; c = 1 + math.log2(r) + 0.01; B = 50.0
    ns = [n for n in range(1, 4000) if bound(r, s, eps, c, B, n) < 0]
    ok3 &= len(ns) > 0 and all(bound(r, s, eps, c, B, n) < 0 for n in range(ns[0], ns[0] + 500))
    cnat = 1 + math.log(r) + 0.01
    if cnat < math.log2(r): ctrl |= all(bound(r, s, eps, cnat, B, n) > 0 for n in range(1, 2000))
check("3 with base-two logs (ATG's Parts I-III convention) c > 1 + log2 r forces |det M| < 1 for large n", ok3)
check("3c control: read with natural logs, c > 1 + ln r would not suffice for r = 100, 1000", ctrl)

# 4. addition: a primitive integral Y supplies the unit by a Bezout combination of its entries (covector selections)
ok4 = True
for trial in range(300):
    ent = rng.integers(-50, 51, size=int(rng.integers(2, 9))).tolist()
    g = 0
    for x in ent: g = math.gcd(g, x)
    if g == 0: continue
    ent = [x // g for x in ent]
    def ext(a, b):
        if b == 0: return (1 if a >= 0 else -1, 0, abs(a))
        x, y, d = ext(b, a % b); return (y, x - (a // b) * y, d)
    coef = [0] * len(ent); acc = 0
    for i, x in enumerate(ent):
        if acc == 0 and x == 0: continue
        if acc == 0: coef[i] = 1 if x > 0 else -1; acc = abs(x); continue
        a, b, d = ext(acc, x); coef = [ci * a for ci in coef]; coef[i] += b; acc = d
    ok4 &= sum(ci * x for ci, x in zip(coef, ent)) == 1
check("4 Bezout: a primitive integral tensor's entries combine integrally to the unit (300 cases)", ok4)

# 5. batching for lem:strict: n = jt + r, copies K_j^t 2^{eps j t / 3} <= 2^{2 eps j t / 3} once log2 K_j < eps j / 3;
#    and in lem:modorder addition, R^{theta n} meets 2^{eps n/2} for theta <= eps / (2 log2 R)
ok5 = True
for eps in (0.5, 0.1, 0.01):
    Kj = lambda j: 2 ** int(math.isqrt(j)) + 3                          # 2^{o(j)}
    j = next(j for j in range(1, 10**6) if math.log2(Kj(j)) < eps * j / 3)
    for n in (10 * j + 3, 1000 * j + j - 1):
        t = n // j; ok5 &= t * math.log2(Kj(j)) + eps * j * t / 3 <= 2 * eps * j * t / 3 + 1e-9
    for R in (2, 17, 1000):
        th = eps / (2 * math.log2(R)); ok5 &= th * 1000 * math.log2(R) <= eps * 1000 / 2 + 1e-9
check("5 batching n = jt + r keeps copies within 2^{2 eps n/3}; theta = eps/(2 log2 R) meets the copy bound", ok5)

# 6. even radix: D^{(c+1)n} Z is inside 2^{(c+1)n} Z for even D (not for odd D); rounding k-fold products of entries of
#    size D^{an} to b = O(n) binary places adds <= k D^{a n (k-1)} 2^{-b} per product, below 2^{-(c+1)n} after 2^{O(n)} sums
ok6 = all(((D ** ((c + 1) * n)) % (2 ** ((c + 1) * n)) == 0) == (D % 2 == 0) for D in (2, 3, 6, 9, 10) for c in (1, 3) for n in (1, 4))
for D, a, k, c in ((6, 2, 3, 2), (10, 1, 4, 5), (2, 3, 2, 1)):
    for n in (5, 20, 60):
        terms_log2 = 3 * n                                             # 2^{O(n)} products per output entry
        b = math.ceil(n * (a * (k - 1) * math.log2(D) + 3 + (c + 1)) + math.log2(k) + 2)
        err_log2 = terms_log2 + math.log2(k) + a * n * (k - 1) * math.log2(D) - b
        ok6 &= err_log2 <= -(c + 1) * n and b <= 100 * n
        e = [Fr(PRNG.randint(-D ** (a * n), D ** (a * n)), D ** PRNG.randint(0, a * n)) for _ in range(k)]
        rd = [Fr(round(x * 2 ** b), 2 ** b) for x in e]
        exact = math.prod(e); approx = math.prod(rd)
        ok6 &= abs(exact - approx) <= k * (Fr(D) ** (a * n) + 1) ** (k - 1) * Fr(1, 2 ** b)
check("6 even radix keeps the high error dyadic (odd radix control fails), and O(n) binary places absorb rounding", ok6)

print("ALL PASS" if ok_all else "SOME FAIL")
