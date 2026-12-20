"""Round 135: RH Prop 3.154, the transverse-coordinate step: E_a f(Y) = E(w sqrt(log d) G - s)_+ + O(w), uniformly.

(X, Y) = sqrt(U)(G1, G2) with U = 2 sum_j E_j/j^2 and a = log(4d - 1) (so Pr(X < -a) = 1/(4d)). The conditioning
on X < -a is done exactly by weighting each sample of U by Pr(G1 < -a/sqrt U) = Phi(-a/sqrt U).

Checks:
  - f(Y) = max(y1 Y, y2 Y - s) = y1 Y + ((y2 - y1) Y - s)_+, and E_a Y = 0 (G2 independent of the conditioning);
  - under the conditioning, E_a (U - a)^2 = O(a) and E_a |sqrt U - sqrt a| = O(1) (ratios printed for d up to 1e6);
  - the final comparison: |E_a((y2 - y1)Y - s)_+ - E(w sqrt(log d) G - s)_+| / w stays bounded over
    d = 10 ... 1e6, w in {0.1, 1, 5}, s in {-2, 0, 2} (so the error is O(w) with a constant independent of d and s);
  - control: without the conditioning (plain U) the difference grows with d (like sqrt(log d)).
"""
import math
import numpy as np
from math import erf, sqrt
rng = np.random.default_rng(135)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)
def Phi(x): return 0.5*(1 + np.vectorize(erf)(x/math.sqrt(2)))

good = True
for _ in range(200):
    y1, y2, s, Y = rng.normal(size=4)
    good &= abs(max(y1*Y, y2*Y - s) - (y1*Y + max((y2 - y1)*Y - s, 0))) < 1e-12
check(good, "f(Y) = y1 Y + ((y2 - y1)Y - s)_+")

T = 3_000_000; J = 400
Usum = np.zeros(T)
for j in range(1, J + 1): Usum += rng.exponential(size=T)/j**2
U = 2*(Usum + (1/J)*1.0)          # tail sum_{j > J} E_j/j^2 has mean ~ 1/J; replaced by its mean
G2 = rng.normal(size=T); Gn = rng.normal(size=200_000)
def Epos(x): return float(np.mean(np.maximum(x, 0)))
rows = []; good = True; ratios = []; ctrl = []
for d in (10, 1000, 10**6):
    a = math.log(4*d - 1); wt = Phi(-a/np.sqrt(U)); Z = wt.sum()
    pa = Z/T
    m2 = float((wt*(U - a)**2).sum()/Z); m1 = float((wt*np.abs(np.sqrt(U) - math.sqrt(a))).sum()/Z)
    EY = float((wt*np.sqrt(U)*G2).sum()/Z)
    rows.append((d, pa*4*d, m2/a, m1))
    good &= abs(pa*4*d - 1) < 0.1 and m2/a < 5 and m1 < 2 and abs(EY) < 0.05
    Y = np.sqrt(U)*G2
    for w in (0.1, 1.0, 5.0):
        for s in (-2.0, 0.0, 2.0):
            lhs = float((wt*np.maximum(w*Y - s, 0)).sum()/Z)
            rhs = Epos(w*math.sqrt(math.log(d))*Gn - s)
            ratios.append(abs(lhs - rhs)/w)
            if s == 0.0 and w == 1.0: ctrl.append(abs(Epos(w*Y - s) - rhs))
check(good, "conditioning: Pr(X < -a) x 4d, E_a(U - a)^2/a, E_a|sqrt U - sqrt a| = " + "; ".join(f"d={d}: {x:.3f}, {y:.2f}, {z:.3f}" for d, x, y, z in rows))
check(max(ratios) < 2.0 and ctrl[-1] > 3*ctrl[0], f"|E_a(wY - s)_+ - E(w sqrt(log d) G - s)_+|/w <= {max(ratios):.3f} over d = 10..1e6, w, s; control without conditioning: error {ctrl[0]:.3f} -> {ctrl[-1]:.3f}")
print("ALL PASS" if ok_all else "SOME FAIL")
