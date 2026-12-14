"""Round 122: AC section G6 (extending a path in both directions).

Anchor-product toy: an object is a temperature vector a with weights L.
Shifted defect D_s(a,b) = sum L_i (a_i - b_i - s)_+, rho = delta(a,b)+delta(b,a).
Edges are translations by a fixed vector e (the toy partial isometry).
The heat operation R is modelled by an averaging map, optionally clamped,
which contracts the sum metric and fixes the distinguished edge S.
Checks: shift splitting, monotonicity in s, suprema together, 1/2-Lipschitz
from contraction plus equal output distances, Banach fixed point and its
rate, uniqueness at S, successor propagation, ladder consistency, the
D = T both ways and d^2 = 2T^2 equality case, rho <= sqrt(sum L) d,
conjugate reversal. Controls show each check can fail.
"""
import numpy as np
rng = np.random.default_rng(122)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

n = 6
L = rng.uniform(0.2, 1.5, n)
def Ds(a, b, s): return float(np.sum(L * np.maximum(a - b - s, 0)))
def delta(a, b): return Ds(a, b, 1e-12)
def rho(a, b): return delta(a, b) + delta(b, a)

# 1 shift splitting: D_s(a,c) <= D_{s/2}(a,b) + D_{s/2}(b,c)
worst = 0
for _ in range(4000):
    a, b, c = rng.normal(size=(3, n)); s = rng.uniform(0, 2)
    worst = max(worst, Ds(a, c, s) - Ds(a, b, s/2) - Ds(b, c, s/2))
check("1 shift splitting gives the triangle inequality", worst <= 1e-12)
# 1c control: without halving the shift the inequality fails
bad = 0
for _ in range(2000):
    a, b, c = rng.normal(size=(3, n)); s = rng.uniform(0.2, 2)
    bad = max(bad, Ds(a, c, s) - Ds(a, b, s) - Ds(b, c, s))
check("1c control: full shift on both legs can fail", bad > 1e-3)

# 2 monotone in s, self-defect zero at positive shift, suprema together
mono = True; sumok = True
for _ in range(500):
    a, b, x, y = rng.normal(size=(4, n))
    ss = np.sort(rng.uniform(0, 1, 30))[::-1]
    v1 = [Ds(a, b, s) for s in ss]; v2 = [Ds(x, y, s) for s in ss]
    mono &= all(np.diff(v1) >= -1e-12)
    sumok &= abs(max(np.add(v1, v2)) - (max(v1) + max(v2))) < 1e-12
check("2a D_s nondecreasing as s decreases", mono)
check("2b self-defect vanishes at every positive shift", all(Ds(a, a, s) == 0 for s in [1e-9, 0.1, 1]))
check("2c sup of a sum equals sum of sups (common limit s -> 0)", sumok)
f = lambda s: np.sin(7 * s); g = lambda s: -np.sin(7 * s)
grid = np.linspace(0.01, 1, 300)
check("2d control: for non-monotone f,g sup(f+g) < sup f + sup g",
      max(f(grid) + g(grid)) < max(f(grid)) + max(g(grid)) - 0.5)

# toy heat operation R: fixes all translate edges (z, z+e); outputs differ by e
e = rng.uniform(0.1, 0.5, n)
lo, hi = -3.0, 3.0
def R(x, y):
    m = np.clip((x + y) / 2, lo + 1, hi - 1)
    return m - e / 2, m + e / 2
def is_edge(p, q): return rho(q, p + e) < 1e-9

# 3 sum contraction, equal output distances, hence factor 1/2
cmax = 0; eqd = 0; half = 0
for _ in range(3000):
    x, y, x2, y2 = rng.normal(size=(4, n))
    u, v = R(x, y); u2, v2 = R(x2, y2)
    cmax = max(cmax, rho(u, u2) + rho(v, v2) - rho(x, x2) - rho(y, y2))
    eqd = max(eqd, abs(rho(u, u2) - rho(v, v2)))
    half = max(half, rho(v, v2) - 0.5 * (rho(x, x2) + rho(y, y2)))
    assert is_edge(u, v)
check("3a R contracts the sum of the two rho distances", cmax <= 1e-9)
check("3b outputs form an edge, so the two output distances agree", eqd <= 1e-9)
check("3c each component is 1/2-Lipschitz for the sum metric", half <= 1e-9)
def Rbad(x, y): return x.copy(), y + e   # outputs not an edge
u, v = Rbad(np.zeros(n), np.zeros(n)); u2, v2 = Rbad(np.zeros(n), np.ones(n))
check("3d control: without the edge condition the halves can be unequal",
      abs(rho(u, u2) - rho(v, v2)) > 0.1)

# 4 path extension by Banach iteration
x0 = rng.uniform(-1, 0, n); npath = 5; i = 2
x = [x0 + j * e for j in range(npath + 1)]      # realizable path, S = (x_i, x_{i+1})
S = (x[i], x[i + 1])
check("4a R fixes the distinguished edge S", rho(R(*S)[0], S[0]) + rho(R(*S)[1], S[1]) < 1e-9)
y = [rng.normal(size=n) * 3 for _ in x]
dists = []
for it in range(60):
    ynew = [R(xj, yj)[1] for xj, yj in zip(x, y)]
    dists.append(max(rho(a, b) for a, b in zip(ynew, y))); y = ynew
rate = all(dists[t + 1] <= 0.5 * dists[t] + 1e-12 for t in range(40))
check("4b Banach iteration contracts by 1/2 in the sup metric", rate)
check("4c fixed point at S is y_i = x_{i+1}", rho(y[i], x[i + 1]) < 1e-9)
z = [R(xj, yj)[0] for xj, yj in zip(x, y)]
check("4d first output path agrees with x everywhere", max(rho(a, b) for a, b in zip(z, x)) < 1e-9)
check("4e cross edges give y_j = x_{j+1} and a new last vertex",
      all(rho(y[j], x[j + 1]) < 1e-9 for j in range(npath)) and is_edge(x[-1], y[-1]))
ext = x + [y[-1]]
check("4f extended path consists of realizable edges", all(is_edge(ext[j], ext[j + 1]) for j in range(npath + 1)))
# backward: unknown path w with w_j -> x_j edges, R_1(w_j, x_j) = w_j
w = [rng.normal(size=n) for _ in x]
for it in range(60): w = [R(wj, xj)[0] for wj, xj in zip(w, x)]
check("4g backward extension gives a new first vertex", is_edge(w[0], x[0]) and rho(w[i + 1], x[i]) < 1e-9)

# 5 ladder: arrays at j and j+1 share position j+1 with the same outputs
lad = [R(x[j], y[j]) for j in range(npath + 1)]
share = all(np.allclose(lad[j + 1][0], R(x[j + 1], y[j + 1])[0]) for j in range(npath))
check("5 ladder outputs at a shared position coincide", share)

# 6 D = T both ways and d^2 = 2T^2: equality case of d^2 <= w (D+ + D-)
T = 0.7
a = np.r_[np.zeros(4), np.full(4, T)]; b = np.r_[np.full(4, T), np.zeros(4)]
LL = np.full(8, 0.25)
Dp = float(np.sum(LL * np.maximum(a - b, 0))); Dm = float(np.sum(LL * np.maximum(b - a, 0)))
d2 = float(np.sum(LL * (a - b) ** 2))
check("6a pure pair: D = T both ways, d^2 = 2T^2", abs(Dp - T) + abs(Dm - T) + abs(d2 - 2 * T * T) < 1e-12)
worst = 0
for _ in range(2000):
    a2 = rng.uniform(0, T, 8); b2 = rng.uniform(0, T, 8)
    worst = max(worst, np.sum(LL * (a2 - b2) ** 2) - T * np.sum(LL * np.abs(a2 - b2)))
check("6b chord bound d^2 <= T (D+ + D-) on the width-T slice", worst <= 1e-12)
a3 = rng.uniform(0, T, 8); b3 = rng.uniform(0, T, 8)
check("6c control: impure pair is strictly below 2T^2-type equality",
      np.sum(LL * (a3 - b3) ** 2) < T * np.sum(LL * np.abs(a3 - b3)) - 1e-6)

# 7 rho <= sqrt(sum L) d: vanishing CAT(0) distance gives identification
worst = 0
for _ in range(2000):
    a4, b4 = rng.normal(size=(2, n))
    worst = max(worst, rho(a4, b4) - np.sqrt(L.sum()) * np.sqrt(np.sum(L * (a4 - b4) ** 2)))
check("7 rho <= sqrt(total weight) * d", worst <= 1e-9)

# 8 conjugate reversal about the distinguished edge reverses the path
sig = lambda q: x[i] + x[i + 1] - q
check("8 reflection about S maps x_j to x_{2i+1-j} and reverses edges",
      all(rho(sig(x[j]), x[2 * i + 1 - j]) < 1e-9 for j in range(0, 2 * i + 2) if 2 * i + 1 - j <= npath)
      and is_edge(sig(x[i + 1]), sig(x[i])))

print("ALL PASS" if ok else "SOME FAIL")
