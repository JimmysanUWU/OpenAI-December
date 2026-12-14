"""Round 81: Astra's named attack point, AC sections F5-F8: is the state that
attains the phase-test bound (the activation) identified with the canonical
restriction for every frequency list that may vary with k?

Checks
 1 The one list Theorem F.test actually uses: frequencies 2 pi i m / k, each
   -K/2 < m < K/2 twice and the endpoints once, K a power of two with
   k/2 < K <= 2k. Its entries are bounded by pi K/k <= 2 pi for every k (a
   uniformly bounded list whose size 2K grows with k, as the definition
   allows); it is symmetric; k w z at z = j/K gives the character e(m j/K);
   every character mod K appears exactly twice; L = s log K = s r + O(1).
 2 The coupling of F7 is uniform in the law of b on a disk |b| <= A: the
   density of xi + b/2 for any law of b is a mixture of shifted noise
   densities, so one m(A) works for all laws (point masses are the worst case),
   in one real and in two real dimensions; log m(A) is about (A/2 + c)^2/2 for
   noise radius c. Control: as the noise narrows (c -> 0, towards xi = 0, where
   b/2 has atoms) the m needed grows like 1/c, so no m works without noise.
 3 Subadditivity used for coupled sums: for commuting unitary phases,
   d(phi psi x, x) <= d(phi x, x) + d(psi x, x) (random diagonal phases).
 4 Discrete Gaussian entropy, the upper bound for the knot entropy in Prop F.knots:
   log sum_{j in Z^2} exp(-|j|^2/k) + 1 = log k + log pi + 1 + o(1), so r + O(1).
   (The knot law itself only satisfies the upper bound log k + O(1); round 83.)
 5 Lower bound and uniqueness algebra of Theorem F.test: sqrt(L) d >= T L - e r
   gives d^2 >= s T^2 r - 2 s T e r; the CAT(0) midpoint inequality with the
   bound applied to the midpoint gives d(a,b)^2 <= 4 (excess) (Euclidean and
   hyperbolic samples).
 6 Residue gain in Theorem F.diamond: (u - l) log K / r -> T, slowly (O(1/r)).
"""
import cmath
import math
import random

random.seed(81)
OK = True


def report(name, ok):
    global OK
    OK = OK and ok
    print(("PASS " if ok else "FAIL ") + name)


# ---------- 1 the list used by Theorem F.test ----------
ok1 = True
for k in [3, 10, 100, 1000, 12345, 10 ** 6, 10 ** 9]:
    K = 1
    while K <= k / 2:
        K *= 2
    ok1 &= k / 2 < K <= 2 * k
    if K <= 4096:
        ms = [m for m in range(-K // 2 + 1, K // 2) for _ in range(2)] + ([-K // 2, K // 2] if K >= 2 else [0, 0])
        freqs = [2 * math.pi * m / k for m in ms]
        ok1 &= len(ms) == 2 * K
        ok1 &= max(abs(f) for f in freqs) <= 2 * math.pi + 1e-12
        ok1 &= sorted(freqs) == sorted(-f for f in freqs)
        for j in random.sample(range(K), min(K, 5)):
            for m in random.sample(ms, min(len(ms), 5)):
                ok1 &= abs(cmath.exp(k * (2j * math.pi * m / k) * (j / K)) - cmath.exp(2j * math.pi * m * j / K)) < 1e-9
        cnt = {}
        for m in ms:
            cnt[m % K] = cnt.get(m % K, 0) + 1
        ok1 &= len(cnt) == K and all(c == 2 for c in cnt.values()) if K >= 2 else True
    ok1 &= abs(math.log(K) - math.log(k)) <= math.log(2) + 1e-12
    ok1 &= math.pi * K / k <= 2 * math.pi
report("1 the F.test list is bounded by 2 pi for every k, symmetric, gives each character twice; log K = r + O(1)", ok1)

# ---------- 2 uniformity of m(A) over laws of b ----------
c = 0.5  # noise: smooth bump on [-c, c]


def bump(x):
    if abs(x) >= c:
        return 0.0
    return math.exp(-1 / (1 - (x / c) ** 2))


Zb = sum(bump(-c + (i + 0.5) * 2 * c / 20000) for i in range(20000)) * 2 * c / 20000
noise = lambda x: bump(x) / Zb
gamma = lambda x: math.exp(-x * x / 2) / math.sqrt(2 * math.pi)


def m_needed_point(A, grid=4001):
    # worst case over point masses b in [-A, A]: sup_x noise(x - b/2)/gamma(x)
    best = 0.0
    for i in range(41):
        b = -A + 2 * A * i / 40
        for t in range(grid):
            x = b / 2 - c + 2 * c * t / (grid - 1)
            best = max(best, noise(x - b / 2) / gamma(x))
    return math.ceil(best)


ok2 = True
ms_A = {}
for A in (0.5, 1, 2, 4, 6):
    mA = m_needed_point(A)
    ms_A[A] = mA
    # random laws of b on [-A, A]: mixtures, symmetric
    for _ in range(30):
        atoms = [random.uniform(0, A) for _ in range(random.randint(1, 6))]
        wts = [random.random() for _ in atoms]
        s = sum(wts)
        law = [(b, w / s / 2) for b, w in zip(atoms, wts)] + [(-b, w / s / 2) for b, w in zip(atoms, wts)]
        xs = [-A / 2 - c + (A + 2 * c) * t / 3000 for t in range(3001)]
        f = [sum(w * noise(x - b / 2) for b, w in law) for x in xs]
        ok2 &= all(fv <= mA * gamma(x) + 1e-12 for fv, x in zip(f, xs))
        # symmetric law: density of xi + b/2 equals density of xi - b/2
        g = [sum(w * noise(x + b / 2) for b, w in law) for x in xs]
        ok2 &= all(abs(a - b) < 1e-12 for a, b in zip(f, g))
growth = [math.log(ms_A[A]) for A in (2, 4, 6)]
ok2 &= ms_A[6] > ms_A[4] > ms_A[2]
# two real dimensions: product noise, b in a disk
def m2(A):
    best = 0.0
    for i in range(24):
        th = 2 * math.pi * i / 24
        b = (A * math.cos(th), A * math.sin(th))
        for t1 in range(61):
            for t2 in range(61):
                x = (b[0] / 2 - c + 2 * c * t1 / 60, b[1] / 2 - c + 2 * c * t2 / 60)
                dens = noise(x[0] - b[0] / 2) * noise(x[1] - b[1] / 2)
                g2 = gamma(x[0]) * gamma(x[1])
                best = max(best, dens / g2)
    return math.ceil(best)
m2s = [m2(A) for A in (1, 2, 4)]
ok2 &= m2s[0] <= m2s[1] <= m2s[2]
# control: narrowing noise, m needed at A = 1 grows like 1/c
def m_width(A, cw, grid=4001):
    Zc = sum(math.exp(-1 / (1 - ((-cw + (i + 0.5) * 2 * cw / 4000) / cw) ** 2)) for i in range(4000)) * 2 * cw / 4000
    best = 0.0
    for i in range(21):
        b = -A + 2 * A * i / 20
        for t in range(1, grid - 1):
            x = b / 2 - cw + 2 * cw * t / (grid - 1)
            y = (x - b / 2) / cw
            dens = math.exp(-1 / (1 - y * y)) / Zc if abs(y) < 1 else 0.0
            best = max(best, dens / gamma(x))
    return math.ceil(best)
narrow = [m_width(1.0, cw) for cw in (0.5, 0.1, 0.02, 0.004)]
control_no_noise = narrow[3] > 4 * narrow[2] > 16 * narrow[1] / 2
report("2 F7 coupling: one m(A) for every law of b (m = %s for A = 0.5,1,2,4,6; disk m = %s for A = 1,2,4; "
       "log m at A=2,4,6: %s against (A/2+c)^2/2 = %s); control: narrowing noise c = 0.5, 0.1, 0.02, 0.004 needs m = %s"
       % ([ms_A[A] for A in (0.5, 1, 2, 4, 6)], m2s, ["%.2f" % x for x in growth],
          ["%.2f" % ((A / 2 + c) ** 2 / 2) for A in (2, 4, 6)], narrow), ok2 and control_no_noise)

# ---------- 3 subadditivity of displacement for commuting phases ----------
ok3 = True
for _ in range(500):
    N = random.randint(2, 30)
    x = [complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(N)]
    a = [random.uniform(0, 2 * math.pi) for _ in range(N)]
    b = [random.uniform(0, 2 * math.pi) for _ in range(N)]
    phi = lambda v, ph: [cmath.exp(1j * p) * vv for p, vv in zip(ph, v)]
    dist = lambda u, v: math.sqrt(sum(abs(p - q) ** 2 for p, q in zip(u, v)))
    ab = [p + q for p, q in zip(a, b)]
    ok3 &= dist(phi(x, ab), x) <= dist(phi(x, a), x) + dist(phi(x, b), x) + 1e-9
report("3 displacement is subadditive for commuting phases", ok3)

# ---------- 4 knot entropy ----------
ok4 = True
vals = []
for k in (10, 100, 1000, 10000):
    J = int(6 * math.sqrt(k)) + 3
    one = sum(math.exp(-j * j / k) for j in range(-J, J + 1))
    val = 2 * math.log(one) + 1 - math.log(k)
    vals.append(val)
ok4 &= abs(vals[-1] - (math.log(math.pi) + 1)) < 1e-3
report("4 knot entropy bound minus log k: %s, limit log pi + 1 = %.4f" % (["%.4f" % v for v in vals], math.log(math.pi) + 1), ok4)

# ---------- 5 lower bound and uniqueness ----------
ok5 = True
for _ in range(2000):
    s = random.randint(1, 4)
    T = random.uniform(0.1, 3)
    r = random.uniform(10, 1e4)
    L = s * r + random.uniform(-2, 2) * s
    e = random.uniform(0, 0.01)
    d = (T * L - e * r) / math.sqrt(L)
    ok5 &= d * d >= s * T * T * r - 2 * s * T * e * r - T * T * abs(L - s * r) - 1e-6
# uniqueness: CAT(0) midpoint inequality in H^2 (upper half plane)
def dH(z, w):
    return math.acosh(1 + abs(z - w) ** 2 / (2 * z.imag * w.imag))
ok_mid = True
for _ in range(300):
    # Euclidean CAT(0): exact identity
    p = [random.gauss(0, 1) for _ in range(3)]
    a = [random.gauss(0, 3) for _ in range(3)]
    b = [random.gauss(0, 3) for _ in range(3)]
    mid = [(x + y) / 2 for x, y in zip(a, b)]
    d2 = lambda u, v: sum((x - y) ** 2 for x, y in zip(u, v))
    lhs = d2(mid, p)
    rhs = (d2(a, p) + d2(b, p)) / 2 - d2(a, b) / 4
    ok_mid &= abs(lhs - rhs) < 1e-9
    ok_mid &= d2(a, b) <= 4 * ((d2(a, p) + d2(b, p)) / 2 - lhs) + 1e-9
# hyperbolic samples: midpoint along vertical geodesics (exact), then random isometry
for _ in range(300):
    y1, y2 = math.exp(random.uniform(-2, 2)), math.exp(random.uniform(-2, 2))
    a, b = complex(0, y1), complex(0, y2)
    m = complex(0, math.sqrt(y1 * y2))
    p = complex(random.uniform(-3, 3), math.exp(random.uniform(-2, 2)))
    ok_mid &= dH(m, p) ** 2 <= (dH(a, p) ** 2 + dH(b, p) ** 2) / 2 - dH(a, b) ** 2 / 4 + 1e-9
report("5 F.test lower bound algebra and the CAT(0) midpoint step behind uniqueness (Euclidean equality, H^2 inequality)", ok5 and ok_mid)

# ---------- 6 residue gain ----------
ok6 = True
T = 1.3
ratios = []
for k in (10, 10 ** 3, 10 ** 6, 10 ** 12, 10 ** 24):
    K = 1
    while K <= k / 2:
        K *= 2
    r = math.log(k)
    ratios.append(T * math.log(K) / r)
    ok6 &= abs(T * math.log(K) / r - T) <= T * math.log(2) / r + 1e-12
report("6 residue gain T log K / r -> T within T log2 / r: %s" % ["%.4f" % x for x in ratios], ok6)

print("ALL PASS" if OK else "SOME FAIL")
