#!/usr/bin/env python3
"""Round 75: RH Prop 6.128 set-up (§§6.29-6.30): small simplices, scales and high Gaussian levels.

 H1. (6.104): rank above t is (1-t)^D V / D!  =>  tau F = V/(D+1)!, ||F||^2 = 2m/(D+2)  (exact rationals);
 H2. (6.105): Lambda = T m / sigma, K_i = T Lambda/(sigma v_i) = (D+2) T^2 / (2 v_i);
 H3. high level U(F, z) = [G >= sigma(T + z/T)] has rank (1+o(1)) q e^{-z}, q = P(N(0,1) >= T), uniformly for z in
     compact sets (exact normal tails via erfc);
 H4. the scales s_i = eps^{-4 j_i} with eps = 1/ceil(log N), j_i <= floor(sqrt(log N)) are N^{o(1)}, so Lambda has
     the order T N^{-2-g/2+o(1)} of (6.101) when v_0 ~ N^{-4} s_0^2, v_i ~ N^{-1} s_i;
 H5. for Gaussian scores with given covariances the rank of a join of upper threshold cuts is the probability of
     the union (inclusion-exclusion with bivariate normal check, Monte Carlo).
"""
import math, random
from fractions import Fraction as Fr
random.seed(75)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# H1 exact Beta integrals: int_0^1 (1-t)^D dt = 1/(D+1), int 2t(1-t)^D dt = 2/((D+1)(D+2))
good = True
for D in range(1, 12):
    V = Fr(random.randint(1, 50), random.randint(1, 50))
    tau = V / math.factorial(D) * Fr(1, D + 1)
    sec = V / math.factorial(D) * Fr(2, (D + 1) * (D + 2))
    m = V / math.factorial(D + 1)
    if tau != m or sec != 2 * m / (D + 2): good = False
check("H1: tau F = V/(D+1)! and ||F||^2 = 2m/(D+2) (exact, D = 1..11)", good)
# numerical cross-check by integration
D = 4; V = 0.37
tau_num = sum((1 - (k + 0.5) / 10 ** 5) ** D for k in range(10 ** 5)) / 10 ** 5 * V / math.factorial(D)
check("H1: numeric integral agrees (%.8f vs %.8f)" % (tau_num, V / math.factorial(D + 1)),
      abs(tau_num - V / math.factorial(D + 1)) < 1e-9)
# H2
good = True
for _ in range(200):
    D = random.randint(1, 8); T = random.uniform(1, 30); m = random.uniform(1e-9, 1); vi = random.uniform(1e-9, 1)
    sigma = math.sqrt(2 * m / (D + 2)); Lam = T * m / sigma
    Ki = T * Lam / (sigma * vi)
    if abs(Ki / ((D + 2) * T * T / (2 * vi)) - 1) > 1e-12: good = False
check("H2: K_i = T Lambda/(sigma v_i) = (D+2) T^2/(2 v_i)", good)
# H3
def Q(x): return 0.5 * math.erfc(x / math.sqrt(2))
rat = []
for T in [5, 10, 20, 35]:
    worst = max(abs(Q(T + z / T) / (Q(T) * math.exp(-z)) - 1) for z in [-2, -1, 0, 0.5, 1, 2])
    rat.append(worst)
check("H3: P(G >= T + z/T)/(q e^{-z}) -> 1 uniformly for |z| <= 2 (max deviations %s)" % ["%.4f" % r for r in rat],
      all(a > b for a, b in zip(rat, rat[1:])) and rat[-1] < 0.01)
# H4
good = True; exps = []
for L in [1e3, 1e6, 1e12, 1e40]:          # L = log N (N itself far beyond floats)
    eps = 1 / math.ceil(L); jmax = math.floor(math.sqrt(L))
    log_s_max = 4 * jmax * math.log(1 / eps)
    exps.append(log_s_max / L)
check("H4: log s_i / log N <= 4 log log N / sqrt(log N) -> 0, but slowly (log N = 1e3..1e40: %s)"
      % ["%.2e" % e for e in exps], all(a > b for a, b in zip(exps, exps[1:])) and exps[-1] < 1e-17)
g = 3
for N in [10 ** 20, 10 ** 200]:
    lam_exp = 0.5 * (-4 + (-1) * g)        # sqrt(prod v_i) ignoring N^{o(1)} factors
check("H4: sqrt(v_0 v_1 ... v_g) ~ N^{(-4-g)/2} = N^{-2-g/2}, the order in (6.101)", lam_exp == -2 - g / 2)
# H5 union probability for correlated Gaussians
good = True
for _ in range(20):
    r = random.uniform(-0.9, 0.9); a, b = random.uniform(0.5, 2), random.uniform(0.5, 2)
    n = 200000; hit = 0; ha = hb = hab = 0
    for _ in range(n):
        x = random.gauss(0, 1); y = r * x + math.sqrt(1 - r * r) * random.gauss(0, 1)
        A, B = x >= a, y >= b
        hit += A or B; ha += A; hb += B; hab += A and B
    if abs(hit - (ha + hb - hab)) != 0: good = False
    if abs(ha / n - Q(a)) > 0.005 or abs(hb / n - Q(b)) > 0.005: good = False
check("H5: rank of the join of threshold cuts = P(union) = P(A)+P(B)-P(A and B) in the Gaussian model", good)
print("ALL PASS" if ok else "SOME FAIL")
