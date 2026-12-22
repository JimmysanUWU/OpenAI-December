#!/usr/bin/env python3
"""Round 240: RH paper §§5.1-5.2 (coherent arithmetic categories; slopes and filtrations) in subspace lattices.

Model: the subobject lattice of F_2^n (n = 4, 5), length = dimension, degree D = a positive combination of the
scored-flag pairings of Definition 5.14 plus a multiple of the length (supermodular, D(0) = 0).
 1. The path distance (inclusions and reverse inclusions, each step weighted by the change of length) between X and
    Y is |X + Y| - |X cap Y| (BFS on the lattice).
 2. Definition 5.14: the pairing <X, F> = l|X| + int_l^u |X cap F_s| ds is independent of the enclosing interval,
    supermodular, and its increments along inclusions lie between l and u times the rank increment.
 3. Lemma 5.9: H(x) = max_X (D(X) - x|X|) = int (s - x)_+ dsigma with sigma of mass |B| and first moment D(B);
    the largest and smallest maximizers contain / are contained in every maximizer, decrease in x, and have lengths
    sigma([x, inf)), sigma((x, inf)).
 4. Subdivision at a maximizer: the prefix gets the upper part of sigma of its mass, the quotient the rest.
 5. (5.5): if the increments of D' - D lie between l and u times the length increments, then
    B_{>=x-l}(D) <= B_{>=x}(D') <= B_{>=x-u}(D).  Control: an E violating the increment bounds breaks it.
 6. Lemma 5.11: for c-Lipschitz g, -eps <= H_g - H <= eps + H(x+c) + H(x-c) - 2H(x) with eps = |g(B_{>=x})|;
    the second difference integrates to c^2 |B|.
 7. Semistability (Def 5.12): sigma = |B| delta_mu iff D(B) = mu|B| and D(X) <= mu|X|.
 8. Direct sums: the pairing with F1 + F2 on V1 + V2 has slope measure sigma_1 + sigma_2.
 9. Definition 5.7 (product grid, over Q): for filtrations of V and W the lower-set subspace sum_{(i,j) in D} A_i (x) B_j
    has dimension sum over cells of the products of the graded dimensions; unions go to sums and intersections to
    intersections.  Definition 5.15: the tensor flag (level s = cells with score sum >= s) has slope measure the
    convolution of the two (over F_2: F_2^2 (x) F_2^2).
"""
import itertools, math, sys
import numpy as np

rng = np.random.default_rng(240)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

def span(vecs):
    S = {0}
    for v in vecs:
        S |= {s ^ v for s in S}
    return frozenset(S)
def all_subspaces(n):
    subs = set()
    nz = list(range(1, 2 ** n))
    for k in range(0, n + 1):
        for comb in itertools.combinations(nz, k):
            subs.add(span(comb))
    return sorted(subs, key=lambda s: (len(s), sorted(s)))
dim = lambda S: int(round(math.log2(len(S))))
plus = lambda X, Y: span(list(X | Y))
meet = lambda X, Y: X & Y

# random flags and pairings
def random_flag(n, subs):
    """a random complete-ish flag 0 < F1 < ... < Fk = B with decreasing scores (largest first)"""
    full = subs[-1]; chain = []; cur = frozenset({0})
    while cur != full:
        bigger = [S for S in subs if cur < S and dim(S) == dim(cur) + int(rng.integers(1, 3)) and S <= full]
        if not bigger: bigger = [S for S in subs if cur < S and dim(S) == dim(cur) + 1]
        cur = bigger[int(rng.integers(len(bigger)))]; chain.append(cur)
    scores = sorted(rng.uniform(-3, 3, size=len(chain)), reverse=True)
    return list(zip(chain, scores))  # level F_s = largest chain member whose score >= s
def pairing(X, flag, l=None, u=None):
    sc = [s for _, s in flag]
    l = min(sc) - 1 if l is None else l; u = max(sc) + 1 if u is None else u
    # int_l^u |X cap F_s| ds, F_s = union of members with score >= s = the member with the smallest score >= s
    pts = sorted(set([l, u] + [s for s in sc if l < s < u]))
    tot = l * dim(X)
    for a, b in zip(pts[:-1], pts[1:]):
        smid = (a + b) / 2
        members = [F for F, s in flag if s >= smid]
        Fs = members[-1] if members else frozenset({0})
        tot += (b - a) * dim(meet(X, Fs))
    return tot

for n in (4, 5):
    subs = all_subspaces(n); B = subs[-1]; Z = subs[0]
    print(f"     F_2^{n}: {len(subs)} subspaces")
    # 1. path distance
    if n == 4:
        idx = {S: i for i, S in enumerate(subs)}
        adj = {i: [] for i in range(len(subs))}
        for S in subs:
            for T in subs:
                if S < T and dim(T) == dim(S) + 1: adj[idx[S]].append(idx[T]); adj[idx[T]].append(idx[S])
        ok1 = True
        for S in subs[::3]:
            dist = {idx[S]: 0}; q = [idx[S]]
            while q:
                nq = []
                for a in q:
                    for b in adj[a]:
                        if b not in dist: dist[b] = dist[a] + 1; nq.append(b)
                q = nq
            for T in subs:
                ok1 &= dist[idx[T]] == dim(plus(S, T)) - dim(meet(S, T))
        check("1 path distance = |X+Y| - |X cap Y| (BFS on the subspace lattice of F_2^4)", ok1)
    # 2. pairing properties
    ok2 = True
    for _ in range(6):
        fl = random_flag(n, subs); sc = [s for _, s in fl]
        for _ in range(150):
            X, Y = subs[int(rng.integers(len(subs)))], subs[int(rng.integers(len(subs)))]
            p1 = pairing(X, fl); p2 = pairing(X, fl, min(sc) - 3.7, max(sc) + 2.2)
            ok2 &= abs(p1 - p2) < 1e-9
            ok2 &= pairing(plus(X, Y), fl) + pairing(meet(X, Y), fl) >= pairing(X, fl) + pairing(Y, fl) - 1e-9
            if X <= Y:
                inc = pairing(Y, fl) - pairing(X, fl); dr = dim(Y) - dim(X)
                ok2 &= min(sc) * dr - 1e-9 <= inc <= max(sc) * dr + 1e-9
    check(f"2 n={n}: pairing independent of [l,u], supermodular, increments in [l, u] x rank increment", ok2)

    # degree functions: positive combination of pairings + a*dim
    def make_D():
        fls = [random_flag(n, subs) for _ in range(int(rng.integers(1, 4)))]
        ws = rng.uniform(0.2, 1.5, size=len(fls)); a = rng.uniform(-1, 1)
        vals = {S: sum(w * pairing(S, f) for w, f in zip(ws, fls)) + a * dim(S) for S in subs}
        z = vals[Z]
        return {S: v - z for S, v in vals.items()}
    def slope_data(D, sub=None, base=None):
        """subobjects in the interval [base, sub], length |X|-|base|, degree D(X)-D(base)"""
        base = Z if base is None else base; sub = B if sub is None else sub
        dom = [S for S in subs if base <= S <= sub]
        L = lambda S: dim(S) - dim(base); Dg = lambda S: D[S] - D[base]
        # breakpoints of H: slopes; compute sigma from the largest maximizers at thresholds just below/above candidates
        raw = sorted((Dg(S) - Dg(T)) / (L(S) - L(T)) for S in dom for T in dom if L(S) != L(T))
        cands = []
        for c in raw:  # merge candidates equal up to rounding
            if not cands or c - cands[-1] > 1e-9: cands.append(c)
        def H(x): return max(Dg(S) - x * L(S) for S in dom)
        def maxers(x):
            h = H(x); return [S for S in dom if abs(Dg(S) - x * L(S) - h) < 1e-9]
        sigma = {}
        for c in cands:
            e = 1e-7
            hi = max(L(S) for S in maxers(c - e)); lo = max(L(S) for S in maxers(c + e))
            if hi - lo > 0: sigma[c] = sigma.get(c, 0) + (hi - lo)
        return dom, L, Dg, H, maxers, sigma
    ok3 = True; ok4 = True; ok5 = True; ctrl5 = 0; ok6 = True; ok7 = True
    for trial in range(8 if n == 4 else 3):
        D = make_D()
        # supermodularity of D
        sm = all(D[plus(X, Y)] + D[meet(X, Y)] >= D[X] + D[Y] - 1e-9 for X in subs[::2] for Y in subs[::3])
        dom, L, Dg, H, maxers, sigma = slope_data(D)
        mass = sum(sigma.values()); first = sum(s * m for s, m in sigma.items())
        xs = np.linspace(min(sigma) - 2, max(sigma) + 2, 41)
        ok3 &= sm and abs(mass - n) < 1e-9 and abs(first - D[B]) < 1e-7
        for x in xs:
            ok3 &= abs(H(x) - sum(m * max(s - x, 0) for s, m in sigma.items())) < 1e-7
            mx = maxers(x)
            big = max(mx, key=dim); small = min(mx, key=dim)
            ok3 &= all(S <= big for S in mx) and all(small <= S for S in mx)
            ok3 &= dim(big) == sum(m for s, m in sigma.items() if s >= x - 1e-12)
            ok3 &= dim(small) == sum(m for s, m in sigma.items() if s > x + 1e-12)
        # nested and decreasing
        prev = None
        for x in xs:
            big = max(maxers(x), key=dim)
            if prev is not None: ok3 &= big <= prev
            prev = big
        # 4. subdivision at a maximizer
        x0 = float(np.median(list(sigma.keys()))) + 1e-3
        X0 = max(maxers(x0), key=dim)
        _, _, _, _, _, sig_pre = slope_data(D, sub=X0)
        _, _, _, _, _, sig_quo = slope_data(D, base=X0)
        upper = {s: m for s, m in sigma.items() if s >= x0}; lower = {s: m for s, m in sigma.items() if s < x0}
        cmp = lambda a, b: set(round(k, 7) for k in a) == set(round(k, 7) for k in b) and all(abs(a[k] - b[min(b, key=lambda t: abs(t - k))]) < 1e-9 for k in a)
        ok4 &= cmp(sig_pre, upper) and cmp(sig_quo, lower)
        # 5. perturbation (5.5)
        lb, ub = sorted(rng.uniform(-1, 1, size=2))
        G = random_flag(n, subs)
        # E(X) = lb |X| + (ub - lb) * normalized pairing with scores in [0,1]
        Gn = [(F, (s - min(sc_ := [t for _, t in G])) / (max(sc_) - min(sc_) + 1e-12)) for F, s in G]
        E = {S: lb * dim(S) + (ub - lb) * (pairing(S, Gn, 0.0, 1.0)) for S in subs}
        Dp = {S: D[S] + E[S] for S in subs}
        _, _, _, Hp, maxers_p, _ = slope_data(Dp)
        for x in xs:
            bp = max(maxers_p(x), key=dim)
            lo_ = max(maxers(x - lb), key=dim); hi_ = max(maxers(x - ub), key=dim)
            ok5 &= lo_ <= bp <= hi_
        # control: E with increments outside [lb, ub]: a large negative multiple on one flag level only
        Ebad = {S: 5.0 * dim(meet(S, G[0][0])) - 5.0 * dim(S) for S in subs}
        Dbad = {S: D[S] + Ebad[S] for S in subs}
        _, _, _, _, maxers_b, _ = slope_data(Dbad)
        for x in xs:
            bp = max(maxers_b(x), key=dim)
            lo_ = max(maxers(x - lb), key=dim); hi_ = max(maxers(x - ub), key=dim)
            if not (lo_ <= bp <= hi_): ctrl5 += 1
        # 6. Lemma 5.11
        c = float(rng.uniform(0.1, 1.0)); Z0 = subs[int(rng.integers(len(subs)))]
        X0 = max(maxers(0.0), key=dim)
        g = {S: c * (dim(plus(S, Z0)) - dim(meet(S, Z0))) - c * (dim(plus(X0, Z0)) - dim(meet(X0, Z0))) for S in subs}
        for x in xs:
            Hg = max(D[S] + g[S] - x * dim(S) for S in subs)
            eps = abs(g[max(maxers(x), key=dim)])
            ok6 &= -eps - 1e-9 <= Hg - H(x) <= eps + H(x + c) + H(x - c) - 2 * H(x) + 1e-9
        fine = np.linspace(min(sigma) - 3, max(sigma) + 3, 60001)
        sd = np.array([H(x + c) + H(x - c) - 2 * H(x) for x in fine[::60]])
        ok6 &= abs(np.sum(sd) * (fine[60] - fine[0]) - c * c * n) < 0.05 * c * c * n
        # 7. semistability
        mu = D[B] / n
        semis = all(D[S] <= mu * dim(S) + 1e-9 for S in subs)
        ok7 &= semis == (len(sigma) == 1)
    check(f"3 n={n}: Lemma 5.9 (H = int (s-x)_+ dsigma, mass |B|, first moment D(B), extremal maximizers, nesting)", ok3)
    check(f"4 n={n}: subdivision at a maximizer: prefix gets the upper part, quotient the lower part", ok4)
    check(f"5 n={n}: (5.5) B_(x-l)(D) <= B_x(D') <= B_(x-u)(D)", ok5)
    check(f"5 n={n}: control: increments outside [l,u] break (5.5)", ctrl5 > 0, f"{ctrl5} violations")
    check(f"6 n={n}: Lemma 5.11 two-sided bound and int of the second difference = c^2|B|", ok6)
    # explicit semistable degree (D = mu |X|) and a perturbed one (not semistable)
    mu0 = float(rng.uniform(-2, 2))
    Dss = {S: mu0 * dim(S) for S in subs}
    _, _, _, _, _, sig_ss = slope_data(Dss)
    fl = random_flag(n, subs)
    Dpt = {S: mu0 * dim(S) + 0.01 * (pairing(S, fl) - pairing(Z, fl)) for S in subs}
    _, _, _, _, _, sig_pt = slope_data(Dpt)
    mu1 = Dpt[B] / n
    ok7 &= len(sig_ss) == 1 and abs(list(sig_ss)[0] - mu0) < 1e-9 and len(sig_pt) > 1 and not all(Dpt[S] <= mu1 * dim(S) + 1e-12 for S in subs)
    check(f"7 n={n}: semistable (sigma a point mass) iff D(X) <= mu|X| for all X (random, linear and perturbed D)", ok7)

# semistable examples exist: D = mu * dim
subs4 = all_subspaces(4); B4 = subs4[-1]
# 8. direct sums: V1 = first 2 coordinates, V2 = last 2 (F_2^4 = F_2^2 + F_2^2)
def embed(S, shift): return frozenset(v << shift for v in S)
subs2 = all_subspaces(2)
ok8 = True
for _ in range(10):
    f1 = random_flag(2, subs2); f2 = random_flag(2, subs2)
    def sigma_of(fl): return sorted([(s, dim(F) - (dim(fl[i - 1][0]) if i else 0)) for i, (F, s) in enumerate(fl)])
    # flag on the sum: level at s = F1_s + F2_s
    pts = sorted(set([s for _, s in f1] + [s for _, s in f2]), reverse=True)
    def level(fl, s):
        mem = [F for F, t in fl if t >= s]; return mem[-1] if mem else frozenset({0})
    fl_sum = []
    for s in pts:
        Ls = plus(embed(level(f1, s), 0), embed(level(f2, s), 2))
        if not fl_sum or fl_sum[-1][0] != Ls: fl_sum.append((Ls, s))
        else: fl_sum[-1] = (Ls, s)
    D = {S: pairing(S, fl_sum, -10, 10) for S in subs4}
    z = D[subs4[0]]; D = {S: v - z for S, v in D.items()}
    # slope measure by breakpoints
    def H(x): return max(D[S] - x * dim(S) for S in subs4)
    grid = np.linspace(-4, 4, 1601)
    want = {}
    for s, m in sigma_of(f1) + sigma_of(f2): want[round(s, 9)] = want.get(round(s, 9), 0) + m
    ok8 &= all(abs(H(x) - sum(m * max(s - x, 0) for s, m in want.items())) < 1e-7 for x in grid[::20])
check("8 direct sum: pairing with F1 + F2 has slope measure sigma_1 + sigma_2", ok8)

# 9. product grid over Q and tensor flags over F_2
def rank(M): return int(np.linalg.matrix_rank(M, tol=1e-8)) if M.size else 0
ok9 = True
for _ in range(30):
    m, n = int(rng.integers(2, 4)), int(rng.integers(2, 4))
    dv, dw = int(rng.integers(m, 5)), int(rng.integers(n, 5))
    PA = rng.normal(size=(dv, dv)); PB = rng.normal(size=(dw, dw))
    cutsA = sorted(rng.choice(range(1, dv), size=m - 1, replace=False)) + [dv]
    cutsB = sorted(rng.choice(range(1, dw), size=n - 1, replace=False)) + [dw]
    A = [PA[:, :c] for c in cutsA]; Bf = [PB[:, :c] for c in cutsB]
    gA = [cutsA[0]] + [cutsA[i] - cutsA[i - 1] for i in range(1, m)]
    gB = [cutsB[0]] + [cutsB[j] - cutsB[j - 1] for j in range(1, n)]
    def lower_sets():
        res = []
        for heights in itertools.product(range(n + 1), repeat=m):
            if all(heights[i] >= heights[i + 1] for i in range(m - 1)):
                res.append(frozenset((i, j) for i in range(m) for j in range(heights[i])))
        return res
    def subspace(Dset):
        cols = [np.kron(A[i], Bf[j]) for (i, j) in Dset]
        return np.hstack(cols) if cols else np.zeros((dv * dw, 0))
    LS = lower_sets()
    for D1 in LS[:: max(1, len(LS) // 6)]:
        S1 = subspace(D1)
        ok9 &= rank(S1) == sum(gA[i] * gB[j] for (i, j) in D1)
        for D2 in LS[:: max(1, len(LS) // 5)]:
            S2 = subspace(D2)
            r1, r2 = rank(S1), rank(S2)
            rs = rank(np.hstack([S1, S2])) if S1.size or S2.size else 0
            ri = r1 + r2 - rs  # dimension of the intersection
            ok9 &= rs == rank(subspace(D1 | D2)) and ri == rank(subspace(D1 & D2))
check("9 product grid: lower-set dimensions = sums of graded products; unions -> sums, intersections -> intersections", ok9)

# tensor flags over F_2: V = W = F_2^2, V (x) W = F_2^4 with e_i (x) f_j -> bit 2i + j
def tens(Svec, Tvec):
    out = []
    for a in Svec:
        for b in Tvec:
            v = 0
            for i in range(2):
                for j in range(2):
                    if (a >> i) & 1 and (b >> j) & 1: v |= 1 << (2 * i + j)
            out.append(v)
    return out
ok10 = True
for _ in range(10):
    f1 = random_flag(2, subs2); f2 = random_flag(2, subs2)
    def grade(fl):
        out = []; prev = frozenset({0})
        for F, s in fl:
            out.append((F, prev, s, dim(F) - dim(prev))); prev = F
        return out
    g1, g2 = grade(f1), grade(f2)
    sums = sorted({s1 + s2 for _, _, s1, _ in g1 for _, _, s2, _ in g2}, reverse=True)
    tflag = []
    for s in sums:
        gens = []
        for (F1, P1, s1, _) in g1:
            for (F2, P2, s2, _) in g2:
                if s1 + s2 >= s - 1e-12: gens += tens(list(F1), list(F2))
        Ls = span(gens)
        tflag.append((Ls, s))
    D = {S: pairing(S, tflag, -20, 20) for S in subs4}
    z = D[subs4[0]]; D = {S: v - z for S, v in D.items()}
    conv = {}
    for (_, _, s1, m1) in g1:
        for (_, _, s2, m2) in g2:
            conv[round(s1 + s2, 9)] = conv.get(round(s1 + s2, 9), 0) + m1 * m2
    H = lambda x: max(D[S] - x * dim(S) for S in subs4)
    ok10 &= all(abs(H(x) - sum(m * max(s - x, 0) for s, m in conv.items())) < 1e-7 for x in np.linspace(-7, 7, 141))
    ok10 &= sum(conv.values()) == 4
check("9 Definition 5.15: the tensor flag pairing has slope measure the convolution (F_2^2 (x) F_2^2)", ok10)

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
