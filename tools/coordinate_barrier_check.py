#!/usr/bin/env python3
"""Round 35: checks for ATG 'two-error bound for the trace argument'
(eq:trace-bound), cor:coordinate-barrier, and the k=1 rank remark,
plus a sharpness example.  Self-written; reads nothing from the release.

 1. Coordinate frame: chi = 0 with o = 0 is the minimum; Delta(S_2) = 2 sqrt 2.
 2. epsilon <= 2^E 2^-4E / 2^(E/2) = 2^(-7E/2) from 2^(2E) entries.
 3. Asymptotics: Delta h(theta,alpha,beta)/theta <= Delta(log2(1+B/4E) + 1/ln2 + o(1))
    for log2(B+1) = o(E); beta log2(1/beta) <= (1-beta)/ln2.
 4. The remark: bounding the entropy by log2 3 first loses order 1+B/E.
 5. Sharpness (k = 1): block-diagonal Z with rank-one blocks of size s,
    entries 2^{4E(i-j)}, is I + G + L with G in 2^{4E}Z, |L| <= 2^-4E,
    denominator 2^B, B = 4E(s-1), rank n/s.  Its loss 2 log2 s equals
    the paper's rank-bound loss 2 log2(1+B/4E) and stays below the
    theorem's bound Delta h/theta.
 6. B < 4E forces L = 0, so Z is an integer matrix = I mod 2: full rank.
"""
import math, random, itertools
from fractions import Fraction
import numpy as np

ok_all = True
def check(name, cond, info=""):
    global ok_all
    print(("PASS " if cond else "FAIL ") + name + (" " + info if info else ""))
    ok_all &= bool(cond)
random.seed(35); rng = np.random.default_rng(35)

def H(ps):
    return -sum(p * math.log2(p) for p in ps if p > 0)

# 1
bad = 0
for k in range(1, 5):
    for _ in range(200):
        E = random.randint(1, 6)
        js = [random.randrange(k) for _ in range(E)]
        def cost(o):
            return sum(np.linalg.norm(np.eye(k)[j] - o) + np.linalg.norm(-np.eye(k)[j] - o) for j in js)
        if abs(cost(np.zeros(k)) - 2 * E) > 1e-12:
            bad += 1
        for _ in range(20):
            o = rng.standard_normal(k)
            if cost(o) < 2 * E - 1e-12:
                bad += 1
check("1a chi = 0, minimized at o = 0", bad == 0)
th = np.linspace(0, 2 * np.pi, 200000, endpoint=False)
g = np.stack([np.cos(th), np.sin(th)], 1)
S2 = np.array([[1, 0], [-1, 0], [0, 1], [0, -1]])
D2 = np.pi * np.mean(np.max(S2 @ g.T, axis=0))
check("1b Delta(S_2) = half perimeter of the square = 2 sqrt 2", abs(D2 - 2 * math.sqrt(2)) < 1e-6, f"{D2:.6f}")

# 2
bad = 0
for E in range(1, 30):
    normL = math.sqrt(2 ** (2 * E)) * 2.0 ** (-4 * E)
    normW = math.sqrt(2 ** E)
    if abs(normL / normW - 2.0 ** (-3.5 * E)) > 1e-12 * 2.0 ** (-3.5 * E):
        bad += 1
check("2 epsilon bound 2^(-7E/2)", bad == 0)

# 3
bad = 0; worst = -1e9
for E in [50, 100, 200, 400, 800]:
    for B in [0, E // 2, E, 4 * E, 10 * E, E * E, int(E ** 1.5), 2 ** int(math.sqrt(E))]:
        eps = 2.0 ** (-3.5 * E)
        al = math.log2(1 + 3 * eps); be = B / (B + 4 * E); thv = 1 - al - be
        val = H([thv, al, be]) / thv
        ref = math.log2(1 + B / (4 * E)) + 1 / math.log(2)
        worst = max(worst, val - ref)
        if val > ref + 1e-6:
            bad += 1
check("3a h/theta <= log2(1+B/4E) + 1/ln2 (+o(1))", bad == 0, f"worst excess {worst:.2e}")
bad = 0
for be in np.linspace(1e-9, 1 - 1e-9, 10001):
    if be * math.log2(1 / be) > (1 - be) / math.log(2) + 1e-12:
        bad += 1
check("3b beta log2(1/beta) <= (1-beta)/ln2", bad == 0)

# 4
E = 100
r1 = [(math.log2(3) / (4 * E / (B + 4 * E))) for B in [4 * E, 40 * E, 400 * E]]
r2 = [H([4 * E / (B + 4 * E), 0, B / (B + 4 * E)]) / (4 * E / (B + 4 * E)) for B in [4 * E, 40 * E, 400 * E]]
check("4 log2 3 first grows linearly in B/E, entropy first logarithmically",
      r1[2] / r1[1] > 9 and r2[2] - r2[1] < 4, f"log3-first {[round(x,1) for x in r1]}, entropy {[round(x,1) for x in r2]}")

# 5 sharpness example
def rank_frac(M):
    M = [row[:] for row in M]; n = len(M); m = len(M[0]); r = 0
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
bad = 0; rows = []
for E in [1, 2, 3]:
    n = 2 ** E
    s = 2
    while s <= n:
        B = 4 * E * (s - 1)
        Z = [[Fraction(0)] * n for _ in range(n)]
        for blk in range(n // s):
            for a in range(s):
                for b in range(s):
                    Z[blk * s + a][blk * s + b] = Fraction(2) ** (4 * E * (a - b))
        # decomposition check
        okdec = True
        for i in range(n):
            for j in range(n):
                z = Z[i][j]
                if (z * 2 ** B).denominator != 1:
                    okdec = False
                d = z - (1 if i == j else 0)
                if d == 0:
                    continue
                Gpart = d if (d.denominator == 1 and d.numerator % 2 ** (4 * E) == 0) else None
                if Gpart is None and not abs(d) <= Fraction(1, 2 ** (4 * E)):
                    okdec = False
        rk = rank_frac(Z)
        loss = 2 * math.log2(n / rk)
        paper_loss = 2 * math.log2(1 + B / (4 * E))
        # theorem's bound with the actual epsilon
        Lsq = sum(float((Z[i][j] - (1 if i == j else 0)) ** 2) for i in range(n) for j in range(n)
                  if 0 < abs(Z[i][j] - (1 if i == j else 0)) <= Fraction(1, 2 ** (4 * E)))
        eps = math.sqrt(Lsq) / math.sqrt(n)
        al = math.log2(1 + 3 * eps); be = B / (B + 4 * E); thv = 1 - al - be
        thm = 2 * H([thv, al, be]) / thv
        rows.append((E, s, B, rk, round(loss, 3), round(thm, 3)))
        if not (okdec and rk == n // s and abs(loss - paper_loss) < 1e-9 and loss <= thm):
            bad += 1
        s *= 2
check("5 rank-one blocks: decomposition valid, rank n/s, loss = 2log2(1+B/4E) <= theorem bound", bad == 0,
      "(E,s,B,rank,loss,bound) " + str(rows))

# 6
bad = 0
for _ in range(500):
    E = random.randint(1, 2); n = 2 ** E; B = random.randint(0, 4 * E - 1)
    # any L with |L| <= 2^-4E and entries in 2^-B Z must be 0 since 2^-B > 2^-4E
    if Fraction(1, 2 ** B) <= Fraction(1, 2 ** (4 * E)):
        bad += 1
    Zm = np.eye(n, dtype=np.int64) + 2 ** (4 * E) * rng.integers(-2, 3, (n, n))
    if np.linalg.matrix_rank(Zm.astype(float)) < n:
        bad += 1
check("6 B < 4E: L = 0 and integer Z = I mod 2 has full rank", bad == 0)
print("ALL PASS" if ok_all else "SOME FAIL")
