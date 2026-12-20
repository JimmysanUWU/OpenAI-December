"""Round 144: BSD §§9.13-9.15 (recovery on products, Prop (9.45), Lemma 9.36 returning to the original parameter).

Checks:
 1. Lemma 9.36: with covariance [[X0 + BZB*, B],[B*, cI]] and R = U diag(sqrt(z_i/(1+c z_i))) on the new rows
    (Z* = U diag(z_i) U*, Hermitian, complex), S = I - R*XR = diag(1/(1+c z_i)) does not depend on Z or X0, RS^-1R* = Z*, and
    installation (9.32) turns the upper block into X0 + B(Z + Z*)B*. Product of the pivots = det S.
 2. The same for quaternionic Z* (quaternion matrices in their 2x2 complex form).
 3. §9.13 centering: q0(x r) = |r|^2 q0(x) for a quaternionic Hermitian form q0 and quaternion scalar r on the right.
 4. (9.46) bookkeeping: rank distance |A| + |B| - 2|A n B| equals |A + B| - |A n B| and satisfies the triangle
    inequality (all triples of subspaces of F_2^3 and random triples in F_2^4), as (9.45) uses.
"""
import itertools, random
import numpy as np
random.seed(144); rng = np.random.default_rng(144)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1
def install(X, R):
    S = np.eye(R.shape[1]) - R.conj().T @ X @ R
    return X + X @ R @ np.linalg.solve(S, R.conj().T @ X), S

def check_lemma(Zstar, n0, d, c):
    m = Zstar.shape[0]
    A = rng.standard_normal((n0, n0)) + 1j*rng.standard_normal((n0, n0)); X0 = A @ A.conj().T + np.eye(n0)
    B = rng.standard_normal((n0, m)) + 1j*rng.standard_normal((n0, m))
    Zh = rng.standard_normal((m, m)) + 1j*rng.standard_normal((m, m)); Z = 0.01*(Zh + Zh.conj().T)
    X = np.block([[X0 + B @ Z @ B.conj().T, B], [B.conj().T, c*np.eye(m)]])
    z, U = np.linalg.eigh(Zstar)
    Rnew = U @ np.diag(np.sqrt(z/(1 + c*z)))
    R = np.vstack([np.zeros((n0, m)), Rnew])
    Xp, S = install(X, R)
    okS = np.allclose(S, np.diag(1/(1 + c*z))) and np.allclose(Rnew @ np.linalg.solve(S, Rnew.conj().T), Zstar)
    okU = np.allclose(Xp[:n0, :n0], X0 + B @ (Z + Zstar) @ B.conj().T)
    okD = np.isclose(np.prod(1/(1 + c*z)), np.linalg.det(S).real)
    return okS and okU and okD

ok = True
for t in range(300):
    m = rng.integers(1, 5); Q = rng.standard_normal((m, m)) + 1j*rng.standard_normal((m, m))
    Zstar = Q @ Q.conj().T + 0.1*np.eye(m)
    ok &= check_lemma(Zstar, rng.integers(1, 4), m, rng.uniform(1, 50))
report("Lemma 9.36: S = diag(1/(1+c z_i)), RS^-1R* = Z*, upper block X0 + B(Z + Z*)B*, det S = product of pivots", ok)

# quaternions as 2x2 complex blocks: q = a + bj -> [[a, b],[-conj(b), conj(a)]]
def qmat(a, b):
    n = a.shape[0]; M = np.zeros((2*n, 2*n), complex)
    M[0::2, 0::2] = a; M[0::2, 1::2] = b; M[1::2, 0::2] = -b.conj(); M[1::2, 1::2] = a.conj()
    return M
ok = True
for t in range(200):
    m = rng.integers(1, 4)
    a = rng.standard_normal((m, m)) + 1j*rng.standard_normal((m, m)); b = rng.standard_normal((m, m)) + 1j*rng.standard_normal((m, m))
    Q = qmat(a, b); Zstar = Q @ Q.conj().T + 0.1*np.eye(2*m)      # quaternionic Hermitian positive
    ok &= check_lemma(Zstar, 2*rng.integers(1, 3), 2*m, rng.uniform(1, 50))
report("Lemma 9.36 for quaternionic Z* (2x2 complex form)", ok)

ok = True
for t in range(500):
    m = rng.integers(1, 4)
    a = rng.standard_normal((m, m)) + 1j*rng.standard_normal((m, m)); b = rng.standard_normal((m, m)) + 1j*rng.standard_normal((m, m))
    H = qmat(a, b); H = H + H.conj().T                                 # quaternionic Hermitian form
    xa = rng.standard_normal((m, 1)) + 1j*rng.standard_normal((m, 1)); xb = rng.standard_normal((m, 1)) + 1j*rng.standard_normal((m, 1))
    # column quaternion vector x as 2m x 2 complex matrix; scalar r as 2x2
    X = np.zeros((2*m, 2), complex); X[0::2, 0] = xa[:, 0]; X[0::2, 1] = xb[:, 0]; X[1::2, 0] = -xb[:, 0].conj(); X[1::2, 1] = xa[:, 0].conj()
    ra, rb = rng.standard_normal(2) + 1j*rng.standard_normal(2)
    r = np.array([[ra, rb], [-np.conj(rb), np.conj(ra)]])
    q = lambda V: V.conj().T @ H @ V                                     # 2x2, should be real scalar times I
    qx = q(X); qxr = q(X @ r); nr2 = abs(ra)**2 + abs(rb)**2
    ok &= np.allclose(qx, qx[0, 0].real*np.eye(2), atol=1e-9) and np.allclose(qxr, nr2*qx, atol=1e-8)
report("q0(x r) = |r|^2 q0(x) for quaternionic Hermitian q0 (500 random cases)", ok)

def span(vs):
    S = {0}
    for v in vs: S |= {s ^ v for s in S}
    return frozenset(S)
def dim(S): return len(S).bit_length() - 1
def subspaces(n):
    out = set()
    for k in range(n + 1):
        for vs in itertools.combinations(range(1, 2**n), k): out.add(span(vs))
    return list(out)
ok = True
for n, full in ((3, True), (4, False)):
    subs = subspaces(n)
    triples = itertools.product(subs, repeat=3) if full else (random.sample(subs, 3) for _ in range(20000))
    for A, B, C in triples:
        dAB = dim(A) + dim(B) - 2*dim(A & B)
        ok &= dAB == dim(span(list(A) + list(B))) - dim(A & B)
        dAC = dim(A) + dim(C) - 2*dim(A & C); dCB = dim(C) + dim(B) - 2*dim(C & B)
        ok &= dAB <= dAC + dCB
report("rank distance |A|+|B|-2|AnB| = |A+B|-|AnB| and the triangle inequality (all triples in F_2^3, 20000 in F_2^4)", ok)

print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
