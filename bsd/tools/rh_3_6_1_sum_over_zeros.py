#!/usr/bin/env python3
"""Round 234: RH paper §3.6.1 (Definition 3.112 and the sharp estimate): the sum over zeros Q_D on actual zeros.

For D = m 1_{maI}, I = (x, y), lambda = log(y/x), one has exactly
    Q_D = (1/2d) sum_rho |int D(r) r^{-rho} dr/r|^2 = (m/(2ax)) T_K(lambda),
    T_K(lambda) = (1/d) sum_rho |1 - e^{-lambda rho}|^2 / |rho|^2,
and the paper's claim Q_D = (1/2) m mu R + O(m mu log(2/lambda)) with mu = (1/x - 1/y)/a, R = log rd(K) reads
    T_K(lambda) = R (1 - e^{-lambda}) + O((1 - e^{-lambda}) log(2/lambda)),   constant absolute.
Checks:
 1. the reduction of Q_D to T_K (Mellin transform of the indicator, Re rho = 1/2), numerically;
 2. the exact integral int (1 + q^2 - 2q cos(lambda g))/(1/4 + g^2) dg = 2 pi (1 - e^{-lambda}), q = e^{-lambda/2}:
    the conductor part log|disc| of the zero density contributes exactly R(1 - e^{-lambda}), i.e. exactly (1/2) m mu R;
 3. on actual zeros (zeta: 1500 zeros; L(s, chi_{-4}) and L(s, chi_5): all zeros to height 300, computed by
    tools/dirichlet_l_zeros.py, counts matching Riemann-von Mangoldt) with the density tail added:
    for K = Q, Q(i), Q(sqrt5) the normalized error (T_K - R(1-e^{-lambda}))/((1-e^{-lambda}) log(2/lambda)) stays
    bounded for lambda from .62 down to .01, with the same bound for the three fields;
 4. the difference between fields: (T_{Q(i)} - T_Q)/(1 - e^{-lambda}) and (T_{Q(sqrt5)} - T_Q)/(1 - e^{-lambda}) tend to
    R = log 2 and log 5 / 2 up to the low-zero fluctuation;
 5. the basis-box conversion: log(16/eps + 3) <= log(16/eps) + eps/2 for 0 < eps <= 1.
Usage: rh_3_6_1_sum_over_zeros.py DATA_DIR   (DATA_DIR holds zeta_zeros_1500.txt, zeros_L_chi_m4_T300.txt, zeros_L_chi_p5_T300.txt)
"""
import math, sys, os
import numpy as np
import mpmath as mp

ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

ddir = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
zz = np.loadtxt(os.path.join(ddir, "zeta_zeros_1500.txt"))
zm4 = np.loadtxt(os.path.join(ddir, "zeros_L_chi_m4_T300.txt"))
zp5 = np.loadtxt(os.path.join(ddir, "zeros_L_chi_p5_T300.txt"))

# counts vs Riemann-von Mangoldt N(T, chi) = (T/2pi) log(qT/(2 pi e)) + O(log T)
def rvm(T, q, a):
    return T / (2 * math.pi) * math.log(q * T / (2 * math.pi * math.e)) - (1 - 2 * a) / 8 * 0  # leading terms
cnt = [(len(zm4), rvm(300, 4, 1)), (len(zp5), rvm(300, 5, 0)), (int(np.sum(zz <= 300)), 300 / (2 * math.pi) * math.log(300 / (2 * math.pi * math.e)) + 7 / 8)]
check("3 zero counts to height 300 match Riemann-von Mangoldt (no zero missed)", all(abs(c - p) < 3 for c, p in cnt),
      " ".join(f"{c} vs {p:.1f}" for c, p in cnt))

# 1. reduction of Q_D to T_K
mp.mp.dps = 20
ok1 = True
for (m, a, x, y) in ((1, 1.0, 1.0, 1.5), (3, 0.7, 0.8, 1.2), (8, 2.5, 2.0, 3.5)):
    for g in (14.134725, 21.022040, 100.0):
        rho = mp.mpc(0.5, g)
        lhs = abs(mp.quad(lambda r: m * r ** (-rho - 1), [m * a * x, m * a * y])) ** 2
        lam = math.log(y / x)
        rhs = m * m / (m * a * x) * abs(1 - mp.e ** (-lam * rho)) ** 2 / abs(rho) ** 2
        ok1 &= abs(lhs - rhs) < 1e-12 * rhs
check("1 |int D r^{-rho} dr/r|^2 = (m/(ax)) m |1 - e^{-lambda rho}|^2/|rho|^2 on Re rho = 1/2, so Q_D = (m/(2ax)) T_K", ok1)

# 2. the exact conductor integral
ok2 = True
for lam in (0.01, 0.1, 0.62, 2.0):
    q = math.exp(-lam / 2)
    val = mp.quad(lambda g: (1 + q * q) / (0.25 + g * g), [-mp.inf, mp.inf]) - 2 * q * mp.quadosc(lambda g: mp.cos(lam * g) / (0.25 + g * g), [-mp.inf, mp.inf], omega=lam)
    ok2 &= abs(val - 2 * math.pi * (1 - math.exp(-lam))) < 1e-8
check("2 int (1 + q^2 - 2q cos(lambda g))/(1/4 + g^2) dg = 2 pi (1 - e^{-lambda}): the log|disc| part gives exactly (1/2) m mu R", ok2)

# 3. sums over zeros with the density tail
def S(zeros, lam, cond, T):
    """sum over all zeros (both signs of gamma) of |1 - e^{-lam rho}|^2/|rho|^2, zeros up to T, smooth density beyond"""
    q = math.exp(-lam / 2)
    g = zeros[zeros <= T]
    main = 2 * np.sum((1 + q * q - 2 * q * np.cos(lam * g)) / (0.25 + g * g))
    X = 2e5
    gs = np.linspace(T, X, 4_000_001)
    dens = np.log(cond * gs / (2 * math.pi)) / (2 * math.pi)
    f = (1 + q * q - 2 * q * np.cos(lam * gs)) / (0.25 + gs * gs) * dens
    tail = 2 * np.sum((f[1:] + f[:-1]) / 2 * np.diff(gs))
    tail += 2 * (1 + q * q) * (math.log(cond * X / (2 * math.pi)) + 1) / (2 * math.pi * X)
    return main + tail

lams = [0.62, 0.4, 0.2, 0.1, 0.05, 0.02, 0.01]
# tail consistency for zeta: cut at 300 vs at 1981
tc = max(abs(S(zz, l, 1, 300) - S(zz, l, 1, 1980)) / S(zz, l, 1, 1980) for l in lams)
check("3 density tail: zeta sums cut at height 300 and 1980 agree", tc < 0.03, f"max relative difference {tc:.4f}")

R_i, R_5 = math.log(4) / 2, math.log(5) / 2
rows = []; errs = {"Q": [], "Q(i)": [], "Q(sqrt5)": []}; diffs_i = []; diffs_5 = []
for l in lams:
    Sz = S(zz, l, 1, 300); Sm4 = S(zm4, l, 4, 300); Sp5 = S(zp5, l, 5, 300)
    TQ = Sz; Ti = (Sz + Sm4) / 2; T5 = (Sz + Sp5) / 2
    base = (1 - math.exp(-l)); lg = math.log(2 / l)
    errs["Q"].append((TQ - 0) / (base * lg)); errs["Q(i)"].append((Ti - R_i * base) / (base * lg)); errs["Q(sqrt5)"].append((T5 - R_5 * base) / (base * lg))
    diffs_i.append((Ti - TQ) / base); diffs_5.append((T5 - TQ) / base)
    rows.append(f"lam={l}: E_Q={errs['Q'][-1]:.3f} E_Q(i)={errs['Q(i)'][-1]:.3f} E_Q(sqrt5)={errs['Q(sqrt5)'][-1]:.3f}")
print("     " + "\n     ".join(rows))
allE = [abs(v) for vs in errs.values() for v in vs]
# for small lambda the smooth density (1/2pi) log(g/2pi) gives T ~ lambda (log(1/lambda) + c), so E -> 1 from below:
def smooth_T(lam):
    gs = np.linspace(1e-6, 4e5, 8_000_001); q = math.exp(-lam / 2)
    f = (1 + q * q - 2 * q * np.cos(lam * gs)) / (0.25 + gs * gs) * np.log(np.maximum(gs, 1e-12) / (2 * math.pi)) / (2 * math.pi)
    return 2 * np.sum((f[1:] + f[:-1]) / 2 * np.diff(gs))
Es = [smooth_T(l) / ((1 - math.exp(-l)) * math.log(2 / l)) for l in (1e-2, 1e-3, 1e-4)]
print("     smooth-density model E at lambda = 1e-2, 1e-3, 1e-4: " + " ".join(f"{e:.3f}" for e in Es))
spread = max(max(abs(errs[k][i] - errs["Q"][i]) for k in errs) for i in range(len(lams)) if lams[i] <= 0.1)
check("3 (T_K - R(1-e^-lambda)) / ((1-e^-lambda) log(2/lambda)) bounded (|E| < 1, tending to 1), same for 3 fields",
      max(allE) < 1.0 and all(e < 1.0 for e in Es) and Es[-1] > Es[0] and spread < 0.05,
      f"max |E| = {max(allE):.3f}; spread between fields for lambda <= .1: {spread:.3f}")
print("     (T_Q(i) - T_Q)/(1-e^-lambda): " + " ".join(f"{v:.3f}" for v in diffs_i) + f"  (R = {R_i:.3f})")
print("     (T_Q(sqrt5) - T_Q)/(1-e^-lambda): " + " ".join(f"{v:.3f}" for v in diffs_5) + f"  (R = {R_5:.3f})")
check("4 the field dependence is the conductor term: (T_K - T_Q)/(1 - e^-lambda) -> R as lambda -> 0",
      abs(diffs_i[-1] - R_i) < 0.15 and abs(diffs_5[-1] - R_5) < 0.15 and abs(diffs_i[-1] - R_i) < abs(diffs_i[0] - R_i) + 0.05,
      f"at lambda = .01: {diffs_i[-1]:.3f} vs {R_i:.3f}, {diffs_5[-1]:.3f} vs {R_5:.3f}")
# 5. box conversion inequality
epss = np.linspace(1e-6, 1, 100001)
check("5 log(16/eps + 3) <= log(16/eps) + eps/2 on (0, 1]", np.all(np.log(16 / epss + 3) <= np.log(16 / epss) + epss / 2 + 1e-15))

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
