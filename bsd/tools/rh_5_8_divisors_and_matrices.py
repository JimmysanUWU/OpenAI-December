#!/usr/bin/env python3
"""Round 242: RH paper §5.5 ((5.13), cells of tensor flags) and §5.8 (divisors at scale K, admissible matrices,
Prop 5.53's degree-zero step) with actual arithmetic in Z[sqrt2].

 1. Z[sqrt2] arithmetic: valuations at every prime (split p = +-1 mod 8 via a generator of norm +-p, inert p,
    ramified sqrt2); the product formula sum_v n_v log|a|_v = 0 (n_v = local degree / 2) for random elements.
 2. Admissible matrices: m(A)_v = max log|A_ab|_v has deg m(A) >= 0 and its positive part bounds the negative part in
    weighted norm; budgets: m(AB) <= m(A) + m(B) + [inf] log(n), m(A+B) <= max(m(A), m(B)) + [inf] log 2 (the
    archimedean corrections vanish after division by K).
 3. Prop 5.53, degree-zero divisors: for random targets (integer exponents at split primes, real archimedean values,
    degree zero) the element z = prod pi^e * eps^k hits the finite part exactly and the archimedean part up to an error
    <= log(eps)/2 (eps = 1 + sqrt2, Dirichlet), so the normalized error is O(1/K).  Also m(Q_h) = h[inf] - h[q] up to
    (log q)/K with Q_h = q^{ceil(hK/log q)}.
 4. (5.13) and Def 5.15's cells, in the F_2 model of round 240: for X <= V, Y <= W, the tensor flag meets X (x) Y in the
    tensor of the induced flags (dimensions by cells), so <X (x) Y, F (x) G> = |Y| <X, F> + |X| <Y, G> - (lower bound
    conventions), i.e. the degree of a rectangle obeys (5.1); in particular d(X (x) W) = |W| d(X) + |X| d(W).
"""
import itertools, math, sys
import numpy as np
import sympy as sp

rng = np.random.default_rng(242)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

S2 = math.sqrt(2); EPS = 1 + S2
# elements x + y sqrt2 as integer pairs
def mul(a, b): return (a[0] * b[0] + 2 * a[1] * b[1], a[0] * b[1] + a[1] * b[0])
def conj(a): return (a[0], -a[1])
def norm(a): return a[0] * a[0] - 2 * a[1] * a[1]
def emb(a): return (a[0] + a[1] * S2, a[0] - a[1] * S2)
_gen = {}
def generator(p):
    """pi with N(pi) = +-p for p = 2 or p = +-1 mod 8: gcd(p, s + sqrt2) with s^2 = 2 mod p (Z[sqrt2] is Euclidean)"""
    if p in _gen: return _gen[p]
    if p == 2: return (0, 1)
    s_ = int(sp.sqrt_mod(2, p))
    a, b = (p, 0), (s_, 1)
    def rnd_div(x, y):
        n = norm(y); c = mul(x, conj(y))
        q = (round(c[0] / n), round(c[1] / n)) if abs(n) < 10 ** 15 else (int(sp.Rational(c[0], n).round()), int(sp.Rational(c[1], n).round()))
        r = tuple(xx - yy for xx, yy in zip(x, mul(q, y)))
        return r
    while b != (0, 0):
        a, b = b, rnd_div(a, b)
    assert abs(norm(a)) == p, (p, a)
    _gen[p] = a
    return a
def divides(a, pi):
    n = norm(pi); c = mul(a, conj(pi))
    return c[0] % n == 0 and c[1] % n == 0
def divide(a, pi):
    n = norm(pi); c = mul(a, conj(pi)); return (c[0] // n, c[1] // n)
def val(a, pi):
    v = 0
    while a != (0, 0) and divides(a, pi): a = divide(a, pi); v += 1
    return v
def places_of(p):
    """list of (pi, weight n_v, log|pi|_v-unit) for the primes above p: |pi|_v = p^{-1/f}... we return (kind, data)"""
    if p == 2: return [("ram", (0, 1))]
    if p % 8 in (1, 7):
        pi = generator(p); return [("split", pi), ("split", conj(pi))]
    return [("inert", p)]
def log_abs_v(a, place, p):
    kind, data = place
    if kind == "ram": return -val(a, data) * math.log(2) / 2       # |sqrt2|_v = 2^{-1/2}... normalized |p|_v = 1/p
    if kind == "split": return -val(a, data) * math.log(p)          # local degree 1
    v = min(sp.multiplicity(p, a[0]) if a[0] else 10 ** 9, sp.multiplicity(p, a[1]) if a[1] else 10 ** 9)
    return -v * math.log(p)                                         # inert, |p|_v = 1/p
def weight(place): return 1.0 if place[0] == "ram" else (0.5 if place[0] == "split" else 1.0)
# normalization: n_v = [F_v : Q_p]/[F : Q]: split 1/2, inert 1, ramified 1; |.|_v extends |.|_p
def log_abs_ram(a): return -val(a, (0, 1)) * math.log(2) / 2

ok1 = True
for _ in range(300):
    a = (int(rng.integers(-10 ** 5, 10 ** 5)), int(rng.integers(-10 ** 5, 10 ** 5)))
    if a == (0, 0): continue
    N = abs(norm(a)); tot = 0.0
    for p in sp.factorint(N) if N > 1 else []:
        for pl in places_of(p):
            tot += weight(pl) * log_abs_v(a, pl, p)
    e1, e2 = emb(a)
    tot += 0.5 * math.log(abs(e1)) + 0.5 * math.log(abs(e2))
    ok1 &= abs(tot) < 1e-9
check("1 product formula sum_v n_v log|a|_v = 0 in Z[sqrt2] (300 random elements, all places)", ok1)

# 2. admissible matrices
def mdiv(Aentries, primes):
    """divisor m(A): dict place -> max log|A_ab|_v over finite places above primes, plus the two real places"""
    m = {}
    for p in primes:
        for k, pl in enumerate(places_of(p)):
            m[(p, k)] = max(log_abs_v(a, pl, p) for a in Aentries if a != (0, 0))
    m[("inf", 0)] = max(math.log(abs(emb(a)[0])) for a in Aentries if a != (0, 0))
    m[("inf", 1)] = max(math.log(abs(emb(a)[1])) for a in Aentries if a != (0, 0))
    return m
def wts(primes):
    w = {}
    for p in primes:
        for k, pl in enumerate(places_of(p)): w[(p, k)] = weight(pl)
    w[("inf", 0)] = w[("inf", 1)] = 0.5
    return w
def rand_mat(n, big=10 ** 4):
    return [[(int(rng.integers(-big, big)), int(rng.integers(-big, big))) for _ in range(n)] for _ in range(n)]
def matmul(A, B):
    n = len(A)
    return [[tuple(map(sum, zip(*[mul(A[i][k], B[k][j]) for k in range(n)]))) for j in range(n)] for i in range(n)]
ok2 = True
for _ in range(40):
    n = int(rng.integers(1, 4))
    A, B = rand_mat(n), rand_mat(n)
    ents = lambda M: [e for row in M for e in row]
    primes = sorted({p for M in (A, B, matmul(A, B)) for e in ents(M) if e != (0, 0) for p in sp.factorint(abs(norm(e)) or 1)})
    W = wts(primes)
    mA, mB, mAB = mdiv(ents(A), primes), mdiv(ents(B), primes), mdiv(ents(matmul(A, B)), primes)
    deg = sum(W[k] * mA[k] for k in mA); pos = sum(W[k] * max(mA[k], 0) for k in mA); neg = sum(W[k] * max(-mA[k], 0) for k in mA)
    ok2 &= deg >= -1e-9 and neg <= pos + 1e-9
    for k in mAB:
        corr = math.log(n) if k[0] == "inf" else 0.0
        ok2 &= mAB[k] <= mA[k] + mB[k] + corr + 1e-9
    S = [[tuple(x + y for x, y in zip(A[i][j], B[i][j])) for j in range(n)] for i in range(n)]
    if all(e != (0, 0) for e in ents(S)):
        primesS = sorted(set(primes) | {p for e in ents(S) for p in sp.factorint(abs(norm(e)) or 1)})
        mA2, mB2, mS = mdiv(ents(A), primesS), mdiv(ents(B), primesS), mdiv(ents(S), primesS)
        for k in mS:
            corr = math.log(2) if k[0] == "inf" else 0.0
            ok2 &= mS[k] <= max(mA2[k], mB2[k]) + corr + 1e-9
check("2 deg m(A) >= 0, positive part bounds negative part; m(AB) <= m(A)+m(B)+[inf]log n; m(A+B) <= max + [inf]log 2", ok2)

# 3. degree-zero divisors are divisors of scalars (finite part exact, archimedean up to log(eps)/2)
split_primes = [p for p in range(3, 200) if sp.isprime(p) and p % 8 in (1, 7)]
ok3 = True; worst = 0
for _ in range(500):
    ps = list(rng.choice(split_primes, size=3, replace=False))
    exps = {}
    z = (1, 0)
    for p in ps:
        for k, pl in enumerate(places_of(int(p))):
            e = int(rng.integers(-3, 4)); exps[(int(p), k)] = e
            pi = pl[1]
            if e >= 0:
                for _ in range(e): z = mul(z, pi)
    # negative exponents: work with z = numerator, record the needed archimedean targets on z / denominator
    den = (1, 0)
    for (p, k), e in exps.items():
        if e < 0:
            for _ in range(-e): den = mul(den, places_of(p)[k][1])
    fin_deg = sum(0.5 * (-e * math.log(p)) for (p, k), e in exps.items())  # sum n_v log|z|_v
    # archimedean targets t1, t2 with 0.5 t1 + 0.5 t2 = -fin_deg (degree zero), otherwise random
    t1 = float(rng.uniform(-20, 20)); t2 = -2 * fin_deg - t1
    # log|sigma_j(z/den)|
    def arch(numr, dnm): return [math.log(abs(emb(numr)[j])) - math.log(abs(emb(dnm)[j])) for j in range(2)]
    cur = arch(z, den)
    # multiply by eps^k: adds k log eps to the first embedding and subtracts from the second
    k = round(((t1 - cur[0]) - (t2 - cur[1])) / (2 * math.log(EPS)))
    final = [cur[0] + k * math.log(EPS), cur[1] - k * math.log(EPS)]
    err = max(abs(final[0] - t1), abs(final[1] - t2))
    worst = max(worst, err)
    ok3 &= err <= math.log(EPS) / 2 + 1e-9
    # the finite valuations are exactly the prescribed ones
    for (p, kk), e in exps.items():
        pi = places_of(p)[kk][1]
        ok3 &= val(z, pi) - val(den, pi) == e
check("3 degree-zero divisor = divisor of z = prod pi^e eps^k: finite part exact, archimedean error <= log(eps)/2", ok3,
      f"max error {worst:.3f} <= {math.log(EPS)/2:.3f}")
ok3b = True
for q in (2, 3, 5, 7):
    for K in (10, 100, 1000):
        for h in (0.1, 1.0, 3.7):
            e = math.ceil(h * K / math.log(q))
            m_inf = e * math.log(q) / K; m_q = -e * math.log(q) / K
            ok3b &= 0 <= m_inf - h <= math.log(q) / K + 1e-12 and 0 <= -m_q - h <= math.log(q) / K + 1e-12
check("3 m(Q_h) = h[inf] - h[q] up to (log q)/K for Q_h = q^{ceil(hK/log q)}", ok3b)

# 4. (5.13) and tensor-flag cells in the F_2 model
def span(vecs):
    S = {0}
    for v in vecs: S |= {s ^ v for s in S}
    return frozenset(S)
def subs_of(n):
    out = set()
    for k in range(n + 1):
        for c in itertools.combinations(range(1, 2 ** n), k): out.add(span(c))
    return sorted(out, key=len)
dimf = lambda S: int(round(math.log2(len(S))))
def tens(Svec, Tvec, nW):
    out = []
    for a in Svec:
        for b in Tvec:
            v = 0
            for i in range(8):
                for j in range(nW):
                    if (a >> i) & 1 and (b >> j) & 1: v |= 1 << (nW * i + j)
            out.append(v)
    return out
def pairing(X, flag, l, u):
    tot = l * dimf(X)
    pts = sorted(set([l, u] + [s for _, s in flag if l < s < u]))
    for a, b in zip(pts[:-1], pts[1:]):
        mid = (a + b) / 2; mem = [F for F, s in flag if s >= mid]
        Fs = mem[-1] if mem else frozenset({0})
        tot += (b - a) * dimf(X & Fs)
    return tot
ok4 = True
nV, nW = 2, 3
subsV, subsW = subs_of(nV), subs_of(nW)
for _ in range(12):
    # flags: chains with decreasing scores
    def rflag(subs, n):
        chain = []; cur = frozenset({0})
        while dimf(cur) < n:
            nxt = [S for S in subs if cur < S and dimf(S) == dimf(cur) + 1]; cur = nxt[int(rng.integers(len(nxt)))]; chain.append(cur)
        sc = sorted(rng.uniform(-2, 2, size=len(chain)), reverse=True)
        return list(zip(chain, sc))
    F, G = rflag(subsV, nV), rflag(subsW, nW)
    def grades(fl):
        out = []; prev = frozenset({0})
        for Fl, s in fl: out.append((Fl, s)); prev = Fl
        return out
    sums = sorted({s + t for _, s in F for _, t in G}, reverse=True)
    T = []
    for r in sums:
        gens = []
        for Fl, s in F:
            for Gl, t in G:
                if s + t >= r - 1e-12: gens += tens(list(Fl), list(Gl), nW)
        T.append((span(gens), r))
    l, u = -10, 10
    for X in subsV:
        for Y in subsW:
            if not X or not Y: continue
            XY = span(tens(list(X), list(Y), nW))
            lhs = pairing(XY, T, 2 * l, 2 * u)
            rhs = dimf(Y) * pairing(X, F, l, u) + dimf(X) * pairing(Y, G, l, u)
            ok4 &= abs(lhs - rhs) < 1e-9
check("4 rectangles obey (5.1)/(5.13): <X (x) Y, F (x) G> = |Y|<X,F> + |X|<Y,G> (cells of the tensor flag agree), F_2^2 (x) F_2^3", ok4)

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
