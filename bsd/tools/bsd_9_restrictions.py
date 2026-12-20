"""Round 141: BSD §§9.7-9.8 (accumulated loss, Lemma 9.26; decoupling, Prop 9.28): the matrix algebra.

Checks:
 1. Installation (Example 9.27): for K = [[X, C],[C*, cI - S]] with S > 0, the installed matrix
    K' = [[X,0],[0,-cI]] + [C; cI] S^-1 [C; cI]*  satisfies  K'^-1 = K^-1 - diag(0, I/c), so installation
    subtracts the same positive matrix from every inverse (the paper's reason the margin persists).
 2. (9.25) -> (9.27): installing the auxiliary block (S = rI) gives exactly (9.27): old block X + CC*/r,
    old-individual cross block CU* + C(-rU*)/r = 0, individual block (D - 1/ran)I + (1-eps)UU*; and at r = 1-eps
    the principal block of (9.25) without the auxiliary anchors is (9.19).
 3. (9.26): conditioning on the individuals leaves pivot r eps/(r+eps); the divisor ratio (eps/p)^(ran d) =
    ((r+eps)/r)^(ran d) is 1 + O(eps) uniformly for r in [1-eps, M0].
 4. Equality for kernels: H - H(H+eps I)^-1 H = eps H (H+eps I)^-1 <= eps I for H >= 0, and every last pivot of a
    principal submatrix of a PSD matrix is at most its diagonal entry. Woodbury (9.11).
 5. (p-1)/(1+s(p-1)) <= p-1 for p > 0 and s in [0,1] (portions fit). Control: s = 2 fails.
 6. Lemma 9.26's modularity step in a model: W0 = R^L with a rank-one head quotient pi, C the graph of an injection
    of the old output O = R^m, V1 <= O of rank v with deficit b = v - dim(C n V1 (x) W0). Then the join has rank
    m + Lv - (v - b), its image under 1 (x) pi has rank m, and its kernel has rank (L-1)v + b, exceeding
    V1 (x) ker pi by exactly b.
"""
import random
import numpy as np

random.seed(141); rng = np.random.default_rng(141)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1
def rk(M, tol=1e-8):
    return 0 if M.size == 0 else int((np.linalg.svd(M, compute_uv=False) > tol * max(1, np.abs(M).max())).sum())
def pd(n, scale=1.0):
    A = rng.standard_normal((n, n)); return scale * (A @ A.T + 0.5 * np.eye(n))

# 1. installation
worst = 0.0
for t in range(300):
    m, k = rng.integers(1, 4), rng.integers(1, 4)
    X = pd(m); C = rng.standard_normal((m, k)); S = pd(k); c = 10 ** rng.uniform(0.5, 2.5)
    K = np.block([[X, C], [C.T, c*np.eye(k) - S]])
    if abs(np.linalg.det(K)) < 1e-8: continue
    col = np.vstack([C, c*np.eye(k)])
    Kp = np.block([[X, np.zeros((m, k))], [np.zeros((k, m)), -c*np.eye(k)]]) + col @ np.linalg.solve(S, col.T)
    Q = np.zeros((m+k, m+k)); Q[m:, m:] = np.eye(k)/c
    worst = max(worst, np.abs(np.linalg.inv(Kp) - (np.linalg.inv(K) - Q)).max() / (1 + np.abs(np.linalg.inv(K)).max()))
report("installation: K'^-1 = K^-1 - diag(0, I/c) (300 random cases, max rel err %.1e)" % worst, worst < 1e-8)

# 2. (9.25) -> (9.27)
ok = True
for t in range(200):
    m, d, N = rng.integers(1, 4), rng.integers(1, 3), rng.integers(1, 5)
    ran = rng.integers(1, 4); delta = rng.uniform(0.01, 0.5); eps = delta**2
    r = rng.uniform(1 - eps, 3.0); c = 50.0; D = 100.0
    X = pd(m); B = rng.standard_normal((m, m)); Y = rng.standard_normal((m, d))
    U = np.kron(np.eye(d), np.ones((N, 1))) / np.sqrt(N)          # dN x d isometry
    C = np.sqrt(delta) * B @ Y
    I_d, I_dN = np.eye(d), np.eye(d*N)
    K925 = np.block([[X, C, C @ U.T],
                     [C.T, (c - r)*I_d, -r*U.T],
                     [U @ C.T, -r*U, (D - 1/ran)*I_dN - (r + eps - 1)*U @ U.T]])
    col = np.vstack([C, c*I_d, -r*U])
    base = K925.copy(); base[m:m+d, :] = 0; base[:, m:m+d] = 0; base[m:m+d, m:m+d] = -c*I_d
    Kins = base + col @ col.T / r
    K927 = np.block([[X + C @ C.T/r, c*C/r, np.zeros((m, d*N))],
                     [c*C.T/r, (-c + c*c/r)*I_d, -c*U.T],
                     [np.zeros((d*N, m)), -c*U, (D - 1/ran)*I_dN + (1 - eps)*U @ U.T]])
    ok &= np.allclose(Kins, K927, atol=1e-9)
    ok &= np.allclose(C @ C.T / r, (delta/r) * B @ Y @ Y.T @ B.T)
    # inverse relation for the 3-block version too
    Q = np.zeros_like(K925); Q[m:m+d, m:m+d] = I_d/c
    if abs(np.linalg.det(K925)) > 1e-6:
        ok &= np.allclose(np.linalg.inv(K927), np.linalg.inv(K925) - Q, atol=1e-7)
    # at r = 1 - eps the block without auxiliary anchors is (9.19)
    r0 = 1 - eps
    K_r0 = np.block([[X, C @ U.T], [U @ C.T, (D - 1/ran)*I_dN - (r0 + eps - 1)*U @ U.T]])
    K919 = np.block([[X, np.sqrt(delta)*B @ Y @ U.T], [np.sqrt(delta)*U @ Y.T @ B.T, (D - 1/ran)*I_dN]])
    ok &= np.allclose(K_r0, K919)
report("(9.25) installs to (9.27) exactly: old block +(delta/r)BYY*B*, cross block 0, inverse shifted by I/c; "
       "r = 1-eps gives (9.19)", ok)

# 3. (9.26) conditioning and divisor ratio
ok = True; worst_ratio = 0
for t in range(2000):
    eps = 10 ** rng.uniform(-6, -1); M0 = rng.uniform(2.01, 20); r = rng.uniform(1 - eps, M0)
    ran, d = rng.integers(1, 5), rng.integers(1, 6)
    R = np.array([[r, r], [r, r + eps]])
    pivot = R[0, 0] - R[0, 1]**2 / R[1, 1]
    ok &= abs(pivot - r*eps/(r + eps)) < 1e-12 * max(1, r)
    k = ran*d; ratio = (eps/pivot) ** k
    ok &= ratio - 1 <= (1 - eps) ** (-k) - 1 + 1e-12          # worst case r = 1 - eps
    if eps <= 1e-2: worst_ratio = max(worst_ratio, (ratio - 1) / (k*eps))
ok &= worst_ratio <= 1.25
report("(9.26): pivot r eps/(r+eps); (eps/p)^(ran d) - 1 <= (1-eps)^-(ran d) - 1, and <= %.2f ran d eps for eps <= 1e-2"
       % worst_ratio, ok)

# 4. kernel equality inputs
ok = True
for t in range(500):
    n = rng.integers(1, 6); H = pd(n, 10 ** rng.uniform(-2, 2)); eps = 10 ** rng.uniform(-4, 0)
    lhs = H - H @ np.linalg.solve(H + eps*np.eye(n), H)
    rhs = eps * H @ np.linalg.inv(H + eps*np.eye(n))
    ok &= np.allclose(lhs, rhs, atol=1e-8 * (1 + np.abs(H).max()))
    ok &= np.linalg.eigvalsh(eps*np.eye(n) - (lhs + lhs.T)/2).min() > -1e-8
    G = pd(n)
    for j in range(n):
        idx = list(range(j + 1))
        sub = G[np.ix_(idx, idx)]
        piv = sub[j, j] - (sub[j, :j] @ np.linalg.solve(sub[:j, :j], sub[:j, j]) if j else 0)
        ok &= piv <= sub[j, j] + 1e-10
    P = rng.standard_normal((n, rng.integers(1, 4))); X = pd(n)
    ok &= np.allclose(np.linalg.inv(np.linalg.inv(X) + P @ P.T), X - X @ P @ np.linalg.solve(np.eye(P.shape[1]) + P.T @ X @ P, P.T @ X))
report("eps H(H+eps)^-1 = H - H(H+eps)^-1 H <= eps I; last pivots <= diagonal entries; Woodbury (9.11)", ok)

# 5. portions fit
ok = all((p - 1)/(1 + s*(p - 1)) <= p - 1 + 1e-12 for p in np.linspace(0.01, 30, 300) for s in np.linspace(0, 1, 41))
bad = any((p - 1)/(1 + 2*(p - 1)) > p - 1 + 1e-12 for p in np.linspace(0.01, 0.49, 50))
report("(p-1)/(1+s(p-1)) <= p-1 for p > 0, s in [0,1]; control s = 2 fails", ok and bad)

# 6. modularity step of Lemma 9.26
ok = True; seen_b = set()
for t in range(400):
    m, L = rng.integers(2, 5), rng.integers(2, 4)
    v = rng.integers(1, m + 1)
    h0 = np.zeros(L); h0[0] = 1.0                  # head direction; pi = first coordinate
    kerpi = np.eye(L)[:, 1:]                       # ker pi
    # graph map o -> o (x) h0 + phi(o), phi into O (x) ker pi with random rank
    rphi = rng.integers(0, m + 1)
    Phi = rng.standard_normal((m*(L - 1), rphi)) @ rng.standard_normal((rphi, m))
    Cmap = np.kron(np.eye(m), h0.reshape(L, 1)) + np.kron(np.eye(m), kerpi) @ Phi
    V1 = rng.standard_normal((m, v))
    V1p = np.kron(V1, np.eye(L))                    # V1 (x) W0
    inter = m + V1p.shape[1] - rk(np.hstack([Cmap, V1p]))
    b = v - inter; seen_b.add(int(b))
    join = np.hstack([Cmap, V1p]); jr = rk(join)
    ok &= jr == m + L*v - (v - b)
    proj = np.kron(np.eye(m), h0.reshape(1, L))     # 1 (x) pi
    ok &= rk(proj @ join) == m
    kr = jr - m
    ok &= kr == (L - 1)*v + b
    ok &= rk(np.kron(V1, kerpi)) == (L - 1)*v
report("Lemma 9.26 modularity: join rank m+Lv-(v-b), image m, kernel (L-1)v+b (losses b seen: %s)"
       % sorted(seen_b), ok and len(seen_b) > 1)

print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
