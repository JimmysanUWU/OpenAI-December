"""Round 122: BSD Ch. 8 (the order of vanishing in a count of sections), the determinant side of Theorem 8.21.

Checks on the polynomial F(D) = [u_1...u_n] det(I + diag(u) D)^r, with det the fourth root of the real
determinant on quaternionic columns:
  - the germ identity: det_C(I + diag(u) D_C) = (sum_S u^S Moore(D_S))^2 for quaternionic Hermitian D, so the
    fourth root of the real 4n determinant is the multilinear sum of Moore principal minors near the identity;
  - F by subset convolution agrees with the brute-force sum over r-colourings (complex and quaternionic);
  - F(diag(k/r)) = prod k_i; two vertices k1 k2 - r|D12|^2 (= r^2 D11 D22 - r|D12|^2, the opening of Ch. 8);
  - scaling row and column i by s multiplies F by s^2; F affine in each k_i = r D_ii with slope F_{-i};
  - (8.46) F(D[x,t]) = t F(D) - d_[x] F(D) at every probe width t;
  - on the PSD cone: F >= 0, Loewner-monotone, d_[x]F >= 0 and nondecreasing in D, d_[x]F << F_{-S} under scaling;
  - (8.45) holds with equality for F; the product-bound fraction lies in [0, 1] on the PSD cone;
  - the matrix splittings of steps 1 and 2 of Section 8.14;
  - (8.48) repeated pivot F_rep = r! u^r F(D - [p]/u), the two elimination identities in its proof,
    (r!)^n det(A)^r for r-fold repetition, and vanishing at probe width b = r p* A^{-1} p;
  - (8.6): the block limit det(C0)^r F(D - B C0^{-1} B*) (complex, one block; quaternionic, two blocks; m -> infinity
    extrapolated), with the control lower diagonal 1 in place of 1/r (diverges);
  - Example 8.1, the CM and Haar covariances I_4/4, the mixed degree of the spreading profile, the projection
    z -> (z - izi - jzj - (ij)z(ij))/4 = Re z, and the 8C/m arithmetic.
"""
import itertools, math
import numpy as np
rng = np.random.default_rng(122)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

# ---------- quaternionic matrices via the 2n complex representation ----------
def qrep(A, Bm):
    n = A.shape[0]; R = np.zeros((2*n, 2*n), dtype=complex)
    R[0::2, 0::2] = A; R[0::2, 1::2] = Bm; R[1::2, 0::2] = -Bm.conj(); R[1::2, 1::2] = A.conj()
    return R
def randq(n, s=0.3):
    A = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); Bm = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n))
    R = qrep(A, Bm); return (R + R.conj().T)/2*s
def moore(R):
    if R.shape[0] == 0: return 1.0
    e = np.sort(np.linalg.eigvalsh(R)); return float(np.prod(e[0::2]))
def cdet(M):
    return 1.0 if M.shape[0] == 0 else np.linalg.det(M)

def minors(M, quat):
    N = M.shape[0]//2 if quat else M.shape[0]; out = np.zeros(1 << N, dtype=complex)
    for S in range(1 << N):
        idx = [i for i in range(N) if S >> i & 1]
        if quat:
            ii = [2*i + t for i in idx for t in (0, 1)]; out[S] = moore(M[np.ix_(ii, ii)])
        else:
            out[S] = cdet(M[np.ix_(idx, idx)])
    return out, N
def F(M, r, quat=False):
    f, N = minors(M, quat)
    pc = np.array([bin(S).count('1') for S in range(1 << N)])
    fh = np.zeros((N + 1, 1 << N), dtype=complex); fh[pc, np.arange(1 << N)] = f
    g = fh.reshape((N + 1,) + (2,)*N)
    for ax in range(1, N + 1): g = np.cumsum(g, axis=ax)
    fh = g.reshape(N + 1, 1 << N); p = np.zeros_like(fh); p[0] = 1
    for _ in range(r):
        q = np.zeros_like(fh)
        for a in range(N + 1): q[a:] += p[a]*fh[:N + 1 - a]
        p = q
    return float(np.real(np.sum(((-1.0)**(N - pc))*p[N])))
def F_brute(M, r, quat=False):
    f, N = minors(M, quat); tot = 0
    for c in itertools.product(range(r), repeat=N):
        pr = 1
        for col in range(r):
            S = sum(1 << i for i in range(N) if c[i] == col); pr *= f[S]
        tot += pr
    return float(np.real(tot))
def randh(n, s=0.4):
    A = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); return (A + A.conj().T)/2*s
def randpsd(n):
    A = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); return A@A.conj().T/n

# germ identity
good = True
for _ in range(20):
    n = 4; R = randq(n) + np.eye(2*n); f, _N = minors(R, True); u = rng.normal(size=n)*0.6
    g = np.linalg.det(np.eye(2*n) + np.diag(np.repeat(u, 2))@R).real
    h = sum(np.prod([u[i] for i in range(n) if S >> i & 1])*f[S].real for S in range(1 << n))
    good &= abs(g - h*h) < 1e-9*max(1, abs(g)) and abs(abs(np.linalg.det(np.eye(2*n) + np.diag(np.repeat(u, 2))@R))**0.5 - abs(h)) < 1e-9
check(good, "germ: det_C(I + diag(u) D_C) = (sum_S u^S Moore(D_S))^2, so the fourth root is the multilinear minor sum")

good = True
for r in (1, 2, 3):
    M = randh(5); good &= abs(F(M, r) - F_brute(M, r)) < 1e-9
    Q = randq(4); good &= abs(F(Q, r, True) - F_brute(Q, r, True)) < 1e-9
check(good, "subset-convolution F = brute force over r-colourings (complex 5x5, quaternionic 4x4, r = 1, 2, 3)")

good = True
for r in (1, 2, 3, 4):
    k = rng.uniform(0.2, 2, size=4); good &= abs(F(np.diag(k/r), r) - np.prod(k)) < 1e-9
    D = randpsd(2); k1, k2 = r*D[0, 0].real, r*D[1, 1].real
    good &= abs(F(D, r) - (k1*k2 - r*abs(D[0, 1])**2)) < 1e-9
    good &= abs(F(D, r) - (r*r*D[0, 0].real*D[1, 1].real - r*abs(D[0, 1])**2)) < 1e-9
check(good, "F(diag(k/r)) = prod k_i; F = k1 k2 - r|D12|^2 = r^2 D11 D22 - r|D12|^2 on two vertices")

good = True
for r in (2, 3):
    D = randh(4); s = 1.7; S = np.eye(4); S[2, 2] = s
    good &= abs(F(S@D@S, r) - s*s*F(D, r)) < 1e-8
    vals = []
    for kk in (0.0, 0.5, 1.0, 1.5):
        E = D.copy(); E[1, 1] = kk/r; vals.append(F(E, r))
    sl = (vals[1] - vals[0])/0.5
    good &= max(abs(vals[i + 1] - vals[i] - 0.5*sl) for i in range(3)) < 1e-8
    good &= abs(sl - F(np.delete(np.delete(D, 1, 0), 1, 1), r)) < 1e-8
check(good, "row/column scaling by s gives s^2; F affine in each k_i = r D_ii with slope F_{-i}")

def dirder(D, x, r, quat=False, h=1e-4):
    X = np.outer(x, x.conj())
    if quat: X = x@x.conj().T
    fp, fm = F(D + h*X, r, quat), F(D - h*X, r, quat)
    fp2, fm2 = F(D + 2*h*X, r, quat), F(D - 2*h*X, r, quat)
    return (8*(fp - fm) - (fp2 - fm2))/(12*h)
def aug(D, x, t, r):
    n = D.shape[0]; M = np.zeros((n + 1, n + 1), dtype=complex); M[:n, :n] = D; M[:n, n] = x; M[n, :n] = x.conj(); M[n, n] = t/r
    return M
good = True
for r in (1, 2, 3):
    D = randh(4); x = (rng.normal(size=4) + 1j*rng.normal(size=4))*0.5
    d = dirder(D, x, r)
    for t in (0.0, 0.7, 3.0, 40.0):
        good &= abs(F(aug(D, x, t, r), r) - (t*F(D, r) - d)) < 1e-6*(1 + abs(t*F(D, r)))
    # quaternionic probe: column of quaternions as a 2n x 2 block
    Q = randq(3) + 0.8*np.eye(6)
    a = rng.normal(size=3) + 1j*rng.normal(size=3); b = rng.normal(size=3) + 1j*rng.normal(size=3)
    col = np.zeros((6, 2), dtype=complex); col[0::2, 0] = a; col[0::2, 1] = b; col[1::2, 0] = -b.conj(); col[1::2, 1] = a.conj(); col *= 0.4
    dq = dirder(Q, col, r, quat=True)
    for t in (0.0, 1.3, 25.0):
        Mq = np.zeros((8, 8), dtype=complex); Mq[:6, :6] = Q; Mq[:6, 6:] = col; Mq[6:, :6] = col.conj().T; Mq[6:, 6:] = (t/r)*np.eye(2)
        good &= abs(F(Mq, r, True) - (t*F(Q, r, True) - dq)) < 1e-6*(1 + abs(t*F(Q, r, True)))
check(good, "(8.46) F(D[x, t]) = t F(D) - d_[x] F(D) at every probe width (complex and quaternionic columns, r = 1, 2, 3)")

good = True; mono = True
for r in (2, 3):
    for _ in range(25):
        D = randpsd(4); P = randpsd(4)*0.3; x = rng.normal(size=4) + 1j*rng.normal(size=4)
        good &= F(D, r) >= -1e-12
        mono &= F(D + P, r) >= F(D, r) - 1e-10
        d1, d2 = dirder(D, x, r), dirder(D + P, x, r)
        mono &= d1 >= -1e-7 and d2 >= d1 - 1e-6
check(good, "F >= 0 on the PSD cone (each colouring term is det(D o E_c) with E_c a block 0/1 PSD pattern)")
check(mono, "F Loewner-monotone on the PSD cone; d_[x]F >= 0 and nondecreasing in D (mixed discriminants)")

good = True
for _ in range(8):
    D0 = randpsd(4) + 0.1*np.eye(4); x = np.array([0.7, -0.4 + 0.3j, 0, 0]); r = 3; base = None
    for eps in (1.0, 0.1, 0.01):
        L = np.diag([1, 1, eps**0.5, eps**0.5]); D = L@D0@L
        rat = dirder(D, x, r, h=1e-3)/F(D[2:, 2:], r)
        base = rat if base is None else base; good &= rat > 0 and abs(rat - base) < 1e-5*abs(base)
check(good, "(8.4) d_[x]F / F_{-S} unchanged when the block off S = supp x is scaled down, so d_[x]F << F_{-S}")
good = True
for r in (2, 3):
    for _ in range(10):
        D = randpsd(3); s = 0.4
        def Fk(Dm, idx, ds):
            E = Dm.copy(); E[idx, idx] += ds/r; return E
        dV = F(Fk(D[:2, :2], 0, s), r) - F(D[:2, :2], r)
        dVT = F(Fk(D, 0, s), r) - F(D, r)
        ky = r*D[1, 1].real; VmxT = F(D[1:, 1:], r)
        good &= abs(dVT - dV/ky*VmxT) < 1e-9
        T = r*D[2, 2].real; good &= -1e-12 <= VmxT/(T*ky) <= 1 + 1e-12
check(good, "(8.45) equality for F; the fraction V_{-x}(T)/(T k_y) in [0, 1] on the PSD cone")

good = True
D = randpsd(4); j, x_ = 3, 1
D[j, :] = 0; D[:, j] = 0; D[j, j] = 1.2; D[x_, j] = 0.3 - 0.2j; D[j, x_] = np.conj(D[x_, j]); D = D + 0.2*np.eye(4)
u = D[j, j].real; dl = 0.05
q = np.zeros(4, dtype=complex); q[j] = math.sqrt(u - dl); q[x_] = D[x_, j]/math.sqrt(u - dl)
E = D - np.outer(q, q.conj())
good &= abs(E[j, j] - dl) < 1e-12 and np.max(np.abs(np.delete(E[j], j))) < 1e-12
Sc = np.delete(np.delete(D, j, 0), j, 1) - np.outer(np.delete(D[:, j], j), np.delete(D[j], j))/u
w0 = np.zeros(4, dtype=complex); w0[j] = math.sqrt(u); w0[x_] = D[x_, j]/math.sqrt(u)
E0 = np.delete(np.delete(D - np.outer(w0, w0.conj()), j, 0), j, 1)
good &= np.allclose(E0, Sc)
A = randpsd(3) + 0.5*np.eye(3); c = rng.normal(size=3) + 1j*rng.normal(size=3); dl = 0.9*np.linalg.eigvalsh(A).min(); uu = np.linalg.norm(c)**2/dl + 0.7
Mfull = np.zeros((4, 4), dtype=complex); Mfull[:3, :3] = A; Mfull[:3, 3] = c; Mfull[3, :3] = c.conj(); Mfull[3, 3] = uu
S = np.zeros((4, 4), dtype=complex); S[:3, :3] = A - dl*np.eye(3); S[3, 3] = uu - np.linalg.norm(c)**2/dl
for jj in range(3):
    v = np.zeros(4, dtype=complex); v[jj] = math.sqrt(dl); v[3] = np.conj(c[jj])/math.sqrt(dl); S = S + np.outer(v, v.conj())
good &= np.allclose(S, Mfull) and np.linalg.eigvalsh(np.diag(np.r_[np.linalg.eigvalsh(A - dl*np.eye(3)), uu - np.linalg.norm(c)**2/dl])).min() > 0
check(good, "Section 8.14 steps 1-2: D - [q] isolates j with diagonal delta (Schur complement at delta = 0); two-index rank-one splitting of [[A, c], [c*, u]]")

good = True
for r in (2, 3):
    D = randpsd(3) + 0.3*np.eye(3); p = (rng.normal(size=3) + 1j*rng.normal(size=3))*0.4; u = 1.1
    n = 3; M = np.zeros((n + r, n + r), dtype=complex); M[:n, :n] = D
    for i in range(r): M[:n, n + i] = p; M[n + i, :n] = p.conj()
    M[n:, n:] = u
    good &= abs(F(M, r) - math.factorial(r)*u**r*F(D - np.outer(p, p.conj())/u, r)) < 1e-8
    for _ in range(3):
        T = np.diag(rng.uniform(-0.3, 0.3, size=3)); v = rng.uniform(-0.3, 0.3, size=r)
        Mt = np.eye(n + r) + np.diag(np.r_[np.diag(T), v])@M
        b = (u - p.conj()@np.linalg.inv(np.eye(3) + T@D)@T@p).real
        good &= abs(np.linalg.det(Mt) - np.linalg.det(np.eye(3) + T@D)*(1 + b*v.sum())) < 1e-10
        good &= abs(np.linalg.det(np.eye(3) + T@(D - np.outer(p, p.conj())/u)) - np.linalg.det(np.eye(3) + T@D)*b/u) < 1e-10
    A = randpsd(2) + 0.4*np.eye(2); n2 = 2; Mr = np.kron(A, np.ones((r, r)))
    good &= abs(F(Mr, r) - math.factorial(r)**n2*np.linalg.det(A).real**r) < 1e-8
    pp = rng.normal(size=2) + 1j*rng.normal(size=2); b = r*(pp.conj()@np.linalg.inv(A)@pp).real
    Ma = np.zeros((2*r + 1, 2*r + 1), dtype=complex); Ma[:2*r, :2*r] = Mr; colv = np.repeat(pp, r)
    Ma[:2*r, -1] = colv; Ma[-1, :2*r] = colv.conj(); Ma[-1, -1] = b/r
    good &= abs(F(Ma, r)) < 1e-8 and np.linalg.eigvalsh(Ma).min() > -1e-10
check(good, "(8.48) repeated pivot r! u^r F(D - [p]/u); both elimination identities; (r!)^n det(A)^r; zero at b = r p* A^{-1} p")

def big(D, B, C0, ms, r, low=None):
    k = len(ms); N = sum(ms); U = np.zeros((N, k)); s = 0
    for i, m in enumerate(ms): U[s:s + m, i] = m**-0.5; s += m
    L = ((1/r) if low is None else low)*np.eye(N) + U@(C0 - np.eye(k))@U.T
    return np.block([[D, B@U.T], [U@B.conj().T, L]]), U
good = True
D = np.array([[1.1, 0.3 + 0.2j], [0.3 - 0.2j, 0.9]]); B = np.array([[0.4], [0.25 - 0.1j]]); C0 = np.array([[1.6]])
for r in (1, 2, 3):
    target = np.linalg.det(C0).real**r*F(D - B@np.linalg.inv(C0)@B.conj().T, r)
    ms = np.array([6, 9, 12]); vs = np.array([F(big(D, B, C0, [m], r)[0], r) for m in ms])
    X = np.vstack([np.ones(3), 1/ms, 1/ms**2]).T; a = np.linalg.solve(X, vs)[0]
    good &= abs(a - target) < 2e-3*abs(target)
    Mb, U = big(D, B, C0, [8], r); good &= np.allclose(U.T@Mb[2:, 2:]@U, C0 - (1 - 1/r)*np.eye(1))
    if r > 1: good &= abs(F(big(D, B, C0, [12], r, low=1.0)[0], r) - target) > 10*abs(target)
check(good, "(8.6) complex, one block: m -> infinity limit = det(C0)^r F(D - B C0^{-1} B*); compressed lower block C0 - (1 - 1/r)I; control with lower diagonal 1 diverges")

def qbig(Rd, Rb, Rc, ms, r, low=None):
    k = len(ms); N = sum(ms); U = np.zeros((N, k)); s = 0
    for i, m in enumerate(ms): U[s:s + m, i] = m**-0.5; s += m
    Uc = np.kron(U, np.eye(2)); L = ((1/r) if low is None else low)*np.eye(2*N) + Uc@(Rc - np.eye(2*k))@Uc.T
    return np.block([[Rd, Rb@Uc.T], [Uc@Rb.conj().T, L]])
rq = np.random.default_rng(7)
n, k = 2, 2
A = rq.normal(size=(n, n)) + 1j*rq.normal(size=(n, n)); Bq = rq.normal(size=(n, n)) + 1j*rq.normal(size=(n, n))
Rd = (qrep(A, Bq) + qrep(A, Bq).conj().T)/2*0.25 + 0.9*np.eye(4)
A2 = rq.normal(size=(n, k)) + 1j*rq.normal(size=(n, k)); B2 = rq.normal(size=(n, k)) + 1j*rq.normal(size=(n, k))
Rb = np.zeros((4, 4), dtype=complex); Rb[0::2, 0::2] = A2; Rb[0::2, 1::2] = B2; Rb[1::2, 0::2] = -B2.conj(); Rb[1::2, 1::2] = A2.conj(); Rb *= 0.2
A3 = rq.normal(size=(k, k)) + 1j*rq.normal(size=(k, k)); B3 = rq.normal(size=(k, k)) + 1j*rq.normal(size=(k, k))
Rc = (qrep(A3, B3) + qrep(A3, B3).conj().T)/2*0.2 + 1.4*np.eye(4)
r = 2
target = moore(Rc)**r*F(Rd - Rb@np.linalg.inv(Rc)@Rb.conj().T, r, True)
ms = np.array([3, 5, 7]); vs = np.array([F(qbig(Rd, Rb, Rc, [m, m], r), r, True) for m in ms])
X = np.vstack([np.ones(3), 1/ms, 1/ms**2]).T; a = np.linalg.solve(X, vs)[0]
ctrl = F(qbig(Rd, Rb, Rc, [7, 7], r, low=1.0), r, True)
check(abs(a - target) < 1e-6*abs(target) and abs(ctrl) > 100*abs(target),
      f"(8.6) quaternionic, two blocks, r = 2: extrapolated {a:.10f} vs Moore(C0)^r F(Schur) {target:.10f}; control {ctrl:.0f}")

# Example 8.1, covariances, spreading profile, projection
P = 4*np.eye(4)[:, :, None]*np.eye(4)[:, None, :]
check(np.allclose(P.mean(0), np.eye(4)) and all(np.linalg.matrix_rank(P[i]) == 1 for i in range(4)), "Example 8.1: 4 x random axis projection has rank one and mean I")
th = rng.uniform(0, 2*np.pi, 200000); half = rng.random(200000) < 0.5
cm = np.where(half[:, None], np.c_[np.cos(th), np.sin(th), 0*th, 0*th], np.c_[0*th, 0*th, np.cos(th), np.sin(th)])
g = rng.normal(size=(200000, 4)); haar = g/np.linalg.norm(g, axis=1)[:, None]
check(np.abs(cm.mean(0)).max() < 0.01 and np.abs(cm.T@cm/len(cm) - np.eye(4)/4).max() < 0.01
      and np.abs(haar.T@haar/len(haar) - np.eye(4)/4).max() < 0.01, "normalizer of a circle and Haar on S^3: mean 0, covariance I_4/4 (Monte Carlo 2e5)")
qv = rng.normal(size=4); qv *= 0.1/np.linalg.norm(qv); b = 8*np.linalg.norm(qv)
w = b + 4*haar@qv
check(w.min() >= b/2 - 1e-12 and np.abs((haar*w[:, None]).mean(0) - qv).max() < 4e-3 and abs(w.mean() - b) < 2e-3,
      "spreading profile (b + 4<gamma, q>)1_I/L: nonnegative for b >= 8|q|, mixed degree q, scalar mass b")
def qmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return np.array([a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 + a2*b3 - a3*b2, a0*b2 - a1*b3 + a2*b0 + a3*b1, a0*b3 + a1*b2 - a2*b1 + a3*b0])
I_, J_, K_ = np.eye(4)[1], np.eye(4)[2], np.eye(4)[3]
good = True
for _ in range(20):
    z = rng.normal(size=4)
    pr = (z - qmul(qmul(I_, z), I_) - qmul(qmul(J_, z), J_) - qmul(qmul(K_, z), K_))/4
    good &= np.allclose(pr, [z[0], 0, 0, 0])
check(good and np.allclose(qmul(I_, J_), K_), "(z - izi - jzj - (ij)z(ij))/4 = Re z")
C = 3.0; m = 50
check(abs(2*(0 - 0.25)**2 - 1/8) < 1e-15 and abs((C/m)/(1/8) - 8*C/m) < 1e-15, "each appended zero adds 2/16 = 1/8, so Pr{rank G_m < 4 r} <= 8C/m")
print("ALL PASS" if ok_all else "SOME FAIL")
