"""Round 128: AC section H5 (lem:ranktwo proof and prop:Hnorm), parts not covered by round 82.

1 the size case split: L <= d(y,b)^2 <= v (cold) or L - v (hot) forces v = L or v = 0.
2 prop:Hnorm equality: in the width-T anchor model d(y,cold)^2 <= T size(y) and
  d(y,hot)^2 <= T (full - size(y)), with equality only for pure y; two lower bounds summing to the
  full length force purity and the step's size.
3 near a puncture: |u(t)| >= |t| - C0^2|t|^2/(1 - C0|t|) >= |t|/2 for u = t + sum_{j>=2} u_j t^j,
  |u_j| <= C0^j, |t| <= exp(-k^{7/10}), large k.
4 circular means of a harmonic function on an annulus: |m(a) - m(rho0)|^2 <= (2 pi)^{-1} log(a/rho0)
  int |grad u|^2 (= pi^{-1} log(a/rho0) times the half-integral energy), sharp for log|z|.
5 pulling back by a degree-d branched cover multiplies the energy by d (z -> z^d), so the
  degree-normalized energy is the energy downstairs.
6 exponent bookkeeping: log(a/rho0) = O(k) for rho0 = e^{-C'k}, and O(k) o(kr) = o(R^2), R = k sqrt r.
"""
import numpy as np, math
rng = np.random.default_rng(128)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

# 1
okc = True
for L in [0.5, 1, 3]:
    for v in np.linspace(0, L, 41):
        cold_ok = L <= v + 1e-12; hot_ok = L <= L - v + 1e-12
        okc &= (cold_ok == (abs(v - L) < 1e-12)) and (hot_ok == (abs(v) < 1e-12))
check("1 the two cases force v = L (cold baseline) or v = 0 (hot baseline)", okc)

# 2
T = 1.0; n = 10
okp = True; pure_eq = True; strict = 0
for _ in range(3000):
    Lw = rng.uniform(0.1, 1, n); y = rng.uniform(0, T, n)
    if rng.random() < 0.3: y = T * (rng.random(n) < 0.5)
    size = float(Lw @ y); full = float(Lw.sum() * T)
    dc = float(Lw @ y ** 2); dh = float(Lw @ (T - y) ** 2)
    okp &= dc <= T * size + 1e-12 and dh <= T * (full - size) + 1e-12
    pure = np.all((y == 0) | (y == T))
    eq = abs(dc - T * size) < 1e-12 and abs(dh - T * (full - size)) < 1e-12
    pure_eq &= (eq == pure)
    if not pure: strict = max(strict, T * full - dc - dh)
check("2a d(y,cold)^2 <= T size and d(y,hot)^2 <= T (full - size) (3000 cases)", okp)
check("2b both are equalities exactly for pure y", pure_eq)
# the step x with size s: d(x,cold)^2 = T s, d(x,hot)^2 = T(full - s); lower bounds d(y,b)^2 >= d(x,b)^2
okf = True
for _ in range(2000):
    Lw = rng.uniform(0.1, 1, n); y = rng.uniform(0, T, n); s = rng.uniform(0, Lw.sum() * T)
    full = Lw.sum() * T; dc = Lw @ y ** 2; dh = Lw @ (T - y) ** 2
    if dc >= T * s - 1e-12 and dh >= T * (full - s) - 1e-12:  # both lower bounds hold
        okf &= np.allclose(y * (T - y), 0) and abs(Lw @ y - s) < 1e-9
check("2c two lower bounds summing to the full length force y pure with the step's size", okf)

# 3 near a puncture
okt = True
for _ in range(2000):
    C0 = rng.uniform(1, 50); k = rng.uniform(30, 200); t = math.exp(-k ** 0.7) * rng.uniform(0.5, 1) * np.exp(1j * rng.uniform(0, 6.3))
    coef = [C0 ** j * rng.uniform(-1, 1) * np.exp(1j * rng.uniform(0, 6.3)) for j in range(2, 30)]
    u = t + sum(c * t ** j for j, c in zip(range(2, 30), coef))
    lb = abs(t) - C0 ** 2 * abs(t) ** 2 / (1 - C0 * abs(t))
    okt &= abs(u) >= lb - 1e-300 and lb >= abs(t) / 2
check("3 |u(t)| >= |t| - C0^2|t|^2/(1 - C0|t|) >= |t|/2 for |t| <= e^{-k^{7/10}}, k >= 30, C0 <= 50", okt)
C0 = 50.0; tt = 1 / (3 * C0)
check("3c control: at |t| = 1/(3 C0), far from the puncture regime, the bound is not |t|/2", tt - C0 ** 2 * tt ** 2 / (1 - C0 * tt) < tt / 2)

# 4 circular means on an annulus, harmonic u = c log r + sum r^n (a_n cos + b_n sin) + r^{-n}(...)
def energy_and_means(c, A, B, rho0, a, N=4000):
    # exact: for u = c log r + sum_n (A_n r^n + B_n r^{-n}) cos(n th): |grad u|^2 integrates per mode
    E = 2 * math.pi * c * c * math.log(a / rho0)
    for nn, (An, Bn) in enumerate(zip(A, B), start=1):
        # int_{rho0}^{a} int_0^{2pi} |grad(f(r) cos n th)|^2 r dr dth = pi int (f'^2 + n^2 f^2 / r^2) r dr
        rr = np.geomspace(rho0, a, N)
        f = An * rr ** nn + Bn * rr ** (-nn); fp = nn * An * rr ** (nn - 1) - nn * Bn * rr ** (-nn - 1)
        E += math.pi * np.trapezoid((fp ** 2 + nn * nn * f ** 2 / rr ** 2) * rr, rr)
    dm = c * math.log(a / rho0)  # only the log mode moves the circular mean
    return E, dm
okm = True; sharp = None
for trial in range(300):
    rho0 = 10 ** rng.uniform(-6, -1); a = rng.uniform(0.2, 1)
    if rho0 >= a: continue
    c = rng.normal(); A = rng.normal(size=3); B = rng.normal(size=3) * rho0 ** 2
    if trial == 0: A = np.zeros(3); B = np.zeros(3)
    E, dm = energy_and_means(c, A, B, rho0, a)
    ratio = dm * dm / (math.log(a / rho0) * E / (2 * math.pi))
    okm &= ratio <= 1 + 1e-6
    if trial == 0: sharp = ratio
check("4a (change of circular mean)^2 <= (2 pi)^{-1} log(a/rho0) int|grad u|^2 (300 cases)", okm)
check("4b equality for c log|z|: the constant is sharp (pi^{-1} with the half-integral energy)", abs(sharp - 1) < 1e-9)

# 5 degree-d pullback
oke = True
for d in [1, 2, 3, 5]:
    rr = np.linspace(1e-4, 1, 4000); th = np.linspace(0, 2 * math.pi, 2001)
    # |grad Re(z^d)|^2 = |d z^{d-1}|^2 = d^2 r^{2d-2}
    E_up = 2 * math.pi * np.trapezoid(d * d * rr ** (2 * d - 2) * rr, rr)
    oke &= abs(E_up / d - math.pi) < 1e-3
check("5 energy of Re(z^d) on the unit disk is d times that of Re z, so degree-normalized energy is unchanged", oke)

# 6 bookkeeping: (C'k) * (eps k r) / R^2 = C' eps -> 0 as eps -> 0, uniformly in k
okb = True
for Cp in [1, 5]:
    for k in [10, 100, 1e4]:
        r = math.log(k); R2 = k * k * r
        for eps in [1e-1, 1e-3]:
            okb &= abs((Cp * k) * (eps * k * r) / R2 - Cp * eps) < 1e-12
check("6 log(a/rho0) = C'k for rho0 = e^{-C'k}, and C'k * eps k r / R^2 = C' eps, so O(k) o(kr) = o(R^2)", okb)
print("ALL PASS" if ok else "SOME FAIL")
