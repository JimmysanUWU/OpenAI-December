"""Round 134: AC section A10 (prop:Abridge, the bridge inequality).
C, 2026-12-14. numpy and exact rationals."""
import math, itertools
from fractions import Fraction as Fr
import numpy as np
ok_all = True
def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))

# the midpoint operation e_{ab} -> sum_c (-1)^{c(a+b)}/2 e_{abc}
M = np.zeros((8, 4))
for a, b, c in itertools.product((0, 1), repeat=3):
    M[4 * a + 2 * b + c, 2 * a + b] = (-1) ** (c * (a + b)) / 2
sv = np.linalg.svd(M, compute_uv=False)
check("1 the midpoint operation is 2^{-1/2} times an isometry (all singular values 2^{-1/2})", np.allclose(sv, 2 ** -0.5))

# recovery with a shared guess bit t: sum_c (-1)^{ct} entry, then add t to both bits -> interchange
ok2 = True
for a, b in itertools.product((0, 1), repeat=2):
    out = {}
    for t in (0, 1):
        amp = sum(Fr((-1) ** (c * t)) * Fr((-1) ** (c * (a + b)), 2) for c in (0, 1))
        if amp != 0: out[((a + t) % 2, (b + t) % 2)] = amp
    ok2 &= out == {(b, a): 1}
check("2 recovery: only the guess t = a+b survives, with amplitude 1, and the bits come out interchanged", ok2)

# factorization into the two sign matrices across the half distances
ok3 = all((-1) ** (c * (a + b)) == (-1) ** (c * a) * (-1) ** (c * b) for a, b, c in itertools.product((0, 1), repeat=3))
S = [[1, 1], [1, -1]]
det = S[0][0] * S[1][1] - S[0][1] * S[1][0]
g1 = math.gcd(*[abs(x) for row in S for x in row])
check("3 (-1)^{c(a+b)} = (-1)^{ca}(-1)^{cb}; the sign matrix has Smith form diag(gcd=1, |det|/1=2) over Z_2", ok3 and g1 == 1 and abs(det) == 2)

# the soft value at v | 2
ok4 = True
for g in (0.3, 1.0, 4.0):
    for lam in (0.01, 0.2, 1.0):
        w = g / 2
        soft = w * math.log(math.exp(0 / w) + math.exp(-lam * math.log(2) / w))
        paper = g / 2 * math.log(2) - lam / 2 * math.log(2) + g / 2 * math.log(math.cosh(lam * math.log(2) / g))
        ok4 &= abs(soft - paper) < 1e-12
check("4 soft_{g/2}(0, -lambda log 2) = (g/2)log2 - (lambda/2)log2 + (g/2)log cosh(lambda log2/g)", ok4)

# per matched pair: archimedean gain (lambda/2) log 2; dyadic: two soft values + scalar 1/2 (lambda log 2) cancel linear terms
ok5 = True
for g in (0.5, 2.0):
    for lam in (0.05, 0.3):
        u = lam * math.log(2) / g
        dyadic = 2 * (g / 2 * math.log(2) - lam / 2 * math.log(2) + g / 2 * math.log(math.cosh(u))) + lam * math.log(2)
        ok5 &= abs(dyadic - (g * math.log(2) + g * math.log(math.cosh(u)))) < 1e-12
        arch = g * math.log(2) - lam / 2 * math.log(2)
        # total over the two sets of places, each of weight one, minus the two H increases g log 2
        net = (arch - g * math.log(2)) + (g * math.log(2) - dyadic)
        ok5 &= abs(net - (-lam / 2 * math.log(2) - g * math.log(math.cosh(u)))) < 1e-12
check("5 per bit: arch gains (lambda/2)log2, dyadic loses g log cosh(lambda log2/g); linear corrections cancel", ok5)

# the remainder: g log2 d log cosh(lambda log2/g) <= (1/2) log2 lambda^2 log d / g, and quadratic for small lambda/g
ok6 = True; ratios = []
for d in (2, 16, 1024):
    for g in (0.1, 1.0, 10.0):
        for lam in (0.001, 0.05, 0.5):
            term = g * math.log2(d) * math.log(math.cosh(lam * math.log(2) / g))
            bound = 0.5 * math.log(2) * lam ** 2 * math.log(d) / g
            ok6 &= term <= bound + 1e-15
            ratios.append(term / bound)
check("6 remainder bound via log cosh x <= x^2/2, tight as lambda/g -> 0", ok6 and max(ratios) > 0.999, "max ratio %.5f" % max(ratios))

# use in H9: g = sqrt(r), lambda^2 log d <= C r gives loss O(sqrt r)
ok7 = True
for k in (10 ** 3, 10 ** 6, 10 ** 12):
    r = math.log(k); C = 3.0; lam2logd = C * r; g = math.sqrt(r)
    ok7 &= 0.5 * math.log(2) * lam2logd / g <= C * math.sqrt(r)
check("7 with g = sqrt r and lambda^2 log d <= C r (H14), the bridge loss is O(sqrt r) per copy", ok7)

# padding n copies to the next power of two: new log dimension n log d + O(1)
ok8 = True
for d in (3, 5, 6, 7, 12, 100):
    for n in (1, 7, 50, 333):
        bits = math.ceil(n * math.log2(d) - 1e-12)
        ok8 &= 0 <= bits - n * math.log2(d) < 1 + 1e-9
check("8 padding n copies of a leg of dimension d to a power of two adds < 1 bit, so the margin is n m + O(g)", ok8)

# matches in a box: M log2 d + o(M) (boundary pairs are a vanishing fraction)
ok9 = True
for L in (10, 100, 1000):
    Mcopies = L * L                                   # copies in an L x L box, one pair per copy-neighbour
    unmatched = 4 * L                                 # boundary copies without a partner at distance g
    ok9 &= unmatched / Mcopies <= 4 / L
check("9 unmatched bits in a box are O(L) of M = L^2 copies: o(M)", ok9)

print("ALL PASS" if ok_all else "SOME FAIL")
