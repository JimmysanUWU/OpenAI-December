#!/usr/bin/env python3
"""Round 100: BSD Prop 14.23 (a common comparison for all the shifts): the box and width choices, the age
bins, the score gains and the rank and pairing bookkeeping, at the paper's parameters (14.4)."""
import math, sys
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c
# 1. width comparison: v0 in [10cdA, 20cdA], 5 d v0 <= Delta0 <= 10 d v0, A' = A(1 + 1/(4d))
good = True; worst_factor = 0
for d in (1, 2, 10, 10**3, 10**6):
    for c in (1e-3, 1.0, 1e3):
        A = 1e5
        for v0 in (10*c*d*A, 20*c*d*A):
            Ap = A*(1 + 1/(4*d))
            good &= 1/v0 < (1/A - 1/Ap)/c
            for D0 in (5*d*v0, 10*d*v0):
                good &= v0/D0 <= .3/d and Ap/A - 1 <= .3/d
                a0 = v0 + D0
                good &= (1 + c*Ap/a0)**d <= math.e**(1/40)
                for j in (2, 7, 1000):
                    a = v0 + j*D0
                    # (13.4) factor prod_i n_i (g_i + h'_i)(c_i + delta_i)/(a_i c_i), all d coordinates alike
                    fac = (j*(v0 + D0)*Ap/(a*A))**d
                    worst_factor = max(worst_factor, fac)
check(good and worst_factor <= 2, f"box choice: 1/v0 < (1/A - 1/A')/c, v0/Delta0 and A'/A - 1 <= 0.3/d, the (13.4) "
      f"factor prod n_i(g_i + h'_i)(c_i + delta_i)/(a_i c_i) <= {worst_factor:.3f} <= 2, and (1 + cA'/a0)^d <= e^(1/40) = O(1)")
check(math.exp(.2)/2 < 1, f"translation error (c/2) e^(b*)/c = e^(b*)/2 = {math.exp(.2)/2:.3f} < 1 for b* <= 0.2")
# 2. the log factor: (1/(P b*) + s0) log2(d(a0/c + A')/s0) = o(1) with d = P^100, A = P^C1, a0/c = O(d^2 A)
for lP in (200, 1000):
    P = 2.0**lP; L = math.log(P); C1 = 4e6
    s0 = P**-0.5
    log2term = (math.log(1) + 100*L + 2*100*L + C1*L + .5*L)/math.log(2)
    val = (1/(P*.2) + s0)*log2term
    check(val < 1e-10, f"P = 2^{lP}: (1/(P b*) + s0) log2(...) = {val:.2e} -> 0")
# 3. age bins and score gains: tau = 2h/(c n') with h = c/P: n' tau = 2/P = o(s0); gain c P s0/4 >= c T L^5
for lP in (200, 1000):
    P = 2.0**lP; L = math.log(P); T = P**0.3
    check(2/P < 1e-6*P**-0.5 and P*P**-0.5/4 >= T*L**5, f"P = 2^{lP}: n' tau = 2/P = o(s0), and c P s0/4 >= c T L^5 "
          f"({P**0.5/4:.2e} vs {T*L**5:.2e})")
    if lP == 1000:
        thr = next(k for k in range(10, 2000) if 0.1*k*math.log(2) >= 5*math.log(k*math.log(2)))
        check(P**-0.1 <= L**-5, f"(14.21) P^(-1/10) <= L^-5 holds from P = 2^{thr} on (here P = 2^{lP}: "
              f"{P**-0.1:.2e} <= {L**-5:.2e}); one more 'for large P'")
# 4. (14.23): (W'/W0)^d <= 1 + 3 eta with W' < W0 + 2cA, eta = dAc/W0 small
good = True
for eta in (1e-2, 1e-4, 1e-8):
    for d in (10, 10**4):
        good &= (1 + 2*eta/d)**d <= 1 + 3*eta
check(good, "(14.23): (W'/W0)^d <= (1 + 2 eta/d)^d <= 1 + 3 eta for small eta; three-bin shift adds <= 3/n' <= 3 eta")
# 5. eta H <= c: eta max|z0|/c <= P d^2 A / D^2 (the score z0 is at most P d W0/D^2 in size)
for C1, C2 in ((4e6, 2.0001e6 + 100), (4e6, 3e6)):
    lP = 300; L = lP*math.log(2)
    expo = 1 + 200 + C1 - 2*C2       # log_P of P d^2 A / D^2
    check(expo < 0, f"eta max|z0|/c <= P d^2 A/D^2 = P^{expo:g} = o(1) (C1 = {C1:g}, C2 = {C2:g})")
# 6. (14.24) bookkeeping: B1 = 2cT >= cT + h log p (h = c/P, P ~ log p); Delta/m <= 1/(b* P); r(V) <= 2m/c
for lP in (200, 1000):
    P = 2.0**lP; T = P**0.3; logp = 3*P           # P comparable to log p up to absolute constants
    c = 1.0; h = c/P
    check(2*c*T >= c*T + h*logp and 1/(.2*P) < 1e-9 and math.exp(.2) <= 2,
          f"P = 2^{lP}: B1 = 2cT >= cT + h log p; Delta/m = c_min/(b* c P) -> 0; rate <= e^(b*)/c |V| <= 2m/c")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
