#!/usr/bin/env python3
"""Round 32: ATG section 17.1 (moving indices and copying labels), L1786-1910.

1. Exterior algebra on F^p (p <= 5): exterior multiplication L_i and
   contraction D_j satisfy D_j L_i + L_i D_j = [i=j] I on every degree.
2. Degree choice: for 0 <= c <= h, p = 2^h, d = ceil(p/(1+2^c)) has
   1 <= d < p, (p-d)/(d+1) <= 2^c and d/(p-d+1) <= 2^(1-c)
   (so log2 R_{d+1}/R_d <= c and log2 R_{d-1}/R_d <= 1 - c).
   Checked for h <= 14 and a fine grid of real c.
3. Copy equations: with g = i + X, X = sum_{j>=2} v_j - (s-1) v_1, the summand
   g^2 - i^2 - 2iX equals X^2, and when X = 0 the summand
   sum_{j>=2} v_j^2 - (s-1) v_1^2 equals sum_{j>=2} (v_j - v_1)^2. Exhaustive
   for small h, s: the two zero-sum tests over blocks leave exactly the
   solutions g = i, v_j = v_1.
4. Zero indicator: for |t| <= B, 1[t=0] = sum_nu a_nu r_nu^t with 2B+1
   distinct positive r_nu (exact Vandermonde solve, B <= 6).
5. Bisection excess: (1/h)(2^-s h + s) = 2^-s + s/h -> 0 (choose s, then h).
"""
import itertools, math
from fractions import Fraction as F
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

# 1
good = True
for p in range(1, 6):
    basis = [frozenset(c) for d in range(p+1) for c in itertools.combinations(range(p), d)]
    idx = {b: k for k, b in enumerate(basis)}
    def L(i):
        M = {}
        for b in basis:
            if i in b: continue
            nb = b | {i}; sign = (-1)**sum(1 for x in b if x < i)
            M[(idx[nb], idx[b])] = sign
        return M
    def D(j):
        M = {}
        for b in basis:
            if j not in b: continue
            nb = b - {j}; sign = (-1)**sum(1 for x in b if x < j)
            M[(idx[nb], idx[b])] = sign
        return M
    def mul(A, B):
        C = {}
        for (r, k), a in A.items():
            for (k2, c), bb in B.items():
                if k == k2: C[(r, c)] = C.get((r, c), 0) + a*bb
        return {k: v for k, v in C.items() if v}
    for i in range(p):
        for j in range(p):
            S = mul(D(j), L(i)); T = mul(L(i), D(j))
            tot = dict(S)
            for k, v in T.items(): tot[k] = tot.get(k, 0) + v
            tot = {k: v for k, v in tot.items() if v}
            want = {(k, k): 1 for k in range(len(basis))} if i == j else {}
            if tot != want: good = False
check("1  D_j L_i + L_i D_j = [i=j] I on the exterior algebra (p <= 5)", good)

# 2
good = True
for h in range(1, 15):
    p = 2**h
    for step in range(0, 100*h + 1):
        c = step/100
        d = math.ceil(p/(1 + 2**c))
        if not (1 <= d < p): good = False; continue
        if not (p-d)/(d+1) <= 2**c + 1e-12: good = False
        if not d/(p-d+1) <= 2**(1-c) + 1e-12: good = False
check("2  d = ceil(p/(1+2^c)) gives both ratio bounds, h <= 14, real c in [0,h]", good)

# 3
good = True
for h in [1, 2]:
    q = 2**h
    for s in [2, 3]:
        for nb in [1, 2]:   # number of blocks
            sols = 0; bad = 0
            # per block: i (label), g at y, v_1..v_s at A
            per_block = [(i, g, vs) for i in range(q) for g in range(q)
                         for vs in itertools.product(range(q), repeat=s)
                         if g == i + sum(vs[1:]) - (s-1)*vs[0]]
            for combo in itertools.product(per_block, repeat=nb):
                t1 = sum(g*g - i*i - 2*i*(sum(vs[1:]) - (s-1)*vs[0]) for i, g, vs in combo)
                t2 = sum(sum(v*v for v in vs[1:]) - (s-1)*vs[0]**2 for i, g, vs in combo)
                for i, g, vs in combo:
                    X = sum(vs[1:]) - (s-1)*vs[0]
                    if g*g - i*i - 2*i*X != X*X: bad += 1
                if t1 == 0 and t2 == 0:
                    sols += 1
                    if not all(g == i and all(v == vs[0] for v in vs) for i, g, vs in combo): bad += 1
            # expected: each block i free, common v free: (q * q)^nb
            if bad or sols != (q*q)**nb: good = False
check("3  copy equations force g = i and equal v_j, nothing else (exhaustive small h, s)", good)

# 4
good = True
for B in range(0, 7):
    rs = [F(k+1) for k in range(2*B+1)]
    ts = list(range(-B, B+1))
    # solve sum_nu a_nu r_nu^t = [t=0]
    n = len(rs)
    A = [[r**t for r in rs] + [F(1 if t == 0 else 0)] for t in ts]
    for col in range(n):
        piv = next(r for r in range(col, n) if A[r][col] != 0)
        A[col], A[piv] = A[piv], A[col]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]/A[col][col]
                A[r] = [x - f*y for x, y in zip(A[r], A[col])]
    a = [A[k][n]/A[k][k] for k in range(n)]
    for t in ts:
        if sum(ak*r**t for ak, r in zip(a, rs)) != (1 if t == 0 else 0): good = False
check("4  zero indicator as a sum of 2B+1 exponentials (exact, B <= 6)", good)

# 5
vals = [2**-s + s/h for s, h in [(5, 10**3), (10, 10**5), (20, 10**8)]]
check("5  bisection excess 2^-s + s/h -> 0", vals[0] > vals[1] > vals[2] and vals[2] < 1e-5)
print("ALL PASS" if ok else "SOME FAIL")
