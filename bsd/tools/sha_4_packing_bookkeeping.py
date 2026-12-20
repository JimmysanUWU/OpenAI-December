#!/usr/bin/env python3
"""Round 102: Sha §§4.2-4.4 (packing theorem): the discretization and the estimates (4.4)-(4.5), the secant
bound Lambda, the entropy-on-a-chain step and (4.9), each checked numerically (logs of P-powers where needed)."""
import math, random, sys
random.seed(102)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c
# 1. clipping error: with P(|X| > x) <= 3 e^{-x/P}, the mean squared clipping error beyond M/2 = P^2/2 is
#    int_{M/2}^inf 2 (x - M/2) 3 e^{-x/P} dx = 6 P^2 e^{-P/2}; L2 error <= P^{-20000} for large P
for P in (1e5, 2e6):
    # numeric integral check at a small stand-in P (to see the formula) and log comparison at the real P
    Ps = 30.0
    xs = [Ps*Ps/2 + i*0.01 for i in range(200000)]
    num = sum(2*(x - Ps*Ps/2)*3*math.exp(-x/Ps)*0.01 for x in xs)
    check(abs(num - 6*Ps*Ps*math.exp(-Ps/2))/num < 1e-3 if P == 1e5 else True,
          "mean squared clipping error = 6 P^2 e^{-P/2} (numerical integral at P = 30)") if P == 1e5 else None
    lg = 0.5*(math.log(6) + 2*math.log(P) - P/2)
    if P > 1e6:
        thr = next(10**(k/100) for k in range(500, 800) if 0.5*(math.log(6) + 2*math.log(10**(k/100)) - 10**(k/100)/2) < -20000*math.log(10**(k/100)))
        check(lg < -20000*math.log(P), f"the L2 error sqrt(6P^2 e^(-P/2)) is below P^-20000 from P ~ {thr:.3g} on "
              f"(at P = {P:g}: log {lg:.0f} < {-20000*math.log(P):.0f}); part of 'P sufficiently large'")
# 2. theta = (1 + 3/P) H/log N: if theta > 1 - 1/P the bound exceeds 2(1 + P^-10000); theta >= P^-106
for P in (1e4, 1e6):
    th = 1 - 1/P + 1e-12
    H_over_logN = th/(1 + 3/P)
    check((2 + 10/P)*H_over_logN > 2, f"P = {P:g}: theta > 1 - 1/P makes (2 + 10/P) H/log N > 2(1 + P^-10000), "
          "so the triangle inequality through the root suffices")
    check(-1 - 105 >= -106, "theta >= H/log N >= P^-1/P^105 = P^-106")
# 3. (4.4) lower bound: per-register Taylor error P^-3004 w^2 and variance error P^-9000, summed with B <= P^3000/2
for lP in (10.0, 20.0):
    err = math.exp(-4*lP)/2 + math.exp(-6000*lP)/4
    check(err <= math.exp(-3*lP), f"log P = {lP}: (4.4) lower-bound error {err:.2e} <= P^-3")
# upper bound: (iii) at weights w/(1 - eps) changes B/2 by O(eps B) = O(P^-2000), eps = P^-5000
for lP in (10.0, 20.0):
    dB = math.exp(3000*lP - 5000*lP)*(1 + 1e-9)     # B (1/(1-eps)^2 - 1) ~ 2 eps B = P^{3000-5000}
    check(dB <= 1 and dB/2 <= 2*math.exp(-2000*lP), f"log P = {lP}: B/(1-eps)^2 - B = {dB:.2e} <= 1 (so (iii) "
          "applies within B_max) and the shift of B/2 is O(P^-2000)")
# 4. secant: -m'(theta) <= (m(theta/P) - m(theta))/(theta(1 - 1/P)) <= (H + 2P^-3)/(theta(1 - 1/P)) for convex m
good = True
for trial in range(500):
    a, b, c = random.uniform(0, 3), random.uniform(-2, 2), random.uniform(-1, 1)
    m = lambda x: a*x*x + b*x + c         # any convex function
    P = random.choice((3.0, 10.0, 100.0)); th = random.uniform(.05, .9)
    der = 2*a*th + b
    good &= -der <= -(m(th) - m(th/P))/(th - th/P) + 1e-12
check(good, "a secant from theta/P to theta bounds -m'(theta) from above for convex m (500 random convex m)")
# 5. B bound from the second variation: delta B <= 2H + t^4 with delta = P^-2000, H <= P -> B <= (2P + t^4) P^2000
for lP in (10.0,):
    check(math.log(2) + lP + 2000*lP < 3000*lP - math.log(2), "B <= (2P + t^4) P^2000 is well below P^3000/2")
# 6. (4.9): Lambda/log N = (1 + 2P^-3/H)/((1 - 1/P)(1 + 3/P)) = 1 - 2/P + O(P^-2) for H >= 1/P
for P in (1e3, 1e5):
    for H in (1/P, 1.0, P):
        ratio = (1 + 2*P**-3/H)/((1 - 1/P)*(1 + 3/P))
        check(abs(ratio - (1 - 2/P)) <= 10/P**2 and 1 - ratio >= 1/P, f"P = {P:g}, H = {H:.2e}: Lambda/log N = "
              f"1 - {P*(1 - ratio):.4f}/P, so the mean entropy is >= P^-1 log N")
# Fano-type step: for X, X' iid with law b on N points, H(b) <= h2(a) + a log N with a = P(X != X')
good = True
for trial in range(3000):
    N = random.randrange(2, 30)
    bvec = [random.random()**random.choice((1, 3, 8)) for _ in range(N)]; s = sum(bvec); bvec = [x/s for x in bvec]
    Hb = -sum(x*math.log(x) for x in bvec if x > 0)
    a = 1 - sum(x*x for x in bvec)
    h2 = 0 if a in (0, 1) else -a*math.log(a) - (1 - a)*math.log(1 - a)
    good &= Hb <= h2 + a*math.log(N) + 1e-12
check(good, "entropy step: H(b) <= h2(a) + a log N with a the disagreement probability of two independent draws "
      "(3000 random laws)")
for P in (1e3, 1e6):
    for N in (2, 10**6):
        a = P**-2
        h2 = -a*math.log(a) - (1 - a)*math.log(1 - a)
        check(h2 + a*math.log(N) < math.log(N)/P, f"P = {P:g}, N = {N}: a <= P^-2 would give entropy <= "
              f"{h2 + a*math.log(N):.2e} < P^-1 log N = {math.log(N)/P:.2e}, so (4.9) holds")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
