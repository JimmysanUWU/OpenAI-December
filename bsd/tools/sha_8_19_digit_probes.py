#!/usr/bin/env python3
"""Round 245: Ш paper Thm 8.19 (simultaneous divisibility), Def 8.20 (digit bars and probes) and Example 8.21,
in exact Witt-vector arithmetic.  W(F_p) = Z_p is modelled by Z/p^N; W(F_4) = Z_2[zeta_3] by pairs (a, b) = a + b*zeta
mod 2^N with zeta^2 = -1 - zeta; Teichmuller [alpha] = zeta for alpha in F_4 \\ F_2.

 1. Def 8.20: for R_0 with p regular, c in R_k = R_0/p^k has p^m c = 0  <=>  c in p^{(k-m)+} R_k (R_0 = Z_3, Z_2[zeta]).
    Control: R_0 = Z_3 x F_3 (p a zero divisor) breaks the equivalence.
 2. Def 8.20: the equation sum c_i x_i = 0 in R_k/(Theta^t) does not depend on the lifts x_i: changing x_i by p^{m_i}
    (annihilator condition) or by Theta^{b'_i} (probe depth t <= b'_i) changes nothing.  Control: t > b'_i fails.
 3. Def 8.20 meshes: read only (the rational case is automatic).
 4. Example 8.21 (first part): m layers of length (b' - a) rho integrated against omega dr/r on [1, p] give
    (b' - a) omega m log p, and the dilated shells [p^j, p^{j+1}) partition a band so each record contributes its full
    log length (the sum before Def 8.20).
 5. Example 8.21 (second part, p = 2): the row (-[alpha], 1) of precision m kills the graph of multiplication by
    [alpha]; no nonzero integer row (a, b) mod 2^k kills it, and a + b[alpha] = 2^j * unit with j < k; Frobenius
    (zeta -> zeta^2) moves the graph to a complementary one (direct sum is everything, intersection zero), since
    zeta - zeta^2 is a unit.
 6. Thm 8.19's error terms: eps* = exp(-n^.25) <= n^-.6 <= n^-.5 for every n >= 2.
"""
import itertools, math, sys
from fractions import Fraction

ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

# ---------- Z_2[zeta] mod 2^N arithmetic ----------
def zmul(x, y, M):
    a, b = x; c, d = y
    # (a + b z)(c + d z) = ac + (ad + bc) z + bd z^2,  z^2 = -1 - z
    return ((a * c - b * d) % M, (a * d + b * c - b * d) % M)
def zadd(x, y, M): return ((x[0] + y[0]) % M, (x[1] + y[1]) % M)
def zscal(s, x, M): return ((s * x[0]) % M, (s * x[1]) % M)
def zval2(x, k):
    """2-adic valuation (capped at k) of a + b zeta in Z_2[zeta]/2^k: min of the valuations of a and b, since 1, zeta is
    a basis of the unramified extension."""
    a, b = x[0] % 2 ** k, x[1] % 2 ** k
    if a == 0 and b == 0: return k
    v = lambda t: k if t == 0 else (t & -t).bit_length() - 1
    return min(v(a), v(b))

# 1. annihilator <=> divisibility
ok1 = True
for k in range(1, 6):
    M = 3 ** k
    for m in range(0, 7):
        e = max(k - m, 0)
        for c in range(M):
            ann = (pow(3, m) * c) % M == 0
            div = c % (3 ** e) == 0
            ok1 &= ann == div
for k in range(1, 5):
    M = 2 ** k
    for m in range(0, 6):
        e = max(k - m, 0)
        for a in range(M):
            for b in range(M):
                ann = zscal(2 ** m, (a, b), M) == (0, 0)
                div = a % 2 ** e == 0 and b % 2 ** e == 0
                ok1 &= ann == div
check("1 Def 8.20: p^m c = 0 in R_k iff c in p^{(k-m)+} R_k (R_0 = Z_3 to k = 5, Z_2[zeta] to k = 4)", ok1)
# control: R_0 = Z_3 x F_3; R_k = Z/3^k x F_3; p^{k-m} R_k = 3^{k-m} Z/3^k x {0} for k > m
k, m = 3, 1
c = (0, 1)
ann = ((3 ** m * c[0]) % 3 ** k, (3 ** m * c[1]) % 3) == (0, 0)
div = c[0] % 3 ** (k - m) == 0 and c[1] == 0
check("1c control: in Z_3 x F_3 (p a zero divisor) the element (0, 1) is killed by p but not divisible by p^{k-m}", ann and not div)

# 2. independence of lifts in Z_3: digits x_i in rectangle 3^{a_i} R_{m_i} / 3^{b_i} R_{m_i}; equation in R_k/(3^t)
ok2 = True; ctrl_broke = False
p, k = 3, 5
for trial in itertools.product(range(1, 4), range(0, 3), range(1, 5), range(0, 6)):
    m, a, bp, t = trial
    if not (a <= bp): continue
    for e in range(max(k - m, 0), k + 1):
        cval = p ** e % p ** k           # a row value with p^m c = 0 in R_k
        for x in range(0, p ** m):
            base = (cval * x) % p ** k % p ** t if t > 0 else 0
            for shift in (p ** m, p ** m * 2):
                if ((cval * (x + shift)) % p ** k) % p ** t != base if t > 0 else False: ok2 = False
            for shift in (p ** bp, 2 * p ** bp):
                changed = (((cval * (x + shift)) % p ** k) % p ** t if t > 0 else 0) != base
                if t <= bp and changed: ok2 = False
                if t > bp and changed: ctrl_broke = True
check("2 Def 8.20: the probe equation is independent of lifts (shifts by p^{m_i} and by Theta^{b'_i}, probe depth t <= b'_i)", ok2)
check("2c control: with probe depth t > b'_i a shift by Theta^{b'_i} changes the equation", ctrl_broke)

# 3. (dropped: with rational positions, rho and l the mesh condition rho * position in lQ holds for every rational
#    rho, so a scripted check would be a tautology; recorded as read.)

# 4. Example 8.21 first part and the dilated-shell partition
import numpy as np
ok4 = True
for pp in (2, 3, 5, 7):
    for (m, a, bp, omega) in ((1, 0, 1, 1.0), (3, 0.5, 2.25, 0.7), (5, 1, 4, 2.0)):
        r = np.linspace(1, pp, 400001)
        f = omega * m * (bp - a) * r / r ** 2
        val = float(np.sum((f[1:] + f[:-1]) / 2 * np.diff(r)))
        ok4 &= abs(val - (bp - a) * omega * m * math.log(pp)) < 1e-6
    A, B = 1.7, 1.7 * pp ** 4
    pieces = []
    j = math.floor(math.log(A, pp))
    while pp ** j < B:
        lo, hi = max(A, pp ** j), min(B, pp ** (j + 1))
        if hi > lo: pieces.append(math.log(hi / lo))
        j += 1
    ok4 &= abs(sum(pieces) - math.log(B / A)) < 1e-12
check("4 Example 8.21: m layers of length (b'-a)rho against omega dr/r on [1,p] give (b'-a) omega m log p; dilated shells partition a band", ok4)

# 5. Example 8.21 second part over W(F_4) mod 2^k
ok5 = True; okfr = True
zeta = (0, 1); zeta2 = zmul(zeta, zeta, 1 << 20)
for k in range(1, 6):
    M = 2 ** k
    graph = {(x, zmul(zeta, x, M)) for x in itertools.product(range(M), repeat=2)}
    # the Witt row (-zeta, 1) kills the graph
    row_kills = all(zadd(zmul(((-zeta[0]) % M, (-zeta[1]) % M), g[0], M), g[1], M) == (0, 0) for g in graph)
    ok5 &= row_kills
    # no nonzero integer row (a, b) mod 2^k kills the graph: evaluate at (1, zeta)
    for a in range(M):
        for b in range(M):
            if a == 0 and b == 0: continue
            val = zadd(zscal(a, (1, 0), M), zscal(b, zeta, M), M)
            j = zval2(val, k)
            ok5 &= val != (0, 0) and j < k
            # val = 2^j * unit: val / 2^j has odd norm-residue, i.e. nonzero mod 2 in F_4
            u = (val[0] >> j, val[1] >> j)
            ok5 &= (u[0] % 2, u[1] % 2) != (0, 0)
    # Frobenius: zeta -> zeta^2 sends the graph to the graph of zeta^2; the two are complementary
    graph2 = {(x, zmul(zeta2, x, M)) for x in itertools.product(range(M), repeat=2)}
    inter = graph & graph2
    sums = {(zadd(g[0], h[0], M), zadd(g[1], h[1], M)) for g in list(graph)[:M * M] for h in graph2}
    okfr &= inter == {((0, 0), (0, 0))} and len(sums) == M ** 4
check("5 Example 8.21: (-[alpha], 1) kills the graph; no nonzero integer row mod 2^k does (value 2^j * unit, j < k), k <= 5", ok5)
check("5b Frobenius moves the graph of [alpha] to the graph of [alpha]^2, a complement (zeta - zeta^2 a unit at 2)", okfr)

# 6. error terms of Thm 8.19: eps* = exp(-n^.25) <= n^-.6 <= n^-.5 holds for every n >= 2 (checked on a log grid to 1e40)
grid = [10 ** (e / 10) for e in range(3, 401)]
check("6 Thm 8.19: eps* = exp(-n^.25) <= n^-.6 <= n^-.5 for all n >= 2 (log grid to 1e40)",
      all(math.exp(-(n ** .25)) <= n ** -.6 <= n ** -.5 for n in grid),
      f"smallest log ratio n^.25 - .6 log n = {min(n ** .25 - .6 * math.log(n) for n in grid):.3f}")

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
