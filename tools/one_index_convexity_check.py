#!/usr/bin/env python3
"""Round 146: Nov 24 paper, prices.tex, Lemma 3.2 (lem:wire-one-index) and
Proposition 3.3 (prop:joint-convexity), the source of ATG's joint
convexity (spatial:lem:convexity) and so of every geodesic argument.

 1  exterior identity D_j L_i + L_i D_j = delta_ij I over the integers,
    every degree, Q = 2..6 (also mod 2)
 2  level ratios R+/R = (Q-b)/(b+1), R-/R = b/(Q-b+1) from the binomials,
    and with b = floor(Q^(1-s)) their Q-logs tend to +s and -s
 3  the two-term bound F_B^n (R+/R)^((1-u)t) + F_A^n (R-/R)^(ut), at the
    paper's level, has n-th root tending to F_A^(1-u) F_B^u; control: a
    middle level does not reach the geometric mean when s != 0
 4  splitting game: c midway halves the range of N0 - N1 in both children,
    children are entrywise below the parent, and interval bounds on the
    differences along every other coordinate are kept
 5  telescoping: a table whose coordinate differences each vary by at most
    eps is within r eps of an additive function
 6  end to end: after splitting, every leaf's product-law mean is at most
    the coupled mean of the ORIGINAL table plus 2 r eps; control: without
    splitting the product mean of a synchronized wire exceeds it
"""
import itertools, math, random
import numpy as np

rnd = random.Random(146)
ok_all = True
def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(("PASS " if ok else "FAIL ") + name)

# ---- 1 exterior identity ---------------------------------------------
def ext_ops(Q):
    basis = [s for b in range(Q + 1) for s in itertools.combinations(range(Q), b)]
    idx = {s: k for k, s in enumerate(basis)}
    N = len(basis)
    L = [np.zeros((N, N), dtype=np.int64) for _ in range(Q)]
    D = [np.zeros((N, N), dtype=np.int64) for _ in range(Q)]
    for s in basis:
        for i in range(Q):
            if i not in s:   # e_i ^ e_s: sign from moving e_i past smaller elements
                t = tuple(sorted(s + (i,)))
                sign = (-1) ** sum(1 for x in s if x < i)
                L[i][idx[t], idx[s]] = sign
            if i in s:       # contraction: (-1)^(position of i)
                a = s.index(i)
                t = s[:a] + s[a + 1:]
                D[i][idx[t], idx[s]] = (-1) ** a
    return L, D, N

def check_exterior():
    worst = 0
    for Q in range(2, 7):
        L, D, N = ext_ops(Q)
        I = np.eye(N, dtype=np.int64)
        for i in range(Q):
            for j in range(Q):
                M = D[j] @ L[i] + L[i] @ D[j] - (I if i == j else 0)
                worst = max(worst, int(np.abs(M).max()))
    report("1 exterior identity D_j L_i + L_i D_j = delta_ij I exact over Z for Q=2..6 (max entry error %d, so also mod 2)" % worst, worst == 0)

# ---- 2 level ratios ---------------------------------------------------
def check_ratios():
    ok = all(math.comb(Q, b + 1) * (b + 1) == math.comb(Q, b) * (Q - b) and
             math.comb(Q, b - 1) * (Q - b + 1) == math.comb(Q, b) * b
             for Q in range(2, 60) for b in range(1, Q))
    rows = []
    for s in [0.25, 0.5, 0.9, 1.0]:
        errs = []
        for e in [10, 40, 160, 640]:
            lnQ = e * math.log(2)            # Q = 2^e, never materialized
            b = math.floor(math.exp((1 - s) * lnQ))
            Q = 2 ** e
            rp = math.log((Q - b) / (b + 1)) / lnQ
            rm = math.log(b / (Q - b + 1)) / lnQ
            errs.append(max(abs(rp - s), abs(rm + s)))
        rows.append(errs)
        ok &= errs[-1] < errs[0] and errs[-1] < 0.01
    report("2 level ratios exact for Q<60; with b=floor(Q^(1-s)) the Q-log errors at Q=2^640 are %s" % ", ".join("%.4f" % r[-1] for r in rows), ok)

# ---- 3 two-term bound -------------------------------------------------
def log_terms(lFA, lFB, u, t, q, n, level):
    """natural logs of the two terms, at Q = q^n, level b"""
    lnQ = n * math.log(q)
    Q = q ** n
    b = level(Q, lnQ)
    lrp = math.log((Q - b) / (b + 1)); lrm = math.log(b / (Q - b + 1))
    return n * lFB + (1 - u) * t * lrp / math.log(2), n * lFA + u * t * lrm / math.log(2)

def check_two_term():
    worst_final = 0; ctrl = 0; cases = 0
    for _ in range(60):
        q = rnd.choice([2, 3, 5]); t = rnd.uniform(0.2, 2.0); u = rnd.uniform(0.05, 0.95)
        lFB = rnd.uniform(0, 3)
        # |s| <= 1 by the index-moving estimate: |log2 FA - log2 FB| <= t log2 q
        s = rnd.uniform(-1, 1)
        lFA = lFB + s * t * math.log(q)      # natural log of F_A
        lFBn = lFB
        geo = (1 - u) * lFA + u * lFB
        def paper(Q, lnQ, s=s):
            if s > 0:
                return max(1, math.floor(math.exp((1 - s) * lnQ)))
            if s < 0:
                return Q - max(1, math.floor(math.exp((1 + s) * lnQ)))
            return Q // 2
        res = []
        for n in [20, 80, 320]:
            a, b = log_terms(lFA, lFBn, u, t * math.log(2), q, n, paper)
            m = max(a, b); tot = m + math.log(math.exp(a - m) + math.exp(b - m))
            res.append(tot / n - geo)
        worst_final = max(worst_final, abs(res[-1])); cases += 1
        if abs(s) > 0.3:
            a, b = log_terms(lFA, lFBn, u, t * math.log(2), q, 320, lambda Q, lnQ: Q // 2)
            m = max(a, b); tot = m + math.log(math.exp(a - m) + math.exp(b - m))
            if tot / 320 - geo > 0.02: ctrl += 1
    report("3 two-term bound at the paper's level: n-th root within %.4f of F_A^(1-u) F_B^u (log) at n=320 in %d cases; control: a middle level stays above it in %d cases with |s|>0.3" % (worst_final, cases, ctrl), worst_final < 0.03 and ctrl > 0)

# ---- 4-6 splitting game ----------------------------------------------
def coord_diff(N, k):
    a = np.take(N, 0, axis=k); b = np.take(N, 1, axis=k)
    return a - b

def split(N, k):
    D = coord_diff(N, k)
    c = (D.max() + D.min()) / 2
    N0 = np.take(N, 0, axis=k); N1 = np.take(N, 1, axis=k)
    ch1 = np.stack([np.minimum(N0, N1 + c), N1], axis=k)
    ch2 = np.stack([N0, np.minimum(N1, N0 - c)], axis=k)
    return ch1, ch2, c

def check_splitting():
    ok = True; worst_width = 0
    for _ in range(300):
        r = rnd.randint(1, 4)
        N = np.array([rnd.uniform(-3, 3) for _ in range(2 ** r)]).reshape([2] * r)
        k = rnd.randrange(r)
        D = coord_diff(N, k); W = D.max() - D.min()
        ch1, ch2, c = split(N, k)
        for ch in (ch1, ch2):
            Dk = coord_diff(ch, k)
            worst_width = max(worst_width, (Dk.max() - Dk.min()) - W / 2)
            ok &= bool(np.all(ch <= N + 1e-12))
            for m in range(r):
                if m == k: continue
                Dp = coord_diff(N, m); Dc = coord_diff(ch, m)
                ok &= Dc.min() >= Dp.min() - 1e-12 and Dc.max() <= Dp.max() + 1e-12
    report("4 splitting: child range of N0-N1 at most half (excess %.1e), children entrywise below parent, other-coordinate bounds kept" % worst_width, ok and worst_width <= 1e-12)

def additive_fit(N):
    r = N.ndim
    x0 = (0,) * r
    best = np.zeros_like(N)
    for x in itertools.product((0, 1), repeat=r):
        v = N[x0]
        for k in range(r):
            if x[k]:
                y = tuple(0 if m != k else 1 for m in range(r))
                v += N[y] - N[x0]
        best[x] = v
    return best

def variation(N, k):
    D = coord_diff(N, k); return D.max() - D.min()

def check_telescope():
    worst = 0
    for _ in range(500):
        r = rnd.randint(1, 5); eps = rnd.uniform(0.01, 0.5)
        f = [(rnd.uniform(-2, 2), rnd.uniform(-2, 2)) for _ in range(r)]
        N = np.zeros([2] * r)
        for x in itertools.product((0, 1), repeat=r):
            N[x] = sum(f[k][x[k]] for k in range(r)) + rnd.uniform(0, eps / 2)
        vmax = max(variation(N, k) for k in range(r))
        A = additive_fit(N)
        worst = max(worst, np.abs(N - A).max() - r * vmax)
    report("5 telescoping: |table - additive fit| <= r * (max variation) (excess %.1e)" % worst, worst <= 1e-12)

def means(N, t, coupling):
    r = N.ndim
    prod = 0.0
    for x in itertools.product((0, 1), repeat=r):
        p = 1.0
        for k in range(r): p *= t[k] if x[k] else 1 - t[k]
        prod += p * N[x]
    coup = sum(w * N[x] for x, w in coupling.items())
    return prod, coup

def random_coupling(t):
    # a random law on {0,1}^r with marginals t: mixture of comonotone and product
    r = len(t); lam = rnd.random()
    law = {}
    for x in itertools.product((0, 1), repeat=r):
        p = 1.0
        for k in range(r): p *= t[k] if x[k] else 1 - t[k]
        law[x] = (1 - lam) * p
    U = sorted(set([0.0, 1.0] + [1 - tk for tk in t]))
    for a, b in zip(U, U[1:]):
        x = tuple(1 if (a + b) / 2 > 1 - t[k] else 0 for k in range(r))
        law[x] = law.get(x, 0) + lam * (b - a)
    return law

def leaves(N, eps):
    out = [N]; done = []
    while out:
        T = out.pop()
        ks = [k for k in range(T.ndim) if variation(T, k) > eps]
        if not ks: done.append(T); continue
        a, b, _ = split(T, ks[0]); out += [a, b]
    return done

def check_end_to_end():
    worst = -99; nleaf = 0; ctrl = 0
    for _ in range(200):
        r = rnd.randint(1, 3); eps = 0.1
        d = rnd.uniform(0.5, 2)
        # a table with bounded coordinate differences (|D| <= d log2 q, q = 2)
        N = np.array([rnd.uniform(0, 1) for _ in range(2 ** r)]).reshape([2] * r)
        t = [rnd.uniform(0.1, 0.9) for _ in range(r)]
        mu = random_coupling(t)
        _, coup_orig = means(N, t, mu)
        L = leaves(N, eps); nleaf += len(L)
        for T in L:
            prod_leaf, _ = means(T, t, mu)
            worst = max(worst, prod_leaf - coup_orig - 2 * r * eps)
    # control: synchronized wire N(x) = d |x1 - x2|, comonotone coupling
    for tt in [0.2, 0.5, 0.8]:
        N = np.array([[0.0, 1.0], [1.0, 0.0]])
        mu = {(0, 0): 1 - tt, (1, 1): tt}
        p, c = means(N, [tt, tt], mu)
        if p > c + 0.1: ctrl += 1
    report("6 end to end: every leaf's product mean <= coupled mean of the original + 2 r eps (max excess %.3f, %d leaves); control: product mean 2t(1-t) > 0 for a synchronized wire in %d of 3" % (worst, nleaf, ctrl), worst <= 1e-9 and ctrl == 3)

check_exterior()
check_ratios()
check_two_term()
check_splitting()
check_telescope()
check_end_to_end()
print("ALL PASS" if ok_all else "SOME FAIL")
