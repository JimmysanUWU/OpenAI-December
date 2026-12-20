"""Round 168: Sha §§7.5.3-7.5.4 (imported by BSD 27 times as [34, Section 7.5]): poles, Harder-Narasimhan cuts,
nested optimizers, the flag-pairing bound, and clipping the degree (Defs 7.47-7.51).

Model: filtered vector spaces over F_2 with real weights (split filtrations), a closed scalar chart (as in round 159).
A subobject X has degree d(X) = sum of the weights of its induced filtration; direct sums add the filtrations.
Checks:
 1. poles (Def 7.47): p(f) >= 0; p(f^-1) - p(f) = d(B) - d(A) for invertible f; d(S) - p(f) <= d(Gamma_f|S) <= d(S);
    the cut inequality d(S) <= p(f) + d(S n ker f) + d(fS).
 2. (s - t) rank f <= p(f) when A has slopes >= s and B slopes <= t (Def 7.49 consequence); control: without the gap
    (t > s) the bound fails.
 3. optimality criterion and nesting (Def 7.49): a cut is optimal at t iff its subbundle has slopes >= t and its quotient
    slopes <= t; replacing each optimizer by its sum with all later ones (nondecreasing thresholds) gives a nested
    list of optimizers (brute force over all subspaces of F_2^4).
 4. the flag-pairing bound: for the threshold flag Y of nested optimizers on a mesh, every subspace S has
    E(S) = <1_S, Y> - d(S) >= 0, and on the cuts of Y themselves E <= mesh * length.
 5. clipping (Defs 7.50-7.51): Delta is a pseudometric (triangle inequality), b is M-Lipschitz, b(0) = P_M(A),
    b(A) = d(A) + N_M(A), max(N_M(X), P_M(A/X)) <= b(X) - d(X) <= N_M(X) + P_M(A/X); slopes in [-M, M] give b = d;
    the perturbation sandwich phi(Y) <= b_phi(X) - b(X) <= phi(Y_phi); clipping does not increase poles (A (+) B).
 6. exploratory: is the clipped degree b itself supermodular on one object? (reported, not asserted).
"""
import itertools, random
import numpy as np
random.seed(168); rng = np.random.default_rng(168)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)

def basis(vecs):
    out = []
    for v in vecs:
        for b in out: v = min(v, v ^ b)
        if v: out.append(v)
    return out
def rank(v): return len(basis(v))
def spanset(b):
    S = {0}
    for v in b: S |= {s ^ v for s in S}
    return frozenset(S)
def all_subs(n):
    seen = {}; fr = [()]
    while fr:
        b = fr.pop(); key = spanset(b)
        if key in seen: continue
        seen[key] = list(b)
        for v in range(1, 2**n):
            if v not in key: fr.append(tuple(basis(list(b) + [v])))
    return seen          # frozenset -> basis
SUBS = {n: all_subs(n) for n in range(1, 6)}
def dimS(S): return len(S).bit_length() - 1
class Filt:
    def __init__(self, n, w=None):
        self.n = n
        while True:
            P = [random.getrandbits(n) for _ in range(n)]
            if rank(P) == n: break
        self.e = P; self.w = list(w) if w is not None else list(rng.integers(-3, 4, n).astype(float))
    def F(self, t, strict=False): return [e for e, w in zip(self.e, self.w) if (w > t if strict else w >= t)]
    def deg(self, S):  # S a frozenset span
        b = basis(list(S)); tot = 0.0
        for t in sorted(set(self.w)):
            ge = len(b) + rank(self.F(t)) - rank(b + self.F(t))
            gt = len(b) + rank(self.F(t, True)) - rank(b + self.F(t, True))
            tot += t*(ge - gt)
        return tot
def dsum(A, B):
    D = Filt.__new__(Filt); D.n = A.n + B.n; D.e = A.e + [v << A.n for v in B.e]; D.w = A.w + B.w; return D
def apply(f, x, n):
    y = 0
    for i in range(n):
        if x >> i & 1: y ^= f[i]
    return y
def graph(f, S, n):  # graph of f restricted to S inside A (+) B
    return spanset([x | (apply(f, x, n) << n) for x in basis(list(S))])
def image(f, S, n): return spanset([apply(f, x, n) for x in basis(list(S))])

ok1 = True
for _ in range(300):
    a, b = random.randint(1, 3), random.randint(1, 3)
    A, B = Filt(a), Filt(b); AB = dsum(A, B)
    f = [random.getrandbits(b) for _ in range(a)]
    fullA = spanset([1 << i for i in range(a)]); fullB = spanset([1 << i for i in range(b)])
    p = A.deg(fullA) - AB.deg(graph(f, fullA, a))
    ok1 &= p >= -1e-9
    for S in random.sample(list(SUBS[a]), min(6, len(SUBS[a]))):
        dG = AB.deg(graph(f, S, a))
        ker = frozenset(x for x in S if apply(f, x, a) == 0)
        ok1 &= A.deg(S) - p - 1e-9 <= dG <= A.deg(S) + 1e-9
        ok1 &= A.deg(S) <= p + A.deg(ker) + B.deg(image(f, S, a)) + 1e-9
    if a == b and rank([apply(f, 1 << i, a) for i in range(a)]) == a:
        # inverse map g with g(f(e_i)) = e_i
        inv = {apply(f, x, a): x for x in range(2**a)}
        g = [inv[1 << i] for i in range(a)]
        BA = dsum(B, A)
        pinv = B.deg(fullB) - BA.deg(graph(g, fullB, b))
        ok1 &= abs((pinv - p) - (B.deg(fullB) - A.deg(fullA))) < 1e-9
report("poles: p >= 0, p(f^-1) - p(f) = d(B) - d(A), d(S) - p <= d(graph on S) <= d(S), cut inequality (300 maps)", ok1)

ok2 = True; ctrl = 0
for _ in range(400):
    a, b = random.randint(1, 3), random.randint(1, 3)
    s = rng.uniform(-1, 2); t = s - rng.uniform(0.1, 2)
    A = Filt(a, s + rng.uniform(0, 2, a)); B = Filt(b, t - rng.uniform(0, 2, b)); AB = dsum(A, B)
    f = [random.getrandbits(b) for _ in range(a)]
    fullA = spanset([1 << i for i in range(a)])
    p = A.deg(fullA) - AB.deg(graph(f, fullA, a)); rk = dimS(image(f, fullA, a))
    ok2 &= (s - t)*rk <= p + 1e-9
    A2 = Filt(a, t + 1 + rng.uniform(0, 1, a)); B2 = Filt(b, t + 1.5 + rng.uniform(0, 1, b)); AB2 = dsum(A2, B2)
    p2 = A2.deg(fullA) - AB2.deg(graph(f, fullA, a)); rk2 = dimS(image(f, fullA, a))
    ctrl += (max(A2.w) - min(B2.w))*rk2 > p2 + 1e-9   # 'gap' taken between the wrong extremes
report("(s - t) rank f <= p(f) across a slope gap (400 maps)", ok2)
report("control: without a gap the same bound with the extreme slopes fails (%d of 400)" % ctrl, ctrl > 0)

L4 = SUBS[4]; LIST4 = list(L4)
top4 = max(LIST4, key=len); zero = frozenset({0})
def join(X, Y): return spanset(basis(list(X) + list(Y)))
ok3 = True; ok4 = True
for _ in range(40):
    A = Filt(4, rng.normal(0, 2, 4))
    dv = {S: A.deg(S) for S in LIST4}
    ts = sorted(rng.uniform(-4, 4, 5))
    opts = []
    for t in ts:
        m = max(dv[S] - t*dimS(S) for S in LIST4)
        cands = [S for S in LIST4 if abs(dv[S] - t*dimS(S) - m) < 1e-9]
        X = random.choice(cands); opts.append(X)
        # criterion: optimal iff subbundle slopes >= t (every quotient X/Z has degree >= t length) and quotient slopes <= t
        for S in LIST4:
            opt = abs(dv[S] - t*dimS(S) - m) < 1e-9
            sub_ok = all(dv[S] - dv[Z] >= t*(dimS(S) - dimS(Z)) - 1e-9 for Z in LIST4 if Z <= S)
            quo_ok = all(dv[W] - dv[S] <= t*(dimS(W) - dimS(S)) + 1e-9 for W in LIST4 if S <= W)
            ok3 &= opt == (sub_ok and quo_ok)
    nested = []
    for i in range(len(opts)):
        X = opts[i]
        for Z in opts[i + 1:]: X = join(X, Z)
        nested.append(X)
    for i, t in enumerate(ts):
        m = max(dv[S] - t*dimS(S) for S in LIST4)
        ok3 &= abs(dv[nested[i]] - t*dimS(nested[i]) - m) < 1e-9
        if i: ok3 &= nested[i] <= nested[i - 1]
    # 4. threshold flag on a mesh: whole object at first threshold, zero at last
    mesh = 0.25; grid = np.arange(min(A.w) - mesh, max(A.w) + 2*mesh, mesh)[::-1]   # decreasing thresholds
    cuts = []
    for t in grid:
        m = max(dv[S] - t*dimS(S) for S in LIST4)
        cuts.append(max((S for S in LIST4 if abs(dv[S] - t*dimS(S) - m) < 1e-9), key=len))
    # make nested increasing as thresholds decrease
    for i in range(1, len(cuts)): cuts[i] = join(cuts[i], cuts[i - 1])
    # layers: between cuts[i-1] and cuts[i], weighted by the upper threshold grid[i-1]
    def pairing(S):
        tot = 0.0; prev = 0
        for i in range(len(cuts)):
            cur = dimS(S & cuts[i]); up = grid[i - 1] if i else grid[0] + mesh
            tot += up*(cur - prev); prev = cur
        return tot
    for S in LIST4:
        ok4 &= pairing(S) - dv[S] >= -1e-9
    for C in cuts:
        ok4 &= pairing(C) - dv[C] <= mesh*dimS(C) + 1e-9
report("HN optimality criterion and nesting by sums with later optimizers (brute force over F_2^4)", ok3)
report("flag pairing: E(S) >= 0 for every subspace, E <= mesh * length on the cuts of Y", ok4)

def Delta(X, Y): return dimS(join(X, Y)) - dimS(X & Y)
ok5 = True; sup_fail = 0; sup_cases = 0
for _ in range(30):
    A = Filt(4, rng.normal(0, 2, 4)); dv = {S: A.deg(S) for S in LIST4}; M = rng.uniform(0.3, 3)
    for _ in range(200):
        X, Y, Z = random.sample(LIST4, 3)
        ok5 &= Delta(X, Z) <= Delta(X, Y) + Delta(Y, Z)
    b = {X: max(dv[Y] - M*Delta(X, Y) for Y in LIST4) for X in LIST4}
    for X in LIST4:
        for Y in random.sample(LIST4, 10):
            ok5 &= abs(b[X] - b[Y]) <= M*Delta(X, Y) + 1e-9
    PM = lambda lo, hi: max(dv[S] - dv[lo] - M*(dimS(S) - dimS(lo)) for S in LIST4 if lo <= S <= hi)
    NM = lambda lo, hi: max(-(dv[hi] - dv[Z]) - M*(dimS(hi) - dimS(Z)) for Z in LIST4 if lo <= Z <= hi)
    ok5 &= abs(b[zero] - PM(zero, top4)) < 1e-9 and abs(b[top4] - (dv[top4] + NM(zero, top4))) < 1e-9
    for X in LIST4:
        lower = max(NM(zero, X), PM(X, top4)); upper = NM(zero, X) + PM(X, top4)
        ok5 &= lower - 1e-9 <= b[X] - dv[X] <= upper + 1e-9
    if max(abs(w) for w in A.w) <= M:
        ok5 &= all(abs(b[X] - dv[X]) < 1e-9 for X in LIST4)
    # perturbation by an S-Lipschitz phi
    Sl = rng.uniform(0.1, 1); base = random.choice(LIST4)
    phi = {X: Sl*Delta(X, base) for X in LIST4}
    bphi = {X: max(dv[Y] + phi[Y] - M*Delta(X, Y) for Y in LIST4) for X in LIST4}
    for X in LIST4:
        Ym = max(LIST4, key=lambda Y: dv[Y] - M*Delta(X, Y)); Yp = max(LIST4, key=lambda Y: dv[Y] + phi[Y] - M*Delta(X, Y))
        ok5 &= phi[Ym] - 1e-9 <= bphi[X] - b[X] <= phi[Yp] + 1e-9
    # exploratory supermodularity of b on one object
    for _ in range(200):
        X, Y = random.sample(LIST4, 2); sup_cases += 1
        sup_fail += b[join(X, Y)] + b[X & Y] < b[X] + b[Y] - 1e-9
# clipping does not increase poles
okp = True; okadd = []
for _ in range(60):
    a, bb = 2, 2
    A, B = Filt(a, rng.normal(0, 2, a)), Filt(bb, rng.normal(0, 2, bb)); AB = dsum(A, B); M = rng.uniform(0.3, 2)
    f = [random.getrandbits(bb) for _ in range(a)]
    LA = list(SUBS[a]); LAB = list(SUBS[a + bb])
    fullA = spanset([1 << i for i in range(a)])
    dA = {S: A.deg(S) for S in LA}; dAB = {S: AB.deg(S) for S in LAB}
    def bclip(dvals, Ls, X): return max(dvals[Y] - M*Delta(X, Y) for Y in Ls)
    zA = frozenset({0})
    G = graph(f, fullA, a)
    dclipG = bclip(dAB, LAB, G) - bclip(dAB, LAB, frozenset({0}))
    # the source A inside A (+) B as A (+) 0 has the same clipped degree as A (separation/additivity)
    A0 = spanset([1 << i for i in range(a)])
    dclipA0 = bclip(dAB, LAB, A0) - bclip(dAB, LAB, frozenset({0}))
    p_old = dA[fullA] - dAB[G]; p_new = dclipA0 - dclipG
    okp &= p_new <= p_old + 1e-9
    # additivity of the clipped degree on direct sums: d'(X (+) Y) = d'_A(X) + d'_B(Y)
    LB = list(SUBS[bb]); dB = {S: B.deg(S) for S in LB}
    for _ in range(10):
        X = random.choice(LA); Y = random.choice(LB)
        XY = spanset(basis(list(X) + [v << a for v in Y]))
        lhs = bclip(dAB, LAB, XY) - bclip(dAB, LAB, frozenset({0}))
        rhs = (bclip(dA, LA, X) - bclip(dA, LA, zA)) + (bclip(dB, LB, Y) - bclip(dB, LB, frozenset({0})))
        okadd.append(abs(lhs - rhs) < 1e-9)
report("clipping: Delta pseudometric, b M-Lipschitz, b(0) = P_M, b(A) = d + N_M, tail sandwich, slopes in [-M,M] fixed, perturbation sandwich", ok5)
report("clipping does not increase poles (60 maps, computed in A (+) B)", okp)
report("clipped degree is additive on direct sums: d'(X (+) Y) = d'(X) + d'(Y) (%d cases)" % len(okadd), all(okadd))
print("INFO exploratory: b supermodular on one object failed in %d of %d random pairs" % (sup_fail, sup_cases))
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
