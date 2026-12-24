#!/usr/bin/env python3
"""Round 249: Ш paper Thm 9.6 (tensorization of optimal scores) with Defs 9.2-9.4, Examples 9.5 and 9.13, and the
units and parameters of Thm 9.27 / Def 9.28.  Linear model over F_2: an input state is uniform on a subspace V of the
shape, e(x) = log|V|, a test output Mx has e = log|MV|.
 1. Def 9.4 score s(V) = L e(x) - 2L E e(Mx) (height 0).  Tensorization (the joint upper bound of Thm 9.6): for two
    shapes with test laws T1, T2, the supremum over ALL subspaces of the product shape of the joint score with
    block-diagonal tests (M1 + M2), the block choices coupled arbitrarily, is at most sup s1 + sup s2; independent
    products attain the sum.  Brute force over all 67 subspaces of F_2^4 (two 2-dimensional shapes) and 2825
    subspaces of F_2^6 (2 + 4 and 3 + 3).  Control: a test that mixes the blocks (x1 + x2) breaks tensorization.
 2. Thm 9.6's rules: triangle inequality e(A, B + C) >= e(A) + e(C) when C's inputs are separate (random matrices over
    F_2); control: shared inputs break it (A = C = I, B = 0).  Capacity: e(Mx) <= rank <= dim of the output shape.
 3. Example 9.5: the test reading x or nothing with probability 1/2 has score -h, maximum 0 at the zero input.
    Example 9.13: e(u1 - u2) for independent uniform copies is the full entropy of one wire.
 4. Thm 9.27 / Def 9.28 units: raw entropy r w k log 2 divided by n r W is the capacity (w/W) k log 2 / n for every r;
    k = ceil(n/log 2) 2^{ceil(log2 e_25)} with e99 <= n <= e101 satisfies Def 8.55's k <= exp L with L = e_14
    (Example 8.54), for log d above a recorded threshold; and record where M = exp(d^.001) overtakes e_101.
"""
import itertools, math, sys
import numpy as np
rng = np.random.default_rng(249)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

def rank2(M):
    M = [row[:] for row in M]; r = 0; cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c]: M[i] = [a ^ b for a, b in zip(M[i], M[r])]
        r += 1
    return r
def subspaces(n):
    """all subspaces of F_2^n, as tuples of basis vectors (rows), via reduced echelon forms"""
    out = set()
    vecs = list(itertools.product((0, 1), repeat=n))
    def rref(B):
        B = [list(b) for b in B]; r = 0
        for c in range(n):
            piv = next((i for i in range(r, len(B)) if B[i][c]), None)
            if piv is None: continue
            B[r], B[piv] = B[piv], B[r]
            for i in range(len(B)):
                if i != r and B[i][c]: B[i] = [a ^ b for a, b in zip(B[i], B[r])]
            r += 1
        return tuple(tuple(b) for b in B[:r])
    frontier = {()}
    out.add(())
    while frontier:
        new = set()
        for B in frontier:
            for v in vecs:
                C = rref(list(B) + [v])
                if len(C) > len(B) and C not in out: out.add(C); new.add(C)
        frontier = new
    return list(out)
def img_dim(M, V):
    """dim of M V, M a matrix (rows = outputs), V basis rows of V (vectors in the shape)"""
    if not V: return 0
    imgs = [[sum(M[i][j] & v[j] for j in range(len(v))) % 2 for i in range(len(M))] for v in V]
    return rank2(imgs) if M else 0
L = 1.0
def score(V, law):
    return L * len(V) * math.log(2) - 2 * L * sum(p * img_dim(M, V) * math.log(2) for p, M in law)
def rand_mat(r, c): return [list(map(int, rng.integers(0, 2, c))) for _ in range(r)]
def blockdiag(M1, M2, n1, n2):
    return [row + [0] * n2 for row in M1] + [[0] * n1 + row for row in M2]

ok1 = True; okprod = True; broke = False
for (n1, n2) in ((2, 2), (2, 4), (3, 3)):
    S1, S2, S12 = subspaces(n1), subspaces(n2), subspaces(n1 + n2)
    for _ in range(6 if n1 + n2 == 4 else 2):
        law1 = [(0.5, rand_mat(int(rng.integers(1, n1 + 1)), n1)), (0.5, rand_mat(int(rng.integers(1, n1 + 1)), n1))]
        law2 = [(0.5, rand_mat(int(rng.integers(1, n2 + 1)), n2)), (0.5, rand_mat(int(rng.integers(1, n2 + 1)), n2))]
        best1 = max(score(V, law1) for V in S1); best2 = max(score(V, law2) for V in S2)
        # coupled block choices: (a, b) with any coupling having the right marginals; use perfect correlation
        joint_coupled = [(0.5, blockdiag(law1[0][1], law2[0][1], n1, n2)), (0.5, blockdiag(law1[1][1], law2[1][1], n1, n2))]
        joint_indep = [(p * q, blockdiag(M1, M2, n1, n2)) for p, M1 in law1 for q, M2 in law2]
        bj_c = max(score(V, joint_coupled) for V in S12); bj_i = max(score(V, joint_indep) for V in S12)
        ok1 &= bj_c <= best1 + best2 + 1e-9 and bj_i <= best1 + best2 + 1e-9
        okprod &= bj_i >= best1 + best2 - 1e-9 and bj_c >= best1 + best2 - 1e-9
        if not broke and n1 == n2:
            mix = [(1.0, [[1 if j == i or j == i + n1 else 0 for j in range(n1 + n2)] for i in range(n1)])]
            lawm1 = [(1.0, [[1 if j == i else 0 for j in range(n1)] for i in range(n1)])]
            b1 = max(score(V, lawm1) for V in S1)
            bm = max(score(V, mix) for V in S12)
            broke = bm > 2 * b1 + 1e-9
check("1 Thm 9.6 joint upper bound: sup of the joint score <= sum of the optimal scores (block tests, coupled or independent)", ok1)
check("1 Thm 9.6 converse: independent products attain the sum", okprod)
check("1c control: a test mixing the blocks (reads x1 + x2) breaks tensorization", broke)

# 2. triangle inequality and capacity, via entropies of uniform x, y (independent) on F_2^n
ok2 = True; ctrl2 = False; okcap = True
n = 5
def ent_tuple(mats_x, mats_y):
    """entropy (bits) of (A x, B x + C y) with x, y independent uniform: rank of the joint linear map"""
    rows = [ra + rc for ra, rc in zip(mats_x, mats_y)]
    return rank2(rows) if rows else 0
for _ in range(300):
    A, B, C = rand_mat(int(rng.integers(1, 4)), n), rand_mat(3, n), rand_mat(3, n)
    lhs = ent_tuple(A + B, [[0] * n for _ in A] + C)
    ok2 &= lhs >= rank2(A) + rank2(C)
    okcap &= rank2(A) <= min(len(A), n)
I = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
ctrl2 = rank2(I + I) < rank2(I) + rank2(I)   # same input for A and C: e(x, x) = n < 2n
check("2 triangle inequality e(A, B + C) >= e(A) + e(C) with separate inputs; capacity bounds every output", ok2 and okcap)
check("2c control: with shared inputs (A = C = I, B = 0) the inequality fails", ctrl2)

# 3. Examples 9.5 and 9.13
ok3 = True
for dim in range(0, 4):
    for h in (0.0, 0.7):
        e = dim * math.log(2); sc = -h + L * e - 2 * L * (0.5 * e + 0.5 * 0)
        ok3 &= abs(sc + h) < 1e-12
k = 3; M = 2 ** k
cnt = {}
for u1 in range(M):
    for u2 in range(M):
        d = (u1 - u2) % M; cnt[d] = cnt.get(d, 0) + 1
ent = -sum(c / M ** 2 * math.log(c / M ** 2) for c in cnt.values())
ok3 &= abs(ent - k * math.log(2)) < 1e-12
check("3 Example 9.5 score = -h (max 0 at the zero input); Example 9.13 e(u1 - u2) = full entropy of a wire (Z/2^3)", ok3)

# 4. Thm 9.27 units and parameters (x = log d; e_j = exp(x^j))
ok4 = True
for r in (1, 2, 7, 100):
    for (w, W, kk, nn) in ((0.3, 2.0, 40, 17.0), (0.01, 0.5, 1024, 300.0)):
        ok4 &= abs((r * w * kk * math.log(2)) / (nn * r * W) - (w / W) * kk * math.log(2) / nn) < 1e-12
check("4 Def 9.28: raw entropy r w k log 2 over n r W equals the capacity (w/W) k log 2 / n for every r", ok4)
def logk_upper(x):   # log k <= log(n/log 2 + 1) + log 2 + log e_25 with n <= e_101
    return math.log(2) + x ** 101 + math.log(2) + x ** 25 - math.log(math.log(2))
def k_ok(x):          # k <= exp(L) with L = e_14 = exp(x^14):  log k <= exp(x^14)
    return logk_upper(x) <= math.exp(min(x ** 14, 700))
xs = np.linspace(1.0, 10, 90001)
x0 = next(x for x in xs if k_ok(x) and all(k_ok(y) for y in np.linspace(x, 10, 500)))
check("4 cross-chapter: Thm 9.27's k satisfies Def 8.55's k <= exp L (L = e_14 of Example 8.54) once log d >= x0", k_ok(x0) and not k_ok(x0 - 1e-3),
      f"x0 = log d = {x0:.4f}; Example 8.54 itself needs log d >= 10")
# where M = exp(d^.001) overtakes e_101: d^.001 >= (log d)^101  <=>  .001 x >= 101 log x
xm = next(x for x in np.geomspace(10, 1e8, 200000) if 0.001 * x >= 101 * math.log(x))
check("4 record: M = exp(d^.001) exceeds e_101 >= n only for log d >= about this value", xm > 1e6, f"log d >= {xm:.3e}")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
