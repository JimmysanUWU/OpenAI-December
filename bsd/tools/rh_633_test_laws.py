#!/usr/bin/env python3
"""Round 79: RH §§6.33-6.34 (recovering the law of a test score, then pair laws), the computable steps.

 R1. V int_u^{u+1/V} t(s) ds = E t(u + U/V), U uniform: iterating (6.126) D times gives (6.127),
     B^D t_0(., u)(z) >= e^{-z} Pr{u + sum U_i/V_i < 1} when t_D(z, s) = e^{-z} 1{s < 1}  (B = tail integral in z);
     checked by Monte Carlo with B^D e^{-z} = e^{-z};
 R2. (6.128): with V_0 = h(1 - e^{-l})/(Wd) and V_i = B_i/R, Pr{u + U_0/V_0 + sum U_i/V_i < 1} = V_0 E(1 - u - sum U_i R/B_i)_+,
     and the original upper tail has coefficient l h/(W d): ratio (1 - e^{-l})/l; subdivision of the band makes it -> 1;
 R3. calls: (xi + eta - a)_+ >= (xi - a)_+ + (eta - a)_+ for xi, eta, a >= 0; 2 int_0^inf (s - a)_+ da = (s_+)^2;
     E(X-Y)^2 + E(X+Y)^2 = 2EX^2 + 2EY^2, so two one-sided inequalities with matching marginals are equalities;
 R4. Lemma 6.135's Chebyshev step: a gap with slack eta has mass <= E(score difference)^2 / eta^2.
"""
import math, random
random.seed(79)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# R1 + R2
good = True; rep = []
for _ in range(6):
    D = random.randint(2, 4); l = random.uniform(0.2, 3); h = random.uniform(0.2, 1); Wd = random.uniform(1, 3)
    V0 = h * (1 - math.exp(-l)) / Wd; R = 1.0; Bs = [random.uniform(0.3, 2) for _ in range(D - 1)]
    Vs = [V0] + [b / R for b in Bs]
    u = random.uniform(0, 0.5)
    n = 200000
    prob = sum(1 for _ in range(n) if u + sum(random.random() / V for V in Vs) < 1) / n
    pos = sum(max(0.0, 1 - u - sum(random.random() * R / b for b in Bs)) for _ in range(n)) / n
    pred = V0 * pos
    orig = (l * h / Wd) * pos
    rep.append((round(prob, 4), round(pred, 4)))
    if abs(prob - pred) > 0.004: good = False
    if abs(pred / orig - (1 - math.exp(-l)) / l) > 1e-9: good = False
check("R1/R2: Pr{u + sum U_i/V_i < 1} = V_0 E(1 - u - sum U_i R/B_i)_+ (MC %s); ratio to the original tail (1-e^-l)/l" % rep, good)
good = all(abs(k * (1 - math.exp(-l / k)) / l - 1) < l / k for l in [0.5, 2, 5] for k in [10, 100, 1000])
check("R2: subdividing the band into k parts makes the factor (1 - e^{-l/k})/(l/k) -> 1", good)
# R1: B (tail integral) fixes e^{-z}, so B^D e^{-z} = e^{-z}
zs = [k * 0.001 for k in range(0, 20001)]
f = [math.exp(-z) for z in zs]
for _ in range(3):
    g = [0.0] * len(zs); acc = math.exp(-zs[-1])
    for k in range(len(zs) - 1, -1, -1):
        if k < len(zs) - 1: acc += 0.5 * (f[k] + f[k + 1]) * 0.001
        g[k] = acc
    f = g
check("R1: B^3 e^{-z} = e^{-z} (max rel. err %.1e)" % max(abs(f[k] / math.exp(-zs[k]) - 1) for k in range(0, 15000, 500)),
      max(abs(f[k] / math.exp(-zs[k]) - 1) for k in range(0, 15000, 500)) < 1e-5)
# R3
good = True
for _ in range(20000):
    xi, eta, a = random.uniform(0, 3), random.uniform(0, 3), random.uniform(0, 3)
    if max(0, xi + eta - a) < max(0, xi - a) + max(0, eta - a) - 1e-12: good = False
    s = random.uniform(-3, 3)
    integral = sum(max(0.0, s - (k + 0.5) * 0.001) for k in range(0, 4000)) * 0.001 * 2
    if abs(integral - max(0, s) ** 2) > 1e-5: good = False
    if _ > 200: break
for _ in range(2000):
    X = [random.gauss(0, 1) for _ in range(50)]; Y = [random.gauss(0, 1) for _ in range(50)]
    lhs = sum((x - y) ** 2 + (x + y) ** 2 for x, y in zip(X, Y)); rhs = sum(2 * x * x + 2 * y * y for x, y in zip(X, Y))
    if abs(lhs - rhs) > 1e-9: good = False
check("R3: call superadditivity, 2 int (s-a)_+ da = s_+^2, and the parallelogram identity forcing equality", good)
# R4
good = True
for _ in range(200):
    n = 20000; eta = random.uniform(0.1, 1)
    d = [random.gauss(0, random.uniform(0.01, 0.5)) for _ in range(n)]
    mass = sum(1 for x in d if x > eta) / n
    if mass > sum(x * x for x in d) / n / eta ** 2 + 1e-12: good = False
check("R4: gap with slack eta <= E(difference^2)/eta^2", good)
print("ALL PASS" if ok else "SOME FAIL")
