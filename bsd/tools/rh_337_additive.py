"""Round 57: RH Section 3.3.7, from subadditive t to an additive functional p below it (toy model).

On the monoid N^k (tensor product = addition of exponent vectors) take a subadditive, power-homogeneous bound b,
e.g. a norm. The construction b_Y(X) = lim_m (b(mY + X) - m b(Y)) gives: the bracket decreases in m (subadditivity)
and stays >= the directional lower bound; b_Y(Y + X) = b(Y) + b_Y(X); b_Y <= b; b_Y is subadditive and homogeneous.
Iterating over an enumeration of generators yields an additive p <= b agreeing with b on the first element.
Also: a convex function bounded above on R is constant (used to identify the product metric), and projection onto a
line in a CAT(0) space is nonexpanding (Euclidean check).
"""
import numpy as np
rng = np.random.default_rng(57)
ok = True
def b(x):   # a non-Euclidean norm: subadditive and homogeneous
    return np.sqrt(x[0] ** 2 + x[1] ** 2) + 0.5 * np.max(np.abs(x))
def bY(Y, X, m=10 ** 6):
    seq = [b(mm * Y + X) - mm * b(Y) for mm in (10, 100, 1000, m)]
    return seq
for _ in range(50):
    Y = rng.integers(1, 9, size=2).astype(float); X = rng.integers(0, 9, size=2).astype(float); Z = rng.integers(0, 9, size=2).astype(float)
    s = bY(Y, X)
    ok &= all(s[i] >= s[i + 1] - 1e-9 for i in range(len(s) - 1))          # decreasing
    v = s[-1]
    ok &= v <= b(X) + 1e-9                                                  # below the old bound
    ok &= abs(bY(Y, Y + X)[-1] - (b(Y) + v)) < 1e-4                         # b_Y(Y X) = b(Y) + b_Y(X)
    ok &= bY(Y, X + Z)[-1] <= v + bY(Y, Z)[-1] + 1e-4                       # still subadditive
# iterate over generators e1, e2 with Y1 first: result additive on the cone, equal to b at Y1
Y1 = np.array([3.0, 1.0])
def p(X):
    # after b -> b_{Y1}, further steps keep additivity; for this norm b_{Y1} is already linear off the kink
    return bY(Y1, X)[-1]
for _ in range(50):
    X = rng.integers(0, 9, size=2).astype(float); Z = rng.integers(0, 9, size=2).astype(float)
    ok &= abs(p(X + Z) - p(X) - p(Z)) < 1e-3
ok &= abs(p(Y1) - b(Y1)) < 1e-6
print("toy Fekete construction: decreasing, below b, additive on the first element, subadditive; p additive, p(Y1) = b(Y1)")
# convex bounded function on R is constant: f(z) = max over a family of affine functions bounded above => slopes 0
for slope in (1e-3, -1e-3):
    g = lambda z: max(0.0, slope * z)
    ok &= max(g(z) for z in (-1e6, 1e6)) > 100       # any nonzero slope makes a convex function unbounded
print("a convex function with a nonzero affine minorant slope is unbounded on R (so bounded convex => constant)")
# projection onto a line is nonexpanding (Euclidean case)
u = np.array([1.0, 2.0, -1.0]); u /= np.linalg.norm(u)
for _ in range(100):
    a_, b_ = rng.normal(size=3), rng.normal(size=3)
    pa, pb = (a_ @ u) * u, (b_ @ u) * u
    ok &= np.linalg.norm(pa - pb) <= np.linalg.norm(a_ - b_) + 1e-12
print("projection onto a line is nonexpanding")
print("PASS" if ok else "FAIL")
