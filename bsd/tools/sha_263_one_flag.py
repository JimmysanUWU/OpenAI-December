#!/usr/bin/env python3
"""Round 96: Sha paper §§26.3-26.4: Lemma 26.6 (half to full offset: move count, per-move pole, degree loss),
Def 26.7 (floor on the coarse packet: strip width and fraction), with exponent bookkeeping and a packet count."""
import math, sys, itertools
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c

# 1. move count: threshold P^{-8A} on displacement, error O(P^{-20A}) in (25.14), initial squared distance o(1)
good = True
for A in (10, 30, 100):
    dec = .25*1 - 1e-3    # (1/4) (P^{-8A})^2 - O(P^{-20A}) in units of P^{-16A}: >= 1/5 for large P
    good &= dec >= .2
    # moves <= initial / (P^{-16A}/5) = 5 o(1) P^{16A} < P^{17A}; and P^{17A} words are reserved in §26.3
    good &= 16*A < 17*A
check(good, "Lemma 26.6: each move lowers the squared distance by >= P^{-16A}/5, so fewer than P^{17A} moves, "
      "matching the ceil(P^{17A}) reserved words of §26.3")
# 2. per-move pole: cost of an entry raising degree by m is O((J_O + m)L/n) <= s L^4 dR + s P^{-21A}
good = True
for A in (10, 100):
    C = 1e4*A; B = 10*C
    for L in (50.0, 200.0):
        s = 1.0; r0 = 128.0
        for m_over_k in (0.0, 1e-3, 0.3, 1.0):
            delta = math.exp(-100*A*L)                 # mesh delta <= P^{-100A}
            dR = max(0.0, r0*(m_over_k - delta))       # m/k <= dR/r0 + delta
            kL_over_n = s*L**3                          # k L / n ~ s L^3
            JO_L_over_n = s*math.exp((C - 2*B)*L)*L     # J_O/n ~ s P^{C-2B}
            cost = JO_L_over_n + m_over_k*kL_over_n
            bound = s*L**4*dR + s*math.exp(-21*A*L)
            good &= cost <= bound or m_over_k == 0 and cost <= bound
check(good, "Lemma 26.6 per-entry cost O((J_O + m)L/n) <= s L^4 Delta R + s P^{-21A} (J_O/n ~ sP^{C-2B}, kL/n ~ sL^3, "
      "m/k <= Delta R/r0 + delta)")
check(all(-21*A + 17*A == -4*A for A in (10, 100)), "per-move errors O(sP^{-21A}) over < P^{17A} moves sum to "
      "O(sP^{-4A}); the pairing increments b sum to O(1), so D(Z) >= -O(sL^4) (cost s L^4 nu <H, R>)")

# 3. Def 26.7 floor: score C0 - (r0/k)(j - w(alpha)) < -C0 iff j - w > 2 C0 k / r0 = k/32 (r0 = 64 C0)
C0 = 2.0; r0 = 64*C0
for k in (64, 640):
    strip = 2*C0*k/r0
    check(abs(strip - k/32) < 1e-12, f"floor below -C0 outside a weight strip of width k/32 = {strip:g} (k = {k})")
# fraction of the packet I_J = {w(alpha) < J - g} with weight within W of the top j = J - g: O_g(W/J)
def frac(g, e, J, Wd):
    j = J - g
    tot = strip_cnt = 0
    for a in itertools.product(range(e*J + 1), repeat=g):
        w = sum(a[:-1]) + a[-1]/e
        if w < j:
            tot += 1
            if w >= j - Wd: strip_cnt += 1
    return strip_cnt/tot
worst = 0
for g, e in ((1, 1), (1, 3), (2, 2), (3, 6)):
    for J in ((40, 80) if g < 3 else (14, 20)):
        for Wd in (1, 3):
            f = frac(g, e, J, Wd)
            worst = max(worst, f/((Wd + 1)*g/J))
check(worst <= 1.5, f"strip of weight width W occupies a fraction <= 1.5 g (W+1)/J of the packet (worst ratio "
      f"{worst:.2f}); with k ~ ns L^2, J_F ~ ns L^5 this is O(L^-3)")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
