#!/usr/bin/env python3
"""Round 89: Sha paper §27.3, Lemma 27.8 (counting by the last digit), Example 27.9 and the fill-up step of
Def 27.10 / (27.9), in an honest linear model over F_p.

Model: digits are coordinates (length delta = 1 unit each, lengths are dimensions). For a subspace
S of F^l containing 0, X[w] = {v in F^w : the zero-padded sequence ...0 v 0... has every length-l window in S}.
Such families have the block property exactly (Def 27.7). G_t is the span of the copies of X[t] on all blocks of
t consecutive digits inside width T."""
import random, sys, itertools
random.seed(89)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c

p = 3
def rank(rows):
    rows = [r[:] for r in rows if any(r)]
    r = 0; ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] % p), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], p-2, p); rows[r] = [x*inv % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]; rows[i] = [(a - f*b) % p for a, b in zip(rows[i], rows[r])]
        r += 1
    return r
def nullspace(A, n):
    """basis of {v in F_p^n : A v = 0}"""
    if not A: return [[int(i == j) for j in range(n)] for i in range(n)]
    M = [r[:] for r in A]; piv_cols = []; r = 0
    for c in range(n):
        piv = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]; inv = pow(M[r][c], p-2, p); M[r] = [x*inv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]; M[i] = [(a - f*b) % p for a, b in zip(M[i], M[r])]
        piv_cols.append(c); r += 1
    free = [c for c in range(n) if c not in piv_cols]
    basis = []
    for fc in free:
        v = [0]*n; v[fc] = 1
        for i, pc in enumerate(piv_cols): v[pc] = (-M[i][fc]) % p
        basis.append(v)
    return basis
def family(constraints, l):
    """constraints: list of vectors c in F^l (window must satisfy c.window = 0). Returns X(w) basis."""
    cache = {}
    def X(w):
        if w in cache: return cache[w]
        if w <= 0: cache[w] = []; return []
        rows = []
        # windows of the zero-padded sequence that meet v: start positions s from -(l-1) to w-1
        for s in range(-(l - 1), w):
            for c in constraints:
                row = [0]*w
                for j in range(l):
                    pos = s + j
                    if 0 <= pos < w: row[pos] = c[j] % p
                if any(row): rows.append(row)
        cache[w] = nullspace(rows, w); return cache[w]
    return X
def G(X, t, T):
    rows = []
    for start in range(0, T - t + 1):
        for v in X(t):
            rows.append([0]*start + v + [0]*(T - t - start))
    return rank(rows) if rows else 0
def block_property(X, w):
    for t in range(1, w + 1):
        for start in range(0, w - t + 1):
            # vectors of X[w] supported on [start, start+t) : intersect X[w] with the coordinate subspace
            Xw = X(w)
            # dimension of {v in span X(w) : v_i = 0 outside block}
            if not Xw: continue
            outside = [i for i in range(w) if not (start <= i < start + t)]
            # solve for combinations of basis vectors vanishing outside
            A = [[Xw[b][i] for b in range(len(Xw))] for i in outside]
            comb = nullspace(A, len(Xw)) if outside else [[int(i == j) for j in range(len(Xw))] for i in range(len(Xw))]
            inter = [[sum(c[b]*Xw[b][i] for b in range(len(Xw))) % p for i in range(w)] for c in comb]
            copy = [[0]*start + v + [0]*(w - t - start) for v in X(t)]
            if rank(inter) != len(X(t)) or rank(inter + copy) != len(X(t)): return False
    return True

T = 14
nfam = 0; bp_ok = True; f276 = True; f277 = True; fill_ok = True; fill_ctrl = False
for trial in range(25):
    l = random.randrange(2, 5)
    nc = random.randrange(1, l)
    cons = [[random.randrange(p) for _ in range(l)] for _ in range(nc)]
    X = family(cons, l)
    x = lambda w: len(X(w))
    bp_ok &= block_property(X, 6)
    nfam += 1
    for t in range(1, T + 1):
        lhs = G(X, t, T)
        rhs = x(t) + (T - t)*(x(t) - x(t - 1))
        f276 &= lhs == rhs
    for R in range(1, T + 1):
        s = sum(G(X, t, T) for t in range(1, R + 1)) / T
        f277 &= abs(s - x(R)) <= 2*R*x(R)/T + 1e-12
    # fill-up step of Def 27.10: if x is affine on [t-1, T], then G_t(X) = X[T]
    for t in range(1, T + 1):
        aff = all(x(w + 1) - x(w) == x(t) - x(t - 1) for w in range(t - 1, T))
        full = G(X, t, T) == x(T)
        if aff: fill_ok &= full
        elif not full: fill_ctrl = True
check(bp_ok, f"window-constraint families over F_3 have the block property (Def 27.7), {nfam} random families")
check(f276, "(27.6): l(G_t) = x(t) + (T - t)(x(t) - x(t - delta))/delta for every t <= T (T = 14 digits)")
check(f277, "(27.7): |(delta/T) sum_{t<=R} l(G_t) - x(R)| <= 2R x(R)/T for every R")
check(fill_ok, "Def 27.10 step: when x is affine from t - delta on, the join of the translates is all of X[T] "
      "(G_t(K_t) = K_t[T])")
# Example 27.9: one relation (sum zero) on any consecutive coordinates
X = lambda w: nullspace([[1]*w], w) if w > 0 else []
x = lambda w: len(X(w))
check(all(x(j) == j - 1 for j in range(1, 10)), "Example 27.9: x(j delta) = (j - 1) delta")
fill_ctrl |= G(X, 1, T) < x(T) and not all(x(w + 1) - x(w) == x(1) - x(0) for w in range(0, T))
check(fill_ctrl, "control: in Example 27.9 at t = delta, x is not affine from 0 and the join (zero) is a proper "
      "subspace of X[T]; this is why Def 27.10 adjoins the reference cuts one mesh step late")
check(G(X, 2, T) == T - 1 and G(X, 1, T) == 0 and x(T) == T - 1,
      "Example 27.9: for t = 2 delta the join is the whole sum-zero space (T - delta), for t = delta it is zero")
check(block_property(X, 7), "Example 27.9 family (not of window type) has the block property, checked directly")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
