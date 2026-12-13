# Scale inequalities used by the one-target assembly of the Lean EffectiveABC route
# (Fold/, Price/, Assembly.lean), reduced by hand to comparisons of logarithms or
# log-logarithms and checked here with exact integers at the smallest admissible
# parameters. Each check is monotone: increasing s (with k, X following their lower
# bounds) only increases the margin, because every left side grows strictly slower
# than its right side. Params (Params.lean): s >= 10^10, log k >= s^300,
# log X >= k^10000, H = X^1000, H^3 <= q <= H^4, T = k^6 q / s^3; Scale sigma:
# S = s, n = k^6, B = s^200, mstar = ceil exp(100 n B), N = ceil exp(1000 n B),
# zeta = 1/s, lam = s^-5, kappa = s^11, cmask = s^20.
from fractions import Fraction as F
import math
fails = []
def check(name, ok):
    print(("ok   " if ok else "FAIL ") + name)
    if not ok: fails.append(name)

for s in (10**10, 10**12):
    Ls = math.ceil(math.log(s))    # ceil(log s), integer so big-int sums stay exact
    Lk = s**300                     # log k, exact integer lower bound
    # log X >= k^10000, so log log X >= 10000 * log k
    LLX = 10000 * Lk
    print(f"-- s = 10^{round(math.log10(s))}")
    # 1. height_gap: 1 + 64 s mstar <= X^5.  log LHS <= log(65 s) + 100 n B + 1,
    #    n = k^6, so log log LHS <= log(100 s^200 + ...) + 6 log k (+ tiny);
    #    log log RHS = log 5 + log log X.  Compare leading terms.
    check("height_gap: 6 log k + 200 log s + 6 < log log X",
          6*Lk + 200*Ls + 6 < LLX)
    # 2. network, target leg: q * far * exp(hub) <= (1/6) * zeta*T*H/(8n) = q H / (48 s^4),
    #    far <= 20 H / k, hub <= 2 s^214:  need k >= 960 s^4 exp(2 s^214)
    check("target leg: log k >= log 960 + 4 log s + 2 s^214",
          Lk >= 7 + 4*Ls + 2*s**214)
    # 3. network, replacement leg: q X^610 <= q X^995 / (48 s^4)  <=>  X^385 >= 48 s^4
    check("replacement leg: 385 log X >= log 48 + 4 log s (log X >= k^10000 >= e^(10^4 s^300))",
          LLX > 4 + 4*Ls)
    # 4. via transport: q * hub * exp(start) <= q X^995/(8 s^4) for the cheapest label
    check("via: log X dominates 512 s^196 + 214 log s + 4 log s + log 16",
          7 + 196*Ls + 1 < LLX)
    # 5. leakage of hub step: 2 exp(-hub/(64 s)) <= exp(-kappa B)/7 = exp(-s^211)/7
    check("hub leakage: s^214/(64 s) >= s^211 + log 14", F(s**213, 64) >= s**211 + 3)
    # 6. leakage of via: 2 exp(-start/(64 s)) = 2 exp(-8 s^195) <= exp(-lam B) = exp(-s^195)
    check("via leakage: 8 s^195 - log 2 >= s^195", 8*s**195 - 1 >= s**195)
    # 7. connector leakage: 2 / X^50 <= exp(-s^211)/7
    check("connector leakage: 50 log X >= s^211 + log 14 (log log X vs 211 log s)",
          LLX > 211*Ls + 2)
    # 8. box sizes: (s(s+1)/2)(start + 1) <= B = s^200 and (s(s+1)/2)(2 s^214 + 1) <= cmask B
    check("size_minus: s(s+1)/2 * (512 s^196 + 1) <= s^200",
          s*(s+1)//2 * (512*s**196 + 1) <= s**200)
    check("size_plus: s(s+1)/2 * (2 s^214 + 1) <= s^220",
          s*(s+1)//2 * (2*s**214 + 1) <= s**220)
    # 9. log card D <= X^1200 + X^200 <= H^3 = X^3000
    # LX = log X >= exp(LLX) >= LLX; X^1200 + X^200 <= 2 X^1200 <= X^3000 <=> log 2 <= 1800 log X
    check("network size: X^1200 + X^200 <= X^3000 (log 2 <= 1800 log X)", 1 <= 1800*LLX)
    # 10. assembly input bounds: k^3 exp(2H/k) <= exp(3H/k) <=> 3 log k <= H/k,
    #     i.e. log 3 + log log k <= log H - log k with log H = 1000 log X
    check("y target bound: log(3 log k) + log k <= log(1000) + log X",
          2 + math.ceil(math.log(Lk)) + Lk < LLX)  # log X >= e^LLX >> anything here
    # 11. replacement reduction is tiny: log(l^s) <= 100 s log H = 10^5 s log X <= X^10
    # log X = exp(LLX') with LLX' >= LLX; exp(y) >= 1 + y + y^2/2
    check("reduce tiny: log(10^5 s) + log log X <= 10 log X",
          12 + Ls + LLX <= 10*(1 + LLX + LLX**2//2))
    # 12. Hermite node count below every auxiliary prime: m <= 12 s^2 X^160 < H^50 = X^50000
    check("m <= l: log(12 s^2) + 160 log X < 50000 log X (log 12 + 2 log s < 49840 log X)",
          3 + 2*Ls < 49840*LLX)
    # 13. price exhaustion: (N - 1)/(2 mstar) > 3 n S^120  <=  900 n B > log(6 n s^120) + 1
    # k^6 = exp(6 log k) >= 1 + 6 log k, and log k >= s^300 has no upper bound,
    # so check the form that is monotone in log k: 900 (1 + 6 Lk) s^200 > 2 + 6 Lk + 120 log s
    check("exhaust: 900 k^6 s^200 > log 6 + 6 log k + 120 log s + 1",
          900*(1 + 6*Lk)*s**200 > 2 + 6*Lk + 120*Ls)
    # 14. transfer count (Price/Budget.lean): (1 + (w+1)*600*mstar)*10*T*H <= #primes.
    #     Sources: #primes >= H^90 (Primes.lean, primes_card), w + 1 <= s^21 (Cost/FinalNumbers),
    #     mstar <= X (Budget.lean). T <= k^6 H^4, H = X^1000, so the left side is at most
    #     601 s^21 X * 10 k^6 X^5000 <= X^5030 (Astra's count); need 5030 log X <= 90000 log X
    #     after absorbing log(6010) + 21 log s + 6 log k <= 29 log X.
    check("transfer count: log 6010 + 21 log s + 6 log k <= 29 log X",
          9 + 21*Ls + 6*Lk < 29*LLX)
    check("transfer count: 5030 <= 90000 (X^5030 <= H^90)", 5030 <= 90000)
print("ALL PASS" if not fails else "FAILURES: " + ", ".join(fails))
