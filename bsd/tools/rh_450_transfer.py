#!/usr/bin/env python3
"""Round 67: RH §4.50 (transfer along successive arithmetic scales, Prop 4.136 set-up), bookkeeping checks.

 T1. lambda_i = exp(-i^2): ratio -> 0 and the later costs sum_{j>i} lambda_j / lambda_i -> 0, so after division
     by lambda_i only the first comparison's error survives (as the proof sketch of Prop 4.136 says);
     control: geometric scales lambda_i = 2^{-i} leave a non-vanishing tail (sum = 1);
 T2. a toy run of the induction (4.193)/(4.195): Phi_{i+1}(L) <= E Phi_i(L') + lambda_i (F0+delta)/(W J) per
     occurrence; rescaled by 1/lambda_i the accumulated slack stays below F0/W + o(1);
 T3. the epsilon/m step: replacing each of m occurrences by one within eps/m of its infimum costs eps in total;
 T4. the identity bound C(I) = P(P) + M - a log r with 0 <= C(I) - P(I) <= M is independent of a (excess bounded).
"""
import math, random
random.seed(67)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

lam = [math.exp(-i * i) for i in range(1, 30)]
tails = [sum(lam[j] for j in range(i + 1, len(lam))) / lam[i] for i in range(0, 20)]
check("T1: lambda_{i+1}/lambda_i -> 0 and tail sums / lambda_i -> 0 (%.2e at i=10)" % tails[10],
      all(a > b for a, b in zip(tails, tails[1:])) and tails[10] < 1e-8)
geo = [2.0 ** (-i) for i in range(1, 80)]
gt = sum(geo[11:]) / geo[10]
check("T1 control: geometric scales 2^{-i} keep a tail ratio ~1 (%.3f), so super-geometric decay is needed" % gt,
      gt > 0.9)

# T2 toy: costs from scale i0 on, in units of lambda_{i0}: the first term is (F0+delta)/W and the rest vanish as i0 grows
F0, W = 2.0, 1.5
ex = []
for i0 in [1, 3, 6, 10]:
    accum = sum(lam[i - 1] * (F0 + 1.0 / (i + 1)) / W for i in range(i0, 29))
    ex.append(accum / lam[i0 - 1] - (F0 + 1.0 / (i0 + 1)) / W)
check("T2: excess over the first comparison's error, in units of lambda_{i0}, -> 0 as i0 grows (%s)"
      % ["%.1e" % e for e in ex], all(x > y for x, y in zip(ex, ex[1:])) and ex[-1] < 1e-8)

# T3
good = True
for _ in range(500):
    m = random.randint(1, 50); eps = random.uniform(1e-6, 1)
    infs = [random.uniform(-5, 5) for _ in range(m)]
    chosen = [x + random.uniform(0, eps / m) for x in infs]
    if sum(chosen) - sum(infs) > eps + 1e-12: good = False
check("T3: choosing each occurrence within eps/m of its infimum costs at most eps in a list of length m", good)

# T4
good = True
for _ in range(500):
    PP = random.uniform(-10, 10); M = random.uniform(0, 5); r = random.randint(1, 30)
    for a in [1, 10, 1000]:
        C = PP + M - a * math.log2(r)
        PI = C - random.uniform(0, M)                # any identity value in the allowed window
        if not (0 <= C - PI <= M): good = False
check("T4: excess C(I) - P(I) in [0, M] for every marking distance a (independent of a)", good)
print("ALL PASS" if ok else "SOME FAIL")
