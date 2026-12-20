"""Round 153: BSD §§13.8-13.10 (proof of Thm 13.6: Frobenius pairing (13.25), translating packets, (13.26),
cost comparison), the explicit computations.

Checks:
 1. (13.26): depths independent uniform on [0, H_i], H_i = (1/(nu a_i) + 1/c_i)^-1, allowed set the simplex
    {d_i >= 0, sum d_i <= E}, E = (e - Lu)_+ < min H_i: probability E^j/(j! prod H_i) (Monte Carlo), and
    a_i c_i / H_i = a_i + c_i/nu, so dividing by nu a_i + c_i leaves 1/nu (exact).
 2. (13.25)'s hypothesis D0 (1/a_i + nu/c_i) < 1 with D0 = (e - Lu)_+/nu is the same as (e - Lu)_+ < H_i(nu).
 3. §13.9: the class c(z - t mu)^2 has Schur complement c t^2 - (ct)^2/c = 0 (neutral of rank c).
 4. §13.10 kernel rank: for f: B1 -> B2 with f(A1) <= A2, the induced map B1/A1 -> B2/A2 has kernel rank
    |B1 n f^-1 A2| - |A1| (random real subspaces).
 5. §13.10 final factor: with a_i = g_i + n_i h'_i (from (13.12) with b = g_i, beta = h'_i, r0 = n_i - 1),
    n_i (g_i + h'_i)(c_i + delta_i)/(a_i c_i) <= (1 + g_i/h'_i)(1 + delta_i/c_i).
 6. The cost identities: sup_Y {d(Y) - j dist(X,Y)} = sup_Y {d(Y) - j|Y| + 2j|X n Y|} - j|X| and
    d(Z) <= C(Z) <= C(B) - d(X) = d(Z) + P(B) in the filtered-space model of round 140 (Z = B/X).
"""
import math, random
import numpy as np
random.seed(153); rng = np.random.default_rng(153)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1

# 1
ok = True; worst = 0
for trial in range(40):
    j = rng.integers(1, 5); nu = rng.uniform(0.2, 3)
    a = rng.uniform(0.2, 3, j); c = rng.uniform(0.2, 3, j)
    H = 1/(1/(nu*a) + 1/c)
    E = rng.uniform(0.05, 0.95)*H.min()
    N = 400000
    D = rng.uniform(0, 1, (N, j)) * H
    prob = np.mean(D.sum(axis=1) <= E)
    pred = E**j/(math.factorial(j)*np.prod(H))
    worst = max(worst, abs(prob - pred)/math.sqrt(pred*(1 - pred)/N + 1e-30))
    ok &= np.allclose(a*c/H, a + c/nu) and np.allclose((a + c/nu)/(nu*a + c), 1/nu)
report("(13.26): simplex probability E^j/(j! prod H_i) (max %.1f standard errors), a c/H = a + c/nu, /(nu a + c) = 1/nu"
       % worst, ok and worst < 5)

# 2
ok = True
for t in range(5000):
    nu, a, c = rng.uniform(0.1, 5, 3); E = rng.uniform(0, 5)
    H = 1/(1/(nu*a) + 1/c)
    ok &= ((E/nu)*(1/a + nu/c) < 1) == (E < H) or abs(E - H) < 1e-12
report("(13.25): D0 (1/a + nu/c) < 1 iff (e - Lu)_+ < H(nu)", ok)

# 3
ok = all(abs(c*t*t - (c*t)**2/c) < 1e-9 for c in rng.uniform(0.1, 5, 50) for t in rng.uniform(-5, 5, 50))
report("§13.9: Schur complement of c(z - t mu)^2 is zero", ok)

# 4
def rk(M): return 0 if M.size == 0 else np.linalg.matrix_rank(M, tol=1e-9)
def inter(X, Y):
    if X.shape[1] == 0 or Y.shape[1] == 0: return np.zeros((X.shape[0], 0))
    K = np.linalg.svd(np.hstack([X, -Y]))[2]; r = rk(np.hstack([X, -Y]))
    K = K[r:].T
    Z = X @ K[:X.shape[1]]
    if Z.shape[1] == 0: return Z
    u, s, _ = np.linalg.svd(Z, full_matrices=False); return u[:, :int((s > 1e-9).sum())]
ok = True
for t in range(300):
    n1, n2 = rng.integers(2, 6), rng.integers(2, 6)
    F = rng.standard_normal((n2, n1)) * (rng.random((n2, n1)) < 0.6)
    A1 = rng.standard_normal((n1, rng.integers(0, n1 + 1)))
    A2 = np.hstack([F @ A1, rng.standard_normal((n2, rng.integers(0, 2)))])    # f(A1) <= A2
    if rk(A2) == 0: A2 = np.zeros((n2, 0))
    B1 = np.eye(n1)
    # preimage f^-1 A2 = {v : F v in span A2}
    if A2.shape[1]:
        u, s, _ = np.linalg.svd(A2, full_matrices=True); r2 = int((s > 1e-9).sum()); Pc = u[:, r2:]
    else:
        Pc = np.eye(n2)
    pre = np.linalg.svd(Pc.T @ F)[2][rk(Pc.T @ F):].T if Pc.shape[1] else np.eye(n1)
    formula = rk(inter(B1, pre)) - rk(A1)
    # direct: represent B1/A1 by the orthogonal complement of A1 and B2/A2 by the projection onto A2-perp
    if rk(A1):
        u1, s1, _ = np.linalg.svd(A1, full_matrices=True); C1 = u1[:, int((s1 > 1e-9).sum()):]
    else:
        C1 = np.eye(n1)
    P2 = Pc @ Pc.T
    induced = P2 @ F @ C1
    direct = C1.shape[1] - rk(induced)
    ok &= formula == direct and formula >= 0
report("§13.10: kernel of B1/A1 -> B2/A2 has rank |B1 n f^-1 A2| - |A1|", ok)

# 5
ok = True; worst = 0
for t in range(20000):
    g, h, c, dl = rng.uniform(0.01, 10, 4); n = rng.integers(1, 30)
    a = g + n*h
    lhs = n*(g + h)*(c + dl)/(a*c); rhs = (1 + g/h)*(1 + dl/c)
    ok &= lhs <= rhs*(1 + 1e-12); worst = max(worst, lhs/rhs)
report("§13.10: n(g + h')(c + delta)/(a c) <= (1 + g/h')(1 + delta/c) with a = g + n h' (max ratio %.3f)" % worst, ok)

# 6 in the filtered model (weights decreasing, filtration-compatible quotient)
W = [2.0, 0.5, -1.0]
def call_levels(jumps, u):
    best = 0.0; acc = 0.0
    for wj, dj in zip(W, jumps):
        acc += (wj + u)*dj; best = max(best, acc)
    return best
ok = True
for t in range(2000):
    B = [rng.integers(0, 4) for _ in W]
    X = [rng.integers(0, b + 1) for b in B]          # split model: X takes part of each level
    Z = [b - x for b, x in zip(B, X)]
    d = lambda J: sum(wj*dj for wj, dj in zip(W, J))
    CB, CZ = call_levels(B, 0.0), call_levels(Z, 0.0)
    PB = CB - d(B)
    ok &= d(Z) <= CZ + 1e-12 and CZ <= CB - d(X) + 1e-9 and abs((CB - d(X)) - (d(Z) + PB)) < 1e-9
for t in range(500):
    jj = rng.integers(1, 6); X = rng.integers(0, 6); Y = rng.integers(0, 6); I = rng.integers(0, min(X, Y) + 1)
    dY = rng.normal()
    ok &= abs((dY - jj*(X + Y - 2*I)) - ((dY - jj*Y + 2*jj*I) - jj*X)) < 1e-12
report("cost identities: tilted call form of sup{d - j dist} and d(Z) <= C(Z) <= C(B) - d(X) = d(Z) + P(B)", ok)

print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
