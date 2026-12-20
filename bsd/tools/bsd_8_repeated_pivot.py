"""Round 156: BSD §§8.15-8.16 (Lemma 8.49 repeated pivot, (8.50), Lemma 8.50 uniform probe estimate, (8.52)) on the
determinant law F (V = F on the PSD cone; widths k = r D_ii; the probe of width t and column p gives D[p, t]).
Needs sympy for the symbolic parts.

Checks:
 1. Lemma 8.49 with a general column: X = diag(D, 0) + u[p], p = (p_old, 1, ..., 1) with r_an new indices, has
    F(X) = r_an! u^r_an F(D), whatever p_old is (r_an = 1, 2, 3).
 2. (8.50): F(X[p, t]) = (t - r_an/u) F(X) for t >= b = r_an/u, with the probe column p itself.
 3. Lemma 8.50's construction: X_u = [[D + [p], p 1^T], [1 p*, u J]] equals diag(D + (1 - 1/u)[p], 0) + u[(p/u; 1)]
    so F(X_u) = r! u^r F(D + (1 - 1/u)[p]); the probe -1 on the new indices at width t + r_an recovers D[p, t]
    (F(X_1[r, t + r]) = r! F(D[p, t])), hence R_{t+r}(X_1, r) = r!(r F(D) + R_t(D, p)) with
    R_t(D, p) = t F(D) - F(D[p, t]).
 4. (8.52)'s algebra: z(s + m) - z(s) with z = s/(1 + kappa s) equals h_m/g^2 with h_m = m/(1 + kappa m/g); and
    m t = 1 + r kappa m/g = (1 + kappa m/g)^r + O(m^2), (1 + kappa m/g)^r h_m = m + O(m^2) (symbolic series).
 5. §8.16: 0 <= F(D) <= M(D) = exp(sum (r D_ii - 1)) on the PSD cone, and M(D + s[p]) = M(D) e^{r s |p|^2}.
"""
import math
import numpy as np
import sympy as sp
rng = np.random.default_rng(156)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1
def cdet(M): return 1.0 if M.shape[0] == 0 else np.linalg.det(M)
def F(M, r):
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
def randpd(n):
    A = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); return A@A.conj().T/n + 0.3*np.eye(n)
cv = lambda n, s=1.0: (rng.normal(size=n) + 1j*rng.normal(size=n))*s
def probe(M, col, t, r):
    n = M.shape[0]; P = np.zeros((n + 1, n + 1), complex); P[:n, :n] = M; P[:n, n] = col; P[n, :n] = col.conj()
    P[n, n] = t/r; return P

ok1 = ok2 = ok3 = True; worst = 0
for r in (1, 2, 3):
    for _ in range(40):
        n = rng.integers(1, 4); D = randpd(n); u = rng.uniform(0.2, 3); pold = cv(n, rng.choice([0, 0.5, 1.5]))
        p = np.concatenate([pold, np.ones(r)])
        X = np.zeros((n + r, n + r), complex); X[:n, :n] = D; X += u*np.outer(p, p.conj())
        lhs, rhs = F(X, r), math.factorial(r)*u**r*F(D, r)
        ok1 &= abs(lhs - rhs) < 1e-7*(1 + abs(rhs)); worst = max(worst, abs(lhs - rhs)/(1 + abs(rhs)))
        b = r/u; t = b + rng.uniform(0, 3)
        ok2 &= abs(F(probe(X, p, t, r), r) - (t - b)*F(X, r)) < 1e-7*(1 + abs(F(X, r))*t)
        # Lemma 8.50's construction
        q = cv(n, 0.6)
        Xu = np.zeros((n + r, n + r), complex)
        Xu[:n, :n] = D + np.outer(q, q.conj()); Xu[:n, n:] = np.outer(q, np.ones(r)); Xu[n:, :n] = Xu[:n, n:].conj().T
        Xu[n:, n:] = u*np.ones((r, r))
        alt = np.zeros_like(Xu); alt[:n, :n] = D + (1 - 1/u)*np.outer(q, q.conj())
        col = np.concatenate([q/u, np.ones(r)]); alt += u*np.outer(col, col.conj())
        ok3 &= np.allclose(Xu, alt)
        Dm = D + (1 - 1/u)*np.outer(q, q.conj())
        if np.linalg.eigvalsh(Dm).min() > 0:
            ok3 &= abs(F(Xu, r) - math.factorial(r)*u**r*F(Dm, r)) < 1e-7*(1 + abs(F(Xu, r)))
        X1 = np.zeros((n + r, n + r), complex); X1[:n, :n] = D + np.outer(q, q.conj())
        X1[:n, n:] = np.outer(q, np.ones(r)); X1[n:, :n] = X1[:n, n:].conj().T; X1[n:, n:] = np.ones((r, r))
        rcol = np.concatenate([np.zeros(n), -np.ones(r)]); tt = rng.uniform(0.5, 4)
        big = probe(X1, rcol, tt + r, r); small = probe(D, q, tt, r)
        ok3 &= abs(F(big, r) - math.factorial(r)*F(small, r)) < 1e-7*(1 + abs(F(big, r)))
        Rbig = (tt + r)*F(X1, r) - F(big, r); Rsmall = tt*F(D, r) - F(small, r)
        ok3 &= abs(Rbig - math.factorial(r)*(r*F(D, r) + Rsmall)) < 1e-7*(1 + abs(Rbig))
report("Lemma 8.49 with arbitrary p_old: F(diag(D,0) + u[p]) = r! u^r F(D) (max rel err %.1e)" % worst, ok1)
report("(8.50): F(X[p, t]) = (t - r/u) F(X)", ok2)
report("Lemma 8.50: X_u decomposition, F(X_u) = r! u^r F(D + (1-1/u)[p]), probe -1 recovers D[p,t], "
       "R_{t+r}(X_1, r) = r!(r F(D) + R_t(D, p))", ok3)

s, m, kap, g, r = sp.symbols("s m kappa g r", positive=True)
z = lambda x: x/(1 + kap*x)
gs = 1 + kap*s
hm = m/(1 + kap*m/gs)
ok = sp.simplify(z(s + m) - z(s) - hm/gs**2) == 0
for rr in (1, 2, 3, 4):
    mt = 1 + rr*kap*m/g
    ok &= sp.simplify(sp.series(mt - (1 + kap*m/g)**rr, m, 0, 2).removeO()) == 0
    ok &= sp.simplify(sp.series((1 + kap*m/g)**rr*m/(1 + kap*m/g) - m, m, 0, 2).removeO()) == 0
report("(8.52): z(s+m) - z(s) = h_m/g^2; m t = (1 + kappa m/g)^r + O(m^2); (1 + kappa m/g)^r h_m = m + O(m^2)", ok)

ok = True
for r in (1, 2, 3):
    for _ in range(60):
        n = rng.integers(1, 5); D = randpd(n)*rng.uniform(0.1, 2)
        Mv = math.exp(sum(r*D[i, i].real - 1 for i in range(n)))
        v = F(D, r); ok &= -1e-12 <= v <= Mv + 1e-9
        pp = cv(n, 0.5); sv = rng.uniform(0, 2)
        M2 = math.exp(sum(r*(D + sv*np.outer(pp, pp.conj()))[i, i].real - 1 for i in range(n)))
        ok &= abs(M2 - Mv*math.exp(r*sv*np.vdot(pp, pp).real)) < 1e-9*M2
report("§8.16: 0 <= F <= M(D) = exp(sum(r D_ii - 1)); M(D + s[p]) = M(D) e^{r s |p|^2}", ok)

print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
