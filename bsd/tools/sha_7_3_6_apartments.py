"""Round 171: Sha §7.3.6 (imported by BSD as [34, Section 7.3.6], 6 times, and within [34, Section 7.3]):
Lemma 7.18 (apartment of two flags), Def 7.20 cell masses, Def 7.21 flag degree and its concavity, the CAT(0)
comparison, Def 7.22 specialization, Example 7.23, and the indicator estimate, on subspaces of F_2^n (n = 3, 4).

Flags: V = X_1 > X_2 > ... > X_{m+1} = 0 with nondecreasing scores x_1 <= ... <= x_m (layer X_i/X_{i+1} has score x_i);
cut X[t] = X_i for the least i with x_i >= t.  Lengths normalized to total mass one for distances.
Checks:
 1. Lemma 7.18: for every upper set U of the index rectangle, sum_{(i,j) in U} X_i n Y_j = n_i (X_{i+1} + Y_{j_i});
    A preserves unions and intersections; coordinate upper sets give X and Y.
 2. Def 7.20: cell masses are lengths of (X_i n Y_j)/((X_{i+1} n Y_j) + (X_i n Y_{j+1})), nonnegative, total |V|.
 3. Def 7.21: deg_h on an apartment is positively homogeneous and superadditive for supermodular h; equals the minimum of
    the enumeration forms; with h(A) = y_1|A| + sum (y_j - y_{j-1})|Y_j n A| it is the pairing <X, Y>.
    Control: for a submodular (non-supermodular) h superadditivity fails.
 4. the CAT(0) comparison d(Z, [X,Y]_t)^2 <= (1-t) d(Z,X)^2 + t d(Z,Y)^2 - t(1-t) d(X,Y)^2 for a third flag Z in general
    position (not in the apartment of X, Y), and the Lipschitz bound d([X,Y]_t, [X',Y']_t) <= (1-t) d(X,X') + t d(Y,Y').
 5. Def 7.22 specialization along a third filtration: marginals preserved, d contracts, and
    d(S([X,Y]_t), [S X, S Y]_t)^2 <= t(1-t)(d(X,Y)^2 - d(SX,SY)^2).
 6. Example 7.23 (three lines in F_2^2): d(X,Y)^2 = 1 and the specializations along L3 coincide.
 7. d(X + cP, Y)^2 = c^2 |P|^2 + 2c <P, X - Y> + e with 0 <= e <= d(X,Y)^2.
"""
import itertools, random
import numpy as np
random.seed(171); rng = np.random.default_rng(171)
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
def span(U):
    S = {0}
    for v in basis(list(U)): S |= {s ^ v for s in S}
    return frozenset(S)
def dim(S): return len(S).bit_length() - 1
def plus(U, W): return span(list(U) + list(W))
ZERO = frozenset({0})
def full(n): return span([1 << i for i in range(n)])
def rand_chain(n):
    """V = X_1 > ... > X_{m+1} = 0"""
    vs = [random.getrandbits(n) for _ in range(n + 3)]; cur = []; ch = []
    for v in vs:
        nb = basis(cur + [v])
        if len(nb) > len(cur) and random.random() < 0.85: cur = nb; ch.append(span(cur))
    if not ch or ch[-1] != full(n): ch.append(full(n))
    ch = ch[::-1]
    return ch + [ZERO]
def rand_flag(n):
    ch = rand_chain(n); m = len(ch) - 1
    sc = sorted(rng.normal(0, 2, m))
    return (ch, sc)
def masses(X, Y):
    (cx, sx), (cy, sy) = X, Y; out = []
    for i in range(len(sx)):
        for j in range(len(sy)):
            m = dim(cx[i] & cy[j]) - dim(cx[i + 1] & cy[j]) - dim(cx[i] & cy[j + 1]) + dim(cx[i + 1] & cy[j + 1])
            out.append((i, j, m))
    return out
def law(X, Y, n):
    return [(X[1][i], Y[1][j], m/n) for i, j, m in masses(X, Y) if m]
def d2(X, Y, n): return sum(m*(x - y)**2 for x, y, m in law(X, Y, n))
def pair(X, Y, n): return sum(m*x*y for x, y, m in law(X, Y, n))
def norm2(X, n): return sum(m*x*x for x, y, m in law(X, X, n))
def A_of(X, Y, U):
    (cx, _), (cy, _) = X, Y
    return span([v for (i, j) in U for v in (cx[i] & cy[j])])
def upper_sets(m, k):
    cells = [(i, j) for i in range(m) for j in range(k)]; out = []
    for mask in range(1 << len(cells)):
        U = {cells[b] for b in range(len(cells)) if mask >> b & 1}
        if all((i2, j2) in U for (i, j) in U for (i2, j2) in cells if i2 >= i and j2 >= j): out.append(frozenset(U))
    return out
def apt_flag(X, Y, s):
    """flag in the apartment of X, Y with isotone score function s(i, j)"""
    vals = sorted(set(s.values())); ch = []
    for v in vals: ch.append(A_of(X, Y, [c for c in s if s[c] >= v]))
    return (ch + [ZERO], vals)

ok1 = True; ok2 = True; n1 = 0
for _ in range(60):
    n = random.choice([3, 4]); X, Y = rand_flag(n), rand_flag(n)
    m, k = len(X[1]), len(Y[1])
    if m*k > 12: continue
    Us = upper_sets(m, k); n1 += 1
    Ad = {U: A_of(X, Y, U) for U in Us}
    for U in Us:
        # second description
        jrow = []
        for i in range(m):
            cols = [j for (ii, j) in U if ii == i]
            jrow.append(min(cols) if cols else k)
        inter = full(n)
        for i in range(m): inter = inter & plus(X[0][i + 1], Y[0][jrow[i]])
        ok1 &= inter == Ad[U]
    for U, W in random.sample([(a, b) for a in Us for b in Us], min(200, len(Us)**2)):
        ok1 &= Ad[U | W] == plus(Ad[U], Ad[W]) and Ad[U & W] == (Ad[U] & Ad[W])
    for i in range(m):
        ok1 &= A_of(X, Y, [(ii, j) for ii in range(i, m) for j in range(k)]) == X[0][i]
    for j in range(k):
        ok1 &= A_of(X, Y, [(i, jj) for i in range(m) for jj in range(j, k)]) == Y[0][j]
    tot = 0
    for i, j, mass in masses(X, Y):
        cell = dim(X[0][i] & Y[0][j]) - dim(plus(X[0][i + 1] & Y[0][j], X[0][i] & Y[0][j + 1]))
        ok2 &= mass == cell and mass >= 0; tot += mass
    ok2 &= tot == n
report("Lemma 7.18: sum and intersection descriptions agree; unions, intersections and coordinates preserved (%d flag pairs, all upper sets)" % n1, ok1 and n1 > 20)
report("Def 7.20: cell masses = cell lengths, nonnegative, total |V|", ok2)

def deg_h(F, h):
    ch, sc = F
    return sum(sc[i]*(h(ch[i]) - h(ch[i + 1])) for i in range(len(sc)))
ok3 = True; ctrl3 = 0
for _ in range(150):
    n = random.choice([3, 4]); P, Q = rand_flag(n), rand_flag(n)
    m, k = len(P[1]), len(Q[1])
    Fs = [rand_chain(n) for _ in range(3)]; cs = rng.uniform(0, 2, 3); c0 = rng.normal()
    hsub = lambda A: -sum(c*dim(A & F[1]) for c, F in zip(cs, Fs))   # submodular
    hs = lambda A: c0*dim(A) + sum(c*dim(A & F[1]) for c, F in zip(cs, Fs))
    def rand_iso():
        a = np.cumsum(rng.uniform(0, 1, m)); b = np.cumsum(rng.uniform(0, 1, k))
        g = rng.uniform(0, 1)
        return {(i, j): round(float(a[i] + b[j] + g*max(a[i], b[j])), 9) for i in range(m) for j in range(k)}
    s1, s2 = rand_iso(), rand_iso()
    X1, X2 = apt_flag(P, Q, s1), apt_flag(P, Q, s2)
    X12 = apt_flag(P, Q, {c: s1[c] + s2[c] for c in s1})
    lam = rng.uniform(0, 3)
    Xl = apt_flag(P, Q, {c: lam*s1[c] for c in s1})
    ok3 &= deg_h(X12, hs) >= deg_h(X1, hs) + deg_h(X2, hs) - 1e-9
    ok3 &= abs(deg_h(Xl, hs) - lam*deg_h(X1, hs)) < 1e-9
    ctrl3 += deg_h(X12, hsub) < deg_h(X1, hsub) + deg_h(X2, hsub) - 1e-9
    # pairing as a degree
    Yf = rand_flag(n); ych, ysc = Yf
    hy = lambda A: ysc[0]*dim(A) + sum((ysc[j] - ysc[j - 1])*dim(ych[j] & A) for j in range(1, len(ysc)))
    ok3 &= abs(deg_h(X1, hy)/n - pair(X1, Yf, n)) < 1e-9
report("Def 7.21: flag degree homogeneous and superadditive on an apartment; pairing = degree of the tail function", ok3)
report("control: a submodular h breaks superadditivity (%d of 150)" % ctrl3, ctrl3 > 0)

def interp(X, Y, t):
    m, k = len(X[1]), len(Y[1])
    return apt_flag(X, Y, {(i, j): (1 - t)*X[1][i] + t*Y[1][j] for i in range(m) for j in range(k)})
ok4 = True; worst = -1e9
for _ in range(400):
    n = random.choice([3, 4]); X, Y, Z, X2, Y2 = (rand_flag(n) for _ in range(5)); t = rng.uniform(0, 1)
    M = interp(X, Y, t)
    lhs = d2(Z, M, n); rhs = (1 - t)*d2(Z, X, n) + t*d2(Z, Y, n) - t*(1 - t)*d2(X, Y, n)
    ok4 &= lhs <= rhs + 1e-9; worst = max(worst, lhs - rhs)
    ok4 &= np.sqrt(d2(interp(X, Y, t), interp(X2, Y2, t), n)) <= (1 - t)*np.sqrt(d2(X, X2, n)) + t*np.sqrt(d2(Y, Y2, n)) + 1e-9
report("CAT(0) comparison with a third flag in general position (max lhs - rhs %.3f) and the interpolation Lipschitz bound" % worst, ok4)

def specialize(F, Achain, n):
    """S(F) along the filtration V = A_1 > ... > A_{k+1} = 0, in coordinates adapted to A"""
    # adapted basis: blocks B_i with A_i = span(B_i, B_{i+1}, ...)
    blocks = []
    for i in range(len(Achain) - 1):
        lower = basis(list(Achain[i + 1])); blk = []
        for v in basis(list(Achain[i])):
            if len(basis(lower + blk + [v])) > len(lower) + len(blk): blk.append(v)
        blocks.append(blk)
    B = [v for blk in blocks for v in blk]
    coords = {}
    for c in range(2**n):
        v = 0
        for k in range(n):
            if c >> k & 1: v ^= B[k]
        coords[v] = c
    offs = np.cumsum([0] + [len(b) for b in blocks])
    def S_of(C):
        comps = []
        Cc = [coords[v] for v in C]
        for i in range(len(blocks)):
            lo_mask = (1 << offs[i]) - 1
            blk_mask = ((1 << offs[i + 1]) - 1) ^ lo_mask
            comps += [c & blk_mask for c in Cc if c & lo_mask == 0]
        return span(comps)
    ch, sc = F
    return ([S_of(C) for C in ch], sc)
ok5 = True
for _ in range(300):
    n = random.choice([3, 4]); X, Y = rand_flag(n), rand_flag(n); A = rand_chain(n); t = rng.uniform(0, 1)
    SX, SY = specialize(X, A, n), specialize(Y, A, n)
    ok5 &= all(dim(C) == dim(D) for C, D in zip(X[0], SX[0]))
    ok5 &= d2(SX, SY, n) <= d2(X, Y, n) + 1e-9
    lhs = d2(specialize(interp(X, Y, t), A, n), interp(SX, SY, t), n)
    ok5 &= lhs <= t*(1 - t)*(d2(X, Y, n) - d2(SX, SY, n)) + 1e-9
report("specialization: marginals kept, d contracts, interpolation defect <= t(1-t)(d^2 - d_S^2)", ok5)

n = 2; L1 = span([1]); L2 = span([2]); L3 = span([3]); V = full(2)
X = ([V, L1, ZERO], [0.0, 1.0]); Y = ([V, L2, ZERO], [0.0, 1.0])
A = [V, L3, ZERO]
ok6 = abs(d2(X, Y, 2) - 1) < 1e-12 and specialize(X, A, 2) == specialize(Y, A, 2) and d2(specialize(X, A, 2), specialize(Y, A, 2), 2) == 0
report("Example 7.23: three lines, d^2 = 1 and equal specializations along L3", ok6)

ok7 = True
for _ in range(300):
    n = random.choice([3, 4]); X, Y = rand_flag(n), rand_flag(n); c = rng.uniform(0, 3)
    W = random.choice([C for C in rand_chain(n) if C != ZERO])
    P = ([full(n), W, ZERO], [0.0, 1.0]) if W != full(n) else ([full(n), ZERO], [1.0])
    m, k = len(X[1]), len(P[1])
    XP = apt_flag(X, P, {(i, j): X[1][i] + c*P[1][j] for i in range(m) for j in range(k)})
    e = d2(XP, Y, n) - (c*c*norm2(P, n) + 2*c*(pair(P, X, n) - pair(P, Y, n)))
    ok7 &= -1e-9 <= e <= d2(X, Y, n) + 1e-9
report("d(X + cP, Y)^2 = c^2|P|^2 + 2c<P, X - Y> + e with 0 <= e <= d(X,Y)^2", ok7)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
