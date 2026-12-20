"""Round 112: BSD Prop 5.21 (choice of the insertion data), Sections 5.4.2.1-5.4.2.4.

Checks:
  - Weil-pairing adjunction e(y, pi t) = e(V y, t) with V the dual (adjugate) of pi, in the model E[n] = (Z/n)^2
    with the determinant pairing, so e(x,t) e(y, j pi t) = e(x + jVy, t);
  - j = nearest integer to theta B sqrt(u) with B sqrt(u) = sqrt(d_h/(Q0 d_v)): j^2 q d_v/d_h = O(1) when q/Q0 ~ 1;
  - advancing the clock: for row forms [[h + v th^2, +-v th], [+-v th, v]] with v th^2 = h(e^{2 delta} - 1) the
    geometric (affine-invariant) midpoint is diag(h e^delta, v e^-delta);
  - decreasing the marker by rank one steps: unit-diagonal matrices with off-diagonal +-sqrt(1 - d^2) have
    geometric midpoint d I; after congruence by diag(1, d^-1/2) the endpoints keep the old first entry and the
    midpoint becomes diag(d, 1);
  - the lift matrix: for SPD C there is a with a a^T = C and a^T iota = iota sqrt(C_active) (rotation of the
    live space, determinant fixed with a spare direction); then a^T kappa iota with kappa = K* e^{-s0/2}
    has Gram K*^2 e^{-s0} C_active, the target K* iota sqrt(e^{-s0} C_active) of Def 5.22 (read from the PDF);
  - the exponent bookkeeping of the choice of prefix: T = O(W^1.956), |t| + depth = O(W^2.456) <= W^3,
    W^0.0005 advances with error W^-0.98 each give o(1) in T, penalty change W^{0.0005 - 0.5}, and
    W^-0.98 x W^0.978 = o(1); rounding to mesh 1/J keeps C positive definite.
"""
import math, random
import numpy as np
random.seed(112); rng = np.random.default_rng(112)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

# Weil adjunction in the determinant model
good = True
for _ in range(2000):
    n = random.choice([4, 8, 16, 27, 101]); F = rng.integers(0, n, size=(2, 2))
    V = np.array([[F[1, 1], -F[0, 1]], [-F[1, 0], F[0, 0]]]) % n        # adjugate: F V = det(F) I
    x, y, t = (rng.integers(0, n, size=2) for _ in range(3)); j = random.randrange(n)
    det = lambda a, b: int(a[0]*b[1] - a[1]*b[0]) % n
    good &= (det(x, t) + det(y, (j*(F @ t)) % n)) % n == det((x + j*(V @ y)) % n, t)
    good &= np.array_equal((F @ V) % n, (int(round(np.linalg.det(F)))*np.eye(2, dtype=int)) % n)
check(good, "e(x, t) e(y, j pi t) = e(x + j V y, t) with V the adjugate of pi (det pairing on (Z/n)^2): the dual Frobenius acts on the spectral coordinate")

# j^2 q d_v/d_h = O(1)
good = True
for _ in range(2000):
    dh, dv = 10**random.uniform(5, 30), 10**random.uniform(5, 30)
    Q0 = 10**random.uniform(3, 20); q = Q0*math.exp(random.uniform(-.01, .01)); th = random.uniform(-3, 3)
    Bsu = math.sqrt(dh/(Q0*dv))
    j = math.floor(th*Bsu + .5)
    good &= j*j*q*dv/dh <= (abs(th) + 1/Bsu)**2*q/Q0 + 1e-9
check(good, "j = nearest integer to theta B sqrt(u), B sqrt(u) = sqrt(d_h/(Q0 d_v)): j^2 q d_v/d_h <= (|theta| + 1/(B sqrt u))^2 q/Q0 = O(1)")

def gmean(A, B):
    w, U = np.linalg.eigh(A); Ah = U @ np.diag(np.sqrt(w)) @ U.T; Aih = U @ np.diag(1/np.sqrt(w)) @ U.T
    M = Aih @ B @ Aih; w2, U2 = np.linalg.eigh(M)
    return Ah @ (U2 @ np.diag(np.sqrt(w2)) @ U2.T) @ Ah
good = True
for _ in range(1000):
    h, v, de = 10**random.uniform(-2, 2), 10**random.uniform(-2, 2), random.uniform(.01, 2)
    th = math.sqrt(h*(math.exp(2*de) - 1)/v)
    A = np.array([[h + v*th*th, v*th], [v*th, v]]); B = np.array([[h + v*th*th, -v*th], [-v*th, v]])
    Gm = gmean(A, B)
    good &= np.allclose(Gm, np.diag([h*math.exp(de), v*math.exp(-de)]), rtol=1e-8, atol=1e-10)
    good &= np.allclose(Gm, (A + B)/2*math.exp(-de), rtol=1e-8)
check(good, "advancing the clock: the geometric midpoint of the two sheared row forms is their arithmetic mean times e^-delta = diag(h e^delta, v e^-delta) (1000 cases)")
good = True
for _ in range(1000):
    d = random.uniform(.01, 1); s = math.sqrt(1 - d*d)
    A = np.array([[1, s], [s, 1]]); B = np.array([[1, -s], [-s, 1]])
    good &= np.allclose(A @ B, d*d*np.eye(2)) and np.allclose(gmean(A, B), d*np.eye(2), atol=1e-9)
    P = np.diag([1, d**-0.5])
    good &= abs((P @ A @ P)[0, 0] - 1) < 1e-12 and np.allclose(P @ (d*np.eye(2)) @ P, np.diag([d, 1]))
    good &= np.allclose(gmean(P @ A @ P, P @ B @ P), np.diag([d, 1]), atol=1e-9)    # congruence commutes with the geometric mean
check(good, "rank-one decrease: unit-diagonal matrices with off-diagonal +-sqrt(1 - d^2) have product d^2 I and geometric midpoint dI; after congruence by diag(1, d^-1/2) the endpoints keep entry 1 and the midpoint is diag(d, 1)")

# lift matrix
good = True
for _ in range(500):
    n = random.randint(3, 7); r = random.randint(1, n - 1)
    M = rng.normal(size=(n, n)); C = M @ M.T + .2*np.eye(n)
    iota = np.eye(n)[:, :r]
    Cact = C[:r, :r]
    w, U = np.linalg.eigh(Cact); sq = U @ np.diag(np.sqrt(w)) @ U.T
    w0, U0 = np.linalg.eigh(C); a0 = U0 @ np.diag(np.sqrt(w0)) @ U0.T      # a0 a0^T = C
    X = a0.T @ iota; Y = iota @ sq                                          # same Gram: X^T X = Y^T Y = Cact
    # orthogonal R with R X = Y: polar method on the r-dim spans, extended to the complements
    Ux, _ = np.linalg.qr(np.hstack([X, rng.normal(size=(n, n - r))]))
    Uy, _ = np.linalg.qr(np.hstack([Y, rng.normal(size=(n, n - r))]))
    # R maps X basis to Y basis: R = Y X^+ on span, any isometry on the complement
    Xp = np.linalg.pinv(X)
    Rspan = Y @ Xp
    Px = X @ Xp
    Qx = Ux[:, r:]; Qy = Uy[:, r:]
    R = Rspan + Qy @ Qx.T @ (np.eye(n) - Px)
    if np.linalg.det(R) < 0:
        Qy[:, -1] *= -1; R = Rspan + Qy @ Qx.T @ (np.eye(n) - Px)           # spare direction fixes the determinant
    a = a0 @ R.T
    good &= np.allclose(R @ R.T, np.eye(n), atol=1e-8) and np.linalg.det(R) > 0
    good &= np.allclose(a @ a.T, C, atol=1e-8) and np.allclose(a.T @ iota, iota @ sq, atol=1e-8)
    Ks, s0 = random.uniform(.5, 3), random.uniform(-3, 3)
    cols = a.T @ (Ks*math.exp(-s0/2)*iota)
    w2, U2 = np.linalg.eigh(math.exp(-s0)*Cact); target = Ks*iota @ (U2 @ np.diag(np.sqrt(w2)) @ U2.T)
    good &= np.allclose(cols, target, atol=1e-8)
check(good, "lift matrix: a = a0 R^T with a rotation R (determinant fixed in a spare direction) gives a a^T = C and a^T iota = iota sqrt(C_active); the pulled columns a^T kappa iota equal K* iota sqrt(e^-s0 C_active) (500 cases)")

# exponent bookkeeping
good = True
for W in (1e4, 1e8, 1e16):
    T0 = W**1.956
    good &= (W**1.956)*math.sqrt(W) <= W**2.456*1.0000001 and W**2.456 <= W**3
    steps = math.floor(W**0.0005)
    err_root = steps*W**-0.98                       # total error in sqrt(T)
    good &= err_root <= 2*W**-0.9795
    dT = 2*math.sqrt(W**1.956)*err_root + err_root**2
    good &= dT <= 3*W**(0.978 - 0.9795)
    good &= W**(0.0005 - 0.5) < 1 and W**-0.98*W**0.978 < 1
check(good, "prefix choice: T = O(W^1.956) and |t| + depth = O(W^2.456) <= W^3; W^0.0005 advances with error W^-0.98 each move sqrt T by O(W^-0.9795) and T by O(W^-0.0015); penalty change W^{0.0005-0.5}; W^-0.98 x W^0.978 = o(1)")
good = True
for _ in range(500):
    n = random.randint(2, 6); J = 10**random.uniform(4, 8); W = J/10**random.uniform(1, 3)
    M = rng.normal(size=(n, n)); C = M @ M.T
    C = C/np.linalg.eigvalsh(C).min()*(1/W)*random.uniform(1, 2)          # smallest eigenvalue >= 1/W
    if np.linalg.eigvalsh(C).max() > W: continue
    Cr = np.round(C*J)/J; Cr = np.triu(Cr) + np.triu(Cr, 1).T
    good &= np.linalg.eigvalsh(Cr).min() > 0
check(good, "rounding the upper triangle to mesh 1/J with 1/J = o(1/W) keeps a form with smallest eigenvalue >= 1/W positive definite")
print("ALL PASS" if ok_all else "SOME FAIL")
