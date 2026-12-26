#!/usr/bin/env python3
"""Round 252: Ш Lemma 8.63 (output of a single hop), the steps of its proof.
 1. Tangent scores: l_c(t) = 2ct - c^2 is affine, so (1 - v) l_c(t) + v l_c(s) = l_c((1 - v)t + vs); t^2 - l_c(t) = (t-c)^2,
    so on a trimmed bin the bin's own tangent strictly exceeds every other bin's tangent.  Hence, by deduction, the sum of
    slot scores (1 - v) l_{c1}(t) + v l_{c2}(s) >= l_c((1 - v)t + vs) with equality iff c1 = c2 = c: the Jensen rule keeps
    exactly the product from the probe's own bin.  Checked on random bin grids, and the deduction is written out.
    Control: without trimming (t on a bin boundary) two tangents tie and the inequality is not strict.
 2. Shares: w = vs/((1 - v)t + vs) = v(1 + O(Delta)) when |t - s| <= Delta; with w in [v(1 - e^{-B/2}), v(1 + e^{-B/2})]
    the normalized coordinates (1 - w)r/(1 - v) and wr/v differ from r by O(e^{-B/2}).
 3. Angular mass: c_m = Gamma((m+2)/2)/pi^{m/2} normalizes c_m (1 + |s|^2)^{-(m+2)/2} on R^m (m = 1..4, numerically);
    a cube of side h at slope norm R >> 1 has mass ~ c_m h^m R^{-(m+2)}, the formula behind log mass = -G + o(G).
 4. A/M <= k exp(-G/4 + o(G)) <= e^{-30L} with (L, G) = (e_14, e_18), k <= exp L: holds once log d is past a small
    threshold (recorded); scalar Wishart hA(1 - A/M) is then within e^{-30L} of hA.
"""
import math, sys
import numpy as np
from scipy import integrate, special
rng = np.random.default_rng(252)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

l = lambda c, t: 2 * c * t - c * c
ok1 = True; strict = True
for _ in range(2000):
    nb = int(rng.integers(3, 9)); lo, hi = 1.0, 2.0; Dl = (hi - lo) / nb; eta = 0.05
    centers = [lo + Dl * (q + 0.5) for q in range(nb)]
    v = rng.uniform(0.01, 0.5)
    pick = lambda q: centers[q] + rng.uniform(-1, 1) * Dl / 2 * (1 - 2 * eta)      # trimmed bin
    c1, c2, cp = (int(rng.integers(nb)) for _ in range(3))
    t, s = pick(c1), pick(c2)
    r = (1 - v) * t + v * s
    ok1 &= abs((1 - v) * l(centers[cp], t) + v * l(centers[cp], s) - l(centers[cp], r)) < 1e-12
    own = all(l(centers[c1], t) > l(centers[q], t) for q in range(nb) if q != c1)
    ok1 &= own
    total = (1 - v) * l(centers[c1], t) + v * l(centers[c2], s)
    if c1 == c2 == cp: ok1 &= abs(total - l(centers[cp], r)) < 1e-12
    else: strict &= total > l(centers[cp], r) + 1e-15
check("1 tangents affine; own tangent strictly largest on its trimmed bin; slot scores >= probe score, equality iff same bin", ok1 and strict)
c, cprime = 1.25, 1.75; tb = (c + cprime) / 2
check("1c control: on the untrimmed bin boundary two tangents tie, so strictness needs the trim", abs(l(c, tb) - l(cprime, tb)) < 1e-12)

ok2 = True
for _ in range(2000):
    v = rng.uniform(0.001, 0.3); Dl = 10 ** rng.uniform(-6, -2); t = rng.uniform(1, 2); s = t + rng.uniform(-Dl, Dl)
    w = v * s / ((1 - v) * t + v * s)
    ok2 &= abs(w / v - 1) <= 2 * Dl
    B = rng.uniform(5, 40); w2 = v * (1 + rng.uniform(-1, 1) * math.exp(-B / 2)); r = rng.uniform(1, 2)
    ok2 &= abs((1 - w2) * r / (1 - v) - r) <= 2 * math.exp(-B / 2) and abs(w2 * r / v - r) <= 2 * math.exp(-B / 2)
check("2 share w = v(1 + O(Delta)); normalized coordinates within O(e^{-B/2}) of r", ok2)

ok3 = True
for m in (1, 2, 3, 4):
    cm = special.gamma((m + 2) / 2) / math.pi ** (m / 2)
    # radial integral: c_m * surface(S^{m-1}) * int_0^inf r^{m-1}(1+r^2)^{-(m+2)/2} dr
    surf = 2 * math.pi ** (m / 2) / special.gamma(m / 2)
    rad = integrate.quad(lambda r: r ** (m - 1) * (1 + r * r) ** (-(m + 2) / 2), 0, np.inf)[0]
    ok3 &= abs(cm * surf * rad - 1) < 1e-8
    R, h = 1e3, 1e-2
    approx = cm * h ** m * R ** (-(m + 2))
    exact = cm * h ** m * (1 + R * R) ** (-(m + 2) / 2)   # density essentially constant on the small cube
    ok3 &= abs(math.log(exact / approx)) < 1e-5
check("3 c_m = Gamma((m+2)/2)/pi^{m/2} normalizes the angular law; far cube mass ~ c_m h^m R^{-(m+2)}", ok3)

def holds(x):   # x = log d; log(A/M) <= L - G/4 (k <= e^L, o(G) dropped) <= -30 L  <=>  G/4 >= 31 L
    L = x ** 14; G = x ** 18      # logs of e_14, e_18; compare e^{x^18}/4 >= 31 e^{x^14}
    return x ** 18 - math.log(4) >= math.log(31) + x ** 14
xs = np.linspace(1.0, 3.0, 20001)
x0 = next(x for x in xs if holds(x) and all(holds(y) for y in np.linspace(x, 3, 200)))
check("4 A/M <= e^{-30L}: G/4 >= 31 L with (L, G) = (e_14, e_18) from log d >= x0", holds(x0) and not holds(x0 - 1e-3), f"x0 = {x0:.4f}")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
