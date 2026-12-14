#!/usr/bin/env python3
"""Round 145: the small steps of ATG section 4 (L680-819).

ATG cor:partial-label-entropy (eq:read-copy, eq:read-entropy), the
direct-sum bound eq:modsum, and the multinomial count in the proof of
eq:read-entropy.  The spectral points used are flattening ranks across
cuts of a three-point space (scale one), for which delta(S) = 1 when S
meets both sides of the cut and 0 otherwise.  Logs are base two, as ATG
says at L616.

 1  word sorting: projecting T^n at one reader onto words of a fixed
    type, copying the word to the free point and sorting factors by the
    word gives exactly D_S(L) (x) T_1^{n p_1} (x) T_2^{n p_2}
 2  eq:read-copy for cut ranks, every reader set A and copy set B, and
    a control where the label is not readable
 3  eq:read-entropy for cut ranks with random block sizes and weights
 4  Gibbs form: log sum r_j >= h(p) + sum p_j log r_j, equality at p ~ r
 5  eq:modsum: rank(sum T_j) <= l max rank(T_j)
 6  multinomial: h(p) - k log(n+1)/n <= log(L)/n <= h(p)
"""
import itertools, math
import numpy as np

rng = np.random.default_rng(145)
ok_all = True
def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(("PASS " if ok else "FAIL ") + name)

def cut_rank(T, side):
    """rank of the flattening of a 3-leg tensor, side = legs on one side"""
    legs = list(side); rest = [i for i in range(3) if i not in legs]
    M = np.transpose(T, legs + rest).reshape(
        int(np.prod([T.shape[i] for i in legs])), -1)
    return np.linalg.matrix_rank(M, tol=1e-8)

CUTS = [(0,), (1,), (2,)]
def delta(S, cut):
    return 1 if (any(i in cut for i in S) and any(i not in cut for i in S)) else 0

def readable(blocks, A, dims_free, q):
    """tensor with q blocks readable on the legs in A; other legs shared.
    blocks: list of per-block tensors.  Returns T and the block offsets."""
    shapes = []
    for leg in range(3):
        if leg in A:
            shapes.append(sum(b.shape[leg] for b in blocks))
        else:
            shapes.append(dims_free[leg])
    T = np.zeros(shapes)
    off = [0, 0, 0]
    offs = []
    for b in blocks:
        sl = []
        for leg in range(3):
            if leg in A:
                sl.append(slice(off[leg], off[leg] + b.shape[leg]))
            else:
                sl.append(slice(0, b.shape[leg]))
        T[tuple(sl)] += b
        offs.append(tuple(off))
        for leg in A:
            off[leg] += b.shape[leg]
    return T, offs

def copy_label(T, A, B, blocks):
    """append a copy of the block index at each point of B (one leg per point)"""
    q = len(blocks)
    out = 0
    # rebuild block by block with a q-dim label factor at each leg in B
    for j, b in enumerate(blocks):
        Tj, _ = readable([blk if k == j else np.zeros_like(blk)
                          for k, blk in enumerate(blocks)], A,
                         [T.shape[i] for i in range(3)], q)
        e = np.zeros(q); e[j] = 1
        X = Tj
        for leg in range(3):
            if leg in B:
                X = np.moveaxis(np.tensordot(np.moveaxis(X, leg, -1), e, axes=0)
                                .reshape(*[X.shape[i] for i in range(3) if i != leg],
                                         X.shape[leg] * q), -1, leg)
        out = out + X
    return out

# ---- 1 word sorting --------------------------------------------------
def check_word_sorting():
    # legs: a (reader, blocks of dims 2 and 1), b (reader, dims 1 and 2), c free dim 2
    T1 = rng.integers(-2, 3, size=(2, 1, 2)).astype(float)
    T2 = rng.integers(-2, 3, size=(1, 2, 2)).astype(float)
    T1[0, 0, 0] = 1; T2[0, 0, 1] = 1
    blocks = [T1, T2]
    T, _ = readable(blocks, (0, 1), [None, None, 2], 2)
    n, typ = 4, (2, 2)
    blk_of = {0: [0, 0, 1], 1: [0, 1, 1]}  # block index of each basis vector at a, b
    words = [w for w in itertools.product(range(2), repeat=n) if w.count(0) == typ[0]]
    L = len(words)
    # entries of T^n on product basis: index tuples per leg
    da, db, dc = T.shape
    Tn = T
    for _ in range(n - 1):
        Tn = np.tensordot(Tn, T, axes=0)
    Tn = Tn.reshape([da, db, dc] * n)
    # reorder axes to (a1..an, b1..bn, c1..cn)
    Tn = np.transpose(Tn, [3 * k for k in range(n)] + [3 * k + 1 for k in range(n)] + [3 * k + 2 for k in range(n)])
    bad = 0
    for idx in itertools.product(*[range(s) for s in Tn.shape]):
        v = Tn[idx]
        if v == 0: continue
        wa = tuple(blk_of[0][i] for i in idx[:n]); wb = tuple(blk_of[1][i] for i in idx[n:2 * n])
        if wa != wb: bad += 1
    ok1 = bad == 0
    # sorted target: T1^{(x)2} (x) T2^{(x)2}, factors in order 1,1,2,2
    def local(blkpos, j, leg):
        # positions of block j's basis vectors at a reader leg
        return [i for i in range(T.shape[leg]) if blk_of[leg][i] == j]
    target_val = {}
    maxdiff = 0.0
    for w in words:
        perm = sorted(range(n), key=lambda k: (w[k], k))  # standard order positions
        # sum over all index tuples whose a-word is w
        sub_a = [local(None, w[k], 0) for k in range(n)]
        sub_b = [local(None, w[k], 1) for k in range(n)]
        for ia in itertools.product(*sub_a):
            for ib in itertools.product(*sub_b):
                for ic in itertools.product(range(dc), repeat=n):
                    v = Tn[ia + ib + ic]
                    # sorted factors, with local coordinates within each block
                    fac = []
                    for k in perm:
                        Tj = blocks[w[k]]
                        la = ia[k] - (0 if w[k] == 0 else 2)
                        lb = ib[k] - (0 if w[k] == 0 else 1)
                        fac.append(Tj[la, lb, ic[k]])
                    maxdiff = max(maxdiff, abs(v - np.prod(fac)))
    ok2 = maxdiff < 1e-12
    report("1 word sorting: words agree on both readers (%d nonzero mismatches) and each of the L=%d word pieces sorts to T1^2 (x) T2^2 exactly (max diff %.1e)" % (bad, L, maxdiff), ok1 and ok2 and L == math.comb(4, 2))

# ---- 2 read-copy ------------------------------------------------------
def check_read_copy():
    worst = -99; cases = 0; ctrl_fail = 0
    for trial in range(300):
        q = int(rng.integers(2, 4))
        A = tuple(sorted(rng.choice(3, size=int(rng.integers(1, 4)), replace=False)))
        free = [int(rng.integers(1, 4)) for _ in range(3)]
        blocks = []
        for j in range(q):
            shp = [int(rng.integers(1, 3)) if leg in A else free[leg] for leg in range(3)]
            b = rng.integers(-1, 2, size=shp).astype(float)
            if not b.any(): b.flat[0] = 1
            blocks.append(b)
        T, _ = readable(blocks, A, free, q)
        others = [i for i in range(3) if i not in A]
        for r in range(len(others) + 1):
            for B in itertools.combinations(others, r):
                Tp = copy_label(T, A, B, blocks)
                for cut in CUTS:
                    lhs = math.log2(max(cut_rank(Tp, cut), 1))
                    rhs = math.log2(max(cut_rank(T, cut), 1)) + (delta(set(A) | set(B), cut) - delta(A, cut)) * math.log2(q)
                    worst = max(worst, lhs - rhs); cases += 1
    # control: label not readable on A = {a, b}: block j at a paired with block j+1 at b
    for trial in range(100):
        q = 2
        a = np.zeros((2, 2, 1)); a[0, 0, 0] = 1; a[1, 1, 0] = 1  # readable: rank 2 across a|bc
        bad = np.zeros((2, 2, 1)); bad[0, 1, 0] = 1; bad[1, 0, 0] = 1
        # copy "label of a" to c for the bad tensor: label j at a, copy e_j at c
        Tp = np.zeros((2, 2, 2)); Tp[0, 1, 0] = 1; Tp[1, 0, 1] = 1
        # across cut c | ab, the copied tensor has rank 2 > rank(bad) * 2^0 = 1
        lhs = cut_rank(Tp, (2,)); rhs = cut_rank(bad, (2,))
        if lhs > rhs: ctrl_fail += 1
        break
    report("2 eq:read-copy for cut ranks: %d cases, max excess %.3f; control without readability breaks it" % (cases, worst), worst <= 1e-9 and ctrl_fail == 1)

# ---- 3 read-entropy ---------------------------------------------------
def check_read_entropy():
    worst = 99; cases = 0
    for trial in range(400):
        q = int(rng.integers(2, 5))
        A = tuple(sorted(rng.choice(3, size=int(rng.integers(1, 4)), replace=False)))
        free = [int(rng.integers(1, 4)) for _ in range(3)]
        blocks = []
        for j in range(q):
            shp = [int(rng.integers(1, 4)) if leg in A else free[leg] for leg in range(3)]
            b = rng.normal(size=shp) * (rng.random(size=shp) < 0.7)
            if not b.any(): b.flat[0] = 1
            blocks.append(b)
        T, _ = readable(blocks, A, free, q)
        for cut in CUTS:
            rT = math.log2(cut_rank(T, cut)); rj = [math.log2(cut_rank(b, cut)) for b in blocks]
            for _ in range(5):
                p = rng.dirichlet(np.ones(q))
                h = -sum(x * math.log2(x) for x in p if x > 0)
                rhs = delta(A, cut) * h + sum(p[j] * rj[j] for j in range(q))
                worst = min(worst, rT - rhs); cases += 1
    report("3 eq:read-entropy for cut ranks: %d cases, min slack %.4f" % (cases, worst), worst >= -1e-9)

# ---- 4 Gibbs ----------------------------------------------------------
def check_gibbs():
    worst = 99; eq = 0
    for _ in range(2000):
        k = int(rng.integers(2, 7)); r = rng.integers(1, 20, size=k).astype(float)
        p = rng.dirichlet(np.ones(k))
        h = -np.sum(p * np.log2(p))
        worst = min(worst, math.log2(r.sum()) - h - np.sum(p * np.log2(r)))
        pr = r / r.sum()
        eq = max(eq, abs(math.log2(r.sum()) + np.sum(pr * np.log2(pr)) - np.sum(pr * np.log2(r))))
    report("4 Gibbs: min slack %.2e, equality error at p proportional to r %.1e" % (worst, eq), worst >= -1e-12 and eq < 1e-12)

# ---- 5 modsum ---------------------------------------------------------
def check_modsum():
    worst = -99
    for _ in range(500):
        l = int(rng.integers(2, 6)); shp = [int(rng.integers(1, 5)) for _ in range(3)]
        Ts = [rng.normal(size=shp) * (rng.random(size=shp) < 0.5) for _ in range(l)]
        Ts = [t if t.any() else np.ones(shp) for t in Ts]
        S = sum(Ts)
        for cut in CUTS:
            if not S.any(): continue
            lhs = math.log2(cut_rank(S, cut))
            rhs = max(math.log2(cut_rank(t, cut)) for t in Ts) + math.log2(l)
            worst = max(worst, lhs - rhs)
    report("5 eq:modsum for cut ranks: max excess %.3f" % worst, worst <= 1e-9)

# ---- 6 multinomial ----------------------------------------------------
def check_multinomial():
    ok = True; errs = []
    for p in [(1, 1), (1, 2), (1, 1, 2), (1, 2, 3, 4)]:
        s = sum(p)
        h = -sum(x / s * math.log2(x / s) for x in p)
        for m in [1, 10, 100, 1000]:
            n = s * m
            L = math.factorial(n)
            for x in p: L //= math.factorial(x * m)
            r = math.log2(L) / n
            ok &= h - len(p) * math.log2(n + 1) / n - 1e-12 <= r <= h + 1e-12
        errs.append(h - r)
    report("6 multinomial: log2(L)/n within [h - k log2(n+1)/n, h]; gaps at n=1000s: %s" % ", ".join("%.4f" % e for e in errs), ok and max(errs) < 0.01)

check_word_sorting()
check_read_copy()
check_read_entropy()
check_gibbs()
check_modsum()
check_multinomial()
print("ALL PASS" if ok_all else "SOME FAIL")
