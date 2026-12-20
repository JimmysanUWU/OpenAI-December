"""Round 178: RH Lemma 7.32 (charges and the Gaussian estimate (7.19)): the identities in its proof.

Checks:
 1. the midpoint identity N = M^2 + delta^2 (N = mean of |F_eps|^2, M = |mid(F_+, F_-)|, delta = rho(F_+, F_-)/2) for two
    flags, computed in their common apartment on subspaces of F_2^3 and F_2^4 (exact up to rounding); it is an
    identity, not just the CAT(0) inequality, because the apex and both flags lie in one flat apartment.
    Control: a third point outside the apartment (a flag Z in general position) gives only the inequality
    d(Z, mid)^2 <= mean d(Z, F_eps)^2 - delta^2, strictly in some cases.
 2. the charge matrices A [[1, -eps u], [-eps u, u^2]] with A = 1/(2 kappa), u = kappa/h are positive semidefinite (rank one).
 3. N - delta^2/2 - M p >= (N - p^2)/2 when N = M^2 + delta^2 (the difference is (M - p)^2/2).
 4. the limits: (A u^2/2)((1 + h^2)^2 - 1) -> kappa/2 as h -> 0; and the final algebra
    (1 + A) D - (A - kappa/2) D = (1 + kappa/2) D, then (1 + kappa/2) <P, P_T> >= e + (kappa/2) |P|^2 rearranges to (7.19):
    |P|^2 <= (1 + 2/kappa) <P, P_T> - (2/kappa) e.
 5. the change of e per unit mass for a central shift: -2 kappa (-gamma) gamma - kappa gamma^2 = kappa gamma^2.
"""
import random
import numpy as np
import sympy as sp
random.seed(178); rng = np.random.default_rng(178)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)
def basis(vecs):
    out = []
    for v in vecs:
        for b in out: v = min(v, v ^ b)
        if v: out.append(v)
    return out
def span(U):
    S = {0}
    for v in basis(list(U)): S |= {s ^ v for s in S}
    return frozenset(S)
def dim(S): return len(S).bit_length() - 1
ZERO = frozenset({0})
def full(n): return span([1 << i for i in range(n)])
def rand_flag(n):
    vs = [random.getrandbits(n) for _ in range(n + 3)]; cur = []; ch = []
    for v in vs:
        nb = basis(cur + [v])
        if len(nb) > len(cur) and random.random() < 0.85: cur = nb; ch.append(span(cur))
    if not ch or ch[-1] != full(n): ch.append(full(n))
    ch = ch[::-1] + [ZERO]
    return (ch, sorted(rng.normal(0, 2, len(ch) - 1)))
def masses(X, Y):
    (cx, sx), (cy, sy) = X, Y
    return [(i, j, dim(cx[i] & cy[j]) - dim(cx[i + 1] & cy[j]) - dim(cx[i] & cy[j + 1]) + dim(cx[i + 1] & cy[j + 1]))
            for i in range(len(sx)) for j in range(len(sy))]
def law(X, Y, n): return [(X[1][i], Y[1][j], m/n) for i, j, m in masses(X, Y) if m]
def d2(X, Y, n): return sum(m*(x - y)**2 for x, y, m in law(X, Y, n))
def nrm2(X, n): return sum(m*x*x for x, y, m in law(X, X, n))
def A_of(X, Y, U):
    return span([v for (i, j) in U for v in (X[0][i] & Y[0][j])])
def apt(X, Y, s):
    vals = sorted(set(s.values()))
    return ([A_of(X, Y, [c for c in s if s[c] >= v]) for v in vals] + [ZERO], vals)
def mid(X, Y):
    return apt(X, Y, {(i, j): (X[1][i] + Y[1][j])/2 for i in range(len(X[1])) for j in range(len(Y[1]))})
ok1 = True; strict = 0
for _ in range(500):
    n = random.choice([3, 4]); Fp, Fm, Z = rand_flag(n), rand_flag(n), rand_flag(n)
    Mf = mid(Fp, Fm)
    N = (nrm2(Fp, n) + nrm2(Fm, n))/2; M2 = nrm2(Mf, n); delta2 = d2(Fp, Fm, n)/4
    ok1 &= abs(N - (M2 + delta2)) < 1e-9
    lhs = d2(Z, Mf, n); rhs = (d2(Z, Fp, n) + d2(Z, Fm, n))/2 - delta2
    ok1 &= lhs <= rhs + 1e-9; strict += lhs < rhs - 1e-6
report("midpoint identity N = M^2 + delta^2 (500 flag pairs); for a third flag only the CAT(0) inequality", ok1)
report("control: the inequality is strict for some flags outside the apartment (%d of 500)" % strict, strict > 0)

k, h, u, eps, M, p, dl = sp.symbols('kappa h u epsilon M p delta', positive=True)
Aval = 1/(2*k); uval = k/h
ok2 = True
for e in (1, -1):
    Mx = Aval*sp.Matrix([[1, -e*uval], [-e*uval, uval**2]])
    ok2 &= sp.simplify(Mx.det()) == 0 and sp.simplify(Mx.trace()) != 0
    ok2 &= all(sp.simplify(ev) >= 0 for ev in Mx.subs({k: sp.Rational(3, 2), h: sp.Rational(1, 7)}).eigenvals())
report("charge matrices are positive semidefinite of rank one", ok2)

Nn = M**2 + dl**2
ok3 = sp.simplify((Nn - dl**2/2 - M*p) - (Nn - p**2)/2 - (M - p)**2/2) == 0
report("N - delta^2/2 - M p - (N - p^2)/2 = (M - p)^2/2", ok3)

lim = sp.limit(Aval*uval**2/2*((1 + h**2)**2 - 1), h, 0)
D, e_, P2, PT = sp.symbols('D e P2 PT')
ok4 = sp.simplify(lim - k/2) == 0
ok4 &= sp.simplify((1 + Aval)*D - (Aval - k/2)*D - (1 + k/2)*D) == 0
# (1 + k/2) PT >= e + (k/2) P2  <=>  P2 <= (1 + 2/k) PT - (2/k) e
ok4 &= sp.simplify(((1 + k/2)*PT - e_ - (k/2)*P2)*(2/k) - ((1 + 2/k)*PT - (2/k)*e_ - P2)) == 0
report("limits and the rearrangement to (7.19)", ok4)

g = sp.symbols('gamma')
ok5 = sp.simplify(-2*k*(-g)*g - k*g**2 - k*g**2) == 0
report("change of e per unit mass is kappa gamma^2", ok5)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
