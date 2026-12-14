"""Round 88: trunk attack on AC thm:cloud-center (section B5, L2905-2990), the
tensor product metric: d(A (x) C, A' (x) C')^2 = d(A,A')^2 + d(C,C')^2 + 2 b, with
b an inner product of centers.

 1 Subdivision bound: inf over integers p, q >= 1 of q a^2/p + p b^2/q is 2ab
   (approached along rationals q/p -> b/a, never undercut).
 2 Reshetnyak's quadruple inequality
   |d(x1,y3)^2 + d(x2,y2)^2 - d(x1,y2)^2 - d(x2,y3)^2| <= 2 d(x1,x2) d(y2,y3)
   in CAT(0) spaces (hyperbolic plane, metric tree); control: the round sphere fails.
 3 The n-copy expansion. On a box of segments the squared distance is a quadratic
   form; for x_i = A_i (x) C^n, y_j = A_j (x) C'^n,
   d(x_i, y_j)^2 = d(A_i,A_j)^2 + n d(C,C')^2 + n(n-1) b(CC';CC') + 2n b(A_iA_j;CC').
   The combination (1,3) + (2,2) - (1,2) - (2,3) cancels every term internal to the
   copies and leaves the A-only terms plus 2n (b13 - b12 - b23); with b22 = 0 this
   gives additivity after division by 2n (random symmetric data, exact rationals).
 4 Positivity: n|m_i| copies of pair i (reversed when m_i < 0) give squared
   distance / n^2 -> sum m_i m_j b_ij, diagonal b_ii included (exact rationals).
(By hand, not tested: |b(A,A';C,C')| <= d(A,A') d(C,C') from the quadruple bound,
so |cen(A') - cen(A)|^2 = b(AA';AA') <= d(A,A')^2 and cen is 1-Lipschitz.)
"""
import math
import random
from fractions import Fraction as Fr

import numpy as np

random.seed(88)
np.random.seed(88)
OK = True


def report(name, ok):
    global OK
    OK = OK and ok
    print(("PASS " if ok else "FAIL ") + name)


# ---------- 1 subdivision infimum ----------
ok1 = True
for _ in range(200):
    a, b = random.uniform(0.1, 5), random.uniform(0.1, 5)
    best = min(q * a * a / p + p * b * b / q for p in range(1, 300) for q in range(1, 300))
    ok1 &= best >= 2 * a * b - 1e-12
    ok1 &= best <= 2 * a * b * (1 + 1e-3)
report("1 inf_{p,q} q a^2/p + p b^2/q = 2ab, approached and never undercut", ok1)


# ---------- 2 quadruple inequality ----------
def d_h2(p, q):  # upper half plane
    (x1, y1), (x2, y2) = p, q
    return math.acosh(1 + ((x1 - x2) ** 2 + (y1 - y2) ** 2) / (2 * y1 * y2))


def rand_h2():
    return (random.uniform(-3, 3), math.exp(random.uniform(-2, 2)))


def tree_dist_factory():
    # random tree on 40 vertices with edge lengths; distance by BFS sums
    n = 40
    parent = [None] + [random.randrange(i) for i in range(1, n)]
    w = [0] + [random.uniform(0.1, 2) for _ in range(1, n)]
    depth = [0.0] * n
    for i in range(1, n):
        depth[i] = depth[parent[i]] + w[i]

    def anc(i):
        out = []
        while i is not None:
            out.append(i)
            i = parent[i]
        return out

    def dist(i, j):
        ai = set(anc(i))
        k = j
        while k not in ai:
            k = parent[k]
        return depth[i] + depth[j] - 2 * depth[k]
    return n, dist


def d_s2(p, q):
    return math.acos(max(-1.0, min(1.0, float(np.dot(p, q)))))


def rand_s2():
    v = np.random.randn(3)
    return v / np.linalg.norm(v)


def quad(d, x1, x2, y2, y3):
    return abs(d(x1, y3) ** 2 + d(x2, y2) ** 2 - d(x1, y2) ** 2 - d(x2, y3) ** 2) - 2 * d(x1, x2) * d(y2, y3)


ok2 = True
for _ in range(5000):
    ok2 &= quad(d_h2, rand_h2(), rand_h2(), rand_h2(), rand_h2()) <= 1e-9
n, dt = tree_dist_factory()
for _ in range(5000):
    ok2 &= quad(dt, *[random.randrange(n) for _ in range(4)]) <= 1e-9
fails = sum(quad(d_s2, rand_s2(), rand_s2(), rand_s2(), rand_s2()) > 1e-9 for _ in range(5000))
report("2 quadruple inequality in H^2 and a tree; sphere control fails %d/5000" % fails, ok2 and fails > 0)


# ---------- 3 n-copy expansion ----------
def dist2_product(Aij_d2, b_A, dCC, bCC, n):
    # squared distance on a product box: A-part + n C-parts + pairwise cross terms
    return Aij_d2 + n * dCC + n * (n - 1) * bCC + 2 * n * b_A


ok3 = True
for _ in range(300):
    dA = {(1, 2): Fr(random.randint(0, 50), 7), (2, 3): Fr(random.randint(0, 50), 7), (1, 3): Fr(random.randint(0, 50), 7), (2, 2): Fr(0)}
    bA = {(1, 2): Fr(random.randint(-20, 20), 5), (2, 3): Fr(random.randint(-20, 20), 5), (1, 3): Fr(random.randint(-20, 20), 5), (2, 2): Fr(0)}
    dCC, bCC = Fr(random.randint(0, 30), 3), Fr(random.randint(-10, 10), 3)
    for n in (1, 2, 10, 1000):
        comb = (dist2_product(dA[(1, 3)], bA[(1, 3)], dCC, bCC, n) + dist2_product(dA[(2, 2)], bA[(2, 2)], dCC, bCC, n)
                - dist2_product(dA[(1, 2)], bA[(1, 2)], dCC, bCC, n) - dist2_product(dA[(2, 3)], bA[(2, 3)], dCC, bCC, n))
        A_only = dA[(1, 3)] - dA[(1, 2)] - dA[(2, 3)]
        ok3 &= comb == A_only + 2 * n * (bA[(1, 3)] - bA[(1, 2)] - bA[(2, 3)])
report("3 n-copy combination = A-only terms + 2n (b13 - b12 - b23); every term internal to the copies cancels", ok3)

# ---------- 4 positivity limit ----------
ok4 = True
for _ in range(100):
    k = random.randint(2, 4)
    # random PSD b on k pairs plus pair lengths d_i^2 >= b_ii
    Mx = np.random.randint(-3, 4, size=(k, k))
    bmat = [[Fr(int(v)) for v in row] for row in (Mx @ Mx.T)]
    d2 = [bmat[i][i] + Fr(random.randint(0, 5)) for i in range(k)]
    m = [random.randint(-3, 3) for _ in range(k)]
    target = sum(m[i] * m[j] * bmat[i][j] for i in range(k) for j in range(k))
    vals = []
    for nn in (10, 100, 1000):
        counts = [nn * abs(mi) for mi in m]
        sgn = [1 if mi >= 0 else -1 for mi in m]
        tot = sum(counts[i] * d2[i] for i in range(k))
        for i in range(k):
            tot += counts[i] * (counts[i] - 1) * bmat[i][i]
            for j in range(i + 1, k):
                tot += 2 * counts[i] * counts[j] * sgn[i] * sgn[j] * bmat[i][j]
        vals.append(tot / nn ** 2)
    for nn, v in zip((10, 100, 1000), vals):
        ok4 &= v - target == sum(abs(m[i]) * (d2[i] - bmat[i][i]) for i in range(k)) / nn
report("4 squared distance / n^2 tends to sum m_i m_j b_ij with error sum |m_i|(d_i^2 - b_ii)/n", ok4)

print("ALL PASS" if OK else "SOME FAIL")
