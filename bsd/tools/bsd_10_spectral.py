"""Round 124: BSD Ch. 10, Sections 10.25-10.30: the rank bound r <= 2/beta and Lemma 10.80 (spectral concentration),
with the arithmetic of its proof and the passage to P(rank G_m < d) <= 8C/m.

Checks:
  - E_eps[(eps^T G eps)^2] = (tr G)^2 + 2||G||_F^2 - 2 sum G_ii^2 (exact enumeration of signs);
  - cross moments diag(r, r, r/2) in the order 11, 22, 12 give E X = 2r + 1 for X = <g, T>_beta/m, beta = 1/r;
  - with E det T_i = 0, E[det(T) B(g)]/m^2 = r^2 + r/2 (Isserlis on a Gaussian label model built with exactly these
    cross moments; also Monte Carlo on a non-Gaussian model, with the one-row terms giving O(1/m));
  - E[tau X] = r(2r + 1) + O(1/m) when E(h_i | labels) = E(h_i | L_i) (non-Gaussian simulation);
  - r(2r + 1) - (r^2 + r/2) = r^2 + 2r^2/d with d = 4r, and the pointwise identity
    (tau - r)^2 + 2 sum_j (lambda_j - r/d)^2 = tau^2 + 2 sum lambda_j^2 - 2r tau - 4(r/d) tau + r^2 + 2r^2/d,
    so E tau = r turns the bound into the lemma;
  - a missing eigenvalue costs 2(r/d)^2 = 1/8, so P(rank < d) <= 8C/m;
  - Example 10.79 (signs) violates (10.93): 3r^2 > r^2 + r/2; an isotropic model (rows y_i in R^d, E y y^T = (r/d)I)
    has the lemma's quantity of order 1/m, the sign model stays of order 1;
  - Section 10.25 end: a G-orthonormal list u_1..u_r gives sum |G(u_j, u_k)|^2 = r = lambda(B), and 2r >= beta r^2
    gives r <= 2 r_an;
  - the exponential bound (1 - p)^{floor(m/d)} from independent disjoint groups (simulation);
  - E tr(P A_l) = 0 with A_l >= 0 forces A_l P = 0.
"""
import itertools, math
import numpy as np
rng = np.random.default_rng(124)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

good = True
for m in (1, 2, 3, 5, 7):
    A = rng.normal(size=(m, m)); G = A@A.T
    vals = [(np.array(e)@G@np.array(e))**2 for e in itertools.product((-1, 1), repeat=m)]
    good &= abs(np.mean(vals) - ((np.trace(G))**2 + 2*np.sum(G*G) - 2*np.sum(np.diag(G)**2))) < 1e-8*np.mean(vals)
check(good, "E_eps[G(eps)^2] = (tr G)^2 + 2||G||_F^2 - 2 sum G_ii^2 (exact over all signs)")

def isserlis(cov, idx):
    a, b, c, d = idx
    return cov[a, b]*cov[c, d] + cov[a, c]*cov[b, d] + cov[a, d]*cov[b, c]
good = True
for r in (1, 2, 3, 5):
    beta = 1/r
    ST = np.array([[1.0, 0.6, 0.0], [0.6, 1.3, 0.0], [0.0, 0.0, 0.6]])   # cov of (T11, T22, T12); E det T = 0.6 - 0.6 = 0
    good &= abs(ST[0, 1] - ST[2, 2]) < 1e-15
    C = np.diag([r, r, r/2])                                             # E[g_a T_b] (rows: g, cols: T)
    Mg = C@np.linalg.inv(ST)                                             # g = Mg T + noise
    Sg = Mg@ST@Mg.T + 0.7*np.eye(3)
    cov = np.block([[ST, (Mg@ST).T], [Mg@ST, Sg]])                       # order T11, T22, T12, g11, g22, g12
    good &= np.allclose(cov[3:, :3], C)
    EX = C[0, 0] + C[1, 1] + 2*beta*C[2, 2]
    good &= abs(EX - (2*r + 1)) < 1e-12
    T11, T22, T12, g11, g22, g12 = range(6)
    val = (isserlis(cov, (T11, T22, g11, g22)) - beta*isserlis(cov, (T11, T22, g12, g12))
           - isserlis(cov, (T12, T12, g11, g22)) + beta*isserlis(cov, (T12, T12, g12, g12)))
    edetT = cov[T11, T22] - cov[T12, T12]
    good &= abs(edetT) < 1e-15 and abs(val - (r*r + r/2)) < 1e-9          # per m^2, exactly (Gaussian sums)
    good &= abs(r*(2*r + 1) - (r*r + r/2) - (r*r + 2*r*r/(4*r))) < 1e-12
check(good, "E X = 2r + 1; E[det T B(g)]/m^2 = r^2 + r/2 by Isserlis (E det T_i = 0, cross moments diag(r, r, r/2)); r(2r+1) - (r^2 + r/2) = r^2 + 2r^2/d")

# non-Gaussian model: labels L_i = (T_i, g_i) with T_i from a discrete law, g_i = Mg T_i + Rademacher noise; h_i depends on L_i
r = 2; beta = 1/r
ST = np.array([[1.0, 0.6, 0.0], [0.6, 1.3, 0.0], [0.0, 0.0, 0.6]]); C = np.diag([r, r, r/2.]); Mg = C@np.linalg.inv(ST)
Lc = np.linalg.cholesky(ST)
def labels(n, m):
    z = rng.choice([-1.0, 1.0], size=(n, m, 3))*np.sqrt(1.0) + 0.0
    z = (z + rng.choice([-1.0, 1.0], size=(n, m, 3)))/math.sqrt(2)   # mean 0, var 1, not Gaussian
    T = z@Lc.T; g = T@Mg.T + 0.8*rng.choice([-1.0, 1.0], size=(n, m, 3))
    return T, g
res = {}
for m in (4, 16, 64):
    n = 40000; T, g = labels(n, m); Ts, gs = T.sum(1), g.sum(1)
    detT = Ts[:, 0]*Ts[:, 1] - Ts[:, 2]**2; Bg = gs[:, 0]*gs[:, 1] - beta*gs[:, 2]**2
    X = (gs[:, 0]*Ts[:, 0] + gs[:, 1]*Ts[:, 1] + 2*beta*gs[:, 2]*Ts[:, 2])/m
    h = r + 0.5*(T[:, :, 0]**2 - ST[0, 0]) + 0.3*g[:, :, 2]            # E h_i = r, depends only on L_i
    tau = h.sum(1)/m
    res[m] = (np.mean(detT*Bg)/m**2, np.mean(tau*X), np.mean(X))
good = abs(res[64][0] - (r*r + r/2)) < 0.25 and abs(res[64][1] - r*(2*r + 1)) < 0.4 and abs(res[64][2] - (2*r + 1)) < 0.1
check(good, "non-Gaussian labels, r = 2: E[det T B(g)]/m^2 = %.3f, %.3f, %.3f -> 5; E[tau X] = %.3f, %.3f, %.3f -> 10 (m = 4, 16, 64)"
      % (res[4][0], res[16][0], res[64][0], res[4][1], res[16][1], res[64][1]))

good = True
for _ in range(200):
    r = rng.integers(1, 6); d = 4*r; k = rng.integers(1, d + 1)
    lam = np.r_[rng.uniform(0, 2*r/d, size=k), np.zeros(d - k)]; tau = lam.sum()
    lhs = (tau - r)**2 + 2*np.sum((lam - r/d)**2)
    rhs = tau**2 + 2*np.sum(lam**2) - 2*r*tau - 4*(r/d)*tau + r*r + 2*r*r/d
    good &= abs(lhs - rhs) < 1e-9
check(good and abs(2*(1/4)**2 - 1/8) < 1e-15, "pointwise identity behind the lemma; a missing eigenvalue costs 2(r/d)^2 = 1/8, so P(rank < d) <= 8C/m")

def lemma_q(Gm, r, d):
    m = Gm.shape[0]; ev = np.sort(np.linalg.eigvalsh(Gm/m))[::-1]; pos = ev[ev > 1e-10]
    lam = np.r_[pos, np.zeros(max(0, d - len(pos)))][:d]
    return (np.trace(Gm)/m - r)**2 + 2*np.sum((lam - r/d)**2)
r = 1; d = 4
iso, sgn = [], []
for m in (8, 32, 128):
    qi, qs = [], []
    for _ in range(300):
        Y = rng.normal(size=(m, d))*math.sqrt(r/d); qi.append(lemma_q(Y@Y.T, r, d))
        xi = rng.choice([-1, 1], size=m); qs.append(lemma_q(r*np.outer(xi, xi), r, d))
    iso.append(np.mean(qi)*m); sgn.append(np.mean(qs))
check(max(iso)/min(iso) < 2.5 and min(sgn) > 0.5 and 3*r*r > r*r + r/2,
      "isotropic model: m x E[quantity] = %.2f, %.2f, %.2f (order 1/m); Example 10.79 signs: E = %.3f, %.3f, %.3f (order 1), violating 3r^2 <= r^2 + r/2" % (*iso, *sgn))

good = True
for r_an in (1, 2, 3):
    beta = 1/r_an
    for rr in range(1, 12):
        U = np.linalg.qr(rng.normal(size=(12, 12)) + 1j*rng.normal(size=(12, 12)))[0][:, :rr]
        Gm = U@U.conj().T
        good &= abs(np.sum(np.abs(U.conj().T@Gm@U)**2) - rr) < 1e-9
        good &= ((2*rr >= beta*rr*rr) == (rr <= 2*r_an))
check(good, "Section 10.25: sum_jk |G(u_j, u_k)|^2 = r on a G-orthonormal list, and 2r >= beta r^2 iff r <= 2 r_an")

p = 0.3; d = 4; good = True
for m in (4, 9, 16):
    ng = m//d; trials = rng.random((200000, max(ng, 1))) < p
    fail = np.mean(~trials[:, :ng].any(1)) if ng > 0 else 1.0
    good &= abs(fail - (1 - p)**ng) < 5e-3
A = rng.normal(size=(6, 3)); Ab = A@A.T; Pk = np.eye(6) - Ab@np.linalg.pinv(Ab)
samples = []
for _ in range(500):
    W = rng.normal(size=(6, 6)); Wp = (np.eye(6) - Pk)@W; samples.append(Wp@Wp.T)
good &= all(np.allclose(S@Pk, 0) for S in samples) and abs(np.mean([np.trace(Pk@S) for S in samples])) < 1e-10
check(good, "P(rank < d) <= (1 - p)^{floor(m/d)} on independent groups; A_l >= 0 with E tr(P A_l) = 0 gives A_l P = 0")
print("ALL PASS" if ok_all else "SOME FAIL")
