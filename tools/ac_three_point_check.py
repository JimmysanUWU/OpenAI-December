"""Round 16 (C): tests of AC Thm A.1 on tensors with three or more points,
in the cases where the theorem's own rules pin values down.  Self-written;
reads nothing from the release.

(A) GHZ orbit over Z.  T = (A (x) B (x) C) GHZ(c) with A, B, C in GL_n(Z)
    and integer c.  At every finite p the maps are invertible over Z_p, so
    P_p(T) = P_p(GHZ(c)) = W log sum_j |c_j|_p^(lam/W) exactly; H(T) =
    W log n (restriction both ways).  The product inequality (3) then
    REQUIRES  E P_inf(T) >= H - sum_p (P_p - H).  The theorem also caps
    P_inf(T) <= H + lam log ||T||_F and <= P_inf(GHZ(c)) + lam log prod ||A||.
    If the requirement ever exceeded a cap, Thm A.1 would be false.
(B) Internal consistency of the direct sum rule with the other rules:
    leg moving (Lipschitz), associativity, products, enlarging S, and the
    one-point limit.
(C) The W tensor on a triangle: the bounds the rules give are compatible.
"""
import math, itertools, random
import numpy as np

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1

def soft(w, vals):
    m = max(vals)
    if w == 0: return m
    return m + w*math.log(sum(math.exp((v - m)/w) for v in vals))
def half_perimeter(P):
    P = sorted(set(map(tuple, P)))
    if len(P) == 1: return 0.0
    def cr(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in P:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    h = lo[:-1] + up[:-1]
    return sum(math.dist(h[i], h[(i+1) % len(h)]) for i in range(len(h)))/2
def vp(n, p):
    v = 0
    while n % p == 0: n //= p; v += 1
    return v
def primes_of(n):
    out, d = [], 2
    while d*d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0: n //= d
        d += 1
    if n > 1: out.append(n)
    return out
def unimodular(n, rng, steps=8, B=3):
    M = np.eye(n, dtype=np.int64)
    for _ in range(steps if n > 1 else 0):
        i, j = rng.choice(n, 2, replace=False)
        M[i] += rng.integers(-B, B+1)*M[j]
    if rng.random() < .5:
        k = rng.integers(n); M[k] = -M[k]
    return M

# ---------------------------------------------------------------- (A)
rng = np.random.default_rng(16)
ok_cap1 = ok_cap2 = ok_det = True; worst = 1e9; tested = 0
for trial in range(1500):
    n = int(rng.integers(1, 5))  # n = 1 is a scalar
    c = [int(x) for x in rng.integers(1, 40, n)*rng.choice([-1, 1], n)]
    A, B, C = (unimodular(n, rng) for _ in range(3))
    T = np.einsum('j,aj,bj,cj->abc', np.array(c, float), A.astype(float),
                  B.astype(float), C.astype(float))
    pts = [tuple(rng.uniform(-2, 2, 2)) for _ in range(3)]
    W = half_perimeter(pts)
    lam = float(rng.choice([.01, .1, .5, 1, 3, 10]))
    a = W + lam/2
    H = W*math.log(n)
    ps = sorted(set(p for x in c for p in primes_of(abs(x))))
    Pp = {p: soft(W, [-lam*vp(abs(x), p)*math.log(p) for x in c]) for p in ps}
    required = H - sum(Pp[p] - H for p in ps)
    FT = np.linalg.norm(T)
    cap1 = H + lam*math.log(FT)
    Pghz = soft(a, [lam*math.log(abs(x)) for x in c])
    cap2 = Pghz + lam*math.log(np.linalg.norm(A, 2)*np.linalg.norm(B, 2)*np.linalg.norm(C, 2))
    ok_cap1 &= required <= cap1 + 1e-9
    ok_cap2 &= required <= cap2 + 1e-9
    worst = min(worst, cap1 - required, cap2 - required)
    # the inequality behind cap1: ||T||_F >= sqrt(n) * geometric mean |c|
    gm = math.exp(sum(math.log(abs(x)) for x in c)/n)
    ok_det &= FT >= math.sqrt(n)*gm*(1 - 1e-12)
    tested += 1
check(f"(A) GHZ orbit over Z ({tested} tensors): required P_inf <= H + lam log||T||_F", ok_cap1)
check("(A) required P_inf <= P_inf(GHZ(c)) + lam log prod ||A||_op", ok_cap2)
check(f"(A) the reason: ||T||_F >= sqrt(n) gm|c| (integral minors + AM-GM); min slack {worst:.3g}", ok_det)

# ---------------------------------------------------------------- (B)
# B1 leg moving: d/dW soft_W(a) = entropy(p) >= 0; with each a_i moving at
# rate <= log q_i the total rate is <= ent(p) + sum p_i log q_i <= log sum q_i
ok = True
for _ in range(3000):
    k = random.randint(1, 6); W = random.uniform(.05, 5)
    av = [random.uniform(-5, 5) for _ in range(k)]
    q = [random.randint(1, 9) for _ in range(k)]
    m = max(av); e = [math.exp((x - m)/W) for x in av]; Z = sum(e); p = [x/Z for x in e]
    ent = -sum(x*math.log(x) for x in p if x > 0)
    h = 1e-6
    num = (soft(W + h, av) - soft(W, av))/h
    ok &= abs(num - ent) < 1e-4
    ok &= ent + sum(pi*math.log(qi) for pi, qi in zip(p, q)) <= math.log(sum(q)) + 1e-12
check("(B1) direct sum rule is compatible with the leg-moving bound (Gibbs inequality)", ok)
# B2 associativity, shift (products with a common factor), symmetry
ok = True
for _ in range(2000):
    W = random.uniform(0, 4); av = [random.uniform(-6, 6) for _ in range(random.randint(2, 6))]
    s = random.uniform(-3, 3); split = random.randint(1, len(av) - 1)
    ok &= abs(soft(W, [soft(W, av[:split]), soft(W, av[split:])]) - soft(W, av)) < 1e-9
    ok &= abs(soft(W, [x + s for x in av]) - (soft(W, av) + s)) < 1e-9
check("(B2) soft_W is associative and shift-equivariant (products distribute over sums)", ok)
# B3 enlarging S adds a label leg; restricting it by (1,...,1) must not raise H:
#     soft_W(S) <= soft_W(S''), true as soft is increasing in W
ok = True
for _ in range(2000):
    pts = [tuple(np.random.default_rng(_).uniform(-2, 2, 2)) for _ in range(3)]
    extra = tuple(np.random.default_rng(10**6 + _).uniform(-2, 2, 2))
    W1, W2 = half_perimeter(pts), half_perimeter(pts + [extra])
    av = [random.uniform(-4, 4) for _ in range(random.randint(1, 5))]
    ok &= soft(W1, av) <= soft(W2, av) + 1e-12
check("(B3) direct sum over a larger S never gives a smaller value (restriction of the label leg)", ok)
# B4 one-point limit of a triangle GHZ: W -> 0 recovers lam log ||c||_2 at infinity
ok = True
for _ in range(500):
    c = np.random.default_rng(_).uniform(.1, 5, random.randint(1, 6)); lam = random.uniform(.01, 5)
    ok &= abs(soft(lam/2, list(lam*np.log(c))) - lam*math.log(np.linalg.norm(c))) < 1e-9
check("(B4) collapsing all points gives P_inf = lam log ||c||_2, the forced one-point value", ok)

# ---------------------------------------------------------------- (C)
# W tensor e001+e010+e100 on a triangle.  It is a restriction of GHZ(3)
# (so H <= W(S) log 3) and restricts onto a rank-2 wire on each edge
# (so H >= |xy| log 2).  The window is nonempty since W(S) >= each edge.
ok = True
for _ in range(2000):
    pts = [tuple(np.random.default_rng(5*_ + 1).uniform(-3, 3, 2)) for _ in range(3)]
    Ws = half_perimeter(pts)
    edge = max(math.dist(pts[i], pts[j]) for i, j in [(0, 1), (0, 2), (1, 2)])
    ok &= edge*math.log(2) <= Ws*math.log(3) + 1e-12
# explicit restriction maps for the two claims
Wt = np.zeros((2, 2, 2)); Wt[0, 0, 1] = Wt[0, 1, 0] = Wt[1, 0, 0] = 1
G3 = np.zeros((3, 3, 3))
for j in range(3): G3[j, j, j] = 1
Mmap = np.array([[1, 1, 0], [0, 0, 1]], float)    # sends e0,e1 -> e0, e2 -> e1 (leg 1)
M2 = np.array([[1, 0, 1], [0, 1, 0]], float)      # leg 2
M3 = np.array([[0, 1, 1], [1, 0, 0]], float)      # leg 3
img = np.einsum('ai,bj,ck,ijk->abc', Mmap, M2, M3, G3)
ok &= np.allclose(img, Wt)
edge_mat = np.einsum('ijk,k->ij', Wt, np.array([1., 0]))   # contract leg 3 with e0*
ok &= np.linalg.matrix_rank(edge_mat) == 2
check("(C) W tensor: GHZ(3) restricts to W; W restricts to a rank-2 wire; window nonempty", ok)

print("ALL PASS" if fails == 0 else f"{fails} FAILED")
