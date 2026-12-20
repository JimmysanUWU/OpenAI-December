"""Round 176: RH §7.11 (Def 7.80, Lemma 7.81's convexity step, Prop 7.82: the volume determinant (7.87) and the
functional equation (7.89) that forces p(t) = (t - kappa)_+).

Checks:
 1. p(t) = (t - kappa)_+ satisfies (7.89): (p(s) - 2p(s - delta) + p(s - 2 delta)) p(s - 40 delta) = 0 for all s > 40 delta > 0;
    with h = p/t, t(1 - h(t)) = min(t, kappa) is nondecreasing and D* = kappa.
    Controls: continuous nondecreasing p with 0 <= p <= t and p/t -> 1 but a second kink (slopes 1/2 then 1), or a
    smooth convex shape, violate (7.89) somewhere; so the equation really pins p down.
 2. the pencil numbers: 5(4/5)^2 = 3.2 > 2 and, after rotating so that (4x + 3y)/5 is the first variable, the grade
    40 delta y^2 has first diagonal entry 40(3/5)^2 delta = 14.4 delta > 2 * 5 delta; the rotation is rational orthogonal.
 3. (7.87): with Delta(M) = det M on the positive definite cone and 0 off it, Delta([[A, sqrt(k) P], [sqrt(k) P^T, B]]) equals
    prod (a_i b_i - kappa)_+ at diagonal widths; it is invariant under A -> U A U^T, B -> U^-T B U^-1 (P = I); for A = I it is
    det(B - kappa I) when B > kappa I and 0 otherwise; with padding it is det(padding block) times the Delta of the Schur
    complement.
 4. Lemma 7.81's step: for factor values h_j(t) with mass-weighted mean >= h(t) >= 0, mean(h_j^2) >= mean(h_j)^2 >= h(t)^2,
    with equality in both only when all h_j = h.
 5. the kappa > 0 step: a h - (a h - kappa/(L l)^2)_+ <= kappa/(L l)^2.
"""
import random
import numpy as np
random.seed(176); rng = np.random.default_rng(176)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)

def eq789(p, s, d): return (p(s) - 2*p(s - d) + p(s - 2*d))*p(s - 40*d)
ok1 = True
for _ in range(20000):
    k = rng.uniform(0, 5); p = lambda t, k=k: max(t - k, 0.0)
    d = rng.uniform(1e-3, 0.5); s = 40*d + rng.uniform(0, 20)
    ok1 &= abs(eq789(p, s, d)) < 1e-9
ts = np.linspace(0.01, 50, 5000)
for k in (0.0, 0.7, 3.0):
    h = np.maximum(ts - k, 0)/ts
    dd = ts*(1 - h)
    ok1 &= np.all(np.diff(dd) >= -1e-12) and abs(dd.max() - min(k, 50)) < 1e-9
report("p = (t - kappa)_+ satisfies (7.89); t(1 - h) = min(t, kappa) nondecreasing with D* = kappa", ok1)

def violates(p):
    for _ in range(20000):
        d = rng.uniform(1e-3, 0.3); s = 40*d + rng.uniform(0, 12)
        if abs(eq789(p, s, d)) > 1e-9: return True
    return False
p_two_kinks = lambda t: 0.0 if t < 1 else (0.5*(t - 1) if t < 3 else 1.0 + (t - 3))
p_smooth = lambda t: t - 1 + np.exp(-t)       # convex, 0 <= p <= t, p/t -> 1
report("controls: a second kink and a smooth convex p both violate (7.89)", violates(p_two_kinks) and violates(p_smooth))

ok2 = 5*(4/5)**2 > 2 and 40*(3/5)**2 > 2*5
Rm = np.array([[4, 3], [-3, 4]])/5
ok2 &= np.allclose(Rm @ Rm.T, np.eye(2))
# y = (3 x' + 4 y')/5 with x' = (4x + 3y)/5, y' = (-3x + 4y)/5
xs = rng.normal(size=(100, 2))
for x, y in xs:
    xp, yp = (4*x + 3*y)/5, (-3*x + 4*y)/5
    ok2 &= abs(y - (3*xp + 4*yp)/5) < 1e-12
report("pencil numbers: 3.2 > 2, 14.4 > 10, rotation rational orthogonal with y = (3x' + 4y')/5", ok2)

def Delta(M):
    w = np.linalg.eigvalsh((M + M.T)/2)
    return float(np.prod(w)) if w.min() > 1e-12 else 0.0
def block(A, B, P, k): return np.block([[A, np.sqrt(k)*P], [np.sqrt(k)*P.T, B]])
ok3 = True
for _ in range(2000):
    n = random.randint(1, 4); k = rng.uniform(0.1, 2)
    a = rng.uniform(0.1, 3, n); b = rng.uniform(0.1, 3, n)
    lhs = Delta(block(np.diag(a), np.diag(b), np.eye(n), k))
    rhs = float(np.prod(np.maximum(a*b - k, 0))) if np.all(a*b > k) else 0.0
    ok3 &= abs(lhs - rhs) < 1e-9*(1 + abs(rhs))
    G = rng.normal(size=(n, n)); A = G @ G.T + 0.2*np.eye(n); G2 = rng.normal(size=(n, n)); B = G2 @ G2.T + 0.2*np.eye(n)
    U = rng.normal(size=(n, n)) + 2*np.eye(n)
    while abs(np.linalg.det(U)) < 0.1: U = rng.normal(size=(n, n)) + 2*np.eye(n)
    Ui = np.linalg.inv(U)
    v1 = Delta(block(A, B, np.eye(n), k)); v2 = Delta(block(U @ A @ U.T, Ui.T @ B @ Ui, U @ np.eye(n) @ Ui, k))
    ok3 &= abs(v1 - v2) < 1e-7*(1 + abs(v1))
    Bk = B - k*np.eye(n)
    exp = np.linalg.det(Bk) if np.linalg.eigvalsh(Bk).min() > 1e-12 else 0.0
    ok3 &= abs(Delta(block(np.eye(n), B, np.eye(n), k)) - exp) < 1e-8*(1 + abs(exp))
    # padding: first-kind width with an extra padding block, P with zero rows
    q = random.randint(1, 2); Gp = rng.normal(size=(n + q, n + q)); Af = Gp @ Gp.T + 0.3*np.eye(n + q)
    Pp = np.vstack([np.eye(n), np.zeros((q, n))])
    A11, A12, A22 = Af[:n, :n], Af[:n, n:], Af[n:, n:]
    S = A11 - A12 @ np.linalg.inv(A22) @ A12.T
    full = Delta(block(Af, B, Pp, k)); sch = np.linalg.det(A22)*Delta(block(S, B, np.eye(n), k))
    ok3 &= abs(full - sch) < 1e-7*(1 + abs(full))
report("(7.87): diagonal product formula, invariance under dual changes of basis, A = I case, padding by Schur complement", ok3)

ok4 = True; eq_only = True
for _ in range(5000):
    J = random.randint(1, 6); m = rng.dirichlet(np.ones(J)); hj = rng.uniform(0, 1, J)
    hbar = float(m @ hj); h = rng.uniform(0, hbar)
    a, b2 = float(m @ hj**2), hbar**2
    ok4 &= a >= b2 - 1e-12 >= h*h - 2e-12
    if abs(a - h*h) < 1e-12: eq_only &= np.allclose(hj, h)
report("Lemma 7.81's convexity step, with equality only for constant factors", ok4 and eq_only)

ok5 = True
for _ in range(5000):
    a, h, k, L = rng.uniform(0, 3), rng.uniform(0, 1), rng.uniform(0, 2), rng.uniform(0.5, 5)
    ok5 &= a*h - max(a*h - k/L**2, 0) <= k/L**2 + 1e-12
report("kappa > 0 step: a h - (a h - kappa/(L l)^2)_+ <= kappa/(L l)^2", ok5)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
