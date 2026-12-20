"""Round 142: BSD §§9.9-9.10 (derivative of an image (9.32)-(9.33), Prop 9.30 quadratic recovery, Lemma 9.31).

Checks:
 1. (9.32): X' = X + XRS^-1R*X (S = I - R*XR > 0) equals (X^-1 - RR*)^-1, and if X varies by BZB* then X' varies
    to first order by B'ZB'* with B' = (I + XRS^-1R*)B (finite differences).
 2. (9.33): d/dt log det S(X + t Bxx*B*) = -x*B*RS^-1R*Bx, so d log e = -b_x with the factor ran; and the product
    rule rho(U) = e(rho'(C) - rho'(K)) with d rho'(C) = 0 gives d rho(U) = -b_x rho(U) - e h'_x(K).
 3. (9.34)/(9.37): with X1(Z) = X1(sI) + F(Z - sI)F*, installing S1 = sI - Z, C1 = -F S1 adds C1 S1^-1 C1* = F S1 F*
    and makes the old block constant X1(sI); S1 >= delta^2 I on the truncated segment.
 4. (9.38): the truncated segment z0 = delta/M0 .. s - delta^2, s = delta/(1-delta^2), has length
    delta(1 - 1/M0) + O(delta^2).
 5. Restoring the stage: [[G, GR0*],[R0G, H]] - D1D1* with D1 = sqrt(z*)[B; R0B] factors as
    [[I,0],[R0,I]] diag(G - z*BB*, H - R0GR0*) [[I,R0*],[0,I]], so the margin is preserved when G - z*BB* > 0.
    Control: other choices of the lower rows of D1 can break positivity.
 6. (9.40): if Xq = Bx then X'q = B'x and ran(q*X'q - q*Xq) = b_x.
 7. (9.42): from d(U) >= d(C) - d(K) and |U| = |C| - |K| the I_q terms cancel exactly, for any I_q (random numbers).
"""
import numpy as np
rng = np.random.default_rng(142)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1
def pd(n, s=1.0):
    A = rng.standard_normal((n, n)); return s * (A @ A.T + 0.3*np.eye(n))
def install(X, R):
    S = np.eye(R.shape[1]) - R.T @ X @ R
    return X + X @ R @ np.linalg.solve(S, R.T @ X), S

# 1 and 2
ok1 = True; ok2 = True; worst1 = 0; worst2 = 0
for t in range(300):
    n, k, m = rng.integers(2, 6), rng.integers(1, 3), rng.integers(1, 4)
    X = pd(n, 0.3); R = rng.standard_normal((n, k))
    R *= 0.5 / np.sqrt(max(np.linalg.eigvalsh(R.T @ X @ R).max(), 1e-9))    # make S > 0
    Xp, S = install(X, R)
    ok1 &= np.allclose(Xp, np.linalg.inv(np.linalg.inv(X) - R @ R.T), atol=1e-8)
    B = rng.standard_normal((n, m)); Z = rng.standard_normal((m, m)); Z = Z + Z.T
    h = 1e-6
    dXp = (install(X + h*B @ Z @ B.T, R)[0] - install(X - h*B @ Z @ B.T, R)[0]) / (2*h)
    Bp = (np.eye(n) + X @ R @ np.linalg.solve(S, R.T)) @ B
    worst1 = max(worst1, np.abs(dXp - Bp @ Z @ Bp.T).max() / (1 + np.abs(dXp).max()))
    x = rng.standard_normal(m); ran = rng.integers(1, 4)
    ld = lambda tt: ran*np.log(np.linalg.det(install(X + tt*B @ np.outer(x, x) @ B.T, R)[1]))
    dlog = (ld(h) - ld(-h)) / (2*h)
    bx = ran * x @ B.T @ R @ np.linalg.solve(S, R.T @ B @ x)
    worst2 = max(worst2, abs(dlog + bx) / (1 + abs(bx)))
    # product rule with random smooth rho'(K)(t) and constant rho'(C)
    e0, rC, rK, hK = np.exp(rng.uniform(-1, 1)), rng.uniform(1, 2), rng.uniform(0, 1), -rng.uniform(0, 1)
    rho = lambda tt: e0*np.exp(-bx*tt) * (rC - (rK + hK*tt))
    drho = (rho(h) - rho(-h)) / (2*h)
    ok2 &= abs(drho - (-bx*rho(0) - e0*hK)) < 1e-6 * (1 + abs(drho))
report("(9.32): X' = (X^-1 - RR*)^-1 and dX' = B'ZB'* (max rel err %.1e)" % worst1, ok1 and worst1 < 1e-5)
report("(9.33): d log e = -b_x (max rel err %.1e) and d rho(U) = -b_x rho(U) - e h'_x(K)" % worst2, ok2 and worst2 < 1e-5)

# 3
ok = True
for t in range(200):
    n, d = rng.integers(2, 6), rng.integers(1, 4)
    F = rng.standard_normal((n, d)); X1s = pd(n); delta = rng.uniform(0.01, 0.3); s = delta/(1 - delta**2)
    z = rng.uniform(delta/10, s - delta**2); Z = z*np.eye(d)
    S1 = s*np.eye(d) - Z; C1 = -F @ S1
    old = X1s + F @ (Z - s*np.eye(d)) @ F.T
    ok &= np.allclose(old + C1 @ np.linalg.solve(S1, C1.T), X1s) and np.linalg.eigvalsh(S1).min() >= delta**2 - 1e-12
report("(9.37): installation of S1 = sI - Z, C1 = -F S1 makes the old block constant X1(sI); S1 >= delta^2 I", ok)

# 4
ok = True
for M0 in (2.5, 5, 20, 100):
    for delta in (1e-1, 1e-2, 1e-3):
        s = delta/(1 - delta**2); length = s - delta**2 - delta/M0
        ok &= abs(length - delta*(1 - 1/M0)) <= 2*delta**2
report("(9.38): truncated segment has length delta(1 - 1/M0) + O(delta^2)", ok)

# 5
ok = True; ctrl = 0
for t in range(300):
    n0, n1, m = rng.integers(1, 4), rng.integers(1, 4), rng.integers(1, 3)
    B = rng.standard_normal((n0, m)); zs = rng.uniform(0.01, 1)
    G = pd(n0) + zs * B @ B.T                    # G - z* BB* > 0 (margin at zero)
    R0 = rng.standard_normal((n1, n0)); Hs = pd(n1) + R0 @ G @ R0.T   # whole matrix > 0
    M = np.block([[G, G @ R0.T], [R0 @ G, Hs]])
    D1 = np.sqrt(zs) * np.vstack([B, R0 @ B])
    L = np.block([[np.eye(n0), np.zeros((n0, n1))], [R0, np.eye(n1)]])
    mid = np.block([[G - zs*B @ B.T, np.zeros((n0, n1))], [np.zeros((n1, n0)), Hs - R0 @ G @ R0.T]])
    ok &= np.allclose(M - D1 @ D1.T, L @ mid @ L.T) and np.linalg.eigvalsh(M - D1 @ D1.T).min() > 0
    # control: lower rows chosen at random of the same size
    D1c = np.sqrt(zs) * np.vstack([B, 5*rng.standard_normal((n1, m))])
    if np.linalg.eigvalsh(M - D1c @ D1c.T).min() < 0: ctrl += 1
report("restoring the stage: factorization exact and positive (300/300); control lower rows break it in %d/300" % ctrl,
       ok and ctrl > 0)

# 6
ok = True
for t in range(200):
    n, k, m = rng.integers(2, 6), rng.integers(1, 3), rng.integers(1, 4)
    X = pd(n, 0.3); R = rng.standard_normal((n, k))
    R *= 0.5 / np.sqrt(np.linalg.eigvalsh(R.T @ X @ R).max())
    Xp, S = install(X, R); B = rng.standard_normal((n, m)); x = rng.standard_normal(m)
    q = np.linalg.solve(X, B @ x); ran = rng.integers(1, 4)
    Bp = (np.eye(n) + X @ R @ np.linalg.solve(S, R.T)) @ B
    bx = ran * x @ B.T @ R @ np.linalg.solve(S, R.T @ B @ x)
    ok &= np.allclose(Xp @ q, Bp @ x) and abs(ran*(q @ Xp @ q - q @ X @ q) - bx) < 1e-8*(1 + abs(bx))
report("(9.40): Xq = Bx gives X'q = B'x and M'_q - M_q = b_x", ok)

# 7
ok = True
for t in range(1000):
    dC, dK = rng.normal(0, 5, 2); slack = rng.uniform(0, 3); dU = dC - dK + slack
    rC = rng.integers(2, 20); rK = rng.integers(0, rC); rU = rC - rK
    Iq = rng.normal(0, 1e6); Mq = rng.normal(); Mqp = Mq + rng.uniform(0, 2)
    BD, BA = rng.uniform(0.5, 2, 2)
    lhs = (dU + (Iq + Mq)*rU) / BA
    rhs = (BD/BA) * ((dC + (Iq + Mqp)*rC)/BD - (dK + (Iq + Mqp)*rK)/BD) - (Mqp - Mq)*rU/BA
    ok &= abs((lhs - rhs) - slack/BA) < 1e-3     # lhs - rhs equals the slack, so lhs >= rhs
report("(9.42): the I_q terms cancel exactly (|I_q| up to 1e6), leaving only the (I.5.3) slack", ok)

print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
