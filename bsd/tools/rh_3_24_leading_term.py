"""Round 216: RH Thm 3.24's leading term (the reduction paragraph after the statement, p. 122).
Claim: Q_I = (1/2D) sum_rho |m int_a^b' r^-rho dr/r|^2 = (1/2) m M R_K + O(m M log(2/l)), M = m(1/a - 1/b'),
R_K = log|disc K|/D, and "since the ratio of the endpoints is less than two, no prime power contributes to the
explicit formula for this sum".
Model: K = Q (D = 1, R_K = 0), zeros of zeta from mpmath (file of the first N ordinates, argument 1).
With g(u) = e^{-u/2} on [log a, log b'], F(t) = int g(u) e^{-itu} du = int_a^b' r^{-1/2-it} dr/r, h = |F|^2, and
k = autocorrelation of g (support |w| <= l), the Riemann-Weil explicit formula reads
  sum_gamma h(gamma) = h(i/2) + h(-i/2) - k(0) log pi + (1/2pi) int h(t) Re psi(1/4 + it/2) dt - 2 sum_n Lambda(n) n^-1/2 k(log n).
Checks:
 1. Plancherel: k(0) = (1/2pi) int h = 1/a - 1/b', so the discriminant term (log|d_K|/2pi) int h of the explicit
    formula for zeta_K gives (m^2/2D) log|d_K| (1/a - 1/b') = (1/2) m M R_K exactly, the stated main term.
 2. The explicit formula without prime terms agrees with the sum over the zeros (truncated at the N-th zero plus a
    density tail) for bands with l < log 2.
 3. Control: for l > log 2 (b'/a = 2.5) the formula without prime terms is off by exactly the n = 2 term (and agrees
    once it is added): this is why the band cap .61 (and .62 after enlargement) stays below log 2.
 5. The sector step's constants: for delta <= min(l, e^-3) (delta = e^{-L*} with C0 large), l <= .61, (e^{delta^9} - 1)/(1 - e^{-l}) <= 2 delta^8 (the relative
    increase in M) and the enlarged band (a e^{-delta^9}, b') keeps log length below .62.
 4. The archimedean remainder, divided by (1/a - 1/b') log(2/l), stays bounded over a in (1/2, 6), l in [.001, .61];
    divided by (1/a - 1/b') alone it grows as l -> 0 (the log(2/l) is needed).
"""
import math, sys
import mpmath as mp
mp.mp.dps = 20
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
zeros = [float(x) for x in open(sys.argv[1])]
T = zeros[-1]
import cmath
def F(t, a, b):
    s = complex(0.5, t); return (a**(-s) - b**(-s)) / s
def h(t, a, b): return abs(F(t, a, b))**2
def repsi(t):  # Re digamma(1/4 + it/2): mpmath for small t, asymptotic series beyond
    z = complex(0.25, t/2)
    if abs(z) < 10: return float(mp.re(mp.digamma(mp.mpc(0.25, t/2))))
    return (cmath.log(z) - 1/(2*z) - 1/(12*z*z) + 1/(120*z**4)).real
def _unused_hc(z, a, b):  # analytic continuation of F(z) * F(-z)~ : h(z) = F(z) * conj-symmetric partner
    s1 = mp.mpf(0.5) + 1j*z; s2 = mp.mpf(0.5) - 1j*z
    f1 = (mp.power(a, -s1) - mp.power(b, -s1)) / s1; f2 = (mp.power(a, -s2) - mp.power(b, -s2)) / s2
    return f1 * f2
def integ(f, a, b, weight_log=False):
    """int_0^inf f, f ~ (1/a + 1/b)/t^2 (times log(t/2)/1 for the digamma weight) at large t: Simpson to T0, tail analytic."""
    l = math.log(b/a); T0 = max(400.0, 60/l); n = int(T0 * max(8, 4*l)) * 2 + 2
    hstep = T0 / n; tot = f(0) + f(T0)
    for i in range(1, n): tot += (4 if i % 2 else 2) * f(i*hstep)
    tot *= hstep/3
    c = 1/a + 1/b
    tail = c / T0 if not weight_log else c * (math.log(T0/2) + 1) / T0
    return tot + tail
def kfun(w, a, b):  # k(w) = int g(v+w) g(v) dv, g = e^{-u/2} on [log a, log b]
    al, be = math.log(a), math.log(b); lo, hi = max(al, al - w), min(be, be - w)
    if hi <= lo: return 0.0
    return math.exp(-w/2) * (math.exp(-lo) - math.exp(-hi))
def arch(a, b):
    l = math.log(b/a)
    poles = 2 * l * (1/a - 1/b)                     # h(i/2) = h(-i/2) = F(i/2) F(-i/2) = l (1/a - 1/b)
    G = integ(lambda t: h(t, a, b) * repsi(t), a, b, weight_log=True) / math.pi
    return poles - kfun(0, a, b) * math.log(math.pi) + float(G)
def primes_term(a, b):
    l = math.log(b/a); s = 0.0
    for n in range(2, int(math.exp(l)) + 2):
        m = n; p = None
        for q in range(2, n + 1):
            if m % q == 0: p = q; break
        while m % p == 0: m //= p
        if m == 1: s += 2 * math.log(p) / math.sqrt(n) * kfun(math.log(n), a, b)
    return s
def zero_sum(a, b):
    s = 2 * sum(h(g, a, b) for g in zeros)                       # gamma and -gamma
    # tail beyond T: density (1/2pi) log(t/2pi), h(t) ~ (1/a + 1/b - 2 cos(t l)/sqrt(ab)) / t^2 on average (1/a + 1/b)/t^2
    tail = 2 * mp.quad(lambda t: (1/a + 1/b) / t**2 * mp.log(t/(2*mp.pi)) / (2*mp.pi), [T, mp.inf])
    return s + float(tail)

# 1. Plancherel
ok1 = True
for a, b in [(1, 1.5), (0.6, 0.9), (3, 5), (5.5, 6)]:
    I = 2 * integ(lambda t: h(t, a, b), a, b) / (2*math.pi)
    ok1 &= abs(I - (1/a - 1/b)) < 1e-3 * (1/a - 1/b) and abs(kfun(0, a, b) - (1/a - 1/b)) < 1e-12
check("1. Plancherel: k(0) = (1/2pi) int h = 1/a - 1/b', so the discriminant term is (1/2) m M R_K", ok1)

# 2. explicit formula without primes vs zeros, l < log 2
ok2 = True; worst = 0
for a, b in [(1, 1.8), (0.7, 1.2), (2, 3.5), (4, 6.5)]:
    lhs = zero_sum(a, b); rhs = arch(a, b) - primes_term(a, b)
    assert primes_term(a, b) == 0
    worst = max(worst, abs(lhs - rhs) / (1/a - 1/b)); ok2 &= abs(lhs - rhs) < 0.02 * (1/a - 1/b) + 2e-3
check("2. sum over zeros = archimedean terms, no prime term, for l < log 2", ok2, f"(worst relative error {worst:.4f}, {len(zeros)} zeros)")

# 3. control l > log 2
a, b = 1.0, 2.5
lhs = zero_sum(a, b); A = arch(a, b); P = primes_term(a, b)
ok3 = abs(lhs - A) > 10 * abs(lhs - (A - P)) and P > 0
check("3. control: with b'/a = 2.5 the prime 2 contributes and the formula needs it", ok3, f"(off by {lhs - A:.4f} without it, {lhs - A + P:.4f} with it)")

# 4. archimedean remainder bounded by C (1/a - 1/b) log(2/l)
rat, rat0 = [], []
for a in (0.55, 1.0, 2.0, 4.0, 5.9):
    for l in (0.61, 0.3, 0.1, 0.03, 0.01, 0.003, 0.001):
        b = a * math.exp(l); A = arch(a, b); base = (1/a - 1/b)
        rat.append(abs(A) / (base * math.log(2/l))); rat0.append(abs(A) / base)
check("4. archimedean remainder <= C (1/a - 1/b') log(2/l) with C small and uniform", max(rat) < 3, f"(max C {max(rat):.3f}; without the log the ratio reaches {max(rat0):.2f})")
check("control: without the log(2/l) the ratio grows as l -> 0", max(rat0) > 3 * min(rat0) and rat0[6] > rat0[0])
ok5 = True
for l in [0.61, 0.3, 0.1, 0.01, 0.001]:
    for delta in [min(l, math.exp(-3)), l/3, l/10, 1e-3]:   # delta = e^{-L*} <= e^{-C0}
        if delta > l: continue
        ok5 &= (math.exp(delta**9) - 1) / (1 - math.exp(-l)) <= 2 * delta**8 and l + delta**9 < 0.62
check("5. sector step: relative increase of M is O(delta^8) and the enlarged band stays below .62", ok5)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
