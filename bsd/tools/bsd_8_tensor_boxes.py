"""Round 159: BSD §8.4 (Def 8.33 boxes and convolution, (8.11), Lemma 8.36 tensor products and relaxation) in
the closed scalar chart of filtered vector spaces over F_2 (split filtrations with real weights).

A subspace X of a filtered space has degree d(X) = sum_t t dim gr_t(X) for the induced filtration.
Checks:
 1. boxes: for P < Q in A and R < S in B the box [P(x)S + Q(x)R, Q(x)S] has rank |Q/P||S/R|, slope law equal to the
    convolution of the laws of Q/P and S/R, and degree |S/R| d(Q/P) + |Q/P| d(S/R)  ((8.11) for intervals).
 2. Lemma 8.36(1): for regular chains in A and B and a linear extension of the product order of cells, the
    successive intervals of the product filtration have the degrees of the corresponding boxes.
 3. Lemma 8.36(2): strict slope prefixes of A (x) B are the sums of F_s A (x) F_u B over s + u > t, by brute force
    over all 67 subspaces of A (x) B = F_2^4 (least maximizer of d(X) - t dim X).
 4. pole formula: p(f (x) id_C) = |C| p(f) for maps f : A -> B (p = d(A) - d(graph)).
 5. hinge bounds used for recovery: d(S) <= H(A,-T) + T|S| and d(S) - d(A) <= N(A,T) + T(|A| - |S|), with
    H(A,-T) = int (lambda - T)_+ and N(A,T) = int (-lambda - T)_+; and int_{|lambda|>2T} |lambda| <= 2 (sum of the two
    hinge integrals at T); and |sum t_i| 1{|sum t_i| > T} <= n sum |t_i| 1{|t_i| > T/n}.
Control for 1: filtrations over a field always split, so the control uses a wrong tensor filtration (max
 instead of sum of weights), which breaks (8.11).
"""
import itertools, random
import numpy as np
random.seed(159); rng = np.random.default_rng(159)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)

# GF(2) linear algebra on int bit vectors
def basis(vecs):
    out = []
    for v in vecs:
        for b in out:
            v = min(v, v ^ b)
        if v: out.append(v)
    return out
def rank(vecs): return len(basis(vecs))
def inter_dim(U, W): return rank(U) + rank(W) - rank(U + W)
def tvec(a, b, k):  # a in F_2^m, b in F_2^k, index i*k + j
    v = 0; i = 0; m = a.bit_length()
    for i in range(max(m, 1)):
        if a >> i & 1: v |= b << (i*k)
    return v
def tensor(U, W, k): return [tvec(u, w, k) for u in U for w in W]

class Filtered:
    def __init__(self, n, weights=None):
        self.n = n
        while True:
            P = [random.getrandbits(n) for _ in range(n)]
            if rank(P) == n: break
        self.e = P                                         # adapted basis
        self.w = list(weights) if weights is not None else list(rng.integers(-3, 4, n).astype(float))
    def F(self, t, strict=False):                          # F_{>= t} or F_{> t}
        return [e for e, w in zip(self.e, self.w) if (w > t if strict else w >= t)]
    def levels(self): return sorted(set(self.w))
    def deg(self, X):
        return sum(t*(inter_dim(X, self.F(t)) - inter_dim(X, self.F(t, True))) for t in self.levels())
def tensor_filtered(A, B, comb=lambda s, u: s + u):
    T = Filtered.__new__(Filtered); T.n = A.n*B.n
    T.e = [tvec(a, b, B.n) for a in A.e for b in B.e]; T.w = [comb(s, u) for s in A.w for u in B.w]
    return T
def interval_law(Fl, P, Q):
    """slope law of Q/P with the induced filtration: dict weight -> multiplicity"""
    law = {}
    for t in Fl.levels():
        ge = rank(P + basis_inter(Q, Fl.F(t))) - rank(P)
        gt = rank(P + basis_inter(Q, Fl.F(t, True))) - rank(P)
        if ge - gt: law[t] = ge - gt
    return law
def basis_inter(U, W):
    """basis of the intersection U n W (Zassenhaus-free: brute force for small dims)"""
    span = {0}
    for u in basis(U): span |= {s ^ u for s in span}
    Wb = basis(W)
    return basis([s for s in span if rank(Wb + [s]) == len(Wb)])
def rand_sub(n, lo=0):
    k = random.randint(lo, n); return basis([random.getrandbits(n) for _ in range(k)])
def rand_pair(n):
    Q = rand_sub(n, 1); P = basis([x for x in (random.getrandbits(n) for _ in range(5)) if rank(Q + [x]) == rank(Q)][:random.randint(0, len(Q))])
    return P, Q
def conv(l1, l2):
    out = {}
    for a, m in l1.items():
        for b, k in l2.items(): out[a + b] = out.get(a + b, 0) + m*k
    return out

ok1 = True; ctrl = 0; cases = 0
for _ in range(300):
    m, k = random.randint(1, 3), random.randint(1, 3)
    A, B = Filtered(m), Filtered(k); T = tensor_filtered(A, B)
    P, Q = rand_pair(m); R, S = rand_pair(k)
    lower = basis(tensor(P, S, k) + tensor(Q, R, k)); upper = basis(tensor(Q, S, k))
    rkb = rank(upper) - rank(lower)
    ok1 &= rkb == (len(Q) - len(P))*(len(S) - len(R))
    lawA, lawB, lawT = interval_law(A, P, Q), interval_law(B, R, S), interval_law(T, lower, upper)
    ok1 &= lawT == conv(lawA, lawB)
    dA = A.deg(Q) - A.deg(P); dB = B.deg(S) - B.deg(R); dT = T.deg(upper) - T.deg(lower)
    ok1 &= abs(dT - ((len(S) - len(R))*dA + (len(Q) - len(P))*dB)) < 1e-9
    Tm = tensor_filtered(A, B, comb=max)
    dTm = Tm.deg(upper) - Tm.deg(lower)
    ctrl += abs(dTm - ((len(S) - len(R))*dA + (len(Q) - len(P))*dB)) > 1e-9
    cases += 1
report("boxes: rank, slope law = convolution, degree (8.11) on intervals (%d boxes)" % cases, ok1)
report("control: the max-of-weights tensor filtration breaks (8.11) (%d of %d)" % (ctrl, cases), ctrl > 0)

ok2 = True
for _ in range(150):
    m, k = random.randint(1, 3), random.randint(1, 3)
    A, B = Filtered(m), Filtered(k); T = tensor_filtered(A, B)
    def rand_chain(n):
        vs = [random.getrandbits(n) for _ in range(n + 3)]
        ch = [[]]
        for v in vs:
            nb = basis(ch[-1] + [v])
            if len(nb) > len(ch[-1]) and random.random() < 0.7: ch.append(nb)
        full = basis(ch[-1] + [1 << i for i in range(n)])
        if len(full) > len(ch[-1]): ch.append(full)
        return ch
    ca, cb = rand_chain(m), rand_chain(k)
    cells = [(i, j) for i in range(1, len(ca)) for j in range(1, len(cb))]
    # random linear extension of the product order
    order = []; rem = set(cells)
    while rem:
        mins = [c for c in rem if not any((d[0] <= c[0] and d[1] <= c[1] and d != c) for d in rem)]
        c = random.choice(mins); order.append(c); rem.remove(c)
    prefix = []
    for (i, j) in order:
        new = basis(prefix + tensor(ca[i], cb[j], k))
        dcell = T.deg(new) - T.deg(prefix)
        dA = A.deg(ca[i]) - A.deg(ca[i-1]); dB = B.deg(cb[j]) - B.deg(cb[j-1])
        ra, rb = len(ca[i]) - len(ca[i-1]), len(cb[j]) - len(cb[j-1])
        ok2 &= len(new) - len(prefix) == ra*rb and abs(dcell - (rb*dA + ra*dB)) < 1e-9
        prefix = new
report("Lemma 8.36(1): product-filtration intervals carry the box degrees, any linear extension (150 pairs of chains)", ok2)

# 3. strict prefixes of A (x) B with A, B of rank 2, brute force over all subspaces of F_2^4
def all_subs(n):
    seen = set(); out = []; fr = [()]
    while fr:
        b = fr.pop()
        key = frozenset(spanset(b))
        if key in seen: continue
        seen.add(key); out.append(list(b))
        for v in range(1, 2**n):
            if v not in key: fr.append(tuple(basis(list(b) + [v])))
    return out
def spanset(b):
    S = {0}
    for v in b: S |= {s ^ v for s in S}
    return S
L4 = all_subs(4); assert len(L4) == 67
ok3 = True
for _ in range(60):
    A, B = Filtered(2, rng.normal(0, 2, 2)), Filtered(2, rng.normal(0, 2, 2)); T = tensor_filtered(A, B)
    dv = [(X, T.deg(X)) for X in L4]
    for t in rng.normal(0, 3, 6):
        mx = max(d - t*len(X) for X, d in dv)
        least = min((X for X, d in dv if abs(d - t*len(X) - mx) < 1e-9), key=len)
        pref = basis([tvec(a, b, 2) for a, s in zip(A.e, A.w) for b, u in zip(B.e, B.w) if s + u > t])
        ok3 &= spanset(least) == spanset(pref)
report("Lemma 8.36(2): strict prefixes of A (x) B = sums of F_s (x) F_u with s + u > t (brute force, 360 thresholds)", ok3)

# 4. pole of f (x) id_C
ok4 = True
for _ in range(150):
    a, b, c = random.randint(1, 2), random.randint(1, 2), random.randint(1, 2)
    A, B, C = Filtered(a), Filtered(b), Filtered(c)
    f = [random.getrandbits(b) for _ in range(a)]              # image of the i-th standard vector of F_2^a
    def apply(f, x):
        y = 0
        for i in range(a):
            if x >> i & 1: y ^= f[i]
        return y
    # direct sum A (+) B: bits of B shifted by a
    def dsum(F1, F2, n1):
        D = Filtered.__new__(Filtered); D.n = F1.n + F2.n
        D.e = F1.e + [v << n1 for v in F2.e]; D.w = F1.w + F2.w; return D
    AB = dsum(A, B, a)
    graph = [(1 << i) | (f[i] << a) for i in range(a)]
    p = A.deg([1 << i for i in range(a)]) - AB.deg(graph)
    AC, BC = tensor_filtered(A, C), tensor_filtered(B, C)
    ABC = dsum(AC, BC, a*c)
    graphC = []
    for i in range(a):
        for j in range(c):
            ej = 1 << j
            graphC.append(tvec(1 << i, ej, c) | (tvec(f[i], ej, c) << (a*c)))
    pC = AC.deg([1 << i for i in range(a*c)]) - ABC.deg(graphC)
    ok4 &= abs(pC - c*p) < 1e-9 and p >= -1e-12
report("pole formula p(f (x) id_C) = |C| p(f) (150 maps)", ok4)

# 5. hinge bounds and uniform-integrability inequalities
ok5 = True
for _ in range(80):
    A = Filtered(4, rng.normal(0, 3, 4))
    lam = np.array(A.w); dA = A.deg([1 << i for i in range(4)])
    for T in rng.uniform(0, 6, 4):
        Hm = np.sum(np.maximum(lam - T, 0)); N = np.sum(np.maximum(-lam - T, 0))
        Hm_brute = max(A.deg(X) - T*len(X) for X in L4)
        ok5 &= abs(Hm - Hm_brute) < 1e-9
        for X in L4:
            dX = A.deg(X)
            ok5 &= dX <= Hm + T*len(X) + 1e-9 and dX - dA <= N + T*(4 - len(X)) + 1e-9
        ok5 &= np.sum(np.abs(lam)*(np.abs(lam) > 2*T)) <= 2*(Hm + N) + 1e-9
for _ in range(20000):
    nn = random.randint(1, 5); t = rng.normal(0, 3, nn); T = rng.uniform(0, 8)
    s = t.sum()
    ok5 &= abs(s)*(abs(s) > T) <= nn*np.sum(np.abs(t)*(np.abs(t) > T/nn)) + 1e-12
report("hinge bounds for recovery, the 2T tail bound and the uniform-integrability inequality", ok5)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
