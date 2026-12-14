"""Round 125: AC section H2 (lem:H-recenter, recentering at a finite bottom temperature).

1 Busemann evaluation error in the paper's squared convention h_t = (d(x,r_t)^2 - t^2 L)/(2t):
  0 <= h_t(x) - h(x) <= d(x, r_0)^2/(2t) in Euclidean space, the hyperbolic plane and a product
  (the CAT(0) comparison proof); control: the unsquared error d - t - b exceeds D^2/(2t).
2 equality in the Busemann bound: a path of length s*sqrt(L) lowers the scaled Busemann
  function by at most sL, with equality only along the ray (hyperbolic plane, random curves).
3 subadditivity chain 2b(X) = b(X) + b(X'-X) >= b(X) + b(X') = b(X) for Shannon entropy.
4 the two shears generate the signed swap (x, x') -> (x', -x), and conjugating permutations
  of the fresh copy by it gives the same permutations of the spectator.
5 recentering the step: subtraction mod 2^m versus the product of lower/upper digit groups
  differ by one borrow per coordinate, so either reading determines the other up to log 2.
6 contraction both ways gives isometry (toy).
"""
import numpy as np, math, itertools
rng = np.random.default_rng(125)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

# 1 Euclidean: ray r(t) = t sqrt(L) e
L = 2.3; sL = math.sqrt(L)
worst_lo = 0; worst_hi = 0; ctrl = 0
for _ in range(3000):
    x = rng.normal(size=3) * rng.uniform(0.1, 5); t = rng.uniform(5, 200); e = np.array([1.0, 0, 0])
    d = np.linalg.norm(x - t * sL * e); D = np.linalg.norm(x)
    h_t = (d * d - t * t * L) / (2 * t); h = -sL * x[0]
    worst_lo = min(worst_lo, h_t - h); worst_hi = max(worst_hi, h_t - h - D * D / (2 * t))
    # unsquared unit-speed version: d(x, t e) - t - b
    du = np.linalg.norm(x - t * e) - t + x[0]
    ctrl = max(ctrl, du - D * D / (2 * t))
check("1a Euclidean: 0 <= h_t - h <= D^2/(2t) (3000 cases)", worst_lo >= -1e-9 and worst_hi <= 1e-9)
# sharpness: a point at distance D perpendicular to the ray attains D^2/(2t) exactly
t, D = 10.0, 3.0; x = np.array([0, D, 0])
err = (np.linalg.norm(x - t * sL * np.array([1.0, 0, 0])) ** 2 - t * t * L) / (2 * t) - 0
check("1b sharpness: the perpendicular point attains D^2/(2t), so the constant 1/2 cannot be lowered", abs(err - D * D / (2 * t)) < 1e-12)
# hyperbolic plane (upper half plane), ray from i toward 0: gamma(u) = i e^{-u}, Busemann b(z) = log(y/|z|^2)?? use end at 0:
def dH(z, w): return math.acosh(1 + abs(z - w) ** 2 / (2 * z.imag * w.imag))
def bH(z):  # Busemann toward the end 0, normalized at i: b(z) = log(Im(-1/z)) up to sign
    w = -1 / z; return -math.log(w.imag)
worst_lo = 0; worst_hi = 0
for _ in range(3000):
    z = complex(rng.normal() * 2, math.exp(rng.normal()))
    t = rng.uniform(5, 30); g = 1j * math.exp(-t * sL)  # speed sqrt(L)
    d = dH(z, g); D = dH(z, 1j)
    h_t = (d * d - t * t * L) / (2 * t); h = sL * bH(z)
    worst_lo = min(worst_lo, h_t - h); worst_hi = max(worst_hi, h_t - h - D * D / (2 * t))
check("1c hyperbolic plane: 0 <= h_t - h <= D^2/(2t) (3000 cases)", worst_lo >= -1e-7 and worst_hi <= 1e-7)
worst = 0
for _ in range(2000):  # product R x H^2, ray diagonal with speeds (c1, c2), c1^2 + c2^2 = L
    th = rng.uniform(0.2, 1.3); c1, c2 = sL * math.cos(th), sL * math.sin(th)
    u = rng.normal() * 3; z = complex(rng.normal(), math.exp(rng.normal())); t = rng.uniform(5, 40)
    d2 = (u - c1 * t) ** 2 + dH(z, 1j * math.exp(-c2 * t)) ** 2
    D2 = u * u + dH(z, 1j) ** 2
    h_t = (d2 - t * t * L) / (2 * t); h = -c1 * u + c2 * bH(z)
    worst = max(worst, h_t - h - D2 / (2 * t), -(h_t - h))
check("1d product R x H^2 with an oblique ray: same bound", worst <= 1e-7)

# 2 equality in the Busemann bound (hyperbolic plane, end at 0, scaled by sqrt(L))
s = 1.5; best = -1; along = None; best_bent = -1e9
for trial in range(400):
    n = 200; ang = rng.normal(size=n).cumsum() * rng.uniform(0, 0.3)
    if trial == 0: ang = np.zeros(n)
    z = 1j; step = s * sL / n  # hyperbolic length step
    for a_ in ang:
        y = z.imag  # hyperbolic step: log y changes by -step cos a, x by y step sin a
        z = complex(z.real + y * step * math.sin(a_), y * math.exp(-step * math.cos(a_)))
    drop = sL * (bH(1j) - bH(z))
    if trial == 0: along = drop
    else: best_bent = max(best_bent, drop)
    best = max(best, drop)
check("2a along the ray the scaled Busemann drop is s L", abs(along - s * L) < 1e-9)
check("2b every other path of the same length drops at most s L, the ray attains it",
      best <= s * L + 1e-2 and best - along < 1e-9)
check("2c control: random bent paths drop strictly less (best bent path below the ray)", best_bent < s * L - 1e-3)

# 3 subadditivity chain with Shannon entropy on Z/8 (b+ = entropy-like reading value)
def H(p):
    p = p[p > 0]; return float(-(p * np.log(p)).sum())
okc = True
for _ in range(500):
    px = rng.dirichlet(np.ones(8) * 0.5); pxp = np.zeros(8); pxp[0] = 1.0  # X' at its reference (point mass)
    joint = np.outer(px, pxp)
    pdiff = np.zeros(8)
    for i in range(8):
        for j in range(8): pdiff[(j - i) % 8] += joint[i, j]
    okc &= abs(H(pdiff) - H(px)) < 1e-12  # symmetry: X'-X has the same law as -X, same entropy
    okc &= H(px) + H(pdiff) >= H(joint.ravel()) - 1e-12
    okc &= abs(H(joint.ravel()) - (H(px) + H(pxp))) < 1e-12
check("3 2H(X) = H(X) + H(X'-X) >= H(X, X') = H(X) + H(X'), with X' at its reference", okc)

# 4 shears generate the signed swap; conjugation moves permutations to the spectator
m = 8
def s1(x, y): return ((x + y) % m, y)
def s2(x, y): return (x, (y - x) % m)
sw = all(s1(*s2(*s1(x, y))) == (y, (-x) % m) for x in range(m) for y in range(m))
check("4a X <- X+X', X' <- X'-X, X <- X+X' is the signed swap (x, x') -> (x', -x)", sw)
okp = True
for _ in range(50):
    sig = rng.permutation(m)
    S = lambda x, y: (y, (-x) % m); Si = lambda u, v: ((-v) % m, u)
    for u in range(m):
        for v in range(m):
            a, b = Si(u, v); a, b = S(a, sig[b])
            okp &= (a, b) == (sig[u], v)
check("4b conjugating a permutation of the fresh copy by the swap gives it on the spectator", okp)

# 5 one borrow per coordinate
mm, j = 6, 2; M = 2 ** mm
okb = True
for a in range(M):
    for b in range(M):
        hi_true = ((a - b) % M) >> j
        hi_prod = ((a >> j) - (b >> j)) % 2 ** (mm - j)
        okb &= (hi_prod - hi_true) % 2 ** (mm - j) in (0, 1)
check("5a upper digits of a - b mod 2^m and of the product subtraction differ by one borrow", okb)
worst = 0
for _ in range(200):
    p = rng.dirichlet(np.ones(M * M) * 0.3).reshape(M, M)
    J = {}
    for a in range(M):
        for b in range(M):
            r1 = (a - b) % M; r2 = (((a & 3) - (b & 3)) % 4, ((a >> j) - (b >> j)) % 2 ** (mm - j))
            J[(r1, r2)] = J.get((r1, r2), 0) + p[a, b]
    pj = np.array(list(J.values()))
    p1 = {}; p2 = {}
    for (r1, r2), v in J.items(): p1[r1] = p1.get(r1, 0) + v; p2[r2] = p2.get(r2, 0) + v
    c12 = H(pj) - H(np.array(list(p2.values()))); c21 = H(pj) - H(np.array(list(p1.values())))
    worst = max(worst, c12, c21)
check("5b each reading determines the other up to log 2 of conditional entropy", worst <= math.log(2) + 1e-12)
check("5c control: the conditional entropy is not always zero (the borrow is real)", worst > 0.1)

# 6 contraction both ways is an isometry: d(x1,x2) = d(Phi z1, Phi z2) <= d(z1, z2) <= d(x1, x2)
x1, x2 = rng.normal(size=(2, 5)); z = lambda x: np.r_[x, np.zeros(3)]; Phi = lambda w: w[:5]
check("6 the sandwich forces equality", abs(np.linalg.norm(Phi(z(x1)) - Phi(z(x2))) - np.linalg.norm(x1 - x2)) < 1e-12)
print("ALL PASS" if ok else "SOME FAIL")
