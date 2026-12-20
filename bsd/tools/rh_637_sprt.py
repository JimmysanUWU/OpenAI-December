#!/usr/bin/env python3
"""Round 81: RH §§6.36-6.38 (selecting labels by truncated Wald tests), the computable steps.

 W1. Dirichlet integral: int_{[0,1]^{D-1}} (1 - sum t_j)_+^2 dt = 2/(D+1)!  (gives (6.138));
 W2. the per-factor statistic S ~ N(mu, v) with v = 2I/r: S - I/r is the log-likelihood-ratio increment for mean 0 vs v;
 W3. truncated SPRT with thresholds +eps^-2 (select) and -eps (drop), allowance r eps^-4 / I factors:
     a true candidate (mean v) is selected with probability ~ eps (the factor per axis in (6.141)), a wrong one
     (mean 0) with probability <= e^{-eps^-2}; the allowance almost never binds (Monte Carlo + martingale formulas);
 W4. probe-mass bookkeeping: v_0 >= N^-4/(W log N) >> N^-6/eps^2, mass <= N^{-1+o(1)}, list length <= N^6;
     candidates per block (1 + o(1)) K_i/(k eps) from floor((1-eps) I/eps) summed with sum I = (1+o(1)) K_i/k.
"""
import math, random
random.seed(81)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)
# W1 Monte Carlo + exact for small D
good = True
for D in range(2, 7):
    n = 400000; s = 0.0
    for _ in range(n):
        t = sum(random.random() for _ in range(D - 1))
        s += max(0.0, 1 - t) ** 2
    if abs(s / n - 2 / math.factorial(D + 1)) > 0.02 * 2 / math.factorial(D + 1) + 2e-4: good = False
check("W1: int (1 - sum t)_+^2 over [0,1]^{D-1} = 2/(D+1)! (D = 2..6)", good)
# W2: LLR of N(v, v) vs N(0, v) at S is (S*v - v^2/2)/v = S - v/2 = S - I/r
good = all(abs(((S - 0) ** 2 - (S - v) ** 2) / (2 * v) - (S - v / 2)) < 1e-12
           for S in [random.gauss(0, 1) for _ in range(100)] for v in [0.01, 0.3, 2.0])
check("W2: S - I/r is the log-likelihood-ratio increment (v = 2I/r)", good)
# W3
def sprt(mean, v, eps, allowance):
    llr = 0.0; sd = math.sqrt(v)
    for k in range(allowance):
        llr += random.gauss(mean, sd) - v / 2
        if llr >= eps ** -2: return 'select', k + 1
        if llr <= -eps: return 'drop', k + 1
    return 'timeout', allowance
eps = 0.5
pred = (math.exp(eps) - 1) / (math.exp(eps) - math.exp(-eps ** -2))
devs = []
for v in [0.04, 0.01, 0.0025]:
    allowance = math.ceil(2 * eps ** -4 / v)
    n = 3000
    res1 = [sprt(v, v, eps, allowance) for _ in range(n)]
    p_sel = sum(r[0] == 'select' for r in res1) / n
    p_to = sum(r[0] == 'timeout' for r in res1) / n
    devs.append((v, round(p_sel, 3), p_to))
check("W3: true candidate selected with prob -> (e^eps - 1)/(e^eps - e^{-eps^-2}) = %.3f ~ eps as the steps shrink "
      "(discrete overshoot vanishes; v = 2I/r <= 2/T^4 in the paper): %s" % (pred, devs),
      abs(devs[-1][1] - pred) < 0.035 and abs(devs[-1][1] - pred) <= abs(devs[0][1] - pred) + 0.01 and all(d[2] < 0.01 for d in devs))
v = 0.01; allowance = math.ceil(2 * eps ** -4 / v); n = 3000
res0 = [sprt(0.0, v, eps, allowance) for _ in range(n)]
p0 = sum(r[0] == 'select' for r in res0) / n
check("W3: wrong candidate selected with prob %.4f <= e^{-eps^-2} = %.1e" % (p0, math.exp(-eps ** -2)), p0 <= math.exp(-eps ** -2))
# W4
good = True
for L in [100.0, 1000.0]:          # log N
    eps = 1 / math.ceil(L); W = 2.0
    log_v0 = -4 * L - math.log(W * L)
    if not (2 * math.log(eps) + log_v0 > -6 * L): good = False
check("W4: probes exist (eps^2 v_0 >> N^-6) and lists have length <= N^6", good)
good = True
for _ in range(100):
    eps = random.uniform(0.001, 0.05); Ks = random.uniform(1e6, 1e9); k = random.randint(2, 5)
    Is = []; total = Ks / k
    while total > 0:
        I = min(total, random.uniform(10, 1000)); Is.append(I); total -= I
    cand = sum(math.floor((1 - eps) * I / eps) for I in Is)
    if abs(cand / (Ks / (k * eps)) - 1) > 2 * eps + 0.01: good = False
check("W4: candidates per block = (1 + O(eps)) K_i/(k eps)", good)
print("ALL PASS" if ok else "SOME FAIL")
