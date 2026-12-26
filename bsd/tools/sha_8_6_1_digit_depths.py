#!/usr/bin/env python3
"""Round 251: Ш §8.6.1 (replacing an observed factor by a fresh one; separating the digits by depth; comparison with
fresh inputs), the proof of Prop 8.43.  The deductions are checked symbolically, the digit gate exactly.
 1. With a_i = (k - i)/(1 - b), D_i = 1 + (1 - b) a_i: (1 - b) a_{i-1} = D_i for 2 <= i <= k, and (1 - b) a_j >= D_i
    for every j < i (symbolic in k, i, j, b).  Control: a_i = k - i (no division by 1 - b) breaks the overlap.
 2. Depth rule with shares w in [a, b]: moving digit i to a_i with y at 0 gives the output residue free at
    (1 - b) a_i <= (1 - w) a_i; moving back by -a_i gives min_{a<=w<=b} -(1 - w) a_i = -(1 - a) a_i; the final depths are
    D_i - (1 - a) a_i = 1 - (b - a) a_i, least at i = 1, so the factor is (1 - (b - a) a_1)_+.  Control: a share
    outside [a, b] violates the free-read inequality.
 3. The digit gate: with x = sum_j p^{j-1} x_j, (x y mod p^i) - sum_{j<i} p^{j-1} x_j y = p^{i-1} x_i y mod p^i, and
    multiplication by p^{i-1}: Z/p -> Z/p^i is injective (exact, p = 2, 3, 5, k <= 4); the k digit records encode one
    p^k-valued record bijectively.
 5. With Lemma 8.63's shares the factor (1 - (b - a)a_1)_+ is essentially 1.
 4. Comparison with fresh inputs: from  shifted value <= A_p + (C_y + C*)/a  and  shifted value = A* + C*/a + e(y)/a
    follows A* - A_p <= (C_y - e(y))/a = L/a (symbolic).
"""
import itertools, sys
import sympy as sp
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

k, i, j, b, a = sp.symbols('k i j b a', real=True)
A = lambda t: (k - t) / (1 - b)
D = lambda t: 1 + (1 - b) * A(t)
check("1 (1 - b) a_{i-1} = D_i identically", sp.simplify((1 - b) * A(i - 1) - D(i)) == 0)
check("1 (1 - b) a_j - D_i = i - 1 - j >= 0 for j <= i - 1", sp.simplify((1 - b) * A(j) - D(i) - (i - 1 - j)) == 0)
Abad = lambda t: (k - t)
check("1c control: a_i = k - i gives (1 - b) a_{i-1} - D_i = -b(k - i + 1) + ... != 0",
      sp.simplify((1 - b) * Abad(i - 1) - (1 + (1 - b) * Abad(i))) != 0)
# 2. depth rule
ok2 = sp.simplify(D(i) - (1 - a) * A(i) - (1 - (b - a) * A(i))) == 0
vals = []
for (kk, aa, bb) in ((4, 0.1, 0.3), (6, 0.2, 0.25), (3, 0.05, 0.6)):
    ai = [(kk - t) / (1 - bb) for t in range(1, kk + 1)]
    for w in (aa, (aa + bb) / 2, bb):
        ok2 &= all((1 - bb) * x <= (1 - w) * x + 1e-12 for x in ai)          # free upward
        ok2 &= all(-(1 - w) * x >= -(1 - aa) * x - 1e-12 for x in ai)        # downward bound
    depths = [1 - (bb - aa) * x for x in ai]
    ok2 &= min(depths) == depths[0]
    vals.append(max(0.0, depths[0]))
check("2 depth rule: upward free at (1-b)a_i, downward bound -(1-a)a_i, final depths 1-(b-a)a_i, least at i = 1", ok2,
      "factors " + ", ".join(f"{v:.3f}" for v in vals))
w_out = 0.5; bb = 0.3; x = 3.0
check("2c control: a share w > b makes (1 - b) a_i > (1 - w) a_i, so the read is not free", (1 - bb) * x > (1 - w_out) * x)
# 3. digit gate
ok3 = True
for p in (2, 3, 5):
    for kk in range(1, 5):
        for xs in itertools.product(range(p), repeat=kk):
            X = sum(p ** t * xs[t] for t in range(kk))
            for y in range(p ** kk):
                for ii in range(1, kk + 1):
                    lhs = (X * y - sum(p ** t * xs[t] * y for t in range(ii - 1))) % p ** ii
                    ok3 &= lhs == (p ** (ii - 1) * xs[ii - 1] * y) % p ** ii
        for ii in range(1, kk + 1):
            ok3 &= len({(p ** (ii - 1) * u) % p ** ii for u in range(p)}) == p
        ok3 &= len({sum(p ** t * xs[t] for t in range(kk)) for xs in itertools.product(range(p), repeat=kk)}) == p ** kk
check("3 subtracting lower-digit products leaves p^{i-1} x_i y mod p^i; p^{i-1}: Z/p -> Z/p^i injective; digits <-> one record", ok3)
# 4. comparison algebra
Ap, As, Cy, Cs, ey, aa = sp.symbols('A_p A_star C_y C_star e_y a', positive=True)
# A* + C*/a + e/a <= Ap + (Cy + C*)/a  =>  A* - Ap <= (Cy - e)/a
expr = sp.simplify((Ap + (Cy + Cs) / aa) - (As + Cs / aa + ey / aa) - ((Cy - ey) / aa - (As - Ap)))
check("4 A* - A_p <= (C_y - e(y))/a = L/a follows from the two evaluations of the shifted test", expr == 0)
# 5. cross-check with Lemma 8.63's shares: [a, b] = [v(1 - e^{-B/2}), v(1 + e^{-B/2})], k <= e^L, v <= 1/2, so
#    (b - a) a_1 <= 2 e^{-B/2} e^L / (1 - b) and the factor (1 - (b - a) a_1)_+ tends to 1; log bound = log 4 - B/2 + L
import math
def logbound(x):
    if x ** 15 > 700: return -1e300   # e^{x^15}/2 overwhelms e^{x^14} (x^15 - x^14 > 690 here)
    return math.log(4) - math.exp(x ** 15) / 2 + math.exp(x ** 14)
check("5 with Lemma 8.63's shares and (L, B) = (e_14, e_15), (b - a) a_1 <= 4 e^{L - B/2} is tiny (factor ~ 1)",
      all(logbound(x) < -50 for x in (1.3, 1.5, 2.0, 3.0)), f"log bound at log d = 1.3: {logbound(1.3):.1f}")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
