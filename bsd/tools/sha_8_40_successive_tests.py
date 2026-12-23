#!/usr/bin/env python3
"""Round 246: Ш paper Thm 8.40 (successive tests), parts (1) and (3), in the Shannon depth model.
A family of symbols X_1..X_n with a joint law; a test reads X_i at depth d_i >= 0 and has value
    R(d) = int_0^inf H(X_{i : d_i >= t}) dt          (the Lovasz extension of the entropy set function).
Checked on random joint laws (alphabets 2..4, n = 4 or 5):
 (1) R jointly convex in the depths, positively homogeneous, R(0) = 0, monotone under appending a request and under
     deepening a read; Lipschitz in d_i with constant log|alphabet_i|; a request at depth d whose signal is a function of
     signals read at depths >= d is free; the entropy of a signal does not depend on the generator (two generators of
     the same partition give the same values whichever is appended).
 (3) on independent (disjoint) products test values add; permuting inputs with reindexing leaves values unchanged;
     an arena with all reads at depth zero stays at value 0.
 Control: replacing H by the non-submodular function H^2 breaks joint convexity.
Part (2) (global minus local, savings) and the realization statement are read only.
"""
import itertools, math, sys
import numpy as np
rng = np.random.default_rng(246)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

def rand_law(sizes):
    P = rng.dirichlet(np.full(int(np.prod(sizes)), 0.4)).reshape(sizes)
    return P
def H(P, S, f=lambda h: h):
    S = sorted(S)
    if not S: return 0.0
    other = tuple(i for i in range(P.ndim) if i not in S)
    Q = P.sum(axis=other) if other else P
    q = Q[Q > 0]
    return f(float(-(q * np.log(q)).sum()))
def R(P, d, f=lambda h: h):
    d = np.asarray(d, float); order = np.argsort(-d); val = 0.0
    for k in range(len(d)):
        hi = d[order[k]]; lo = d[order[k + 1]] if k + 1 < len(d) else 0.0
        if hi > lo: val += (hi - lo) * H(P, set(order[:k + 1].tolist()), f)
    return val

conv = hom = zero = mono = deep = lip = True
for _ in range(60):
    sizes = tuple(int(s) for s in rng.integers(2, 5, size=int(rng.integers(4, 6))))
    P = rand_law(sizes); n = len(sizes)
    d1, d2 = rng.uniform(0, 3, n), rng.uniform(0, 3, n); lam = rng.uniform()
    conv &= R(P, lam * d1 + (1 - lam) * d2) <= lam * R(P, d1) + (1 - lam) * R(P, d2) + 1e-9
    c = rng.uniform(0.1, 5); hom &= abs(R(P, c * d1) - c * R(P, d1)) < 1e-9
    zero &= R(P, np.zeros(n)) == 0
    i = int(rng.integers(n)); e = d1.copy(); e[i] += rng.uniform(0, 1)
    deep &= R(P, e) >= R(P, d1) - 1e-12
    lip &= R(P, e) - R(P, d1) <= (e[i] - d1[i]) * math.log(sizes[i]) + 1e-9
    # appending a request = going from depth 0 to positive depth for a variable not yet read
    f0 = d1.copy(); f0[i] = 0.0; mono &= R(P, d1) >= R(P, f0) - 1e-12
check("(1) R jointly convex, homogeneous, R(0) = 0", conv and hom and zero)
check("(1) monotone under appending a request and deepening a read; Lipschitz with constant log|alphabet|", mono and deep and lip)

# free requests and generator independence: add X_f = g(X_a, X_b) read at depth <= min(d_a, d_b)
free = gen = True
for _ in range(40):
    sizes = (3, 3, 2, 2); P = rand_law(sizes)
    g = rng.integers(0, 4, size=(3, 3))
    # joint law of (X0..X3, F) with F = g(X0, X1)
    Q = np.zeros(sizes + (4,))
    for idx in itertools.product(*[range(s) for s in sizes]): Q[idx + (g[idx[0], idx[1]],)] = P[idx]
    d = rng.uniform(0, 3, 4); df = min(d[0], d[1]) * rng.uniform()
    free &= abs(R(Q, list(d) + [df]) - R(P, d)) < 1e-9
    # two generators of the same partition: G1 = X0, G2 = sigma(X0) for a permutation sigma
    sig = rng.permutation(3)
    Q1 = np.zeros(sizes + (3,)); Q2 = np.zeros(sizes + (3,))
    for idx in itertools.product(*[range(s) for s in sizes]):
        Q1[idx + (idx[0],)] = P[idx]; Q2[idx + (sig[idx[0]],)] = P[idx]
    dd = list(rng.uniform(0, 3, 4)) + [rng.uniform(0, 3)]
    gen &= abs(R(Q1, dd) - R(Q2, dd)) < 1e-9
check("(1) a request that is a function of signals read at least as deep is free", free)
check("(1) the entropy of a signal is independent of the generator (two generators of one partition)", gen)

# (3) products, permutations, initial arena
add = perm = init = True
for _ in range(40):
    P1, P2 = rand_law((2, 3)), rand_law((3, 2, 2))
    P = np.einsum('ab,cde->abcde', P1, P2)
    d1, d2 = rng.uniform(0, 2, 2), rng.uniform(0, 2, 3)
    add &= abs(R(P, list(d1) + list(d2)) - (R(P1, d1) + R(P2, d2))) < 1e-9
    pi = rng.permutation(5); Pp = np.transpose(P, pi); dd = np.concatenate([d1, d2])
    perm &= abs(R(Pp, dd[pi]) - R(P, dd)) < 1e-9
    init &= R(P1, [0, 0]) + R(P2, [0, 0, 0]) == 0
check("(3) values add on independent products; invariant under permuting inputs; an all-zero arena stays initial", add and perm and init)

# control: H^2 is not submodular, so its Lovasz extension need not be convex
broke = False
for _ in range(400):
    sizes = (3, 3, 3); P = rand_law(sizes); n = 3
    d1, d2 = rng.uniform(0, 3, n), rng.uniform(0, 3, n)
    f = lambda h: h * h
    if R(P, (d1 + d2) / 2, f) > (R(P, d1, f) + R(P, d2, f)) / 2 + 1e-6: broke = True; break
check("control: with H^2 (not submodular) joint convexity fails", broke)
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
