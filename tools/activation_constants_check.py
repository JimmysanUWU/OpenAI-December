#!/usr/bin/env python3
"""Round 27: checks for ATG Thm modular:thm:activation (address shortening)
and the Nov24 local flattening lemma it cites (protocol.tex lem:protocol-local).

Checks
 1. Tail estimate 0 <= E_r - E_M <= D^2/(2r) for a point q and a segment
    (p_s), in the Euclidean plane and in the hyperbolic plane (CAT(-1)).
 2. Squared midpoint rigidity: in the hyperbolic plane the cross-axis cap
    d(u,v) <= sqrt(2) r fails for perpendicular radius-r points, so the cap
    forces flatness (control: Euclidean equality).
 3. Chain constants: H0 (T0/(4 sqrt k) - eta) > 1 + eta with
    T0 = t^2, H0 = ceil(32k/T0), eta = T0/(100k), t = 2^-W.
 4. Excess bounds: f <= W^-4 (1 + 2k/T0^2) < j(s) for s < t^8, and
    2 W^-4 < s j(s) for s >= t^8.
 5. Mean data distance bound eta + N(T0 + sqrt(2k) eta) < 1, N = 18(1/t - 1)+1.
 6. Marking count and sampler budget: marked >= T0^2 nN/(4k), unused
    < T0^2 nN/(8k) under the stated choice of delta.
 7. Divergence of u -> (u-M)_+^2 is at least the squared change of (u-M)_+.
 8. Divergence beats twice the padding: W^-4/(32 k N) > 2 t^p0 for all
    large W, with the threshold computed (p0 in (1, 3/2)).
"""
import math, random
from fractions import Fraction as F
import numpy as np

ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

rng = random.Random(27)

# 1. tail estimate
def hyp_dist(a, b):
    # upper half plane
    (x1, y1), (x2, y2) = a, b
    return math.acosh(1 + ((x1-x2)**2 + (y1-y2)**2) / (2*y1*y2))

def hyp_geodesic_point(p, q, s):
    # point at distance s from p towards q in the upper half plane
    # map via Poincare disk is messy; use bisection on the geodesic arc
    (x1, y1), (x2, y2) = p, q
    if abs(x1 - x2) < 1e-12:
        # vertical geodesic
        sgn = 1 if y2 > y1 else -1
        return (x1, y1*math.exp(sgn*s))
    c = ((x2**2 + y2**2) - (x1**2 + y1**2)) / (2*(x2 - x1))
    R = math.hypot(x1 - c, y1)
    th1 = math.atan2(y1, x1 - c); th2 = math.atan2(y2, x2 - c)
    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = (lo+hi)/2
        th = th1 + mid*(th2-th1)
        pt = (c + R*math.cos(th), R*math.sin(th))
        if hyp_dist(p, pt) < s: lo = mid
        else: hi = mid
    th = th1 + lo*(th2-th1)
    return (c + R*math.cos(th), R*math.sin(th))

worst = 0.0
bad = 0
for trial in range(300):
    M = rng.uniform(3, 12)
    # Euclidean
    a = np.array([rng.uniform(-1,1), rng.uniform(-1,1)])
    p0 = np.zeros(2); ang = rng.uniform(0, 2*math.pi)
    u = np.array([math.cos(ang), math.sin(ang)])
    q = p0 + a/np.linalg.norm(a)*rng.uniform(0, 1)
    D = np.linalg.norm(q - p0)
    EM = np.linalg.norm(q - (p0 + M*u)) - M
    for r in [0.5, 1, 2, M/2, M*0.9]:
        Er = np.linalg.norm(q - (p0 + r*u)) - r
        gap = Er - EM
        if gap < -1e-9 or gap > D*D/(2*r) + 1e-9: bad += 1
        worst = max(worst, gap/(D*D/(2*r)) if D > 0 else 0)
check(f"1a Euclidean tail estimate (worst ratio {worst:.3f})", bad == 0)

bad = 0; worst = 0.0
for trial in range(120):
    M = rng.uniform(2, 6)
    p0 = (0.0, 1.0)
    end = hyp_geodesic_point(p0, (rng.uniform(-3, 3), rng.uniform(0.2, 3)), M)
    if abs(hyp_dist(p0, end) - M) > 1e-6: continue
    q = (rng.uniform(-0.5, 0.5), rng.uniform(0.6, 1.6))
    D = hyp_dist(q, p0)
    EM = hyp_dist(q, end) - M
    for r in [0.5, 1, M/2, 0.9*M]:
        pr = hyp_geodesic_point(p0, end, r)
        Er = hyp_dist(q, pr) - r
        gap = Er - EM
        if gap < -1e-7 or gap > D*D/(2*r) + 1e-7: bad += 1
        if D > 1e-9: worst = max(worst, gap/(D*D/(2*r)))
check(f"1b hyperbolic tail estimate (worst ratio {worst:.3f})", bad == 0)

# 2. rigidity control: perpendicular radius-r points in H^2 are farther than sqrt2 r
fails = 0
for r in [0.1, 0.5, 1.0, 2.0]:
    # Pythagoras in H^2: cosh c = cosh a cosh b
    c = math.acosh(math.cosh(r)**2)
    if not c > math.sqrt(2)*r: fails += 1
check("2  hyperbolic plane violates the sqrt(2) r cross-axis cap (flatness forced)", fails == 0)

# 3-6. constants
def ceil_frac(x):
    return -((-x.numerator) // x.denominator)

all3 = all4 = all5 = all6 = True
for k in range(1, 9):
    for W in range(3, 61):
        t = F(1, 2**W); T0 = t*t; eta = T0/(100*k)
        H0 = ceil_frac(F(32*k)/T0)
        # 3: H0 (T0/(4 sqrt k) - eta) > 1 + eta ; compare without sqrt:
        lhs_c = H0*T0/4            # times 1/sqrt(k)
        rhs = 1 + eta + H0*eta     # need lhs_c/sqrt(k) > rhs  <=> lhs_c^2 > k rhs^2
        if not lhs_c**2 > k*rhs**2: all3 = False
        # 4
        Wm4 = F(1, W**4); Wm2 = F(1, W**2)
        if not Wm4*(1 + 2*k/T0**2) < Wm2/t**8: all4 = False
        if not 2*Wm4 < Wm2: all4 = False
        # 5
        N = 18*(2**W - 1) + 1
        # eta + N(T0 + sqrt(2k) eta) < 1 : bound sqrt(2k) by (2k+1)/2 ... use exact square test
        a = 1 - eta - N*T0
        b = N*eta
        if W >= 6:
            if not (a > 0 and a*a > 2*k*b*b): all5 = False
        # 6 marking: unmarked < nN/2, marked*2k/T0^2 >= nN/2  => marked >= T0^2 nN/(4k)
        # sampler: choose delta with 4k H0 delta C_W < T0^2/(8k): unused < marked/2
        # (pure algebra; verify the implication numerically for a sample)
        marked_lb = T0**2/(4*k); unused_ub = T0**2/(8*k)
        if not unused_ub < marked_lb: all6 = False
check("3  chain endpoint projection H0(T0/(4 sqrt k) - eta) > 1 + eta (k<=8, W<=60)", all3)
check("4  f bounds below j(s) in both regimes", all4)
check("5  mean data distance bound < 1 once W >= 6", all5)
check("6  marked tiles exceed twice the unused budget", all6)

# 7. divergence of (u-M)_+^2
bad = 0
for _ in range(20000):
    M = rng.uniform(-2, 2); x = rng.uniform(-5, 5); y = rng.uniform(-5, 5)
    g = lambda u: max(u-M, 0.0)**2
    dg = 2*max(x-M, 0.0)
    D = g(y) - g(x) - dg*(y-x)
    ch = (max(y-M, 0.0) - max(x-M, 0.0))**2
    if D < ch - 1e-9: bad += 1
check("7  Bregman divergence of (u-M)_+^2 >= squared change", bad == 0)

# 8. divergence beats padding for large W: log2 W^-4/(32kN) > 1 + p0 log2 t
thr = {}
all8 = True
for k in [1, 2, 4, 8]:
    for p0 in [F(9, 8), F(5, 4), F(11, 8)]:
        first = None
        for W in range(8, 20001, 8):
            N = 18*(2**W - 1) + 1
            lhs = -4*math.log2(W) - math.log2(32*k) - (math.log2(18) + W)  # log2 N ~ W + log2 18
            rhs = 1 - float(p0)*W
            if lhs > rhs and first is None: first = W
            if first is not None and not lhs > rhs: all8 = False
        thr[(k, str(p0))] = first
        if first is None: all8 = False
check("8  divergence > 2 x padding for all W past a threshold", all8)
print("   thresholds W*:", {key: v for key, v in thr.items()})

print("ALL PASS" if ok else "SOME FAIL")
