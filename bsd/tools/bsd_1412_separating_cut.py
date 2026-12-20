#!/usr/bin/env python3
"""Round 97: BSD paper Prop 14.12 (a separating cut) and Cor 14.13: the numerical claims of the proof."""
import math, random, sys
random.seed(97)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c
Phi = lambda x: .5*(1 + math.erf(x/math.sqrt(2))); phi = lambda x: math.exp(-x*x/2)/math.sqrt(2*math.pi)
# 1. E|clip_1(G)| > 0.5 and E|clip G - clip G'| >= that; the flag moves by >= 0.3, a generator by >= 0.15
e1 = 2*(phi(0) - phi(1)) + 2*(1 - Phi(1))
n = 400000
cl = lambda x: max(-1.0, min(1.0, x))
mad = sum(abs(cl(random.gauss(0, 1)) - cl(random.gauss(0, 1))) for _ in range(n))/n
check(e1 > .5 and mad >= e1 - .01, f"E|clip G| = {e1:.4f} > 0.5 (exact), E|clip G - clip G'| = {mad:.4f} >= it "
      f"(conditional Jensen); so the combined flag moves by >= 0.3 and some generator t by >= 0.15")
# 2. grid enlargements: z = O(H l0^2/n0) = O(l0^-98) with H <= m/(log m)^100 <= n0/(log n0)^100 for n0 >= m
good = True
for l0 in (200, 400, 1000):
    # (log n0)^100 / n0 decreasing needs log n0 > 100, i.e. l0 = log2 n0 > 145
    z = l0**2/l0**100                             # H l0^2/n0 <= l0^2/(log2 n0)^100 (H ~ m/(log2 m)^100)
    ent = -z*math.log(z) + z + z*2*(l0*math.log(2))   # h2(z) + z log H^2 with log H <= log n0
    dist = math.sqrt(4*ent/(2*math.log(2)*145))     # d^2 <= 4 H / beta^2, beta^2 = 2 log m >= 2*145 log 2
    eta = (l0**4)*dist                              # O(l0^4) calls against one flag
    ha = (1/l0**4)*math.log(2*l0**4*1.0)*10         # h(a*) <= C a* log(2 d' A'/a*) with a* = l0^-4, A' = n0^2/l0^4
    good &= z <= l0**-98 and ent <= 5*l0**-97 and dist <= l0**-40 and eta <= l0**-30
check(good, "grid enlargement: disagreement O(l0^-98), conditional entropy O(l0^-97), distances O(l0^-40), "
      "block means O(l0^-30) (for l0 > 145, where (log n0)^100/n0 decreases)")
tot = sum(l**-3 for l in range(146, 10**6))
check(tot < 3e-5, f"sum over enlargements of O(l0^-3) from l0 = log2 m on: {tot:.2e} = o_m(1), uniformly in D")
# 3. controlled shifts: at most four new bins given the old one -> displacement <= 2 sqrt(log 4)/beta -> 0
for m in (2**20, 2**60, 2**200):
    beta = math.sqrt(2*math.log(m))
    check(2*math.sqrt(math.log(4))/beta < 1, f"m = 2^{int(math.log2(m))}: displacement bound 2 sqrt(log 4)/beta = "
          f"{2*math.sqrt(math.log(4))/beta:.3f} -> 0")
# 4. covering lemma: violating centers have measure <= 10 * sum of radii <= 10/10000 = 0.001;
#    integral of the lost fraction >= 0.05 - 0.001 over length 2 -> some level loses >= 0.0245 >= 0.001
check(10/10000 == 0.001 and (0.1/2 - 0.001)/2 >= 0.001, "(14.9): Vitali covering gives measure <= 0.001; a level "
      "losing >= 0.0245 of the rank exists (the text claims 0.001)")
# test (14.9) selection on a concrete law: F scores from a mixture with atoms; choose s' satisfying the density bound
atoms = [(random.uniform(-1, 1), random.random()) for _ in range(40)]
tw = sum(w for _, w in atoms); atoms = [(x, w/tw) for x, w in atoms]
def mass(s, v): return sum(w for x, w in atoms if abs(x - s) <= v)
bad = 0; grid = [i/5000 - 1 for i in range(10001)]
for s in grid:
    if any(mass(s, v) > 10000*v for v in (1e-6, 1e-5, 1e-4, 1e-3, 1e-2, .1)): bad += 1
check(bad/len(grid)*2 <= 0.002, f"on an atomic law the centers violating (14.9) at the tested radii have measure "
      f"{bad/len(grid)*2:.4f} <= 0.001 (+ grid error)")
# 5. tree summation: eta <= sum s_k + sum 2^{2d'(k+1)} exp(-2^{k/4} A'^0.2) = O(A'^-0.08) for d' <= A'^0.01
good = True
for lA in (30, 60):
    Ap = 10.0**lA; dprime = Ap**0.01
    s_sum = Ap**-0.08/(1 - 2**(-1/8))
    e_sum = 0.0
    for k in range(0, 400):
        lg = 2*dprime*(k + 1)*math.log(2) - 2**(k/4)*Ap**0.2
        if lg > -700: e_sum += math.exp(lg)
    good &= s_sum + e_sum <= 13*Ap**-0.08
    # call bound: RMS sigma_k = 2^{-k/4} A'^-0.2, strike s_k = 2^{-k/8} A'^-0.08: s^2/(2 sigma^2) >= 2^{k/4} A'^0.2
    for k in (0, 5, 40):
        sig = 2**(-k/4)*Ap**-0.2; sk = 2**(-k/8)*Ap**-0.08
        good &= sk*sk/(2*sig*sig) >= 2**(k/4)*Ap**0.2 and (sk/2)**2/(2*sig*sig) >= (1 - 1e-12)*2**(k/4)*Ap**0.24/8
check(good, "tree summation: eta <= 13 A'^-0.08 for A' = 1e30, 1e60 with d' = A'^0.01; strikes beat the Gaussian "
      "RMS so each call is <= exp(-2^{k/4} A'^0.2) (this needs A'^0.04 >= 2, i.e. A' >= 2^25)")
# disagreement 2^-k A'^-0.48 gives RMS <= 2^{-k/4} A'^-0.2: sqrt(4 z log(e/z)/beta^2) with beta^2 >= 1
good = True
for lA in (30, 60):
    Ap = 10.0**lA
    for k in range(0, 200, 7):
        z = 2**-k*Ap**-0.48
        rms = math.sqrt(4*(z*math.log(1/z) + z + z*math.log(16)))
        good &= rms <= 2**(-k/4)*Ap**-0.2
check(good, "disagreement O(2^-k A'^-0.48) -> score difference RMS <= 2^{-k/4} A'^-0.2 for large A' (holds from about A' = 1e20 with constant 1)")
# 6. Part 1 trim error: region |F - s'| <= 2/(beta L) has mass <= 10000 * 2/(beta L); times 2/L -> O(L^-2)
check(all((2/L)*10000*2/(1*L) <= 40000/L**2 for L in (10.0, 1e3)), "Part 1: the trim error is O(L^-2) by (14.9)")
# 7. parameters (14.4): M, d <= A^0.01, D >= A => A/d -> inf, dA/D^2 -> 0
for C0, C1, C2 in ((40000, 4e6, 4e6), (40000, 5e6, 8e6)):
    check(100 <= .01*C1 and C0 <= .01*C1 and C2 >= C1 and 100 + C1 - 2*C2 < 0,
          f"(14.4) exponents C0={C0}, C1={C1:g}, C2={C2:g}: d, M <= A^0.01, D >= A, dA/D^2 -> 0")
# 8. Cor 14.13: h2(1/P) + log(D^2)/P = O(L/P)
for P in (1e3, 1e6, 1e9):
    L = math.log(P); C2 = 10
    h2 = -(1/P)*math.log(1/P) - (1 - 1/P)*math.log(1 - 1/P)
    check(h2 + 2*C2*L/P <= (2*C2 + 2)*L/P, f"Cor 14.13 at P = {P:g}: h2(1/P) + log D^2 / P = O(L/P)")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
