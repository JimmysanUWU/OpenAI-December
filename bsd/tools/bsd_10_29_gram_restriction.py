"""Round 175: BSD §10.29 (compatibility of the Gram matrices under restriction): the checkable steps.

Checks:
 1. rank bound d = 4 r_an: a positive semidefinite Hermitian form on C^m of complex rank <= k, restricted to real vectors
    (one real direction per row: v_i = t_i u_i with fixed complex units u_i), has real rank <= 2k; taking real and
    imaginary parts of a Gram representation in C^k gives one in R^{2k}. Control: the bound 2k is attained for
    generic directions (so it cannot be improved to k).
 2. (10.90)'s shape: a quaternion-unit-invariant nonnegative quadratic form whose t_i^2 coefficient vanishes when z_i = 0
    is h_i |z_i|^2 on the diagonal; the mixed coefficient vanishes when either z_i or z_j does (numeric on random
    forms of the stated type H(t_i z_i)).
 3. the conditional-mean identity: if U = E[V | F] then E|V - U|^2 = EV^2 - EU^2 (finite probability spaces); so second
    moments are nondecreasing along inclusions. Control: for U not the conditional mean the identity fails.
 4. the recovery bound: for slopes with E s^2 <= M, the trace on a piece of rank delta is at most sqrt(delta M)
    (Cauchy-Schwarz), so a rank error delta costs at most C sqrt(delta).
 5. the grade trick: the ordered product filtration of the pencils for 2L and 3L has grades +-2L +-3L, one of which is L.
"""
import itertools, random
import numpy as np
random.seed(175); rng = np.random.default_rng(175)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)

ok1 = True; attained = 0
for _ in range(500):
    m = random.randint(2, 9); k = random.randint(1, 4)
    G = rng.normal(size=(m, k)) + 1j*rng.normal(size=(m, k))
    Hf = G @ G.conj().T                                       # Hermitian PSD, complex rank <= k
    u = np.exp(1j*rng.uniform(0, 2*np.pi, m))                 # one real direction per row
    Rf = np.real(np.diag(u.conj()) @ Hf @ np.diag(u))         # real restriction: t -> (t*u)^* H (t*u)
    rk = np.linalg.matrix_rank(Rf, tol=1e-8)
    ok1 &= rk <= 2*k
    # real Gram representation from real and imaginary parts
    W = np.diag(u.conj()) @ G
    Rg = np.hstack([W.real, W.imag]) @ np.hstack([W.real, W.imag]).T
    ok1 &= np.allclose(Rg, Rf, atol=1e-9)
    attained += rk == min(2*k, m)
report("real restriction of a Hermitian PSD form of complex rank k has real rank <= 2k, via real and imaginary parts", ok1)
report("control: the bound 2k is attained for generic directions (%d of 500)" % attained, attained > 400)

def qmul(a, b):
    a1, b1, c1, d1 = a; a2, b2, c2, d2 = b
    return np.array([a1*a2 - b1*b2 - c1*c2 - d1*d2, a1*b2 + b1*a2 + c1*d2 - d1*c2,
                     a1*c2 - b1*d2 + c1*a2 + d1*b2, a1*d2 + b1*c2 - c1*b2 + d1*a2])
ok2 = True
for _ in range(200):
    m = random.randint(2, 4)
    h = rng.uniform(0, 2, m); C = rng.normal(size=(m, m)); C = C @ C.T
    # H(w) = sum_ij C_ij <w_i, w_j> with C PSD and h on the diagonal: unit-invariant, nonnegative
    C[np.diag_indices(m)] = h + np.abs(C).sum(axis=1)       # keep it PSD by diagonal dominance
    def Hform(w): return sum(C[i, j]*float(w[i] @ w[j]) for i in range(m) for j in range(m))
    z = [rng.normal(size=4) for _ in range(m)]
    unit = rng.normal(size=4); unit /= np.linalg.norm(unit)
    zr = [qmul(zi, unit) for zi in z]
    t = rng.normal(size=m)
    ok2 &= abs(Hform([t[i]*z[i] for i in range(m)]) - Hform([t[i]*zr[i] for i in range(m)])) < 1e-8
    ok2 &= Hform([t[i]*z[i] for i in range(m)]) >= -1e-9
    # coefficient of t_i^2 is C_ii |z_i|^2, mixed coefficient vanishes if z_i = 0
    i, j = random.sample(range(m), 2)
    def coef(zz, a, b):
        e = lambda s: np.array([1.0 if q == s else 0.0 for q in range(m)])
        f = lambda tt: Hform([tt[q]*zz[q] for q in range(m)])
        return (f(e(a) + e(b)) - f(e(a) - e(b)))/4
    zz = list(z); zz[i] = np.zeros(4)
    ok2 &= abs(coef(zz, i, j)) < 1e-12
    ok2 &= abs((Hform([(1.0 if q == i else 0.0)*z[q] for q in range(m)])) - C[i, i]*float(z[i] @ z[i])) < 1e-9
report("(10.90): unit-invariant, nonnegative, diagonal h_i|z_i|^2, mixed terms vanish with a zero coordinate", ok2)

ok3 = True; ctrl3 = 0
for _ in range(2000):
    n = random.randint(2, 12); p = rng.dirichlet(np.ones(n)); V = rng.normal(size=n)
    parts = rng.integers(0, random.randint(1, n), n)
    U = np.zeros(n)
    for c in set(parts):
        idx = parts == c; U[idx] = np.sum(p[idx]*V[idx])/np.sum(p[idx])
    ok3 &= abs(np.sum(p*(V - U)**2) - (np.sum(p*V**2) - np.sum(p*U**2))) < 1e-10
    U2 = U + rng.normal(0, 0.3, n)
    ctrl3 += abs(np.sum(p*(V - U2)**2) - (np.sum(p*V**2) - np.sum(p*U2**2))) > 1e-6
report("conditional-mean identity E|V - U|^2 = EV^2 - EU^2", ok3)
report("control: a non-conditional-mean U breaks it (%d of 2000)" % ctrl3, ctrl3 > 1900)

ok4 = True
for _ in range(2000):
    n = 1000; s = rng.standard_t(5, n); M = np.mean(s**2)
    delta = rng.uniform(0, 0.3); k = int(delta*n)
    idx = np.argsort(-np.abs(s))[:k]                         # worst piece of rank delta
    ok4 &= abs(np.sum(s[idx]))/n <= np.sqrt(delta*M) + 1e-12
report("trace on a piece of rank delta <= sqrt(delta E s^2) (worst pieces)", ok4)

grades = sorted({a*2 + b*3 for a in (1, -1) for b in (1, -1)})
report("grades of the 2L and 3L pencils: %s contains 1 (= L)" % grades, 1 in grades)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
