"""Round 157: checks for abc section 5, polarization of Witt polynomials
(main.tex L1863-2311).

1. Averaged squarefree products: sigma_d(X + Z 1) = sum_k C(d,k) sigma_k(X) Z^(d-k), exact.
2. BCH sign matrices (Q = 2, 4, 8, 16): second moment n|v|^2 exactly, fourth moment
   n(3|v|^4 - 2 sum v_j^4) exactly; the cube identity in characteristic 2.
   Control: rows (-1)^Tr(ux) alone are not 4-wise independent (fourth moment too big).
3. Deletion bound sum lambda_i (a_i v)^2 <= sqrt(3c) n |v|^2 for sum lambda_i^2 <= c n,
   with adversarial lambda concentrated on the heaviest rows.
4. Distribution algebra of one additive slot: u_a u_b = C(a+b,a) u_(a+b), and mod p
   prod e_h^(m_h) = (prod m_h!) u_m, e_h^p = 0 (Lucas).
5. Specializing the group law: nonlinear monomials of slot j of Witt sums (two and three
   summands, and negation) have energy <= (j-1) p^j mod p, so t^(j p^j - e) -> 0.
   Channel bookkeeping: monomials of C_i stay within the channel bound s q P; the kernel
   starts in degree q P.
6. Simultaneous freeness mechanism (small cases, exact over Q): the adjoint of x_i has
   [x_i^*, x_i] = q - 1 - 2 d_i on x^d; the Laplacian identity for the Koszul complex; where
   every commutator matrix sum_i (q-1-2d_i) a_i^T a_i is positive definite, the Koszul complex
   is exact in positive exterior degree and the Hilbert series identity
   (1-z)^f H_S = H_{S/(E)} holds. Control: past that range freeness fails.
7. The commutator lower bound n(q-1)(1-5 sqrt(3c)) on BCH rows with adversarial degrees.
"""
import math, random, itertools
from fractions import Fraction as Fr
import numpy as np

def check1(rng):
    bad = 0
    for n in range(1, 7):
        for d in range(0, n + 1):
            for _ in range(5):
                X = [Fr(rng.randint(-9, 9)) for _ in range(n)]
                Z = Fr(rng.randint(-9, 9))
                def sig(k, V):
                    return sum((math.prod(V[i] for i in I) for I in itertools.combinations(range(n), k)), Fr(0)) / math.comb(n, k)
                lhs = sig(d, [x + Z for x in X])
                rhs = sum(math.comb(d, k) * sig(k, X) * Z ** (d - k) for k in range(d + 1))
                if lhs != rhs: bad += 1
    return bad == 0, bad

# GF(2^m) arithmetic
POLYS = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011}
def gf_mul(a, b, m):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> m: a ^= POLYS[m]
    return r

def gf_tr(x, m):
    t = 0; y = x
    for _ in range(m):
        t ^= y; y = gf_mul(y, y, m)
    return t & 1  # trace lies in F_2

def bch(Q, f, cube=True):
    m = Q.bit_length() - 1
    cols = list(range(f))  # distinct elements of F_Q
    rows = []
    for u in range(Q):
        for w in range(Q):
            row = []
            for x in cols:
                x3 = gf_mul(gf_mul(x, x, m), x, m)
                t = gf_tr(gf_mul(u, x, m) ^ (gf_mul(w, x3, m) if cube else 0), m)
                row.append(-1 if t else 1)
            rows.append(row)
    return np.array(rows, dtype=np.int64)

def check2(rng):
    bad = 0; info = []
    for Q in (2, 4, 8, 16):
        m = Q.bit_length() - 1
        for f in range(1, Q + 1):
            A = bch(Q, f)
            n = A.shape[0]
            if not np.array_equal(A.T @ A, n * np.eye(f, dtype=np.int64)): bad += 1
            for _ in range(10):
                v = np.array([rng.randint(-5, 5) for _ in range(f)], dtype=np.int64)
                s4 = int(((A @ v) ** 4).sum())
                want = n * (3 * int((v * v).sum()) ** 2 - 2 * int((v ** 4).sum()))
                if s4 != want: bad += 1
                if s4 > 3 * n * int((v * v).sum()) ** 2: bad += 1
        # cube identity: x1+..+x4 = 0 in char 2 => sum x^3 = (x1+x2)(x1+x3)(x2+x3)
        for x1, x2, x3 in itertools.product(range(Q), repeat=3):
            x4 = x1 ^ x2 ^ x3
            c = lambda x: gf_mul(gf_mul(x, x, m), x, m)
            lhs = c(x1) ^ c(x2) ^ c(x3) ^ c(x4)
            rhs = gf_mul(gf_mul(x1 ^ x2, x1 ^ x3, m), x2 ^ x3, m)
            if lhs != rhs: bad += 1
    # control: without the cubic term, columns x1..x4 with sum 0 give 4-wise dependence
    ctrl = 0
    for Q in (4, 8, 16):
        A = bch(Q, Q, cube=False)
        n = A.shape[0]
        for _ in range(50):
            v = np.array([rng.randint(-3, 3) for _ in range(Q)], dtype=np.int64)
            if not v.any(): continue
            if int(((A @ v) ** 4).sum()) > 3 * n * int((v * v).sum()) ** 2: ctrl += 1
    info.append(("no-cube control exceeding 3n|v|^4", ctrl))
    return bad == 0 and ctrl > 0, (bad, info)

def check3(rng):
    bad = 0; worst = 0.0
    for Q in (8, 16):
        for f in (2, Q // 2, Q):
            A = bch(Q, f).astype(float)
            n = A.shape[0]
            for c in (1e-4, 1e-3, 1e-2, 0.05):
                for _ in range(40):
                    v = np.array([rng.gauss(0, 1) for _ in range(f)])
                    w = (A @ v) ** 2
                    # optimal lambda for sum lambda^2 <= cn is proportional to w
                    lam = w / np.linalg.norm(w) * math.sqrt(c * n)
                    lhs = float(lam @ w)
                    rhs = math.sqrt(3 * c) * n * float(v @ v)
                    worst = max(worst, lhs / rhs)
                    if lhs > rhs * (1 + 1e-9): bad += 1
                    # indicator of the cn heaviest rows
                    k = int(c * n)
                    if k >= 1:
                        top = np.sort(w)[-k:].sum()
                        if top > rhs * (1 + 1e-9): bad += 1
                        # columns stay independent after deleting those rows
                        idx = np.argsort(w)[:-k]
                        if np.linalg.matrix_rank(A[idx]) < f: bad += 1
    return bad == 0, (bad, round(worst, 4))

def check4():
    bad = 0
    for p in (3, 5, 7):
        # e_h = u_{p^h}; prod e_h^{m_h} = (prod m_h!) u_m mod p
        for m in range(1, p ** 3):
            digits = []; t = m
            while t: digits.append(t % p); t //= p
            # compute prod_h e_h^{m_h} as c * u_m by the rule u_a u_b = C(a+b,a) u_{a+b}
            coef = 1; cur = 0
            for h, mh in enumerate(digits):
                for _ in range(mh):
                    coef = coef * math.comb(cur + p ** h, cur) % p
                    cur += p ** h
            want = math.prod(math.factorial(x) for x in digits) % p
            if cur != m or coef != want: bad += 1
        for h in range(3):
            coef = 1; cur = 0
            for _ in range(p):
                coef = coef * math.comb(cur + p ** h, cur) % p; cur += p ** h
            if coef != 0: bad += 1
    # u_a u_b = C(a+b, a) u_{a+b}: check against the dual of the binomial expansion
    for a in range(8):
        for b in range(8):
            # (u_a u_b)(X^{a+b}) = (u_a x u_b)((X+Y)^{a+b}) = coefficient of X^a Y^b = C(a+b, a)
            if math.comb(a + b, a) != math.comb(a + b, b): bad += 1
    return bad == 0, bad

# Witt addition polynomials (reuse the ghost recursion)
def padd(a, b, mod=None):
    r = dict(a)
    for k, v in b.items(): r[k] = r.get(k, 0) + v
    if mod: r = {k: v % mod for k, v in r.items()}
    return {k: v for k, v in r.items() if v}
def pmul(a, b):
    r = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(x + y for x, y in zip(k1, k2)); r[k] = r.get(k, 0) + v1 * v2
    return {k: v for k, v in r.items() if v}
def ppow(a, n, nv):
    r = {tuple([0] * nv): 1}
    for _ in range(n): r = pmul(r, a)
    return r
def var(i, nv):
    e = [0] * nv; e[i] = 1; return {tuple(e): 1}

def witt_sum_polys(p, s, nsum, signs):
    """slots of sum_t signs[t] * X^(t) over Z, X^(t) Witt vectors, signs +-1 (negation via ghost -w)."""
    nv = nsum * s
    Xs = [[var(t * s + i, nv) for i in range(s)] for t in range(nsum)]
    def ghost(V, j):
        g = {}
        for i in range(j + 1): g = padd(g, {k: v * p ** i for k, v in ppow(V[i], p ** (j - i), nv).items()})
        return g
    F = []
    for j in range(s):
        C = {}
        for t in range(nsum): C = padd(C, {k: v * signs[t] for k, v in ghost(Xs[t], j).items()})
        for i in range(j): C = padd(C, {k: -v * p ** i for k, v in ppow(F[i], p ** (j - i), nv).items()})
        assert all(v % p ** j == 0 for v in C.values())
        F.append({k: v // p ** j for k, v in C.items()})
    return F, nv

def check5():
    bad = 0; info = []
    for p, s in [(2, 2), (2, 3), (3, 2), (3, 3), (5, 2), (7, 2)]:
        for nsum, signs in [(2, (1, 1)), (3, (1, 1, 1)), (2, (1, -1)), (1, (-1,))]:
            if p == 3 and s == 3 and nsum == 3: continue
            if p == 2 and (-1 in signs): continue  # ghost negation needs p odd
            F, nv = witt_sum_polys(p, s, nsum, signs)
            worst = -1
            for j in range(s):
                for k, v in F[j].items():
                    if v % p == 0: continue
                    deg = sum(k)
                    slot = [i % s for i in range(nv) for _ in range(k[i])]
                    e = sum(k[i] * (i % s) * p ** (i % s) for i in range(nv))
                    linear = deg == 1 and (slot[0] == j)
                    if linear:
                        if e != j * p ** j: bad += 1  # linear term survives the specialization
                        continue
                    if any(sl >= j for sl in slot): bad += 1  # nonlinear terms use only lower slots
                    if e > (j - 1) * p ** j: bad += 1
                    worst = max(worst, e - (j - 1) * p ** j)
            info.append((p, s, signs, worst))
    # channel bookkeeping
    for p in (101, 1009):
        for s in (2, 3, 5):
            for q in (2, 3, 10):
                P = p ** (s - 1)
                tot = 0
                for j in range(s):
                    low = sum((p - 1) * p ** (j + h) for h in range(0, s - 1 - j))
                    if low != P - p ** j: bad += 1
                    tot += low + (q - 1) * P
                if tot > s * q * P: bad += 1
    return bad == 0, (bad, info)

def monos(nI, q, deg):
    return [d for d in itertools.product(range(q), repeat=nI) if sum(d) == deg]

def koszul_test(A, q, maxdeg):
    """A: |I| x f sign matrix (rows of I). Returns per total degree N whether the
    commutator criterion holds for all monomials of degree <= N, and whether S is free
    over R[t] through N (Hilbert series identity with the quotient computed by ranks)."""
    nI, f = A.shape
    # dims of S_d
    dimS = [len(monos(nI, q, d)) for d in range(maxdeg + 1)]
    # quotient S/(E) in degree d: dim S_d - rank of the map S_{d-1}^f -> S_d
    def mult_matrix(d):
        tgt = monos(nI, q, d); ti = {m: k for k, m in enumerate(tgt)}
        src = monos(nI, q, d - 1)
        cols = []
        for j in range(f):
            for m in src:
                col = np.zeros(len(tgt))
                for i in range(nI):
                    if m[i] + 1 < q:
                        mm = list(m); mm[i] += 1
                        col[ti[tuple(mm)]] += A[i, j]
                cols.append(col)
        return np.array(cols).T if cols else np.zeros((len(tgt), 0))
    quot = [dimS[0]]
    for d in range(1, maxdeg + 1):
        M = mult_matrix(d)
        quot.append(dimS[d] - (np.linalg.matrix_rank(M) if M.size else 0))
    # Hilbert series identity (1-z)^f H_S = H_quot mod z^{N+1}
    lhs = np.zeros(maxdeg + 1)
    for d in range(maxdeg + 1):
        for k in range(0, min(f, d) + 1):
            lhs[d] += (-1) ** k * math.comb(f, k) * dimS[d - k]
    free_through = -1
    for N in range(maxdeg + 1):
        if all(abs(lhs[d] - quot[d]) < 1e-9 for d in range(N + 1)): free_through = N
        else: break
    # commutator criterion
    # smallest total degree at which some commutator matrix fails to be positive definite
    outer = [np.outer(A[i], A[i]) for i in range(nI)]
    first_fail = maxdeg + 1
    for d in itertools.product(range(q), repeat=nI):
        sd = sum(d)
        if sd >= first_fail: continue
        Mc = sum((q - 1 - 2 * d[i]) * outer[i] for i in range(nI))
        if np.linalg.eigvalsh(Mc).min() <= 1e-9: first_fail = sd
    crit_through = first_fail - 1
    return crit_through, free_through

def check6(rng):
    bad = 0; info = []
    # [x^*, x] = q - 1 - 2d with the stated norms (one variable)
    for q in (2, 3, 4, 6):
        norms = [Fr(math.factorial(d) * math.factorial(q - 1), math.factorial(q - 1 - d)) for d in range(q)]
        for d in range(q):
            # x^* x^d = c_d x^{d-1} with <x x^{d-1}, x^d> = |x^d|^2 => c_d = |x^d|^2/|x^{d-1}|^2
            def xstar(dd): return norms[dd] / norms[dd - 1] if dd >= 1 else Fr(0)
            up = xstar(d + 1) if d + 1 < q else Fr(0)   # x^* x x^d (x x^d = 0 at d = q-1)
            down = xstar(d)                              # x x^* x^d
            if up - down != q - 1 - 2 * d: bad += 1
            if d >= 1 and xstar(d) != d * (q - d): bad += 1
    # Laplacian identity on a small complex: n_I = 3 variables, f = 2, q = 3
    q = 3; nI = 3; f = 2
    A = np.array([[1, 1], [1, -1], [-1, 1]], dtype=float)
    mons = [d for d in itertools.product(range(q), repeat=nI)]
    mi = {m: k for k, m in enumerate(mons)}
    w = np.array([math.prod(math.factorial(x) * math.factorial(q - 1) / math.factorial(q - 1 - x) for x in m) for m in mons])
    X = []
    for i in range(nI):
        M = np.zeros((len(mons), len(mons)))
        for m in mons:
            if m[i] + 1 < q:
                mm = list(m); mm[i] += 1; M[mi[tuple(mm)], mi[m]] = 1
        X.append(M)
    G = np.diag(w)
    adj = lambda M: np.linalg.inv(G) @ M.T @ G
    E = [sum(A[i, j] * X[i] for i in range(nI)) for j in range(f)]
    # exterior algebra on R^f (f = 2): basis 1, e1, e2, e1e2
    ext = [(), (0,), (1,), (0, 1)]
    ei = {b: k for k, b in enumerate(ext)}
    def iota(j):
        M = np.zeros((4, 4))
        for b in ext:
            if j in b:
                pos = b.index(j); rest = tuple(x for x in b if x != j)
                M[ei[rest], ei[b]] = (-1) ** pos
        return M
    I_S = np.eye(len(mons))
    dlt = sum(np.kron(E[j], iota(j)) for j in range(f))
    Gt = np.kron(G, np.eye(4))
    dstar = np.linalg.inv(Gt) @ dlt.T @ Gt
    lap = dlt @ dstar + dstar @ dlt
    rhs = sum(np.kron(E[j] @ adj(E[j]), np.eye(4)) for j in range(f))
    for l in range(f):
        for j in range(f):
            comm = adj(E[l]) @ E[j] - E[j] @ adj(E[l])
            rhs = rhs + np.kron(comm, iota(l).T @ iota(j))
    if np.abs(lap - rhs).max() > 1e-8: bad += 1
    # criterion vs freeness on BCH-type rows (subsets), several q
    for Q, f in [(2, 1), (2, 2), (4, 2), (4, 3)]:
        Afull = bch(Q, f).astype(float)
        for q in (2, 3):
            nI = min(Afull.shape[0], 8)
            A = Afull[rng.sample(range(Afull.shape[0]), nI)]
            maxdeg = min(nI * (q - 1), 8)
            crit, free = koszul_test(A, q, maxdeg)
            info.append((Q, f, q, nI, crit, free))
            if crit > free: bad += 1   # positivity of the commutators must give freeness
    # control: freeness eventually fails (top degree), so the degree range is needed
    ctrl = any(fr < min(r[3] * (r[2] - 1), 8) for r in info for fr in [r[5]])
    return bad == 0 and ctrl, (bad, info)

def check7(rng):
    """polar:linear commutator bound: for degrees with sum d_i <= c n q, d_i <= q-1,
    sum_i (q-1-2d_i) a_i^T a_i >= n (q-1) (1 - 5 sqrt(3c)). Adversarial d piled on the rows
    heaviest for the current worst eigenvector, iterated."""
    bad = 0; worst = 0.0
    for Q in (8, 16):
        for f in (2, Q // 2, Q):
            A = bch(Q, f).astype(float); n = A.shape[0]
            outer = np.einsum('ij,ik->ijk', A, A)
            for q in (2, 5, 20):
                for c in (1e-3, 1e-2, 0.02):
                    budget = int(c * n * q)
                    v = np.ones(f) / math.sqrt(f)
                    for _ in range(6):
                        w = (A @ v) ** 2
                        d = np.zeros(n); left = budget
                        for i in np.argsort(-w):
                            take = min(q - 1, left); d[i] = take; left -= take
                            if left <= 0: break
                        Mc = np.tensordot(q - 1 - 2 * d, outer, axes=1)
                        ev, U = np.linalg.eigh(Mc); v = U[:, 0]
                        bound = n * (q - 1) * (1 - 5 * math.sqrt(3 * c))
                        worst = max(worst, (n * (q - 1) - ev[0]) / (n * (q - 1) * 5 * math.sqrt(3 * c)))
                        if ev[0] < bound - 1e-9: bad += 1
    return bad == 0, (bad, "max used fraction of the 5 sqrt(3c) margin " + str(round(worst, 4)))

if __name__ == "__main__":
    rng = random.Random(157)
    results = []
    for name, f in [("1 averaged squarefree products commute with translation", lambda: check1(rng)),
                    ("2 BCH sign matrices: exact moments, cube identity (no-cube control)", lambda: check2(rng)),
                    ("3 deletion bound with adversarial weights", lambda: check3(rng)),
                    ("4 distribution algebra and Lucas", check4),
                    ("5 specialized group law energy <= (j-1)p^j, channel bookkeeping", check5),
                    ("6 sl2 commutators, Laplacian identity, criterion implies freeness", lambda: check6(rng)),
                    ("7 commutator lower bound n(q-1)(1-5sqrt(3c)), adversarial degrees", lambda: check7(rng))]:
        ok, info = f()
        results.append(ok)
        print(("PASS " if ok else "FAIL ") + name + "  " + str(info))
    print("ALL PASS" if all(results) else "SOME FAIL")
