"""Round 219: RH §§3.4.1-3.4.2 (pressure rules and the copying bound), the start of Thm 3.24's proof.
Checks:
 1. The interpolation identity behind the copying bound (p. 176): on a grid Y of size N = (1+|T|)D, with L_y the
    Lagrange basis, sum_y L_y(u + lam x) * prod_{S minus s0} (y - lam x)^{e_s} * prod_{T minus S} (y/lam)^{f_t}
    = u^{sum e} (x + u/lam)^{sum f}, exactly (sympy, symbolic u, x, lam), because the degree in y,
    at most (|T| - 1)(D - 1), is below N; and the constant term in 1/lam is u^{sum e} x^{sum f}: copies of the symbol
    x at the new points with a diagonal in u left on S.
 2. The limit: (w(T) log((1+|T|) M^n) - w(S) log M^n)/n -> (w(T) - w(S)) log M.
 3. The sum estimate (p. 175): for values c_i and coefficient w, max over multiplicities k (sum k = N) of
    sum k_i c_i + w log multinomial(N; k) <= N w log sum_i exp(c_i / w), and (1/N) of the left side tends to the
    right side as N grows (Gibbs).
 4. The pressure rules in the honest planar model (a diagonal symbol of size M held on a finite set S of the
    Euclidean plane has value w(S) log M, w = half perimeter of the convex hull = sqrt(2 pi) E max <G, x>):
    value 0 at one point, translation invariance, homogeneity of degree one, joint convexity under affine motions
    of the points (midpoint test), copying from S to T never lowers the value, moving one leg by delta
    changes the value by at most delta log M, and Def 3.53's residue functional (the right derivative at h = 0 of
    the value of the dilated placement) is w(S) log M.
 5. The activation bound alpha <= 1/a - 1/b of §3.4.1.2: the derivative of int (s min(r - a, b - r))_+ dr/r^2 under
    expanding the band at both ends is s (1/a - 1/b) exactly.
"""
import itertools, math, random
import sympy as sp
random.seed(219)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
u, x, lam, y = sp.symbols("u x lam y")
def lagrange(grid, yv, at):
    return sp.prod([(at - g) / (yv - g) for g in grid if g != yv])
ok1 = True; cases = 0
for D, nS, nT in [(2, 2, 3), (3, 2, 3), (2, 3, 4), (3, 1, 3), (2, 2, 4)]:
    N = (1 + nT) * D; grid = list(range(N))
    for _ in range(3):
        e = [random.randint(0, D - 1) for _ in range(nS - 1)]; f = [random.randint(0, D - 1) for _ in range(nT - nS)]
        P = sp.prod([(y - lam*x)**k for k in e]) * sp.prod([(y/lam)**k for k in f])
        assert sp.degree(sp.expand(P), y) <= (nT - 1) * (D - 1) < N
        lhs = sp.expand(sum(lagrange(grid, g, u + lam*x) * P.subs(y, g) for g in grid))
        rhs = sp.expand(u**sum(e) * (x + u/lam)**sum(f))
        ok1 &= sp.simplify(lhs - rhs) == 0
        ok1 &= sp.simplify(sp.limit(rhs, lam, sp.oo) - u**sum(e) * x**sum(f)) == 0
        cases += 1
check("1. Lagrange identity of the copying bound, and its constant term in 1/lam", ok1, f"({cases} cases)")
ok2 = True
for wS, wT, M, nT in [(1.0, 2.5, 3, 4), (0.0, 1.0, 2, 2), (2.0, 2.0, 5, 3)]:
    vals = [(wT * math.log((1 + nT) * M**n) - wS * math.log(M**n)) / n for n in (10, 100, 1000, 10**5)]
    ok2 &= abs(vals[-1] - (wT - wS) * math.log(M)) < 1e-3 * (1 + wT) and abs(vals[-1] - vals[-2]) < abs(vals[0] - vals[1])
check("2. the limit gives (w(T) - w(S)) log M", ok2)
def lmult(ks): return math.lgamma(sum(ks) + 1) - sum(math.lgamma(k + 1) for k in ks)
ok3 = True; gibbs = []; ctrl = True
for _ in range(200):
    m = random.randint(2, 3); c = [random.uniform(-2, 2) for _ in range(m)]; w = random.uniform(0.2, 2)
    N = random.choice([6, 12, 24])
    best = max(sum(k*ci for k, ci in zip(ks, c)) + w * lmult(ks) for ks in itertools.product(range(N + 1), repeat=m) if sum(ks) == N)
    bound = N * w * math.log(sum(math.exp(ci / w) for ci in c))
    ok3 &= best <= bound + 1e-9; gibbs.append(bound / N - best / N)
check("3. sum estimate: max of sum k c + w log multinomial <= N w log sum exp(c/w)", ok3, f"(gap per copy at most {max(gibbs):.3f})")
def hull(P):
    P = sorted(set(P))
    if len(P) <= 2: return P
    def cr(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, hi = [], []
    for p in P:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(hi) >= 2 and cr(hi[-2], hi[-1], p) <= 0: hi.pop()
        hi.append(p)
    return lo[:-1] + hi[:-1]
def width(S):
    H = hull(S)
    if len(H) == 1: return 0.0
    if len(H) == 2: return math.dist(*H)
    return sum(math.dist(H[i], H[(i+1) % len(H)]) for i in range(len(H))) / 2
def mc_width(S, n=20000):
    tot = 0.0
    for _ in range(n):
        g = (random.gauss(0, 1), random.gauss(0, 1)); tot += max(g[0]*p[0] + g[1]*p[1] for p in S)
    return math.sqrt(2*math.pi) * tot / n
ok4 = True
S0 = [(0, 0), (1, 0), (0.3, 0.8)]
ok4 &= abs(mc_width(S0) - width(S0)) < 0.05
for _ in range(500):
    S = [(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in range(random.randint(1, 5))]
    M = random.randint(2, 6); val = lambda Q: width(Q) * math.log(M)
    tv = (random.uniform(-3, 3), random.uniform(-3, 3)); c = random.uniform(0, 4)
    ok4 &= abs(val([(p[0]+tv[0], p[1]+tv[1]) for p in S]) - val(S)) < 1e-9
    ok4 &= abs(val([(c*p[0], c*p[1]) for p in S]) - c*val(S)) < 1e-9
    V = [(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in S]
    mot = lambda s: [(p[0] + s*v[0], p[1] + s*v[1]) for p, v in zip(S, V)]
    ok4 &= val(mot(0.5)) <= (val(mot(0)) + val(mot(1))) / 2 + 1e-9
    T = S + [(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in range(2)]
    ok4 &= val(T) - val(S) >= -1e-12
    i = random.randrange(len(S)); d = (random.uniform(-.5, .5), random.uniform(-.5, .5))
    S2 = list(S); S2[i] = (S[i][0] + d[0], S[i][1] + d[1])
    ok4 &= abs(val(S2) - val(S)) <= math.hypot(*d) * math.log(M) + 1e-9
    h = 1e-6; ok4 &= abs(val([(h*p[0], h*p[1]) for p in S]) / h - val(S)) < 1e-6
ok4 &= width([(0.2, 0.7)]) == 0
check("4. pressure rules in the planar diagonal model (one point, translation, homogeneity, convexity, copying, moving a leg, residue functional)", ok4)
a, b, s = sp.Rational(3, 2), sp.Rational(5, 2), sp.Rational(7, 3); r, eps = sp.symbols("r eps", positive=True)
Fe = sp.integrate(s*(r - (a - eps)) / r**2, (r, a - eps, (a + b)/2)) + sp.integrate(s*((b + eps) - r) / r**2, (r, (a + b)/2, b + eps))
dF = sp.simplify(sp.diff(Fe, eps).subs(eps, 0))
check("5. the tent integral grows at rate s (1/a - 1/b) under symmetric expansion of the band", sp.simplify(dF - s*(1/a - 1/b)) == 0, f"(rate {dF})")
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
