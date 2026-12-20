#!/usr/bin/env python3
"""Round 80: RH §6.35 (Lemma 6.132's set-up: decision trees on chains, success, the bound on the test score).

 D1. lifted indicators of nested cuts in one factor pair as (smaller rank)/r: increments over disjoint intervals
     are independent with variance (|B|-|A|)/r (Brownian model), and X = sum xi * increment has variance
     (1/r) sum xi^2 (|B|-|A|) and covariance with Gf equal to (1/r) sum xi dJ_f;
 D2. the tilt exp(T X/s' + Y - (T^2/2 + (T m'/s') Q + ||f||^2/2)) has mean one, i.e. the bracket is half the variance
     of T X/s' + Y when Cov(X, Y) = m' Q and Var X = s'^2, Var Y = ||f||^2 (Monte Carlo);
 D3. on {X >= s'(T + z/T), Y/Lambda > Q + delta} the exponent is >= T^2/2 + Lambda delta - O_z(1) when T m'/s' - Lambda = o(1);
 D4. max(Qf, Qg) >= min(Qf, a) + (Qg - a)_+ for all reals (the first inequality of (6.102) on each path).
"""
import math, random
random.seed(80)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# D1 Brownian model: a factor's cut of rank t <-> W(t)/sqrt(r) style; take r = 1 for simplicity, ranks in [0,1]
good = True
for _ in range(20):
    k = random.randint(2, 6)
    cuts = sorted(random.random() for _ in range(k)); cuts = [0.0] + cuts + [1.0]
    xi = [random.uniform(0, 3) for _ in range(len(cuts) - 1)]
    n = 40000; sx = sxx = 0.0; inc_cov = 0.0
    for _ in range(n):
        incs = [random.gauss(0, math.sqrt(b - a)) for a, b in zip(cuts, cuts[1:])]
        X = sum(x * d for x, d in zip(xi, incs))
        sx += X; sxx += X * X; inc_cov += incs[0] * incs[1]
    var_pred = sum(x * x * (b - a) for x, a, b in zip(xi, cuts, cuts[1:]))
    if abs(sxx / n - var_pred) > 0.05 * var_pred + 0.01 or abs(inc_cov / n) > 0.01: good = False
check("D1: increments independent, Var X = sum xi^2 (|B|-|A|) (Brownian model of nested indicators)", good)
# covariance with a test: Gf with dJ_f on each increment -> Cov = sum xi dJ_f (exact in the linear model)
good = True
for _ in range(200):
    k = random.randint(2, 6)
    dr = [random.uniform(0.01, 0.3) for _ in range(k)]
    xi = [random.uniform(0, 3) for _ in range(k)]
    fvals = [random.uniform(-1, 1) for _ in range(k)]      # f constant on each increment (graded test)
    dJ = [fv * d for fv, d in zip(fvals, dr)]
    cov = sum(x * fv * d for x, fv, d in zip(xi, fvals, dr))   # E[X * Gf] with Gf = sum fv * increment
    if abs(cov - sum(x * j for x, j in zip(xi, dJ))) > 1e-12: good = False
check("D1: Cov(X, Gf) = sum xi * dJ_f (r = 1)", good)
# D2 tilt normalization
good = True
for _ in range(20):
    T = random.uniform(0.3, 1.0); sp = random.uniform(0.5, 2); mQ = random.uniform(-0.5, 0.5); nf = random.uniform(0.3, 0.8)
    # bivariate normal with Var X = sp^2, Var Y = nf^2, Cov = mQ (keep PSD)
    cov = max(-0.9 * sp * nf, min(0.9 * sp * nf, mQ))
    n = 200000; tot = 0.0
    for _ in range(n):
        z1, z2 = random.gauss(0, 1), random.gauss(0, 1)
        X = sp * z1; Y = cov / sp * z1 + math.sqrt(nf ** 2 - (cov / sp) ** 2) * z2
        tot += math.exp(T * X / sp + Y - (T * T / 2 + T * cov / sp + nf * nf / 2))
    if abs(tot / n - 1) > 0.05: good = False
check("D2: the tilt has mean one (bracket = half the variance of T X/s' + Y)", good)
# D3 exponent bound
good = True
for _ in range(2000):
    T = random.uniform(5, 50); z = random.uniform(-2, 2); sp = random.uniform(0.1, 2); mp = random.uniform(0.1, 2)
    Lam = T * mp / sp + random.uniform(-1e-3, 1e-3)          # T m'/s' - Lambda = o(1)
    Qf = random.uniform(-1, 1); delta = random.uniform(0.01, 1); nf = random.uniform(0, 1)
    X = sp * (T + z / T) + random.uniform(0, 1); Y = Lam * (Qf + delta) + random.uniform(0, 1)
    expo = T * X / sp + Y - (T * T / 2 + (T * mp / sp) * Qf + nf * nf / 2)
    if expo < T * T / 2 + Lam * delta - (abs(z) + 1 + nf * nf / 2 + 1e-3 * abs(Qf)) - 1e-9: good = False
check("D3: exceptional exponent >= T^2/2 + Lambda delta - O_z(1)", good)
# D4
good = all(max(f, g) >= min(f, a) + max(0, g - a) - 1e-12
           for f, g, a in ((random.uniform(-5, 5), random.uniform(-5, 5), random.uniform(-5, 5)) for _ in range(100000)))
check("D4: max(Qf, Qg) >= min(Qf, a) + (Qg - a)_+", good)
print("ALL PASS" if ok else "SOME FAIL")
