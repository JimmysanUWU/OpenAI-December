#!/usr/bin/env python3
"""Round 82: RH §§6.38-6.39 (selection probabilities, success mass (6.143), probe lists and the trace bound).

 M1. (6.143): (1/eps bins) * (1+o(1)) eps e^{-z} p* eps^D * prod_i [(k-1) K_i/(k eps)] = e^{-z} p* ((k-1)/k)^D prod K_i,
     and ((k-1)/k)^D -> 1 as k = floor(sqrt(log log N)) -> infinity, giving (1+o(1)) e^{-z} a_0;
 M2. Wald under the null law: E[duration] <= (eps + overshoot) r/I, so the expected fraction used per wrong candidate
     is <= (eps + o)/I, and floor((1-eps)I/eps) candidates use at most 1 - eps (simulated);
     under the shifted law Pr(drop) = e^{-eps} E_null[1_A e^{-s}] (change of measure), selection ~ 1 - e^{-eps} ~ eps;
 M3. (6.145): 0 <= p_s <= u_s <= p_{s+1} <= 1 gives sum (u_s - p_s) <= 1; (6.146)'s weights (1/k) sum_{a>=1} k^{-a} = 1/(k(k-1));
     (6.147)'s mean error ~ k^{k+1}/floor(sqrt(log N)) -> 0 (computed in logs, slowly);
 M4. the layer-cake step after (6.149): if sum_{C in I} mu(C) b_C <= r (mu_init + sum_{C in I} mu(C)) for every initial
     segment I and xi is nonincreasing in [0,1], then sum mu xi b <= r sum mu xi + r mu_init.
"""
import math, random
random.seed(82)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)
# M1
good = True
for _ in range(200):
    D = random.randint(1, 5); k = random.randint(2, 30); eps = random.uniform(1e-4, 0.1); z = random.uniform(-2, 2)
    p = random.uniform(1e-9, 1); Ks = [random.uniform(10, 1e6) for _ in range(D)]
    total = (1 / eps) * eps * math.exp(-z) * p * eps ** D * math.prod((k - 1) * K / (k * eps) for K in Ks)
    pred = math.exp(-z) * p * ((k - 1) / k) ** D * math.prod(Ks)
    if abs(total / pred - 1) > 1e-9: good = False
check("M1: (6.143) bookkeeping: bins x selection mass x candidates = e^{-z} p* ((k-1)/k)^D prod K_i", good)
vals = [((math.floor(math.sqrt(LL)) - 1) / math.floor(math.sqrt(LL))) ** 4 for LL in [9, 100, 10 ** 4]]   # LL = log log N
check("M1: ((k-1)/k)^D -> 1 as k = floor(sqrt(log log N)) grows (D=4: %s), slowly" % ["%.3f" % v for v in vals],
      vals[0] < vals[1] < vals[2])
# M2
def run(mean, v, eps, cap):
    llr = 0.0; sd = math.sqrt(v)
    for t in range(1, cap + 1):
        llr += random.gauss(mean, sd) - v / 2
        if llr >= eps ** -2: return 'select', t, llr
        if llr <= -eps: return 'drop', t, llr
    return 'timeout', cap, llr
eps = 0.3; v = 0.004; Ir = v / 2; cap = 10 ** 6
durs = []; overs = []
for _ in range(3000):
    res, t, l = run(0.0, v, eps, cap)
    durs.append(t); overs.append(max(0.0, -eps - l) if res == 'drop' else 0.0)
Ed = sum(durs) / len(durs); Es = sum(overs) / len(overs)
check("M2: null duration E[t] = %.1f <= (eps + E overshoot)/(I/r) = %.1f (Wald)" % (Ed, (eps + Es) / Ir), Ed <= (eps + Es) / Ir * 1.05)
# change of measure: shifted drop probability vs e^{-eps} E_null[1_A e^{-s}]
n = 4000
sh = sum(1 for _ in range(n) if run(v, v, eps, cap)[0] == 'drop') / n
nl = 0.0
for _ in range(n):
    res, t, l = run(0.0, v, eps, cap)
    if res == 'drop': nl += math.exp(l)          # e^{LLR} = e^{-eps - s}
nl /= n
check("M2: Pr_shifted(drop) = %.3f vs E_null[1_A e^{LLR}] = %.3f (change of measure); selection = %.3f ~ 1 - e^{-eps} = %.3f"
      % (sh, nl, 1 - sh, 1 - math.exp(-eps)), abs(sh - nl) < 0.03)
# M3
good = True
for _ in range(1000):
    m = random.randint(1, 20); pts = sorted(random.random() for _ in range(2 * m))
    ps, us = pts[0::2], pts[1::2]
    if sum(u - p for p, u in zip(ps, us)) > 1 + 1e-12: good = False
good &= all(abs(sum(k ** -a for a in range(1, 200)) / k - 1 / (k * (k - 1))) < 1e-12 for k in range(2, 50))
check("M3: telescoping bound sum lambda <= 1 and (1/k) sum k^{-a} = 1/(k(k-1))", good)
logs = []
for LL in [10.0, 100.0, 1e4, 1e8]:             # LL = log log N, log N = e^LL
    k = math.floor(math.sqrt(LL))
    logs.append((k + 1) * math.log(k) - 0.5 * LL)        # log(k^{k+1}/sqrt(log N))
check("M3: log(k^{k+1}/sqrt(log N)) -> -infinity (%s)" % ["%.1f" % x for x in logs], logs[-1] < -1e7 and all(a > b for a, b in zip(logs[1:], logs[2:])))
# M4 layer cake
good = True; tested = 0
for _ in range(20000):
    n = random.randint(1, 8); mu = [random.uniform(0, 1) for _ in range(n)]; mi = random.uniform(0, 1); r = random.uniform(0, 1)
    b = [random.uniform(0, 1) for _ in range(n)]
    if any(sum(mu[c] * b[c] for c in range(j)) > r * (mi + sum(mu[:j])) for j in range(1, n + 1)): continue
    xi = sorted((random.random() for _ in range(n)), reverse=True)
    tested += 1
    if sum(mu[c] * xi[c] * b[c] for c in range(n)) > r * sum(mu[c] * xi[c] for c in range(n)) + r * mi + 1e-12: good = False
check("M4: layer cake over initial segments {xi > t} (%d admissible random instances)" % tested, good and tested > 100)
print("ALL PASS" if ok else "SOME FAIL")
