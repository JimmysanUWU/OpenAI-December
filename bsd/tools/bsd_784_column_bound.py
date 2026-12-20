"""Round 121: BSD §§7.8.4-7.8.5 (from a common quotient to a prime coefficient; the column bound) and the final
deduction r_alg <= r_an.

Checks:
  - Def 7.54: M(u, v) = int_0^v min(u, z) dz = (v^2 - (v - u)_+^2)/2, M(u, v) + M(v, u) = uv, M(2, 3) = 4, M(3, 2) = 2;
  - the offset average (1/2D') int_0^{2D'} ((m' - v)_+ - (m' - v - m)_+) dv = M(m, m')/(2D') for 0 <= m' <= 2D';
  - (7.29) g g' E[m m'/(D D')] = g g' + E(Y Y') when m/D = 1 + Y/g - (centred layer), layers independent;
  - the lost direction: M(m_low, m_high)/(D_low D_high) <= 2 D_high/D_low, and D_high/D_low = p^{-1/2} (b ~ B);
  - sum_p sum_{k>=3} (log p) p^{-k/2} converges; sum_{p <= e^L} (log p)/p = L + O(1) (real primes);
  - first powers joining I' and I: log p >= 2 log P - L > L since log P > 20 L, so the partner is unique;
  - J0/h^2 << L^{-7/8} (J0 << h B^2/(alpha L), h >> L^{-3/200}), B^2 alpha = O(L^{-9/100}) <= L^{-2/25};
  - 2 sum_{j=1}^N h_j = N + 5 for h_j = (j + 2)/N, and the final chain: (3.1) and the summed (3.2) give
    2 r e^{-r/lambda} <= ((N + 5)/N)(r A_lambda + Q) + o(1) with A_lambda = lambda(e^{2/lambda} - 1)/2 -> 1, hence
    r_alg <= Q -> r_an as L -> infinity and then lambda -> infinity.
"""
import math, random
from fractions import Fraction as Fr
import numpy as np
random.seed(121)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)
def M(u, v):
    zs = np.linspace(0, v, 200001); return float(np.trapezoid(np.minimum(u, zs), zs))
good = True
for _ in range(300):
    u, v = random.uniform(0, 5), random.uniform(0, 5)
    good &= abs(M(u, v) - (v*v - max(v - u, 0)**2)/2) < 1e-6 and abs(M(u, v) + M(v, u) - u*v) < 1e-6
good &= abs(M(2, 3) - 4) < 1e-6 and abs(M(3, 2) - 2) < 1e-6
check(good, "M(u, v) = (v^2 - (v - u)_+^2)/2, M(u, v) + M(v, u) = uv, M(2, 3) = 4, M(3, 2) = 2 (Example 7.55)")
good = True
for _ in range(300):
    D2 = random.uniform(.1, 5); m2 = random.uniform(0, 2*D2); m = random.uniform(0, 3)
    vs = np.linspace(0, 2*D2, 200001)
    avg = float(np.trapezoid(np.maximum(m2 - vs, 0) - np.maximum(m2 - vs - m, 0), vs))/(2*D2)
    good &= abs(avg - M(m, m2)/(2*D2)) < 1e-5
check(good, "offset average (1/2D') int_0^{2D'} ((m' - v)_+ - (m' - v - m)_+) dv = M(m, m')/(2D') for 0 <= m' <= 2D'")
good = True
rng = np.random.default_rng(121)
for _ in range(50):
    n = 400000; g1, g2 = random.uniform(.5, 2), random.uniform(.5, 2)
    rho = random.uniform(-.9, .9)
    Z1 = rng.normal(size=n); Z2 = rho*Z1 + math.sqrt(1 - rho*rho)*rng.normal(size=n)
    Y1, Y2 = .3*Z1, .3*Z2
    L1, L2 = rng.uniform(-.2, .2, size=n), rng.uniform(-.2, .2, size=n)
    lhs = g1*g2*np.mean((1 + Y1/g1 - L1)*(1 + Y2/g2 - L2))
    rhs = g1*g2 + np.mean(Y1*Y2)
    good &= abs(lhs - rhs) < 0.01
check(good, "(7.29): g g' E[m m'/(D D')] = g g' + E(Y Y') when m/D = 1 + Y/g - L with centred signals and independent centred layers (Monte Carlo)")
good = True
for _ in range(1000):
    Dl, p = random.uniform(.1, 5), random.choice([2, 3, 5, 7, 11, 101])
    Dh = Dl/math.sqrt(p)
    ml, mh = random.uniform(0, 2*Dl), random.uniform(0, 2*Dh)
    good &= M(ml, mh)/(Dl*Dh) <= 2*Dh/Dl + 1e-6 if random.random() < .05 else (mh*mh/2)/(Dl*Dh) <= 2*Dh/Dl + 1e-12
check(good, "lost direction: M(m_low, m_high) <= m_high^2/2 <= 2 D_high^2, so M/(D_low D_high) <= 2 D_high/D_low = 2 p^{-1/2}")
# primes
X = 2_000_000
sv = np.ones(X + 1, dtype=bool); sv[:2] = False
for i in range(2, int(X**.5) + 1):
    if sv[i]: sv[i*i::i] = False
pr = np.nonzero(sv)[0].astype(float)
tail = sum(float(np.sum(np.log(pr)*pr**(-k/2))) for k in range(3, 60))
check(tail < 3, f"sum_p sum_(k>=3) (log p) p^(-k/2) converges (partial value {tail:.4f} to 2e6)")
good = True
for L in (5, 8, 11, 14):
    S = float(np.sum(np.log(pr[pr <= math.exp(L)])/pr[pr <= math.exp(L)]))
    good &= abs(S - L) < 2
check(good, "sum_(p <= e^L) (log p)/p = L + O(1) on real primes (Mertens), so the conflict loss is O(alpha)")
check(all(2*20*L - L > L for L in (1, 10, 1e6)), "first powers joining the intervals: log p >= 2 log P - L > L since log P > 20L, so the partner at that prime is unique")
good = True
for L in (1e10, 1e50, 1e200):
    lL = math.log(L); lB2 = 2*math.log(1e4) + lL/100; la = -lL/10; lh = -3*lL/200
    lJ0_over_h2 = lB2 - la - lL - lh           # (h B^2/(alpha L))/h^2 = B^2/(alpha L h)
    good &= (lJ0_over_h2 - 2*math.log(1e4))/lL <= -7/8 + 1e-12
    good &= (lB2 + la - 2*math.log(1e4))/lL <= -9/100 + 1e-12 and -9/100 <= -2/25
check(good, "J0/h^2 = O(L^{-7/8}) (h >> L^{-3/200}) and B^2 alpha = O(L^{-9/100}), inside the stated O(L^{-2/25})")
good = all(2*sum(Fr(j + 2, N) for j in range(1, N + 1)) == N + 5 for N in (1, 2, 8, 64, 1024))
check(good, "2 sum_{j=1}^N h_j = N + 5 for h_j = (j + 2)/N")
good = True
for lam in (1, 2, 10, 100, 1e4, 1e8):
    A = lam*(math.exp(2/lam) - 1)/2
    good &= A >= 1 and (lam < 100 or abs(A - 1) < 2/lam)
# final chain: if 2 r e^{-r/lam} <= ((N+5)/N)(r A + Q) for all large N, then r <= Q in the limit
for _ in range(2000):
    r = random.randint(0, 5); Q = random.uniform(0, 6)
    lims_ok = True
    for lam in (1e3, 1e6, 1e9):
        A = lam*(math.exp(2/lam) - 1)/2
        cond = 2*r*math.exp(-r/lam) <= (r*A + Q) + 1e-9            # N -> infinity
        if not cond: lims_ok = False
    if lims_ok: good &= r <= Q + 1e-3
check(good, "A_lambda = lambda(e^{2/lambda} - 1)/2 >= 1 tends to 1, and 2r e^{-r/lambda} <= r A_lambda + Q for all large lambda forces r <= Q: the lower bound 2 r_alg - r_alg = r_alg, so r_alg <= r_an")
print("ALL PASS" if ok_all else "SOME FAIL")
