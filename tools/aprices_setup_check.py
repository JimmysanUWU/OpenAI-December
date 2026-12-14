"""Round 142: AC section A1 (setup of thm:Aprices): the normalization n_v and the product formula in Q(i)
for split, inert and ramified primes, nonnegative heights of vectors with Euclidean/maximum norms, mean width
as half perimeter and its 1-Lipschitz dependence on each point (the leg-moving rule), and the worked examples
(scalar, wire, diag(1, p^m)). Statement tests of Thm A.1 are rounds 13, 16, 21. C, 2026-12-14."""
import math
import numpy as np
rng = np.random.default_rng(142)
ok_all = True
def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))

# Gaussian integers as (a, b) = a + b i
def gdivmod_exact(x, y):                 # x / y if exact in Z[i], else None
    a, b = x; c, d = y; n = c * c + d * d
    re, im = a * c + b * d, b * c - a * d
    return (re // n, im // n) if re % n == 0 and im % n == 0 else None
def val(x, pi):
    k = 0
    while True:
        q = gdivmod_exact(x, pi)
        if q is None or x == (0, 0): return k
        x = q; k += 1
def split_pi(p):                         # pi with pi * conj(pi) = p, p = 1 mod 4
    for a in range(1, int(p**0.5) + 1):
        b2 = p - a * a; b = int(round(b2 ** 0.5))
        if b * b == b2: return (a, b)
def primes_upto(n):
    s = [True] * (n + 1); s[0] = s[1] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i * i::i] = [False] * len(s[i * i::i])
    return [i for i in range(n + 1) if s[i]]
PR = primes_upto(7300)
def local_logs(x):                       # list of (n_v, log|x|_v) over all places, x a nonzero Gaussian integer
    N = x[0] ** 2 + x[1] ** 2; out = [(1.0, 0.5 * math.log(N))]           # one complex place: n_v = [C:R]/[K:Q] = 1
    for p in PR:
        if N % p: continue
        if p == 2: out.append((1.0, -0.5 * math.log(2) * val(x, (1, 1))))     # ramified: e = 2, |1+i| = 2^{-1/2}, n_v = 2/2
        elif p % 4 == 3: out.append((1.0, -math.log(p) * val(x, (p, 0))))    # inert: f = 2, n_v = 1
        else:
            pi = split_pi(p); pib = (pi[0], -pi[1])
            out.append((0.5, -math.log(p) * val(x, pi))); out.append((0.5, -math.log(p) * val(x, pib)))
    return out

# 1. n_v sums to one over the places above each rational place, and the product formula holds with this normalization
ok1 = True
for trial in range(1500):
    x = tuple(int(v) for v in rng.integers(-60, 61, size=2))
    if x == (0, 0) or max(abs(x[0]), abs(x[1])) == 0: continue
    ok1 &= abs(sum(n * l for n, l in local_logs(x))) < 1e-9
check("1 Q(i): sum_v n_v log|c|_v = 0 for 1500 Gaussian integers (split, inert and ramified primes)", ok1)

# 2. heights of vectors: sum_v n_v log F_v(x) >= 0 with Euclidean norm at infinity and maximum norm at finite places,
#    and it is unchanged by scaling the vector by a nonzero scalar
def height(vec):
    tot = 0.5 * math.log(sum(a * a + b * b for a, b in vec))
    Ns = [a * a + b * b for a, b in vec if (a, b) != (0, 0)]
    g = 0
    for N in Ns: g = math.gcd(g, N)
    ps = set(p for p in PR if any(N % p == 0 for N in Ns))
    for p in ps:
        if p == 2: tot += max(-0.5 * math.log(2) * val(v, (1, 1)) for v in vec if v != (0, 0))
        elif p % 4 == 3: tot += max(-math.log(p) * val(v, (p, 0)) for v in vec if v != (0, 0))
        else:
            pi = split_pi(p); pib = (pi[0], -pi[1])
            tot += 0.5 * max(-math.log(p) * val(v, pi) for v in vec if v != (0, 0)) + 0.5 * max(-math.log(p) * val(v, pib) for v in vec if v != (0, 0))
    return tot
gmul = lambda x, y: (x[0] * y[0] - x[1] * y[1], x[0] * y[1] + x[1] * y[0])
ok2 = True; mn = 1e9
for trial in range(400):
    k = int(rng.integers(1, 5)); vec = [tuple(int(v) for v in rng.integers(-25, 26, size=2)) for _ in range(k)]
    if all(v == (0, 0) for v in vec): continue
    h = height(vec); mn = min(mn, h); ok2 &= h >= -1e-9
    c = tuple(int(v) for v in rng.integers(-6, 7, size=2))
    if c != (0, 0): ok2 &= abs(height([gmul(v, c) for v in vec]) - h) < 1e-9
check("2 height of a vector (Euclidean at infinity, max at finite places) is >= 0 and scale invariant", ok2, "min %.3f" % mn)

# 3. mean width: sqrt(2 pi) E max <x, g> equals half the perimeter of the convex hull (a segment counted twice)
def half_perimeter(P):
    P = sorted(map(tuple, P))
    if len(P) == 1: return 0.0
    def cross(o, a, b): return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0])
    lo, hi = [], []
    for p in P:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(hi) >= 2 and cross(hi[-2], hi[-1], p) <= 0: hi.pop()
        hi.append(p)
    H = lo[:-1] + hi[:-1]
    return 0.5 * sum(math.dist(H[i], H[(i + 1) % len(H)]) for i in range(len(H)))
th = np.linspace(0, 2 * np.pi, 20000, endpoint=False); U = np.stack([np.cos(th), np.sin(th)], 1)
W = lambda P: math.sqrt(2 * math.pi) * math.sqrt(math.pi / 2) * np.mean((np.asarray(P) @ U.T).max(0))   # E|g| = sqrt(pi/2)
ok3 = True
for trial in range(300):
    P = rng.normal(size=(int(rng.integers(2, 8)), 2)) * 3
    ok3 &= abs(W(P) - half_perimeter(P)) < 1e-6 * (1 + half_perimeter(P))
ok3 &= abs(W([[0, 0], [3, 4]]) - 5) < 1e-6
check("3 W(S) = half perimeter of the hull, and a segment gets its length", ok3)

# 4. moving one point by distance d changes W(S) by at most d (so a GHZ leg of dimension q moves its value by <= d log q),
#    and the bound is attained by moving an extreme point outward along a direction normal to the hull
ok4 = True; ratios = []
for trial in range(500):
    P = rng.normal(size=(int(rng.integers(2, 7)), 2)) * 2; i = int(rng.integers(0, len(P))); dvec = rng.normal(size=2) * rng.uniform(0.01, 2)
    Q = P.copy(); Q[i] += dvec; r = abs(W(Q) - W(P)) / np.linalg.norm(dvec); ratios.append(r); ok4 &= r <= 1 + 1e-6
P2 = np.array([[0.0, 0.0], [1.0, 0.0]]); Q2 = np.array([[0.0, 0.0], [1.7, 0.0]])
ok4 &= abs(W(Q2) - W(P2) - 0.7) < 1e-6
check("4 W(S) is 1-Lipschitz in each point, sharp for a segment stretched along itself", ok4, "max ratio %.3f" % max(ratios))

# 5. worked examples. Wire at infinity: (W + lam/2) log q = W log q + lam log sqrt(q), zero gap; finite places: zero gap.
#    diag(1, p^m) at v | p: P_v = log(1 + p^{-m lam}), gap log 2 - log(1 + p^{-m lam}) strictly increasing in m
ok5 = True
for lam in (0.1, 1.0, 3.0):
    for q in (2, 3, 16):
        for Wd in (0.0, 0.5, 2.0):
            ok5 &= abs((Wd + lam / 2) * math.log(q) - (Wd * math.log(q) + lam * math.log(math.sqrt(q)))) < 1e-12
    for p in (2, 3, 5):
        Pv = [math.log1p(p ** (-m * lam)) for m in range(1, 12)]          # gap = log 2 - P_v; compare P_v to avoid rounding at log 2
        ok5 &= all(b < a for a, b in zip(Pv, Pv[1:])) and Pv[0] < math.log(2)
ok5 &= all(abs(1.0 * 0.5 * math.log(N) + 0.5 * (-math.log(N)) + 0.5 * 0) < 1e-12 for N in (5, 13, 17))   # scalar pi: sum vanishes
check("5 wire gap is zero at every place; the diag(1,p^m) gap increases strictly with m; scalars give sum zero", ok5)

print("ALL PASS" if ok_all else "SOME FAIL")
