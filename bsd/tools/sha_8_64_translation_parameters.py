#!/usr/bin/env python3
"""Round 248: Ш paper Thm 8.64 (translation of depths), Example 8.54 and the arithmetic of §8.7.4 (formulas read from
the page image, p. 223).  Notation: e_j = exp((log d)^j).
 1. Example 8.54: (L, B, U, G) = (e_14, e_15, e_16, e_18); the log of each entry dominates ten times the log of the
    preceding one exactly when log d >= 10 (so "large d" means d >= e^10), and m ~ d = o(L).
 2. Thm 8.64's example: with |a|, |t|, |f| <= e_100^2 = exp(2 (log d)^100) the error per unit mass e^{-L} D is at most
    exp(-d^200), since e_14 - 2 (log d)^100 >= d^200 for large d; record the threshold (in log space).
 3. §8.7.4: w/v = (s'_H - s_H)/(v (z_H - s_H)) = (+-eps e^B + O(eps)) / (+-eps e^B + O(eps e^{-U} + v e^L)) is
    1 + O(e^{-B}) when the signs agree and v e^L = o(eps) (v = eps^{3/2}, so this needs eps << e^{-2L}).
    Control: opposite signs give a ratio near -1.
 4. §8.7.4: the angular density on R^m proportional to (1 + |s|^2)^{-(m+2)/2} has log-gradient -(m+2)s/(1 + |s|^2), of
    norm at most (m+2)/2; translating by s* = eps e^B H changes the log density by at most (m+2) eps e^B, so the masses
    agree within a factor 2 once (m+2) eps e^B <= log 2 (checked with exact masses on random sectors in m = 1, 2).
"""
import math, sys
import numpy as np
rng = np.random.default_rng(248)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

# 1. Example 8.54 in log space: log e_j = x^j with x = log d
def dominates(x): return all(x ** b >= 10 * x ** a for a, b in ((14, 15), (15, 16), (16, 18)))
xs = np.linspace(1.01, 30, 300000)
thr = xs[np.argmax([dominates(x) for x in xs])]
check("1 Example 8.54: log e_{j+1} >= 10 log e_j for the entries (e14, e15, e16, e18) iff log d >= 10", abs(thr - 10) < 1e-3 and not dominates(9.99),
      f"threshold log d = {thr:.4f}")
check("1 m ~ d is o(L) = o(e_14): log d / (log d)^14 -> 0", all(x / x ** 14 < 1e-9 for x in (10, 20, 50)))

# 2. e_14 - 2(log d)^100 >= d^200, i.e. exp(x^14) - 2x^100 >= exp(200 x); in log space for x >= 1.6
def holds(x):
    a = x ** 14; b = math.log(2) + 100 * math.log(x); c = 200 * x
    # exp(a) - exp(b) >= exp(c)  <=>  a + log(1 - exp(b - a)) >= c  (needs b < a)
    return b < a and a + math.log1p(-math.exp(b - a)) >= c
grid = np.linspace(1.0, 200, 200000)
first = next(x for x in grid if holds(x) and all(holds(y) for y in np.linspace(x, x + 50, 2000)))
check("2 Thm 8.64 example: e_14 - 2(log d)^100 >= d^200 for log d >= x0 (so error per unit mass <= exp(-d^200))",
      all(holds(x) for x in np.linspace(first, 1000, 5000)), f"x0 = log d = {first:.4f}, d >= {math.exp(first):.2f}")
check("2c control: just below x0 it fails", not holds(first - 0.01))

# 3. multiplier share
ok3 = True; ctrl = True
for B in (5, 10, 20):
    for _ in range(200):
        L = B * 0.8; U = B * 1.2; eps = math.exp(-3 * L); v = eps ** 1.5
        sgn = rng.choice([-1, 1])
        num = sgn * eps * math.exp(B) + rng.uniform(-1, 1) * eps
        den = sgn * eps * math.exp(B) + rng.uniform(-1, 1) * (eps * math.exp(-U) + v * math.exp(L))
        ok3 &= abs(num / den - 1) <= 3 * math.exp(-B)
        den2 = -sgn * eps * math.exp(B) + rng.uniform(-1, 1) * (eps * math.exp(-U) + v * math.exp(L))
        ctrl &= abs(num / den2 + 1) <= 3 * math.exp(-B)
check("3 w/v = 1 + O(e^-B) when signs agree and v e^L = o(eps)", ok3)
check("3c control: with opposite signs the ratio is near -1, so the sign agreement is used", ctrl)

# 4. log density gradient and masses
ok4 = True
for m in (1, 2, 3, 5):
    logp = lambda s: -(m + 2) / 2 * math.log(1 + float(np.dot(s, s)))
    for _ in range(200):
        s = rng.normal(size=m) * rng.uniform(0.1, 5); h = 1e-6
        g = np.array([(logp(s + h * e) - logp(s - h * e)) / (2 * h) for e in np.eye(m)])
        ok4 &= np.allclose(g, -(m + 2) * s / (1 + s @ s), atol=1e-5) and np.linalg.norm(g) <= (m + 2) / 2 + 1e-9
okmass = True
for m in (1, 2):
    for _ in range(30):
        shift = math.log(2) / (m + 2) * rng.uniform(0.2, 1.0)
        if m == 1:
            a = rng.uniform(-5, 5); b = a + rng.uniform(0.1, 3)
            dens = lambda x: (1 + x * x) ** (-1.5)
            from scipy.integrate import quad
            m0 = quad(dens, a, b)[0]; m1 = quad(dens, a + shift, b + shift)[0]
        else:
            from scipy.integrate import dblquad
            a, c = rng.uniform(-3, 3, 2); w = rng.uniform(0.2, 2)
            dens = lambda y, x: (1 + x * x + y * y) ** (-2)
            m0 = dblquad(dens, a, a + w, c, c + w)[0]; m1 = dblquad(dens, a + shift, a + w + shift, c, c + w)[0]
        okmass &= 0.5 <= m1 / m0 <= 2 and abs(math.log(m1 / m0)) <= (m + 2) / 2 * shift + 1e-9
check("4 log-density gradient -(m+2)s/(1+|s|^2), norm <= (m+2)/2; small translations change sector masses by < factor 2", ok4 and okmass)
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
