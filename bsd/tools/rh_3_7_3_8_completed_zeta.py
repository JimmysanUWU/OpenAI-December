#!/usr/bin/env python3
"""Round 226: RH paper §§3.7-3.8 (the completed zeta function; prime ideals in a fixed field).

These two sections give the analytic details behind Lemma 3.20.  They are classical, so here we
test the paper's own formulas and constants on actual fields rather than in a model:

 1. Xi_F(s) = s(s-1) Delta^{s/2} (pi^{-s/2} Gamma(s/2))^{r1} ((2 pi)^{-s} Gamma(s))^{r2} zeta_F(s)
    satisfies Xi_F(s) = Xi_F(1-s) for Q, Q(i), Q(sqrt-3), Q(sqrt5), Q(sqrt2) (zeta_F = zeta * L(chi_D)).
    Control: the wrong discriminant breaks it.
 2. Gamma_R(s) Gamma_R(s+1) = 2 (2 pi)^{-s} Gamma(s), so Sernau's completion is 2^{r2} Xi_F.
 3. Xi_F(1) = Xi_F(0) != 0 and Xi_F(1) = 2^{r1} h R / w (class number formula).
 4. 3 + 4 cos y + cos 2y = 2 (1 + cos y)^2 and zeta_F(s)^3 |zeta_F(s+it)|^4 |zeta_F(s+2it)| >= 1.
 5. At z = 2+it, Re 1/(z-rho) = (3/2)|z-rho|^{-2}; Re 1/rho >= 0; sum_rho |z-rho|^{-2} ~ (1/3) log(t/2pi)
    on 1500 zeta zeros (so << log(2+|t|)).
 6. |s-rho| >= |z-rho|/30 for 11/20 <= Re s <= 2 at the same height (sharp constant: 30 is attained
    in the limit), and |1/(s-rho) - 1/(z-rho)| <= 45 |z-rho|^{-2}.
 7. The smoothing weight x((log(x/n)+1/x)_+ - (log(x/n))_+) is 1 through x, decreasing, 0 past x e^{1/x};
    residue at 1 is x^2(e^{1/x}-1) = x + 1/2 + O(1/x); x|e^{s/x}-1| << min(|s|, x) on Re s = 11/20.
 8. Prime ideal sums with real primes to 10^7 for Q(i), Q(sqrt5), Q(cbrt2):
    psi_F(x) = sum_{N p^j <= x} log N p = x + error, error well inside x^{11/20} log^2 x;
    higher powers and higher residue degree contribute O(sqrt x log x); the degree-one version too.
    a_n <= [F:Q] log n.
"""
import math, sys
import numpy as np
import mpmath as mp

mp.mp.dps = 30
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

# ---------- fields: (name, Delta, r1, r2, character mod |D| or None, h, R, w)
def kron_chi(D):
    m = abs(D)
    return [int(mp.re(mp.mpf(0))) if math.gcd(n, m) > 1 else kronecker(D, n) for n in range(m)]

def kronecker(D, n):
    # Kronecker symbol (D/n) for n > 0
    res = 1
    a = D
    while n % 2 == 0:
        n //= 2
        if a % 2 == 0: return 0
        if a % 8 in (3, 5): res = -res
    # now n odd: Jacobi (a/n)
    a %= n
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5): res = -res
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3: res = -res
        a %= n
    return res if n == 1 else 0

phi = (1 + mp.sqrt(5)) / 2
fields = [
    ("Q",         1, 1, 0, None, 1, mp.mpf(1), 2),
    ("Q(i)",      4, 0, 1, -4,   1, mp.mpf(1), 4),
    ("Q(sqrt-3)", 3, 0, 1, -3,   1, mp.mpf(1), 6),
    ("Q(sqrt5)",  5, 2, 0, 5,    1, mp.log(phi), 2),
    ("Q(sqrt2)",  8, 2, 0, 8,    1, mp.log(1 + mp.sqrt(2)), 2),
]

def zetaF(s, D):
    if D is None: return mp.zeta(s)
    return mp.zeta(s) * mp.dirichlet(s, kron_chi(D))

def Xi(s, Delta, r1, r2, D):
    return (s * (s - 1) * mp.power(Delta, s / 2) * (mp.power(mp.pi, -s / 2) * mp.gamma(s / 2)) ** r1
            * (mp.power(2 * mp.pi, -s) * mp.gamma(s)) ** r2 * zetaF(s, D))

pts = [mp.mpc(0.3, 2.1), mp.mpc(-0.7, 5.3), mp.mpc(1.9, -3.4), mp.mpc(0.5, 14.2), mp.mpc(2.6, 0.4)]
worst = 0; worst_ctrl = 1e9
for (nm, Dl, r1, r2, D, h, R, w) in fields:
    for s in pts:
        a, b = Xi(s, Dl, r1, r2, D), Xi(1 - s, Dl, r1, r2, D)
        worst = max(worst, float(abs(a - b) / abs(a)))
        if Dl > 1:
            c, d = Xi(s, Dl + 1, r1, r2, D), Xi(1 - s, Dl + 1, r1, r2, D)
            worst_ctrl = min(worst_ctrl, float(abs(c - d) / abs(c)))
check("1 functional equation Xi_F(s)=Xi_F(1-s) for 5 fields, 5 points", worst < 1e-20, f"max rel err {worst:.1e}")
check("1 control: wrong discriminant breaks it", worst_ctrl > 1e-3, f"min rel err {worst_ctrl:.2e}")

gr = lambda s: mp.power(mp.pi, -s / 2) * mp.gamma(s / 2)
e2 = max(abs(gr(s) * gr(s + 1) - 2 * mp.power(2 * mp.pi, -s) * mp.gamma(s)) / abs(mp.gamma(s)) for s in pts)
check("2 Gamma_R(s)Gamma_R(s+1) = 2(2pi)^{-s}Gamma(s)", e2 < 1e-25, f"{float(e2):.1e}")

eps = mp.mpf('1e-12'); worst3 = 0
for (nm, Dl, r1, r2, D, h, R, w) in fields:
    x1 = (Xi(1 + eps, Dl, r1, r2, D) + Xi(1 - eps, Dl, r1, r2, D)) / 2
    x0 = (Xi(eps, Dl, r1, r2, D) + Xi(-eps, Dl, r1, r2, D)) / 2
    cnf = 2 ** r1 * h * R / w
    worst3 = max(worst3, float(abs(x1 - x0)), float(abs(x1 - cnf)))
    print(f"     {nm:10s} Xi(1)={mp.nstr(x1, 12)} Xi(0)={mp.nstr(x0, 12)} 2^r1 hR/w={mp.nstr(cnf, 12)}")
check("3 Xi_F(1)=Xi_F(0)=2^{r1}hR/w != 0", worst3 < 1e-9, f"max diff {worst3:.1e}")

ys = np.linspace(-10, 10, 2001)
check("4 3+4cos y+cos 2y = 2(1+cos y)^2", np.max(np.abs(3 + 4*np.cos(ys) + np.cos(2*ys) - 2*(1+np.cos(ys))**2)) < 1e-12)
mn = 1e9
for D in (None, -4, 5):
    for sg in (1.001, 1.01, 1.1, 1.5):
        for t in (0.3, 1.0, 6.0, 14.13, 21.02, 40.0):
            v = abs(zetaF(mp.mpf(sg), D)) ** 3 * abs(zetaF(mp.mpc(sg, t), D)) ** 4 * abs(zetaF(mp.mpc(sg, 2 * t), D))
            mn = min(mn, float(v))
check("4 zeta_F(s)^3|zeta_F(s+it)|^4|zeta_F(s+2it)| >= 1 (Q, Q(i), Q(sqrt5), 72 points)", mn >= 1, f"min {mn:.3f}")

g = np.loadtxt('/tmp/r216/zeros.txt')
rho = 0.5 + 1j * np.concatenate([g, -g])
ts = np.array([20., 50., 100., 200., 400., 700., 1000., 1400.])
ratios = []
re_ok = True
for t in ts:
    z = 2 + 1j * t
    re = np.real(1 / (z - rho)); want = 1.5 / np.abs(z - rho) ** 2
    re_ok &= np.max(np.abs(re - want)) < 1e-14
    S = np.sum(np.abs(z - rho) ** -2)
    ratios.append(S / math.log(t / (2 * math.pi)))
check("5 Re 1/(z-rho) = (3/2)|z-rho|^-2 at z=2+it; Re 1/rho = (1/2)/|rho|^2 > 0", re_ok and np.all(np.real(1 / rho) > 0))
# the paper claims only << log(2+|t|); the ratio to the density prediction (1/3)log(t/2pi) fluctuates with
# the local zero spacing, so test boundedness and the average, not a limit
units = [np.sum(np.abs(g - t) < 0.5) / math.log(2 + t) for t in np.arange(20, 1450, 1.0)]
check("5 sum_rho |z-rho|^-2 / log(t/2pi) stays in [0.2,0.5], mean near 1/3 (so << log(2+|t|))",
      min(ratios) > 0.2 and max(ratios) < 0.5 and abs(np.mean(ratios) - 1/3) < 0.03,
      "ratios " + " ".join(f"{r:.3f}" for r in ratios))
check("5 zeros in a unit interval of height <= C log(2+t)", max(units) < 1.0, f"max count/log(2+t) = {max(units):.3f}")

rng = np.random.default_rng(226)
worst_ratio = 0; worst_frac = 0
for _ in range(200000):
    sig = rng.uniform(11/20, 2); tt = rng.uniform(-50, 50); gm = rng.uniform(-50, 50)
    s = sig + 1j * tt; z = 2 + 1j * tt; r = 0.5 + 1j * gm
    worst_ratio = max(worst_ratio, abs(z - r) / abs(s - r))
    worst_frac = max(worst_frac, abs(1 / (s - r) - 1 / (z - r)) * abs(z - r) ** 2)
lim = abs((2 + 0j) - 0.5) / abs(11/20 - 0.5)
check("6 |s-rho| >= |z-rho|/30 on 11/20<=Re s<=2", worst_ratio <= 30 + 1e-9, f"max |z-rho|/|s-rho| = {worst_ratio:.3f}; same-height limit {lim:.1f}")
check("6 difference of simple fractions <= (3/2)*30 |z-rho|^-2", worst_frac <= 45, f"max {worst_frac:.2f}")

ok7 = True
for x in (2.0, 3.7, 10.0, 1000.0):
    ns = np.linspace(0.5, x * math.exp(1 / x) + 3, 40001)
    wgt = x * (np.maximum(np.log(x / ns) + 1 / x, 0) - np.maximum(np.log(x / ns), 0))
    ok7 &= np.allclose(wgt[ns <= x], 1)
    ok7 &= np.all(np.diff(wgt) <= 1e-12)
    ok7 &= np.all(wgt[ns > x * math.exp(1 / x)] == 0)
    ok7 &= x * math.exp(1 / x) - x < 1.72  # transition interval bounded
    res = x * x * (math.exp(1 / x) - 1)
    ok7 &= abs(res - x - 0.5) < 1 / x
check("7 smoothing weight: 1 through x, decreasing, 0 past x e^{1/x}; residue x^2(e^{1/x}-1)=x+1/2+O(1/x)", ok7)
# inverse Mellin of y^s/s^2 is (log y)_+ : check at two y by numeric contour integral on Re s = 2
# equivalently the Mellin transform: int_0^inf (log y)_+ y^{-s-1} dy = 1/s^2 for Re s > 0
mel = max(abs(mp.quad(lambda y: mp.log(y) * mp.power(y, -s - 1), [1, 10, mp.inf]) - 1 / s ** 2)
          for s in (mp.mpc(2, 0), mp.mpc(2, 3), mp.mpc(0.7, -5)))
check("7 (log y)_+ has Mellin transform 1/s^2, so y^s/s^2 inverts to (log y)_+", mel < 1e-15, f"{float(mel):.1e}")
mx = 0
for x in (10., 1e3, 1e6):
    for t in np.concatenate([np.linspace(-3 * x, 3 * x, 3001)]):
        s = 11/20 + 1j * t
        mx = max(mx, x * abs(np.exp(s / x) - 1) / min(abs(s), x))
check("7 x|e^{s/x}-1| << min(|s|,x) on Re s=11/20", mx < 3.5, f"max ratio {mx:.3f}")

# ---------- 8: prime ideals with real primes
N = 10 ** 7
sieve = np.ones(N + 1, dtype=bool); sieve[:2] = False
for p in range(2, int(N ** 0.5) + 1):
    if sieve[p]: sieve[p * p::p] = False
primes = np.nonzero(sieve)[0]
lp = np.log(primes.astype(float))

def splitting(name):
    """returns list of (norm, count) contributions per rational prime as arrays: for each p,
    number of degree-one primes and a list of (residue degree f, count) for the others."""
    out = []
    for p in primes:
        p = int(p)
        if name == "Q(i)":
            if p == 2: out.append([(1, 1)])
            elif p % 4 == 1: out.append([(1, 2)])
            else: out.append([(2, 1)])
        elif name == "Q(sqrt5)":
            if p == 5: out.append([(1, 1)])
            elif p % 5 in (1, 4): out.append([(1, 2)])
            else: out.append([(2, 1)])
        elif name == "Q(cbrt2)":
            if p in (2, 3): out.append([(1, 1)])
            elif p % 3 == 2: out.append([(1, 1), (2, 1)])
            elif pow(2, (p - 1) // 3, p) == 1: out.append([(1, 3)])
            else: out.append([(3, 1)])
    return out

def psi(name, xs, deg1_only=False, first_powers_only=False):
    spl = splitting(name)
    res = []
    for x in xs:
        tot = 0.0
        for i, p in enumerate(primes):
            if p > x: break
            for f, c in spl[i]:
                if deg1_only and f != 1: continue
                Np = float(p) ** f
                if Np > x: continue
                if first_powers_only:
                    tot += c * f * lp[i]
                else:
                    j = 1
                    while Np ** j <= x:
                        tot += c * f * lp[i]; j += 1
        res.append(tot)
    return res

xs = [1e4, 1e5, 1e6, 1e7]
allok = True
for name in ("Q(i)", "Q(sqrt5)", "Q(cbrt2)"):
    full = psi(name, xs)
    d1 = psi(name, xs, deg1_only=True, first_powers_only=True)
    line = []
    for x, a, b in zip(xs, full, d1):
        err = (a - x) / (x ** 0.55 * math.log(x) ** 2)
        rh = (a - x) / (math.sqrt(x) * math.log(x) ** 2)
        diff = (a - b) / (math.sqrt(x) * math.log(x))
        line.append(f"x={x:.0e}: err/x^.55log^2={err:+.4f} err/sqrtx log^2={rh:+.3f} (psi-deg1)/sqrtx log={diff:.3f}")
        allok &= abs(err) < 0.05 and 0 <= diff < 3 and abs((b - x) / (x ** 0.55 * math.log(x) ** 2)) < 0.05
    print("     " + name + "\n       " + "\n       ".join(line))
check("8 psi_F(x) = x + O(x^{11/20} log^2 x), higher powers/degrees O(sqrt x log x), degree-one version, to 10^7", allok)
# a_n <= [F:Q] log n : a_{p^k} = sum over primes above p with f | k of f log p
amax = 0
for name, d in (("Q(i)", 2), ("Q(sqrt5)", 2), ("Q(cbrt2)", 3)):
    spl = splitting(name)
    for i in range(2000):
        p = int(primes[i])
        for k in range(1, 6):
            a = sum(c * f * math.log(p) for f, c in spl[i] if k % f == 0)
            amax = max(amax, a / (d * k * math.log(p)))
check("8 a_n <= [F:Q] log n (0 <= a_n << log n)", amax <= 1 + 1e-12, f"max a_n/([F:Q]log n) = {amax:.3f}")
# control: wrong splitting law (treat all primes as split in Q(i)) gives psi ~ 2x
spl_bad = sum(2 * lp[primes <= 1e6])
check("8 control: wrong splitting law gives 2x, not x", abs(spl_bad / 1e6 - 2) < 0.01, f"{spl_bad/1e6:.4f}")

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
