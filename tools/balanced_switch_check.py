"""Round 90: trunk attack on AC section B9 (L3675-3784), the comparison with local
functionals and lem:balanced, whose error C sqrt(log D / B) feeds the C' sqrt(n)
bound of section B10 (round 89).

 1 Upper comparison: two branches of Frobenius norm sqrt(D) give at most
   lambda log sqrt(2D); after the hub subtraction (lambda/2) log D the error is
   (lambda/2) log 2, which vanishes only because lambda = B^{-1/2} -> 0.
 2 Bridge margin: g log_2(D) logcosh(lambda log 2 / g) <= lambda^2 log D log 2/(2g)
   (logcosh x <= x^2/2), and the total O(g + lambda^2 log D / g) is minimized at
   g = lambda sqrt(log D), giving 2 lambda sqrt(log D) = 2 sqrt(log D / B).
   Control: a fixed g leaves an error that does not vanish as B grows.
 3 Scaling to n registers: with total bit width log_2 D = n b(B) and b(B) <= c B,
   sqrt(log D / B) <= sqrt(c n log 2), the sqrt(n) growth that B10 uses, uniform in B.
 4 Support realization (L3762-3775): for laws mu_B -> mu weakly and a support point
   x of mu, choosing at each B the largest m <= B whose 1/m-neighbourhood of x has
   positive mu_B-mass gives m(B) -> infinity (simulated with discrete laws whose
   atoms converge, an ordinary limit standing in for the ultrafilter).
"""
import math
import random

random.seed(90)
OK = True


def report(name, ok):
    global OK
    OK = OK and ok
    print(("PASS " if ok else "FAIL ") + name)


# ---------- 1 upper comparison ----------
ok1 = True
errs = []
for B in (10 ** 2, 10 ** 4, 10 ** 8):
    lam = B ** -0.5
    for D in (2, 2 ** 20, 2 ** 200):
        val = lam * math.log(math.sqrt(2 * D))
        ok1 &= abs(val - lam / 2 * math.log(D) - lam / 2 * math.log(2)) < 1e-12
    errs.append(lam / 2 * math.log(2))
ok1 &= errs[0] > errs[1] > errs[2] and errs[2] < 1e-4
report("1 hub-subtracted upper error is (lambda/2) log 2: %s, vanishing with B" % ["%.1e" % e for e in errs], ok1)

# ---------- 2 bridge margin and choice of g ----------
ok2 = True
for _ in range(3000):
    lam = 10 ** -random.uniform(0.5, 5)
    logD = random.uniform(0.1, 1e4)
    g = 10 ** random.uniform(-6, 1)
    x = lam * math.log(2) / g
    ax = abs(x)
    lc = ax * ax / 2 - ax ** 4 / 12 if ax < 1e-3 else ax + math.log1p(math.exp(-2 * ax)) - math.log(2)
    lhs = g * (logD / math.log(2)) * lc
    rhs = lam ** 2 * logD * math.log(2) / (2 * g)
    ok2 &= lhs <= rhs * (1 + 1e-9) + 1e-300
for B in (10 ** 2, 10 ** 6):
    lam = B ** -0.5
    logD = 37.0
    gs = [lam * math.sqrt(logD) * t for t in (0.25, 0.5, 1, 2, 4)]
    tot = [g + lam ** 2 * logD / g for g in gs]
    ok2 &= min(range(5), key=lambda i: tot[i]) == 2
    ok2 &= abs(tot[2] - 2 * math.sqrt(logD / B)) < 1e-12
fixed = [0.1 + B ** -1.0 * 37.0 / 0.1 for B in (10 ** 2, 10 ** 6, 10 ** 12)]
ok2 &= min(fixed) > 0.09
report("2 logcosh margin bound; g = lambda sqrt(log D) gives 2 sqrt(log D / B); fixed g = 0.1 stalls at %.3f" % fixed[-1], ok2)

# ---------- 3 n registers ----------
ok3 = True
for c in (0.1, 1.0):
    for n in (1, 4, 16, 64):
        vals = []
        for B in (10, 10 ** 3, 10 ** 6):
            b = int(c * B)
            logD = n * b * math.log(2)
            vals.append(math.sqrt(logD / B))
        ok3 &= max(vals) <= math.sqrt(c * n * math.log(2)) + 1e-12
report("3 sqrt(log D / B) <= sqrt(c n log 2) uniformly in B: the sqrt(n) of section B10", ok3)

# ---------- 4 support realization ----------
ok4 = True
for _ in range(50):
    x = random.uniform(-1, 1)
    others = [random.uniform(-1, 1) for _ in range(3)]
    ms = []
    for B in range(1, 2000, 37):
        atom = x + random.choice((-1, 1)) / (B + 1) ** 0.7  # atoms converge to x
        support = [atom] + [o + 1 / (B + 1) for o in others]
        feasible = [m for m in range(1, B + 1) if any(abs(s - x) < 1 / m for s in support)]
        ms.append(max(feasible) if feasible else 0)
    ok4 &= ms[-1] > 50
report("4 largest feasible m tends to infinity along B", ok4)

print("ALL PASS" if OK else "SOME FAIL")
