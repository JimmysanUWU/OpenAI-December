"""Round 177: RH Lemma 7.71 (bounds for the score, (7.77)-(7.78)): the algebra and the interpolation step.

Checks:
 1. the tensor product value: b'h + i0 c + a j0 - i0 j0 = ac + b'h - (a - i0)(c - j0) (sympy), and the final chain
    h(a + b' - i0) + i0(c + h - j0) + a j0 - |AH| = ac + b'h - (a - i0)(c - j0) + ah - |AH|.
 2. a + b' - i0 as a function of two eigenvalues in [0,1]^2 is l1 + l2 - l1 l2 (sum minus product), multi-affine with
    corner values 0 and 1; and the interpolation step: a function separately convex in (l1, l2) lies below the bilinear
    interpolation of its corner values (random maxima of bilinear pieces plus convex terms). Control: a function concave
    in one variable exceeds its interpolation.
 3. for lengths normalized to [0,1] the product bound h(a + b' - i0) is no larger than either trivial bound.
"""
import random
import numpy as np
import sympy as sp
random.seed(177); rng = np.random.default_rng(177)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)

a, bp, c, h, i0, j0, AH = sp.symbols("a b' c h i0 j0 AH")
ok1 = sp.expand(bp*h + i0*c + a*j0 - i0*j0 - (a*c + bp*h - (a - i0)*(c - j0))) == 0
ok1 &= sp.expand(h*(a + bp - i0) + i0*(c + h - j0) + a*j0 - AH - (a*c + bp*h - (a - i0)*(c - j0) + a*h - AH)) == 0
report("tensor product value and the final chain of Lemma 7.71 (exact)", ok1)

def g(l1, l2): return l1 + l2 - l1*l2
ok2 = all(g(x, y) in (0, 1) for x in (0, 1) for y in (0, 1)) and g(0, 0) == 0
grid = np.linspace(0, 1, 41)
worst = -1e9; ctrl = 0
def bilin(F, x, y):
    return F(0, 0)*(1 - x)*(1 - y) + F(1, 0)*x*(1 - y) + F(0, 1)*(1 - x)*y + F(1, 1)*x*y
for _ in range(400):
    K = random.randint(1, 5); co = rng.normal(0, 1, (K, 4)); cu = rng.uniform(0, 2, 2)
    # separately convex: max of separately affine (bilinear) pieces plus convex terms in each variable
    F = lambda x, y, co=co, cu=cu: max(co[k, 0] + co[k, 1]*x + co[k, 2]*y + co[k, 3]*x*y for k in range(K)) + cu[0]*x*x + cu[1]*y*y
    ex = max(F(x, y) - bilin(F, x, y) for x in grid for y in grid)
    worst = max(worst, ex)
    Fc = lambda x, y, co=co: co[0, 0] - abs(co[0, 1]) * x*x + co[0, 2]*y          # concave in x
    ctrl += max(Fc(x, y) - bilin(Fc, x, y) for x in grid for y in grid) > 1e-9
ok2 &= worst <= 1e-9
report("separately convex functions stay below the bilinear interpolation of their corner values (worst excess %.1e)" % worst, ok2)
report("control: concavity in one variable breaks the bound (%d of 400)" % ctrl, ctrl > 0)

ok3 = True
for _ in range(5000):
    H = rng.uniform(0, 1); G = rng.uniform(0, 1)
    ok3 &= H*G <= min(H, G) + 1e-12
report("for lengths normalized to [0,1] the product bound h*g is at most both trivial bounds", ok3)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
