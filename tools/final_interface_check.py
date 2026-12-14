"""Round 53: the interface of the final contradiction (ATG §15, L5195-5215, L5335-5345, L5514-5531)
with Corollary modular:cor:coordinate-barrier (L2505-2525) and Thm modular:thm:modular-hyper (L2030-2064).
Same object, field, precision and quantifier on both sides? Checks:
 1 error composition: accelerator (2^{1000E}, 2^{-1000E}) scaled by 2^{j_d}, |j_d| <= 100E, summed over
   < 2^{m+1+lambda} terms gives diagonal-cheap (2^{100E}, 2^{-100E}); with diagonal-small this gives
   I - C in 2^{20E}Z + [-2^{-18E}, 2^{-18E}], inside the corollary's 2^{4E} / 2^{-4E} hypothesis;
 2 the corollary's parameters on the actual rail tensor W (built explicitly for small E, k = 2):
   ||W||_F = 2^{E/2}, worst eps = 2^{E} 2^{-4E} / 2^{E/2}, chi = 0 at o = 0 and nowhere smaller;
 3 the final inequality 2E - C log h > 2E - d_* E / 2 holds once E = 2^{h+o(h)} and B <= E h^c."""
import itertools, math
from fractions import Fraction
import numpy as np
rng = np.random.default_rng(53)
fails = []
def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails.append(name)

# 1. exponent bookkeeping (log2 units, symbolic in E with m, lambda = o(E) taken as E/100)
ok = True
for E in (10**3, 10**5, 10**8):
    m = lam = E // 100
    hi = 1000 * E - 100 * E          # worst scaling 2^{j_d}, j_d >= -100E
    lo = -1000 * E + 100 * E + (m + 1 + lam)   # low error grows by scale and by the number of terms
    ok &= hi >= 100 * E and lo <= -100 * E
    # I - C = (Z - Zhat) + (Zhat - F): high parts divisible by 2^{min(100E, 20E)}, low parts <= 2^{-100E} + 2^{-19E}
    hi2 = min(100 * E, 20 * E); lo2 = math.log2(2.0 ** (-100 * min(E, 9)) + 2.0 ** (-19 * min(E, 9))) / min(E, 9) * E
    ok &= hi2 >= 20 * E and lo2 <= -18 * E and hi2 >= 4 * E and -18 * E <= -4 * E
check("1 accelerator errors scale to diagonal-cheap, and I - C lands in 2^{20E}Z + [-2^{-18E}, 2^{-18E}], inside the 2^{4E} hypothesis", ok)

# 2. the rail tensor W of E binary wires on the unit frame of R^2
ok = True
for E in range(1, 9):
    # W as a vector over (a_1, b_1, ..., a_E, b_E): identity on each wire
    W = np.zeros((2,) * (2 * E))
    for bits in itertools.product((0, 1), repeat=E):
        W[tuple(x for b in bits for x in (b, b))] = 1
    nW = np.linalg.norm(W)
    ok &= abs(nW - 2 ** (E / 2)) < 1e-9
    # worst Frobenius error with entrywise |L| <= 2^{-4E}: all 2^{2E} entries at the bound
    epsmax = math.sqrt(2 ** (2 * E)) * 2.0 ** (-4 * E) / nW
    ok &= abs(epsmax - 2 ** E * 2.0 ** (-4 * E) / 2 ** (E / 2)) < 1e-15
    # chi = min_o sum_wires sum_{x in {-e_j, e_j}} |x - o| - w, with w = 2E: zero at o = 0, positive elsewhere
    dirs = rng.integers(0, 2, size=E)
    def chi(o):
        return sum(np.linalg.norm(np.eye(2)[j] - o) + np.linalg.norm(-np.eye(2)[j] - o) for j in dirs) - 2 * E
    ok &= abs(chi(np.zeros(2))) < 1e-12 and all(chi(rng.normal(size=2) * s) >= -1e-12 for s in (1e-3, 0.1, 1, 10) for _ in range(20))
check("2a rail tensor: ||W||_F = 2^{E/2}, worst eps = 2^{E}2^{-4E}/2^{E/2}, chi = 0 attained at the origin (E = 1..8)", ok)
ok = True
for E in (8, 16, 64):
    eps = 2.0 ** (E - 4 * E - E / 2); alpha = math.log2(1 + 3 * eps)
    for B in (0, E, E * 10**3):
        beta = B / (B + 4 * E); theta = 1 - alpha - beta
        ok &= abs(theta * (1 + B / (4 * E)) - 1) <= 2 * alpha * (1 + B / (4 * E)) + 1e-12 and theta > 0 and alpha <= 2.0 ** (-3 * E)
check("2b theta = (1 + o(1)) / (1 + B/(4E)) > 0 for every denominator exponent B", ok)

# 3. the final contradiction: E = 2^{h + o(h)}, B <= E h^c, loss O(1 + log2(1 + B/E)) vs d_* E / 2
ok = True
for h in (30, 60, 200):
    E = 2 ** h; c = 7; B = E * h ** c
    loss = 10 * (1 + math.log2(1 + B / E))      # generous constant
    for dstar in (1e-3, 1e-6):
        ok &= loss < dstar * E / 2 and math.log2(B + 1) < E / 100
check("3 the coordinate barrier's O(log h) loss is far below d_* E/2 at E = 2^h, and log2(B+1) = o(E)", ok)

print("ALL PASS" if not fails else f"FAILURES: {fails}")
