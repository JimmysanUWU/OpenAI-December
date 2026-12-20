"""Round 158: BSD §§8.2-8.3 (Lemma 8.26 flag calculus, Def 8.27 capacity/slope law, Lemma 8.32 graph rules)
on the lattice of subspaces of F_2^n.

Degrees: d(X) = sum_j a_j dim(X n F_j) + c dim X - b (dim X - dim(X n C)), a_j, b >= 0 (supermodular).
Checks:
 1. joint masses |A_i ^ B_j| by inclusion-exclusion are >= 0 (modularity) and sum to n.
 2. Lemma 8.26 formula sup_F (d(F) - |F|^2/2) = sigma^2/2 with sigma^2 = int lambda^2 d lambda_A, the slope law
    read off from the capacity H(A,w) = max_X d(X) + w|X| (8.10); brute force over ALL chains in F_2^4 with the
    optimal decreasing scores (isotonic regression, pool-adjacent-violators). Also (8.10) itself on a grid of w.
 2b. control: arbitrary degrees with d(0) = 0 (not supermodular) break the formula.
 2c. (8.8): flags within eps of the supremum satisfy d(F) <= <G,F> + sqrt(2 eps)|F| for random flags F; the
    sqrt(2 eps) term is needed (the eps = 0 bound is exceeded).
 3. grading increases degree: sum_i d(A_{i-1} v (A_i ^ S)) - d(A_{i-1}) >= d(S), equality for S on the chain.
 4. modular law C ^ (A v (B ^ S)) = A v (C ^ S) for A <= C <= B, exhaustive over F_2^4.
 5. four-point Cauchy |<F,J> - <G,J> - <F,L> + <G,L>| <= dist(F,G) dist(J,L), random flags in F_2^4.
 6. pole degrees for filtered spaces (a closed scalar chart): p(f) >= 0, p(g o f) <= p(f) + p(g),
    p(f + g) <= p(f) + p(g), integral maps send strict prefixes into strict prefixes.
"""
import itertools, random
import numpy as np
random.seed(158); rng = np.random.default_rng(158)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)

def span(vecs):
    S = {0}
    for v in vecs:
        if v not in S: S |= {s ^ v for s in S}
    return frozenset(S)
def all_subspaces(n):
    seen = set(); out = []
    frontier = [frozenset({0})]
    while frontier:
        S = frontier.pop()
        if S in seen: continue
        seen.add(S); out.append(S)
        for v in range(1, 2**n):
            if v not in S: frontier.append(span(list(S) + [v]))
    return out
def dim(S): return len(S).bit_length() - 1
def join(A, B): return span(list(A) + list(B))
n = 4; L = all_subspaces(n); top = max(L, key=len); bot = frozenset({0})
assert len(L) == 67
def random_degree():
    k = random.randint(0, 3)
    flag = sorted(random.sample(L, k), key=dim)
    a = rng.uniform(0, 2, k); c = rng.normal(0, 1); b = rng.uniform(0, 2); C = random.choice(L)
    def d(X):
        return sum(aj*dim(X & Fj) for aj, Fj in zip(a, flag)) + c*dim(X) - b*(dim(X) - dim(X & C))
    return d

# chains from bot to top
chains = []
def dfs(ch):
    if ch[-1] == top: chains.append(ch); return
    for S in L:
        if dim(S) > dim(ch[-1]) and ch[-1] <= S: dfs(ch + [S])
dfs([bot])
print("chains in F_2^4:", len(chains))

def pav(vals, wts):
    """decreasing isotonic regression"""
    blocks = []
    for v, w in zip(vals, wts):
        blocks.append([v*w, w, 1])
        while len(blocks) > 1 and blocks[-2][0]/blocks[-2][1] < blocks[-1][0]/blocks[-1][1]:
            s, w2, c2 = blocks.pop(); blocks[-1][0] += s; blocks[-1][1] += w2; blocks[-1][2] += c2
    out = []
    for s, w, c in blocks: out += [s/w]*c
    return out

ok1 = True; ok2 = True; ok10 = True; ok3 = True; cases = 0; maxdiff = 0; ctrl_fail = 0
def slope_law(dv):
    """exact slope law: masses = jumps of dH/dw at the exact breakpoints of the convex PL capacity"""
    bps = sorted({(dv[Y] - dv[X])/(dim(X) - dim(Y)) for X in L for Y in L if dim(X) != dim(Y)})
    pts = [bps[0] - 1] + [(u + v)/2 for u, v in zip(bps, bps[1:])] + [bps[-1] + 1]
    def deriv(w):
        m = max(dv[X] + w*dim(X) for X in L)
        return max(dim(X) for X in L if abs(dv[X] + w*dim(X) - m) < 1e-9)
    D = [deriv(w) for w in pts]
    lam = [-b for b in bps]; mass = [D[i+1] - D[i] for i in range(len(bps))]
    return np.array(lam), np.array(mass, dtype=float)
def chain_best(dv):
    best = -1e9
    for ch in chains:
        m = [dim(ch[i]) - dim(ch[i-1]) for i in range(1, len(ch))]
        de = [dv[ch[i]] - dv[ch[i-1]] for i in range(1, len(ch))]
        sc = pav([x/y for x, y in zip(de, m)], m)
        best = max(best, sum(si*di for si, di in zip(sc, de)) - 0.5*sum(mi*si*si for mi, si in zip(m, sc)))
    return best
def lemma_gap(dv):
    lam, mass = slope_law(dv)
    return chain_best(dv) - float(np.sum(mass*lam**2))/2
for trial in range(40):
    # control: an arbitrary (not supermodular) degree with d(0) = 0 breaks the formula
    dvc = {X: (0.0 if X == bot else float(rng.normal(0, 2))) for X in L}
    ctrl_fail += abs(lemma_gap(dvc)) > 1e-6
for trial in range(40):
    d = random_degree()
    dv = {X: d(X) for X in L}
    best = chain_best(dv)
    lam, masses = slope_law(dv)
    sigma2 = float(np.sum(masses*lam**2))
    ok2 &= abs(best - sigma2/2) < 1e-9; cases += 1; maxdiff = max(maxdiff, abs(best - sigma2/2))
    # (8.10): H(w) = int (lambda + w)_+ d lambda_A with total mass n and first moment d(top)
    ok10 &= abs(np.sum(masses) - n) < 1e-9 and abs(np.sum(masses*lam) - dv[top]) < 1e-9
    for w in (-3.0, -0.7, 0.0, 1.3, 4.0):
        Hw = max(dv[X] + w*dim(X) for X in L)
        ok10 &= abs(Hw - np.sum(masses*np.maximum(lam + w, 0))) < 1e-9
    # 3. grading increases degree
    for _ in range(30):
        ch = random.choice(chains); S = random.choice(L)
        g = sum(dv[join(ch[i-1], ch[i] & S)] - dv[ch[i-1]] for i in range(1, len(ch)))
        ok3 &= g >= dv[S] - 1e-9
    for S in chains[trial]:
        ch = chains[trial]
        g = sum(dv[join(ch[i-1], ch[i] & S)] - dv[ch[i-1]] for i in range(1, len(ch)))
        ok3 &= abs(g - dv[S]) < 1e-9
report("Lemma 8.26: max over all %d chains and decreasing scores of d(F) - |F|^2/2 = sigma^2/2 (%d degrees, max error %.1e)" % (len(chains), cases, maxdiff), ok2)
report("control: arbitrary (not supermodular) degrees break the formula (%d of 40)" % ctrl_fail, ctrl_fail > 0)
report("(8.10): slope law from the capacity has mass n, first moment d(A), H = int (lambda + w)_+", ok10)
report("grading weakly increases the degree of a cut, with equality on the grading chain", ok3)

ok4 = True
for A in L:
    for B in L:
        if not A <= B: continue
        for Cc in L:
            if not (A <= Cc <= B): continue
            for S in L:
                ok4 &= (Cc & join(A, B & S)) == join(A, Cc & S)
report("modular law C ^ (A v (B ^ S)) = A v (C ^ S) for A <= C <= B, exhaustive over F_2^4", ok4)

def rand_flag():
    ch = random.choice(chains)
    s = sorted(rng.normal(0, 2, len(ch) - 1), reverse=True)
    return ch, s
def joint(F, G):
    (a, s), (b, t) = F, G
    M = np.zeros((len(a) - 1, len(b) - 1))
    for i in range(1, len(a)):
        for j in range(1, len(b)):
            M[i-1, j-1] = dim(a[i] & b[j]) - dim(a[i-1] & b[j]) - dim(a[i] & b[j-1]) + dim(a[i-1] & b[j-1])
    return M
def pair(F, G):
    M = joint(F, G); return float(np.array(F[1]) @ M @ np.array(G[1]))
def norm2(F):
    a, s = F; return sum((dim(a[i]) - dim(a[i-1]))*s[i-1]**2 for i in range(1, len(a)))
def dist(F, G): return np.sqrt(max(norm2(F) + norm2(G) - 2*pair(F, G), 0))
ok1 = True; ok5 = True; worst = 0
for _ in range(4000):
    F, G, J, K = rand_flag(), rand_flag(), rand_flag(), rand_flag()
    M = joint(F, G); ok1 &= M.min() >= 0 and M.sum() == n
    lhs = abs(pair(F, J) - pair(G, J) - pair(F, K) + pair(G, K)); rhs = dist(F, G)*dist(J, K)
    ok5 &= lhs <= rhs + 1e-9; worst = max(worst, lhs/(rhs + 1e-12))
# (8.8): a flag G within eps of the supremum satisfies d(F) <= <G, F> + sqrt(2 eps) |F| for every flag F
ok8 = True; ctrl8 = 0
for trial in range(25):
    d = random_degree(); dv = {X: d(X) for X in L}
    sup = chain_best(dv)
    cands = []
    for ch in chains:
        m = [dim(ch[i]) - dim(ch[i-1]) for i in range(1, len(ch))]
        de = [dv[ch[i]] - dv[ch[i-1]] for i in range(1, len(ch))]
        sc = pav([x/y for x, y in zip(de, m)], m)
        sc = [x + 0.3*rng.normal() for x in sc] if random.random() < 0.5 else sc
        sc = sorted(sc, reverse=True)
        val = sum(si*di for si, di in zip(sc, de)) - 0.5*sum(mi*si*si for mi, si in zip(m, sc))
        cands.append((sup - val, (ch, sc)))
    cands.sort(key=lambda z: z[0])
    for eps, G in cands[:20]:
        eps = max(eps, 0)
        for _ in range(40):
            F = rand_flag(); a, sF = F
            dF = sum(sF[i-1]*(dv[a[i]] - dv[a[i-1]]) for i in range(1, len(a)))
            ok8 &= dF <= pair(G, F) + np.sqrt(2*eps*norm2(F)) + 1e-9
            ctrl8 += dF > pair(G, F) + 1e-9 and eps > 1e-6
report("(8.8) for flags within eps of the supremum, against random flags (%d exceedances of the eps = 0 bound)" % ctrl8, ok8)
report("joint score masses from |A_i ^ B_j| are nonnegative and total n", ok1)
report("four-point Cauchy inequality on random flags in F_2^4 (worst ratio %.3f)" % worst, ok5)

# 6. filtered spaces over F_2 as a closed scalar chart; maps as matrices
def rand_filtered(dimV):
    k = random.randint(1, 3); flagV = []
    basis = list(range(dimV))
    random.shuffle(basis)
    for j in range(k):
        r = random.randint(0, dimV)
        flagV.append(r)   # F_j = span of first r coordinates after a random basis change
    flagV.sort(reverse=True)  # decreasing filtration F_1 >= F_2 >= ...
    P = None
    while True:
        P = rng.integers(0, 2, (dimV, dimV))
        if round(abs(np.linalg.det(P))) % 2 == 1: break
    subs = [span([int("".join(str(int(x)) for x in P[:, i] % 2), 2) for i in range(r)]) if r else frozenset({0})
            for r in flagV]
    return subs
a_w = None
def make_chart():
    k = 3; return rng.uniform(0.1, 2, k)
def vecbits(v, dimV): return [(v >> (dimV - 1 - i)) & 1 for i in range(dimV)]
def apply(Mx, v, dA):
    x = np.array(vecbits(v, dA)); y = Mx @ x % 2
    return int("".join(str(int(t)) for t in y), 2) if len(y) else 0
ok6 = True; okp = True; cases6 = 0
for _ in range(300):
    dA, dB, dC = [random.randint(1, 3) for _ in range(3)]
    wts = rng.uniform(0.1, 2, 3)
    FA, FB, FC = [rand_filtered(dd) for dd in (dA, dB, dC)]
    for F in (FA, FB, FC):
        while len(F) < 3: F.append(frozenset({0}))
    def deg_graph(Mx, Fs, Ft, dS):
        # graph of f inside S (+) T; degree = sum_j w_j dim(graph n (Fs_j (+) Ft_j)) = sum_j w_j dim{x in Fs_j: f x in Ft_j}
        return sum(wj*dim(frozenset(x for x in Fs[j] if apply(Mx, x, dS) in Ft[j])) for j, wj in enumerate(wts))
    def degS(Fs): return sum(wj*dim(Fs[j]) for j, wj in enumerate(wts))
    def pole(Mx, Fs, Ft, dS): return degS(Fs) - deg_graph(Mx, Fs, Ft, dS)
    f = rng.integers(0, 2, (dB, dA)); g = rng.integers(0, 2, (dC, dB)); f2 = rng.integers(0, 2, (dB, dA))
    pf, pg, pf2 = pole(f, FA, FB, dA), pole(g, FB, FC, dB), pole(f2, FA, FB, dA)
    pgf = pole(g @ f % 2, FA, FC, dA); psum = pole((f + f2) % 2, FA, FB, dA)
    ok6 &= min(pf, pg, pf2) >= -1e-12 and pgf <= pf + pg + 1e-9 and psum <= pf + pf2 + 1e-9
    # integral map sends strict prefixes into strict prefixes: prefix at threshold t = least maximizer of d(X) - t dim X
    if abs(pf) < 1e-12:
        LA = [S for S in all_subspaces(dA)]; LB = all_subspaces(dB)
        dvA = {X: sum(wj*dim(X & FA[j]) for j, wj in enumerate(wts)) for X in LA}
        dvB = {X: sum(wj*dim(X & FB[j]) for j, wj in enumerate(wts)) for X in LB}
        for t in rng.uniform(-0.5, 4.5, 5):
            mA = max(dvA[X] - t*dim(X) for X in LA); mB = max(dvB[X] - t*dim(X) for X in LB)
            PA = min((X for X in LA if abs(dvA[X] - t*dim(X) - mA) < 1e-9), key=dim)
            PB = min((X for X in LB if abs(dvB[X] - t*dim(X) - mB) < 1e-9), key=dim)
            okp &= all(apply(f, x, dA) in PB for x in PA)
        cases6 += 1
report("pole degrees in a filtered chart: p >= 0, subadditive under composition and addition (300 triples)", ok6)
report("integral maps send strict slope prefixes into strict prefixes (%d integral maps)" % cases6, okp and cases6 > 10)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
