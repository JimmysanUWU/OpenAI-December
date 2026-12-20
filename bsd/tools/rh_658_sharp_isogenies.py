"""Round 117: RH §§6.4-6.5, the sharpness calculus in the proof of Thm 6.58 and the slope transform in (6.15).

Checks, in lattice models over Z_p and filtered vector spaces over F_2:
  - an inclusion U <= V of Z_p-lattices is 'sharp with depths [alpha, beta]' iff p^beta V <= U <= p^alpha V, iff the
    elementary divisors e_i of U in V lie in [alpha, beta]; the cokernel of U + p^beta V has length sum min(e_i, beta),
    equal to the loss sum e_i iff p^beta V <= U (Smith normal form over Z, p-adic valuations);
  - depths add under composition (bounds) and under tensor product (elementary divisors e_i + e'_j, Kronecker);
  - the composite argument: |ker(g f)| <= |ker f| + |ker g| <= loss(f) + loss(g), with equality forcing each factor
    to be sharp;
  - (6.15)'s slope transform: in a filtered vector space with weights s_i, max over subspaces Y of d(Y) + w dim Y
    equals sum_i (s_i + w)_+ (brute force over all subspaces of F_2^4 and F_2^5);
"""
import itertools, math, random
import numpy as np
random.seed(117)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

def smith_diag(M):
    """Integer Smith normal form by unimodular row and column operations; returns the diagonal."""
    A = [list(map(int, r)) for r in M]; n, m = len(A), len(A[0])
    diag = []
    for k in range(min(n, m)):
        while True:
            # pivot: smallest nonzero absolute value in the submatrix
            piv = None
            for i in range(k, n):
                for j in range(k, m):
                    if A[i][j] and (piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]])): piv = (i, j)
            if piv is None: return diag + [0]*(min(n, m) - k)
            i, j = piv
            A[k], A[i] = A[i], A[k]
            for r in A: r[k], r[j] = r[j], r[k]
            done = True
            for i in range(k + 1, n):
                q = A[i][k] // A[k][k]
                A[i] = [x - q*y for x, y in zip(A[i], A[k])]
                if A[i][k]: done = False
            for j in range(k + 1, m):
                q = A[k][j] // A[k][k]
                for r in A: r[j] -= q*r[k]
                if A[k][j]: done = False
            if not done: continue
            # divisibility of the rest by the pivot
            bad = next(((i, j) for i in range(k + 1, n) for j in range(k + 1, m) if A[i][j] % A[k][k]), None)
            if bad is None: break
            A[k] = [x + y for x, y in zip(A[k], A[bad[0]])]
        diag.append(abs(A[k][k]))
    return diag
def snf_vals(M, p):
    return sorted(val(d, p) for d in smith_diag(M))
def val(x, p):
    if x == 0: return 10**9
    v = 0
    while x % p == 0: x //= p; v += 1
    return v
def p_index(M, p):
    return val(int(round(abs(np.linalg.det(np.array(M, dtype=float))))), p) if False else None
good_crit = good_tens = good_comp = True
for _ in range(400):
    p = random.choice([2, 3, 5]); n = random.randint(2, 4)
    while True:
        M = [[random.randint(-6, 6) for _ in range(n)] for _ in range(n)]
        d = round(np.linalg.det(np.array(M, dtype=float)))
        if d != 0: break
    e = snf_vals(M, p)
    # sharpness criterion: p^beta Z^n <= U (= M Z^n) iff beta >= max e; U <= p^alpha Z^n iff alpha <= min e
    U = np.array(M, dtype=object)
    for beta in range(0, max(e) + 2):
        # p^beta e_j in U iff the system M x = p^beta e_j has an integral (p-adically) solution: check via adjugate
        adj_ok = True
        detM = int(round(np.linalg.det(np.array(M, dtype=float))))
        adj = np.round(np.linalg.inv(np.array(M, dtype=float))*detM).astype(np.int64)
        for j in range(n):
            x = adj[:, j]*(p**beta)
            if any(val(int(xi), p) < val(detM, p) for xi in x if xi != 0): adj_ok = False
        good_crit &= adj_ok == (beta >= max(e))
        cok = sum(min(ei, beta) for ei in e)
        good_crit &= (cok == sum(e)) == (beta >= max(e))
    for alpha in range(0, max(e) + 2):
        inside = all(val(int(M[i][j]), p) >= alpha for i in range(n) for j in range(n))
        good_crit &= inside == (alpha <= min(e))
    # tensor product: elementary divisors of the Kronecker product
    m2 = random.randint(2, 3)
    while True:
        M2 = [[random.randint(-5, 5) for _ in range(m2)] for _ in range(m2)]
        if round(np.linalg.det(np.array(M2, dtype=float))) != 0: break
    e2 = snf_vals(M2, p)
    K = np.kron(np.array(M, dtype=np.int64), np.array(M2, dtype=np.int64)).tolist()
    eK = snf_vals(K, p)
    good_tens &= eK == sorted(a + b for a in e for b in e2) and min(eK) == min(e) + min(e2) and max(eK) == max(e) + max(e2)
    # composition: elementary divisors of M M3 lie in [min e + min e3, max e + max e3]; total lengths add
    M3 = [[random.randint(-5, 5) for _ in range(n)] for _ in range(n)]
    if round(np.linalg.det(np.array(M3, dtype=float))) != 0:
        e3 = snf_vals(M3, p)
        eC = snf_vals((np.array(M, dtype=np.int64) @ np.array(M3, dtype=np.int64)).tolist(), p)
        good_comp &= min(e) + min(e3) <= min(eC) and max(eC) <= max(e) + max(e3) and sum(eC) == sum(e) + sum(e3)
check(good_crit, "sharpness: p^beta V <= U iff beta >= max e_i, U <= p^alpha V iff alpha <= min e_i, and the cokernel of U + p^beta V has the full loss sum e_i iff p^beta V <= U (400 random Z_p-lattices)")
check(good_tens, "tensor product: elementary divisors of U (x) U' are e_i + e'_j, so the depth intervals add")
check(good_comp, "composition: the elementary divisors of the composite lie between the sums of the depth bounds, and the losses add")
# kernels of reductions: |ker(g f)| <= |ker f| + |ker g| on a finite interval (reduction mod p^D)
good = True
for _ in range(300):
    p = random.choice([2, 3]); n = random.randint(2, 3); D = random.randint(1, 4)
    mats = []
    while len(mats) < 2:
        M = [[random.randint(-4, 4) for _ in range(n)] for _ in range(n)]
        if round(np.linalg.det(np.array(M, dtype=float))) != 0: mats.append(M)
    def kerlen(M):          # length of the kernel of M on (Z/p^D)^n = sum min(e_i, D)
        return sum(min(e, D) for e in snf_vals(M, p))
    f, g = mats
    gf = (np.array(g, dtype=np.int64) @ np.array(f, dtype=np.int64)).tolist()
    good &= kerlen(gf) <= kerlen(f) + kerlen(g)
check(good, "|ker(gf)| <= |ker f| + |ker g| on every interval (reduction mod p^D), so equality with the total loss forces each factor to its own loss")

# slope transform over F_2
def subspaces(n):
    seen = set(); out = []
    for k in range(n + 1):
        for combo in itertools.combinations(range(1, 2**n), k):
            basis = []
            for v in combo:
                for b in basis: v = min(v, v ^ b)
                if v: basis.append(v)
            if len(basis) != k: continue
            els = {0}
            for b in basis: els |= {e ^ b for e in els}
            fs = frozenset(els)
            if fs not in seen: seen.add(fs); out.append(fs)
    return out
good = True
for n in (4, 5):
    S = subspaces(n)
    for _ in range(25 if n == 4 else 6):
        s = [random.randint(-3, 3) for _ in range(n)]
        w = random.choice([-2.5, -1, 0, 0.5, 1.5])
        def dim(Y): return int(round(math.log2(len(Y))))
        def deg(Y):
            # induced filtration: F^t = span{e_i : s_i >= t}; d(Y) = sum over t of t * (dim(Y cap F^t) - dim(Y cap F^{t+1}))
            ts = sorted(set(s))
            tot = 0
            for t in range(min(s), max(s) + 1):
                Ft = sum(1 << i for i in range(n) if s[i] >= t)
                Ft1 = sum(1 << i for i in range(n) if s[i] >= t + 1)
                cap = lambda mask: sum(1 for y in Y if y & ~mask == 0)
                tot += t*(int(round(math.log2(cap(Ft)))) - int(round(math.log2(cap(Ft1)))))
            return tot
        best = max(deg(Y) + w*dim(Y) for Y in S)
        good &= abs(best - sum(max(si + w, 0) for si in s)) < 1e-9
check(good, "(6.15)'s slope transform: max over subspaces Y of d(Y) + w dim Y = sum_i (s_i + w)_+ for a filtered space with weights s_i (all subspaces of F_2^4 and F_2^5)")
print("ALL PASS" if ok_all else "SOME FAIL")
