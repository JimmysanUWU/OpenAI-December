#!/usr/bin/env python3
"""Round 78: RH §6.32 (comparing ranks before and after moving a level), the computable steps.

 L1. (6.119): density/tail at sigma(T + z/T) is (T/sigma)(1 + O_z(T^{-2}))... more precisely (T + z/T)/sigma (1 + O(T^-2))
     (Mills ratio), so the height bound h_M <= |U*| + small holds with m T/sigma = Lambda;
 L2. off-grid center in step zero: correlation >= 1 - eps^6/T^2 gives a conditional mean excess >= eps/(2T) and residual
     sd <= 2 eps^3/T; the chance of falling below the grid threshold is exp(-(log N)^4/32)-small, below every N^{-a};
 L3. interval length times parameters: sigma (r - z - eps)/(T Lambda) * v_i = (r - z - eps)/K_i;
 L4. (6.122)-(6.123): e^{-z} is its own tail integral; if m_0 >= e^{-z}, m_D = e^{-z}, each m_i nonincreasing and
     int_z^inf m_i <= m_{i+1}(z), then every m_i = e^{-z}; a nonincreasing m_i > e^{-z} somewhere propagates a strict
     excess to m_{i+1}, so the chain cannot end at equality (numerical instances).
"""
import math, random
random.seed(78)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)
def Q(x): return 0.5 * math.erfc(x / math.sqrt(2))
def phi(x): return math.exp(-x * x / 2) / math.sqrt(2 * math.pi)
# L1
dev = []
for T in [5, 10, 20, 30]:
    worst = 0
    for z in [-2, 0, 2]:
        y = T + z / T
        worst = max(worst, abs((phi(y) / Q(y)) / T - 1))
    dev.append(worst * T * T)
check("L1: phi/Q at T + z/T equals T (1 + O(T^-2)) for |z| <= 2: T^2 * deviation = %s (bounded)" % ["%.2f" % d for d in dev],
      max(dev) < 4)
# L2
good = True
for L in [50.0, 200.0, 1000.0]:        # log N
    eps = 1 / math.ceil(L)
    for T in [math.sqrt(L), L]:
        rho = 1 - eps ** 6 / T ** 2
        for z in [-2.0, 0.0, 2.0]:
            xp = T + (z + eps) / T
            excess = xp - (eps ** 6 / T ** 2) * xp - (T + z / T)
            d1 = eps ** 6 / T ** 2
            sd = math.sqrt(d1 * (2 - d1))
            if not (excess >= eps / (2 * T) and sd <= 2 * eps ** 3 / T): good = False
            # tail in sds
            k = excess / sd
            if not (k * k / 2 > 5 * L): good = False      # probability < N^{-5}, and grows like (log N)^4
check("L2: off-grid shift: excess >= eps/(2T), residual sd <= 2eps^3/T, tail below N^{-5} (indeed superpolynomially small)", good)
# L3
good = True
for _ in range(200):
    T = random.uniform(2, 50); m = random.uniform(1e-8, 1); D = random.randint(1, 6); vi = random.uniform(1e-8, 1)
    sigma = math.sqrt(2 * m / (D + 2)); Lam = T * m / sigma; Ki = T * Lam / (sigma * vi)
    r, z, e = random.uniform(0, 5), random.uniform(-3, 0), random.uniform(0, 0.1)
    if abs(sigma * (r - z - e) / (T * Lam) * vi - (r - z - e) / Ki) > 1e-12 * max(1, (r - z - e) / Ki): good = False
check("L3: sigma (r-z-eps)/(T Lambda) * v_i = (r-z-eps)/K_i", good)
# L4
zs = [k * 0.01 for k in range(-300, 1500)]
def tail(f, i0):
    # int_{z_i0}^{inf} f, trapezoid on the grid (f decays like e^{-z})
    s = 0.0
    for k in range(i0, len(zs) - 1): s += 0.5 * (f[k] + f[k + 1]) * 0.01
    return s + f[-1]          # analytic tail beyond the grid for e^{-z}-like decay
ez = [math.exp(-z) for z in zs]
check("L4: e^{-z} equals its own tail integral (max rel. err %.1e)" % max(abs(tail(ez, k) / ez[k] - 1) for k in range(0, 1500, 100)),
      max(abs(tail(ez, k) / ez[k] - 1) for k in range(0, 1500, 100)) < 1e-4)
good = True
for _ in range(50):
    a, b, c = random.uniform(-2, 5), random.uniform(0.05, 0.5), random.uniform(0.01, 0.3)
    m0 = [math.exp(-z) + c * (1 if z < a else 0) * math.exp(-z) for z in zs]   # nonincreasing, excess on (-inf, a)
    # the bound forces m1(z) >= int_z m0, which exceeds e^{-z} strictly at points to the left of a
    k = next(i for i, z in enumerate(zs) if z >= a - b)
    if not tail(m0, k) > math.exp(-zs[k]) * (1 + 1e-6): good = False
check("L4: a strict excess of m_i on an interval forces a strict excess of the tail integral, hence of m_{i+1}", good)
print("ALL PASS" if ok else "SOME FAIL")
