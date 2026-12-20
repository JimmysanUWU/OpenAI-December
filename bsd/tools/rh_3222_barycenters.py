"""Round 61: RH Section 3.2.2.2, barycenters in complete CAT(0) spaces (Sturm), tested in the hyperbolic plane.

 (3.6) variance inequality: E d(z, Z)^2 >= E d(b, Z)^2 + d(z, b)^2 for the barycenter b of a finitely supported Z;
 Sturm's inductive means S_j = S_{j-1} moved 1/j of the way to a new sample: E d(S_j, b)^2 <= Var/j  (from
 (1 - 1/j)^2 E d(S_{j-1}, b)^2 + Var/j^2); and Jensen for a convex Lipschitz function (here distance to a point).
Model: hyperboloid H^2 (curvature -1, CAT(0)); a Euclidean control would satisfy (3.6) with equality.
"""
import numpy as np, math
rng = np.random.default_rng(61)
def lor(x, y): return -x[0] * y[0] + x[1] * y[1] + x[2] * y[2]
def dist(x, y): return math.acosh(max(1.0, -lor(x, y)))
def logm(x, y):
    d = dist(x, y)
    if d < 1e-7: return np.zeros(3)
    u = (y + lor(x, y) * x); return d * u / math.sinh(d)          # |u| = sinh d exactly
def renorm(x):
    x = np.array(x, dtype=float); x[0] = math.sqrt(1.0 + x[1] ** 2 + x[2] ** 2); return x   # back onto the hyperboloid
def expm(x, v):
    v = v + lor(x, v) * x                       # project to the tangent space at x
    n = math.sqrt(max(lor(v, v), 0.0))
    if n < 1e-14: return x
    return renorm(math.cosh(n) * x + math.sinh(n) * v / n)
def point(r, th): return np.array([math.cosh(r), math.sinh(r) * math.cos(th), math.sinh(r) * math.sin(th)])
def geo(x, y, t): return expm(x, t * logm(x, y))
ok = True
worst_gap = 1e9
for trial in range(40):
    k = int(rng.integers(3, 8)); Z = [point(rng.uniform(0, 3), rng.uniform(0, 2 * math.pi)) for _ in range(k)]
    b = Z[0]
    for _ in range(4000):
        g = sum(logm(b, z) for z in Z) / k; b = expm(b, 0.1 * g)
    var = np.mean([dist(b, z) ** 2 for z in Z])
    for _ in range(20):
        zz = point(rng.uniform(0, 4), rng.uniform(0, 2 * math.pi))
        lhs = np.mean([dist(zz, z) ** 2 for z in Z]); rhs = var + dist(zz, b) ** 2
        worst_gap = min(worst_gap, lhs - rhs); ok &= lhs >= rhs - 1e-6
    # Sturm's inductive means
    J = 400; errs = []
    for rep in range(60):
        S = Z[int(rng.integers(k))]
        for j in range(2, J + 1):
            S = geo(S, Z[int(rng.integers(k))], 1.0 / j)
        errs.append(dist(S, b) ** 2)
    ok &= np.mean(errs) <= 2.0 * var / J + 1e-3
    # Jensen for f = distance to a fixed point (convex, 1-Lipschitz in CAT(0))
    p = point(1.0, 0.3)
    ok &= dist(b, p) <= np.mean([dist(z, p) for z in Z]) + 1e-6
print(f"(3.6) holds on 40 random configurations x 20 points (smallest slack {worst_gap:.3e} >= 0; strict in curvature -1)")
print("Sturm's inductive means: E d(S_J, b)^2 <= 2 Var/J at J = 400; Jensen for distance to a point")
print("PASS" if ok else "FAIL")
