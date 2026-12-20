"""Round 145: BSD §§9.5-9.6 (Def 9.21 degree via self-penalty, Lemma 9.22 penalties and endpoints, the Gram
construction of §9.6, submodularity of F_x), by brute force on subspace lattices of F_2^3 and F_2^4.

Model: degree h(Y) = -sum_j c_j |Y : F_j| (c_j >= 0), which is <= 0 and supermodular; |U:Y| = |U| - |U n Y|.
Checks:
 1. F(U; t, s) = min_Y [-h(Y) + t|U:Y| + s|Y:U|] is >= 0, nondecreasing in t and s, equals -h(U) for t, s large,
    and for t = s is t-Lipschitz in U for the rank distance.
 2. Joint supermodularity of (U, Y) -> |U n Y| (all pairs of pairs in F_2^3), hence F(.; t, s) is submodular in U
    and the degree -lim F is supermodular.
 3. Lemma 9.22, (9.17): for supermodular phi and A <= B, max over A <= U <= B of phi equals the unrestricted max of
    phi(U) - R(|A:U| + |U:B|) once R is large; the replacement U -> (U + A) n B loses at most
    phi(U n A) - phi(A) + phi(U + B) - phi(B); the distances of U n A to A and U + B to B add up to |A:U| + |U:B|;
    and |A:U| = |A| - |U| + |U:A|.
 4. Lemma 9.22, first part: if the maximizer U of phi is unique, a penalty delta|.:S| lowers the max by exactly
    delta|U:S| for small delta.
 5. §9.6 Gram construction: new rows R V + W with W W* = H - RGR* give the Gram matrix [[G, GR*],[RG, H]], and
    earlier principal blocks are unchanged.
"""
import itertools, random
import numpy as np
random.seed(145); rng = np.random.default_rng(145)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1
def span(vs):
    S = {0}
    for v in vs: S |= {s ^ v for s in S}
    return frozenset(S)
def dim(S): return len(S).bit_length() - 1
def plus(A, B): return span(list(A) + list(B))
def subspaces(n):
    out = set()
    for k in range(n + 1):
        for vs in itertools.combinations(range(1, 2**n), k): out.add(span(vs))
    return sorted(out, key=lambda S: (dim(S), sorted(S)))
loss = lambda U, Y: dim(U) - dim(U & Y)
distr = lambda U, V: dim(U) + dim(V) - 2*dim(U & V)

S3, S4 = subspaces(3), subspaces(4)

# 1
ok = True
for trial in range(40):
    subs = S4
    Fs = random.sample(subs, 3); c = [random.uniform(0, 3) for _ in Fs]
    h = lambda Y: -sum(cj*loss(Y, F) for cj, F in zip(c, Fs))
    for U in random.sample(subs, 10):
        Fv = lambda t, s: min(-h(Y) + t*loss(U, Y) + s*loss(Y, U) for Y in subs)
        vals = [[Fv(t, s) for s in (0, 1, 3, 30)] for t in (0, 1, 3, 30)]
        ok &= all(v >= -1e-12 for row in vals for v in row)
        ok &= all(vals[i][j] <= vals[i][j+1] + 1e-12 and vals[j][i] <= vals[j+1][i] + 1e-12 for i in range(4) for j in range(3))
        ok &= abs(Fv(100, 100) + h(U)) < 1e-9
    for t in (0.5, 2.0):
        Ft = {U: min(-h(Y) + t*loss(U, Y) + t*loss(Y, U) for Y in subs) for U in subs}
        for U, V in (random.sample(subs, 2) for _ in range(100)):
            ok &= abs(Ft[U] - Ft[V]) <= t*distr(U, V) + 1e-9
report("F(U;t,s) >= 0, monotone in t and s, -> -h(U), and t-Lipschitz in U when t = s", ok)

# 2
ok = True
for U, U2, Y, Y2 in itertools.product(S3, repeat=4):
    ok &= dim((U & U2) & (Y & Y2)) + dim(plus(U, U2) & plus(Y, Y2)) >= dim(U & Y) + dim(U2 & Y2)
ok2 = True
for trial in range(30):
    Fs = random.sample(S4, 3); c = [random.uniform(0, 3) for _ in Fs]
    h = lambda Y: -sum(cj*loss(Y, F) for cj, F in zip(c, Fs))
    t, s = random.uniform(0, 4), random.uniform(0, 4)
    Fm = {U: min(-h(Y) + t*loss(U, Y) + s*loss(Y, U) for Y in S4) for U in S4}
    for U, V in (random.sample(S4, 2) for _ in range(200)):
        ok2 &= Fm[U & V] + Fm[plus(U, V)] <= Fm[U] + Fm[V] + 1e-9
report("|U n Y| jointly supermodular (all 65536 quadruples in F_2^3); F(.;t,s) submodular in U (6000 pairs in F_2^4)",
       ok and ok2)

# 3
ok = True; cnt = 0
for trial in range(60):
    Fs = random.sample(S4, 3); c = [random.uniform(0, 3) for _ in Fs]
    Ts = random.sample(S4, 2); w = [random.uniform(0, 2) for _ in Ts]; tt = random.uniform(-2, 2)
    phi = lambda U: -sum(cj*loss(U, F) for cj, F in zip(c, Fs)) - sum(wk*loss(U, T) for wk, T in zip(w, Ts)) + tt*dim(U)
    for _ in range(5):
        A, B = random.sample(S4, 2); A = A & B
        restricted = max(phi(U) for U in S4 if A <= U <= B)
        R = 1 + sum(c) + sum(w) + abs(tt)
        pen = max(phi(U) - R*(loss(A, U) + loss(U, B)) for U in S4)
        ok &= abs(pen - restricted) < 1e-9
        for U in S4:
            Up = plus(U, A) & B
            ok &= phi(U) - phi(Up) <= phi(U & A) - phi(A) + phi(plus(U, B)) - phi(B) + 1e-9
            ok &= distr(U & A, A) + distr(plus(U, B), B) == loss(A, U) + loss(U, B)
            ok &= loss(A, U) == dim(A) - dim(U) + loss(U, A)
            cnt += 1
report("(9.17) with R large; loss of (U + A) n B bounded as stated; endpoint distances add; |A:U| identity (%d cases)"
       % cnt, ok)

# 4
ok = True; uniq = 0
for trial in range(200):
    Fs = random.sample(S4, 3); c = [random.uniform(0, 3) for _ in Fs]; tt = random.uniform(-2, 2)
    phi = lambda U: -sum(cj*loss(U, F) for cj, F in zip(c, Fs)) + tt*dim(U)
    vals = {U: phi(U) for U in S4}; top = max(vals.values())
    opt = [U for U in S4 if vals[U] > top - 1e-9]
    if len(opt) != 1: continue
    uniq += 1; U0 = opt[0]; gap = top - max(v for U, v in vals.items() if U != U0)
    for S in random.sample(S4, 5):
        delta = gap / (2*4 + 1)
        newtop = max(vals[U] - delta*loss(U, S) for U in S4)
        ok &= abs((top - newtop) - delta*loss(U0, S)) < 1e-9
report("unique maximizer: a penalty delta|.:S| lowers the max by exactly delta|U:S| for small delta (%d cases)" % uniq,
       ok and uniq > 50)

# 5
ok = True
for trial in range(300):
    k, m, dimv = rng.integers(1, 4), rng.integers(1, 4), 6
    V = rng.standard_normal((k, dimv)); G = V @ V.T
    R = rng.standard_normal((m, k)); E = rng.standard_normal((m, m)); H = R @ G @ R.T + E @ E.T + 0.1*np.eye(m)
    Wsq = np.linalg.cholesky(H - R @ G @ R.T)
    newrows = np.hstack([R @ V, Wsq])                    # reserved orthogonal coordinates for this label
    oldrows = np.hstack([V, np.zeros((k, m))])
    Gram = np.vstack([oldrows, newrows]) @ np.vstack([oldrows, newrows]).T
    ok &= np.allclose(Gram, np.block([[G, G @ R.T], [R @ G, H]])) and np.allclose(Gram[:k, :k], G)
    ok &= np.linalg.eigvalsh(Gram).min() > 0 or np.linalg.matrix_rank(V) < k
report("§9.6 Gram construction: new rows RV + W reproduce [[G, GR*],[RG, H]] with old blocks unchanged", ok)

print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
