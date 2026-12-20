#!/usr/bin/env python3
"""Round 88: Sha paper §§26.7-26.8 (expanding one path at two centers; the charged reading)."""
import math, random, sys
random.seed(88)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c

# (26.10) V_p: substitution X -> X + p modulo p^Hp lowers the degree of a monomial by < Hp, and V_p, V_p^-1 are
# integral (binomial formula with p and -p)
p = 7
good = True; tight = 0
for m in range(0, 30):
    for Hp in range(1, 12):
        surv = [i for i in range(m+1) if (math.comb(m, i)*p**(m - i)) % p**Hp]
        if surv: good &= m - min(surv) <= Hp - 1
        if surv and m - min(surv) == Hp - 1: tight += 1
check(good and tight > 0, "V_p modulo p^Hp lowers the degree of a monomial by at most Hp - 1 (text: at most Hp; "
      "one generous, as for Lemma 24.14)")
k = 8
Vp = [[math.comb(j, i)*p**(j - i) if i <= j else 0 for j in range(k)] for i in range(k)]
Vm = [[math.comb(j, i)*(-p)**(j - i) if i <= j else 0 for j in range(k)] for i in range(k)]
prod = [[sum(Vp[i][t]*Vm[t][j] for t in range(k)) for j in range(k)] for i in range(k)]
check(prod == [[int(i == j) for j in range(k)] for i in range(k)], "V_p and V_p^-1 = V_{-p} are integral and inverse")

# midpoint argument: rho 1-Lipschitz, d(rho H, rho F) close to d(H, F) => rho(mid) close to mid(rho H, rho F)
worst = 0
for trial in range(3000):
    H = [random.gauss(0, 1) for _ in range(3)]; F = [random.gauss(0, 1) for _ in range(3)]
    # a random contraction of R^3: scaled rotation plus a projection-like shrink in a random direction
    a = random.uniform(0.9, 1.0)
    u = [random.gauss(0, 1) for _ in range(3)]; nu = math.sqrt(sum(x*x for x in u)); u = [x/nu for x in u]
    sft = random.uniform(0, 1)
    def rho(v):
        c = sum(x*y for x, y in zip(v, u))
        return [a*(x - sft*c*y) for x, y in zip(v, u)]
    d = lambda x, y: math.sqrt(sum((s - t)**2 for s, t in zip(x, y)))
    mid = [(x + y)/2 for x, y in zip(H, F)]
    rmid = rho(mid); mr = [(x + y)/2 for x, y in zip(rho(H), rho(F))]
    lhs = d(rmid, mr)**2; rhs = .25*(d(H, F)**2 - d(rho(H), rho(F))**2)
    worst = max(worst, lhs - rhs)
check(worst <= 1e-12, "§26.8 midpoint step: d(rho(mid), mid(rho H, rho F))^2 <= (d(H,F)^2 - d(rho H, rho F)^2)/4 "
      "for random linear contractions of R^3 (the CAT(0) argument, Euclidean case)")

# depth: power costs differing by >= 5 s P give depth (5 e^{-.1} - 1) P > P
check(5*math.exp(-.1) - 1 > 1, f"Hx ∩ Ax' = 0 step: depth factor 5e^-.1 - 1 = {5*math.exp(-.1) - 1:.3f} > 1")
# Gaussian mass between thresholds 5/L and 6/L apart is O(1/L) (variance H(a_v)/h ~ 1)
for var in (0.5, 1.0, 2.0):
    mx = max((math.erf((x + 6e-3)/math.sqrt(2*var)) - math.erf(x/math.sqrt(2*var)))/2 for x in [i/100 - 3 for i in range(600)])
    check(mx <= 6e-3/math.sqrt(2*math.pi*var) + 1e-12, f"mass of a window 6/L (L = 1000) at variance {var}: {mx:.2e} = O(1/L)")
# (26.12): b_S/(f P mu) with b_S <= s L^4 (Assumption 26.1), mu = .1 s, f = P^-.4  ->  10 L^4 / P^.6
for Pv in (1e3, 1e6, 1e12):
    L = math.log(Pv); s = 1.0
    val = s*L**4/(Pv**-.4*Pv*.1*s)
    check(abs(val - 10*L**4/Pv**.6) < 1e-9*val, f"(26.12) at P = {Pv:g}: b_S/(f P mu) = 10 L^4/P^.6 = {val:.3g}")
# layer cake: integral over x of Pr(1{F+ >= x} != 1{-F- >= x}) on [-C, C] = E|clip(F+) - clip(-F-)|
C = 3.0; n = 20000
Fp = [random.gauss(0, 1) for _ in range(n)]
Fm = [-(x + random.gauss(0, 0.05)) for x in Fp]   # nearly opposite
clip = lambda v: max(-C, min(C, v))
lhs = sum(abs(clip(a) - clip(-b)) for a, b in zip(Fp, Fm))/n
xs = [-C + (i + .5)*(2*C/600) for i in range(600)]
rhs = sum(sum((a >= x) != (-b >= x) for a, b in zip(Fp, Fm))/n for x in xs)*(2*C/600)
check(abs(lhs - rhs) < 5e-3, f"layer cake: integrated indicator disagreement {rhs:.4f} = E|clip F+ - clip(-F-)| "
      f"{lhs:.4f}, so vanishing disagreement gives a vanishing norm of F+ + F-")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
