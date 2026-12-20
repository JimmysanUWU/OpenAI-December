"""Round 50: RH Section 4.52 (enlarged registers), the linear-algebra facts used.

 (i)  Example 4.138: on (V (x) V) (x) R^A, A = {(1,2),(2,1)}, sigma = (factor swap) x (swap of A) is an involution; on its
      fixed points the copy exchange c equals the factor swap f; and c on the first block of a block sum commutes with
      sigma on each block.
 (ii) Faithfulness: for a group acting simply transitively on an assignment set A, an arrow R[A] (x) X -> R[A] (x) Y
      commuting with the action is a sum over 'matchings' g of (right translation by g) (x) M_g, and is recovered from
      the single column of blocks at one source assignment (checked for S_3 acting on itself).
 (iii) Reversed (4.179) via annihilators: ann(U + W) = ann U ^ ann W and ann(U ^ W) = ann U + ann W in finite dimension.
"""
import numpy as np, itertools
rng = np.random.default_rng(50)
ok = True
n = 3
V2 = n * n
F = np.zeros((V2, V2))
for a in range(n):
    for b in range(n): F[b * n + a, a * n + b] = 1          # factor swap on V (x) V
C = np.array([[0, 1], [1, 0]])                               # swap of the two assignments
sigma = np.kron(F, C)
ok &= np.allclose(sigma @ sigma, np.eye(2 * V2))
w, Q = np.linalg.eigh((np.eye(2 * V2) + sigma) / 2); Fix = Q[:, w > 0.5]
c = np.kron(np.eye(V2), C); f = np.kron(F, np.eye(2))
ok &= np.allclose(c @ Fix, f @ Fix)
blk = lambda M: np.block([[M, np.zeros_like(M)], [np.zeros_like(M), np.eye(M.shape[0])]])
ok &= np.allclose(blk(c) @ np.kron(np.eye(2), sigma), np.kron(np.eye(2), sigma) @ blk(c))
print("Example 4.138: copy exchange = factor swap on invariant points; blockwise exchange commutes with sigma")
# (ii) S_3 acting on itself by left multiplication; arrows commuting with it
G = list(itertools.permutations(range(3)))
mul = lambda p, q: tuple(p[q[i]] for i in range(3))
idx = {g: i for i, g in enumerate(G)}
def Lg(h):
    M = np.zeros((6, 6))
    for g in G: M[idx[mul(h, g)], idx[g]] = 1
    return M
def Rg(h):
    M = np.zeros((6, 6))
    for g in G: M[idx[mul(g, h)], idx[g]] = 1
    return M
dx, dy = 2, 3
Ms = {h: rng.normal(size=(dy, dx)) for h in G}
T = sum(np.kron(Rg(h), Ms[h]) for h in G)                  # sum over matchings
ok &= all(np.allclose(T @ np.kron(Lg(h), np.eye(dx)), np.kron(Lg(h), np.eye(dy)) @ T) for h in G)
e = idx[tuple(range(3))]
col = {g: T[idx[g] * dy:(idx[g] + 1) * dy, e * dx:(e + 1) * dx] for g in G}   # column of blocks at the identity
ok &= all(np.allclose(col[h], Ms[h]) for h in G)
print("equivariant arrow = sum over matchings, recovered from one column of blocks (S_3, simply transitive)")
# (iii) annihilators
N = 6
for _ in range(50):
    U = rng.normal(size=(N, rng.integers(1, N))); W = rng.normal(size=(N, rng.integers(1, N)))
    def ann(S):
        u, s, vt = np.linalg.svd(S.T); r = int(np.sum(s > 1e-9)); return vt[r:].T
    def dim(S): return 0 if S.shape[1] == 0 else np.linalg.matrix_rank(S, 1e-9)
    def inter(A, B):
        if A.shape[1] == 0 or B.shape[1] == 0: return np.zeros((N, 0))
        K = np.hstack([A, -B]); u, s, vt = np.linalg.svd(K); r = int(np.sum(s > 1e-9)); nb = vt[r:].T
        return A @ nb[:A.shape[1]]
    ok &= dim(ann(np.hstack([U, W]))) == dim(inter(ann(U), ann(W)))
    ok &= dim(ann(inter(U, W))) == dim(np.hstack([ann(U), ann(W)]))
print("annihilators exchange sums and intersections (dimension check, 50 random pairs in R^6)")
print("PASS" if ok else "FAIL")
