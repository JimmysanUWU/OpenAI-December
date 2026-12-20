"""Round 108: ATG §10.3 ("Restoring the degree"), where cube exclusion in dimension k + 1 enters the induction
of Thm 5.8 above the plane, via Nov24 Prop 11.2 / Lemma 11.3 (the strict Grassmannian inequality).

Checks on the Grassmannians G(m, 2m) over F_2 (m = 2, 3 by brute force; m = 4, 8 through the
intersection numbers of the Grassmann graph, verified against brute force for m = 2, 3):
  - the quadrilateral K + R_i + S_j has sides at Grassmann distances r, s and diagonals at r + s;
  - GL(2m, F_2) is transitive on ordered pairs with a given sum dimension (orbit count = number of distances);
  - B_{r+s} <= B_r + B_s and B_r <= r B_1 for random maps into metric trees (CAT(0)) and into Hilbert space;
  - control: the l1 (Hamming) map U -> 1_U violates B_m <= m B_1, so the quadrilateral inequality (CAT(0))
    is what the lemma needs;
  - the sharp Hilbert-space constant max B_m/B_1 over all maps, from the Bose-Mesner eigenvalues, and whether
    B_m = m B_1 is attained there (if it is, the lemma's equality argument says the image contains a cube,
    which Hilbert space has, so no contradiction either way).
"""
import itertools, math, random
import numpy as np
random.seed(108); rng = np.random.default_rng(108)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

def rank2(vecs):
    basis = []
    for v in vecs:
        for b in basis: v = min(v, v ^ b)
        if v: basis.append(v)
    return len(basis)
def span(vecs):
    els = {0}
    for v in vecs:
        if v not in els: els |= {e ^ v for e in els}
    return frozenset(els)
def subspaces(m, n):
    seen = set(); out = []
    for combo in itertools.combinations(range(1, 2**n), m):
        if rank2(combo) == m:
            S = span(combo)
            if S not in seen: seen.add(S); out.append(S)
    return out
def gdist(U, V, m):
    return m - int(round(math.log2(len(U & V))))

data = {}
for m in (2, 3):
    G = subspaces(m, 2*m)
    N = len(G)
    D = np.array([[gdist(U, V, m) for V in G] for U in G])
    data[m] = (G, D)
    print(f"G({m},{2*m}) over F_2: {N} subspaces")
qbin = lambda n, k, q=2: round(math.prod((q**(n - i) - 1)/(q**(i + 1) - 1) for i in range(k)))
check(len(data[2][0]) == qbin(4, 2) and len(data[3][0]) == qbin(6, 3), "subspace counts match the Gaussian binomials [4,2]_2 = 35, [6,3]_2 = 1395")

# quadrilateral distances
good = True
for m in (2, 3):
    n = 2*m
    for r in range(1, m):
        for s in range(1, m - r + 1):
            for _ in range(20):
                while True:
                    cols = [random.randrange(1, 2**n) for _ in range(m + r + s)]
                    if rank2(cols) == m + r + s: break
                K = cols[:m - r - s]; R0 = cols[m - r - s:m - s]; R1 = cols[m - s:m - s + r]
                S0 = cols[m - s + r:m + r]; S1 = cols[m + r:m + r + s]
                V = {(i, j): span(K + [R0, R1][i] + [S0, S1][j]) for i in (0, 1) for j in (0, 1)}
                good &= all(len(x) == 2**m for x in V.values())
                good &= gdist(V[0, 0], V[1, 0], m) == r and gdist(V[0, 0], V[0, 1], m) == s
                good &= gdist(V[0, 0], V[1, 1], m) == r + s and gdist(V[1, 0], V[0, 1], m) == r + s
check(good, "quadrilateral K + R_i + S_j: sides at Grassmann distances r and s, both diagonals at r + s (m = 2, 3, all r, s)")

# transitivity: orbits of GL on ordered pairs, by random group elements acting (union-find on pairs) for m = 2
G, D = data[2]
idx = {U: i for i, U in enumerate(G)}
def apply(Mcols, U):          # Mcols: images of basis vectors e_0..e_{n-1}
    out = set()
    for u in U:
        v = 0
        for bit in range(4):
            if u >> bit & 1: v ^= Mcols[bit]
        out.add(v)
    return frozenset(out)
parent = {}
def find(x):
    while parent.get(x, x) != x: x = parent[x]
    return x
gens = []
while len(gens) < 6:
    cols = [random.randrange(1, 16) for _ in range(4)]
    if rank2(cols) == 4: gens.append(cols)
for g in gens:
    for a in range(len(G)):
        for b in range(len(G)):
            x, y = (a, b), (idx[apply(g, G[a])], idx[apply(g, G[b])])
            rx, ry = find(x), find(y)
            if rx != ry: parent[rx] = ry
orbits = {}
for a in range(len(G)):
    for b in range(len(G)):
        orbits.setdefault(find((a, b)), set()).add(D[a, b])
check(len(orbits) == 3 and all(len(v) == 1 for v in orbits.values()), "GL(4, F_2) has exactly one orbit on ordered pairs of 2-planes at each Grassmann distance 0, 1, 2 (so averaging the quadrilateral over the group gives B_{r+s} <= B_r + B_s)")

def Bs(Dmat, X2):             # X2: matrix of squared image distances; B_r = mean over pairs at Grassmann distance r
    return {r: X2[Dmat == r].mean() for r in range(1, Dmat.max() + 1)}
def tree_metric(Nv, Npts):
    # random weighted tree on Nv nodes, points assigned to random nodes; distances via BFS
    par = [None] + [random.randrange(i) for i in range(1, Nv)]
    w = [0] + [random.choice([random.uniform(0, 1), random.uniform(0, 10), 1.0]) for _ in range(1, Nv)]
    depth = [0.0]*Nv; anc = [[i] for i in range(Nv)]
    for i in range(1, Nv):
        depth[i] = depth[par[i]] + w[i]; anc[i] = anc[par[i]] + [i]
    def dist(a, b):
        sa = set(anc[a]); lca = max((x for x in anc[b] if x in sa), key=lambda x: depth[x])
        return depth[a] + depth[b] - 2*depth[lca]
    nodes = [random.randrange(Nv) for _ in range(Npts)]
    M = np.array([[dist(nodes[i], nodes[j]) for j in range(Npts)] for i in range(Npts)])
    return M
good_tree = good_hilb = True; worst = 0
for m in (2, 3):
    G, D = data[m]; N = len(G)
    trials = 300 if m == 2 else 12
    for _ in range(trials):
        M = tree_metric(random.randint(2, 12), N)
        B = Bs(D, M**2)
        if B[1] > 0:
            worst = max(worst, max(B[r]/(r*B[1]) for r in B))
            good_tree &= all(B[r] <= r*B[1] + 1e-9 for r in B)
            good_tree &= all(B[r + s] <= B[r] + B[s] + 1e-9 for r in B for s in B if r + s <= m)
        X = rng.normal(size=(N, 5))*rng.uniform(0, 3, size=(1, 5))
        if random.random() < .5:               # smooth-ish maps: functions of the subspace's vectors
            feats = np.array([[sum(1 for u in U if u >> b & 1) for b in range(2*m)] for U in G], float)
            X = feats @ rng.normal(size=(2*m, 4))
        X2 = ((X[:, None, :] - X[None, :, :])**2).sum(-1)
        B = Bs(D, X2)
        good_hilb &= all(B[r] <= r*B[1] + 1e-9 for r in B)
check(good_tree, f"random maps into weighted metric trees (CAT(0)): B_r <= r B_1 and B_(r+s) <= B_r + B_s on G(2,4) and G(3,6) (worst B_r/(r B_1) = {worst:.3f})")
check(good_hilb, "random and structured maps into Hilbert space: B_r <= r B_1 on G(2,4) and G(3,6)")
# control: Hamming (l1) map U -> indicator of U as a subset of F_2^{2m}
good = True
for m in (2, 3):
    G, D = data[m]
    X2 = np.array([[len(U ^ V) for V in G] for U in G], float)**2   # squared l1 distance of indicator vectors
    B = Bs(D, X2)
    good &= B[m] > m*B[1]
    print(f"   control m = {m}: l1 map gives B_m/B_1 = {B[m]/B[1]:.3f} > m = {m}")
check(good, "control: the l1 (Hamming) map U -> 1_U violates B_m <= m B_1 (l1 is not CAT(0)), so the quadrilateral inequality is what is used")

# sharp Hilbert constant via the association scheme
def intersection_numbers(n, d, q=2):
    br = lambda x: (q**x - 1)//(q - 1)
    b = [q**(2*i + 1)*br(d - i)*br(n - d - i) for i in range(d)]
    c = [0] + [br(i)**2 for i in range(1, d + 1)]
    k = b[0]
    a = [k - (b[i] if i < d else 0) - c[i] for i in range(d + 1)]
    return b, c, a, k
def scheme_eigs(n, d):
    b, c, a, k = intersection_numbers(n, d)
    L = np.zeros((d + 1, d + 1))
    for i in range(d + 1):
        L[i, i] = a[i]
        if i > 0: L[i - 1, i] = b[i - 1]
        if i < d: L[i + 1, i] = c[i + 1]
    th = sorted(np.linalg.eigvals(L).real, reverse=True)
    P = []
    for t in th:            # v_0 = 1, v_1 = t, t v_i = b_{i-1} v_{i-1} + a_i v_i + c_{i+1} v_{i+1}
        v = [1.0, t]
        for i in range(1, d):
            v.append((t*v[i] - a[i]*v[i] - b[i - 1]*v[i - 1])/c[i + 1])
        P.append(v)
    kk = [1.0]
    for i in range(d): kk.append(kk[-1]*b[i]/c[i + 1])
    return np.array(P), np.array(kk)
good = True
for m in (2, 3):
    G, D = data[m]
    A1 = (D == 1).astype(float)
    ev = sorted(np.linalg.eigvalsh(A1), reverse=True)
    P, kk = scheme_eigs(2*m, m)
    distinct = sorted(set(round(x, 6) for x in ev), reverse=True)
    good &= all(abs(a_ - b_) < 1e-6 for a_, b_ in zip(distinct, sorted(P[:, 1], reverse=True)))
    good &= all(abs(kk[r] - (D[0] == r).sum()) < 1e-6 for r in range(m + 1))
check(good, "intersection numbers b_i = q^{2i+1}[d-i][n-d-i], c_i = [i]^2 reproduce the brute-force spectra and valencies of G(2,4), G(3,6)")
for m in (2, 3, 4, 8):
    P, kk = scheme_eigs(2*m, m)
    ratios = [(1 - P[j, m]/kk[m])/(1 - P[j, 1]/kk[1]) for j in range(1, m + 1)]
    sharp = max(ratios)
    rr = [max((1 - P[j, r]/kk[r])/(1 - P[j, 1]/kk[1]) for j in range(1, m + 1)) for r in range(1, m + 1)]
    check(sharp <= m + 1e-9 and all(rr[r - 1] <= r + 1e-9 for r in range(1, m + 1)),
          f"G({m},{2*m}): sharp Hilbert constants max B_r/B_1 = " + ", ".join(f"{x:.3f}" for x in rr) + f" (<= r); B_m = m B_1 {'is' if abs(sharp - m) < 1e-9 else 'is not'} attained in Hilbert space")
print("ALL PASS" if ok_all else "SOME FAIL")
