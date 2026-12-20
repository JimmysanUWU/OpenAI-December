#!/usr/bin/env python3
"""Round 66: RH §4.51 (passage to Busemann functions), the computable steps.

 G1. successive grades T_j = pr_{I_j}{z in T : pr_{I_h} z = 0, h < j} of a subspace for an ordered block
     partition of the rows: dimensions add up to dim T; for a tensor product with lexicographic blocks the
     grades are the products of the grades (exact linear algebra over F_p);
 G2. any projection with zero conditions on disjoint rows is such a grade (rows required to vanish first);
 G3. convolution with a stationary factor: E(Z+Y)^2 - EZ^2 = 2 EZ EY + EY^2, so after division by 2u only
     the cross term survives (Z ~ u * velocity);
 G4. clipping at +-Au/3 moves a displacement u X (finite second moment) by u eta(A), eta(A) -> 0;
     gaps between successive clipped and shifted blocks are >= Au/3 > 2B for large u;
 G5. strings missing a grade of proportion p have weight (1-p)^n -> 0.
"""
import itertools, math, random
random.seed(66)
P = 7
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

def rref(rows, ncols):
    M = [[x % P for x in r] for r in rows]; out = []; c0 = 0
    piv_cols = []
    r = 0
    for c in range(ncols):
        piv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], -1, P); M[r] = [x * inv % P for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [(x - f * y) % P for x, y in zip(M[i], M[r])]
        piv_cols.append(c); r += 1
    return [tuple(x) for x in M[:r]]
def span_eq(A, B, n): return rref(A, n) == rref(B, n)
def kernel(rows, ncols):
    """basis of {x : rows . x = 0}"""
    R = rref(rows, ncols) if rows else []
    pivs = []
    for r in R:
        pivs.append(next(i for i, x in enumerate(r) if x))
    free = [c for c in range(ncols) if c not in pivs]
    basis = []
    for f in free:
        v = [0] * ncols; v[f] = 1
        for r, pc in zip(R, pivs):
            v[pc] = (-r[f]) % P
        basis.append(v)
    return basis
def subspace_with_zero(T, ncols, zero_cols):
    """vectors in span(T) vanishing on zero_cols: solve combinations c with (c.T)[zero_cols] = 0"""
    if not T: return []
    k = len(T)
    eqs = [[T[i][col] for i in range(k)] for col in zero_cols]
    K = kernel(eqs, k) if eqs else [[1 if i == j else 0 for i in range(k)] for j in range(k)]
    return [[sum(c[i] * T[i][col] for i in range(k)) % P for col in range(ncols)] for c in K]
def grades(T, blocks, ncols):
    out = []
    for j, Ij in enumerate(blocks):
        zero = [c for h in range(j) for c in blocks[h]]
        S = subspace_with_zero(T, ncols, zero)
        proj = [[v[c] for c in Ij] for v in S]
        out.append(rref(proj, len(Ij)) if proj else [])
    return out
def kron_vec(a, b): return [x * y % P for x in a for y in b]

good_dim = good_prod = True
for trial in range(150):
    n1, n2 = random.randint(2, 5), random.randint(2, 4)
    T = rref([[random.randrange(P) for _ in range(n1)] for _ in range(random.randint(1, n1))], n1)
    U = rref([[random.randrange(P) for _ in range(n2)] for _ in range(random.randint(1, n2))], n2)
    # random ordered block partitions
    perm1 = list(range(n1)); random.shuffle(perm1); cut1 = sorted(random.sample(range(1, n1), random.randint(0, n1 - 1)))
    B1 = [perm1[a:b] for a, b in zip([0] + cut1, cut1 + [n1])]
    perm2 = list(range(n2)); random.shuffle(perm2); cut2 = sorted(random.sample(range(1, n2), random.randint(0, n2 - 1)))
    B2 = [perm2[a:b] for a, b in zip([0] + cut2, cut2 + [n2])]
    gT = grades(T, B1, n1); gU = grades(U, B2, n2)
    if sum(len(g) for g in gT) != len(T): good_dim = False
    # product: coordinates (a,b) -> a*n2+b; blocks B1[j] x B2[k], lexicographic
    TU = rref([kron_vec(a, b) for a in T for b in U], n1 * n2)
    blocks = [[a * n2 + b for a in I for b in J] for I in B1 for J in B2]
    gTU = grades(TU, blocks, n1 * n2)
    idx = 0
    for j, I in enumerate(B1):
        for k, J in enumerate(B2):
            # expected T_j (x) U_k in coordinates ordered as blocks[idx] = [(a,b) for a in I for b in J]
            exp = [kron_vec(x, y) for x in gT[j] for y in gU[k]]
            got = gTU[idx]
            if not span_eq(exp, got, len(I) * len(J)) if (exp or got) else False: good_prod = False
            idx += 1
check("G1: dimensions of successive grades add up to dim T (150 random subspaces over F_7)", good_dim)
check("G1: grades of T (x) U for lexicographic blocks are the products T_j (x) U_k", good_prod)
# control: non-lexicographic block order breaks the product formula in general
bad_found = False
for trial in range(300):
    n1, n2 = 3, 3
    T = rref([[random.randrange(P) for _ in range(n1)] for _ in range(2)], n1)
    U = rref([[random.randrange(P) for _ in range(n2)] for _ in range(2)], n2)
    B1 = [[0], [1], [2]]; B2 = [[0], [1], [2]]
    gT = grades(T, B1, 3); gU = grades(U, B2, 3)
    TU = rref([kron_vec(a, b) for a in T for b in U], 9)
    order = [(j, k) for j in range(3) for k in range(3)]; random.shuffle(order)
    blocks = [[j * 3 + k] for j, k in order]
    gTU = grades(TU, blocks, 9)
    for (j, k), g in zip(order, gTU):
        exp = [kron_vec(x, y) for x in gT[j] for y in gU[k]]
        if len(rref(exp, 1) if exp else []) != len(g): bad_found = True
    if bad_found: break
check("G1 control: a non-lexicographic order of the product blocks breaks the product formula", bad_found)

# G2
good = True
for _ in range(200):
    n = random.randint(3, 6)
    T = rref([[random.randrange(P) for _ in range(n)] for _ in range(random.randint(1, n))], n)
    Z = random.sample(range(n), random.randint(0, n - 2))
    rest = [c for c in range(n) if c not in Z]
    proj_rows = random.sample(rest, random.randint(1, len(rest)))
    direct = subspace_with_zero(T, n, Z)
    direct = rref([[v[c] for c in proj_rows] for v in direct], len(proj_rows)) if direct else []
    others = [c for c in rest if c not in proj_rows]
    blocks = ([Z] if Z else []) + [proj_rows] + ([others] if others else [])
    g = grades(T, blocks, n)[1 if Z else 0]
    if g != direct: good = False
check("G2: projection with zero conditions on disjoint rows = a grade (vanishing rows placed first)", good)

# G3
good = True
for _ in range(200):
    u = random.uniform(100, 10000); vz = random.uniform(-2, 2); my = random.uniform(-3, 3)
    nsamp = 20000
    Zs = [u * vz + random.gauss(0, math.sqrt(u)) for _ in range(nsamp)]
    Ys = [my + random.gauss(0, 1) for _ in range(nsamp)]
    EZ, EY = sum(Zs) / nsamp, sum(Ys) / nsamp
    lhs = sum((z + y) ** 2 for z, y in zip(Zs, Ys)) / nsamp - sum(z * z for z in Zs) / nsamp
    rhs = 2 * EZ * EY + sum(y * y for y in Ys) / nsamp
    # independence: identity holds up to sampling covariance
    if abs(lhs - rhs) > 0.05 * abs(rhs) + 5 * math.sqrt(u): good = False
    if _ < 5:
        pass
check("G3: E(Z+Y)^2 - EZ^2 = 2EZ EY + EY^2 for independent Z, Y (Monte Carlo)", good)
lim = [(2 * (u * 1.3) * 0.7 + 0.7 ** 2 + 1) / (2 * u) for u in [10, 1e3, 1e5]]
check("G3: after division by 2u only the cross term v_Z EY survives (%.4f -> %.4f)" % (lim[-1], 1.3 * 0.7),
      abs(lim[-1] - 0.91) < 1e-4)

# G4 clipping
def eta(A, n=200000):
    # X with finite second moment: Student-ish mixture
    tot = 0.0
    for _ in range(n):
        x = random.gauss(0, 1) * (3 if random.random() < 0.1 else 1)
        tot += max(0.0, abs(x) - A / 3)
    return tot / n
es = [eta(A, 50000) for A in [1, 3, 9, 27]]
check("G4: clipping error per unit time eta(A) -> 0 (%s)" % ["%.4f" % e for e in es],
      all(a > b for a, b in zip(es, es[1:])) and es[-1] < 1e-3)
B = 5.0; A = 30.0
check("G4: gap between successive shifted blocks jAu - Au/3 - ((j-1)Au + Au/3) = Au/3 > 2B once u > 6B/A",
      all(A * u / 3 > 2 * B for u in [6 * B / A + 0.01, 10, 100]))

# G5
check("G5: (1-p)^n -> 0", all((1 - p) ** 2000 < 1e-8 for p in [0.01, 0.1, 0.5]))
# G6 (Definition 4.141, §4.55): pairings of rays in a CAT(0) space (hyperboloid H^2; Euclidean control)
def hray(theta, s):
    return (math.cosh(s), math.sinh(s) * math.cos(theta), math.sinh(s) * math.sin(theta))
def hd(a, b):
    v = a[0] * b[0] - a[1] * b[1] - a[2] * b[2]
    return math.acosh(max(1.0, v))
good1 = good2 = True
for _ in range(300):
    th1, th2 = random.uniform(0, 2 * math.pi), random.uniform(0, 2 * math.pi)
    v1, v2 = random.uniform(0.2, 2), random.uniform(0.2, 2)      # speeds
    ts = [0.1 * k for k in range(1, 40)]
    ratios = [hd(hray(th1, v1 * t), hray(th2, v2 * t)) / t for t in ts]
    if any(a > b + 1e-9 for a, b in zip(ratios, ratios[1:])): good1 = False
    def pair(s, t):
        d = hd(hray(th1, v1 * s), hray(th2, v2 * t))
        return ((v1 * s) ** 2 + (v2 * t) ** 2 - d * d) / 2 / (s * t)
    for t in [0.5, 1.5, 3.0]:
        q = [pair(s, t) for s in [0.3 * k for k in range(1, 30)]]
        if any(a < b - 1e-9 for a, b in zip(q, q[1:])): good2 = False
check("G6: in H^2, d(x(t), m(t))/t is nondecreasing (convexity)", good1)
check("G6: in H^2, [x(s), m(t)]/(st) is nonincreasing in s (squared-distance convexity)", good2)
# Euclidean: the quotient is constant (= v1 v2 cos), equality case
good = True
for _ in range(100):
    th1, th2 = random.uniform(0, 6.3), random.uniform(0, 6.3)
    q = set()
    for s in [0.5, 1, 4]:
        for t in [0.5, 2, 7]:
            x = (s * math.cos(th1), s * math.sin(th1)); m = (t * math.cos(th2), t * math.sin(th2))
            q.add(round((s * s + t * t - math.dist(x, m) ** 2) / 2 / (s * t), 9))
    if len(q) != 1: good = False
check("G6: in R^2 the quotient is constant (equality case of the monotonicity)", good)
# the diagonal limit agrees with the formula 1/2(|x(1)|^2 + |m(1)|^2 - lim d^2/t^2)
th1, th2, v1, v2 = 0.3, 2.0, 1.0, 1.5
t = 30.0
diag = ((v1 * t) ** 2 + (v2 * t) ** 2 - hd(hray(th1, v1 * t), hray(th2, v2 * t)) ** 2) / 2 / t ** 2
form = 0.5 * (v1 ** 2 + v2 ** 2 - (hd(hray(th1, v1 * t), hray(th2, v2 * t)) / t) ** 2)
check("G6: <x,m>_inf via the diagonal = 1/2(|x(1)|^2+|m(1)|^2 - lim d^2/t^2) (%.4f, H^2 limit -v1 v2 = %.2f)"
      % (diag, -v1 * v2), abs(diag - form) < 1e-12 and abs(diag + v1 * v2) < 0.1)

print("ALL PASS" if ok else "SOME FAIL")
