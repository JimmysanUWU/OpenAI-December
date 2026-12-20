"""Round 128: BSD §§10.26-10.27, the algebra inside the proof of Prop 10.78 (moment comparison).

Checks:
  - completing the square: theta_B(t) + P(t, n y) = theta_B(t + n B^{-1} y) - theta_{n^2 B^{-1}}(y) with
    theta_M(t) = t^T M t/2 and P(t, y) = t . y, so the bundle has type theta_{-B^{-1}}(y) after translation;
  - B = D_N + T, D_N = diag(N, -N), T from a finite set: det B < 0 for large N, and the contractions
    tr(A B^{-1}) = eta/N + O(N^-2), tr(B' B^{-1}) = -eta/N + O(N^-2) for A = diag(1, 1 - eta), B' = diag(1, 1 + eta);
  - the mean of the squares of (1, b) and (1, -b) is diag(1, b^2); D_N(p) = N(b^2 - 1) for p = (-+b, 1);
  - A = b B' + c D1 with b = (1 - eta)/(1 + eta), c = 1 - b; B' - A >= 0 with trace 2 eta;
  - (10.85): -K dist(C, G) = 2K|C n G| - K|C| - K|G| is supermodular on random subspaces; adjoining a piece of rank l
    whose image modulo the kernel has rank e changes the distance by -(l - 2e);
  - the image ranks of C_j n G_j -> (C_j/C_{j-1}) + (G_j/G_{j-1}) telescope to r (random filtrations);
  - (10.88): sup_z (2 eta sqrt(2 U0) sqrt 2 z - 0.3 K z^2) = (40/3) eta^2 U0/K <= 14 eta^2 U0/K, with
    sqrt n + sqrt p <= sqrt(2(n + p)).
"""
import math
import numpy as np
rng = np.random.default_rng(128)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

good = True
for _ in range(200):
    B = rng.normal(size=(2, 2)); B = B + B.T + np.diag([3, -3]); t = rng.normal(size=2); y = rng.normal(size=2); n = rng.integers(1, 6)
    Bi = np.linalg.inv(B)
    lhs = t@B@t/2 + t@(n*y); rhs = (t + n*Bi@y)@B@(t + n*Bi@y)/2 - (y@(n*n*Bi)@y)/2
    good &= abs(lhs - rhs) < 1e-9
check(good, "theta_B(t) + P(t, ny) = theta_B(t + nB^-1 y) - theta_{n^2 B^-1}(y)")

eta = 1/100; A = np.diag([1, 1 - eta]); Bp = np.diag([1, 1 + eta])
Ts = [np.array([[a, b], [b, c]]) for a in (-2, 0, 3) for b in (-1, 0, 2) for c in (-1, 1)]
good = True; errs = []
for N in (10**3, 10**4, 10**5):
    for T in Ts:
        B = np.diag([N, -N]) + T; Bi = np.linalg.inv(B)
        good &= np.linalg.det(B) < 0
        errs.append(max(abs(np.trace(A@Bi) - eta/N), abs(np.trace(Bp@Bi) + eta/N))*N*N)
check(good and max(errs) < 50, f"det B < 0 for large N; tr(A B^-1) = eta/N + O(N^-2), tr(B' B^-1) = -eta/N + O(N^-2) (max N^2 x error {max(errs):.1f})")

good = True
for b in (0.3, 0.9, 1.1, 2.0):
    v1, v2 = np.array([1, b]), np.array([1, -b])
    good &= np.allclose((np.outer(v1, v1) + np.outer(v2, v2))/2, np.diag([1, b*b]))
    for sgn in (1, -1):
        p = np.array([-sgn*b, 1.0]); N = 1000
        good &= abs(p@np.diag([N, -N])@p - N*(b*b - 1)) < 1e-9 and abs(p@np.array([1, sgn*b])) < 1e-12
bb = (1 - eta)/(1 + eta); cc = 1 - bb
good &= np.allclose(bb*Bp + cc*np.diag([1, 0]), A) and np.linalg.eigvalsh(Bp - A).min() >= 0 and abs(np.trace(Bp - A) - 2*eta) < 1e-15
check(good, "mean of squares of (1, +-b) = diag(1, b^2); D_N(p) = N(b^2 - 1) with p perpendicular to the probe; A = bB' + cD1; B' - A >= 0, trace 2 eta")

def rank(M, tol=1e-9): return 0 if M.size == 0 else np.linalg.matrix_rank(M, tol)
def dim_int(U, V):
    if U.shape[1] == 0 or V.shape[1] == 0: return 0
    return rank(U) + rank(V) - rank(np.hstack([U, V]))
def dist(U, V): return rank(np.hstack([U, V])) - dim_int(U, V)
good = True
for _ in range(300):
    n = 6; G = rng.normal(size=(n, rng.integers(0, n + 1))); C1 = rng.normal(size=(n, rng.integers(0, 5))); C2 = rng.normal(size=(n, rng.integers(0, 5)))
    # make C1, C2 share a random common part
    S = rng.normal(size=(n, 1)); C1 = np.hstack([C1, S]); C2 = np.hstack([C2, S]) if rng.random() < .5 else C2
    K = 3
    def f(C): return -K*dist(C, G)
    join = np.hstack([C1, C2])
    # meet: intersection basis
    M = np.hstack([C1, -C2]); _, s, vt = np.linalg.svd(M); null = vt[int(np.sum(s > 1e-9)):].T
    meet = C1@null[:C1.shape[1], :] if null.size else np.zeros((n, 0))
    good &= f(join) + f(meet) >= f(C1) + f(C2) - 1e-9
    good &= abs(-K*dist(C1, G) - (2*K*dim_int(C1, G) - K*rank(C1) - K*rank(G))) < 1e-9
    # adjoin W (independent of C1) of rank l, with e = l - (increase of |C n G|)
    W = rng.normal(size=(n, 1)) if rng.random() < .5 else G[:, :1] if G.shape[1] else rng.normal(size=(n, 1))
    if rank(np.hstack([C1, W])) == rank(C1) + rank(W):
        l = rank(W); inc = dim_int(np.hstack([C1, W]), G) - dim_int(C1, G); e = l - inc
        good &= dist(np.hstack([C1, W]), G) - dist(C1, G) == -(l - 2*e)
check(good, "(10.85): penalty 2K|C n G| - K|C| - K|G| is supermodular; adjoining rank l with image rank e changes the distance by -(l - 2e)")

good = True
for _ in range(100):
    r = rng.integers(2, 7); Q1 = np.linalg.qr(rng.normal(size=(r, r)))[0]; Q2 = np.linalg.qr(rng.normal(size=(r, r)))[0]
    cuts = sorted(rng.choice(range(1, r), size=rng.integers(0, r - 1), replace=False).tolist())
    idx = [0] + cuts + [r]
    Cs = [Q1[:, :i] for i in idx]; Gs = [Q2[:, :i] for i in idx]
    tot = sum(dim_int(Cs[j], Gs[j]) - dim_int(Cs[j - 1], Gs[j - 1]) for j in range(1, len(idx)))
    good &= tot == r
check(good, "image ranks of C_j n G_j in (C_j/C_{j-1}) + (G_j/G_{j-1}) telescope to r (kernel C_{j-1} n G_{j-1})")

good = True
for _ in range(500):
    U0, K = rng.uniform(.1, 10), rng.uniform(1, 50)
    zs = np.linspace(0, 10*eta*math.sqrt(U0)/(0.3*K) + 1, 20001)
    sup = np.max(2*eta*math.sqrt(2*U0)*math.sqrt(2)*zs - 0.3*K*zs**2)
    good &= abs(sup - (40/3)*eta**2*U0/K) < 1e-6*(1 + sup) and (40/3) <= 14
    n_, p_ = rng.uniform(0, 5, 2); good &= math.sqrt(n_) + math.sqrt(p_) <= math.sqrt(2*(n_ + p_)) + 1e-12
check(good, "(10.88): sup_z (4 eta sqrt(U0) z - 0.3 K z^2) = (40/3) eta^2 U0/K <= 14 eta^2 U0/K; sqrt n + sqrt p <= sqrt(2(n+p))")
print("ALL PASS" if ok_all else "SOME FAIL")
