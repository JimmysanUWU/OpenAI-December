"""Round 146: BSD §§9.19-9.23 (common interval, averaged second variation Prop 9.40, the vector field (9.70),
the query (9.71), the endpoint computation (9.75), and the boundedness argument of §9.23).

Checks:
 1. (9.70): with b = y*v, v' = v + ran^-1 Gx, c = y*v', the field xdot = y c, d/du (t - g(x)) = -ran|c|^2 equals
    (y b, -ran|b|^2) + D_y with D_y = (ran^-1 y (y*Gx), ran^-1 |y*Gx|^2), so the correction is independent of v.
 2. (9.71): if X1(Z) = X1(0) + F Z F*, F*q1 = v' and (X1(0)q1)_old = B(x - Zv'), then the old link at Z is Bx, at
    Z + u[y] it is B(x + u y (y*v')), and ran q1*X1 q1 grows by u ran |y*v'|^2.
 3. The final combination in §9.22: (t - g(x)) m0 g(y) + m0 (ran^-1 |y*Gx|^2 - g(y) t) = -m0 C(g)(x, y) with
    C(q)(x, y) = q(x)q(y) - ran^-1 |x*Qy|^2 (Def 9.1); the m0 t g(y) terms cancel.
 4. Endpoint conditions: in §9.23 one takes L > 2 ran |x|^2 and concentrates at t = L/2. For any g(x) in
    [0, ran|x|^2] this gives t - g(x) - L < -ran|x|^2 (initial pressure zero) and t - g(x) > 0 (top optimal at the
    end), the two facts behind (9.75).
 5. §9.23's last step: a Hermitian form in y that is <= 0 with zero trace on an orthonormal basis vanishes
    (random NSD forms are zero iff trace zero), and the pair bound (a + b)^2 <= 2(a^2 + b^2).
 6. (9.72): A + (I n S) = (A + I) n S when A <= S (modular law; all triples in F_2^3, 20000 in F_2^4).
"""
import itertools, random
import numpy as np
random.seed(146); rng = np.random.default_rng(146)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1
cv = lambda n: rng.standard_normal(n) + 1j*rng.standard_normal(n)
def herm(n):
    A = rng.standard_normal((n, n)) + 1j*rng.standard_normal((n, n)); return A + A.conj().T

# 1
ok = True
for t in range(1000):
    n = rng.integers(1, 6); ran = rng.integers(1, 5)
    G = herm(n); x, y, v = cv(n), cv(n), cv(n)
    b = np.vdot(y, v); vp = v + G @ x / ran; c = np.vdot(y, vp)
    xdot = y*c
    gdot = 2*np.real(np.vdot(xdot, G @ x))
    tdot = gdot - ran*abs(c)**2
    yGx = np.vdot(y, G @ x)
    ok &= np.allclose(xdot, y*b + y*yGx/ran) and np.isclose(tdot, -ran*abs(b)**2 + abs(yGx)**2/ran)
    ok &= np.isclose(gdot, 2*np.real(np.conj(c)*yGx))
report("(9.70): T_y = (y b, -ran|b|^2) + D_y, D_y = (ran^-1 y(y*Gx), ran^-1|y*Gx|^2) (1000 complex cases)", ok)

# 2
ok = True
for t in range(500):
    nold, k, ran = rng.integers(1, 5), rng.integers(1, 4), rng.integers(1, 4)
    B = rng.standard_normal((nold, k)) + 1j*rng.standard_normal((nold, k))
    x, vp, y = cv(k), cv(k), cv(k); Z = herm(k)*0.1; u = rng.uniform(0, 1)
    # new coordinates: one per probe coordinate; q1 = ones on new coordinates
    F = np.vstack([B, np.diag(vp.conj())])           # new rows with sole entries conj(v'_i) so that F* q1 = v'
    q1 = np.concatenate([np.zeros(nold), np.ones(k)])
    ok &= np.allclose(F.conj().T @ q1, vp)
    X10q1_old = B @ (x - Z @ vp)
    link = lambda W: X10q1_old + (F @ W @ F.conj().T @ q1)[:nold]
    ok &= np.allclose(link(Z), B @ x)
    Zu = Z + u*np.outer(y, y.conj())
    ok &= np.allclose(link(Zu), B @ (x + u*y*np.vdot(y, vp)))
    dM = ran*np.real(q1 @ F @ (Zu - Z) @ F.conj().T @ q1)
    ok &= np.isclose(dM, u*ran*abs(np.vdot(y, vp))**2)
report("(9.71): old link Bx at Z, B(x + u y(y*v')) at Z + u[y], M1 up by u ran|y*v'|^2", ok)

# 3
ok = True
for t in range(1000):
    n = rng.integers(1, 5); ran = rng.integers(1, 5); G = herm(n); x, y = cv(n), cv(n)
    g = lambda z: np.real(np.vdot(z, G @ z)); tt = rng.normal(); m0 = rng.uniform(0.1, 5)
    C = g(x)*g(y) - abs(np.vdot(x, G @ y))**2/ran
    lhs = (tt - g(x))*m0*g(y) + m0*(abs(np.vdot(y, G @ x))**2/ran - g(y)*tt)
    ok &= np.isclose(lhs, -m0*C)
report("§9.22: the two averages add to H - m0 C(g)(x, y), the m0 t g(y) terms cancelling", ok)

# 4
ok = True
for t in range(2000):
    n = rng.integers(1, 5); ran = rng.integers(1, 5); x = cv(n); nx = ran*np.vdot(x, x).real
    L = 2*nx*(1 + rng.uniform(1e-6, 3)); g = rng.uniform(0, nx); tt = L/2
    ok &= (tt - g - L < -nx) and (tt - g > 0)
report("L > 2 ran|x|^2, t = L/2, g in [0, ran|x|^2]: initial pressure zero and top optimal at the end", ok)

# 5
ok = True
for t in range(500):
    n = rng.integers(1, 6); A = rng.standard_normal((n, n)) + 1j*rng.standard_normal((n, n))
    N = -(A @ A.conj().T) * (rng.random() < 0.8)     # NSD, sometimes zero
    ok &= (abs(np.trace(N)) < 1e-12) == np.allclose(N, 0)
    a, b = rng.uniform(0, 10, 2); ok &= (a + b)**2 <= 2*(a*a + b*b) + 1e-12
report("NSD Hermitian form with zero trace is zero; (a+b)^2 <= 2(a^2+b^2)", ok)

# 6
def span(vs):
    S = {0}
    for v in vs: S |= {s ^ v for s in S}
    return frozenset(S)
def subs(n):
    out = set()
    for k in range(n + 1):
        for vs in itertools.combinations(range(1, 2**n), k): out.add(span(vs))
    return list(out)
plus = lambda A, B: span(list(A) + list(B))
ok = True; cnt = 0
S3, S4 = subs(3), subs(4)
for A, I, S in itertools.chain(itertools.product(S3, repeat=3), (random.sample(S4, 3) for _ in range(20000))):
    if A <= S:
        ok &= plus(A, I & S) == (plus(A, I) & S); cnt += 1
report("(9.72) modular step A + (I n S) = (A + I) n S for A <= S (%d triples)" % cnt, ok)

print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
