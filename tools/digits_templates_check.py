#!/usr/bin/env python3
"""Round 41: checks for the two precision lemmas that feed the ATG
compression step: modular:lem:templates (Wire templates, L1344-1410) and
modular:lem:digits (Substitution at a prescribed exponent, L2776-2850).
Self-written; reads nothing from the release.

 1. Exponent algebra of lem:digits over integer grids:
    a. settings below the window contribute <= 2^{bU} 2^{-z-(b+2)U-1}
       <= 2^{-z-1};
    b. with c_L delta/q* >= 5b+1, the discarded low-excess sum is
       <= 2^{2bU - c_L delta U/q*} 2^{bU+z} <= 2^{-z-1} (needs z <= bU, U >= 1);
    c. with c_H delta/q* >= (c_L+M)b + 3b + 2, a high-excess term times the
       smallest scalar in the window is a multiple of 2^{2bU-z}, and
       2bU - z >= z.
    Negative controls: c_L delta/q* = 5b - 1 or c_H one step short fail
    somewhere on the grid.
 2. Exponent algebra of lem:templates: with M > max(M0+3, log2 D_X + 2) and
    delta <= 1, 2^{-(c_L+1)m} + poly(m) 2^{(delta+M0-c_L-M)m} <= 2^{-c_L m},
    |Z| <= 2^{(c_H+M0+delta)m} poly(m) gives |G| <= 2^{(c_H+M)m}, and
    D_X^m (Mm+1) <= 2^{Mm} for all large m; M does not depend on c_L, c_H.
 3. A toy instance with exact rationals: scalar blocks X_i^{m_i} = 1 split
    as Z_i + G_i + L_i with the lemma's divisibility, size and denominator
    properties, several settings with integer weights and dyadic scalars.
    Applying the window and the two weighted cutoffs in the paper's order
    changes the sum by (a multiple of 2^z) + (at most 2^{-z} in size), and
    each part is the one the proof says.
"""
import math, random
from fractions import Fraction as Fr

ok_all = True
def check(name, cond, info=""):
    global ok_all
    print(("PASS " if cond else "FAIL ") + name + (" " + info if info else ""))
    ok_all &= bool(cond)

rng = random.Random(41)

# ---------- 1. digits exponent algebra ----------
def digits_ok(b, U, z, cLdq, cHdq, M, cL):
    a = b * U - z - (b + 2) * U - 1 <= -z - 1
    bb = 2 * b * U - cLdq * U + b * U + z <= -z - 1
    hi_mult = math.ceil(cHdq * U - (cL + M) * b * U)
    c = hi_mult - z - (b + 2) * U >= 2 * b * U - z >= z
    return a, bb, c

ok1a = ok1b = ok1c = True
neg_b = neg_c = False
for b in range(1, 7):
    for U in range(1, 25):
        for z in range(1, b * U + 1):
            for M in (4, 9):
                cL = 3
                cLdq = 5 * b + 1
                cHdq = (cL + M) * b + 3 * b + 2
                a, bb, c = digits_ok(b, U, z, cLdq, cHdq, M, cL)
                ok1a &= a; ok1b &= bb; ok1c &= c
                _, bb2, _ = digits_ok(b, U, z, 5 * b - 1, cHdq, M, cL)
                _, _, c2 = digits_ok(b, U, z, cLdq, cHdq - 2, M, cL)
                neg_b |= not bb2; neg_c |= not c2
check("1a below the window: <= 2^{-z-1}", ok1a)
check("1b low excess: <= 2^{-z-1} with c_L delta/q* >= 5b+1", ok1b)
check("1c high excess: multiple of 2^z with c_H delta/q* >= (c_L+M)b+3b+2", ok1c)
check("1d controls: weaker c_L or c_H fail somewhere", neg_b and neg_c)

# ---------- 2. templates exponent algebra ----------
ok2a = ok2b = ok2c = True
for M0 in range(0, 6):
    for DX in (2, 4, 16, 64):
        M = max(M0 + 4, math.floor(math.log2(DX)) + 3)
        for cL in (1, 5, 20):
            for cH in (1, 7, 30):
                for delta in (0.1, 0.5, 1.0):
                    for m in range(200, 260, 7):
                        poly = (m + 1) ** 3
                        # compare after scaling by 2^{c_L m}, resp. in log2
                        lowtot = 2.0 ** (-m) + poly * 2.0 ** ((delta + M0 - M) * m)
                        ok2a &= lowtot <= 1.0
                        logZ = math.log2(poly) + (cH + M0 + delta) * m
                        ok2b &= logZ + 1 <= (cH + M) * m
                        ok2c &= m * math.log2(DX) + math.log2(M * m + 1) <= M * m
check("2a |L| <= 2^{-c_L m} for large m", ok2a)
check("2b |G| <= 2^{(c_H+M) m}", ok2b)
check("2c D_X^m (Mm+1) <= 2^{Mm} digit tensors", ok2c)

# ---------- 3. toy instance ----------
def make_block(m, cL, cH, M):
    """X^m = 1 = Z + G + L with the template properties (scalar block)."""
    den = 2 ** ((cL + M) * m)
    while True:
        Lnum = rng.randint(-den // 2 ** (cL * m), den // 2 ** (cL * m))
        L = Fr(Lnum, den)
        G = Fr(2 ** (cH * m) * rng.choice([-1, 0, 1]))
        Z = 1 - G - L
        if abs(L) <= Fr(1, 2 ** (cL * m)):
            return Z, G, L

ok3 = True; worst_low = 0.0; worst_high = 0; nrun = nlow = nhigh = 0
for trial in range(200):
    b = rng.choice([1, 2]); delta = Fr(1, 2); q = {0: Fr(1), 1: Fr(2)}
    qstar = max(q.values())
    M = 2
    cL = math.ceil((5 * b + 1) * qstar / delta)
    cH = math.ceil(((cL + M) * b + 3 * b + 2) * qstar / delta)
    nblocks = rng.randint(1, 4)
    ms = [rng.randint(1, 3) for _ in range(nblocks)]
    motif = [rng.choice([0, 1]) for _ in range(nblocks)]
    U = max(1, math.ceil(sum(ms) / b))
    z = rng.randint(1, b * U)
    blocks = [make_block(mi, cL, cH, M) for mi in ms]
    # settings: integer weights w_s (sum |w| <= 2^{bU}) and exponents j_s
    settings = []
    for _ in range(rng.randint(1, 5)):
        j = rng.randint(-z - (b + 2) * U - 6, z + 3)
        w = rng.randint(-3, 3)
        settings.append((j, w))
    if sum(abs(w) for _, w in settings) > 2 ** (b * U):
        continue
    full = sum(Fr(w) * Fr(2) ** j for j, w in settings)    # product of blocks = 1
    lo = -z - (b + 2) * U
    above = sum(Fr(w) * Fr(2) ** j for j, w in settings if j >= z)
    below = sum(Fr(w) * Fr(2) ** j for j, w in settings if j < lo)
    # expand inside the window
    retained = Fr(0); low_disc = Fr(0); high_disc = Fr(0)
    import itertools
    for choice in itertools.product("ZGL", repeat=nblocks):
        prod = Fr(1)
        for (Z, G, L), c in zip(blocks, choice):
            prod *= {"Z": Z, "G": G, "L": L}[c]
        wL = sum(q[motif[i]] * ms[i] for i, c in enumerate(choice) if c == "L")
        wG = sum(q[motif[i]] * ms[i] for i, c in enumerate(choice) if c == "G")
        for j, w in settings:
            if not (lo <= j < z):
                continue
            term = Fr(w) * Fr(2) ** j * prod
            if wL > delta * U:
                low_disc += term
            elif wG > delta * U:
                high_disc += term
            else:
                retained += term
    nrun += 1; nlow += low_disc != 0; nhigh += high_disc != 0
    diff = full - retained
    # proof's split: low part = below + low_disc; high part = above + high_disc
    lowpart = below + low_disc
    highpart = above + high_disc
    ok3 &= diff == lowpart + highpart
    ok3 &= abs(lowpart) <= Fr(1, 2 ** z)
    ok3 &= (highpart / 2 ** z).denominator == 1
    worst_low = max(worst_low, float(abs(lowpart) * 2 ** z))
check("3 toy: change = multiple of 2^z + low part <= 2^{-z}", ok3 and nlow > 20 and nhigh > 20,
      "%d instances, %d with low and %d with high discards; max |low| * 2^z = %.3g"
      % (nrun, nlow, nhigh, worst_low))

print("ALL PASS" if ok_all else "SOME CHECK FAILED")
