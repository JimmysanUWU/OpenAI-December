"""Round 223: RH §3.6.11 (a lower bound for the excess from Dedekind zeta zeros): the two-profile explicit formula
(Defs 3.131-3.133), Example 3.134 and the diagonal term, for A = Q with the first 1500 zeros of zeta.
For profiles D, E on r > 0: M_D(s) = int D(r) r^-s dr/r, B(D,E) = sum_rho M_D(1 - rho) M_E(rho),
P(D,E) = l_D mu_E + l_E mu_D with l = M(0), mu = M(1), and J(D,E;x) = int D(r) E(r/x)/(r/x) dr/r. The text's
residue computation gives, for A = Q (one real place, |Delta| = 1),
  B - P = Arch(D,E) + Arch(E,D) - sum_n Lambda(n) [J(D,E;1/n) + J(E,D;1/n)],
  Arch(D,E) = (1/2pi) int [-(1/2) log pi + (1/2) psi(1/4 + it/2)] M_D(1/2+it) M_E(1/2-it) dt.
Checks:
 1. the identity on the zeros for three pairs of tent profiles in log r: one whose bands are related by the ratio 2
    (the n = 2 term), one by 4 (a prime power, Lambda(4) = log 2), and one with no integer ratio (no Euler term);
 2. control: dropping the Euler term breaks the identity for the first two pairs;
 3. Example 3.134: D = 1_(1, 3/2), E = 1_(3, 9/2): J(D,E;1/3) = 1/9, so the p = 3 term is -(log 3)/9; also
    J(D,E;1/4) = 1/36 (the p = 2, j = 2 term, which the example does not mention but which is there), and
    J(D,E;1/2) = J(E,D;x) = 0 for x <= 1;
 4. separated frequencies: if every frequency of E is at least twice every frequency of D, then J(D,E;x) = 0 for
    x > 1/2, J(E,D;x) = 0 for x <= 1, and int J(D,E;x) dx/x = l_D mu_E;
 5. the diagonal term: for a band with inverse endpoints u > v and mu = u - v, J(D,D;x)/x = (u - v/x)_+ on (0, 1], and
    int_0^1 (mu - J/x)/(1 - x) dx = f(u) - f(v) - f(mu) with f(z) = z log z.
"""
import cmath, math, sys
import mpmath as mp
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
zeros = [float(x) for x in open(sys.argv[1])]
def M_tent(s, c, w):  # profile = tent in u = log r, centre c, half-width w
    if abs(s) < 1e-12: return w
    return cmath.exp(-s*c) * 2*(cmath.cosh(w*s) - 1)/(w*s*s)
def tent(r, c, w): return max(0.0, 1 - abs(math.log(r) - c)/w)
def repsi(t):
    z = complex(0.25, t/2)
    if abs(z) < 10: return complex(mp.digamma(mp.mpc(0.25, t/2)))
    return cmath.log(z) - 1/(2*z) - 1/(12*z*z) + 1/(120*z**4)
def arch(D, E, T=400.0, n=40000):
    h = 2*T/n; tot = 0
    for i in range(n + 1):
        t = -T + i*h; wgt = 1 if i in (0, n) else (4 if i % 2 else 2)
        G = -0.5*math.log(math.pi) + 0.5*repsi(t)
        tot += wgt * G * M_tent(complex(0.5, t), *D) * M_tent(complex(0.5, -t), *E)
    return (tot * h/3 / (2*math.pi))
def J(D, E, x, prof=tent, n=6000):
    lo, hi = math.exp(D[0] - D[1]), math.exp(D[0] + D[1])
    us = [math.log(lo) + (math.log(hi) - math.log(lo))*i/n for i in range(n + 1)]; tot = 0
    for i, u in enumerate(us):
        r = math.exp(u); wgt = 1 if i in (0, n) else (4 if i % 2 else 2)
        tot += wgt * prof(r, *D) * prof(r/x, *E) / (r/x)
    return tot * (us[1] - us[0]) / 3
def mangoldt(n):
    for p in range(2, n + 1):
        if n % p == 0:
            m = n
            while m % p == 0: m //= p
            return math.log(p) if m == 1 else 0.0
    return 0.0
def B(D, E):
    s = 0
    for g in zeros:
        for gg in (g, -g):
            rho = complex(0.5, gg); s += M_tent(1 - rho, *D) * M_tent(rho, *E)
    return s
def P(D, E): return M_tent(0, *D) * M_tent(1, *E) + M_tent(0, *E) * M_tent(1, *D)
pairs = {"ratio 2": ((0.15, 0.12), (0.15 + math.log(2), 0.12)), "ratio 4": ((0.1, 0.08), (0.1 + math.log(4), 0.08)),
         "no integer ratio": ((0.2, 0.1), (0.2 + math.log(1.6), 0.1))}
ok1 = True; ok2 = True; info = []
for name, (D, E) in pairs.items():
    lhs = B(D, E) - P(D, E)
    euler = sum(mangoldt(n) * (J(D, E, 1/n) + J(E, D, 1/n)) for n in range(2, 12))
    rhs = arch(D, E) + arch(E, D) - euler
    err = abs(lhs - rhs); ok1 &= err < 2e-4
    if name != "no integer ratio": ok2 &= abs(lhs - (rhs + euler)) > 50 * err
    else: ok1 &= abs(euler) < 1e-12
    info.append(f"{name}: B-P = {lhs.real:+.5f}, formula {rhs.real:+.5f}, Euler {euler:.5f}")
check("1. two-profile explicit formula on 1500 zeros (three pairs)", ok1, "; ".join(info))
check("2. control: without the Euler term the ratio-2 and ratio-4 pairs fail", ok2)
ind = lambda r, a, b: 1.0 if a < r < b else 0.0
def Jind(Db, Eb, x, n=200000):
    a, b = Db; tot = 0; h = (b - a)/n
    for i in range(n):
        r = a + (i + 0.5)*h; tot += ind(r/x, *Eb) / (r/x) / r * h
    return tot
j3 = Jind((1, 1.5), (3, 4.5), 1/3); j4 = Jind((1, 1.5), (3, 4.5), 1/4); j2 = Jind((1, 1.5), (3, 4.5), 1/2)
jr = max(Jind((3, 4.5), (1, 1.5), x) for x in (1, 0.5, 1/3, 0.25))
check("3. Example 3.134: J(D,E;1/3) = 1/9 (term -log3/9); J(D,E;1/4) = 1/36 also contributes; J(D,E;1/2) = 0 = J(E,D;x<=1)",
      abs(j3 - 1/9) < 1e-5 and abs(j4 - 1/36) < 1e-5 and j2 < 1e-9 and jr < 1e-9, f"(J(1/3) = {j3:.6f}, J(1/4) = {j4:.6f})")
Db, Eb = (1, 1.4), (2.9, 3.6)
ok4 = all(Jind(Db, Eb, x) == 0 for x in (0.51, 0.7, 1.0)) and all(Jind(Eb, Db, x) == 0 for x in (1.0, 0.5, 0.2))
xs = [math.exp(-6 + 6*i/3000) for i in range(3001)]
intJ = sum((math.log(xs[i+1]) - math.log(xs[i])) * Jind(Db, Eb, xs[i], 2000) for i in range(3000))
lD = math.log(1.4); muE = 1/2.9 - 1/3.6
check("4. separated frequencies: J vanishes as stated and int J(D,E;x) dx/x = l_D mu_E", ok4 and abs(intJ - lD*muE) < 2e-3*lD*muE, f"({intJ:.6f} vs {lD*muE:.6f})")
ok5 = True
for a, b in [(1, 1.5), (2, 3.5), (0.6, 1.1)]:
    u, vv = 1/a, 1/b; mu = u - vv
    for x in (0.3, 0.6, 0.9, 1.0):
        ok5 &= abs(Jind((a, b), (a, b), x, 20000)/x - max(0.0, u - vv/x)) < 1e-3
    f = lambda z: z*math.log(z)
    g = lambda x: mu if x <= 0 else (vv if x >= 1 else (mu - max(0.0, u - vv/x)) / (1 - x))   # limits at the ends
    val = mp.quad(lambda x: g(float(x)), [0, vv/u, 1])
    ok5 &= abs(float(val) - (f(u) - f(vv) - f(mu))) < 1e-8
check("5. diagonal term: J(D,D;x)/x = (u - v/x)_+ and int_0^1 (mu - J/x)/(1 - x) dx = f(u) - f(v) - f(mu)", ok5)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
