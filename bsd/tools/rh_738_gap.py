"""Round 136: RH Example 7.3 and the probabilistic steps of Lemma 7.38 (from a permutation to a gap).

Checks:
  - Example 7.3: (1/eps)[(kappa/eps + s)(eps + eps^2 r/kappa) - kappa]_+ = (s + r + eps s r/kappa)_+ -> (s + r)_+;
    the one-pair relative volume h(t) = (1 - kappa/t)_+ has deficit t(1 - h(t)) nondecreasing with sup D* = kappa;
  - c(x, y) = R0^{-1/2} sum_i eps_i x_i y_{pi(i)}: E||c||^2 = 1 for Gaussian inputs, and for a bit vector v,
    E||c(x, v)||^2 = the fraction of ones (independence of the x_i);
  - binary expansion of the positive and negative parts of y: c(x, y) = sum_h 2^h (c(x, v_h^+) - c(x, v_h^-)) exactly,
    and sum_h 2^h sqrt(P(bit h of |G| is one)) is finite (geometric for h < 0, Gaussian tail for h > 0);
  - the average of n independent charges has mean squared norm 1/n.
"""
import math
import numpy as np
from math import erf
rng = np.random.default_rng(136)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

good = True
for _ in range(300):
    kap, s, r = rng.uniform(.1, 3), rng.normal(), rng.normal()
    for eps in (1e-1, 1e-3, 1e-6):
        lhs = max((kap/eps + s)*(eps + eps*eps*r/kap) - kap, 0)/eps
        good &= abs(lhs - max(s + r + eps*s*r/kap, 0)) < 1e-6*(1 + abs(lhs))
    good &= abs(max(s + r + 1e-9*s*r/kap, 0) - max(s + r, 0)) < 1e-8
kap = 0.7; ts = np.linspace(0.01, 50, 5000); h = np.maximum(1 - kap/ts, 0); dfc = ts*(1 - h)
good &= np.all(np.diff(dfc) >= -1e-12) and abs(dfc.max() - kap) < 1e-12
check(good, "Example 7.3: the limiting rank depends only on s + r; h(t) = (1 - kappa/t)_+ has D* = kappa")

R0 = 64; T = 200000
good = True
x = rng.normal(size=(T, R0)); y = rng.normal(size=(T, R0)); pi = rng.permutation(R0); epsv = rng.choice([-1, 1], R0)
def c(xx, yy): return (epsv*xx*yy[:, pi]).sum(1)/math.sqrt(R0)
good &= abs(np.mean(c(x, y)**2) - 1) < 0.02
for pb in (0.1, 0.5, 0.9):
    v = (rng.random((T, R0)) < pb).astype(float)
    good &= abs(np.mean(c(x, v)**2) - pb) < 0.01
check(good, "E||c(x, y)||^2 = 1 for Gaussian inputs; E||c(x, v)||^2 = P(bit = 1) for bit vectors")

good = True
ys = rng.normal(size=(2000, R0)); xs = rng.normal(size=(2000, R0))
pos, neg = np.maximum(ys, 0), np.maximum(-ys, 0)
recon = np.zeros(2000)
for hh in range(-40, 8):
    bp = np.floor(pos/2.0**hh) % 2; bn = np.floor(neg/2.0**hh) % 2
    recon += 2.0**hh*(c(xs, bp) - c(xs, bn))
good &= np.max(np.abs(recon - c(xs, ys))) < 1e-9
def Pbit(hh, n=200001):
    g = np.abs(rng.normal(size=n)); return np.mean(np.floor(g/2.0**hh) % 2)
S = sum(2.0**hh*math.sqrt(Pbit(hh)) for hh in range(-30, 7))
good &= S < 10
check(good, f"binary expansion reconstructs c(x, y) exactly; sum_h 2^h sqrt(P_h) = {S:.3f} (finite)")

good = True
for n in (1, 4, 16):
    zs = [c(rng.normal(size=(20000, R0)), rng.normal(size=(20000, R0))) for _ in range(n)]
    avg = sum(zs)/n; good &= abs(np.mean(avg**2) - 1/n) < 0.03/n + 0.005
check(good, "the average of n independent charges has mean squared norm 1/n")
print("ALL PASS" if ok_all else "SOME FAIL")
