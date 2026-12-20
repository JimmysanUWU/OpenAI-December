"""Round 53: RH Ch. 8, choosing the reference object B and the edge law on invariant intervals (L43700-43830).

Checks, in a model where edge labels are Z_ij = g_i^{-1} g_j with random g_i in G = SU(2) (cocycle Z_ij Z_jk = Z_ik):
 (a) the kernel (U, V) -> E pi_l(Z_UV) on types is positive semidefinite (pointwise Gram: pi(Z_ij) = pi(Z_oi)^* pi(Z_oj));
 (b) ||v(V)||^2 = sum_l (c_l/d_l) Re tr E pi_l(Z_VV) <= 1 by unitarity (|tr pi(g)| <= d_l);
 (c) the variance identity sum_i t_i ||v_i - v||^2 = sum_i t_i ||v_i||^2 - ||v||^2 for v = sum t_i v_i, which forces
     every piece to have the tuple v(B) once the weighted mean attains the maximum;
 (d) the pigeonhole step for P(E_eps) > 0: among more edges from a common position than cells of an eps-cover, two
     labels share a cell, and their ratio is the edge between the two copies, within eps of 1 (bi-invariant metric).
"""
import numpy as np
rng = np.random.default_rng(53)
ok = True
def haar_su2():
    q = rng.normal(size=4); q /= np.linalg.norm(q); x, y, z, w = q
    return np.array([[x + 1j*y, z + 1j*w], [-z + 1j*w, x - 1j*y]])
def spin(g, m):            # Sym^m of the standard rep, unitary in the normalized monomial basis
    from math import comb, sqrt
    a, b, c, d = g[0, 0], g[0, 1], g[1, 0], g[1, 1]
    M = np.zeros((m + 1, m + 1), dtype=complex)
    for k in range(m + 1):
        coeff = np.zeros(m + 1, dtype=complex)
        for i in range(m - k + 1):
            for l in range(k + 1):
                coeff[i + l] += comb(m - k, i) * a**i * c**(m - k - i) * comb(k, l) * b**l * d**(k - l)
        for e in range(m + 1): M[m - e, k] += coeff[e]
    S = np.diag([sqrt(comb(m, k)) for k in range(m + 1)])
    return np.linalg.inv(S) @ M @ S
# (a) PSD kernel over 'types': each type has a law for g_type; sample common position o and independent copies
ms = [1, 2, 3]; cl = np.array([0.5, 0.3, 0.2])
T = 4                                    # four types with different laws (biased toward a point)
centers = [haar_su2() for _ in range(T)]
def sample_type(t):
    # concentrate near centers[t] with spread depending on t
    h = haar_su2(); s = 0.3 + 0.2 * t
    v = np.real(np.trace(h)) / 2
    return centers[t] if rng.random() > s else h
n = 3000
K = np.zeros((T, T))
for _ in range(n):
    gs = [sample_type(t) for t in range(T)]
    gs2 = [sample_type(t) for t in range(T)]      # independent second copies: the diagonal uses distinct positions
    for u in range(T):
        for v in range(T):
            g2 = gs2[v] if u == v else gs[v]
            K[u, v] += sum(c / (m + 1) * np.real(np.trace(spin(gs[u].conj().T @ g2, m))) for c, m in zip(cl, ms))
K /= n
w = np.linalg.eigvalsh((K + K.T) / 2)
ok &= w.min() > -0.02          # Monte Carlo tolerance
print(f"(a) kernel sum_l (c_l/d_l) Re tr E pi_l(Z_UV) on 4 types: min eigenvalue {w.min():.2e} >= 0")
# (b) diagonal entries (distinct positions of the same type) are <= 1
ok &= all(K[t, t] <= 1 + 1e-9 for t in range(T))
print(f"(b) ||v(V)||^2 at distinct positions {np.round(np.diag(K), 3)} <= 1 (same position would give exactly 1)")
# (c) variance identity
for _ in range(100):
    k = rng.integers(2, 6); t = rng.dirichlet(np.ones(k)); V = rng.normal(size=(k, 5)); vbar = t @ V
    lhs = sum(t[i] * np.sum((V[i] - vbar) ** 2) for i in range(k)); rhs = sum(t[i] * np.sum(V[i] ** 2) for i in range(k)) - np.sum(vbar ** 2)
    ok &= abs(lhs - rhs) < 1e-10
print("(c) variance identity sum t_i||v_i - v||^2 = sum t_i||v_i||^2 - ||v||^2")
# (d) pigeonhole with the Frobenius-norm metric (bi-invariant on SU(2))
eps = 0.6; cover = 0
grid = [haar_su2() for _ in range(4000)]
centersC = []
for g in grid:                       # greedy eps/2-net as the cover
    if all(np.linalg.norm(g - c) >= eps / 2 for c in centersC): centersC.append(g)
M = len(centersC) + 1
o = haar_su2(); labels = [haar_su2() for _ in range(M)]      # Z_{o b} for M copies
cell = [int(np.argmin([np.linalg.norm(z - c) for c in centersC])) for z in labels]
found = False
for i in range(M):
    for j in range(i + 1, M):
        if cell[i] == cell[j]:
            ratio = labels[i].conj().T @ labels[j]       # Z_{b_i o} Z_{o b_j} = Z_{b_i b_j}
            ok &= np.linalg.norm(ratio - np.eye(2)) < eps + 1e-9; found = True; break
    if found: break
ok &= found
print(f"(d) with {M} copies and a {M-1}-cell eps/2-net, two labels share a cell and their edge is within eps of 1")
print("PASS" if ok else "FAIL")
