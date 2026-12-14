"""Round 112: AC sec F3-F4 (phase drift bound, unitary conjugates of matrix units span sl_n, isolating one pair by
sign conjugation, two-unit decomposition and coefficient decay, commutator supports in lem:Fshift, sweeping the log
singular value, cyclic subtraction as triangular controlled bit corrections). numpy only."""
import numpy as np
from itertools import product
rng = np.random.default_rng(112)
ok = True
def rep(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info)

# 1. drift of the phase exp(k w z(X)): log|entries| = k Re(wz); after normalizing, RMS of the centred values <= ||wz||_2;
# with distances carrying sqrt2/k the drift is at most sqrt2 ||wz||_2
bad = 0
for _ in range(300):
    k = rng.uniform(1, 50); w = rng.normal(size=12) + 1j*rng.normal(size=12); w = np.concatenate([w, -w])
    z = rng.normal(size=30) + 1j*rng.normal(size=30)
    v = np.real(k*np.outer(w, z)).ravel(); drift = np.sqrt(2)/k*np.sqrt(np.mean((v - v.mean())**2))
    bad += drift > np.sqrt(2)*np.sqrt(np.mean(np.abs(np.outer(w, z))**2)) + 1e-12
rep("1 phase drift <= sqrt2 ||wz||_2", bad == 0)

# 2. unitary conjugates of off-diagonal matrix units span the trace-zero matrices
okk = True
for n in (2, 3, 4):
    vecs = []
    for i, j in product(range(n), repeat=2):
        if i == j: continue
        for _ in range(3):
            U, _r = np.linalg.qr(rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)))
            E = np.zeros((n, n), complex); E[i, j] = 1; M = U @ E @ U.conj().T
            vecs.append(np.concatenate([M.real.ravel(), M.imag.ravel()]))
    okk &= np.linalg.matrix_rank(np.array(vecs), tol=1e-8) == 2*(n*n - 1)
rep("2 unitary conjugates of off-diagonal units span sl_n over R (n = 2, 3, 4)", okk)

# 3. isolating one pair: E(c) = I + c N on every pair (N nilpotent); sign conjugation S = diag(1,-1) on the unwanted pairs
# turns c/2 into -c/2 there; E(c/2) * S E(c/2) S gives E(c) on the wanted pair and the identity elsewhere
okk = True
for _ in range(50):
    c = complex(*rng.normal(size=2)); P = 5; want = int(rng.integers(P))
    N = np.array([[0, 1], [0, 0]], complex)
    Eh = np.kron(np.eye(P), np.eye(2) + c/2*N)
    S = np.kron(np.diag([1.0 if p == want else 0.0 for p in range(P)]), np.eye(2)) + np.kron(np.diag([0.0 if p == want else 1.0 for p in range(P)]), np.diag([1, -1]))
    R = Eh @ S @ Eh @ S
    target = np.kron(np.diag([1.0 if p == want else 0.0 for p in range(P)]), np.eye(2) + c*N) + np.kron(np.diag([0.0 if p == want else 1.0 for p in range(P)]), np.eye(2))
    okk &= np.allclose(R, target)
rep("3 sign conjugation with half coefficients isolates one pair", okk)

# 4. every complex number of modulus <= 2 is a sum of two unit complex numbers; (C1 k e^{-ak})^j <= e^{-ajk/2} for large k
bad = 0
for _ in range(1000):
    zeta = 2*rng.uniform()**0.5*np.exp(2j*np.pi*rng.uniform()); r = abs(zeta)
    if r == 0: continue
    phi = np.arccos(min(1.0, r/2)); u1 = np.exp(1j*(np.angle(zeta) + phi)); u2 = np.exp(1j*(np.angle(zeta) - phi))
    bad += abs(u1 + u2 - zeta) > 1e-12
C1, a = 7.0, 0.3
k0 = next(k for k in range(1, 400) if all(C1*kk*np.exp(-a*kk) <= np.exp(-a*kk/2) for kk in range(k, k + 200)))
rep("4 two-unit decomposition; coefficient decay holds for k >= k0", bad == 0 and k0 < 400, f"k0 = {k0} for C1 = 7, a = 0.3")

# 5. lem:Fshift: U supported on {Y = y} and V on {Y + X = y + x0}: the commutator is supported on the single pair (x0, y)
okk = True; G = 8
for _ in range(30):
    y, x0 = int(rng.integers(G)), int(rng.integers(G))
    U1, _r = np.linalg.qr(rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)))
    V1, _r = np.linalg.qr(rng.normal(size=(2, 2)) + 1j*rng.normal(size=(2, 2)))
    for x, yy in product(range(G), repeat=2):
        Ux = U1 if yy == y else np.eye(2); Vx = V1 if (yy + x) % G == (y + x0) % G else np.eye(2)
        Cm = Ux @ Vx @ np.linalg.inv(Ux) @ np.linalg.inv(Vx)
        okk &= np.allclose(Cm, np.eye(2)) or (x, yy) == (x0, y)
rep("5 the commutator is supported on the single pair (x0, y)", okk)

# 6. D U(theta) D with D = diag(e^{Ck}, e^{-Ck}) sweeps the larger log singular value continuously over [0, 2Ck]
Ck = 3.0; D = np.diag([np.exp(Ck), np.exp(-Ck)]); th = np.linspace(0, np.pi/2, 40001)
top = np.array([np.log(np.linalg.svd(D @ np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]]) @ D, compute_uv=False)[0]) for t in th])
rep("6 inserting a rotation sweeps the log singular value from 2Ck to 0 continuously",
    abs(top[0] - 2*Ck) < 1e-9 and abs(top[-1]) < 1e-9 and np.max(np.abs(np.diff(top))) < 0.01)

# 7. lem:Fcross: (x, y) -> (x, y - x mod 2^n) is bitwise xor corrected bit by bit by a borrow that is a function of
# the lower bits only, i.e. a triangular composition of controlled bit permutations from low to high
okk = True
for n in (3, 5):
    M = 1 << n
    for x, y in product(range(M), repeat=2):
        p = (y - x) % M; borrow = 0; q = 0
        for i in range(n):
            xi, yi = (x >> i) & 1, (y >> i) & 1
            q |= (xi ^ yi ^ borrow) << i
            borrow = int((yi - xi - borrow) < 0)            # depends on bits below i+1 only
        okk &= q == p
rep("7 cyclic subtraction = bitwise xor plus borrows from lower bits (exhaustive, n = 3, 5)", okk)
# 7b simultaneous translation of X and Y leaves P = Y - X fixed
rep("7b simultaneous translation fixes Y - X", all(((y + t) - (x + t)) % 16 == (y - x) % 16 for x, y, t in product(range(16), repeat=3)))
print("ALL PASS" if ok else "SOME FAIL")
