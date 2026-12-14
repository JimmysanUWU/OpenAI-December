"""ATG Thm 2.x (thm:robust-cut-rank): rank under a norm error and a divisible error.

If Y = Z + G + E with Z in 2^-b Z, G in 2^q Z, ||E||_F <= eps ||Y||_F, then
  rank Z >= (1 - eps^2) r (q - log2(1 + eps/sqrt(1-eps^2))) / (q + b).
This is the lower bound every step of the cube-exclusion contradiction is measured
against.  Checks (exact ranks over Q):
 1. A family where the bound is attained: Y = I_r, Z = u v^T with
    u_i = 2^{iq}, v_j = 2^{-jq}; then Z_ij = 2^{(i-j)q}, the part below the
    diagonal is divisible by 2^q, the part above is a tiny norm error, b = (r-1)q,
    rank Z = 1 and the bound is 1 - o(1).  So the (q + b) denominator cannot be
    improved, and denominators must be budgeted.
 2. Block sums of that family: rank m with bound m - o(1).
 3. Random dyadic low-rank Z near I mod 2^q: the bound never exceeds rank Z.
 4. With b < q no rank-one Z of the family exists (bound > 1), matching the
    impossibility of x*y = 1 with x in 2^q Z and y in 2^-b Z.
 5. The base case k = 1 arithmetic of the coordinate barrier: with
    eps = 2^{-7E/2}, q = 4E, the value 2 log2 R loses 2 log2(1 + B/(4E)) + o(1),
    which is o(E) as long as log2 B = o(E), so the margin for the denominator
    budget is subexponential, much more than the E^{1+o(1)} the paper keeps.
"""
from fractions import Fraction as F
import math
import random

random.seed(3)
fails = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


def rank(M):
    M = [row[:] for row in M]
    n, m = len(M), len(M[0]); r = 0
    for c in range(m):
        p = next((i for i in range(r, n) if M[i][c] != 0), None)
        if p is None:
            continue
        M[r], M[p] = M[p], M[r]
        for i in range(n):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                M[i] = [a - f * b for a, b in zip(M[i], M[r])]
        r += 1
    return r


def bound(r, eps, q, b):
    if eps >= 1:
        return 0.0
    fac = q - math.log2(1 + eps / math.sqrt(1 - eps * eps))
    return max(0.0, (1 - eps * eps) * r * fac / (q + b))


def decompose(Z, q):
    """Y = I: G = nearest multiples of 2^q to I - Z, E = I - Z - G."""
    r = len(Z); G = []; E = []
    for i in range(r):
        G.append([]); E.append([])
        for j in range(r):
            t = (1 if i == j else 0) - Z[i][j]
            g = round(t / 2**q) * 2**q
            G[i].append(F(g)); E[i].append(t - g)
    eps = math.sqrt(float(sum(e * e for row in E for e in row))) / math.sqrt(r)
    return G, E, eps


def denom_exp(Z):
    b = 0
    for row in Z:
        for z in row:
            d = z.denominator
            b = max(b, d.bit_length() - 1)
            assert d == 1 << (d.bit_length() - 1)
    return b


def tight(r, q):
    return [[F(2) ** ((i - j) * q) for j in range(r)] for i in range(r)]


# 1
ok = True; worst_big_q = 1
for r in range(2, 7):
    for q in range(2, 11):
        Z = tight(r, q); G, E, eps = decompose(Z, q); b = denom_exp(Z)
        R = rank(Z); bd = bound(r, eps, q, b)
        ok &= R == 1 and b == (r - 1) * q and bd <= R + 1e-12
        if q >= 8:
            worst_big_q = min(worst_big_q, bd)
check(f"tight family r = 2..6, q = 2..10: rank 1 >= bound, b = (r-1)q; for q >= 8 the bound is >= {worst_big_q:.4f}",
      ok and worst_big_q > 0.98)

# 2
def blockdiag(blocks):
    n = sum(len(B) for B in blocks); Z = [[F(0)] * n for _ in range(n)]; o = 0
    for B in blocks:
        for i in range(len(B)):
            for j in range(len(B)):
                Z[o + i][o + j] = B[i][j]
        o += len(B)
    return Z


ok = True
for m in range(1, 4):
    for q in (8, 10):
        Z = blockdiag([tight(3, q)] * m); G, E, eps = decompose(Z, q)
        b = denom_exp(Z); R = rank(Z); bd = bound(len(Z), eps, q, b)
        ok &= R == m and bd <= R + 1e-12 and bd > m - 0.05
check("block sums of the tight family: rank m, bound m - o(1)", ok)

# 3
ok = True; n_used = 0
for _ in range(4000):
    r = random.randint(2, 5); q = random.randint(1, 5); k = random.randint(1, r)
    b1 = random.randint(0, 4); b2 = random.randint(0, 4)
    U = [[F(random.randint(-2**(q + 2), 2**(q + 2)), 2**b1) for _ in range(k)] for _ in range(r)]
    V = [[F(random.randint(-2**(q + 2), 2**(q + 2)), 2**b2) for _ in range(r)] for _ in range(k)]
    Z = [[sum(U[i][t] * V[t][j] for t in range(k)) for j in range(r)] for i in range(r)]
    G, E, eps = decompose(Z, q)
    if eps >= 1:
        continue
    n_used += 1
    ok &= rank(Z) >= bound(r, eps, q, b1 + b2) - 1e-12
check(f"random dyadic low-rank Z with eps < 1 ({n_used} cases): rank >= bound", ok and n_used > 20)

# 4
ok = True
for q in range(2, 8):
    for b in range(0, q):
        ok &= bound(2, 2 ** -q, q, b) > 1
check("b < q: bound exceeds 1 for 2 x 2, so no rank-one perturbation exists", ok)

# 5
ok = True
for E_ in (50, 200, 1000, 10000):
    for B in (0, E_, E_ ** 2, 2 ** int(math.sqrt(E_))):
        eps = 2.0 ** (-3.5 * E_)
        q = 4 * E_
        # log2 of the bound for r = 2^E, computed in logs
        log2R = math.log2(1 - eps * eps) + E_ + math.log2(q - math.log2(1 + eps)) - math.log2(q + B)
        loss = 2 * E_ - 2 * log2R
        ok &= abs(loss - 2 * math.log2(1 + B / (4 * E_))) < 1e-6 and loss < 0.25 * E_ + 2
check("k = 1 coordinate barrier: loss is 2 log2(1 + B/4E), far below delta*E for subexponential B", ok)

print("ALL PASS" if not fails else f"{len(fails)} FAIL")
