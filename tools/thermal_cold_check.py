"""Round 89: trunk attack on AC section B10 (L3785-3880), equality of the thermal
and cold distances, where the n-step segment through opposite flags forces zero
loss on every single-template step.

 1 Opposite flags (L3801-3812): tops are coordinate forms, bottoms the first j rows
   of a Vandermonde matrix with distinct nodes over F_p. A top subspace of
   dimension d - j and the bottom subspace of dimension j are complementary iff the
   j x j minor of the first j Vandermonde rows on the complementary columns is
   nonzero; it is a Vandermonde determinant, nonzero for every column set
   (exhaustive for d <= 10 over F_p, p in {11, 13, 101}). Control: starting the
   powers at degree 1 with the node 0 among the columns makes some minors vanish,
   so "beginning with powers of degree zero" matters.
 2 From the squared distance to the distance: if 0 <= x <= L and E x^2 -> L^2 then
   E(L - x) <= E(L^2 - x^2)/L -> 0 (random laws), so the expected deficit is o(n).
 3 Additivity of deficits: for points on a path with cold lengths l_k (additive) and
   thermal distances d_k <= l_k, sum (l_k - d_k) <= l - d(x_0, x_n) by the
   triangle inequality (random paths in the hyperbolic plane with l_k >= d_k).
 4 Positive proportion: if a step law with expected deficit delta_0 >= 0 occurs on
   at least eta n of n steps, then eta n delta_0 <= o(n) forces delta_0 = 0; with
   the paper's rate C'/sqrt(n) the bound eta delta_0 <= C'' / sqrt(n) excludes any
   fixed delta_0 > 0 once n > (C''/(eta delta_0))^2.
 5 Endpoint move O(sqrt n): changing n coordinates by at most |b_*| + gamma moves a
   point by at most sqrt(n) (|b_*| + gamma) in the l^2 metric of the flat.
"""
import itertools
import math
import random

random.seed(89)
OK = True


def report(name, ok):
    global OK
    OK = OK and ok
    print(("PASS " if ok else "FAIL ") + name)


def det_mod(M, p):
    M = [row[:] for row in M]
    n = len(M)
    det = 1
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] % p), None)
        if piv is None:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            det = -det
        det = det * M[c][c] % p
        inv = pow(M[c][c], p - 2, p)
        for r in range(c + 1, n):
            f = M[r][c] * inv % p
            if f:
                M[r] = [(x - f * y) % p for x, y in zip(M[r], M[c])]
    return det % p


# ---------- 1 opposite flags ----------
ok1 = True
ctrl = False
for p in (11, 13, 101):
    for d in range(2, 11):
        if d > p:
            continue
        nodes = random.sample(range(p), d)
        V = [[pow(x, k, p) for x in nodes] for k in range(d)]
        for j in range(1, d):
            for cols in itertools.combinations(range(d), j):
                minor = [[V[r][c] for c in cols] for r in range(j)]
                ok1 &= det_mod(minor, p) != 0
        # control: powers from degree 1, node 0 included
        nodes0 = [0] + random.sample(range(1, p), d - 1)
        V1 = [[pow(x, k + 1, p) for x in nodes0] for k in range(d)]
        for j in range(1, d):
            for cols in itertools.combinations(range(d), j):
                if 0 in cols:
                    minor = [[V1[r][c] for c in cols] for r in range(j)]
                    if det_mod(minor, p) == 0:
                        ctrl = True
report("1 first j Vandermonde rows are independent on every j columns (all minors, d <= 10); control from degree 1 with node 0 fails: %s" % ctrl, ok1 and ctrl)

# ---------- 2 deficit from second moments ----------
ok2 = True
for _ in range(2000):
    L = random.uniform(0.1, 5)
    xs = [L * random.random() ** random.uniform(0.01, 0.5) for _ in range(50)]
    Ex2 = sum(x * x for x in xs) / len(xs)
    Edef = sum(L - x for x in xs) / len(xs)
    ok2 &= Edef <= (L * L - Ex2) / L + 1e-12
report("2 E(L - x) <= (L^2 - E x^2)/L for 0 <= x <= L", ok2)


# ---------- 3 additivity of deficits ----------
def d_h2(a, b):
    (x1, y1), (x2, y2) = a, b
    return math.acosh(1 + ((x1 - x2) ** 2 + (y1 - y2) ** 2) / (2 * y1 * y2))


ok3 = True
for _ in range(2000):
    k = random.randint(2, 12)
    pts = [(random.uniform(-3, 3), math.exp(random.uniform(-2, 2))) for _ in range(k + 1)]
    ds = [d_h2(pts[i], pts[i + 1]) for i in range(k)]
    ls = [dd + random.uniform(0, 1) for dd in ds]  # cold lengths dominate
    lhs = sum(l - dd for l, dd in zip(ls, ds))
    rhs = sum(ls) - d_h2(pts[0], pts[-1])
    ok3 &= lhs <= rhs + 1e-9
report("3 sum of step deficits <= endpoint deficit (triangle inequality)", ok3)

# ---------- 4 positive proportion ----------
ok4 = True
for _ in range(1000):
    eta = random.uniform(0.01, 1)
    delta0 = random.uniform(1e-3, 1)
    C = random.uniform(0.1, 10)
    nmin = (C / (eta * delta0)) ** 2
    n = int(nmin) + 1
    ok4 &= eta * n * delta0 > C * math.sqrt(n)
report("4 a fixed positive step deficit on a positive proportion of steps contradicts the C' sqrt(n) total", ok4)

# ---------- 5 endpoint move ----------
ok5 = True
for _ in range(1000):
    n = random.randint(1, 500)
    bound = random.uniform(0.1, 3)
    move = [random.uniform(-bound, bound) for _ in range(n)]
    ok5 &= math.sqrt(sum(m * m for m in move)) <= math.sqrt(n) * bound + 1e-12
report("5 moving n coordinates by at most |b_*| + gamma moves the point by O(sqrt n)", ok5)

print("ALL PASS" if OK else "SOME FAIL")
