"""Round 130: BSD §9.3 (Lemma 9.14, the covariance rule) and the linear algebra of §9.4 (Lemma 9.19).

Checks:
  - realizing a covariance: for B, Z0 with I - BB* > 0 and L*L = I + Z0*Z0, hidden columns (B; Z0)L^{-1} on
    (displayed; extra) anchors give displayed covariance (I - BB*)^{-1}; any X >= I is realized by I - X^{-1} = BB*;
  - two realizations with the same displayed covariance give the same Schur complement D0 - Q*XQ on individual
    groups queried on the displayed anchors, so the same normalized rank (Ch. 8's volume, r = 2);
  - comparing realizations: B = B_* U* with U*U = I; the hidden block [[I, sU], [sU*, I]] has Schur complement
    (1 - s^2)I, acts by 1 + s on (B, B_*)*, and eliminating it leaves I - 2BB*/(1 + s);
  - Lemma 9.19: (D + s qq*)^{-1} - D^{-1} = -s D^{-1}qq*D^{-1}/(1 + s q*D^{-1}q), which vanishes on columns orthogonal
    (under D^{-1}) to q; det ratio 1 + s q*Xq with X the displayed block of D^{-1} when q lives on displayed anchors;
    so the volume is multiplied by (1 + s q*Xq)^{r_an} and the Schur complement on the other groups is unchanged;
  - nested covariances: realizing a larger covariance by appending columns factoring the difference of the two
    matrices I - X^{-1}, the intermediate covariances lie between the two (Loewner order).
"""
import math
import numpy as np
rng = np.random.default_rng(130)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)
def cdet(M): return 1.0 if M.shape[0] == 0 else np.linalg.det(M)
def F(M, r):
    N = M.shape[0]; tot = 0
    import itertools
    for c in itertools.product(range(r), repeat=N):
        pr = 1
        for col in range(r):
            idx = [i for i in range(N) if c[i] == col]
            if idx: pr *= cdet(M[np.ix_(idx, idx)])
        tot += pr
    return float(np.real(tot))
def crand(a, b, s=1.0): return (rng.normal(size=(a, b)) + 1j*rng.normal(size=(a, b)))*s
def disp_cov(R, ndisp):
    a = R.shape[0]; X = np.linalg.inv(np.eye(a) - R@R.conj().T); return X[:ndisp, :ndisp]

good = True
for _ in range(100):
    nd, ne, h = rng.integers(1, 4), rng.integers(1, 4), rng.integers(1, 4)
    B = crand(nd, h, 0.25)
    if np.linalg.eigvalsh(np.eye(nd) - B@B.conj().T).min() <= 0: continue
    Z0 = crand(ne, h, 0.8)
    L = np.linalg.cholesky(np.eye(h) + Z0.conj().T@Z0).conj().T          # L*L = I + Z0*Z0
    R = np.vstack([B, Z0])@np.linalg.inv(L)
    good &= np.allclose(disp_cov(R, nd), np.linalg.inv(np.eye(nd) - B@B.conj().T))
    Xt = np.linalg.inv(np.eye(nd) - B@B.conj().T)
    w, V = np.linalg.eigh(np.eye(nd) - np.linalg.inv(Xt)); Bf = V@np.diag(np.sqrt(np.maximum(w, 0)))
    good &= np.allclose(np.linalg.inv(np.eye(nd) - Bf@Bf.conj().T), Xt)
check(good, "realizing a covariance: columns (B; Z0)L^-1 give displayed covariance (I - BB*)^-1; X >= I realized via I - X^-1 = BB*")

good = True; r = 2
for _ in range(6):
    nd = 2; B = crand(nd, 2, 0.3)
    if np.linalg.eigvalsh(np.eye(nd) - B@B.conj().T).min() <= 0: continue
    X = np.linalg.inv(np.eye(nd) - B@B.conj().T); vals = []
    for ne in (1, 3):
        Z0 = crand(ne, 2, 0.7); L = np.linalg.cholesky(np.eye(2) + Z0.conj().T@Z0).conj().T
        R = np.vstack([B, Z0])@np.linalg.inv(L); a = nd + ne
        Q = np.vstack([crand(nd, 2, 0.3), np.zeros((ne, 2))]); D0 = np.diag([1.5, 1.2])
        M = np.block([[np.eye(a), R, Q], [R.conj().T, np.eye(2), np.zeros((2, 2))], [Q.conj().T, np.zeros((2, 2)), D0]])
        base = M[:a + 2, :a + 2]
        schur = D0 - M[a + 2:, :a + 2]@np.linalg.inv(base)@M[:a + 2, a + 2:]
        good &= np.allclose(schur, D0 - Q[:nd].conj().T@X@Q[:nd])
        vals.append(F(schur, r))
    # same queries for both realizations
    Qd = crand(nd, 2, 0.3); res = []
    for ne in (1, 3):
        Z0 = crand(ne, 2, 0.7); L = np.linalg.cholesky(np.eye(2) + Z0.conj().T@Z0).conj().T
        R = np.vstack([B, Z0])@np.linalg.inv(L); a = nd + ne
        Q = np.vstack([Qd, np.zeros((ne, 2))]); D0 = np.diag([1.5, 1.2])
        M = np.block([[np.eye(a), R, Q], [R.conj().T, np.eye(2), np.zeros((2, 2))], [Q.conj().T, np.zeros((2, 2)), D0]])
        base = M[:a + 2, :a + 2]; schur = D0 - M[a + 2:, :a + 2]@np.linalg.inv(base)@M[:a + 2, a + 2:]
        res.append(F(schur, r))
    good &= abs(res[0] - res[1]) < 1e-9
check(good, "Lemma 9.14: two realizations with the same displayed covariance give the same Schur complement D0 - Q*XQ and the same normalized volume")

good = True
for _ in range(100):
    nd, k, m = 3, 2, 4
    Bs = crand(nd, k, 0.3); U = np.linalg.qr(crand(m, k))[0]            # U*U = I (m x k)
    B = Bs@U.conj().T
    good &= np.allclose(B@B.conj().T, Bs@Bs.conj().T) and np.allclose(B@U, Bs)
    if np.linalg.eigvalsh(np.eye(nd) - 2*B@B.conj().T).min() <= 0.05: continue
    for s in (0.5, 0.9, 0.99):
        H = np.block([[np.eye(m), s*U], [s*U.conj().T, np.eye(k)]])
        sch = np.eye(k) - s*U.conj().T@(s*U)
        good &= np.allclose(sch, (1 - s*s)*np.eye(k)) and np.linalg.eigvalsh(H).min() > 0
        col = np.vstack([B.conj().T, Bs.conj().T])
        good &= np.allclose(H@col, (1 + s)*col)
        C = np.hstack([B, Bs]); left = np.eye(nd) - C@np.linalg.inv(H)@C.conj().T
        good &= np.allclose(left, np.eye(nd) - 2*B@B.conj().T/(1 + s))
check(good, "comparing realizations: Schur complement (1 - s^2)I, action by 1 + s on (B, B_*)*, residual I - 2BB*/(1 + s)")

good = True
for _ in range(100):
    n, nd = 5, 2
    A = crand(n, n); D = A@A.conj().T + np.eye(n); Di = np.linalg.inv(D)
    q = np.r_[crand(nd, 1, .5)[:, 0], np.zeros(n - nd)]; s = rng.uniform(.1, 2)
    Dn = D + s*np.outer(q, q.conj())
    good &= np.allclose(np.linalg.inv(Dn) - Di, -s*np.outer(Di@q, q.conj()@Di)/(1 + s*(q.conj()@Di@q)))
    X = Di[:nd, :nd]
    good &= abs(np.linalg.det(Dn)/np.linalg.det(D) - (1 + s*(q[:nd].conj()@X@q[:nd]))) < 1e-9
    # a column c with c* D^{-1} q = 0 sees no change
    c = crand(n, 1)[:, 0]
    w = Di@q; c = c - (w.conj()@c)/(w.conj()@w)*w   # make w* c = 0, i.e. q* D^-1 c = 0
    good &= abs(c.conj()@np.linalg.inv(Dn)@c - c.conj()@Di@c) < 1e-9
check(good, "Lemma 9.19: Sherman-Morrison correction vanishes on orthogonal columns; determinant ratio 1 + s q*Xq on the displayed block")

good = True
for _ in range(100):
    nd = 3; X1 = (lambda A: A@A.conj().T + np.eye(nd))(crand(nd, nd, .4)); P = (lambda A: A@A.conj().T)(crand(nd, 2, .3))
    # choose X2 >= X1: I - X2^{-1} = I - X1^{-1} + Delta with Delta >= 0 small
    Delta = P*0.2; M1 = np.eye(nd) - np.linalg.inv(X1); M2 = M1 + Delta
    if np.linalg.eigvalsh(np.eye(nd) - M2).min() <= 0: continue
    X2 = np.linalg.inv(np.eye(nd) - M2)
    good &= np.linalg.eigvalsh(X2 - X1).min() >= -1e-10
    for t in (0.25, 0.5, 0.75):
        Xt = np.linalg.inv(np.eye(nd) - (M1 + t*Delta))
        good &= np.linalg.eigvalsh(Xt - X1).min() >= -1e-10 and np.linalg.eigvalsh(X2 - Xt).min() >= -1e-10
check(good, "nested realizations: appending columns factoring the difference of I - X^-1 gives covariances between the two")
print("ALL PASS" if ok_all else "SOME FAIL")
