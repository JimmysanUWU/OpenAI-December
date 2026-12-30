#!/usr/bin/env python3
"""Round 256: RH §§3.5.6-3.5.7 (archimedean norm of the retained tensor; simultaneous approximation at infinity).
The written step-by-step check is bsd/nodes/rh_3_5_6_7_norm_and_approximation.md.  eps_g = e^{-g} (RH p. 233).
 1. Move count: drop <= N l (H + 4 delta + m/T) [the cutoff W + N l (H + 4 delta) against the final score W - N m l/T of
    round 255] over the minimum drop eta l/T per move gives (N T/eta)(H + 4 delta + m/T) (symbolic).
 2. Binomial bound: C(n, k) <= e^{g k} (1 + eps_g)^n with eps_g = e^{-g}, from (1 + x)^n >= C(n, k) x^k at x = eps_g
    (exact, n <= 40 g T on a grid).  Control: with eps_g smaller than e^{-g} the bound in this form fails.
 3. Histograms: with s = 2 the wire degree h is geometric of ratio e^{-2/T}; h/T and (2h + 1)/T tend to exponential laws
    with means 1/2 and 1 (exact means; Kolmogorov distance to the exponential law -> 0).
 4. Unused wire: log((1 + 10 g T)^N)/(N t) = log(1 + 10 g T)/t -> 0 with T = t/p.
 5. Orthogonal blocks: errors of norm <= E |c_i| on orthogonal blocks give total error <= E (sum |c_i|^2)^{1/2}
    (random block-orthogonal data).  Control: non-orthogonal (overlapping) blocks can exceed it.
 6. Rounding at infinity: for O_F = Z[sqrt 2], Z[(1+sqrt 5)/2], Z[sqrt 3] (two real places each) the
    embeddings give a full lattice, so any prescribed value at one place and 0 at the others is approximated in
    2^{-h} O_F with error C 2^{-h}: checked by explicit lattice rounding, error ratio bounded as h grows.
 7. Bookkeeping: allowance z_l + l(H + delta) minus extra score l(H + 3 delta) is z_l - 2 delta l, below the benchmark by
    delta l once z_l <= delta l; (H + m eps)/eta = S/eta + C m eta + (C + 1) m eps/eta with H = S + C m (eta^2 + eps);
    the G_0 terms cancel since rho = tau/B and sum_sigma n_sigma = 1 (symbolic).
"""
import math, sys
import numpy as np
import sympy as sp
rng = np.random.default_rng(256)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

N, T, eta, l, H, d, m = sp.symbols('N T eta l H delta m', positive=True)
drop = (N * l * (H + 4 * d) + N * m * l / T)
check("1 moves <= (N T/eta)(H + 4 delta + m/T), from the cutoff and round 255's final group score",
      sp.simplify(drop / (eta * l / T) - (N * T / eta) * (H + 4 * d + m / T)) == 0)

ok2 = True; ctrl2 = False
for g in (3, 5, 8):
    eps = math.exp(-g)
    for Tv in (2, 5):
        nmax = 40 * g * Tv
        for n in range(0, nmax + 1, max(1, nmax // 40)):
            for k in range(0, n + 1, max(1, n // 20) if n else 1):
                lhs = math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
                ok2 &= lhs <= g * k + n * math.log1p(eps) + 1e-9
                if lhs > g * k + n * math.log1p(math.exp(-2 * g)) + 1e-9: ctrl2 = True
check("2 C(n, k) <= e^{gk}(1 + eps_g)^n with eps_g = e^{-g}, n <= 40gT", ok2)
check("2c control: with (1 + e^{-2g})^n in place of (1 + e^{-g})^n the bound fails somewhere", ctrl2)

ok3 = True
for Tv in (50.0, 500.0, 5000.0):
    q = math.exp(-2 / Tv); mean_h = q / (1 - q)
    ok3 &= abs(mean_h / Tv - 0.5) < 2 / Tv and abs((2 * mean_h + 1) / Tv - 1) < 3 / Tv
    xs = np.linspace(0, 10, 400)
    cdf_geo = 1 - q ** (np.floor(xs * Tv) + 1)            # P(h/T <= x)
    ks = float(np.max(np.abs(cdf_geo - (1 - np.exp(-2 * xs)))))
    ok3 &= ks < 3 / Tv
check("3 h/T -> Exp(mean 1/2), (2h+1)/T -> Exp(mean 1) (means and Kolmogorov distance O(1/T))", ok3)

t, p, g = sp.symbols('t p g', positive=True)
check("4 unused wire: log(1 + 10 g t/p)/t -> 0", sp.limit(sp.log(1 + 10 * g * t / p) / t, t, sp.oo) == 0)

ok5 = True; ctrl5 = False
for _ in range(500):
    nb = int(rng.integers(2, 6)); dim = int(rng.integers(2, 5))
    c = rng.normal(size=nb); E = rng.uniform(0.01, 1)
    errs = []
    for i in range(nb):
        e = rng.normal(size=dim); e *= rng.uniform(0, 1) * E * abs(c[i]) / np.linalg.norm(e); errs.append(e)
    total = np.concatenate(errs)                                   # orthogonal blocks
    ok5 &= np.linalg.norm(total) <= E * np.linalg.norm(c) + 1e-12
    # overlapping blocks (all errors in one space, aligned): norm adds linearly
    aligned = sum(E * abs(ci) * np.eye(dim)[0] for ci in c)
    if np.linalg.norm(aligned) > E * np.linalg.norm(c) + 1e-9: ctrl5 = True
check("5 orthogonal blocks: total error <= E (sum |c_i|^2)^{1/2}", ok5)
check("5c control: aligned (non-orthogonal) errors add linearly and exceed it", ctrl5)

def round_quadratic(D, v, h):
    """approximate (v, 0) under the two real embeddings of Z[w], w = sqrt D or (1 + sqrt D)/2, by 2^{-h} Z[w]"""
    r = math.sqrt(D)
    w1, w2 = ((r, -r) if D % 4 != 1 else ((1 + r) / 2, (1 - r) / 2))
    M = np.array([[1, w1], [1, w2]])                    # embeddings of a + b w
    target = np.array([v, 0.0]) * 2 ** h
    ab = np.linalg.solve(M, target)
    best = None
    for da in (0, 1):
        for db in (0, 1):
            a, b = math.floor(ab[0]) + da, math.floor(ab[1]) + db
            err = np.abs(M @ np.array([a, b]) - target).max() / 2 ** h
            best = err if best is None else min(best, err)
    return best
ok6 = True; ratios = []
for D in (2, 5, 3):
    for v in (0.37, -1.25, 2.0):
        for h in (4, 10, 20, 30):
            e = round_quadratic(D, v, h); ratios.append(e * 2 ** h)
            ok6 &= e * 2 ** h <= 3.0
check("6 full lattice: (v, 0) approximated in 2^{-h} O_F with error <= C 2^{-h} (Z[sqrt2], Z[(1+sqrt5)/2], Z[sqrt3])", ok6,
      f"max error * 2^h = {max(ratios):.3f}")

z, S, C, eps2, rho = sp.symbols('z S C epsilon rho', positive=True)
ok7 = sp.simplify((z + l * (H + d) - l * (H + 3 * d)) - (z - 2 * d * l)) == 0
Hl = S + C * m * (eta ** 2 + eps2)
ok7 &= sp.simplify((Hl + m * eps2) / eta - (S / eta + C * m * eta + (C + 1) * m * eps2 / eta)) == 0
ns = sp.symbols('n1:4', positive=True); G0 = sp.Function('G0')
ok7 &= sp.simplify(sum(n_ * G0(rho) for n_ in ns).subs(ns[2], 1 - ns[0] - ns[1]) - G0(rho)) == 0
check("7 margins z - 2 delta l; (H + m eps)/eta split with constant C + 1; G_0 terms cancel by sum n_sigma = 1", ok7)
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
