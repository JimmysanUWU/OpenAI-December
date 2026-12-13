# Astra's proposed effective abc cutoff (14 Dec 2026), checked against the Params and
# Case fields of the released Lean route (lean/OAI/NumberTheory/ABC/Effective/Params.lean,
# Rational/Case.lean, Rational/ParameterChoice.lean) with exact rational arithmetic.
# Proposal: u = ceil(5771(1+1/delta)), H* = 2^2^2^(300u+14), alpha = 99999 delta/(100000(1+delta)),
# eps = alpha/100, s = 2^u, k = 2^(3 s^300 / 2), X = H^(1/1000), n = ceil(H^3), q = s^3 n, T = k^6 n.
# Every check below is done on exponents, so no tower is ever materialised.
from fractions import Fraction as F
import math
fails = []
def check(name, ok):
    print(("ok   " if ok else "FAIL ") + name)
    if not ok: fails.append(name)

LOG2_LO = F(69314, 100000)   # log 2 > 0.69314
LOG2_HI = F(69315, 100000)   # log 2 < 0.69315
assert LOG2_LO < math.log(2) < LOG2_HI

def ceil_frac(x): return -((-x.numerator) // x.denominator)

deltas = [F(1,10**6), F(1,1000), F(1,7), F(1,2), F(1), F(10001,10000), F(2), F(7,3), F(100), F(10**6)]
# also the worst case for eps*log s: delta where 5771(1+delta)/delta is an integer
deltas += [F(5771, m) for m in (1, 2, 3, 5771, 10**6)]
for d in deltas:
    u = ceil_frac(5771 * (1 + 1/d))
    alpha = F(99999, 100000) * d / (1 + d)
    eps = alpha / 100
    tag = f"delta={d}"
    # Case fields
    check(f"{tag}: 0 < eps <= 1/100", 0 < eps <= F(1,100))
    # init: 40 <= eps*log s = eps*u*log 2 (use the lower bound for log 2)
    check(f"{tag}: 40 <= eps log s  (margin {float(eps*u*LOG2_LO-40):.6f})", eps * u * LOG2_LO >= 40)
    # deficit: Case with eps = alpha/100 has deficit R <= (1 - alpha) H
    check(f"{tag}: 100 eps = alpha", 100 * eps == alpha)
    # alpha < 1 (needed by Case: eps <= 1/100); alpha may exceed 1/2
    check(f"{tag}: alpha < 1", alpha < 1)
    # Params: s = 2^u >= 10^10
    check(f"{tag}: s = 2^u >= 10^10", 2**u >= 10**10 if u < 100 else u >= 34)
    # k = 2^(3 s^300/2) is a power of two with integer exponent: s^300 = 2^(300u) is even
    check(f"{tag}: 3 s^300/2 integer", 300 * u >= 1)
    # k >= exp(s^300)  <=>  (3/2) s^300 log 2 >= s^300  <=>  log 2 >= 2/3
    check(f"{tag}: k >= exp(s^300) since (3/2) log 2 > 1", F(3,2) * LOG2_LO > 1)
    # X >= exp(k^10000) <=> log H >= 1000 k^10000 = 1000 * 2^(15000 S), S = s^300 = 2^(300u).
    # At H >= H*: log H >= log2 * 2^(2^(300u+14)) = log2 * 2^(16384 S). Spare factor log2*2^(1384 S).
    # Need log2 * 2^(1384 S) >= 1000 for S >= 1: 2^1384 * 0.69314 >= 1000.
    # exponents: 300u + 14 = log2(16384) + 300u, so 2^(300u+14) = 16384 S exactly
    check(f"{tag}: log H / k^10000 >= log2 * 2^(1384 s^300) >= 1000",
          (300*u + 14) - 300*u == 14 and 2**14 == 16384 and 16384 - 15000 == 1384
          and LOG2_LO * 2**1384 >= 1000)
    # q <= H^4: s^3 ceil(H^3) <= s^3 (H^3 + 1) <= H^4 needs H >= 2 s^3, i.e. log H >= log 2 + 3u log 2;
    # log H >= log2 * 2^(2^(300u+14)) is far larger (compare exponents: 2^(300u+14) >> 3u + 1).
    # 2^(300u+14) > 3u + 2 holds since 300u + 14 > log2(3u + 2)
    check(f"{tag}: H >= 2 s^3", 300*u + 14 > (3*u + 2).bit_length())
    # chain: R > (1 - alpha) H  =>  H - (1+delta) R < H (1 - (1+delta)(1-alpha)) = -delta H/100000
    coeff = 1 - (1 + d) * (1 - alpha)
    check(f"{tag}: 1 - (1+delta)(1-alpha) = -delta/100000", coeff == -d / 100000)
    # -delta H/100000 < -delta log 2 iff H > 100000 log 2, true at H >= H* (log2 H* = 2^(2^(300u+14)))
    check(f"{tag}: H* > 100000 log 2", 100000 * LOG2_HI < 2**20)
    # leading coefficients of 1/delta in the triple binary log of the threshold
    eta = d / (1 + 2*d)
    e_rel = ceil_frac(F(64000) / eta)      # release: log2 log2 log2 heightThreshold = 50 e + log2 3
    rel = 50 * e_rel
    new = 300 * u + 14
    check(f"{tag}: proposed triple log ({new}) <= release ({rel} + log2 3)", new <= rel + 2)
# leading coefficients
check("release leading coefficient 50*64000 = 3,200,000", 50 * 64000 == 3200000)
check("proposed leading coefficient 300*5771 = 1,731,300", 300 * 5771 == 1731300)
# worst case of eps*log s: alpha*u >= 0.99999*5771, so eps log s >= 0.99999*5771*log2/100
worst = F(99999, 100000) * 5771 * LOG2_LO / 100
check(f"uniform: eps log s >= 0.99999*5771*0.69314/100 = {float(worst):.6f} >= 40", worst >= 40)
# 5770 would fail: the constant 5771 is tight to within one
check("5770 instead of 5771 can fail (0.99999*5770*log2/100 < 40)",
      F(99999, 100000) * 5770 * LOG2_HI / 100 < 40)
# (1,1,2) comparison value: log 2 - (1+delta) log 2 = -delta log 2 (rad(1*1*2) = 2)
print("ALL PASS" if not fails else "FAILURES: " + ", ".join(fails))
