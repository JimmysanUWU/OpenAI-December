"""Round 87: trunk attack on AC prop:cloud-interchange (section B5, L2808-2871), the
tensor product rule v(A (x) A') = v(A) + v(A') for small presentations.

All tests are in the singular-value model of the definition, f(U) = lambda sum log
sigma_i(U) (AC L2078), on the rows of a Kronecker product G (x) G' of random
invertible matrices, where the complementary-row lemma holds exactly (round 86).
They test the algebra of the proof, which in general rests only on that lemma and
on submodularity.

 1 Rectangle formula: f(I x J) = |J| f(I) + |I| f'(J).
 2 Strip equality: f(I x U' u U x J) = f(I x U') + f(U x J) - f(I x J), and it
   persists after deleting arbitrary parts of either strip outside I x J
   (proof: submodularity gap is nondecreasing in each part for a fixed intersection).
   Control: for two random row sets that are not strips the gap is positive.
 3 Submodularity (Koteljanskii) of f on random row sets of a random matrix.
 4 Volume formula: with equations I, outputs i in the first factor and J, j in
   the second, the output rectangle conditioned on L = I x J u I x j u i x J has
   volume |j| V(A) + |i| V(A') (with V(A) = f(I u i) - f(I)).
 5 The extra equations E = I x (U' minus (J u j)) imposed when A is processed
   first change no conditional volume:
   f(L u E) - f(L) = f(L u (i x j) u E) - f(L u (i x j)).
 6 Determinant terms: |det(G (x) G')| = |det G|^{|U'|} |det G'|^{|U|}.
"""
import itertools
import random

import numpy as np

random.seed(87)
np.random.seed(87)
OK = True
LAM = 0.41


def report(name, ok):
    global OK
    OK = OK and ok
    print(("PASS " if ok else "FAIL ") + name)


def f_rows(M, rows):
    rows = sorted(rows)
    if not rows:
        return 0.0
    s = np.linalg.svd(M[rows, :], compute_uv=False)
    return LAM * float(np.sum(np.log(s)))


def setup(n, n2):
    G = np.random.randn(n, n) + 1j * np.random.randn(n, n)
    G2 = np.random.randn(n2, n2) + 1j * np.random.randn(n2, n2)
    K = np.kron(G, G2)  # row (u, u') at index u * n2 + u'
    return G, G2, K


def idx(pairs, n2):
    return {u * n2 + v for (u, v) in pairs}


def rect(A, B):
    return {(a, b) for a in A for b in B}


ok1 = ok2 = ok3 = ok4 = ok5 = ok6 = True
tol = 1e-8
for trial in range(150):
    n, n2 = random.randint(2, 4), random.randint(2, 4)
    G, G2, K = setup(n, n2)
    U, U2 = list(range(n)), list(range(n2))
    # 1 rectangles
    I = random.sample(U, random.randint(0, n))
    J = random.sample(U2, random.randint(0, n2))
    lhs = f_rows(K, idx(rect(I, J), n2))
    rhs = len(J) * f_rows(G, I) + len(I) * f_rows(G2, J)
    ok1 &= abs(lhs - rhs) < tol * (1 + abs(lhs))
    # 2 strips, full and with deletions
    X = rect(I, U2)
    Y = rect(U, J)
    inter = rect(I, J)
    gap = f_rows(K, idx(X, n2)) + f_rows(K, idx(Y, n2)) - f_rows(K, idx(X | Y, n2)) - f_rows(K, idx(inter, n2))
    ok2 &= abs(gap) < 1e-7
    for _ in range(4):
        Xd = inter | {p for p in X - inter if random.random() < 0.5}
        Yd = inter | {p for p in Y - inter if random.random() < 0.5}
        gapd = f_rows(K, idx(Xd, n2)) + f_rows(K, idx(Yd, n2)) - f_rows(K, idx(Xd | Yd, n2)) - f_rows(K, idx(inter, n2))
        ok2 &= abs(gapd) < 1e-7
    # control: random non-strip sets usually have positive gap
    allp = rect(U, U2)
    A_ = {p for p in allp if random.random() < 0.5}
    B_ = {p for p in allp if random.random() < 0.5}
    g_ctrl = f_rows(K, idx(A_, n2)) + f_rows(K, idx(B_, n2)) - f_rows(K, idx(A_ | B_, n2)) - f_rows(K, idx(A_ & B_, n2))
    ok3 &= g_ctrl > -1e-7  # submodularity
    # 4 and 5 volume formula with disjoint equation/output slots
    perm = U[:]
    random.shuffle(perm)
    a = random.randint(0, n - 1)
    b = random.randint(1, n - a)
    I, i = perm[:a], perm[a:a + b]
    perm2 = U2[:]
    random.shuffle(perm2)
    a2 = random.randint(0, n2 - 1)
    b2 = random.randint(1, n2 - a2)
    J, j = perm2[:a2], perm2[a2:a2 + b2]
    L = rect(I, J) | rect(I, j) | rect(i, J)
    out = rect(i, j)
    VA = f_rows(G, I + i) - f_rows(G, I)
    VA2 = f_rows(G2, J + j) - f_rows(G2, J)
    cond = f_rows(K, idx(L | out, n2)) - f_rows(K, idx(L, n2))
    ok4 &= abs(cond - (len(j) * VA + len(i) * VA2)) < 1e-7 * (1 + abs(cond))
    E = rect(I, [u for u in U2 if u not in J and u not in j])
    d1 = f_rows(K, idx(L | E, n2)) - f_rows(K, idx(L, n2))
    d2 = f_rows(K, idx(L | out | E, n2)) - f_rows(K, idx(L | out, n2))
    ok5 &= abs(d1 - d2) < 1e-7 * (1 + abs(d1))
    # 6 determinants
    ok6 &= abs(np.log(abs(np.linalg.det(K))) - n2 * np.log(abs(np.linalg.det(G))) - n * np.log(abs(np.linalg.det(G2)))) < 1e-8

# explicit control for 2: two overlapping non-strip sets with a strictly positive gap
ctrl_seen = False
for _ in range(200):
    n, n2 = 3, 3
    G, G2, K = setup(n, n2)
    allp = rect(range(n), range(n2))
    A_ = {p for p in allp if random.random() < 0.5}
    B_ = {p for p in allp if random.random() < 0.5}
    g_ctrl = f_rows(K, idx(A_, n2)) + f_rows(K, idx(B_, n2)) - f_rows(K, idx(A_ | B_, n2)) - f_rows(K, idx(A_ & B_, n2))
    if g_ctrl > 1e-3:
        ctrl_seen = True
        break
report("1 rectangle formula f(I x J) = |J| f(I) + |I| f'(J)", ok1)
report("2 strip equality, also after deleting parts outside the intersection; control (random non-strips) has positive gap: %s" % ctrl_seen, ok2 and ctrl_seen)
report("3 submodularity of f on random row sets", ok3)
report("4 conditional volume of the output rectangle = |j| V(A) + |i| V(A')", ok4)
report("5 the extra equations E leave the conditional volume unchanged", ok5)
report("6 |det(G (x) G')| = |det G|^|U'| |det G'|^|U|", ok6)
print("ALL PASS" if OK else "SOME FAIL")
