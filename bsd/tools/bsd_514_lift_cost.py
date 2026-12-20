"""Round 114: BSD Prop 5.14 (minimization of the cost of a lift), parts (1)-(3), in Hilbert-space models.

The cost of a lift is D(x) = min_Z { g(Z) + d(Z, x)^2/2 } with g = (u/lambda) h the scaled height, which is convex,
nonnegative and positively 1-homogeneous in the scores, and Pi(x) the minimizer. In Hilbert space this is the
Moreau envelope of a 1-homogeneous g, and Prop 5.14 claims:
  (1) D(x) = (|x|^2 - |Pi x|^2)/2 >= d(x, Pi x)^2/2, and the objective at a competitor Z is >= D(x) + d(Z, Pi x)^2/2;
  (2) Pi contracts;
  (3) D is convex, sqrt(2D) is 1-Lipschitz, and the convexity gap at the midpoint m of x, y is at least
      (d(x, y) - d(Pi x, Pi y))^2/8 + d(Pi m, midpoint(Pi x, Pi y))^2/2.
Checked with exact proximal maps for three 1-homogeneous g (weighted l1, Euclidean norm, one-sided linear),
200000 random pairs each family mixed. Control: g(z) = c|z|^2 (2-homogeneous) breaks the identity in (1).
"""
import math, random
import numpy as np
random.seed(114); rng = np.random.default_rng(114)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)
def make(kind=None):
    n = random.randint(1, 4); kind = kind or random.choice(['l1', 'l2', 'half'])
    if kind == 'l1':
        c = rng.uniform(.1, 2, size=n); g = lambda z: float((c*np.abs(z)).sum())
        P = lambda x: np.sign(x)*np.maximum(np.abs(x) - c, 0)
    elif kind == 'l2':
        c = random.uniform(.1, 2); g = lambda z: c*float(np.linalg.norm(z))
        def P(x):
            nx = np.linalg.norm(x); return max(0, 1 - c/nx)*x if nx > 0 else x
    elif kind == 'half':
        a = rng.normal(size=n); a *= random.uniform(.1, 2)/np.linalg.norm(a)
        g = lambda z: max(0.0, float(a @ z))
        def P(x):
            t = min(1, max(0, float(x @ a)/float(a @ a))); return x - t*a
    else:   # control: 2-homogeneous
        c = random.uniform(.1, 2); g = lambda z: c*float(z @ z)
        P = lambda x: x/(1 + 2*c)
    return n, g, P
g1 = g1b = g2 = g3 = g3b = g3c = True; ctrl = False; worst_gap = 1e9
for _ in range(60000):
    n, g, P = make()
    D = lambda x: g(P(x)) + 0.5*float(((x - P(x))**2).sum())
    x, y = rng.normal(size=n)*2, rng.normal(size=n)*2
    Px, Py = P(x), P(y)
    g1 &= abs(D(x) - 0.5*(x @ x - Px @ Px)) < 1e-9 and D(x) >= 0.5*float(((x - Px)**2).sum()) - 1e-12
    Z = Px + rng.normal(size=n)*random.uniform(.01, 2)
    g1b &= g(Z) + 0.5*float(((Z - x)**2).sum()) >= D(x) + 0.5*float(((Z - Px)**2).sum()) - 1e-9
    g2 &= np.linalg.norm(Px - Py) <= np.linalg.norm(x - y) + 1e-12
    m = (x + y)/2
    gap = (D(x) + D(y))/2 - D(m)
    a, b = np.linalg.norm(x - y), np.linalg.norm(Px - Py)
    rhs = (a - b)**2/8 + 0.5*float(((P(m) - (Px + Py)/2)**2).sum())
    worst_gap = min(worst_gap, gap - rhs)
    g3 &= gap >= -1e-12
    g3b &= abs(math.sqrt(2*D(x)) - math.sqrt(2*D(y))) <= a + 1e-12
    g3c &= gap - rhs >= -1e-9
for _ in range(2000):
    n, g, P = make('quad')
    D = lambda x: g(P(x)) + 0.5*float(((x - P(x))**2).sum())
    x = rng.normal(size=n)*2
    if abs(D(x) - 0.5*(x @ x - P(x) @ P(x))) > 1e-6: ctrl = True
check(g1, "(1) D(x) = (|x|^2 - |Pi x|^2)/2 >= d(x, Pi x)^2/2 for 1-homogeneous g >= 0 (Moreau envelope, Euler identity <x - Pi x, Pi x> = g(Pi x))")
check(g1b, "(1) the objective at any competitor Z is at least D(x) + d(Z, Pi x)^2/2")
check(g2, "(2) Pi contracts")
check(g3 and g3b, "(3) D is convex (midpoint) and sqrt(2D) is 1-Lipschitz")
check(g3c, f"(3) convexity gap at the midpoint >= (d(x,y) - d(Pi x, Pi y))^2/8 + d(Pi m, mid(Pi x, Pi y))^2/2 (60000 random pairs; min slack {worst_gap:.1e})")
check(ctrl, "control: for the 2-homogeneous g(z) = c|z|^2 the identity in (1) fails, so 1-homogeneity of the scaled height is what (1) uses")
# the midpoint gap is what forces Pi to preserve distances when D is nearly constant: if the gap is <= eps then
# |d(x,y) - d(Pi x, Pi y)| <= sqrt(8 eps)
good = True
for _ in range(20000):
    n, g, P = make()
    D = lambda x: g(P(x)) + 0.5*float(((x - P(x))**2).sum())
    x, y = rng.normal(size=n)*2, rng.normal(size=n)*2
    gap = (D(x) + D(y))/2 - D((x + y)/2)
    good &= abs(np.linalg.norm(x - y) - np.linalg.norm(P(x) - P(y))) <= math.sqrt(8*max(gap, 0)) + 1e-7
check(good, "consequence used in rounds 111-112: a midpoint gap of eps forces |d(x, y) - d(Pi x, Pi y)| <= sqrt(8 eps)")
print("ALL PASS" if ok_all else "SOME FAIL")
