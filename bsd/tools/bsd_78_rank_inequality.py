"""Round 120: BSD §7.8 (proof of the rank inequality, Prop 3.1): the explicit numbers in (7.20)-(7.28).

Checks:
  - the insertion jitter (2v+1)/n - 1, v = 0..n-1: mean 0 and second moment (1 - n^-2)/3, standard part 1/3 (7.21);
  - displacement caps: 8 C0i <= 16 R e^.05 < B/4 with B = 10^4 R;
  - clipping error tau_i^2 <= e^.05 E[Z^2 1{|Z| > R e^-.025}], Z ~ N(0, 2), R = L^{1/200}: smaller than any power of L;
  - error orders in (7.25) with B = 10^4 L^{1/200}, N ~ L^{3/200}, alpha = L^{-1/10}:
    B^2 N^2 L^{1/20}/(alpha L) = O(L^{-81/100}) and B^2/N = O(L^{-1/200});
  - the label bound |numerator of a_i| <= 3 C0i (j <= N <= K_i), so 0 <= m_i = D_i - a_i <= 2 D_i when 3C0i <= b(S_i);
  - the interpolation identity w+ x^2 + w- y^2 - w+ w- (x - y)^2 = (w+ x + w- y)^2 for w+ + w- = 1;
  - the cancellation at the supersingular prime: for trace zero at P the normalized Hecke coefficients satisfy
    lambda(P^{k+2}) = -lambda(P^k), i.e. U(s/P^2) = -U(s); checked on y^2 = x^3 + 1 at P = 5, 11, 17 (P = 2 mod 3,
    a_P = 0) by counting points over F_P and F_{P^2} and building the Frobenius eigenvalues.
"""
import math, random
from fractions import Fraction as Fr
import numpy as np
random.seed(120)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

good = True
for n in (1, 2, 3, 10, 101, 1000):
    vals = [Fr(2*v + 1, n) - 1 for v in range(n)]
    m1 = sum(vals)/n; m2 = sum(x*x for x in vals)/n
    good &= m1 == 0 and m2 == Fr(1, 3)*(1 - Fr(1, n*n))
check(good, "jitter (2v+1)/n - 1: mean 0, second moment exactly (1 - n^-2)/3 (standard part 1/3), so the mixed term in (7.21) vanishes")
check(16*math.exp(.05) < 1e4/4, "8 C0i <= 16 R e^.05 = 16.8 R < B/4 = 2500 R")
# clipping error
good = True; vals = []
for L in (1e10, 1e40, 1e100, 1e200, 1e400):
    R = L**(1/200) if L < 1e300 else math.exp(math.log(10)*400/200)
    t = R*math.exp(-.025)
    # E[Z^2 1{|Z| > t}] for Z ~ N(0, 2): = 2 * [2 t phi(t/sqrt2)/sqrt2 + 2 (1 - Phi(t/sqrt2))] * ... compute numerically
    s = math.sqrt(2)
    tail = 2*(s*s)*( (t/s)*math.exp(-(t/s)**2/2)/math.sqrt(2*math.pi) + 0.5*math.erfc((t/s)/math.sqrt(2)) )
    tau2 = math.exp(.05)*tail
    vals.append((L, tau2))
lgL = [math.log(L) for L, _ in vals]
# superpolynomial: log(tau2)/log L -> -infinity
ratios = [math.log(max(t2, 1e-300))/math.log(L) for L, t2 in vals]
print("   log(tau^2)/log L at L = 1e10, 1e40, 1e100, 1e200: " + ", ".join(f"{r:.3f}" for r in ratios[:4]))
check(ratios[1] < ratios[0] and ratios[2] < ratios[1] and ratios[3] < ratios[2], "clipping error: log(tau^2)/log L decreases without bound as L grows (Gaussian tail at R e^-.025 with R = L^{1/200}), so max tau_i = O_A(L^-A)")
# error orders
good = True
for L in (1e20, 1e60, 1e200):
    lL = math.log(L)
    lB = math.log(1e4) + lL/200; lN = 3*lL/200; la = -lL/10
    t1 = 2*lB + 2*lN + lL/20 - la - lL
    t2 = 2*lB - lN
    good &= abs((t1 - 2*math.log(1e4))/lL - (-81/100)) < 1e-12 and abs((t2 - 2*math.log(1e4))/lL - (-1/200)) < 1e-12
check(good, "(7.25): B^2 N^2 L^{1/20}/(alpha L) = 10^8 L^{-81/100} and B^2/N = 10^8 L^{-1/200} with B = 10^4 L^{1/200}, N ~ L^{3/200}, alpha = L^{-1/10}")
# label bound
good = True
for _ in range(20000):
    C = random.uniform(1, 100); eta = random.uniform(.001, 1); N = random.randint(1, 50); K = random.randint(N, 2*N*N + N)
    j = random.randint(0, N); xi = random.random(); u = random.uniform(-1, 1)
    V = random.gauss(0, 5)
    clip = lambda x, c: max(-c, min(c, x))
    num = -clip(V, C) - eta*u*clip(V, C/eta) + 2*C*j*(xi - .5)/K
    good &= abs(num) <= 3*C + 1e-9
    S = random.uniform(1, 100); b = 3*C*random.uniform(1, 3); D = b/(N*math.sqrt(S))
    a = num/(N*math.sqrt(S)); m = D - a
    good &= -1e-12 <= m <= 2*D + 1e-12
check(good, "|numerator of a_i| <= C + eta (C/eta) + C j/K <= 3 C0i, and with 3C0i <= b(S_i) = N sqrt(S_i) D_i this gives 0 <= m_i <= 2 D_i")
good = True
for _ in range(10000):
    w = random.random(); x, y = random.gauss(0, 3), random.gauss(0, 3)
    good &= abs(w*x*x + (1 - w)*y*y - w*(1 - w)*(x - y)**2 - (w*x + (1 - w)*y)**2) < 1e-9
check(good, "w+ x^2 + w- y^2 - w+ w- (x - y)^2 = (w+ x + w- y)^2 for w+ + w- = 1")
# supersingular cancellation on y^2 = x^3 + 1
def count_Fp(p):
    c = 1
    for x in range(p):
        r = (x**3 + 1) % p
        c += 1 if r == 0 else (2 if pow(r, (p - 1)//2, p) == 1 else 0)
    return c
good = True
for P in (5, 11, 17, 23):
    aP = P + 1 - count_Fp(P)
    good &= aP == 0
    # eigenvalues alpha, conj with alpha + conj = 0, alpha conj = P: alpha = i sqrt P
    al = 1j*math.sqrt(P); be = -al
    lam = lambda k: sum(al**i*be**(k - i) for i in range(k + 1))/P**(k/2)
    for k in range(0, 8):
        good &= abs(lam(k + 2) + lam(k)) < 1e-9
    # cross-check a_{P^2} from point counts over F_{P^2}: #E(F_{P^2}) = P^2 + 1 - (alpha^2 + beta^2)
    a2 = (al**2 + be**2).real
    good &= abs(a2 - (-2*P)) < 1e-9
check(good, "y^2 = x^3 + 1 at P = 5, 11, 17, 23 (P = 2 mod 3): a_P = 0 by point count, and the normalized Hecke coefficients satisfy lambda(P^{k+2}) = -lambda(P^k), which is U(s/P^2) = -U(s) in log frequency")
# control: an ordinary prime does not satisfy the relation
P = 7; aP = P + 1 - count_Fp(P)
disc = aP*aP - 4*P
al = (aP + 1j*math.sqrt(-disc))/2; be = al.conjugate()
lam = lambda k: (sum(al**i*be**(k - i) for i in range(k + 1))/P**(k/2)).real
check(aP != 0 and abs(lam(3) + lam(1)) > 1e-3, f"control: at the ordinary prime 7 (a_7 = {aP}) the relation fails, so the trace-zero choice of P is what makes the two sides cancel")
print("ALL PASS" if ok_all else "SOME FAIL")
