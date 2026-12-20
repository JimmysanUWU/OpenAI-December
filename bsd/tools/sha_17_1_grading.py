"""Round 185: Sha §17.1.3 and §17.1.6 (Thm 17.5's distance identity, Def 17.9 grading, Example 17.10,
binary meets, costs of graded flags) on the subspace lattice of F_2^(2k) = A + B, k = 2, 3.
Subspaces are stored as sets of vectors (bitmasks); length = log2 of the size (dimension).
Checks:
 1. packing distance: for direct sums, d(U1+U2, V1+V2) = d(U1,V1) + d(U2,V2) (so the normalized
    distance at a parent is the lane-weighted mean of the children's), d = |U+V| - |U cap V|.
 2. grading children pr_A U and U cap B: |U| = |pr_A U| + |U cap B|.
 3. children of U cap V lie in the intersections of children; so |U cap V| <= |pr U cap pr V| + |U cap V cap B|
    and grading contracts d(U,V) = |U| + |V| - 2|U cap V| on average.
 4. Example 17.10: diagonal and first summand of A + A meet in 0, both grade to (A, 0), the distance
    drops from 2|A| (in absolute units) to 0.
 5. binary meet deficits: max(def U, def V) <= |X| - |X cap U cap V| <= def U + def V.
 6. two flags: grading keeps inclusions at one splitting; the averaged leaf table has the same
    marginals and joint upper tails at least the root's, so the squared and absolute costs of the
    leaves average to at most the root's (Delta x Delta y >= 0). Control: decreasing weights reverse it.
"""
import itertools, random
random.seed(185)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1

def span(vecs):
    S = {0}
    for v in vecs: S |= {s ^ v for s in S}
    return frozenset(S)
def dim(S): return len(S).bit_length() - 1
def rand_sub(n, d=None):
    if d is None: d = random.randint(0, n)
    while True:
        S = span(random.sample(range(1, 2**n), d) if d else [])
        if dim(S) == d: return S
def plus(U, V): return span(list(U) + list(V))
def cap(U, V): return U & V
def dist(U, V): return dim(plus(U, V)) - dim(cap(U, V))
def d2(U, V): return dim(U) + dim(V) - 2*dim(cap(U, V))

ok = [True]*6; ctrl = 0; strict = 0
for k in (2, 3):
    n = 2*k; maskA = ((1 << k) - 1) << k; maskB = (1 << k) - 1     # A = high k bits, B = low k bits
    def prA(U): return frozenset(u & maskA for u in U)
    def capB(U): return frozenset(u for u in U if u & maskA == 0)
    for _ in range(300):
        U, V, X = rand_sub(n), rand_sub(n), rand_sub(n)
        # 1. direct sums on two blocks
        U1, V1 = rand_sub(k), rand_sub(k); U2, V2 = rand_sub(k), rand_sub(k)
        sh = lambda S: frozenset(s << k for s in S)
        DU = plus(sh(U1), U2); DV = plus(sh(V1), V2)
        ok[0] &= dist(DU, DV) == dist(U1, V1) + dist(U2, V2)
        # 2.
        ok[1] &= dim(U) == dim(prA(U)) + dim(capB(U))
        # 3.
        W = cap(U, V)
        ok[2] &= prA(W) <= (prA(U) & prA(V)) and capB(W) <= (capB(U) & capB(V))
        ok[2] &= dim(W) <= dim(prA(U) & prA(V)) + dim(capB(U) & capB(V))
        leaf = d2(prA(U), prA(V)) + d2(capB(U), capB(V))
        ok[2] &= leaf <= d2(U, V); strict += leaf < d2(U, V)
        # 5.
        defU, defV = dim(X) - dim(cap(X, U)), dim(X) - dim(cap(X, V))
        dm = dim(X) - dim(cap(X, cap(U, V)))
        ok[4] &= max(defU, defV) <= dm <= defU + defV
    # 4. Example 17.10 in A + A with A = F_2^k: diagonal {(a,a)} and first summand {(a,0)}
    diag = frozenset((a << k) | a for a in range(2**k)); first = frozenset(a << k for a in range(2**k))
    ok[3] &= dim(cap(diag, first)) == 0 and prA(diag) == prA(first) == frozenset(a << k for a in range(2**k)) \
        and dim(capB(diag)) == dim(capB(first)) == 0 and d2(diag, first) == 2*k \
        and d2(prA(diag), prA(first)) + d2(capB(diag), capB(first)) == 0
    # 6. two flags
    for _ in range(200):
        def flag():
            m = random.randint(2, 4); chain = [frozenset(range(2**n))]
            for _ in range(m - 1):
                cur = chain[-1]
                basis = random.sample(sorted(cur - {0}), max(0, dim(cur) - random.randint(1, 2))) if dim(cur) else []
                S = span(basis)
                chain.append(S)
            chain.append(frozenset({0}))
            return chain
        F, G = flag(), flag()
        # inclusions kept by grading at one splitting
        okinc = all(prA(F[i + 1]) <= prA(F[i]) and capB(F[i + 1]) <= capB(F[i]) for i in range(len(F) - 1))
        ok[5] &= okinc
        def table(F, G, f): return [[dim(f(F[i]) & f(G[j])) if f else dim(F[i] & G[j]) for j in range(len(G))] for i in range(len(F))]
        Hr = table(F, G, None); Ha = table(F, G, prA); Hb = table(F, G, capB)
        x = sorted(random.uniform(-3, 3) for _ in range(len(F)))
        y = sorted(random.uniform(-3, 3) for _ in range(len(G)))
        def cost(H, p):
            c = 0
            for i in range(len(F) - 1):
                for j in range(len(G) - 1):
                    m = H[i][j] - H[i + 1][j] - H[i][j + 1] + H[i + 1][j + 1]
                    c += m*abs(x[i] - y[j])**p
            return c
        # flags include the whole space at index 0 and {0} at the end; masses on drops i -> i+1
        margins = all(Hr[i][0] == Ha[i][0] + Hb[i][0] for i in range(len(F))) and \
                  all(Hr[0][j] == Ha[0][j] + Hb[0][j] for j in range(len(G)))
        tails = all(Hr[i][j] <= Ha[i][j] + Hb[i][j] for i in range(len(F)) for j in range(len(G)))
        ok[5] &= margins and tails
        ok[5] &= cost(Ha, 2) + cost(Hb, 2) <= cost(Hr, 2) + 1e-9 and cost(Ha, 1) + cost(Hb, 1) <= cost(Hr, 1) + 1e-9
        # control: anti-sorted weights reverse the comparison when tails grow strictly
        y2 = sorted(y, reverse=True)
        def cost2(H):
            return sum((H[i][j] - H[i + 1][j] - H[i][j + 1] + H[i + 1][j + 1])*(x[i] - y2[j])**2
                       for i in range(len(F) - 1) for j in range(len(G) - 1))
        ctrl += cost2(Ha) + cost2(Hb) > cost2(Hr) + 1e-9
names = ["packing distance is additive on direct sums", "grading keeps length", "children of a meet lie in meets of children; grading contracts distance",
         "Example 17.10", "binary meet deficit bounds", "two flags: marginals kept, tails grow, both costs drop"]
for i, nm in enumerate(names): check(nm, ok[i])
check("grading is strictly contracting in some cases", strict > 0, f"{strict}/600")
check("control: reversed weights make the graded cost larger somewhere", ctrl > 0, f"{ctrl}/400")
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
