"""Round 123: BSD Ch. 9, Section 9.1 (the correction C(q) and the matrices A, Pi) and Sections 9.16-9.18 (the
interval attached to a matched pair: its rank as a determinant, the slope bound and the limit q -> r Pi).

Checks:
  - (9.1) C(q)(x, y) = q(x)q(y) - r^{-1}|x*Qy|^2 equals the two-variable volume r^2 D11 D22 - r|D12|^2 of Ch. 8 at the
    Gram matrix divided by r (brute-force volume);
  - Pi = (3I + A^{-1})^{-1} = (1/55)[[13, 2], [2, 13]] exactly (rationals); r Pi has off-diagonal 2r/55 != 0;
  - real quadratic forms on H^n invariant under right multiplication by a common unit quaternion form a space of
    dimension 2n^2 - n = dim of quaternionic Hermitian matrices; restriction of scalars keeps |x*Qy|^2;
  - (9.49) with E0 = (1, 0), P = (0, 1/2): cross block 2I, second block 4(S - I), and X - (I - PP*)^{-1} is the margin
    matrix [[9I, 2I], [2I, 4(S - I) - 4I/3]], positive for |theta| <= 1/4; (9.11) Woodbury, X_- > I iff (9.10), and
    section-rank ratio det(I + P*XP) = det S;
  - (9.50) D0 = (4I - A)^{-1} > 0 and the Schur complement of D0 in Dpair is A;
  - (9.56) the pairing (S - I) - (S - I)S^{-1}(S - I) = I - S^{-1}; eliminating the first block of D* leaves Dpair;
  - (9.53)/(9.55): active block A + S^{-1}; S^{-1} - S^{-1}(A + S^{-1})^{-1}S^{-1} = (S + A^{-1})^{-1}; last pivot zero at
    t = -r x*(S + A^{-1})^{-1}x; with Ch. 8's volume, the repeated matrix plus probe has volume
    (r!)^4 det(block)^r (t + r x*(S + A^{-1})^{-1}x), so the capacity is linear above that point and 0 at it;
  - (9.54): S >= I gives zero volume for t <= -r|x|^2; the centre r x*Pi x <= (15/55) r|x|^2;
  - (9.57)-(9.58): det(D_sub with no spread index) = det D0 det(A + S^{-1}); det S det(A + S^{-1}) = det A det(S + A^{-1});
    spread-index pivots lie in (0, 1] and 1 + s(pivot - 1) > 0;
  - (9.59) m1(Z)/m1(0) -> det(I + Pi Z)^r as the theta-density shrinks; (9.60) q = r Pi; (9.61) the second diagonal
    derivatives equal C(q)(x, y), also for x = y;
  - E|lambda - c| = 2E(lambda - c)_+ - (E lambda - c) and variance <= r E|lambda - c| for laws on [0, r].
"""
import itertools, math
from fractions import Fraction as Fr
import numpy as np
rng = np.random.default_rng(123)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)
def cdet(M): return 1.0 if M.shape[0] == 0 else np.linalg.det(M)
def F(M, r):  # Ch. 8 volume, brute force over r-colourings
    N = M.shape[0]; tot = 0
    for c in itertools.product(range(r), repeat=N):
        pr = 1
        for col in range(r):
            idx = [i for i in range(N) if c[i] == col]
            if idx: pr *= cdet(M[np.ix_(idx, idx)])
        tot += pr
    return float(np.real(tot))
def F_fast(M, r):
    N = M.shape[0]; f = np.zeros(1 << N, dtype=complex)
    for S in range(1 << N):
        idx = [i for i in range(N) if S >> i & 1]; f[S] = cdet(M[np.ix_(idx, idx)])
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

good = True
for r in (1, 2, 3):
    for _ in range(5):
        G = rng.normal(size=(3, 3)) + 1j*rng.normal(size=(3, 3)); Q = G@G.conj().T
        x = rng.normal(size=3) + 1j*rng.normal(size=3); y = rng.normal(size=3) + 1j*rng.normal(size=3)
        qx, qy, qxy = (x.conj()@Q@x).real, (y.conj()@Q@y).real, x.conj()@Q@y
        Cq = qx*qy - abs(qxy)**2/r
        D = np.array([[qx, qxy], [np.conj(qxy), qy]])/r
        good &= abs(F(D, r) - Cq) < 1e-9*max(1, abs(Cq))
check(good, "(9.1) C(q)(x, y) = q(x)q(y) - |x*Qy|^2/r is the Ch. 8 two-variable volume at Gram/r")

A = [[Fr(1), Fr(1, 2)], [Fr(1, 2), Fr(1)]]
dA = A[0][0]*A[1][1] - A[0][1]**2; Ai = [[A[1][1]/dA, -A[0][1]/dA], [-A[1][0]/dA, A[0][0]/dA]]
Mx = [[3 + Ai[0][0], Ai[0][1]], [Ai[1][0], 3 + Ai[1][1]]]
dM = Mx[0][0]*Mx[1][1] - Mx[0][1]*Mx[1][0]; Pi = [[Mx[1][1]/dM, -Mx[0][1]/dM], [-Mx[1][0]/dM, Mx[0][0]/dM]]
check(Pi == [[Fr(13, 55), Fr(2, 55)], [Fr(2, 55), Fr(13, 55)]], f"Pi = (3I + A^-1)^-1 = {Pi[0][0]}, {Pi[0][1]}; {Pi[1][0]}, {Pi[1][1]} (= (1/55)[[13,2],[2,13]]); r Pi off-diagonal 2r/55")

def qmat_right(u):  # real 4x4 matrix of z -> z u
    a, b, c, d = u
    return np.array([[a, -b, -c, -d], [b, a, d, -c], [c, -d, a, b], [d, c, -b, a]])
good = True
gens = [np.eye(4)[1], np.eye(4)[2], np.eye(4)[3]]
for n in (1, 2, 3):
    m = 4*n; idx = [(i, j) for i in range(m) for j in range(i, m)]
    rows = []
    for g in gens:
        R = np.kron(np.eye(n), qmat_right(g))  # infinitesimal generator of right multiplication (pure unit)
        for (i, j) in idx:
            E = np.zeros((m, m)); E[i, j] = E[j, i] = 1
            rows.append((R.T@E + E@R)[np.triu_indices(m)])
    Mm = np.array(rows).T
    dim = len(idx) - np.linalg.matrix_rank(Mm, tol=1e-9)
    good &= dim == 2*n*n - n
check(good, "invariant real quadratic forms on H^n under the right unit quaternions: dimension 2n^2 - n (n = 1, 2, 3)")
def qmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return np.array([a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 + a2*b3 - a3*b2, a0*b2 - a1*b3 + a2*b0 + a3*b1, a0*b3 + a1*b2 - a2*b1 + a3*b0])
good = True
for _ in range(50):
    w = rng.normal(size=4); jw = qmul(-np.eye(4)[2], w)  # (xj)* Q y = j* (x*Qy) = -j w
    good &= abs(w@w - (w[0]**2 + w[1]**2 + jw[0]**2 + jw[1]**2)) < 1e-12
check(good, "restriction of scalars: |w|^2 = |pr_C w|^2 + |pr_C((-j) w)|^2, so the whole correction survives")

good = True
Ah = np.array([[1, .5], [.5, 1]])
for th in itertools.product((-0.25, 0, 0.25), repeat=2):
    for Zs in (np.zeros((2, 2)), 0.05*np.array([[1, .3], [.3, -1]])):
        S = 3*np.eye(2) + np.diag(th) + Zs
        X = np.block([[10*np.eye(2), 2*np.eye(2)], [2*np.eye(2), 4*(S - np.eye(2))]])
        E0 = np.kron(np.eye(2), np.array([[1], [0]])); P = np.kron(np.eye(2), np.array([[0], [.5]]))
        Xr = np.zeros((4, 4)); Xr[np.ix_([0, 2], [0, 2])] = X[:2, :2]; Xr[np.ix_([0, 2], [1, 3])] = X[:2, 2:]; Xr[np.ix_([1, 3], [0, 2])] = X[2:, :2]; Xr[np.ix_([1, 3], [1, 3])] = X[2:, 2:]
        good &= np.allclose(E0.T@Xr@E0, 10*np.eye(2)) and np.allclose(E0.T@Xr@P, np.eye(2)) and np.allclose(np.eye(2) + P.T@Xr@P, S)
        Mg = Xr - np.linalg.inv(np.eye(4) - P@P.T)
        Mexp = np.zeros((4, 4)); Mexp[np.ix_([0, 2], [0, 2])] = 9*np.eye(2); Mexp[np.ix_([0, 2], [1, 3])] = 2*np.eye(2); Mexp[np.ix_([1, 3], [0, 2])] = 2*np.eye(2); Mexp[np.ix_([1, 3], [1, 3])] = 4*(S - np.eye(2)) - 4*np.eye(2)/3
        good &= np.allclose(Mg, Mexp) and np.linalg.eigvalsh(Mg).min() > 0
        Xm = np.linalg.inv(np.linalg.inv(Xr) + P@P.T)
        good &= np.allclose(Xm, Xr - Xr@P@np.linalg.inv(np.eye(2) + P.T@Xr@P)@P.T@Xr) and np.linalg.eigvalsh(Xm - np.eye(4)).min() > 0
        good &= abs(np.linalg.det(Xr)/np.linalg.det(Xm) - np.linalg.det(S)) < 1e-9
check(good, "(9.49), (9.10), (9.11): blocks 10I, 2I, 4(S - I); margin [[9I, 2I], [2I, 4(S-I) - 4I/3]] > 0 for |theta| <= 1/4 and small Z; X_- > I; rank ratio det S")

D0 = np.linalg.inv(4*np.eye(2) - Ah); Dpair = np.block([[4*np.eye(2), np.eye(2)], [np.eye(2), D0]])
check(np.linalg.eigvalsh(D0).min() > 0 and np.allclose(4*np.eye(2) - np.linalg.inv(D0), Ah) and np.linalg.eigvalsh(Dpair).min() > 0,
      "(9.50) D0 = (4I - A)^-1 > 0, Schur complement of D0 in Dpair is A, Dpair > 0")

good = True
for _ in range(20):
    S = 3*np.eye(2) + np.diag(rng.uniform(-.25, .25, 2)) + 0.05*np.array([[0, 1], [1, 0]])*rng.uniform(-1, 1); Si = np.linalg.inv(S); I2 = np.eye(2)
    good &= np.allclose((S - I2) - (S - I2)@Si@(S - I2), I2 - Si)
    Dst = np.block([[Si, -Si, 0*I2], [-Si, 4*I2 + Si, I2], [0*I2, I2, D0]])
    sch = Dst[2:, 2:] - Dst[2:, :2]@np.linalg.inv(Si)@Dst[:2, 2:]
    good &= np.allclose(sch, Dpair) and np.linalg.eigvalsh(Dst).min() > 0
    good &= np.allclose(Si - Si@np.linalg.inv(Ah + Si)@Si, np.linalg.inv(S + np.linalg.inv(Ah)))
    act = (4*I2 + Si) - np.linalg.inv(D0); good &= np.allclose(act, Ah + Si)
    good &= abs(np.linalg.det(S)*np.linalg.det(Ah + Si) - np.linalg.det(Ah)*np.linalg.det(S + np.linalg.inv(Ah))) < 1e-10
    good &= abs(np.linalg.det(np.block([[4*I2 + Si, I2], [I2, D0]])) - np.linalg.det(D0)*np.linalg.det(Ah + Si)) < 1e-10
    for keep in ([0], [1]):
        sub = [k for k in keep] + [2, 3, 4, 5]; Dsub = Dst[np.ix_(sub, sub)]
        piv = Dsub[0, 0] - Dsub[0, 1:]@np.linalg.inv(Dsub[1:, 1:])@Dsub[1:, 0]
        good &= 0 < piv <= Si[keep[0], keep[0]] + 1e-12 <= 1 and all(1 + s*(piv - 1) > 0 for s in np.linspace(0, 1, 11))
check(good, "(9.56)-(9.58): I - S^-1 pairing, D* -> Dpair, Woodbury (S + A^-1)^-1, active block A + S^-1, determinant identities, spread pivots in (0, 1]")

good = True
for r in (1, 2):
    S = 3*np.eye(2) + np.diag([0.1, -0.2]); Si = np.linalg.inv(S); x = np.array([0.6, -0.5])
    c_ = r*x@np.linalg.inv(S + np.linalg.inv(Ah))@x
    blk = np.block([[4*np.eye(2) + Si, np.eye(2)], [np.eye(2), D0]])
    for t in (-c_, -c_ + 0.3, -c_ + 1.1):
        Mrep = np.kron(blk, np.ones((r, r))); n4 = 4*r
        M = np.zeros((n4 + 1, n4 + 1)); M[:n4, :n4] = Mrep
        colv = np.r_[np.repeat(Si@x, r), np.zeros(2*r)]; M[:n4, -1] = colv; M[-1, :n4] = colv; M[-1, -1] = t/r + x@Si@x
        val = F_fast(M, r); pred = math.factorial(r)**4*np.linalg.det(blk)**r*(t + c_)
        good &= abs(val - pred) < 1e-8*max(1, abs(pred))
    tneg = -r*(x@x); good &= tneg/r + x@Si@x <= 0
    good &= r*x@np.array([[13, 2], [2, 13]])@x/55 <= (15/55)*r*(x@x) + 1e-12
check(good, "(9.53)/(9.55): volume of repeated block plus probe = (r!)^4 det(block)^r (t + r x*(S + A^-1)^-1 x), zero at the proposed centre; (9.54) diagonal <= 0 for t <= -r|x|^2; centre <= (15/55) r|x|^2")

good = True
r = 2; Piv = np.array([[13, 2], [2, 13]])/55
def m1(Z, eps, n=41):
    th = np.linspace(-eps, eps, n); tot = 0
    for a in th:
        for b in th: tot += np.linalg.det(3*np.eye(2) + np.diag([a, b]) + Z + np.linalg.inv(Ah))**r
    return tot/n/n
Z = np.array([[0.07, 0.02], [0.02, -0.05]])
errs = [abs(m1(Z, e)/m1(0*Z, e) - np.linalg.det(np.eye(2) + Piv@Z)**r) for e in (0.2, 0.05, 0.01)]
good &= errs[2] < errs[0] and errs[2] < 1e-4
def L(Z): return np.linalg.det(np.eye(2) + Piv@Z)**r
h = 1e-4
for (i, j) in ((0, 0), (1, 1), (0, 1)):
    ei = np.zeros((2, 2)); ei[i, i] = 1; ej = np.zeros((2, 2)); ej[j, j] = 1
    d1 = (L(h*ei) - L(-h*ei))/(2*h); good &= abs(d1 - r*Piv[i, i]) < 1e-6
    d2 = (L(h*ei + h*ej) - L(h*ei - h*ej) - L(-h*ei + h*ej) + L(-h*ei - h*ej))/(4*h*h)
    qv = r*Piv; Cq = qv[i, i]*qv[j, j] - abs(qv[i, j])**2/r
    good &= abs(d2 - Cq) < 1e-5
check(good, f"(9.59) theta-average ratio -> det(I + Pi Z)^r (errors {errs[0]:.1e}, {errs[1]:.1e}, {errs[2]:.1e}); (9.60) q = r Pi; (9.61) second diagonal derivatives = C(q)(x, y), x = y included")

good = True
for _ in range(200):
    r = rng.integers(1, 5); lam = rng.uniform(0, r, size=rng.integers(1, 30)); w = rng.random(len(lam)); w /= w.sum(); c = rng.uniform(0, r)
    El = w@lam; Ea = w@np.abs(lam - c); Ep = w@np.maximum(lam - c, 0)
    good &= abs(Ea - (2*Ep - (El - c))) < 1e-12 and w@(lam - c)**2 <= r*Ea + 1e-12
check(good, "E|lambda - c| = 2E(lambda - c)_+ - (E lambda - c); E(lambda - c)^2 <= r E|lambda - c| on [0, r]")
print("ALL PASS" if ok_all else "SOME FAIL")
