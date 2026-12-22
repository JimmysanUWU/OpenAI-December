#!/usr/bin/env python3
"""Round 231: RH paper §§3.6.12-3.6.13 (oscillators; estimates (S), (H), (O) and their deduction): the arithmetic.

 1. Definitions: with E = (a/m)(h - mu e/d - Q_D) and delta = (du - nu - l - e)/(dm), the identity
    aX + s(u - e/d) = m(E + s delta) + a Q_D + s(nu + l)/d holds exactly with X = h - mu e/d (symbolic check).
 2. Sharp estimate from (H): s = A eps^-2 makes F(s)/s < eps/2 for all eps in (0,1] once A is large (we find A);
    a mu = 1/x - 1/y is comparable to lambda = log(y/x) on 1/2 < x < y < 6, lambda < .62 (ratio range computed);
    lambda log(2/lambda) is bounded; log(2/lambda) > 1 so the O(1) height error is absorbed.
 3. |L^{1-rho}|^2 = L on the critical line (the lower bound at order m is L times that at q).
 4. Order one: E <= a mu_low e^-g from the calibration identity; the Gaussian count gives
    b((A+2)e^v) - b* <= d log(1+2/A) + d e^-g (discrete Gaussian entropies computed); e^.62 < 2.
 5. Soft deduction: (s - rho^2) Delta <= s rho/m + rho^2 gives Delta <= 3 rho for s >= rho; dyadic summation of
    F(s) - F(s/2) <= (s/2) C log(2/s) gives (S) with constant <= 2C.
 6. Adding a tuple: b = u - w* + 1 + g, w >= w* - 1 give u - b <= w - g and e^w + e^{u-b} <= e^{w+rho};
    Soft: b = Amg + 2g + 1 <= C0 m g; slope change identity (e(Z) - e(V_res))/(dm) = b/m + delta_res - delta_Z.
 7. (H) for 1 <= t <= (A1/lambda)^20 with g = 24 log(A1/lambda): t rho <= (lambda/A1)^4 <= lambda.
 8. (H) for larger t (Hard: s = t^.8, g = 3 log t, eta = t^-.6, rho = t^-3, b = 2 + 2g): the coefficient
    s - Cg^2/eta >= s/2, Delta <= t^-1.2 once t >= (A1/lambda)^20 (A1 found for given C); iterating t -> t^.8
    gives F(t) <= C' lambda (log(2/lambda) + log t / m) with C' bounded for t up to e^{10^4}, lambda from 1e-6 to
    .62 and m up to 10^6.  Control: Soft alone at large t loses the 1/m in front of log t.
"""
import math, sys
import numpy as np
import sympy as sp

ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

# 1. identity
a, m, h, mu, e, d, Q, u, nu, l, s = sp.symbols('a m h mu e d Q u nu l s', positive=True)
E = a / m * (h - mu * e / d - Q); delta = (d * u - nu - l - e) / (d * m); X = h - mu * e / d
check("1 aX + s(u - e/d) = m(E + s delta) + aQ + s(nu + l)/d with X = h - mu e/d",
      sp.simplify(a * X + s * (u - e / d) - (m * (E + s * delta) + a * Q + s * (nu + l) / d)) == 0)

# 2. sharp estimate
lams = np.linspace(1e-6, 0.62, 20001)
LB = np.max(lams * np.log(2 / lams))
def needed_A(C=1.0):
    # need C (LB + (1+log s)) / s < eps/2 for s = A eps^-2, all eps in (0,1]
    for A in [2 ** k for k in range(0, 40)]:
        eps = np.logspace(-12, 0, 2001); s_ = A / eps ** 2
        if np.all(C * (LB + 1 + np.log(s_)) / s_ < eps / 2): return A
    return None
Aneed = needed_A(1.0)
check("2 deficit F(s)/s < eps/2 at s = A eps^-2 for every eps in (0,1] (C=1)", Aneed is not None, f"A = {Aneed} suffices; max lambda log(2/lambda) = {LB:.3f}")
xs = np.linspace(0.5001, 5.999, 400); ratios = []
for x in xs:
    for y in np.linspace(x * 1.0001, min(6, x * math.exp(0.62)), 60):
        lam = math.log(y / x); ratios.append((1 / x - 1 / y) / lam)
check("2 a mu = 1/x - 1/y comparable to lambda on the band range", min(ratios) > 0.02 and max(ratios) < 2.1,
      f"(1/x-1/y)/lambda in [{min(ratios):.4f}, {max(ratios):.4f}]")
check("2 log(2/lambda) > 1 for lambda < .62, so the O(1) error is absorbed", math.log(2 / 0.62) > 1, f"log(2/.62) = {math.log(2/.62):.3f}")

# 3. Mellin factor
import cmath
vals = [abs(L ** (1 - (0.5 + 1j * g))) ** 2 / L for L in (2, 3, 5, 7) for g in (0.0, 14.13, 100.0)]
check("3 |L^{1-rho}|^2 = L on the critical line", max(abs(v - 1) for v in vals) < 1e-12)

# 4. order one
def b_gauss(tau, dim):
    # entropy (nats) of the discrete Gaussian on Z^dim with rms tau per coordinate (product)
    ks = np.arange(-int(12 * tau) - 5, int(12 * tau) + 6)
    p = np.exp(-ks ** 2 / (2 * tau ** 2)); p /= p.sum()
    return dim * float(-(p * np.log(p)).sum())
ok4 = True
for dim in (1, 2, 3):
    for A_ in (4, 20, 100):
        for v in (3.0, 5.0):
            tau = A_ * math.exp(v)
            inc = b_gauss((A_ + 2) * math.exp(v), dim) - b_gauss(tau, dim)
            ok4 &= inc <= dim * math.log(1 + 2 / A_) + 1e-6
check("4 b((A+2)e^v) - b(A e^v) <= d log(1 + 2/A) (discrete Gaussians, d = 1..3)", ok4)
# calibration: h <= Q + (mu/d)(b - l), e = b* - l, 0 <= b - b* <= d e^-g  =>  E <= a mu e^-g (m = 1)
ok4b = True
rng = np.random.default_rng(231)
for _ in range(10000):
    a_, mu_, d_, l_, Q_, g_ = rng.uniform(0.1, 5), rng.uniform(0.01, 3), int(rng.integers(1, 5)), rng.uniform(0, 3), rng.normal(), rng.uniform(1, 10)
    b_ = rng.uniform(3, 20); bstar = b_ - rng.uniform(0, d_ * math.exp(-g_)); e_ = bstar - l_
    h_ = Q_ + mu_ / d_ * (b_ - l_) - rng.uniform(0, 1)  # any height below the calibration bound
    E_ = a_ * (h_ - mu_ * e_ / d_ - Q_)
    ok4b &= E_ <= a_ * mu_ * math.exp(-g_) + 1e-12
check("4 calibration gives E <= a mu_low e^-g at order one", ok4b)
check("4 y/x < e^.62 < 2 <= q0", math.exp(0.62) < 2, f"e^.62 = {math.exp(0.62):.4f}")

# 5. Soft deduction and dyadic summation
ok5 = True; worst5 = 0
for g in np.linspace(3, 40, 60):
    rho = math.exp(-g)
    for s_ in np.logspace(math.log10(rho), 3, 40):
        for m_ in (1, 2, 10, 10 ** 6):
            Dmax = (s_ * rho / m_ + rho ** 2) / (s_ - rho ** 2)
            worst5 = max(worst5, Dmax / rho)
ok5 &= worst5 <= 3
sums = []
for s_ in np.logspace(-12, 0, 200):
    tot = sum((s_ * 2 ** -k / 2) * math.log(2 / (s_ * 2 ** -k)) for k in range(0, 200))
    sums.append(tot / (s_ * math.log(2 / s_)))
check("5 Soft: Delta <= 3 rho for s >= rho", ok5, f"max Delta/rho {worst5:.3f}")
check("5 dyadic sum of (s/2^{k+1}) log(2^{k+1}/s) <= 2 s log(2/s), giving (S)", max(sums) <= 2 + 1e-9, f"max ratio {max(sums):.3f}")

# 6. adding a tuple, slope change identity
ok6 = True
for _ in range(20000):
    g = rng.uniform(1, 30); rho = math.exp(-g); wstar = rng.uniform(0, 50); w = wstar - rng.uniform(0, 1)
    uu = wstar + rng.uniform(1 + g, 100); bb = uu - wstar + 1 + g
    ok6 &= uu - bb <= w - g + 1e-9 and math.exp(w - 60) + math.exp(uu - bb - 60) <= math.exp(w + rho - 60) * (1 + 1e-12)
for A_ in (1, 5, 30):
    for g in (1, 3, 20):
        for m_ in (1, 7, 1000):
            bb = A_ * m_ * g + 2 * g + 1
            ok6 &= bb <= (A_ + 3) * m_ * g
er, ez, dm_, b_, uu, nu_, l_ = sp.symbols('e_r e_Z dm b u nu l')
dres = ((uu - b_) * sp.Symbol('d') - nu_ - l_ - er) / dm_; dZ = (uu * sp.Symbol('d') - nu_ - l_ - ez) / dm_
ok6 &= sp.simplify((ez - er) / dm_ - (sp.Symbol('d') * b_ / dm_ + dres - dZ)) == 0
check("6 u-b <= w-g, e^w + e^{u-b} <= e^{w+rho}; Soft b <= C0 m g (C0 = A+3); slope-change identity", ok6)

# 7. middle range
ok7 = True
for lam in np.logspace(-6, math.log10(0.62), 50):
    for A1 in (1.0, 10.0, 1e3):
        g = 24 * math.log(A1 / lam); log_rho = -g
        # t rho <= (lambda/A1)^4 <= lambda at t = (A1/lambda)^20 (log form)
        lhs = 20 * math.log(A1 / lam) + log_rho
        ok7 &= lhs <= 4 * math.log(lam / A1) + 1e-9 and 4 * math.log(lam / A1) <= math.log(lam) + 1e-9
check("7 1 <= t <= (A1/lambda)^20, g = 24 log(A1/lambda): t rho <= (lambda/A1)^4 <= lambda", ok7)

# 8. large t: the Hard step and the iteration
def hard_step_ok(t, C, m_):
    s_ = t ** 0.8; g = 3 * math.log(t); eta = t ** -0.6; rho = t ** -3
    coef = s_ - C * g * g / eta
    if coef < s_ / 2: return False, None
    Dl = (s_ * rho / m_ + C * g * g * (eta + rho ** 4 / eta)) / coef
    return Dl <= t ** -1.2, Dl
def least_A1(C, lam):
    for A1 in [10 ** (k / 4) for k in range(0, 80)]:
        T0 = (A1 / lam) ** 20
        if all(hard_step_ok(T0 * f, C, 1)[0] for f in (1, 10, 1e3, 1e6, 1e12)):
            return A1
    return None
A1s = {C: least_A1(C, 0.62) for C in (1.0, 10.0)}
check("8 Hard: coefficient >= s/2 and Delta <= t^-1.2 once t >= (A1/lambda)^20", all(v is not None for v in A1s.values()),
      "least A1: " + ", ".join(f"C={C}: {v:.2f}" for C, v in A1s.items()))

def F_upper(logt, lam, m_, C=1.0, A1=None, soft_only=False):
    """upper bound for F(t) by the paper's recursion; logs throughout"""
    if A1 is None: A1 = A1s[C]
    logT0 = 20 * math.log(A1 / lam)
    total = 0.0
    while logt > logT0 and not soft_only:
        t = math.exp(min(logt, 700))
        g = 3 * logt; b = 2 + 2 * g
        Delta = math.exp(-1.2 * logt)  # proven above for t >= T0
        rho = math.exp(-3 * logt)
        # F(t) <= F(t^.8) + C lam b/m + (t + C lam)(Delta + C rho); (t+C lam)(...) <= 2 C t^{-.2} for t >= 1
        total += C * lam * b / m_ + 2 * C * math.exp(-0.2 * logt) * (1 + C)
        logt *= 0.8
    # middle range (or Soft for everything): s = lam, g = 24 log(A1/lam) or log(t/lam) for Soft at large t
    g = 24 * math.log(A1 / lam) if not soft_only else max(24 * math.log(A1 / lam), logt - math.log(lam) + 4 * math.log(A1))
    b_over_m = 3 * g + (2 * g + 1)  # b = A m g + 2g + 1 with A = 3
    Fs = C * lam * math.log(2 / lam)  # (S) at s = lam
    total += Fs + C * lam * b_over_m + 2 * C * lam
    return total

worst = 0
for lam in (1e-6, 1e-3, 0.1, 0.62):
    for m_ in (1, 10, 10 ** 3, 10 ** 6):
        for logt in (0.0, 5.0, 50.0, 500.0, 1e4):
            Fu = F_upper(logt, lam, m_)
            target = lam * (math.log(2 / lam) + logt / m_)
            worst = max(worst, Fu / target)
# the constant is dominated by the middle range at lambda near .62: C lambda * 5 * 24 log(A1/lambda) against
# lambda log(2/lambda) = 1.17 lambda; uniformity is what (H) asserts, so test that C' does not grow at the extremes
far = max(F_upper(lt, lam, m_) / (lam * (math.log(2 / lam) + lt / m_)) for lam in (1e-12, 1e-9) for m_ in (1, 10 ** 9) for lt in (1e5, 1e6))
check("8 iteration gives F(t) <= C' lambda (log(2/lambda) + log t / m), C' uniform", worst < 400 and far <= worst,
      f"max C' = {worst:.1f}; at lambda = 1e-12, t = e^(10^6), m = 10^9: {far:.1f}")
# control: Soft at large t: the b/m = O(g) = O(log t) term has no 1/m
lam, m_ = 0.1, 10 ** 6
r_soft = F_upper(1e4, lam, m_, soft_only=True) / (lam * (math.log(2 / lam) + 1e4 / m_))
r_hard = F_upper(1e4, lam, m_) / (lam * (math.log(2 / lam) + 1e4 / m_))
check("8 control: Soft alone at t = e^{10^4}, m = 10^6 loses the 1/m (ratio to target much larger)", r_soft > 50 * r_hard,
      f"Soft {r_soft:.0f} vs Hard {r_hard:.1f}")

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
