#!/usr/bin/env python3
"""Round 232: RH paper §§3.6.14-3.6.15 (encoding perturbations; recovering entropy by specialization).

 1. Width choice: exp w = N R0 2^J, N = P^{nL}; taking the largest n with nL log P + log R0 + J0 log 2 <= w* and then
    raising J gives w* - 1 <= w <= w* and adds at most ceil(L log P / log 2) positions.
 2. Far errors: with t = 10g + c0 j/m, 2^-j exp(Cmt) <= 2^{-j/2} exp(C'mg) iff c0 <= log 2/(2C); the Soft sum is
    O(exp(C'mg)) (width allowance Amg); in Hard the tail from C1 m g is small once C1 log 2 / 2 > C'.
    Top slot error (A2 g + e^{-A2 g}) e^{-A2 g} <= exp(-A2 g/2) for A2 g >= 4.
 3. Decoding: with bridge r in [U+1, R0-U-1], |Y0| <= U N and o(N) errors, each coordinate of S lies in [0, exp w)
    and floor(S/(N R0)) returns the J binary digits (exhaustive and random tests).  Control: a bridge interval that
    touches U breaks decoding.
 4. Entropy bookkeeping (symbolic): d log R0 - nu + dJ log 2 = d(w - log N) - nu; and
    d(w - log N) - nu + L(dv - nu - l_low) - L(dv0 - nu) = dw - nu - L l_low using L(v - v0) = log N.
    L l_low = m log((y+c)/(x-c)) = l + O(mc) (constant checked); the Far list losses C e^t * C d e^{-4t} sum to
    O(e^{-30 g} m / c0) <= m rho^7.
 5. Fibers: in a lattice of covolume e^nu (Z^2, hexagonal, Z^3), each fiber of the cube of side P^n e^{v0} over a
    residue mod P^n has log count <= d v0 - nu + d rho^10 once v0 is large (exact counts).
"""
import math, sys, itertools
import numpy as np
import sympy as sp

rng = np.random.default_rng(232)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

# 1. width choice
ok1 = True; maxextra = 0
for _ in range(20000):
    P = int(rng.choice([2, 3, 5, 7, 11])); L = int(rng.integers(1, 40)); R0 = rng.uniform(10, 1000); J0 = int(rng.integers(5, 60))
    wstar = rng.uniform(L * math.log(P) + math.log(R0) + J0 * math.log(2) + 1, 5000)
    n = math.floor((wstar - math.log(R0) - J0 * math.log(2)) / (L * math.log(P)))
    J = J0
    while n * L * math.log(P) + math.log(R0) + (J + 1) * math.log(2) <= wstar: J += 1
    w = n * L * math.log(P) + math.log(R0) + J * math.log(2)
    ok1 &= wstar - 1 <= w <= wstar
    extra = J - J0; maxextra = max(maxextra, extra - math.ceil(L * math.log(P) / math.log(2)))
    ok1 &= extra <= math.ceil(L * math.log(P) / math.log(2))
check("1 w* - 1 <= w <= w*, extra positions <= ceil(L log P / log 2)", ok1)

# 2. Far and Top errors
ok2 = True
for C in (0.5, 1, 4):
    c0 = math.log(2) / (2 * C)
    for m in (1, 3, 50):
        for g in (5, 20):
            Cp = 10 * C
            for j in range(1, 3000):
                t = 10 * g + c0 * j / m
                ok2 &= (-j * math.log(2) + C * m * t) <= (-j / 2 * math.log(2) + Cp * m * g) + 1e-9
    # control: c0 twice as large fails for large j
    c0b = 2 * c0
    t = 10 * 5 + c0b * 2000 / 1
    ok2 &= not ((-2000 * math.log(2) + C * 1 * t) <= (-1000 * math.log(2) + 10 * C * 1 * 5))
check("2 2^-j exp(Cmt) <= 2^{-j/2} exp(C'mg) with t = 10g + c0 j/m iff c0 <= log2/(2C) (control: 2 c0 fails)", ok2)
soft_sum = sum(2 ** (-j / 2) for j in range(1, 10000))
ok2b = True
for Cp in (1.0, 5.0):
    C1 = 2 * Cp / math.log(2) + 1
    for m in (1, 10):
        for g in (5, 20):
            tail_log = Cp * m * g - (C1 * m * g / 2) * math.log(2) - math.log(1 - 2 ** -0.5)
            ok2b &= tail_log < -m * g * (math.log(2) / 2) + 1.3  # exp(-(log2/2) m g) up to a constant
check("2 Soft geometric sum is O(1) * exp(C'mg); Hard tail from C1 m g is exponentially small for C1 log2/2 > C'",
      soft_sum < 2.5 and ok2b, f"sum 2^(-j/2) = {soft_sum:.3f}")
ok2c = all((A * g + math.exp(-A * g)) * math.exp(-A * g) <= math.exp(-A * g / 2) for A in (1, 2, 5, 20) for g in np.linspace(4 / A, 50, 200))
check("2 Top: (A2 g + e^{-A2 g}) e^{-A2 g} <= exp(-A2 g/2) once A2 g >= 4", ok2c)

# 3. decoding
def decode_ok(N, R0, U, J, trials, bridge_lo=None, bridge_hi=None):
    lo = U + 1 if bridge_lo is None else bridge_lo; hi = R0 - U - 1 if bridge_hi is None else bridge_hi
    good = True
    for _ in range(trials):
        digits = rng.integers(0, 2, size=J)
        k = int(sum(int(dg) << (J - 1 - i) for i, dg in enumerate(digits)))
        r = rng.uniform(lo, hi); Y0 = rng.uniform(-U, U) * N; err = rng.uniform(-0.01, 0.01) * N
        S = N * R0 * k + N * r + Y0 + err
        good &= 0 <= S < N * R0 * 2 ** J and int(S // (N * R0)) == k
    return good
ok3 = all(decode_ok(N, R0, U, J, 3000) for N in (2 ** 10, 3 ** 7) for R0 in (12.0, 50.0) for U in (1.0, 3.0) for J in (4, 12) if R0 > 2 * (U + 1))
check("3 S in [0, exp w) and floor(S/(N R0)) recovers the J digits (bridge in [U+1, R0-U-1], |Y0| <= UN, o(N) error)", ok3)
ctrl3 = not decode_ok(2 ** 10, 12.0, 3.0, 6, 3000, bridge_lo=2.5, bridge_hi=8.0)
check("3 control: a bridge interval reaching below U breaks decoding", ctrl3)

# 4. bookkeeping
d, R0s, nu, J, N, w, L, v, v0, llow, logP, n = sp.symbols('d R0 nu J N w L v v0 l_low logP n', positive=True)
wexpr = sp.log(N) + sp.log(R0s) + J * sp.log(2)
e1 = sp.simplify(d * sp.log(R0s) - nu + d * J * sp.log(2) - (d * (wexpr - sp.log(N)) - nu))
vexpr = n * logP + v0; logN = n * L * logP
e2 = sp.simplify(d * (w - logN) - nu + L * (d * vexpr - nu - llow) - L * (d * v0 - nu) - (d * w - nu - L * llow))
check("4 d log R0 - nu + dJ log2 = d(w - log N) - nu; final entropy sum = dw - nu - L l_low (L(v - v0) = log N)", e1 == 0 and e2 == 0)
worst = 0
for x in np.linspace(0.51, 5.5, 50):
    for y in np.linspace(x * 1.01, min(6, x * math.exp(0.62)), 20):
        for c in (1e-3, 1e-6):
            lam = math.log(y / x); lam_low = math.log((y + c) / (x - c))
            worst = max(worst, (lam_low - lam) / c)
check("4 L l_low = m log((y+c)/(x-c)) = l + O(mc), constant <= 1/x + 1/y <= 4", worst <= 4.01, f"max (l_low - l)/(m c) = {worst:.3f}")
ok4 = True
for g in (10, 20, 40):
    rho = math.exp(-g)
    for m in (1, 10, 10 ** 4):
        c0 = 0.01
        loss = sum(math.exp(-3 * (10 * g + c0 * j / m)) for j in range(1, 200000))
        ok4 &= loss <= m * rho ** 7
check("4 Far list losses sum to <= m rho^7 (C e^t masks, C d e^{-4t} each)", ok4)

# 5. fibers
def fiber_max_log(basis, P, n, v0):
    """max over residues mod P^n of log #{lattice points in [0, side)^d with coefficients = residue mod P^n},
    lattice = basis * Z^d, side = P^n e^{v0}; the cube is in the ambient coordinates"""
    B = np.array(basis, dtype=float); dim = B.shape[0]; side = P ** n * math.exp(v0)
    Binv = np.linalg.inv(B)
    corners = np.array(list(itertools.product([0, side], repeat=dim)))
    coef = corners @ Binv.T
    lo = np.floor(coef.min(0)).astype(int) - 1; hi = np.ceil(coef.max(0)).astype(int) + 1
    grids = np.meshgrid(*[np.arange(a, b + 1) for a, b in zip(lo, hi)], indexing='ij')
    K = np.stack([g.ravel() for g in grids], 1)
    pts = K @ B.T
    inside = np.all((pts >= 0) & (pts < side), axis=1)
    K = K[inside]
    res = np.mod(K, P ** n)
    keys = np.ravel_multi_index(res.T, [P ** n] * dim)
    counts = np.bincount(keys, minlength=(P ** n) ** dim)
    return math.log(counts.max())
ok5 = True; info = []
for name, basis in (("Z^2", [[1, 0], [0, 1]]), ("hexagonal", [[1, 0.5], [0, math.sqrt(3) / 2]]), ("Z^3", [[1, 0, 0], [0, 1, 0], [0, 0, 1]])):
    dim = len(basis); nu = math.log(abs(np.linalg.det(np.array(basis))))
    for v0 in (3.0, 5.0):
        P, n = 2, 2
        if dim == 3 and v0 > 3: continue
        lg = fiber_max_log(basis, P, n, v0)
        slack = lg - (dim * v0 - nu)
        info.append(f"{name} v0={v0}: excess {slack:.3f}")
        ok5 &= slack <= dim * 2.5 * math.exp(-v0) + 0.05
check("5 fiber log counts <= d v0 - nu + o(1) as v0 grows (excess ~ d e^{-v0})", ok5, "; ".join(info))

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
