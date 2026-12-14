"""Round 84: independent check of Astra's nodes/T3C-holes-astra.md (71c391b),
the route from the Laurent graph formula to the fixed holes used in AC H4
(AC sections C5-C7), written without Astra's script (there is none for this note).

 1 Moving circle (AC L5218-5246): for every sample xi, with break points inside
   [-M, M], (1/r) int_{-M}^{M} [(xi + rK - (1 - r e) x)_+ - (xi - x)_+] dx
   - int_{-M}^{0} (K + e x) dx = K xi + (e/2) xi^2 + r (K + e xi)^2 / (2 (1 - r e)),
   exactly, atoms included; the remainder is in [0, r (K + M)^2 / (2 (1 - r))].
   Also: the paper's integrand is the same expression, and its "within r(K+M)
   of xi" window holds exactly: the break point moves by r(K + e xi)/(1 - r e),
   and when it lies in [-M, M] this is at most r(K + M) (for e = 1 the collar
   condition xi < M(1 - r) - rK gives exactly that bound).
 2 Tail integral: int_{-M}^{M} E(X - s x)_+ dx = E (X + s M)^2 / (2 s) when
   |X| <= s M (exact rationals, random finite laws with atoms).
 3 Binomial factor: |1 + q e^{i alpha}|^2 / (1 + q)^2 = 1 - 2 q (1 - cos alpha)/(1+q)^2.
 4 Aliases: scaled exponent s j b - a (m lambda + j b) <= a M - (a - s) j b < 0
   for j >= 1 when b > 2M and s < a/2 (and fails for b < M at s near a/2).
 5 Annulus: the harmonic interpolation from 0 to D on r < |z| < R has half
   Dirichlet energy pi D^2 / log(R/r) (numerical integration), and its
   derivative in log r is half the squared log-normal speed times 2 pi.
 6 Limit order for the moving tuple: V (c D s + V mu / s) -> 0 when mu -> 0
   first and then s -> 0; control: s -> 0 first diverges.
 7 Crossing a fixed annulus: (1 - b/(1 + h^{-1/2}))^floor(c/h) decays like
   exp(-b c h^{-1/2}) (its log times sqrt(h) tends to -b c).
"""
import math
import random
from fractions import Fraction as Fr

import numpy as np

random.seed(84)
OK = True


def report(name, ok):
    global OK
    OK = OK and ok
    print(("PASS " if ok else "FAIL ") + name)


def int_pos_linear(c, a, lo, hi):
    """exact int_lo^hi (c - a x)_+ dx for a > 0"""
    root = c / a
    top = min(hi, max(lo, root))
    # integral of c - a x from lo to top
    return c * (top - lo) - a * (top * top - lo * lo) / 2


# ---------- 1 moving circle ----------
ok1 = True
win_ok = True
worst = Fr(0)
for _ in range(4000):
    M = Fr(random.randint(2, 6))
    K = Fr(random.randint(0, 40), 10)
    e = random.choice((-1, 0, 1))
    r = Fr(1, random.randint(20, 400))
    xi = Fr(random.randint(-int(M) * 50 + 1, int(M) * 50 - 1), 50)
    if random.random() < 0.15:
        xi = Fr(0)
    a = 1 - r * e
    b1 = (xi + r * K) / a
    if not (-M < b1 < M and -M < xi < M):
        continue
    lhs = (int_pos_linear(xi + r * K, a, -M, M) - int_pos_linear(xi, Fr(1), -M, M)) / r
    lhs -= K * M - e * M * M / 2  # int_{-M}^0 (K + e x) dx
    mid = ((xi + r * K) ** 2 / a - xi * xi) / (2 * r)
    rhs = K * xi + Fr(e, 2) * xi * xi + r * (K + e * xi) ** 2 / (2 * a)
    rem = r * (K + e * xi) ** 2 / (2 * a)
    ok1 &= lhs == mid == rhs
    ok1 &= 0 <= rem <= r * (K + M) ** 2 / (2 * (1 - r))
    # paper's window: break point minus xi
    gap = abs(b1 - xi)
    win_ok &= gap <= r * (K + M)
    if K + M > 0:
        worst = max(worst, gap / (r * (K + M)))
report("1 exact moving-circle remainder r(K + e xi)^2/(2(1 - r e)), in [0, r(K+M)^2/(2(1-r))], atoms included", ok1)
report("1b the paper's window: break point within r(K+M) of xi whenever it lies in [-M, M] (largest ratio %.4f)" % float(worst), win_ok)

# ---------- 2 tail integral ----------
ok2 = True
for _ in range(500):
    s = Fr(1, random.randint(1, 30))
    M = Fr(random.randint(1, 5))
    n = random.randint(1, 5)
    xs = [Fr(random.randint(-100, 100), 100) * s * M for _ in range(n)]
    ps = [Fr(random.randint(1, 9)) for _ in range(n)]
    tot = sum(ps)
    ps = [p / tot for p in ps]
    lhs = sum(p * int_pos_linear(x, s, -M, M) for p, x in zip(ps, xs))
    rhs = sum(p * (x + s * M) ** 2 for p, x in zip(ps, xs)) / (2 * s)
    ok2 &= lhs == rhs
report("2 int_{-M}^{M} E(X - s x)_+ dx = E(X + sM)^2/(2s) for |X| <= sM (finite laws with atoms)", ok2)

# ---------- 3 binomial factor ----------
ok3 = True
for _ in range(2000):
    q = math.exp(-random.uniform(0, 3))
    al = random.uniform(-math.pi, math.pi)
    lhs = abs(1 + q * complex(math.cos(al), math.sin(al))) ** 2 / (1 + q) ** 2
    rhs = 1 - 2 * q * (1 - math.cos(al)) / (1 + q) ** 2
    ok3 &= abs(lhs - rhs) < 1e-12
report("3 squared relative binomial factor 1 - 2 e^{-s}(1 - cos alpha)/(1 + e^{-s})^2", ok3)

# ---------- 4 aliases ----------
ok4 = True
ctrl = False
for _ in range(3000):
    a = random.uniform(0.1, 5)
    M = random.uniform(0.1, 5)
    s = random.uniform(0, a / 2) * 0.999
    b = 2 * M * random.uniform(1.0001, 3)
    lam = 10 ** -random.uniform(2, 6)
    m = random.uniform(-M, M) / lam
    for j in range(1, 6):
        Lp = math.ceil(b / lam)
        expo = lam * (s * j * Lp - a * (m + j * Lp))
        ok4 &= expo <= a * M - (a - s) * j * b + a * lam * 2 + 1e-9
        ok4 &= a * M - (a - s) * j * b < 0
    # control: b < M with s near a/2
    bb = 0.9 * M
    if a * M - (a - 0.499 * a) * bb > 0:
        ctrl = True
report("4 positive aliases have negative scaled exponent a M - (a - s) j b when b > 2M, s < a/2; control b < M fails: %s" % ctrl, ok4 and ctrl)

# ---------- 5 annulus energy ----------
ok5 = True
for (r, R, D) in [(0.1, 1.0, 1.0), (0.5, 0.9, 2.0), (0.01, 0.3, 0.7)]:
    rho = np.exp(np.linspace(np.log(r), np.log(R), 200001))
    u_rho = D / (rho * np.log(R / r))  # radial derivative
    energy = 0.5 * np.trapezoid(u_rho ** 2 * 2 * np.pi * rho, rho)
    ok5 &= abs(energy - np.pi * D * D / np.log(R / r)) < 1e-6 * energy
    # derivative in log r equals (1/2) * 2 pi * (D/log(R/r))^2
    t = np.log(r)
    f = lambda tt: np.pi * D * D / (np.log(R) - tt)
    der = (f(t + 1e-6) - f(t - 1e-6)) / 2e-6
    ok5 &= abs(der - 0.5 * 2 * np.pi * (D / np.log(R / r)) ** 2) < 1e-5 * der
report("5 annulus half energy pi D^2/log(R/r); its log-radius derivative is half the squared normal times 2 pi", ok5)

# ---------- 6 limit order ----------
V, c, D = 2.0, 1.0, 3.0
err = lambda mu, s: V * (c * D * s + V * mu / s)
good = [err(0.0, s) for s in (1e-1, 1e-3, 1e-6)]
bad = [err(1e-4, s) for s in (1e-2, 1e-6, 1e-10)]
ok6 = good[-1] < 1e-4 and bad[-1] > 1e5
report("6 partition first, then depth: %s; depth first diverges: %s" % (["%.2e" % g for g in good], ["%.2e" % g for g in bad]), ok6)

# ---------- 7 crossing probability ----------
ok7 = True
vals = []
for (b, c) in [(0.5, 0.2), (1.0, 1.0)]:
    for h in (1e-2, 1e-4, 1e-6, 1e-8):
        lp = math.floor(c / h) * math.log(1 - b / (1 + h ** -0.5))
        vals.append(round(lp * math.sqrt(h), 3))
    ok7 &= abs(vals[-1] + b * c) < 0.01
report("7 log(no-hit probability) * sqrt(h) -> -b c: %s" % vals, ok7)

print("ALL PASS" if OK else "SOME FAIL")
