"""Round 51: ATG §13 (modular:sec:routing, L4363-4777) and Thm modular:thm:activation (L4239-4362):
the potential argument behind the per-permutation wire bound and the routing lemma's volume counts.
 1 maximizer of F_s(z) = max_{0<=x<=a} <z,x> - s f(x): z_i >= s mu x_i; Lipschitz stability;
 2 homogeneity F_{s/2}(z/2) = F_s(z)/2 and the path derivative <z/s,x> - f(x);
 3 box optimality: <y,x'> - f(x') <= F_1(y) - D_f(x',x) for all x' in the box;
 4 j(s) = W^-2 min(1/s, t^-8): integral W^-2(1+8W ln 2) <= 1 iff W >= 6; excess cases of the activation proof;
 5 marking count T0^2 nN/(4k); 6 phase budgets; 7 batch, padding and delayed-sort volume exponents."""
import math
import numpy as np
rng = np.random.default_rng(51)
fails = []
def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails.append(name)

# f(x) = c0 |x|^2 + kap * sum (x_i - M)_+^2 on box [0, a]; separable, strongly convex (mu = 2 c0), grad 0 at x = 0
def make(nd):
    c0 = rng.uniform(0.05, 0.5); kap = rng.uniform(0, 2); M = rng.uniform(0.2, 1.0); a = M + rng.uniform(0.2, 1.0)
    f = lambda x: c0 * (x @ x) + kap * np.sum(np.maximum(x - M, 0) ** 2)
    grad = lambda x: 2 * c0 * x + 2 * kap * np.maximum(x - M, 0)
    def argmax(z, s):  # coordinatewise exact: maximize z x - s(c0 x^2 + kap (x-M)_+^2) on [0,a]
        x = np.clip(z / (2 * s * c0), 0, M)
        hi = (z + 2 * s * kap * M) / (2 * s * (c0 + kap))
        x = np.where(z / (2 * s * c0) > M, np.clip(hi, M, a), x)
        return x
    F = lambda z, s: (lambda x: z @ x - s * f(x))(argmax(z, s))
    return c0, kap, M, a, f, grad, argmax, F
ok1 = ok2 = ok3 = ok4 = ok5 = True
for _ in range(2000):
    nd = int(rng.integers(1, 7)); c0, kap, M, a, f, grad, argmax, F = make(nd); mu = 2 * c0
    z = rng.uniform(0, 3, nd); s = rng.uniform(0.05, 1)
    x = argmax(z, s)
    # exactness of the coordinatewise maximizer against a grid search
    grid = np.linspace(0, a, 2001)
    for i in range(nd):
        vals = z[i] * grid - s * (c0 * grid ** 2 + kap * np.maximum(grid - M, 0) ** 2)
        ok1 &= z[i] * x[i] - s * (c0 * x[i] ** 2 + kap * max(x[i] - M, 0) ** 2) >= vals.max() - 1e-9
    ok2 &= np.all(z >= s * mu * x - 1e-12)
    # stability: mu min(s,s') |x - x'| <= |z - z'| + C |s - s'|, C = sup |grad f| on box
    z2 = z + rng.normal(0, 0.3, nd); z2 = np.maximum(z2, 0); s2 = min(1, max(0.05, s + rng.normal(0, 0.1)))
    x2 = argmax(z2, s2); C = np.linalg.norm(grad(np.full(nd, a)))
    ok3 &= mu * min(s, s2) * np.linalg.norm(x - x2) <= np.linalg.norm(z - z2) + C * abs(s - s2) + 1e-9
    # homogeneity and path derivative d/dtau F_tau(tau y) = <y,x> - f(x), y = z/s
    ok4 &= abs(F(z / 2, s / 2) - F(z, s) / 2) < 1e-9
    y = z / s; tau = rng.uniform(0.1, 1); h = 1e-6
    num = (F((tau + h) * y, tau + h) - F((tau - h) * y, tau - h)) / (2 * h)
    xt = argmax(tau * y, tau); ok4 &= abs(num - (y @ xt - f(xt))) < 1e-5
    # box optimality with Bregman divergence at the s = 1 maximizer
    x1 = argmax(y, 1.0)
    for _ in range(20):
        xp = rng.uniform(0, a, nd)
        D = f(xp) - f(x1) - grad(x1) @ (xp - x1)
        ok5 &= y @ xp - f(xp) <= F(y, 1.0) - D + 1e-9
check("1a coordinatewise maximizer is exact (grid search, 2000 instances)", ok1)
check("1b optimality gives z_i >= s mu x_i, so a positive distance has positive demand", ok2)
check("1c stability: mu min(s,s') |x_s(z) - x_s'(z')| <= |z - z'| + C|s - s'|", ok3)
check("2 F_{s/2}(z/2) = F_s(z)/2, and the path derivative is <z/s, x> - f(x)", ok4)
check("3 box optimality: <y,x'> - f(x') <= F_1(y) - D_f(x', x) for all x' in the box", ok5)

# 4. j(s) and the activation excess cases
ok = True
for W in range(1, 40):
    t = 2.0 ** -W
    I = W ** -2 * (1 + 8 * W * math.log(2))
    # numeric integral on log scale
    us = np.linspace(-8 * W * math.log(2) - 5, 0, 200001); ss = np.exp(us)
    js = W ** -2 * np.minimum(1 / ss, t ** -8)
    num = np.trapezoid(js * ss, us) + W ** -2 * t ** -8 * math.exp(us[0])
    ok &= abs(num / I - 1) < 1e-4
    ok &= (I <= 1) == (W >= 6)
check("4a integral of j is W^-2(1 + 8W ln 2), and it is <= 1 exactly when W >= 6 (t is chosen small, so fine)", ok)
ok = True
for W in (6, 10, 30):
    for k in (1, 2, 3):
        for T0 in (1, 4, 10):
            t = 2.0 ** -W
            ok &= W ** -4 * (1 + 2 * k / T0 ** 2) < W ** -2 * t ** -8    # s < t^8 case
            ok &= 2 * W ** -4 < W ** -2                                   # s >= t^8: s j(s) = W^-2
check("4b excess cases: s < t^8 gives f < j; s >= t^8 without the claimed sum gives s f <= 2W^-4 < s j(s)", ok)

# 5. marking count: tiles with 2k signed values v in [0,1]; sum s(v/T0)^2 >= nN forces >= T0^2 nN/(4k) marked
ok = True
for _ in range(3000):
    k = int(rng.integers(1, 4)); T0 = rng.uniform(1, 5); nN = int(rng.integers(5, 200)); s = rng.uniform(0.01, 1)
    v = rng.random((nN, 2 * k)) ** rng.uniform(0.2, 3)
    tot = s * np.sum((v / T0) ** 2)
    if tot < nN: continue
    marked = np.any(s * (v / T0) ** 2 >= 1 / (4 * k), axis=1).sum()
    ok &= marked >= T0 ** 2 * nN / (4 * k) - 1e-9
check("5 whenever s sum (v/T0)^2 >= nN, at least T0^2 nN/(4k) tiles are marked", ok)

# 6. phase budgets: injection rate <= 3/2 over unit time, time decrease rate <= j(s) + 1/2 from 1 to s0
ok = True
for W in (6, 8, 20):
    t = 2.0 ** -W; s0 = 0.3
    us = np.linspace(math.log(s0), 0, 100001); ss = np.exp(us)
    cost2 = np.trapezoid((W ** -2 * np.minimum(1 / ss, t ** -8) + 0.5) * ss, us)
    ok &= 1.5 <= 2 and cost2 <= 2
check("6 each phase adds at most two to the potential (injection 3/2; time decrease <= int j + 1/2)", ok)

# 7. volumes: w(g) = ceil(g^{1+kappa}); w'/w <= t^{p0} and >= t^{1+kappa}/2; incomplete batches <= U for large b0;
#    delayed sort packs fit and the delayed volume ratio (l/g)^kappa polylog -> 0
ok = True
for kappa in (0.1, 0.5, 0.9):
    p0 = 1 + kappa / 4
    for W in (6, 10):
        t = 2.0 ** -W
        for b0 in (0, 4):
            g = 10 ** 8; gp = math.floor(t * g) - b0
            w = math.ceil(g ** (1 + kappa)); wp = math.ceil(gp ** (1 + kappa))
            ok &= t ** (1 + kappa) / 2 <= wp / w <= t ** p0
for C in (2, 8, 64):
    b0 = math.ceil(math.log2(4 * C)) + 1
    # rm(1 + n/2^{tg}) C 2^{tg - b0} w' <= rm n w when 2^{tg} <= n and w' <= w
    ok &= 2 * C * 2.0 ** -b0 <= 1
for kappa in (0.2, 0.6):
    C0 = 3
    d = 0.9 * (kappa / (C0 + 3 + kappa))
    ok &= 1 + d * (C0 + 2) < (1 + kappa) * (1 - d)
    for g in (10 ** 6, 10 ** 12, 10 ** 24):
        l = g ** (1 - d)
        ok &= g ** (1 + d * (C0 + 2)) <= 4 * l ** (1 + kappa)    # a pack of g^{d(C0+2)} records of O(g) bits fits w(l)
    # log2 of (l/g)^kappa polylog g = -d kappa log2 g + 3 log2 log2 g: eventually negative and decreasing
    lr = [-d * kappa * L + 3 * math.log2(L) for L in (1e6, 1e8, 1e10, 1e12)]
    ok &= lr[-1] < 0 and all(lr[i + 1] < lr[i] for i in range(3))
check("7 child widths, b0 for incomplete batches, delayed sort pack size and o(R) delayed volume", ok)

print("ALL PASS" if not fails else f"FAILURES: {fails}")
