"""Round 78: second read of Astra's charge table for the cut-open count
(nodes/T1c-cut-open.md, commit 8d36cc3) against ATG's own widths.

1 Row 1: a Tag(g,w) parent has 2nw word incidences and ng address bits
  (ATG L3868-3871), so with g <= w it has at most 3R, R = nw; catalysts with both
  ends add 2 N_c <= 2 C_N R. Exact integer check over a grid of (g, w).
2 Row 2: a switchable first child has 2n'w' + n'g' + 1 incidences (flag), at most
  4 n'w' = 4 x its volume whenever g' <= w'. Control: g' > 2w' breaks it.
3 Row 3 ratios: g^-k polylog g, g^-(dk) polylog g, h/2^g', h/R all tend to zero
  along g >= (log h)^2, g' = floor(t g) - b0, computed in log2. The first two
  only fall below 1 at very large g (log2 g in the hundreds for kappa = 0.1 with a
  cubic polylog), which is allowed: the claim is for h >= h_0(c), with no rate.
4 Gluing: with W_i = 2^(13 i) W_0 (ATG L4830) and U_j <= 2 W_j (L4864), the
  charges sum to at most (C_S' + 2B) * 8192/8191 * W_i; so
  C_1 = 2 + (C_S' + 2B) 8192/8191 does not depend on c.
5 Precision window (ATG L5012-5020): for c > C_1 + 5000 and U >= W >= E, every j
  in [-2048E - (C_1+2)W, 2048E) has cU + j > 2048E and C_1 W + j - cU < -2048E,
  and the low tail costs at most 2^(-2048E - 2W). Control: c = C_1 + 1 fails.
6 Uniqueness test (Astra's section 4): with s unused slots and no ordering test
  there are s! completions; s = 5 gives 120, as Astra's script reports.
"""
import math, itertools
from fractions import Fraction as Fr
import numpy as np
rng = np.random.default_rng(78)
ok = True
def check(name, c):
    global ok
    ok &= bool(c); print(("PASS " if c else "FAIL ") + name)

c1 = True
for g in range(1, 25):
    for w in range(g, 3*g + 5):
        n = 2**g; R = n*w
        c1 &= 2*n*w + n*g <= 3*R
check("1 parent incidences 2nw + ng <= 3R whenever g <= w (all g < 25)", c1)

c2 = True; ctrl = False
for g in range(1, 20):
    for w in range(1, 3*g + 5):
        n = 2**g
        if g <= w:
            c2 &= 2*n*w + n*g + 1 <= 4*n*w
        if g > 2*w and 2*n*w + n*g + 1 > 4*n*w:
            ctrl = True
check("2 child incidences 2n'w' + n'g' + 1 <= 4 n'w' when g' <= w'; control: fails once g' > 2w'", c2 and ctrl)

c3 = True
for kappa in (0.1, 0.3):
    d = 2
    s12 = [max(-kappa*L + 3*math.log2(L), -d*kappa*L + 3*math.log2(L)) for L in (10**3, 10**4, 10**5, 10**6, 10**7)]
    c3 &= all(y < x for x, y in zip(s12, s12[1:])) and s12[-1] < -1      # L = log2 g; polylog taken as a cube
for t, b0 in ((0.5, 3), (0.9, 10)):
    for L in (10, 20, 40, 60):                                             # g = 2^L, log h <= sqrt(g) = 2^(L/2)
        log2h = 2**(L/2)/math.log(2)
        c3 &= log2h - (t*2**L - b0 - 1) < -1 and log2h - 2**L < -1         # h/2^g' and h/R
check("3 row-3 ratios tend to zero along g >= (log h)^2: g^-k polylog g and g^-dk polylog g fall monotonically for log2 g from 10^3 to 10^7 and end below 1/2 (kappa 0.1, 0.3), and h/2^g', h/R are below 1/2 once log2 g >= 10", c3)

c4 = True
for B, CS in ((5, 7), (40, 3), (100, 100)):
    W0 = 1
    for i in range(0, 12):
        Ws = [W0 * 8192**j for j in range(i + 1)]
        charge = sum(CS*Wj + B*2*Wj for Wj in Ws)
        c4 &= Fr(charge) <= Fr(CS + 2*B) * Fr(8192, 8191) * Ws[-1]
check("4 geometric sum: total charges <= (C_S' + 2B) 8192/8191 W_i at every layer, exact rationals", c4)

c5 = True; ctrl5 = False
for _ in range(3000):
    E = int(rng.integers(1, 10**4)); W = E + int(rng.integers(0, 10**4)); U = W + int(rng.integers(0, W + 1))
    C1 = Fr(int(rng.integers(3, 10**4)), int(rng.integers(1, 50)))
    c = math.floor(C1) + 5001
    lo, hi = -2048*E - (C1 + 2)*W, 2048*E
    for j in (lo, (lo + hi)/2, hi - Fr(1, 10**6)):
        c5 &= c*U + j > 2048*E and C1*W + j - c*U < -2048*E
    c5 &= C1*W + (lo - 0) <= -2048*E - 2*W       # low tail exponent
    cb = math.floor(C1) + 1
    if not (cb*U + lo > 2048*E):
        ctrl5 = True
check("5 window inequalities hold on 3000 random (E <= W <= U, C_1) with c > C_1 + 5000, and the low tail costs <= 2^(-2048E-2W); control: c = C_1 + 1 fails", c5 and ctrl5)

def completions(slots, prescribed, ordered):
    free = slots - prescribed
    cnt = 0
    for p in itertools.permutations(range(free)):
        if not ordered or list(p) == sorted(p):
            cnt += 1
    return cnt
check(f"6 unused slots: {completions(8, 3, False)} completions without the ordering test, {completions(8, 3, True)} with it", completions(8, 3, False) == 120 and completions(8, 3, True) == 1)
print("ALL PASS" if ok else "SOME FAIL")
