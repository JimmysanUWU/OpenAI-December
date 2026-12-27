#!/usr/bin/env python3
"""Round 253: RH §§3.4.9, 3.4.11-3.4.13 (the algebra of signals: frequency projections, Witt lifts, cutting into cells,
transport, reading from projections).  These sections are deductions; the written check is in
bsd/nodes/rh_3_4_9_13_algebra_of_signals.md.  This script tests the deductions in a classical model and checks the
explicit estimates.
Model: Laurent polynomials over Q in n = 2 variables with the 3-adic Gauss norm (power-multiplicative by Gauss's
lemma); the frequency of a monomial X^q is q; a cell U is cut out by affine forms with irrational offsets (so no
lattice point lies on a cutting line, the analogue of "no boundary terms"); e_U keeps the monomials with q in U;
recentering by a displacement d multiplies the coefficient of X^q by 3^{<q, d>}.
 1. Def 3.63 (1)-(2): e_empty = 0, e_whole = id, e_U e_V = e_{U cap V}, refinement is additive, scalars vanish off the
    central cell, e_U(xy) = 0 unless the Minkowski sum of the supports' cells meets U; projections are contractive.
 2. Def 3.63 (4), (6) and §3.4.12: after recentering, v_dest(e_U x) >= v_source(e_U x) - sup_U <q, d>, and on a slab
    a < d(q) < b: v_source - b <= v_dest <= v_source - a.
 3. §3.4.12 linear programming step: if d is bounded above on U = {g_i < 0}, then d <= C + sum c_i g_i with c_i >= 0
    (scipy linprog on random polygons), and off U, t max g_i - d(q) >= -C as soon as t >= sum c_i (the paper's
    "for large t" made explicit).  Control: a direction unbounded on U admits no such certificate.
 4. Example 3.73: the minimum clause t^{1/3} - t|r - c| exceeds b only within (t^{1/3} - b)/t = O(t^{-2/3}) of c, and the
    excess integral is exactly (t^{1/3} - b)^2 / t = O(t^{-1/3}) (symbolic).
 5. Mask bound under refinement: v(e_{U'} x) >= v(e_U x) for U' inside U, so sum_U int_U (f - v(e_U x))_+ dLambda can only
    decrease when the arrangement is refined (model, with Lambda = counting measure on the lattice window).
 6. §3.4.9.2: from theta e_V = e_V theta and phi e_V = e_{pV} phi follows theta_i e_U = e_{p^i U} theta_i (model: phi
    raises X^q to X^{pq}); the branch generators on Z_p[sqrt p]: xi = p - [p^flat] = T^2 - [t]^2 = (T - [t])(T + [t]) in
    W[T]/(T^2 - p) with [t]^2 = [p^flat], so xi_sigma = T - [t] divides xi and the other branch has T + [t] (symbolic).
 7. §3.4.9.3: the integrand (s r - v(r))_+ dr/r^2 is invariant under r -> p r, v -> p v, so every Frobenius shell
    (a, pa) contributes the same amount and one shell suffices (symbolic and numeric).
"""
import itertools, math, random, sys
from fractions import Fraction
import numpy as np
import sympy as sp
from scipy.optimize import linprog
rng = np.random.default_rng(253); random.seed(253)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

P = 3
def v3(x):
    if x == 0: return math.inf
    x = Fraction(x); n, d = x.numerator, x.denominator; e = 0
    while n % P == 0: n //= P; e += 1
    while d % P == 0: d //= P; e -= 1
    return e
def val(f): return min((v3(c) for c in f.values() if c != 0), default=math.inf)
def mul(f, g):
    h = {}
    for (q1, a), (q2, b) in itertools.product(f.items(), g.items()):
        q = (q1[0] + q2[0], q1[1] + q2[1]); h[q] = h.get(q, 0) + a * b
    return {q: c for q, c in h.items() if c != 0}
def rand_poly(R=3, nterms=8):
    f = {}
    for _ in range(nterms):
        q = (int(rng.integers(-R, R + 1)), int(rng.integers(-R, R + 1)))
        f[q] = Fraction(int(rng.integers(-20, 21)) * 3 ** int(rng.integers(0, 3)), 3 ** int(rng.integers(0, 2)))
    return {q: c for q, c in f.items() if c != 0}
def rand_cell(k=2):
    """intersection of k open half-planes g_i(q) = <w_i, q> - c_i < 0 with irrational offsets"""
    forms = [(rng.normal(size=2), float(rng.normal()) + math.sqrt(2) * 1e-3) for _ in range(k)]
    return forms
def inU(q, U): return all(float(np.dot(w, q)) - c < 0 for (w, c) in U)
def proj(f, U): return {q: c for q, c in f.items() if inU(q, U)}

# 1
ok1 = True
for _ in range(300):
    f, g = rand_poly(), rand_poly(); U, V = rand_cell(), rand_cell()
    ok1 &= proj(proj(f, U), V) == proj(f, U + V)                         # intersection = concatenated forms
    ok1 &= val(proj(f, U)) >= val(f)                                     # contractive
    # refinement by one more cut h: e_U = e_{U cap h<0} + e_{U cap h>0}
    w, c = rng.normal(size=2), float(rng.normal()) + 1e-3 * math.sqrt(3)
    left, right = proj(f, U + [(w, c)]), proj(f, U + [(-w, -c)])
    ok1 &= {**left, **right} == proj(f, U) and not (set(left) & set(right))
    ok1 &= val(mul(f, g)) == val(f) + val(g)                               # Gauss norm power-multiplicative
    # product rule: supports of e_U f and e_V g sum into the support of the product
    fu, gv = proj(f, U), proj(g, V)
    S = {(a[0] + b[0], a[1] + b[1]) for a in fu for b in gv}
    ok1 &= set(mul(fu, gv)) <= S
    if inU((0, 0), U) is False: ok1 &= proj({(0, 0): Fraction(5)}, U) == {}
check("1 Def 3.63 (1)-(2): e_U e_V = e_{U cap V}, refinement additive, contractive, scalars off central cell, product rule", ok1)

# 2 transport
ok2 = True
for _ in range(300):
    f = rand_poly(); d = np.array([int(rng.integers(-2, 3)), int(rng.integers(-2, 3))])
    U = rand_cell()
    fu = proj(f, U)
    if not fu: continue
    moved = {q: c * Fraction(3) ** int(np.dot(q, d)) for q, c in fu.items()}
    sup = max(int(np.dot(q, d)) for q in fu); inf = min(int(np.dot(q, d)) for q in fu)
    # here recentering adds d(q) (the paper's displacement -d): slab a < d(q) < b gives v_s + a <= v_dest <= v_s + b,
    # i.e. the loss is at most -inf d = sup of the paper's <q, d> on the cell
    ok2 &= val(fu) + inf <= val(moved) <= val(fu) + sup
check("2 transport on a cell changes valuations by at most sup_U <q, d> (slab: between a and b)", ok2)

# 3 LP certificate
ok3 = True; tested = 0; unb_ctrl = False
for _ in range(300):
    k = int(rng.integers(3, 6))
    W = rng.normal(size=(k, 2)); cvec = rng.uniform(0.5, 2, size=k)       # g_i(q) = W_i q - c_i, origin inside
    dvec = rng.normal(size=2)
    # sup of d over U = {W q < c}: LP
    res = linprog(-dvec, A_ub=W, b_ub=cvec, bounds=[(None, None)] * 2)
    if res.status == 3:     # unbounded: no certificate should exist
        cert = linprog(np.zeros(k), A_eq=W.T, b_eq=dvec, bounds=[(0, None)] * k)
        unb_ctrl |= cert.status != 0
        continue
    tested += 1
    # dual: d = sum c_i W_i with c_i >= 0, then d(q) = sum c_i (g_i(q) + c_i') <= C + sum c_i g_i with C = sum c_i c_i'
    cert = linprog(np.zeros(k), A_eq=W.T, b_eq=dvec, bounds=[(0, None)] * k)
    ok3 &= cert.status == 0
    ci = cert.x; C = float(ci @ cvec); tmin = ci.sum()
    for _ in range(200):
        q = rng.normal(size=2) * 5; g = W @ q - cvec
        if g.max() >= 0:
            for t in (tmin, tmin + 1, 10 * tmin + 1):
                ok3 &= t * g.max() - float(dvec @ q) >= -C - 1e-9
check("3 LP duality: d bounded on U gives d <= C + sum c_i g_i, and t max g_i - d >= -C off U once t >= sum c_i", ok3 and tested > 50, f"{tested} bounded cases")
check("3c control: a direction unbounded on U has no nonnegative certificate", unb_ctrl)

# 4 Example 3.73
t, b, u = sp.symbols('t b u', positive=True)
A = t ** sp.Rational(1, 3) - b
excess = 2 * sp.integrate(A - t * u, (u, 0, A / t))
check("4 Example 3.73: width (t^{1/3} - b)/t, excess integral (t^{1/3} - b)^2/t = O(t^{-1/3})",
      sp.simplify(excess - A ** 2 / t) == 0 and sp.limit(excess * t ** sp.Rational(1, 3), t, sp.oo) == 1)

# 5 refinement monotone
ok5 = True
for _ in range(200):
    f = rand_poly(R=4, nterms=14)
    U = rand_cell(1); w, c = rng.normal(size=2), float(rng.normal()) + 1e-3 * math.sqrt(5)
    Ua, Ub = U + [(w, c)], U + [(-w, -c)]
    window = [(i, j) for i in range(-4, 5) for j in range(-4, 5)]
    fprof = {q: float(rng.uniform(-1, 3)) for q in window}
    def bound(cells):
        tot = 0.0
        for q in window:
            for Uc in cells:
                if inU(q, Uc):
                    vv = val(proj(f, Uc)); tot += max(fprof[q] - (vv if vv != math.inf else 1e9), 0)
        return tot
    Vc = [(-w2, -c2) for (w2, c2) in U]
    coarse = [U, Vc]; fine = [Ua, Ub, Vc]
    ok5 &= bound(fine) <= bound(coarse) + 1e-12
check("5 mask bound: refining the arrangement can only lower sum_U int_U (f - v(e_U x))_+ dLambda", ok5)

# 6 Frobenius and branches
ok6 = True
for _ in range(200):
    f = rand_poly(); U = rand_cell(); pp = 3
    phi = lambda g: {(pp * q[0], pp * q[1]): c for q, c in g.items()}
    pU = [(w, pp * c) for (w, c) in U]                 # pU = {q : q/p in U}
    ok6 &= phi(proj(f, U)) == proj(phi(f), pU)
T_, s_, p_ = sp.symbols('T s p')
xi = p_ - s_ ** 2
check("6 phi e_U = e_{pU} phi (so theta_i e_U = e_{p^i U} theta_i); xi = (T - [t])(T + [t]) mod T^2 - p",
      ok6 and sp.expand(xi.subs(p_, T_ ** 2) - (T_ - s_) * (T_ + s_)) == 0)

# 7 Frobenius shell invariance
r, s, p = sp.symbols('r s p', positive=True); vf = sp.Function('v')
integrand = (s * r - vf(r)) / r ** 2
scaled = (s * (p * r) - p * vf(r)) / (p * r) ** 2 * p      # r -> p r, dr -> p dr, v(p r) = p v(r)
check("7 Frobenius shells: (s r - v) dr / r^2 is invariant under r -> p r, v -> p v, so each shell contributes equally",
      sp.simplify(scaled - integrand) == 0)
vals = []
for (a0, pp, ss) in ((1.0, 3, 0.7), (0.5, 5, 1.3)):
    vstep = lambda x: 0.4 * a0 * pp ** math.floor(math.log(x / a0, pp))   # Frobenius-equivariant step profile
    shell = lambda a: float(np.trapezoid([max(ss * x - vstep(x), 0) / x ** 2 for x in np.linspace(a, pp * a, 200001)[:-1]],
                                     np.linspace(a, pp * a, 200001)[:-1]))
    vals.append((shell(a0), shell(a0 * pp), shell(a0 * pp ** 2)))
check("7 numeric: equivariant profile gives equal contributions on successive shells",
      all(abs(x - y) < 1e-3 * max(1, x) and abs(y - z) < 1e-3 * max(1, y) for x, y, z in vals),
      "; ".join(f"{x:.4f}, {y:.4f}, {z:.4f}" for x, y, z in vals))
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
