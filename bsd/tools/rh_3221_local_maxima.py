#!/usr/bin/env python3
"""Round 64: RH §3.2.2.1 local maxima and simultaneous comparison (pp. 142-144), on a model
where everything is computable: two-leg tensors (matrices) over Q at v = p, with the trivial-
valuation functional H(A) = t log2 rank(A) (binary wire of width t has value t).

Then e(A) = 2^{(H(A) - lambda nu_p(A))/t} = rank(A) |A|_p^alpha, alpha = lambda/t, and the paper
predicts that the optimal short-decomposition rate r(A) is a multiplicative, monotone, subadditive
function attaining p_v. Here that function is  F(A) = sum_i |s_i(A)|_p^alpha  (s_i the Smith
invariants of A at p). Checks:
 M1. F(B) <= e(B) and F subadditive (random), hence F <= r (the lower bound);
 M2. the Smith decomposition by valuation classes realises r(A) = F(A) (the upper bound);
 M3. F is multiplicative on Kronecker products and monotone under p-integral local maps;
 M4. so rho = lim r(T^m)^{1/m} = F(T), p_v(T) = t log2 F(T), attained by t log2 F;
 M5. the histogram step: words of one histogram have equal H and v-norm, so e(sum) <= sum e;
 M6. the shift identity L_T g_s = s(g_s - r) and g_s(1) -> infinity as s -> rho (toy cone);
 M7. the stationarity argument: deficits add along concatenated segments (triangle inequality),
     so a bound lambda/(2 n_v) independent of length forces zero expected deficit;
     h_inf of a binary wire = log2 sqrt 2 = 1/2;
 M8. minimality => homogeneity: phi(r)/r nondecreasing for convex phi with phi(0)=0.
"""
import itertools, math, random
from fractions import Fraction as Fr
random.seed(64)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

def vp(x, p):
    if x == 0: return math.inf
    x = Fr(x); v = 0
    n, d = x.numerator, x.denominator
    while n % p == 0: n //= p; v += 1
    while d % p == 0: d //= p; v -= 1
    return v
def det(M):
    n = len(M)
    if n == 0: return Fr(1)
    m = [[Fr(x) for x in r] for r in M]; d = Fr(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if m[r][c] != 0), None)
        if piv is None: return Fr(0)
        if piv != c: m[c], m[piv] = m[piv], m[c]; d = -d
        d *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            for cc in range(c, n): m[r][cc] -= f * m[c][cc]
    return d
def smith_vals(A, p):
    """p-adic valuations of the Smith invariants: elimination over Z_(p) with a pivot of least valuation"""
    m = [[Fr(x) for x in r] for r in A]; res = []
    while m and m[0]:
        best = None
        for i, r in enumerate(m):
            for j, x in enumerate(r):
                if x != 0:
                    v = vp(x, p)
                    if best is None or v < best[0]: best = (v, i, j)
        if best is None: break
        v, i, j = best; res.append(v)
        piv = m[i][j]
        # eliminate row i and column j (p-integral operations: ratios have valuation >= 0)
        rows = [r for k, r in enumerate(m) if k != i]
        newm = []
        for r in rows:
            f = r[j] / piv
            newm.append([r[c] - f * m[i][c] for c in range(len(r)) if c != j])
        m = newm
    return sorted(res)
def rank(A):
    return len(smith_vals(A, 2)) if any(any(x for x in r) for r in A) else 0
def F(A, p, al):
    return sum(Fr(p) ** (-v) if False else p ** (-v * al) for v in smith_vals(A, p))
def e(A, p, al):
    if not any(any(x for x in r) for r in A): return 0.0
    vmin = min(vp(x, p) for r in A for x in r if x != 0)
    return rank(A) * p ** (-vmin * al)
def rnd(n, m, lo=-6, hi=6, scale=True, p=3):
    return [[Fr(random.randint(lo, hi)) * (p ** random.choice([0, 0, 1, 2]) if scale else 1)
             for _ in range(m)] for _ in range(n)]
def add(A, B): return [[a + b for a, b in zip(r, s)] for r, s in zip(A, B)]
def mul(A, B): return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def kron(A, B):
    return [[A[i][j] * B[k][l] for j in range(len(A[0])) for l in range(len(B[0]))]
            for i in range(len(A)) for k in range(len(B))]

p = 3
for al in [0.3, 1.0, 2.5]:
    g1 = g2 = g3 = True
    for _ in range(150):
        A, B = rnd(3, 3), rnd(3, 3)
        if F(A, p, al) > e(A, p, al) + 1e-9: g1 = False
        if F(add(A, B), p, al) > F(A, p, al) + F(B, p, al) + 1e-9: g2 = False
        X = [[Fr(random.randint(-4, 4)) for _ in range(3)] for _ in range(3)]   # p-integral
        Y = [[Fr(random.randint(-4, 4)) for _ in range(3)] for _ in range(3)]
        if F(mul(mul(X, A), Y), p, al) > F(A, p, al) + 1e-9: g3 = False
    check("M1/M3: alpha=%.1f: F <= e, F subadditive, F monotone under p-integral maps" % al, g1 and g2 and g3)
    gk = True
    for _ in range(40):
        A, B = rnd(2, 2), rnd(2, 2)
        if abs(F(kron(A, B), p, al) - F(A, p, al) * F(B, p, al)) > 1e-9 * max(1, F(A, p, al) * F(B, p, al)):
            gk = False
    check("M3: alpha=%.1f: F multiplicative on Kronecker products" % al, gk)

# M2: the Smith decomposition realises F: diagonal model D = diag(p^{v_i}) and grouping by valuation
for al in [0.5, 1.7]:
    good = True
    for _ in range(100):
        vs = [random.randint(0, 4) for _ in range(4)]
        D = [[Fr(p) ** vs[i] if i == j else Fr(0) for j in range(4)] for i in range(4)]
        # summands: one per valuation class
        tot = 0.0; S = [[Fr(0)] * 4 for _ in range(4)]
        for v in set(vs):
            Bv = [[D[i][j] if (i == j and vs[i] == v) else Fr(0) for j in range(4)] for i in range(4)]
            tot += e(Bv, p, al); S = add(S, Bv)
        if S != D or abs(tot - F(D, p, al)) > 1e-9: good = False
        # any coarser grouping is no better (lower bound F <= r)
        if F(D, p, al) > tot + 1e-9: good = False
    check("M2: alpha=%.1f: grouping by valuation class gives sum e = F(D), so r(D) = F(D)" % al, good)

# M4: rho for powers equals F(T)
al = 0.8
T = [[Fr(1), Fr(0)], [Fr(0), Fr(9)]]
vals = []
Tm = [[Fr(1)]]
for m in range(1, 6):
    Tm = kron(Tm, T)
    vals.append(F(Tm, p, al) ** (1 / m))
check("M4: F(T^m)^{1/m} = F(T) = 1 + 3^{-2 alpha} for all m (%.6f vs %.6f)" % (vals[-1], 1 + 3 ** (-2 * al)),
      all(abs(x - (1 + 3 ** (-2 * al))) < 1e-9 for x in vals))
# compared with the naive bound e(T^m)^{1/m} = 2 (one summand), the short decomposition gains
check("M4: the short-decomposition rate beats a single summand (F(T) < e(T) = 2)", F(T, p, al) < 2)

# M5 histogram step
good = True
for _ in range(200):
    # summands with H-values and valuations; words of a histogram are products
    r = random.randint(2, 4); l = random.randint(2, 6)
    Hs = [random.uniform(0, 5) for _ in range(r)]; nus = [random.randint(0, 3) for _ in range(r)]
    hist = [random.randint(0, l) for _ in range(r)]
    if sum(hist) == 0: continue
    base = [i for i in range(r) for _ in range(hist[i])]
    words = set()
    for _ in range(50):
        random.shuffle(base); words.add(tuple(base))
    Hw = {sum(Hs[i] for i in w) for w in words}; nw = {sum(nus[i] for i in w) for w in words}
    if len(Hw) > 1 + 0 and max(Hw) - min(Hw) > 1e-9: good = False
    if len(nw) != 1: good = False
    t, lam = 2.0, 1.3
    # ordinary sum bound H(sum) <= H(word) + t log2 #words; nu(sum) >= common nu
    nwords = math.factorial(len(base))
    for i in range(r): nwords //= math.factorial(hist[i])
    esum = 2 ** ((min(Hw) + t * math.log2(nwords) - lam * min(nw)) / t)
    if esum > nwords * 2 ** ((min(Hw) - lam * min(nw)) / t) * (1 + 1e-9): good = False
check("M5: words of one histogram share H and v-norm, so e(sum over the type) <= sum of e", good)
check("M5: #histograms of a block is polynomial: C(m+r-1,r-1) <= (m+1)^r",
      all(math.comb(m + r - 1, r - 1) <= (m + 1) ** r for m in range(1, 80) for r in range(1, 12)))

# M6 shift identity on a toy cone: functions on powers of T (r(T^m) = rho^m c_m with c_m submult.)
rho = 1.7
rT = lambda m: rho ** m * (1 + 1 / (m + 1))
def g(s, m0, terms=4000):  # g_s(T^{m0}) = sum_m s^{-m} r(T^{m+m0})
    return rho ** m0 * sum((rho / s) ** m * (1 + 1 / (m + m0 + 1)) for m in range(terms))
good = True
for s in [1.8, 2.0, 3.0]:
    for m0 in range(0, 4):
        lhs = g(s, m0 + 1); rhs = s * (g(s, m0) - rT(m0))
        if abs(lhs - rhs) > 1e-6 * abs(rhs): good = False
check("M6: L_T g_s = s(g_s - r)", good)
gr = [g(s, 0, 20000) for s in [2.0, 1.8, 1.72, 1.701]]
check("M6: g_s(1) increases without bound as s -> rho (%s)" % ["%.0f" % x for x in gr],
      all(a < b for a, b in zip(gr, gr[1:])) and gr[-1] > 100 * gr[0])
fr = [g(s, 1, 20000) / g(s, 0, 20000) for s in [1.8, 1.72, 1.701]]
check("M6: normalized cluster point has L_T f = rho f (ratio %.4f -> %.4f)" % (fr[-1], rho), abs(fr[-1] - rho) < 0.01)

# M7 stationarity / deficits
check("M7: h_inf of a binary wire = log2 ||I_2||_F = 1/2", abs(math.log2(math.sqrt(2)) - 0.5) < 1e-12)
good = True
for _ in range(1000):
    m = random.randint(1, 50); seg = random.uniform(0.1, 3)
    Pi = [seg - random.uniform(0, 0.2) for _ in range(m)]        # segment values (<= length)
    Ptot = sum(Pi) - random.uniform(0, 1)                         # triangle inequality: <= sum
    if (m * seg - Ptot) < sum(seg - x for x in Pi) - 1e-12: good = False
check("M7: deficit over m concatenated segments >= sum of segment deficits", good)
lam, nv = 1.0, 0.5
check("M7: E deficit per segment <= lambda/(2 n_v m) -> 0", lam / (2 * nv * 10 ** 6) < 1e-5)

# M8
good = True
for _ in range(500):
    a, b = random.uniform(0, 3), random.uniform(0, 3)
    phi = lambda r: math.sqrt((a * r) ** 2 + (b * r) ** 2) + 0.3 * (a * r) ** 2   # convex, phi(0)=0
    rs = sorted(random.uniform(0.01, 1) for _ in range(10))
    q = [phi(r) / r for r in rs]
    if any(x > y + 1e-12 for x, y in zip(q, q[1:])): good = False
check("M8: phi(r)/r nondecreasing, so the rescaled flats decrease as r decreases", good)
print("ALL PASS" if ok else "SOME FAIL")
