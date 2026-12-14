"""Round 80: independent checks of Astra's second reads of the transport half
(nodes/T3F-pole-astra.md, d9d367a; nodes/T3E-F-rotation-astra.md, 1ac6e74).
Written without mpmath: theta series in double precision from the paper's own
definitions (AC L11399-11405), so these are separate from Astra's script.

Checks
 1 Theta addition identity behind Astra's determinant:
   T0(z+u)T1(z-u) - T1(z+u)T0(z-u) = theta(2z) theta(2u), with the rows of
   AC L11416 reducing to eta e(w2 u) e(+-2 w2 z) T(z +- u) / theta(z)^2.
 2 Which side: B = G(z0)^-1 G(z0+delta) has ||B - I||/|delta| bounded as w -> 0,
   while the reversed product G(z0+delta) G(z0)^-1 grows like 1/|w|
   (powers 3..13, tau = i, 0.21+0.74i, -0.14+1.63i, z0 = (1+tau)/5).
 3 Column orders (F9-F10): with A <= B the sorted D(f2 +- w2),
   2[A^2 + (1/2 - B)^2] = D(2 f2 + 1/2)^2 + D(2 w2 + 1/2)^2, exact over Q,
   ties included; D^2 is 1-Lipschitz on R (D <= 1/2).
 4 F7 coupling (Astra step 1): the mixture density is exactly gamma, every
   sample's slot differences sum to b, and an orthogonal map sends the iid
   Gaussian slot vectors to iid Gaussian vectors (Monte Carlo moments).
   Control: summing per-output costs as if the Hadamard outputs of two
   independent signs were independent is wrong (one output is always zero).
 5 E7 rates: q <= s^2/t^2 + 2t/b gives O(2^-i/2) and O(2^-(R+i)/2) with
   Astra's choices of b, t, sigma (exact exponents); the union bound by
   simulation with an error correlated with the coordinate.
 6 Smaller claims: sl2 mean |weight| >= s/2 on a string, E W^2 = B/2 for the
   exterior binomials; Casimir s(s+2) distinct; F5 list has 2K entries and
   every residue twice; E8: if 2^p g and 2^p g^-1 are integral, the Smith
   exponents of 2^p g lie in [0, 2p], so shifts after dividing by 2^p lie in
   [-p, p] (random dyadic g);
   z = (A0+1) + (z - A0 - 1) with both parts of modulus >= 1;
   the F14 kernel e^{-s/2} on the half-line has L1 norm 2.
"""
import cmath
import math
import random
from fractions import Fraction
from itertools import product

random.seed(80)
OK = True


def report(name, ok):
    global OK
    OK = OK and ok
    print(("PASS " if ok else "FAIL ") + name)


def e(x):
    return cmath.exp(2j * math.pi * x)


def theta(z, tau, N=40):
    # theta(z) = sum_{n in Z+1/2} e(n^2 tau/2 + n(z+1/2))   (AC L11399)
    return sum(e((n + 0.5) ** 2 * tau / 2 + (n + 0.5) * (z + 0.5)) for n in range(-N, N))


def T(j, z, tau, N=40):
    # T_j(z) = sum_{n in 2Z+j} e(n^2 tau/4 + n z)   (AC L11400)
    return sum(e((2 * m + j) ** 2 * tau / 4 + (2 * m + j) * z) for m in range(-N, N))


taus = [1j, complex(0.21, 0.74), complex(-0.14, 1.63)]

# ---------- 1 addition identity and row reduction ----------
ok1 = True
worst = 0.0
for tau in taus:
    for _ in range(40):
        z = complex(random.uniform(-0.5, 0.5), random.uniform(-0.3, 0.3))
        u = complex(random.uniform(-0.5, 0.5), random.uniform(-0.3, 0.3))
        lhs = T(0, z + u, tau) * T(1, z - u, tau) - T(1, z + u, tau) * T(0, z - u, tau)
        rhs = theta(2 * z, tau) * theta(2 * u, tau)
        rel = abs(lhs - rhs) / max(1e-300, abs(rhs))
        worst = max(worst, rel)
        ok1 &= rel < 1e-9
    # row reduction from the paper's S, R, G with real f, w (eta set to 1)
    for _ in range(20):
        f = (random.random(), random.random())
        w = (random.uniform(-0.4, 0.4), random.uniform(-0.4, 0.4))
        zf = f[0] + tau * f[1]
        u = w[0] + tau * w[1]
        S = e(f[1] * zf / 2) * theta(zf, tau)
        for sig in (1, -1):
            g = (f[0] + sig * w[0], f[1] + sig * w[1])
            zg = g[0] + tau * g[1]
            bracket = f[0] * sig * w[1] - f[1] * sig * w[0]
            Rg = [e(g[1] * zg) * T(j, zg, tau) for j in (0, 1)]
            paper = [e(bracket) * x / S ** 2 for x in Rg]
            astra = [e(w[1] * u + 2 * sig * w[1] * zf) * T(j, zf + sig * u, tau) / theta(zf, tau) ** 2 for j in (0, 1)]
            ok1 &= all(abs(p - a) <= 1e-9 * abs(a) for p, a in zip(paper, astra))
report("1 theta addition identity (worst relative error %.1e) and the paper's rows reduce to Astra's form" % worst, ok1)


# ---------- 2 which side ----------
def G(z, w, tau):
    u = w[0] + tau * w[1]
    rows = []
    for sig in (1, -1):
        c = e(2 * sig * w[1] * z + w[1] * u) / theta(z, tau) ** 2
        rows.append([c * T(j, z + sig * u, tau) for j in (0, 1)])
    return rows


def inv2(a):
    d = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    return [[a[1][1] / d, -a[0][1] / d], [-a[1][0] / d, a[0][0] / d]]


def mul(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


def norm_inf(a):
    return max(sum(abs(x) for x in row) for row in a)


ok2 = True
lines = []
delta = complex(1e-5, -2e-5)
for tau in taus:
    z0 = (1 + tau) / 5
    right_row, wrong_row = [], []
    for power in (3, 6, 9, 11, 13):
        r_max = w_max = 0.0
        for direction in ((1, 0), (0, 1), (1, 1), (2, -3)):
            w = tuple(x * 2.0 ** (-power - 1) for x in direction)
            a, b = G(z0, w, tau), G(z0 + delta, w, tau)
            right = mul(inv2(a), b)
            wrong = mul(b, inv2(a))
            r_max = max(r_max, norm_inf([[right[i][j] - (i == j) for j in range(2)] for i in range(2)]) / abs(delta))
            w_max = max(w_max, norm_inf([[wrong[i][j] - (i == j) for j in range(2)] for i in range(2)]) / abs(delta))
        right_row.append(r_max)
        wrong_row.append(w_max)
    ok2 &= right_row[-1] < 2 * right_row[0] and wrong_row[-1] > 100 * wrong_row[0]
    lines.append("tau=%s right %s reversed %s" % (tau, ["%.3g" % x for x in right_row], ["%.3g" % x for x in wrong_row]))
for l in lines:
    print("   " + l)
report("2 the paper's side G(z0)^-1 G(z0+delta) stays bounded as w -> 0; the reversed side grows like 1/|w|", ok2)


# ---------- 3 column orders ----------
def D(x):
    x = x % 1
    return min(x, 1 - x)


ok3 = True
count = ties = 0
for n in (10, 24, 60, 128):
    for i, j in product(range(n), repeat=2):
        f2, w2 = Fraction(i, n), Fraction(j, n)
        A, B = sorted((D(f2 + w2), D(f2 - w2)))
        ties += A == B
        count += 1
        ok3 &= 2 * (A * A + (Fraction(1, 2) - B) ** 2) == D(2 * f2 + Fraction(1, 2)) ** 2 + D(2 * w2 + Fraction(1, 2)) ** 2
for _ in range(20000):
    x, y = random.uniform(-3, 3), random.uniform(-3, 3)
    ok3 &= abs(D(x) ** 2 - D(y) ** 2) <= abs(x - y) + 1e-12
report("3 column-order identity exact over Q on %d pairs (%d ties); D^2 is 1-Lipschitz" % (count, ties), ok3)

# ---------- 4 F7 coupling ----------
ok4 = True
A = 1.0
noise_half = 0.5  # xi uniform on [-1/2, 1/2], density 1 on it


def f_density(x, b):
    # density of xi + b/2 (equal in law to xi - b/2 when b symmetric): average over b = +-A, 0
    vals = [1.0 if abs(x - bb / 2) <= noise_half else 0.0 for bb in b]
    return sum(vals) / len(vals)


bvals = [A, -A, 0.0]
gamma = lambda x: math.exp(-x * x / 2) / math.sqrt(2 * math.pi)
xs = [i / 200 for i in range(-800, 801)]
m = 1
while any(f_density(x, bvals) > m * gamma(x) + 1e-15 for x in xs):
    m += 1
mix = [f_density(x, bvals) / m + (1 - 1 / m) * (gamma(x) - f_density(x, bvals) / m) / (1 - 1 / m) for x in xs]
ok4 &= all(abs(a - gamma(x)) < 1e-12 for a, x in zip(mix, xs))
ok4 &= all(gamma(x) - f_density(x, bvals) / m >= -1e-15 for x in xs)


def sample_other():
    # rejection sample from (gamma - f/m)/(1 - 1/m)
    while True:
        x = random.gauss(0, 1)
        if random.random() * gamma(x) <= gamma(x) - f_density(x, bvals) / m:
            return x


def coord():
    b = random.choice(bvals)
    xi = random.uniform(-noise_half, noise_half)
    slot = random.randrange(m)
    pairs = []
    for s in range(m):
        if s == slot:
            pairs.append((xi + b / 2, xi - b / 2))
        else:
            v = sample_other()
            pairs.append((v, v))
    return b, pairs


n = 4
Hd = [[1, 1, 1, 1], [1, -1, 1, -1], [1, 1, -1, -1], [1, -1, -1, 1]]
Gt = [[x / 2 for x in row] for row in Hd]  # orthogonal
samples = 20000
sums_ok = True
mom = [[0.0] * 4 for _ in range(2 * m)]
cross = [0.0] * (2 * m)
for _ in range(samples):
    cs = [coord() for _ in range(n)]
    for b, pairs in cs:
        sums_ok &= abs(sum(p - q for p, q in pairs) - b) < 1e-12
    for jv in range(2 * m):
        vec = [cs[c][1][jv // 2][jv % 2] for c in range(n)]
        out = [sum(Gt[r][c] * vec[c] for c in range(n)) for r in range(n)]
        for r in range(4):
            mom[jv][r] += out[r] ** 4
        cross[jv] += out[0] * out[1]
ok4 &= sums_ok
kurt = [mom[j][r] / samples for j in range(2 * m) for r in range(4)]
ok4 &= all(abs(k - 3) < 0.25 for k in kurt) and all(abs(c / samples) < 0.05 for c in cross)
# control: Hadamard outputs of two independent signs, one output is always zero
zero_always = all(((s1 + s2) == 0) != ((s1 - s2) == 0) for s1 in (-1, 1) for s2 in (-1, 1))
report("4 F7 coupling with m=%d: mixture density equals gamma, slot differences sum to b, rotated slot vectors "
       "Gaussian (4th moments %.2f..%.2f); control: Hadamard of two signs has a zero output %s"
       % (m, min(kurt), max(kurt), zero_always), ok4 and zero_always)

# ---------- 5 E7 rates ----------
ok5 = True
for i in range(2, 40):
    for R in range(0, 30):
        # first: sigma = 1, b = 2^i, t = 2^(i/2)
        q1 = 1 / 2 ** i + 2 * 2 ** (i / 2) / 2 ** i
        ok5 &= q1 <= 3 * 2 ** (-i / 2)
        # inverse: sigma = 2^(-2R-i), b = 2^-R, t = 2^(-R-(R+i)/2)
        s = 2.0 ** (-2 * R - i)
        bb = 2.0 ** (-R)
        t = 2.0 ** (-R - (R + i) / 2)
        q2 = s * s / (t * t) + 2 * t / bb
        ok5 &= q2 <= 3 * 2 ** (-(R + i) / 2)
# simulation: coordinate uniform on a grid, error correlated with coordinate, rms sigma
for trial in range(20):
    bsz = 2 ** random.randint(3, 8)
    sigma = random.uniform(0.2, 2)
    t = random.uniform(0.5, 4)
    changed = 0
    Ns = 20000
    for _ in range(Ns):
        x = random.randrange(0, 64 * bsz) + 0.5
        err = sigma * math.sqrt(3) * (2 * ((x / bsz) % 1) - 1)  # uniform on [-sqrt3 sigma, sqrt3 sigma], depends on x
        changed += math.floor(x / bsz) != math.floor((x + err) / bsz)
    ok5 &= changed / Ns <= sigma ** 2 / t ** 2 + 2 * (t + 1) / bsz + 0.01
report("5 E7 rates O(2^-i/2), O(2^-(R+i)/2) from Astra's choices; union bound holds with a correlated error", ok5)

# ---------- 6 smaller claims ----------
ok6 = True
for s in range(0, 60):
    wts = [s - 2 * j for j in range(s + 1)]
    ok6 &= Fraction(sum(abs(x) for x in wts), s + 1) >= Fraction(s, 2)
cas = [s * (s + 2) for s in range(100)]
ok6 &= len(set(cas)) == len(cas)
for Bn in (1, 2, 5, 9):
    tot = Fraction(0)
    for bits in product((0, 1), repeat=2 * Bn):
        Wv = sum(bits[2 * i] - bits[2 * i + 1] for i in range(Bn))
        tot += Wv * Wv
    ok6 &= tot / 4 ** Bn == Fraction(Bn, 2)
for K in (4, 8, 16, 64):
    lst = [j for j in range(-K // 2 + 1, K // 2) for _ in range(2)] + [-K // 2, K // 2]
    ok6 &= len(lst) == 2 * K
    counts = [0] * K
    for j in lst:
        counts[j % K] += 1
    ok6 &= all(c == 2 for c in counts)


def smith_exponents_2(M):
    # 2-adic Smith exponents via gcd of minors for 2x2 and 3x3
    n_ = len(M)
    def det(a):
        if len(a) == 1:
            return a[0][0]
        return sum((-1) ** c * a[0][c] * det([r[:c] + r[c + 1:] for r in a[1:]]) for c in range(len(a)))
    def v2(x):
        if x == 0:
            return 10 ** 9
        k = 0
        while x % 2 == 0:
            x //= 2
            k += 1
        return k
    from itertools import combinations
    d = [0]
    for kk in range(1, n_ + 1):
        best = 10 ** 9
        for rows in combinations(range(n_), kk):
            for cols in combinations(range(n_), kk):
                best = min(best, v2(det([[M[r][c] for c in cols] for r in rows])))
        d.append(best)
    return [d[kk] - d[kk - 1] for kk in range(1, n_ + 1)]


def inv_frac(a):
    n_ = len(a)
    m_ = [list(row) + [Fraction(int(i == j)) for j in range(n_)] for i, row in enumerate(a)]
    for c in range(n_):
        piv = next(r for r in range(c, n_) if m_[r][c] != 0)
        m_[c], m_[piv] = m_[piv], m_[c]
        pv = m_[c][c]
        m_[c] = [x / pv for x in m_[c]]
        for r in range(n_):
            if r != c and m_[r][c] != 0:
                fac = m_[r][c]
                m_[r] = [x - fac * y for x, y in zip(m_[r], m_[c])]
    return [row[n_:] for row in m_]


def min_p(a):
    p_ = 0
    while not all((x * 2 ** p_).denominator == 1 for row in a for x in row):
        p_ += 1
    return p_


for _ in range(300):
    n_ = random.choice((2, 3))
    g = [[Fraction(int(i == j)) for j in range(n_)] for i in range(n_)]
    for _ in range(5):
        if random.random() < 0.5:
            i, j = random.sample(range(n_), 2)
            c = Fraction(random.randint(-3, 3), 2 ** random.randint(0, 2))
            g = [[g[r][cc] + (c * g[j][cc] if r == i else 0) for cc in range(n_)] for r in range(n_)]
        else:
            i = random.randrange(n_)
            d_ = Fraction(2) ** random.choice((-1, 1))
            g = [[g[r][cc] * (d_ if r == i else 1) for cc in range(n_)] for r in range(n_)]
    p = max(min_p(g), min_p(inv_frac(g)))
    Am = [[int(2 ** p * x) for x in row] for row in g]
    ex = smith_exponents_2(Am)
    ok6 &= all(0 <= x <= 2 * p for x in ex)
for _ in range(2000):
    A0 = random.uniform(0, 10)
    z = cmath.rect(random.uniform(0, A0), random.uniform(0, 2 * math.pi))
    ok6 &= abs(A0 + 1) >= 1 and abs(z - A0 - 1) >= 1 - 1e-12
ok6 &= abs(sum(math.exp(-(i + 0.5) / 2000 / 2) for i in range(400000)) / 2000 - 2) < 1e-3
report("6 sl2 mean weight >= s/2, E W^2 = B/2, distinct Casimir values, F5 list multiplicities, "
       "E8 Smith exponents in [0,2p] for dyadic g, two invertible coefficients, kernel L1 norm 2", ok6)

print("ALL PASS" if OK else "SOME FAIL")
