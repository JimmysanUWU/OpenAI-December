"""Round 150: BSD §§12.3-12.8 (Lemma 12.7 continued: edge induction, Jensen bound, path formula (12.9),
Fitting decomposition, and the spectral construction of an exact cocycle in §12.7, (12.10)-(12.12)).

Checks:
 1. §12.3 edge induction: 32L (2L)^48 exp(-exp L) <= 1/2 from L = 6 on (the "at least half the length remains");
    and the Jensen chain: (e^L/2) E_Q N <= B + k log(1 + C0 alpha_L exp(e^L/2)) for Q with dQ/dP <= e^B and N a sum
    of k independent Bernoulli(p <= C0 alpha_L) under P (exact for small k by enumeration).
 2. (12.9): with values g_X^-1 g_Y for a measurement X -> Y, the path T1' <- A1 -> H <- A2 -> T2' gives
    l1^-1 m1 m2^-1 l2 = value of T1' -> T2' (random unitary frames).
 3. Fitting: for u = D - c on a finite-dimensional space, ker u^k and im u^k stabilize to complementary subspaces,
    and a matrix commuting with D preserves both.
 4. §12.7 spectral rounding on m vertices with U(d) frames and noisy pair values R_ij (block kernel, uniform
    normalization): Q_ij = R_ik R_jk* is a rank-d projector; with e_m the RMS triple defect, ||R - Q||_HS <= e_m for
    the best k; when e_m <= 1/8, G = f(H) is a rank-d projector, ||G - H||_HS <= ||Q - H||_HS, the RMS block
    distance of G from R is <= 3 e_m, (12.11) holds, and (12.12) Z'_ij = G_ii^-1/2 G_ij G_jj^-1/2 is an exact
    unitary cocycle. Pair values are unitary (noise exp(iA), A Hermitian), with no exact inverse law between
    R_ij and R_ji. Control: large noise (e_m > 1/8) breaks the eigenvalue gap; e_m <= 1/8 is sufficient only.
"""
import itertools, math
import numpy as np
rng = np.random.default_rng(150)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1
def haar(d):
    Z = (rng.standard_normal((d, d)) + 1j*rng.standard_normal((d, d)))/np.sqrt(2)
    Q, R = np.linalg.qr(Z); return Q @ np.diag(np.diag(R)/abs(np.diag(R)))

# 1
L0 = next(L for L in range(1, 50) if math.log(32*L) + 48*math.log(2*L) - math.exp(L) <= math.log(0.5))
ok = all(math.log(32*L) + 48*math.log(2*L) - math.exp(L) <= math.log(0.5) for L in range(L0, 60))
for t in range(300):
    k = rng.integers(1, 9); Lr = rng.uniform(1, 3); s = math.exp(Lr)/2
    p = rng.uniform(0, 1) * rng.choice([1e-3, 1e-1, 0.5]); C0a = p
    B = rng.uniform(0, 3)
    states = list(itertools.product((0, 1), repeat=int(k)))
    P = np.array([np.prod([p if b else 1 - p for b in st]) for st in states]); Nv = np.array([sum(st) for st in states])
    w = np.exp(rng.uniform(-3, B, len(states))); Q = P*w; Q /= Q.sum()
    if np.max(Q/P) > np.exp(B):            # rescale to respect the likelihood bound
        continue
    lhs = s*np.sum(Q*Nv); rhs = B + k*math.log(1 + C0a*math.exp(s))
    ok &= lhs <= rhs + 1e-9
report("edge induction holds from L = %d; Jensen chain s E_Q N <= B + k log(1 + p e^s)" % L0, ok and L0 <= 8)

# 2
ok = True
for t in range(200):
    d = rng.integers(1, 4); g = {X: haar(d) for X in ("T1", "A1", "H", "A2", "T2")}
    val = lambda X, Y: np.linalg.inv(g[X]) @ g[Y]
    l1, m1, m2, l2 = val("A1", "T1"), val("A1", "H"), val("A2", "H"), val("A2", "T2")
    ok &= np.allclose(np.linalg.inv(l1) @ m1 @ np.linalg.inv(m2) @ l2, val("T1", "T2"))
report("(12.9): l1^-1 m1 m2^-1 l2 equals the direct value T1' -> T2'", ok)

# 3
ok = True
for t in range(200):
    n = rng.integers(2, 7)
    # D with repeated eigenvalue c and Jordan blocks
    J = np.diag(rng.integers(0, 3, n).astype(float)); J += np.diag(rng.integers(0, 2, n - 1).astype(float), 1)
    S = rng.standard_normal((n, n)); D = S @ J @ np.linalg.inv(S); c = J[0, 0]
    u = D - c*np.eye(n); un = np.linalg.matrix_power(u, n)
    r_ker = n - np.linalg.matrix_rank(un, tol=1e-6); r_im = np.linalg.matrix_rank(un, tol=1e-6)
    ok &= r_ker + r_im == n
    Kb = np.linalg.svd(un)[2][r_im:].conj().T; Ib = np.linalg.svd(un)[0][:, :r_im]
    ok &= np.linalg.matrix_rank(np.hstack([Kb, Ib]), tol=1e-6) == n
    # a polynomial in D commutes with D and preserves both
    Pm = D @ D - 3*D + np.eye(n)
    proj_out = lambda Bs, v: v - Bs @ np.linalg.lstsq(Bs, v, rcond=None)[0] if Bs.shape[1] else v
    ok &= np.allclose(proj_out(Kb, Pm @ Kb), 0, atol=1e-6) and np.allclose(proj_out(Ib, Pm @ Ib), 0, atol=1e-6)
report("Fitting decomposition: ker u^n and im u^n complementary and preserved by maps commuting with D", ok)

# 4
def build(m, d, noise):
    U = [haar(d) for _ in range(m)]
    R = np.zeros((m, m, d, d), complex)
    for i in range(m):
        for j in range(m):
            if i == j: R[i, j] = np.eye(d); continue
            A = rng.standard_normal((d, d)) + 1j*rng.standard_normal((d, d)); A = noise*(A + A.conj().T)/2
            w_, V_ = np.linalg.eigh(A)
            R[i, j] = np.linalg.inv(U[i]) @ ((V_ * np.exp(1j*w_)) @ V_.conj().T) @ U[j]     # unitary values
    return U, R
def op(K):              # block kernel -> matrix with uniform normalization
    m, _, d, _ = K.shape
    return K.transpose(0, 2, 1, 3).reshape(m*d, m*d) / m
def blocks(M, m, d):
    return M.reshape(m, d, m, d).transpose(0, 2, 1, 3) * m
ok = True; ctrl_broke = 0; details = []
for (m, d, noise) in [(40, 2, 0.003), (60, 2, 0.006), (40, 3, 0.004), (80, 1, 0.01), (30, 2, 0.1), (30, 2, 1.0), (30, 3, 2.0)]:
    U, R = build(m, d, noise)
    # RMS triple defect over all triples (with repetitions)
    defect = np.zeros((m, m, m))
    for k in range(m):
        Qk = np.einsum('iab,jcb->ijac', R[:, k], R[:, k].conj())
        defect[:, :, k] = np.sum(np.abs(R - Qk)**2, axis=(2, 3))
    em = math.sqrt(defect.mean())
    kbest = int(np.argmin(defect.mean(axis=(0, 1))))
    Qb = np.einsum('iab,jcb->ijac', R[:, kbest], R[:, kbest].conj())
    Qop = op(Qb); Rop = op(R)
    Hk = (R + R.transpose(1, 0, 3, 2).conj())/2; Hop = op(Hk)
    isproj = np.allclose(Qop @ Qop, Qop, atol=1e-9) and abs(np.trace(Qop).real - d) < 1e-9
    hs = lambda A: np.linalg.norm(A)                 # Frobenius of the normalized operator = RMS of blocks / m... see below
    # with uniform normalization, HS norm of the operator = sqrt(mean_ij ||K_ij||^2)
    dist_RQ = hs(Rop - Qop); dist_HQ = hs(Hop - Qop)
    w, V = np.linalg.eigh(Hop)
    f = np.clip((w - 0.25)/0.5, 0, 1)
    G = (V * f) @ V.conj().T
    gap_ok = np.all((w < 0.25) | (w > 0.75))
    if em <= 1/8:
        rankd = gap_ok and abs(np.sum(w > 0.75) - d) == 0 and np.allclose(G @ G, G, atol=1e-8)
        ok &= isproj and dist_RQ <= em + 1e-12 and dist_HQ <= em + 1e-12 and rankd
        ok &= hs(G - Hop) <= hs(Qop - Hop) + 1e-12
        Gb = blocks(G, m, d)
        rms_GR = math.sqrt(np.mean(np.sum(np.abs(Gb - R)**2, axis=(2, 3))))
        ok &= rms_GR <= 3*em + 1e-12
        diag_err = np.mean([np.linalg.norm(Gb[i, i] - np.eye(d)) for i in range(m)])
        tr = np.sum(np.abs(np.linalg.eigvalsh(G - Qop)))
        ok &= diag_err <= tr + 1e-12 and tr <= 2*math.sqrt(2*d)*em + 1e-12
        isq = [None]*m
        for i in range(m):
            ww, VV = np.linalg.eigh(Gb[i, i]); isq[i] = (VV / np.sqrt(ww)) @ VV.conj().T
        Zp = np.einsum('iab,ijbc,jcd->ijad', np.array(isq), Gb, np.array(isq))
        unit = all(np.allclose(Zp[i, j] @ Zp[i, j].conj().T, np.eye(d), atol=1e-8) for i in range(m) for j in range(m))
        coc = all(np.allclose(Zp[i, j] @ Zp[j, k], Zp[i, k], atol=1e-8)
                  for i, j, k in (rng.integers(0, m, 3) for _ in range(300)))
        ok &= unit and coc
        dist_true = np.mean([np.linalg.norm(Zp[i, j] - np.linalg.inv(U[i]) @ U[j]) for i in range(m) for j in range(m)])
        details.append("m=%d d=%d e_m=%.3f mean|Z'-true|=%.3f" % (m, d, em, dist_true))
    else:
        if not gap_ok: ctrl_broke += 1
        details.append("m=%d d=%d e_m=%.2f (control) gap %s" % (m, d, em, "kept" if gap_ok else "lost"))
report("§12.7 spectral rounding: G rank-d projector, distances <= e_m and 3e_m, (12.11), Z' exact unitary cocycle; "
       + "; ".join(details), ok and ctrl_broke >= 1)  # controls: e_m > 1/8; the bound is sufficient, so a gap may survive moderate noise

print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
