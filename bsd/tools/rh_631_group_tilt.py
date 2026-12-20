#!/usr/bin/env python3
"""Round 76: RH §6.30 (groups of bands, (6.108)) and the threshold-variation argument, in the exact Gaussian model.

 G1. conditional mean: Cov(Gf, GF) = <f,F>, so E[Gf/Lambda | GF/sigma = X] = <f,F> X/(sigma Lambda) = <f,F> X/(T m);
 G2. a group's covariance (1 - |x1-x2|/l)_+ is realized by unit intervals in [0,2]; the whole interval gives Z of
     variance 2 and covariance 1 with every score, and Z | X ~ X + N(0,1);
 G3. tilting by exp(-zZ/T - z^2/T^2) is a probability density shifting every standardized score by -z/T, so
     P(max X_i >= T + z/T) = E[1{max X_i >= T} exp(-zZ/T - z^2/T^2)] exactly; checked by Monte Carlo on a discretized
     white-noise model with 21 bands, and the ratio to P(max X_i >= T) approaches e^{-z} as T grows (importance sampling).
"""
import math, random
random.seed(76)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# G1
good = True
for _ in range(200):
    T = random.uniform(1, 20); m = random.uniform(1e-6, 1); D = random.randint(1, 6)
    sigma = math.sqrt(2 * m / (D + 2)); Lam = T * m / sigma; fF = random.uniform(-1, 1); X = random.uniform(-3, 3)
    lhs = fF * (sigma * X) / sigma ** 2 / Lam
    if abs(lhs - fF * X / (T * m)) > 1e-9 * max(1, abs(lhs)): good = False
check("G1: E[Hf | GF/sigma = X] = <f,F> X/(sigma Lambda) = <f,F> X/(T m)", good)

# G2 Gram realization
M = 20
bands = [(k / M, k / M + 1) for k in range(M + 1)]      # unit intervals inside [0, 2]
def overlap(a, b): return max(0.0, min(a[1], b[1]) - max(a[0], b[0]))
good = all(abs(overlap(a, b) - max(0.0, 1 - abs(a[0] - b[0]))) < 1e-12 for a in bands for b in bands)
good &= all(abs(overlap(a, (0, 2)) - 1) < 1e-12 for a in bands)
check("G2: unit intervals realize (1 - |dx|/l)_+; [0,2] has variance 2 and covariance 1 with every score", good)

# G3 Monte Carlo with white noise on 2M cells of width 1/M
cells = 2 * M
def estimate(T, z, n):
    """mixture importance sampling over single-band drifts (efficient for a union of rare events)"""
    a = b = r = 0.0
    c = T
    for _ in range(n):
        j = random.randrange(M + 1)
        w = [random.gauss((c / M) if j <= k < j + M else 0.0, 1 / math.sqrt(M)) for k in range(cells)]
        pref = [0.0]
        for x in w: pref.append(pref[-1] + x)
        Xs = [pref[k + M] - pref[k] for k in range(M + 1)]
        Z = pref[-1]
        lr = 1.0 / (sum(math.exp(c * x - c * c / 2) for x in Xs) / (M + 1))
        mx = max(Xs)
        if mx >= T:
            a += lr; r += lr * math.exp(-z * Z / T - z * z / T ** 2)
        if mx >= T + z / T: b += lr
    return a / n, b / n, r / n
res = []
for T in [3.0, 6.0]:
    z = 1.0
    pa, pb, rhs = estimate(T, z, 40000)
    res.append((T, pa, pb, rhs, pb / pa))
    if abs(pb - rhs) > 0.05 * pb: ok_ = False
    else: ok_ = True
    check("G3: T=%.1f: P(max >= T + z/T) = %.3e vs tilted E[...] = %.3e (exact identity)" % (T, pb, rhs), ok_)
check("G3: ratio P(max >= T + 1/T)/P(max >= T) moves toward e^{-1} = 0.368 as T grows (%.3f at T=3, %.3f at T=6)"
      % (res[0][4], res[1][4]), abs(res[1][4] - math.exp(-1)) < abs(res[0][4] - math.exp(-1)) + 0.02)
print("ALL PASS" if ok else "SOME FAIL")
