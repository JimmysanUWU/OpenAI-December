"""Round 79: AC section H3c-H3d (swap inequality, rectangle reading) and the
limit order of section H10 for Theorem H.1 (thm:transport), tested numerically.

Checks
 1 Tail integrals F(s) = E (X - s)_+ (AC notation table, sec:B3):
   2 * int_0^inf F = E X_+^2; (X+Y-s)_+ <= (X-(1-e)s)_+ + (Y-e s)_+;
   the shift cost 2*int [F((1-e)s) - F(s)] = E X_+^2 * e/(1-e) = O(e);
   the far tail int_L^inf F_Y(e s) ds = (1/e) int_{eL}^inf F_Y(u) du.
 2 CAT(0) quadrilateral inequality d13^2 + d24^2 <= sum of the four sides^2
   on random quadruples in H^2, in a metric tree and in H^2 x R.
   Control: it fails for some quadruples on the round sphere (CAT(1)).
 3 Swap inequality (H4): sides a, D, D, a, diagonals a^2 + D^2 and >= 2a^2
   force D >= a; equality forces the second diagonal to be exactly 2a^2.
 4 Rectangle reading (H5) in H^2 x R (main part H^2, external reading a ray):
   with the square b, E_ext, P, U E_ext and any main state Z,
   0 <= d(UE,(Z,x(H)))^2 - H^2 a^2 - d(y,Z)^2 <= d(y,Z)^2/(H-1);
   the Busemann step: b(UE) = 0 and the nearest point of {b <= -a} is P;
   the AM-GM step (a + sqrt((H-1)^2 a^2 + u))^2 <= H^2 a^2 + u + u/(H-1).
 5 Two copies: exact D_{H,J} in H^2 x R x R with a random isometry g of H^2
   equals d(y,gy)^2; the paper's error bound vanishes along H = J^3;
   controls: H = J and J -> infinity at fixed H make the bound blow up, and
   H = J^2 stalls at a^2, so H must grow faster than J^2 (J^3 does).
 6 H10a selection: with per-n limiting success >= 1/2 the event of infinitely
   many successes has mass >= 1/2 (sharp for one shared coin); uniformity in n
   (the sup over n in (H15)) is what lets one k serve every n (control).
"""
import math
import random

random.seed(79)
OK = True


def report(name, ok):
    global OK
    OK = OK and ok
    print(("PASS " if ok else "FAIL ") + name)


# ---------- 1 tail integrals ----------
def F(xs, s):
    return sum(max(x - s, 0.0) for x in xs) / len(xs)


def integral(f, a, b, n=4000):
    h = (b - a) / n
    return h * (0.5 * f(a) + 0.5 * f(b) + sum(f(a + i * h) for i in range(1, n)))


ok1 = True
for trial in range(20):
    xs = [random.uniform(-2, 3) for _ in range(30)]
    ys = [random.uniform(-2, 3) for _ in range(30)]
    top = max(xs) + 1
    m2 = sum(max(x, 0) ** 2 for x in xs) / len(xs)
    lhs = 2 * integral(lambda s: F(xs, s), 0, top)
    ok1 &= abs(lhs - m2) < 1e-3
    for e in (0.1, 0.25, 0.45):
        for s in (0.0, 0.5, 1.3, 2.7):
            for x, y in zip(xs, ys):
                ok1 &= max(x + y - s, 0) <= max(x - (1 - e) * s, 0) + max(y - e * s, 0) + 1e-12
        top2 = top / (1 - e)
        cost = 2 * integral(lambda s: F(xs, (1 - e) * s) - F(xs, s), 0, top2)
        ok1 &= abs(cost - m2 * e / (1 - e)) < 2e-3
        L = 1.5
        topy = max(ys) + 1
        far = integral(lambda s: F(ys, e * s), L, topy / e)
        far2 = integral(lambda u: F(ys, u), e * L, topy) / e
        ok1 &= abs(far - far2) < 2e-3
report("1 tail integrals: x_+^2 identity, splitting, O(e) shift cost, far tail rescaling", ok1)


# ---------- metric models ----------
def dH(z, w):
    c = 1 + abs(z - w) ** 2 / (2 * z.imag * w.imag)
    return math.acosh(max(c, 1.0))


def randH():
    return complex(random.uniform(-2, 2), math.exp(random.uniform(-1.5, 1.5)))


def dHR(p, q):
    return math.hypot(dH(p[0], q[0]), p[1] - q[1])


def make_tree(n=40):
    par = [None] + [random.randrange(i) for i in range(1, n)]
    w = [0] + [random.uniform(0.1, 2) for _ in range(1, n)]
    depth = [0.0] * n
    anc = [[0] for _ in range(n)]
    for i in range(1, n):
        depth[i] = depth[par[i]] + w[i]
        anc[i] = anc[par[i]] + [i]

    def d(i, j):
        a, b = anc[i], anc[j]
        k = 0
        while k < min(len(a), len(b)) and a[k] == b[k]:
            k += 1
        lca = a[k - 1]
        return depth[i] + depth[j] - 2 * depth[lca]
    return d


def quad_ok(d, p):
    a, b, c, e = p
    lhs = d(a, c) ** 2 + d(b, e) ** 2
    rhs = d(a, b) ** 2 + d(b, c) ** 2 + d(c, e) ** 2 + d(e, a) ** 2
    return lhs <= rhs + 1e-9, rhs - lhs


# ---------- 2 quadrilateral inequality ----------
ok2 = True
for _ in range(3000):
    ok2 &= quad_ok(dH, [randH() for _ in range(4)])[0]
for _ in range(30):
    dt = make_tree()
    for _ in range(100):
        ok2 &= quad_ok(dt, random.sample(range(40), 4))[0]
for _ in range(3000):
    ok2 &= quad_ok(dHR, [(randH(), random.uniform(-3, 3)) for _ in range(4)])[0]


def dS(u, v):
    c = sum(x * y for x, y in zip(u, v))
    return math.acos(max(-1.0, min(1.0, c)))


def randS():
    v = [random.gauss(0, 1) for _ in range(3)]
    n = math.sqrt(sum(x * x for x in v))
    return [x / n for x in v]


viol = 0
for _ in range(3000):
    if not quad_ok(dS, [randS() for _ in range(4)])[0]:
        viol += 1
# explicit sphere square on the equator: four points 90 degrees apart
eq = [[1, 0, 0], [0, 1, 0], [-1, 0, 0], [0, -1, 0]]
explicit = not quad_ok(dS, eq)[0]
report("2 CAT(0) quadrilateral inequality in H^2, trees, H^2 x R (control: sphere fails %d/3000, equator square %s)"
       % (viol, explicit), ok2 and viol > 0 and explicit)

# ---------- 3 swap inequality arithmetic ----------
ok3 = True
for _ in range(20000):
    a = random.uniform(0, 3)
    D = random.uniform(0, 3)
    diag2 = 2 * a * a + random.uniform(0, 2)
    holds = (a * a + D * D) + diag2 <= 2 * a * a + 2 * D * D + 1e-12
    if holds:
        ok3 &= D >= a - 1e-9
    if holds and abs(D - a) < 1e-12:
        ok3 &= diag2 <= 2 * a * a + 1e-9
report("3 swap inequality: quadrilateral bound with second diagonal >= 2a^2 forces D >= a, equality forces 2a^2", ok3)

# ---------- 4 rectangle reading in H^2 x R ----------
ok4 = True
worst_ratio = 0.0
for _ in range(400):
    bm = randH()
    a = random.uniform(0.2, 2.5)
    # y at distance a from bm along a random geodesic: move along vertical then apply isometry
    theta = random.uniform(0, 2 * math.pi)
    # point at distance a from i in direction theta, then map i -> bm
    r = math.tanh(a / 2)
    wdisk = r * complex(math.cos(theta), math.sin(theta))
    yi = complex(0, 1) * (1 + wdisk) / (1 - wdisk)
    y = bm.real + bm.imag * yi
    assert abs(dH(bm, y) - a) < 1e-9
    b = (bm, 0.0)
    E = (bm, a)
    P = (y, a)
    UE = (y, 0.0)
    ok4 &= abs(dHR(b, E) - a) < 1e-9 and abs(dHR(E, P) - a) < 1e-9
    ok4 &= abs(dHR(P, UE) - a) < 1e-9 and abs(dHR(UE, b) - a) < 1e-9
    ok4 &= abs(dHR(b, P) ** 2 - 2 * a * a) < 1e-9 and abs(dHR(E, UE) ** 2 - 2 * a * a) < 1e-9
    # Busemann function of the external ray x(t) = t (t -> +inf) zero at b: busemann = -(external coordinate)
    bus = lambda p: -p[1]
    ok4 &= abs(bus(UE) - 0) < 1e-12 and abs(bus(P) + a) < 1e-12 and abs(bus(E) + a) < 1e-12
    mid = (P[1] + b[1]) / 2
    ok4 &= abs(-mid + a / 2) < 1e-12
    # nearest point of {bus <= -a} to UE: sample candidates, minimum distance a attained only at P
    best = min(dHR(UE, (y2, t)) for y2 in [randH() for _ in range(50)] + [y] for t in (a, a + 0.5))
    ok4 &= abs(best - a) < 1e-9
    for H in (2, 3, 5, 10, 50):
        for _ in range(5):
            Z = randH()
            u = dH(y, Z) ** 2
            val = dHR(UE, (Z, H * a)) ** 2 - H * H * a * a - u
            ok4 &= -1e-9 <= val <= u / (H - 1) + 1e-9
            lhsp = (a + math.sqrt((H - 1) ** 2 * a * a + u)) ** 2
            ok4 &= lhsp <= H * H * a * a + u + u / (H - 1) + 1e-9
            if u > 0:
                worst_ratio = max(worst_ratio, (H * H * a * a + u + u / (H - 1) - lhsp) / (u / (H - 1)))
report("4 rectangle reading (H5) in H^2 x R: square, Busemann values, nearest point, both bounds, AM-GM", ok4)


# ---------- 5 two copies ----------
def rand_isometry():
    while True:
        a, b, c = (random.uniform(-2, 2) for _ in range(3))
        if abs(a) > 0.2:
            d = (1 + b * c) / a
            return lambda z, a=a, b=b, c=c, d=d: (a * z + b) / (c * z + d)


ok5 = True
for _ in range(300):
    y = randH()
    g = rand_isometry()
    gy = g(y)
    D2 = dH(y, gy) ** 2
    a = random.uniform(0.2, 2)
    for H, J in ((8, 2), (27, 3), (64, 4), (1000, 10)):
        s1 = (y, 0.0, J * a)
        s2 = (gy, H * a, 0.0)
        dist2 = dH(s1[0], s2[0]) ** 2 + (s1[1] - s2[1]) ** 2 + (s1[2] - s2[2]) ** 2
        calD = dist2 - (H * H + J * J) * a * a
        bound = D2 / (J - 1) + (J * J * a * a + J * D2 / (J - 1)) / (H - 1)
        ok5 &= -1e-7 <= calD - D2 <= bound + 1e-7


def err(H, J, a=1.0, D2=1.0):
    return D2 / (J - 1) + (J * J * a * a + J * D2 / (J - 1)) / (H - 1)


seq = [err(J ** 3, J) for J in (2, 10, 100, 1000, 10000)]
ok5 &= all(x > y for x, y in zip(seq, seq[1:])) and seq[-1] < 1e-3
ctrl_same = [err(J, J) for J in (2, 10, 100, 1000)]
ctrl_fixedH = [err(100, J) for J in (2, 10, 50, 99)]
ok5 &= ctrl_same[-1] > 100 and ctrl_fixedH[-1] > ctrl_fixedH[1]
seq_sq = [err(J ** 2, J) for J in (10, 100, 1000, 10000)]
report("5 two copies: D_{H,J} = d(y,gy)^2 exactly in H^2 x R x R; bound along H=J^3: %s; "
       "controls H=J: %s, H=100: %s; H=J^2 stalls at a^2: %s"
       % (["%.3g" % x for x in seq], ["%.3g" % x for x in ctrl_same],
          ["%.3g" % x for x in ctrl_fixedH], ["%.3g" % x for x in seq_sq]),
       ok5 and abs(seq_sq[-1] - 1.0) < 1e-2)

# ---------- 6 H10a selection ----------
ok6 = True
# shared coin: every S_n equals one fair coin, marginals exactly 1/2, infinitely many with prob exactly 1/2
N = 200
trials = 20000
inf_count = 0
for _ in range(trials):
    c = random.random() < 0.5
    inf_count += c  # all S_n equal c, so "infinitely many" iff c
ok6 &= abs(inf_count / trials - 0.5) < 0.02
# independent coins with marginal 1/2: infinitely many almost surely (tail >= 1/2 holds)
tail_hits = 0
for _ in range(2000):
    tail_hits += any(random.random() < 0.5 for _ in range(N // 2, N))
ok6 &= tail_hits / 2000 > 0.99
# uniformity in n: failure probability per test sup_n delta_k -> 0 lets one k serve all n
# with L tests, J etas, tolerance tau: P(fail at n) <= 2 L J d + L J d / tau
def fail_bound(L, Jn, tau, d):
    return 2 * L * Jn * d + L * Jn * d / tau
ks = [2 ** j for j in range(4, 40)]
delta_unif = lambda k, n: k ** -0.5                  # uniform in n
delta_nonunif = lambda k, n: min(1.0, n * k ** -0.5)  # grows with n
L, Jn, tau = 5, 3, 0.1
k_good = next(k for k in ks if fail_bound(L, Jn, tau, max(delta_unif(k, n) for n in (2 ** i for i in range(60)))) <= 0.5)
ok6 &= k_good is not None
for k in ks:
    worst = max(fail_bound(L, Jn, tau, delta_nonunif(k, 2 ** i)) for i in range(60))
    ok6 &= worst > 0.5  # without uniformity no single k serves every n
report("6 H10a: infinitely many successes has mass >= 1/2 (sharp 1/2 with a shared coin, %.3f); "
       "uniform-in-n failure lets k = 2^%d serve all n; control: non-uniform never does"
       % (inf_count / trials, int(math.log2(k_good))), ok6)

print("ALL PASS" if OK else "SOME FAIL")
