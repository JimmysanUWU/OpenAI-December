#!/usr/bin/env python3
"""Round 233: RH paper §§3.5.2-3.5.3 (the two Gaussian estimates; alphabets and baseline certificates).

 1. b(tau) + nu = (d/2) log(2 pi e tau^2 / r) (symbolic) and nu = log covolume of O in real/imaginary coordinates
    for Q, Q(i), Q(sqrt-3), Q(sqrt5), Q(sqrt2), Q(zeta5)'s real subfield and the cubic field of disc 49 (computed
    from integral bases).
 2. E[s log s] = i(log i + 1 - gamma) for s exponential with mean i (numerical integration).
 3. The gauges: complex case, (1/2)(|z|^2+|w|^2+mu|y/tau|^2) - Re(exponent)/t = |z - conj(w) - d_u conj(y)|^2 / 2;
    real case, the difference is (alpha Re z + beta Re w - sqrt(mu/2) y/tau)^2 + (beta Im z - alpha Im w)^2
    (random points).  Control: a wrong d_v breaks the identity.
 4. From the gauges to G: E g_u + E g_v + mu/2 with g_i(s) = +-(s log s - s)/2 - s log|d_i| equals G(tau) in both
    cases (r = 1, 2), exactly as displayed; G scales linearly under (u, v) -> (cu, cv).
 5. Cauchy/Stirling: the coefficient of z^m w^m in exp(t z w) is t^m/m!, whose log is
    t(g_u + g_v) with d = 1 up to O(log m), i.e. the two half-weights +-(s log s - s)/2 combine correctly.
 6. Alphabet size: the per-lane log-volume of the RMS region is <= b(tau) + nu for every k and tends to it
    (balls in R^{kd}); lattice-point counts per lane for Z and Z[i] approach b(tau).
 7. Marker: B_j/B <= 2e^{-2g}; |x_j - (B_j/B) z0 - y_j| <= C tau eps_g on the circle R0 = tau/eps_g;
    the log R0 terms cancel in expectation; (1/(2p)) log B + sum_{j>0} G_j = V - G_0(tau/B); the Newton polynomial has degree m and leading coefficient 1.
"""
import math, sys
import numpy as np
import sympy as sp
import mpmath as mp

rng = np.random.default_rng(233)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)
EG = float(mp.euler)

# 1. b + nu and the covolume
d, tau, R, r = sp.symbols('d tau R r', positive=True)
b = d * (sp.log(tau) + (1 + sp.log(2 * sp.pi) - R) / 2); nu = d * (R - sp.log(r)) / 2
check("1 b(tau) + nu = (d/2) log(2 pi e tau^2/r)", sp.simplify(sp.expand_log(b + nu - d / 2 * sp.log(2 * sp.pi * sp.E * tau ** 2 / r), force=True)) == 0)

def covol(basis_embed):
    return abs(np.linalg.det(np.array(basis_embed, dtype=float)))
fields = []
s3 = math.sqrt(3); s5 = math.sqrt(5); s2 = math.sqrt(2)
fields.append(("Q", 1, 1, 1, [[1]]))
fields.append(("Q(i)", 2, 2, -4, [[1, 0], [0, 1]]))                     # 1, i -> (re, im)
fields.append(("Q(sqrt-3)", 2, 2, -3, [[1, 0], [0.5, s3 / 2]]))          # 1, (1+sqrt-3)/2
fields.append(("Q(sqrt5)", 2, 1, 5, [[1, 1], [(1 + s5) / 2, (1 - s5) / 2]]))
fields.append(("Q(sqrt2)", 2, 1, 8, [[1, 1], [s2, -s2]]))
# cubic field of discriminant 49: Q(zeta7 + zeta7^-1), roots 2cos(2 pi k/7)
th = [2 * math.cos(2 * math.pi * k / 7) for k in (1, 2, 3)]
fields.append(("Q(zeta7)^+", 3, 1, 49, [[1, 1, 1], th, [x * x for x in th]]))
ok1 = True; rows = []
for name, dd, rr, disc, B in fields:
    Rv = math.log(abs(disc)) / dd
    nu_v = dd * (Rv - math.log(rr)) / 2
    cv = math.log(covol(B))
    rows.append(f"{name}: nu={nu_v:.4f} log covol={cv:.4f}")
    ok1 &= abs(nu_v - cv) < 1e-9
check("1 nu = log covolume of O in real/imaginary coordinates (6 fields incl. a cubic)", ok1, "; ".join(rows))

# 2. E[s log s]
ok2 = True
for i in (0.1, 0.5, 1.0, 3.7):
    val = mp.quad(lambda s: s * mp.log(s) * mp.exp(-s / i) / i, [0, mp.inf])
    ok2 &= abs(val - i * (math.log(i) + 1 - EG)) < 1e-12
check("2 E[s log s] = i(log i + 1 - gamma) for exponential s of mean i", ok2)

# 3. gauges
def complex_gauge_err(u, v, ta):
    mu = u - v; du = math.sqrt(mu) / ta; dv = 1 / du
    worst = 0
    for _ in range(2000):
        z, w, y = (complex(*rng.normal(size=2)) for _ in range(3)); y *= ta
        expo = du * z * y + du * dv * z * w + 0 + (-du * y.conjugate() * w)
        diff = 0.5 * (abs(z) ** 2 + abs(w) ** 2 + mu * abs(y / ta) ** 2) - expo.real
        worst = max(worst, abs(diff - abs(z - w.conjugate() - du * y.conjugate()) ** 2 / 2))
    return worst
def real_gauge_err(u, v, ta, dv_scale=1.0):
    mu = u - v; al = math.sqrt(u / (u + v)); be = math.sqrt(v / (u + v)); D = al ** 2 - be ** 2
    du = al * math.sqrt(2 * mu) / ta; dv = -be * ta * math.sqrt(2 / mu) * dv_scale
    worst = 0
    for _ in range(2000):
        z, w = (complex(*rng.normal(size=2)) for _ in range(2)); y = rng.normal() * ta
        A = -D * z * z / 2; By = D * w * w / 2 + be * math.sqrt(2 * mu) * y * w / ta
        expo = du * z * y + du * dv * z * w + A + By
        diff = 0.5 * (abs(z) ** 2 + abs(w) ** 2 + mu * (y / ta) ** 2) - expo.real
        want = (al * z.real + be * w.real - math.sqrt(mu / 2) * y / ta) ** 2 + (be * z.imag - al * w.imag) ** 2
        worst = max(worst, abs(diff - want))
    return worst
ec = max(complex_gauge_err(u, v, ta) for (u, v) in ((1.0, 0.6), (2.0, 1.1), (0.3, 0.2)) for ta in (1.0, 7.5))
er = max(real_gauge_err(u, v, ta) for (u, v) in ((1.0, 0.6), (2.0, 1.1), (0.3, 0.2)) for ta in (1.0, 7.5))
ectrl = real_gauge_err(1.0, 0.6, 2.0, dv_scale=1.1)
check("3 complex gauge: difference = |z - conj w - d_u conj y|^2 / 2", ec < 1e-10, f"{ec:.1e}")
check("3 real gauge: difference = (alpha Re z + beta Re w - sqrt(mu/2) y/tau)^2 + (beta Im z - alpha Im w)^2", er < 1e-10, f"{er:.1e}")
check("3 control: d_v off by 10% breaks the real identity", ectrl > 1e-2, f"{ectrl:.2e}")

# 4. G from the gauges
f = lambda s: s * math.log(s)
def G(u, v, ta, rr):
    mu = u - v
    base = mu * (math.log(ta) + (1 - EG) / 2) - 0.5 * mu * math.log(mu)
    return base + (f((u + v) / 2) - f(v) if rr == 1 else (f(u) - f(v)) / 2)
def G_from_gauges(u, v, ta, rr):
    mu = u - v
    if rr == 2:
        du = math.sqrt(mu) / ta; dv = 1 / du
    else:
        al = math.sqrt(u / (u + v)); be = math.sqrt(v / (u + v))
        du = al * math.sqrt(2 * mu) / ta; dv = -be * ta * math.sqrt(2 / mu)
    Es_u = u * (math.log(u) + 1 - EG); Es_v = v * (math.log(v) + 1 - EG)
    Egu = (Es_u - u) / 2 - u * math.log(abs(du))
    Egv = -(Es_v - v) / 2 - v * math.log(abs(dv))
    return Egu + Egv + mu / 2
ok4 = True
for _ in range(3000):
    v_ = rng.uniform(0.05, 5); u_ = v_ * rng.uniform(1.0001, 2); ta = math.exp(rng.uniform(-2, 8))
    for rr in (1, 2):
        ok4 &= abs(G(u_, v_, ta, rr) - G_from_gauges(u_, v_, ta, rr)) < 1e-9 * (1 + abs(G(u_, v_, ta, rr)))
ok4b = all(abs(G(c * 1.7, c * 1.0, 5.0, rr) - c * G(1.7, 1.0, 5.0, rr)) < 1e-10 for c in (0.1, 2.0, 37.0) for rr in (1, 2))
check("4 E g_u + E g_v + mu/2 = G(tau) in both cases (3000 random bands)", ok4)
check("4 G scales linearly under (u, v) -> (cu, cv)", ok4b)

# 5. Cauchy/Stirling
ok5 = True
for t in (10.0, 100.0, 1000.0):
    for m in (5, 50, 500, 5000):
        s = m / t
        exact = m * math.log(t) - math.lgamma(m + 1)
        # Cauchy on |z| = |w| = sqrt(s) for a function bounded by exp(t(|z|^2+|w|^2)/2) gives -t(s log s - s)/2 per
        # variable; the tap-side factor m!/t^m then adds +t(s log s - s), giving the +- signs of g_u, g_v
        raw_bound = -t * (s * math.log(s) - s)          # two Cauchy bounds, no factorial correction
        ok5 &= exact <= raw_bound + 1e-9 and raw_bound - exact <= math.log(2 * math.pi * m) / 2 + 1 + 1e-9
check("5 coefficient of z^m w^m in exp(tzw): log t^m/m! = -t(s log s - s) - O(log m) (the two half-weights)", ok5)

# 6. alphabet size
ok6 = True; conv = []
for (dd, rr, name) in ((1, 1, "Q"), (2, 2, "Q(i)"), (2, 1, "real quadratic")):
    ta = 3.0
    bnu = dd / 2 * math.log(2 * math.pi * math.e * ta ** 2 / rr)
    for k in (1, 2, 5, 20, 100, 1000, 10 ** 5):
        n = k * dd
        if rr == 2:  # one complex place: ball in R^{2k} of radius tau sqrt(k)
            logvol = (n / 2) * math.log(math.pi) - math.lgamma(n / 2 + 1) + n * math.log(ta * math.sqrt(k))
        elif dd == 1:
            logvol = (n / 2) * math.log(math.pi) - math.lgamma(n / 2 + 1) + n * math.log(ta * math.sqrt(k))
        else:  # two real places, each a ball in R^k of radius tau sqrt(k): product
            logvol = 2 * ((k / 2) * math.log(math.pi) - math.lgamma(k / 2 + 1) + k * math.log(ta * math.sqrt(k)))
        ok6 &= logvol / k <= bnu + 1e-12
        if k == 10 ** 5: conv.append(f"{name}: {logvol/k:.4f} vs {bnu:.4f}")
        if k == 10 ** 5: ok6 &= bnu - logvol / k < 1e-3
check("6 per-lane log-volume of the RMS region <= b + nu for every k, and -> b + nu", ok6, "; ".join(conv))
# lattice counts for Z (k lanes) at moderate k by dynamic programming over squared norms
def count_Z(k, T):
    """number of y in Z^k with sum y_i^2 <= k T^2"""
    M = int(k * T * T)
    ways = np.zeros(M + 1); ways[0] = 1
    sq = [j * j for j in range(-int(T * math.sqrt(k)) - 1, int(T * math.sqrt(k)) + 2) if j * j <= M]
    for _ in range(k):
        new = np.zeros(M + 1)
        for s in sq:
            new[s:] += ways[:M + 1 - s]
        ways = new
    return ways.sum()
T = 6.0; bQ = math.log(T) + (1 + math.log(2 * math.pi)) / 2
vals = [math.log(count_Z(k, T)) / k for k in (4, 16, 48)]
check("6 lattice counts in Z^k per lane approach b(tau) for Q from below as k grows", vals[0] < vals[1] < vals[2] < bQ + 0.02 and bQ - vals[2] < 0.06,
      " ".join(f"{x:.4f}" for x in vals) + f" -> b = {bQ:.4f}")

# 7. marker
ok7 = True
for g in (5.0, 10.0, 20.0):
    eps = math.exp(-g)
    for ta in (10.0, 1e4):
        for _ in range(500):
            # high precision: x_j ~ tau e^g while the difference is ~ tau e^-g (doubles lose it for g = 20)
            mp.mp.dps = 60
            B = mp.mpf(rng.uniform(1, 2)) * ta * mp.e ** (3 * g); Bj = mp.mpf(rng.uniform(1, 2)) * ta * mp.e ** g
            ok7 &= Bj / B <= 2 * mp.e ** (-2 * g)
            bit = int(rng.integers(0, 2)); R0 = ta / mp.mpf(eps)
            y0 = mp.mpc(*rng.normal(size=2)) * ta * 0.5                      # |y0| <= g tau, individual bound
            c0 = bit * B + ta * mp.mpf(eps) * mp.mpc(*rng.uniform(-0.7, 0.7, 2))
            th_ = rng.uniform(0, 2 * math.pi)
            z0 = c0 + y0 + R0 * mp.mpc(math.cos(th_), math.sin(th_))       # z0 = x0 + w0, |w0| = R0
            ok7 &= abs(z0 - bit * B) <= (1 + 2 * g * eps) * R0
            cj = bit * Bj + ta * mp.mpf(eps) * mp.mpc(*rng.uniform(-0.7, 0.7, 2))
            yj = mp.mpc(*rng.normal(size=2)) * ta
            xj = cj + yj
            ok7 &= abs(xj - (Bj / B) * z0 - yj) <= 4 * ta * eps
check("7 B_j/B <= 2e^{-2g}; z0 within (1+Cg eps)R0 of bB on the circle R0 = tau/eps_g; |x_j - (B_j/B) z0 - y_j| <= C tau eps_g (C = 4)", ok7)
p_ = 1.3
s_plus, s_minus = 1 / p_, 1 / (2 * p_)
check("7 log R0 terms cancel in expectation: (1/2)E s+ - E s- = 0", abs(0.5 * s_plus - s_minus) < 1e-15)
ok7b = True
for _ in range(1000):
    ta = math.exp(rng.uniform(1, 10)); g = rng.uniform(3, 15); B = rng.uniform(1, 2) * ta * math.exp(3 * g)
    p0 = rng.uniform(0.2, 3); J = int(rng.integers(1, 5)); ps = [p0] + list(p0 * rng.uniform(1.01, 5, J - 1))
    Gs = [G(1 / pj, 1 / (2 * pj), ta, 2) for pj in ps]
    V = sum(Gs)
    lhs = (1 / (2 * p0)) * math.log(B) + sum(Gs[1:])
    rhs = V - G(1 / p0, 1 / (2 * p0), ta / B, 2)
    ok7b &= abs(lhs - rhs) < 1e-9 * (1 + abs(lhs))
    # real case too
    Gs1 = [G(1 / pj, 1 / (2 * pj), ta, 1) for pj in ps]
    ok7b &= abs((1 / (2 * p0)) * math.log(B) + sum(Gs1[1:]) - (sum(Gs1) - G(1 / p0, 1 / (2 * p0), ta / B, 1))) < 1e-9 * (1 + abs(lhs))
check("7 (1/(2p)) log B + sum_{j>0} G_j(tau) = V - G_0(tau/B) (both cases)", ok7b)
ok7c = True
zz, Bs = sp.symbols('z B')
for m_ in range(0, 12):
    poly = sp.expand((zz * (zz - Bs)) ** (m_ // 2) * zz ** (m_ % 2))
    ok7c &= sp.degree(poly, zz) == m_ and sp.Poly(poly, zz).LC() == 1 if m_ > 0 else poly == 1
check("7 Newton polynomial (z0(z0-B))^{floor(m/2)} z0^{m mod 2}: degree m, leading coefficient 1", ok7c)

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
