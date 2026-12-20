#!/usr/bin/env python3
"""Round 65: RH §§3.2.1.1-3.2.1.2 (tensor functionals, restriction and transport bounds).

 F1. Gauss valuation is multiplicative (lexicographically first minimal monomials cannot cancel);
 F2. extended value: number of monomials of degree <= nD in d variables is C(nD+d, d);
 F3. interpolation needs M points whose residues give a basis of the dual of polys of degree <= nD:
     possible over a large residue field, impossible over F_p once nD >= p (control) -- consistent with
     Theorem 3.27 being over Qbar (residue fields Fpbar, checked on the PDF: "over \\overline{Q}");
 F4. recognizing the direct sum rule: (1/n) max_a [sum a_j p_j + w log multinom(n; a)] -> w log sum 2^{p_j/w};
 F5. width (Gaussian, w = sqrt(2 pi) E max <g,x>) is monotone and at most the length of any spanning tree;
     a binary wire has width = distance;
 F6. joint convexity: the choice k ~ Q/(1+2^{nc/d}) gives log(b_{k+-1}/b_k) = +-nc/d + O(1);
     the two realizations give the a = 1/4 bound; the corner swap halves a (exact algebra).
"""
import itertools, math, random
random.seed(65)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# F1 Gauss valuation
def vp(x, p):
    if x == 0: return math.inf
    v = 0
    while x % p == 0: x //= p; v += 1
    return v
def gauss(poly, p, t):
    return min(vp(c, p) + sum(a * ti for a, ti in zip(mono, t)) for mono, c in poly.items() if c != 0)
def pmul(f, g):
    h = {}
    for a, c in f.items():
        for b, e in g.items():
            m = tuple(x + y for x, y in zip(a, b)); h[m] = h.get(m, 0) + c * e
    return {m: c for m, c in h.items() if c}
good = True
for _ in range(2000):
    p = random.choice([2, 3, 5]); d = random.randint(1, 3)
    t = [random.choice([random.uniform(-2, 2), 0.0, 1.0]) for _ in range(d)]
    def rpoly():
        return {tuple(random.randint(0, 3) for _ in range(d)): random.choice([1, -1]) * p ** random.randint(0, 3) * random.randint(1, 4)
                for _ in range(random.randint(1, 5))}
    f, g = rpoly(), rpoly()
    fg = pmul(f, g)
    if not fg: continue
    if abs(gauss(fg, p, t) - gauss(f, p, t) - gauss(g, p, t)) > 1e-9: good = False
check("F1: Gauss valuation multiplicative (2000 random products, real weights t)", good)

# F2 monomial count
good = all(sum(1 for a in itertools.product(range(N + 1), repeat=d) if sum(a) <= N) == math.comb(N + d, d)
           for N in range(0, 9) for d in range(1, 4))
check("F2: #monomials of degree <= N in d variables = C(N+d, d)", good)

# F3 interpolation over residue fields
def rank_mod(M, p):
    M = [r[:] for r in M]; rk = 0; cols = len(M[0])
    for c in range(cols):
        piv = next((r for r in range(rk, len(M)) if M[r][c] % p), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], -1, p)
        for r in range(len(M)):
            if r != rk and M[r][c] % p:
                f = M[r][c] * inv % p
                M[r] = [(x - f * y) % p for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk
def evalmat(points, N, d, p):
    monos = [a for a in itertools.product(range(N + 1), repeat=d) if sum(a) <= N]
    return [[math.prod(pow(x, e, p) for x, e in zip(pt, a)) % p for a in monos] for pt in points], len(monos)
# large prime field: random points give a basis
p = 10007; N, d = 4, 2
pts = [tuple(random.randrange(p) for _ in range(d)) for _ in range(math.comb(N + d, d))]
M, m = evalmat(pts, N, d, p)
check("F3: over a large residue field C(N+d,d) random points give an invertible evaluation matrix",
      rank_mod(M, p) == m)
# small field: impossible once N >= p (x^p - x vanishes everywhere)
p = 3; N, d = 3, 1
allpts = [(x,) for x in range(p)]
M, m = evalmat(allpts, N, d, p)
check("F3 control: over F_3 no point set interpolates degree 3 in one variable (rank %d < %d)" % (rank_mod(M, p), m),
      rank_mod(M, p) < m)

# F4 direct sum rule from multinomials
good = True
for _ in range(200):
    w = random.uniform(0.2, 3); r = random.randint(2, 4); ps = [random.uniform(-3, 5) for _ in range(r)]
    target = w * math.log2(sum(2 ** (x / w) for x in ps))
    n = 400
    # maximize over compositions: optimum near a_j ~ n 2^{p_j/w}/sum; search a neighbourhood
    Z = sum(2 ** (x / w) for x in ps)
    base = [n * 2 ** (x / w) / Z for x in ps]
    best = -1e18
    for delta in itertools.product(range(-2, 3), repeat=r - 1):
        a = [max(0, round(base[j]) + delta[j]) for j in range(r - 1)]
        last = n - sum(a)
        if last < 0: continue
        a.append(last)
        lm = math.lgamma(n + 1) - sum(math.lgamma(x + 1) for x in a)
        best = max(best, sum(x * y for x, y in zip(a, ps)) + w * lm / math.log(2))
    if not (target - 0.1 < best / n <= target + 1e-9): good = False
check("F4: (1/n) max_a [sum a_j p_j + w log multinom] -> w log sum 2^{p_j/w} (n=400, within 0.1, never above)", good)

# F5 Gaussian width vs spanning trees
def gwidth(S, samples=40000):
    dim = len(S[0]); tot = 0.0
    for _ in range(samples):
        g = [random.gauss(0, 1) for _ in range(dim)]
        tot += max(sum(a * b for a, b in zip(g, x)) for x in S)
    return math.sqrt(2 * math.pi) * tot / samples
def mst(S):
    n = len(S); inT = {0}; L = 0.0
    while len(inT) < n:
        best = min((math.dist(S[i], S[j]), j) for i in inT for j in range(n) if j not in inT)
        L += best[0]; inT.add(best[1])
    return L
good = True; worst = 0
for _ in range(40):
    S = [tuple(random.uniform(-1, 1) for _ in range(3)) for _ in range(random.randint(2, 7))]
    wS = gwidth(S, 8000); L = mst(S)
    worst = max(worst, wS / L)
    if wS > L * 1.03: good = False
check("F5: Gaussian width <= minimal spanning tree length in R^3 (max ratio %.3f)" % worst, good)
seg = [(0.0, 0.0, 0.0), (1.3, 0.4, -0.2)]
check("F5: binary wire width = distance (%.3f vs %.3f)" % (gwidth(seg), math.dist(*seg)),
      abs(gwidth(seg) - math.dist(*seg)) < 0.03)

# F6 binomial choice and the halving algebra
good = True
for _ in range(300):
    n = random.randint(5, 40); q = random.randint(2, 5); d = random.uniform(0.3, 3)
    c = random.uniform(-0.9, 0.9) * d * math.log2(q)
    Q = q ** n
    from decimal import Decimal, getcontext
    getcontext().prec = 120
    x = Decimal(n * c / d)
    k = int((Decimal(Q) / (1 + Decimal(2) ** x)).to_integral_value())   # exact enough: 120 digits
    k = min(max(k, 1), Q - 1)
    up = math.log2(Q - k) - math.log2(k + 1); down = math.log2(k) - math.log2(Q - k + 1)
    if abs(up - n * c / d) > 3 or abs(down + n * c / d) > 3: good = False
check("F6: log(b_{k+1}/b_k) = nc/d + O(1), log(b_{k-1}/b_k) = -nc/d + O(1)", good)
good = True
for _ in range(2000):
    N = {(i, j): random.uniform(-5, 5) for i in (0, 1) for j in (0, 1)}
    c = 0.5 * (N[0, 0] + N[0, 1] - N[1, 0] - N[1, 1])
    N0 = (N[0, 0] + N[0, 1]) / 2; N1 = (N[1, 0] + N[1, 1]) / 2
    b1 = N1 + c / 2; b0 = N0 - c / 2
    quarter = 0.25 * sum(N.values())
    if abs(b1 - quarter) > 1e-12 or abs(b0 - quarter) > 1e-12: good = False
    a = random.uniform(0, 0.25)
    D = N[0, 0] + N[1, 1] - N[0, 1] - N[1, 0]
    if abs((N[1, 1] + c - N[0, 1]) - D / 2) > 1e-12 or abs((N[0, 0] - c - N[1, 0]) - D / 2) > 1e-12: good = False
    old = (0.5 - a) * (N[0, 0] + N[1, 1]) + a * (N[0, 1] + N[1, 0])
    new = (0.5 - a / 2) * (N[0, 0] + N[1, 1]) + (a / 2) * (N[0, 1] + N[1, 0])
    if abs(old + a * D / 2 - new) > 1e-12: good = False
check("F6: both realizations give (N00+N01+N10+N11)/4 at the midpoint (a = 1/4); corner swap adds aD/2, "
      "which is exactly the bound with a/2", good)
print("ALL PASS" if ok else "SOME FAIL")
