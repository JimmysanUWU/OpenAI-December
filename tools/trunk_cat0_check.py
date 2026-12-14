"""Trunk attack, round 22: the curvature claim of the Nov 24 paper against every
known spectral point.  numpy only.

The Nov 24 paper (curvature.tex) proves that the wire-price metric of any spectral
point satisfies the CAT(0) four-point inequality (eq:cur-quad)
    d(A,C)^2 + d(B,D)^2 <= d(A,B)^2 + d(B,C)^2 + d(C,D)^2 + d(D,A)^2.
A known spectral point that broke it would refute the paper.  Checks:
 1. Quantum functionals (Christandl, Vrana, Zuiddam) on k = 4..7 parties, after
    any grouping of parties into blocks (grouping is a semiring map, so the result
    is again a spectral point): wire metric d(i,j) = theta_{b(i)} + theta_{b(j)}
    for different blocks, 0 inside a block.  All 4-tuples, all labelings.
    These metrics are tree metrics; the four-point tree condition is also checked.
 2. Flattening ranks (single cuts): cut pseudometrics.  Included in 1.
 3. Euclidean placements satisfy it (the new points of the paper).
 4. Control: the average of the two midline cuts on a square (the paper's own
    example) violates it, so the test can fail.
 5. The paper's direct-sum example: geometric mean of midline ranks is sqrt 2
    on each wire and 3 on the direct sum, while additivity needs 2 sqrt 2.
 6. On hypergraph tensors (products of partial GHZ tensors) the price ratio
    W(A)/W(S) equals the fraction of Gaussian threshold cuts that split A, so
    there the new points are averages of flattening ranks and restriction tests
    among such tensors cannot refute them; any refutation must use direct sums.
"""
import itertools
import numpy as np

rng = np.random.default_rng(7)
fails = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


def quad_ok(d, pts, tol=1e-12):
    for A, B, C, D in itertools.permutations(pts, 4):
        if d(A, C)**2 + d(B, D)**2 > d(A, B)**2 + d(B, C)**2 + d(C, D)**2 + d(D, A)**2 + tol:
            return False
    return True


def tree4_ok(d, pts, tol=1e-12):
    for A, B, C, D in itertools.combinations(pts, 4):
        s = sorted([d(A, B) + d(C, D), d(A, C) + d(B, D), d(A, D) + d(B, C)])
        if s[2] > s[1] + tol:
            return False
    return True


# 1 and 2
ok_q = ok_t = True
trials = 0
for k in range(4, 8):
    for _ in range(150):
        nb = rng.integers(2, k + 1)
        blocks = rng.integers(0, nb, size=k)
        used = sorted(set(blocks))
        th = rng.dirichlet(np.ones(len(used)) * rng.choice([0.3, 1, 3]))
        tb = {b: th[i] for i, b in enumerate(used)}
        d = lambda i, j: 0.0 if blocks[i] == blocks[j] else tb[blocks[i]] + tb[blocks[j]]
        ok_q &= quad_ok(d, range(k)); ok_t &= tree4_ok(d, range(k)); trials += 1
    # vertices of the simplex = single-block flattening ranks, and two-block cuts
    for S in itertools.chain.from_iterable(itertools.combinations(range(k), r) for r in range(1, k)):
        d = lambda i, j: 1.0 if ((i in S) != (j in S)) else 0.0
        ok_q &= quad_ok(d, range(k)); trials += 1
check(f"quantum functionals with groupings and all cuts, k = 4..7 ({trials} points): four-point inequality", ok_q)
check("same points: wire metrics are tree metrics", ok_t)

# 3
ok_e = True
for _ in range(3000):
    P = rng.normal(size=(4, rng.integers(1, 5)))
    ok_e &= quad_ok(lambda i, j: float(np.linalg.norm(P[i] - P[j])), range(4))
check("Euclidean placements (dimensions 1 to 4): four-point inequality", ok_e)

# 4 control: corners (0,0),(1,0),(1,1),(0,1); average of vertical and horizontal midline cuts
corner = [(0, 0), (1, 0), (1, 1), (0, 1)]
ham = lambda i, j: 0.5 * ((corner[i][0] != corner[j][0]) + (corner[i][1] != corner[j][1]))
check("control: two-cut average on the square violates the inequality", not quad_ok(ham, range(4)))

# 5
gm = lambda r: float(np.sqrt(r[0] * r[1]))
U, V = (2, 1), (1, 2)
UV = (U[0] + V[0], U[1] + V[1])
check(f"paper's example: gm(U) = gm(V) = {gm(U):.4f}, gm(U+V) = {gm(UV):.1f}, additivity {gm(U)+gm(V):.4f}",
      abs(gm(U) - np.sqrt(2)) < 1e-12 and abs(gm(UV) - 3) < 1e-12 and gm(UV) > gm(U) + gm(V))


# 6
ok6 = True
for _ in range(40):
    k = int(rng.integers(3, 7)); P = rng.normal(size=(k, 2))
    A = set(rng.choice(k, size=int(rng.integers(2, k + 1)), replace=False).tolist())
    G = rng.normal(size=(4000, 2)); pr = P @ G.T
    split = 0.0
    for col in pr.T:
        order = np.argsort(col)
        for t in range(k - 1):
            below = set(order[:t + 1].tolist())
            if below & A and A - below:          # threshold in this gap splits A
                split += col[order[t + 1]] - col[order[t]]
    WS = np.sum(pr.max(0) - pr.min(0))
    WA = np.sum(pr[list(A)].max(0) - pr[list(A)].min(0))
    ok6 &= abs(split / WS - WA / WS) < 1e-9
check("hypergraph tensors: W(A)/W(S) equals the share of threshold cuts splitting A (Crofton)", ok6)

print("ALL PASS" if not fails else f"{len(fails)} FAIL")
