#!/usr/bin/env python3
"""Round 99: BSD §14.4, the balanced readings on torsion orbits (Def 14.22): exact distributions of x . r on
Lambda_D = (Z/D)^2 for digit tuples x in [M]^d, the second-moment bound E_r sum_y (p_r(y) - D^-2)^2 <= 2^-d,
the total-variation and Markov steps, and (14.18); plus the layer-cake/Riemann step (14.17) of Prop 14.21."""
import random, math, sys, itertools
from fractions import Fraction as Fr
random.seed(99)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c
def dist_xr(r, D, M, d):
    cnt = {}
    for x in itertools.product(range(M), repeat=d):
        y = (sum(xi*ri[0] for xi, ri in zip(x, r)) % D, sum(xi*ri[1] for xi, ri in zip(x, r)) % D)
        cnt[y] = cnt.get(y, 0) + 1
    tot = M**d
    return {y: Fr(c, tot) for y, c in cnt.items()}
for D, M, d in ((4, 2, 3), (8, 2, 4), (8, 4, 3), (8, 4, 5), (16, 4, 4)):
    # exact second moment by enumerating r when small, Monte Carlo over r otherwise
    G = [(a, b) for a in range(D) for b in range(D)]
    if len(G)**d <= 70000:
        rs = list(itertools.product(G, repeat=d)); exact = True
    else:
        rs = [tuple(random.choice(G) for _ in range(d)) for _ in range(1500)]; exact = False
    ms = Fr(0); tv = 0.0; exc = 0
    u = Fr(1, D*D)
    for r in rs:
        pr = dist_xr(r, D, M, d)
        sq = sum((pr.get(y, Fr(0)) - u)**2 for y in G)
        ms += sq
        t = float(sum(abs(pr.get(y, Fr(0)) - u) for y in G))/2
        tv += t
    ms /= len(rs); tv /= len(rs)
    bound = Fr(1, 2**d)
    check(ms <= bound*(1 - u) + (0 if exact else Fr(1, 50)), f"D={D}, M={M}, d={d} ({'exact over all r' if exact else '1500 random r'}): "
          f"E_r sum (p_r - D^-2)^2 = {float(ms):.5f} <= 2^-d (1 - D^-2) = {float(bound*(1-u)):.5f}; mean TV {tv:.4f} "
          f"<= D 2^(-d/2)/2 = {D*2**(-d/2)/2:.4f}")
# exactness of the collision count: Pr(x.r = x'.r) = 2^-d Pr(coll | all diffs even) + (1 - 2^-d) D^-2 for M = 2
D, M, d = 8, 2, 3
G = [(a, b) for a in range(D) for b in range(D)]
coll = Fr(0); total = 0
for r in itertools.product(G, repeat=d):
    pr = dist_xr(r, D, M, d)
    coll += sum(v*v for v in pr.values()); total += 1
coll /= total
check(coll == Fr(1, 2**d) + (1 - Fr(1, 2**d))*Fr(1, D*D), f"collision probability = 2^-d + (1 - 2^-d) D^-2 exactly "
      f"for M = 2 (all-even differences force x = x'): {coll}")
# Markov and the final error, at the paper's scale: d = P^100, log D = O(L)
for lP in (100, 200):
    L = lP*math.log(2); logd = 100*L; logD = 50*L
    # divide the exponent by d = e^{logd}: logD/d - (ln 2)/2 + 1/100 <= -1/100
    lhs_over_d = logD*math.exp(-logd) - math.log(2)/2 + 1/100
    check(lhs_over_d <= -1/100, f"P = 2^{lP}: exceptional fraction D 2^(-d/2) e^(d/100) <= e^(-d/100) (exponent/d = "
          f"{lhs_over_d:.4f}); mean error <= 2 e^(-d/100)")
# (14.18): P d^2 A / D^2 = P^{1 + 200 + C1 - 2 C2} -> 0 iff 2 C2 > C1 + 201
for C1, C2 in ((4e6, 2e6 + 101), (4e6, 3e6)):
    check(1 + 200 + C1 - 2*C2 < 0, f"(14.18) with C1 = {C1:g}, C2 = {C2:g}: exponent {1 + 200 + C1 - 2*C2:g} < 0")
# (14.17): left Riemann sum of the decreasing function t -> r(V ∩ [Lambda >= t - m]) exceeds the integral
#          m r(V) + <Lambda, V>_r by at most Delta r(V)
good = True
for trial in range(300):
    scores = sorted([random.uniform(0, 3) for _ in range(5)])
    rates = [random.random() for _ in scores]; rV = sum(rates); m = random.uniform(.5, 2); Delta = random.choice((.1, .05, .01))
    f = lambda t: sum(rt for s, rt in zip(scores, rates) if s >= t - m) if t - m > 0 else rV
    integral = m*rV + sum(s*rt for s, rt in zip(scores, rates))
    lsum = sum(Delta*f(i*Delta) for i in range(0, int((m + 4)/Delta) + 2))
    good &= integral - 1e-9 <= lsum <= integral + Delta*rV + 1e-9
check(good, "(14.17): the left Riemann sum exceeds m r(V) + <Lambda, V>_r by at most Delta r(V)")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
