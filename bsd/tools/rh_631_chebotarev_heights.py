#!/usr/bin/env python3
"""Round 77: RH §6.31 (moving the comparison levels) with real arithmetic data.

 K1. (6.113) via Chebotarev/Dirichlet: for a prescribed Frobenius in Q(zeta_m) (p = a mod m), the sum of e^{a0} log p over
     primes with a0 + log p in x + I0 is ~ (1/phi(m)) * integral_{x+I0} e^u du  (primes to 2e7);
 K2. (6.114) and the ramp: integral over (x + l* - l, x - l*) of e^u / e^x -> 1 - e^{-l}; (N-1)(1 - e^{-1/N}) = 1 + O(1/N);
 K3. moving a point, on the rank-2 curve y^2 = x^3 + 17 with Q1 = (-2,3), Q2 = (-1,4): for P' = nQ1 and P = Q2,
     the summed congruence depths sum_p j_p log p = (1/2) log den x(P' - P) (good p), and its ratio to the height of P'
     tends to 1 (height pairing); this is the "sum of n_v j log p = h(P' - P_i) + O(1)" step, with the archimedean
     part bounded when x(P' - P) stays bounded.
"""
import math
from fractions import Fraction as Fr
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# K1
NMAX = 2 * 10 ** 7
sieve = bytearray([1]) * (NMAX + 1); sieve[0] = sieve[1] = 0
for i in range(2, int(NMAX ** 0.5) + 1):
    if sieve[i]: sieve[i * i::i] = bytearray(len(range(i * i, NMAX + 1, i)))
primes = [i for i in range(NMAX + 1) if sieve[i]]
good = True; rep = []
for (m, a, phi) in [(4, 1, 2), (5, 2, 4), (12, 7, 4), (7, 1, 6)]:
    a0 = 1.3                         # left endpoint of the original band
    for x in [14.0, 16.0]:
        I0 = (0.0, 0.5)
        lo, hi = math.exp(x + I0[0] - a0), math.exp(x + I0[1] - a0)
        s = sum(math.exp(a0) * math.log(p) for p in primes if lo <= p < hi and p % m == a)
        pred = (math.exp(x + I0[1]) - math.exp(x + I0[0])) / phi
        rep.append(round(s / pred, 4))
        if abs(s / pred - 1) > 0.01: good = False
check("K1: (6.113) Chebotarev weighting, ratio to (1/d) int e^u du: %s" % rep, good)

# K2
good = True
for l in [0.1, 1.0, 3.0]:
    for ls in [1e-3, 1e-5]:
        x = 5.0
        val = (math.exp(x - ls) - math.exp(x + ls - l)) / math.exp(x)
        if abs(val - (1 - math.exp(-l))) > 3 * ls: good = False
check("K2: (6.114) endpoint interval gives 1 - e^{-l} up to O(l*)", good)
good = all(abs((N - 1) * (1 - math.exp(-1 / N)) - 1) <= 2 / N for N in [10, 100, 1000, 10 ** 5])
check("K2: (N-1)(1 - e^{-1/N}) = 1 + O(1/N)", good)

# K3 elliptic curve y^2 = x^3 + 17
A, B = 0, 17
def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and y1 == -y2: return None
    if P == Q: lam = (3 * x1 * x1 + A) / (2 * y1)
    else: lam = (y2 - y1) / (x2 - x1)
    x3 = lam * lam - x1 - x2; y3 = lam * (x1 - x3) - y1
    return (x3, y3)
def neg(P): return None if P is None else (P[0], -P[1])
def hx(P): x = P[0]; return math.log(max(abs(x.numerator), x.denominator))
Q1 = (Fr(-2), Fr(3)); Q2 = (Fr(-1), Fr(4))
assert Q1[1] ** 2 == Q1[0] ** 3 + 17 and Q2[1] ** 2 == Q2[0] ** 3 + 17
def isqrt_exact(n):
    r = math.isqrt(n); return r if r * r == n else None
P = None; rows = []
for n in range(1, 19):
    P = add(P, Q1)
    R = add(P, neg(Q2))
    den = R[0].denominator; d = isqrt_exact(den)
    if d is None: check("K3: denominator of x is a square", False); break
    # remove bad primes 2, 3, 17 from the congruence sum
    dg = d
    for bp in (2, 3, 17):
        while dg % bp == 0: dg //= bp
    depth_sum = math.log(dg)
    rows.append((n, depth_sum, hx(P) / 2, hx(R) / 2, abs(float(R[0]))))
r_last = rows[-1]
check("K3: sum_p j_p log p / h(P') -> 1 at rate O(1/n): n*|ratio-1| < 4 for n = 6..18 (n=6: %.3f, n=12: %.3f, n=18: %.3f)"
      % (rows[5][1] / rows[5][2], rows[11][1] / rows[11][2], r_last[1] / r_last[2]),
      all(abs(rows[k][1] / rows[k][2] - 1) * rows[k][0] < 4 for k in range(5, 18)))
gap = [abs(r[3] - r[1]) for r in rows]
check("K3: (1/2) h(x(P'-P)) minus the summed depths stays bounded (max %.2f over n <= 18, bad primes and |x| included)"
      % max(gap), max(gap) < 0.5 * math.log(17 * 6) + 0.5 * max(math.log(1 + r[4]) for r in rows) + 1)
print("ALL PASS" if ok else "SOME FAIL")
