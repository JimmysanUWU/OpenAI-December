#!/usr/bin/env python3
"""Round 28: arithmetic side conditions in Monodromy prop:P34mean.

1. Subbands. The band [-R, R] is in units where log2 k bits have length one
   (AC 'Detection on a finite band', r = ln k). Splitting it into
   n_J > 2R/eps nearly equal subbands must give at most
   m = floor(eps log2 k) digits per subband for all large k.
2. Height margin. (M1) 1 + h + log k <= delta k^alpha with S = k^beta,
   beta > beta_- > (1+alpha)/2 > alpha, gives (H1) 1 + log k + h + A = o(delta S)
   when A = O(1 + h + log k) (arcs of bounded degree with height O(1+h)).
   Check the ratio (delta k^alpha)/(delta k^beta) -> 0 numerically.
3. Packet masses. Marking orbit <= 2^(m r0^2) with m = floor(eps log2 k)
   gives mass >= 2^(-m r0^2)/[E:Q] >= k^(-eps r0^2)/[E:Q], so
   height/mass <= k^(alpha0 + eps r0^2) up to constants, < k^alpha when
   eps r0^2 < alpha - alpha0.
"""
import math
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

# 1  (rounding costs at most 2 digits, so it holds once (eps - 2R/n_J) log2 k >= 2;
#     check that every k past that point is good, and record the last bad k)
all1 = True; lastbad = {}
for R in [1, 2, 5, 10]:
    for eps in [0.5, 0.1, 0.01]:
        nJ = math.floor(2*R/eps) + 2
        gap = eps - 2*R/nJ
        e_star = math.ceil(2/gap)
        lb = None
        for e in range(4, max(400, 4*e_star)):
            per = math.ceil(2*R*e/nJ)      # e = log2 k
            m = math.floor(eps*e)
            if per > m:
                lb = e
                if e >= e_star: all1 = False
        lastbad[(R, eps)] = lb
check("1  fixed number n_J > 2R/eps of subbands gives <= m digits each, for all large k", all1)
print("   last log2 k that fails (all later k pass):", lastbad)

# 2
all2 = True
for alpha in [0.1, 0.5, 0.9]:
    bm = max(0.7, (1+alpha)/2)
    beta = (bm + 1)/2
    ratios = [ (2**(e*alpha))/(2**(e*beta)) for e in (100, 200, 400)]
    if not (ratios[0] > ratios[1] > ratios[2] and ratios[2] < 1e-9): all2 = False
check("2  (M1) with beta > alpha gives (H1): delta k^alpha = o(delta S)", all2)

# 3
all3 = True
for alpha0 in [0.0, 0.3]:
    for alpha in [alpha0 + 0.1, alpha0 + 0.5]:
        for r0 in [1, 2, 4]:
            eps = 0.9*(alpha - alpha0)/r0**2
            for e in [50, 100, 1000]:
                m = math.floor(eps*e)
                log_mass = -m*r0**2               # log2 of 2^(-m r0^2)
                log_ratio = alpha0*e - log_mass   # log2(height-ish k^alpha0 / mass)
                if not log_ratio <= (alpha0 + eps*r0**2)*e + 1e-9: all3 = False
                if not (alpha0 + eps*r0**2) < alpha: all3 = False
check("3  marking depth keeps height/mass below k^alpha", all3)
print("ALL PASS" if ok else "SOME FAIL")
