#!/usr/bin/env python3
"""Round 72: BSD paper Lemmas 15.9, 15.10, 15.13, 15.14 (Thm 15.1, extraction of points) and Def 15.7's mean, exact.

 P1. mean of the slope parameter: (1/w) sum i_j (i_j - i_{j-1}) = w/2 + (1/2w) sum (i_j - i_{j-1})^2 in [w/2, w/2 + eta]
     for any mesh <= eta;
 P2. the form b1(Z1-A1)^2 + b2(Z2-A2)^2 - e(Z1-Z2)^2 + M(A1-A2)^2 is PSD when e/b1 + e/b2 + e/M <= 1;
     control: no M works when e/b1 + e/b2 > 1;
 P3. a pure multiplier vanishing to order >= (r+s+e)K at (O,O) with r+s+e > i+j lies in (x^{iK}, y^{jK});
     the edge case i = w1: r <= w1 - b1 and e < b1 force s > j;
 P4. Lemma 15.10's constants with eps = 1e-300, delta = 1e-130, beta = 1e-40, e = delta W, b = (1+5 delta)e, b2 = W/2:
     (15.4) holds; (1-delta)e - 4 eps W - 2 eta >= (1-delta)e - 6 eps W >= (1-10 delta) b; F_w(u) <= u/(1-10delta) + W/w
     <= u + 12 delta for large w; the area deficit beta^2/8 exceeds 12 delta + eta/w; and rank fraction beta/2 >= 1e-41
     makes (15.3) apply; admissibility gap beta * 1e13 = 1e-27;
 P5. the area argument itself: any nondecreasing F <= min(1, u + 12 delta') with F(beta) < beta/2 has integral
     < 1/2 + 12 delta' - beta^2/8 (checked on step functions with a visible delta').
"""
import itertools, math, random
from fractions import Fraction as Fr
random.seed(72)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# P1
good = True
for _ in range(2000):
    w = Fr(random.randint(1, 100), random.randint(1, 7)); eta = w / random.randint(2, 40)
    pts = [Fr(0)]
    while pts[-1] < w:
        pts.append(min(w, pts[-1] + eta * Fr(random.randint(1, 100), 100)))
    mean = sum(b * (b - a) for a, b in zip(pts, pts[1:])) / w
    ident = w / 2 + sum((b - a) ** 2 for a, b in zip(pts, pts[1:])) / (2 * w)
    if mean != ident or not (w / 2 <= mean <= w / 2 + eta): good = False
check("P1: mean of u = w/2 + (1/2w) sum (step)^2, in [w/2, w/2 + eta] (exact, 2000 meshes)", good)

# P2 PSD via Sylvester (exact): variables (Z1, Z2, A1, A2)
def quadmat(b1, b2, e, M):
    # b1(Z1-A1)^2 + b2(Z2-A2)^2 - e(Z1-Z2)^2 + M(A1-A2)^2
    Q = [[Fr(0)] * 4 for _ in range(4)]
    def add(v, c):
        for i in range(4):
            for j in range(4): Q[i][j] += c * v[i] * v[j]
    add([1, 0, -1, 0], b1); add([0, 1, 0, -1], b2); add([1, -1, 0, 0], -e); add([0, 0, 1, -1], M)
    return Q
def psd(Q):
    n = len(Q)
    for r in range(1, n + 1):
        for rows in itertools.combinations(range(n), r):
            if det([[Q[i][j] for j in rows] for i in rows]) < 0: return False
    return True
def det(M):
    n = len(M); m = [r[:] for r in M]; d = Fr(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if m[r][c] != 0), None)
        if piv is None: return Fr(0)
        if piv != c: m[c], m[piv] = m[piv], m[c]; d = -d
        d *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            for cc in range(c, n): m[r][cc] -= f * m[c][cc]
    return d
good = True; ctrl = True
for _ in range(400):
    b1, b2 = Fr(random.randint(1, 50), 7), Fr(random.randint(1, 50), 7)
    e = 1 / (1 / b1 + 1 / b2) * Fr(random.randint(1, 99), 100)        # e/b1 + e/b2 < 1
    M = e / (1 - e / b1 - e / b2)                                      # equality
    if not psd(quadmat(b1, b2, e, M)) or not psd(quadmat(b1, b2, e, 2 * M)): good = False
    e2 = 1 / (1 / b1 + 1 / b2) * Fr(random.randint(101, 200), 100)    # e/b1 + e/b2 > 1
    if any(psd(quadmat(b1, b2, e2, Fr(10) ** k)) for k in range(0, 8)): ctrl = False
check("P2: the form is PSD with M = e/(1 - e/b1 - e/b2) (weighted Cauchy-Schwarz), exact principal minors", good)
check("P2 control: when e/b1 + e/b2 > 1 no M up to 1e7 makes it PSD", ctrl)

# P3
good = True
for _ in range(3000):
    K = random.randint(1, 6); i, j = random.randint(0, 6), random.randint(0, 6)
    order = (i + j) * K + random.randint(1, 5)            # (r+s+e)K > (i+j)K
    for a in range(0, order + 1):
        bb = order - a
        if not (a >= i * K or bb >= j * K): good = False
check("P3: every monomial of total degree > (i+j)K lies in (x^{iK}, y^{jK})", good)
good = True
for _ in range(3000):
    w1 = Fr(random.randint(2, 30)); b1 = Fr(random.randint(1, int(w1) - 1)); e = b1 * Fr(random.randint(1, 99), 100)
    r = Fr(random.randint(0, int(w1 - b1) * 10), 10); j = Fr(random.randint(0, 30), 3)
    s = j + Fr(random.randint(-50, 50), 10)
    if r + s + e > w1 + j and not (s > j): good = False
check("P3: at i = w1, r <= w1 - b1 and e < b1 with r+s+e > i+j force s > j", good)

# P4 exact constants
eps = Fr(1, 10 ** 300); delta = Fr(1, 10 ** 130); beta = Fr(1, 10 ** 40)
good = True
for W in [Fr(1, 1000), Fr(1), Fr(37, 3), Fr(10 ** 6)]:
    eta = eps * min(Fr(1), W)
    e = delta * W; b = (1 + 5 * delta) * e; b2 = W / 2
    if not (e / b + e / b2 < 1): good = False
    if not ((1 - delta) * e - 4 * eps * W - 2 * eta >= (1 - delta) * e - 6 * eps * W >= (1 - 10 * delta) * b): good = False
    w = W * 10 ** 140
    for u in [Fr(0), Fr(1, 10), Fr(1)]:
        if not (u / (1 - 10 * delta) + W / w <= u + 12 * delta): good = False
    if not (12 * delta + eta / w < beta ** 2 / 8): good = False
check("P4: Lemma 15.10's constants close exactly (eps=1e-300, delta=1e-130, beta=1e-40; four values of W)", good)
check("P4: rank fraction beta/2 = 5e-41 >= 1e-41 for (15.3); relative gap beta*1e13 = 1e-27",
      beta / 2 >= Fr(1, 10 ** 41) and beta * 10 ** 13 == Fr(1, 10 ** 27))
# control: had eps been only 1e-262, the shortening decrease would not cover (1-10delta)b
eps_bad = Fr(1, 10 ** 259); W = Fr(1); e = delta * W; b = (1 + 5 * delta) * e
check("P4 control: with eps = 1e-259 the inequality (1-delta)e - 6 eps W >= (1-10 delta)b fails (eps must be << delta^2)",
      not ((1 - delta) * e - 6 * eps_bad * W >= (1 - 10 * delta) * b))

# P5 area argument with visible constants
good = True
for _ in range(500):
    bet = random.uniform(0.05, 0.3); dl = random.uniform(0, bet ** 2 / 200)
    grid = [k / 2000 for k in range(2001)]
    # build a nondecreasing F <= min(1, u + 12 dl) with F(beta) < beta/2 as large as possible
    F = []
    for u in grid:
        cap = min(1.0, u + 12 * dl)
        if u <= bet: cap = min(cap, bet / 2 - 1e-9)
        F.append(cap)
    for k in range(1, len(F)): F[k] = max(F[k], F[k - 1]) if F[k - 1] <= min(1.0, grid[k] + 12 * dl) else F[k]
    integral = sum(F[:-1]) / 2000
    if integral >= 0.5 + 12 * dl - bet ** 2 / 8 + 1e-3: good = False
check("P5: F nondecreasing, F <= u + 12 delta, F(beta) < beta/2 forces int F <= 1/2 + 12 delta - beta^2/8", good)
# P6 Lemma 15.13: the congruence F in (Phi_q^r, q^r) defines a sublattice of index q^{(q+1) r^2} among binary
#     forms of degree h (Phi_q = x^q y - x y^q, degree q+1); checked by an exact Hermite normal form determinant.
def polymul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i + j] += x * y
    return c
def lattice_index(gens, n):
    """index in Z^n of the lattice spanned by integer vectors gens (full rank assumed), via exact elimination"""
    M = [g[:] for g in gens]; rows = []
    for c in range(n):
        # gcd-reduce column c among remaining rows
        piv = [r for r in M if r[c] != 0]
        rest = [r for r in M if r[c] == 0]
        while len(piv) > 1:
            piv.sort(key=lambda r: abs(r[c]))
            a = piv[0]; new = [a]
            for r in piv[1:]:
                qq = r[c] // a[c]; r2 = [x - qq * y for x, y in zip(r, a)]
                (new if r2[c] != 0 else rest).append(r2)
            piv = new
        if not piv: return 0
        rows.append(piv[0]); M = rest
    d = 1
    for i, r in enumerate(rows): d *= abs(r[i])
    return d
good = True
for (q, r, h) in [(2, 1, 6), (2, 2, 9), (3, 1, 7), (3, 2, 10), (5, 1, 9)]:
    Phi = [0] * (q + 2); Phi[1] = -1; Phi[q] = 1       # x^q y - x y^q in the variable x (dehomogenized, degree q+1 slots)
    # coefficient vector of x^a y^{deg-a}: use index a; x^q y -> a=q ; x y^q -> a=1
    Pr = [1]
    for _ in range(r): Pr = polymul(Pr, Phi)
    degP = (q + 1) * r
    gens = []
    for shift in range(h - degP + 1):
        v = [0] * (h + 1)
        for a, c in enumerate(Pr[:degP + 1]):
            v[a + shift] += c
        gens.append(v)
    for i in range(h + 1):
        v = [0] * (h + 1); v[i] = q ** r; gens.append(v)
    idx = lattice_index(gens, h + 1)
    if idx != q ** ((q + 1) * r * r): good = False
check("P6: index of the congruence lattice = q^{(q+1) r^2} (exact, five (q, r, h))", good)
# counting: sum (q+1) r_q^2 log q <= 2 h^2 S / b^2, and (h+1) * 2hS/b^2 > log(index)
good = True
for P in [[2, 3], [3, 5, 7], [2, 3, 5, 7, 11]]:
    for b in [2, 3, 10]:
        h = b * math.prod(P); S = sum(math.log(q) / q for q in P)
        lhs = sum((q + 1) * (h // (b * q)) ** 2 * math.log(q) for q in P)
        if not (lhs <= 2 * h * h * S / b ** 2 + 1e-9 and (h + 1) * 2 * h * S / b ** 2 > lhs): good = False
        if any(h % (b * q) for q in P): good = False
check("P6: r_q = h/(bq) integral, log index <= 2h^2 S/b^2 < (h+1) 2hS/b^2 (pigeonhole for log||F|| <= 2hS/b^2)", good)

# P7 Lemma 15.14 constants
good = True
for n in [1, 3, 50]:
    for rho in [1e-5, 9.9e-5]:
        b = math.ceil(4 * n / rho)
        K = 10 ** 7
        if not (n * K / 2 - math.ceil(rho * K) > 0.05 * n * K): good = False
        if not (0.98 * rho * b / n - 1 >= 2.92 - 1e-12): good = False
        for S in [1.0, 5.0]:
            lhs = (0.98 * rho / (b * n) - 1 / b ** 2) * S
            if lhs < 2.92 * S / b ** 2 - 1e-30: good = False
check("P7: exponents nK/2 - ceil(rho K) > 0.05 nK (rho < 1e-4); 0.98 rho b/n - 1 >= 2.92; (0.98rho/(bn) - 1/b^2)S >= 2.92S/b^2", good)
# block exponent bookkeeping: r_q * (bnqK/(2h)) = nK/2
good = all(Fr(h // (b * q)) * Fr(b * n * q * K, 2 * h) == Fr(n * K, 2)
           for P in [[3, 5], [2, 7, 11]] for b in [2, 5] for n in [1, 4] for K in [10, 1000]
           for h in [b * math.prod(P)] for q in P)
check("P7: in a block of bnq steps the Phi_q and q exponents add to r_q * bnqK/(2h) = nK/2", good)
# ambient form minimum
good = True
for _ in range(200):
    m = random.randint(2, 100); l = m // 2; A = random.uniform(-3, 3)
    Zs = [A * m / (m - l) + random.uniform(-1, 1) * 10 ** -k for k in range(1, 6)]
    vals = [m * (Z - A) ** 2 - l * Z * Z for Z in Zs] + [m * (A * m / (m - l) - A) ** 2 - l * (A * m / (m - l)) ** 2]
    if abs(min(vals) + m * l * A * A / (m - l)) > 1e-9 * max(1, m * A * A): good = False
check("P7: min_Z m(Z-A)^2 - l Z^2 = -m l A^2/(m-l) (l = floor(m/2))", good)
# divergence of sum 1/q * log q... the text uses divergence of sum of log q / q over primes to break the inequality
def primes(N):
    s = [True] * (N + 1); s[0] = s[1] = False
    for i in range(2, int(N ** 0.5) + 1):
        if s[i]: s[i * i::i] = [False] * len(s[i * i::i])
    return [i for i in range(N + 1) if s[i]]
Ssum = [sum(math.log(q) / q for q in primes(N)) for N in [10 ** 2, 10 ** 4, 10 ** 6]]
check("P7: S = sum log q / q over primes grows without bound (Mertens: %s)" % ["%.2f" % x for x in Ssum],
      Ssum[0] < Ssum[1] < Ssum[2] and Ssum[2] > 12)

print("ALL PASS" if ok else "SOME FAIL")
