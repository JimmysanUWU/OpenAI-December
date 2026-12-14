"""Round 111: AC sec F1 (drift of tensor-power gates, matched drift in the symmetric space P_n, convexity of
displacement, convex domination step, geodesic speed = drift). numpy only."""
import numpy as np
from itertools import product
rng = np.random.default_rng(111)
ok = True
def rep(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info)

# 1. drift of the B-th tensor power of a fixed one-copy gate (normalized |det| = 1): RMS of B^{-1/2} log sigma over
# the n^B singular values equals the standard deviation of the one-copy log singular values, exactly
okk = True; rows = []
for n in (2, 3):
    g = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); g /= abs(np.linalg.det(g))**(1/n)
    ls = np.log(np.linalg.svd(g, compute_uv=False)); sd = ls.std()
    for B in (1, 3, 6):
        tot = np.array([sum(c) for c in product(ls, repeat=B)])          # log singular values of g^{(x)B}
        drift = np.sqrt(np.mean((tot/np.sqrt(B))**2))
        okk &= abs(drift - sd) < 1e-10 and abs(tot.mean()) < 1e-10
        rows.append(f"n={n},B={B}: {drift:.6f}")
rep("1 drift of the tensor power = std of one-copy log singular values (normalized gates)", okk, f"sd matched; e.g. {rows[2]}")
# 1b direct check on a small tensor power that the singular values really are the products
g = rng.normal(size=(2, 2)); g /= abs(np.linalg.det(g))**0.5
sv3 = np.sort(np.linalg.svd(np.kron(np.kron(g, g), g), compute_uv=False))
prod3 = np.sort([np.prod(c) for c in product(np.linalg.svd(g, compute_uv=False), repeat=3)])
rep("1b singular values of a Kronecker power are the products", np.allclose(sv3, prod3))

# P_n = positive definite matrices, the model CAT(0) space for one wire: d(A,B) = ||log(A^{-1/2} B A^{-1/2})||_F / sqrt(n)
def msqrt(A, p=0.5):
    w, V = np.linalg.eigh(A); return (V*w**p) @ V.conj().T
def mlog(A):
    w, V = np.linalg.eigh(A); return (V*np.log(w)) @ V.conj().T
def dist(A, B):
    Ai = msqrt(A, -0.5); M = Ai @ B @ Ai; return np.sqrt(np.sum(np.log(np.linalg.eigvalsh((M + M.conj().T)/2))**2)/len(A))
def geod(A, B, t):
    Ah, Ai = msqrt(A), msqrt(A, -0.5); M = Ai @ B @ Ai; return Ah @ msqrt((M + M.conj().T)/2, t) @ Ah
def randpd(n):
    X = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); return X @ X.conj().T/n + 0.2*np.eye(n)
act = lambda g, A: g @ A @ g.conj().T

# 2. matched drift: a positive diagonal g moves a point fixed by its imaginary powers (a diagonal point) by exactly
# the drift-type quantity 2*RMS(log g) (the action A -> gAg doubles), the minimum of the displacement function;
# control: generic points (not fixed by g^{it}) are moved strictly more
okk = True; worst_gap = 0.0; strict = 0
for _ in range(100):
    n = 4; lg = rng.normal(size=n); lg -= lg.mean(); g = np.diag(np.exp(lg))
    base = 2*np.sqrt(np.mean(lg**2))
    p = np.diag(np.exp(rng.normal(size=n)))
    okk &= abs(dist(p, act(g, p)) - base) < 1e-9
    q = randpd(n); dq = dist(q, act(g, q)); worst_gap = min(worst_gap, dq - base); strict += dq > base + 1e-6
rep("2a at points fixed by g^{it} the displacement equals the drift bound", okk)
rep("2b control: generic points are moved strictly more (never less)", worst_gap > -1e-9 and strict == 100, f"{strict}/100 strictly larger")
# 2c invariance hypotheses: a diagonal point is fixed by every g^{it} (unitary phases) and by the unitary factors
p = np.diag(np.exp(rng.normal(size=4))); okk = True
for t in rng.normal(size=5)*3:
    u = np.diag(np.exp(1j*t*rng.normal(size=4))); okk &= np.allclose(act(u, p), p)
rep("2c diagonal points are fixed by all diagonal phases", okk)

# 3. displacement of an isometry is convex along geodesics (used for strong continuity on W-hulls)
bad = 0
for _ in range(100):
    n = 3; g = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); g /= abs(np.linalg.det(g))**(1/n)
    A, B = randpd(n), randpd(n); ts = np.linspace(0, 1, 7)
    dv = [dist(geod(A, B, t), act(g, geod(A, B, t))) for t in ts]
    bad += any(dv[i] > (1 - ts[i])*dv[0] + ts[i]*dv[-1] + 1e-8 for i in range(7))
rep("3 displacement of an isometry is convex along geodesics of P_n (100 cases)", bad == 0)

# 4. the strip argument's conclusion: tail-integral domination F_X(s/N) <= F_Y(s)/N for all s, with both means zero,
# gives E X^2 <= E (Y/N)^2; and d(p,gp) <= d(p,g^N p)/N <= (2 d(p,O) + N drift)/N -> drift
bad = 0; ndom = 0
for _ in range(200):
    N = int(rng.integers(2, 6)); Y = rng.normal(size=4000)*rng.uniform(.5, 2); Y -= Y.mean()
    X = (Y/N)*rng.uniform(0.3, 1.0)                                # a contraction toward the mean: convex-dominated
    X -= X.mean()
    F = lambda Z, s: np.mean(np.maximum(Z - s, 0))
    dom = all(F(X, s/N) <= F(Y, s)/N + 1e-12 for s in np.linspace(-6, 6, 25))
    ndom += dom; bad += dom and np.mean(X**2) > np.mean((Y/N)**2) + 1e-12
Ns = np.array([1, 10, 100, 1000]); vals = (2*3.0 + Ns*0.7)/Ns
rep("4 tail domination implies second-moment domination; (2 d0 + N drift)/N -> drift", bad == 0 and ndom > 150 and abs(vals[-1] - 0.7) < 0.01, f"{ndom} dominated pairs")

# 5. s -> g^s p is a geodesic of speed equal to the drift at a point fixed by imaginary powers (Euclidean apartment)
okk = True
for _ in range(50):
    n = 4; lg = rng.normal(size=n); lg -= lg.mean(); p = np.diag(np.exp(rng.normal(size=n)))
    pts = [act(np.diag(np.exp(s*lg)), p) for s in (0.0, 0.4, 1.3)]
    d01, d12, d02 = dist(pts[0], pts[1]), dist(pts[1], pts[2]), dist(pts[0], pts[2])
    okk &= abs(d01 + d12 - d02) < 1e-9 and abs(d02/1.3 - 2*np.sqrt(np.mean(lg**2))) < 1e-9
rep("5 g^s p is a geodesic with constant speed (the drift, doubled by the two-sided action)", okk)
print("ALL PASS" if ok else "SOME FAIL")
