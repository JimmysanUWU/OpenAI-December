#!/usr/bin/env python3
"""Round 255: RH §§3.5.4-3.5.5 (pressure comparison for terminal bits; recovering the bits and the two wires).
The written step-by-step check is bsd/nodes/rh_3_5_4_5_terminal_bits.md.
 1. §3.5.4 coefficient of an isolated scale: a sublinear response that is linear (both signs) on each coordinate axis is
    linear (the r254 lemma, m axes), so the slope for simultaneous unit motion is the sum of the terminal entropies.
    Control: a sublinear function linear on rays only (max(x_1, ..., x_m, 0)) has diagonal slope below the sum.
 2. §3.5.4 concavity step: for concave z with l' < l < l'', (z_{l'} - z_l)_+ <= (l - l')/(l'' - l') (|z_{l'}| + |z_{l''}|)
    (random concave sequences).  Control: a convex sequence violates it.
 3. §3.5.4 wire value: for the geometric law of ratio q = exp(-s/T), Shannon entropy minus (s/T) * mean degree equals
    log Z_s exactly, Z_s = (1 - q)^{-1} (the Gibbs identity behind "2l log Z_s"); truncation at degree 10gT changes
    log Z_s by at most exp(-10 g s)-size terms.
 4. §3.5.4 sensor arithmetic: the tent l min(r - p, 2p - r) integrated against dr/r^2 over (p, 2p) gives l log(9/8)
    exactly, for every p; Z_1 Z_2 / Z_{3/2}^2 -> 9/8 as T -> infinity; Z_1/Z_2 = 1 + exp(-1/T) <= 2; the strips of width
    eta p beyond the octave with height <= l eta p contribute O(l eta^2).
 5. §3.5.5 exact two-sensor computation: for b in {0, 1}, (b + w)(b + w - 1) = (2b - 1)w + w^2 and (2b - 1)^{2h} = 1;
    tapping [z(z - 1)]^h P_i(z) at z = b + w, the coefficient of w^j vanishes for j < h, and at j = h times (2b - 1)^h
    it is P_i(b) = [i = b] (symbolic, h <= 6): the matrix is triangular with diagonal one and forces the bit.
    Control: for b = 1/2 (not a bit) the w^h coefficient vanishes, so the recovery needs b^2 = b.
 6. §3.5.5 scores: diagonal degrees (2h + 1, h) on scores -(l/T)(1, 2) give -(4h + 1)l/T against the wire score
    -2 s l h/T = -4hl/T (s = 2); the second sensor's endpoints sum to 3 and its wire (s = 3/2) scores -3l/T per degree,
    exactly; so the group score is the wire score less N m l/T.
"""
import math, sys
import numpy as np
import sympy as sp
rng = np.random.default_rng(255)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

# 1. axis-linear sublinear => linear: the hand proof (note) by induction; controls only
m = 4
fr = lambda x: max(max(x), 0.0)
diag = fr(np.ones(m)); axis_sum = sum(fr(np.eye(m)[i]) for i in range(m))
check("1c control: max(x_1..x_m, 0) is linear on rays only; diagonal slope 1 < sum of axis slopes " + str(m),
      diag < axis_sum)

# 2. concavity step
ok2 = True; broke = False
for _ in range(2000):
    n = 12; incr = np.sort(rng.normal(size=n))[::-1]            # decreasing increments -> concave
    z = np.concatenate([[0], np.cumsum(incr)])
    l1, l, l2 = sorted(rng.choice(np.arange(n + 1), 3, replace=False))
    lhs = max(z[l1] - z[l], 0); rhs = (l - l1) / (l2 - l1) * (abs(z[l1]) + abs(z[l2]))
    ok2 &= lhs <= rhs + 1e-12
    zc = np.concatenate([[0], np.cumsum(np.sort(rng.normal(size=n)))])   # convex
    lhs_c = max(zc[l1] - zc[l], 0); rhs_c = (l - l1) / (l2 - l1) * (abs(zc[l1]) + abs(zc[l2]))
    broke |= lhs_c > rhs_c + 1e-9
check("2 concavity: (z_l' - z_l)_+ <= (l - l')/(l'' - l')(|z_l'| + |z_l''|)", ok2)
check("2c control: a convex sequence violates it", broke)

# 3. Gibbs identity for the wire
ok3 = True
for s in (1.0, 1.5, 2.0):
    for T in (2.0, 10.0, 100.0):
        q = math.exp(-s / T); Z = 1 / (1 - q)
        K = np.arange(0, 20000); P = (1 - q) * q ** K
        Hs = float(-(P[P > 0] * np.log(P[P > 0])).sum()); mean = float((K * P).sum())
        ok3 &= abs(Hs - (s / T) * mean - math.log(Z)) < 1e-8
        for g in (1, 2):
            cut = int(10 * g * T); Ztr = (1 - q ** (cut + 1)) / (1 - q)
            ok3 &= abs(math.log(Z) - math.log(Ztr)) <= 2 * math.exp(-10 * g * s) + 1e-15
check("3 wire value: H - (s/T) E[deg] = log Z_s exactly; truncation at 10gT costs <= 2 exp(-10gs)", ok3)

# 4. sensor arithmetic
r, p, T, eta = sp.symbols('r p T eta', positive=True)
tent = sp.integrate((r - p) / r ** 2, (r, p, sp.Rational(3, 2) * p)) + sp.integrate((2 * p - r) / r ** 2, (r, sp.Rational(3, 2) * p, 2 * p))
ok4 = sp.simplify(sp.expand_log(tent - sp.log(sp.Rational(9, 8)), force=True)) == 0
Z = lambda s: 1 / (1 - sp.exp(-s / T))
ok4 &= sp.limit(Z(1) * Z(2) / Z(sp.Rational(3, 2)) ** 2, T, sp.oo) == sp.Rational(9, 8)
ok4 &= sp.simplify(Z(1) / Z(2) - (1 + sp.exp(-1 / T))) == 0
strip = sp.integrate(eta * p / r ** 2, (r, 2 * p, (2 + eta) * p)) + sp.integrate(eta * p / r ** 2, (r, (1 - eta) * p, p))
ok4 &= sp.limit(strip / eta ** 2, eta, 0) == sp.Rational(5, 4)      # eta^2/4 above 2p, eta^2 below p
check("4 tent integral = log(9/8) for every p; Z1 Z2/Z_{3/2}^2 -> 9/8; Z1/Z2 = 1 + e^{-1/T}; strips O(eta^2)", ok4)

# 5. two-sensor triangularity
b, w = sp.symbols('b w')
ok5 = True
for bv in (0, 1):
    ok5 &= sp.expand((bv + w) * (bv + w - 1) - ((2 * bv - 1) * w + w ** 2)) == 0
    for h in range(0, 7):
        ok5 &= (2 * bv - 1) ** (2 * h) == 1
        for i, Pi in enumerate((lambda z: 1 - z, lambda z: z)):
            z = bv + w
            poly = sp.Poly(sp.expand((z * (z - 1)) ** h * Pi(z)), w)
            coeffs = {mon[0]: c for mon, c in zip(poly.monoms(), poly.coeffs())}
            ok5 &= all(coeffs.get(j, 0) == 0 for j in range(h))
            ok5 &= coeffs.get(h, 0) * (2 * bv - 1) ** h == (1 if i == bv else 0)
ctrl5 = sp.Poly(sp.expand(((sp.Rational(1, 2) + w) * (sp.Rational(1, 2) + w - 1)) ** 2), w).coeff_monomial(w ** 2)
check("5 [z(z-1)]^h P_i(z) at z = b + w: zero below w^h, P_i(b) = [i = b] at w^h (b in {0,1}, h <= 6)", ok5)
check("5c control: at b = 1/2 the w^h coefficient is not 1 (b^2 = b is used)", ctrl5 * (2 * sp.Rational(1, 2) - 1) ** 2 != 1)

# 6. scores
l, Tt, h_, N, mm = sp.symbols('l T h N m', positive=True)
first = -(l / Tt) * (1 * (2 * h_ + 1) + 2 * h_)
wire1 = -2 * 2 * l * h_ / Tt
second_end = (1 - sp.Symbol('eta')) + (2 + sp.Symbol('eta'))
ok6 = sp.simplify(first - (-(4 * h_ + 1) * l / Tt)) == 0 and sp.simplify(first - wire1 + l / Tt) == 0 and sp.simplify(second_end - 3) == 0
ok6 &= sp.simplify(-2 * sp.Rational(3, 2) * l / Tt - (-(l / Tt) * second_end)) == 0
check("6 diagonal score -(4h+1)l/T = wire score - l/T per bit; second sensor matches its wire exactly", ok6)
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
