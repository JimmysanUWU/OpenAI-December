"""Round 96: AC section B6 (L3016-3140): two filtrations on one register.
Exact arithmetic over GF(p); numpy only.

1. Successive lifting gives a jointly adapted basis for U_a = <f_i : t_i >= a>
   and L_a = <g_i : b_i <= a> (random bases over GF(2), GF(3), with ties); the
   inherited tops and bottoms are the multisets {t_i} and {b_i}.
2. The multiset of (top, bottom) pairs is the same for every adapted basis:
   #{e : top >= a, bottom <= a'} = dim(U_a cap L_a') for all a, a'.  So the
   template product, which is built from these pairs, depends only on the two
   filtrations (with lem:padvolume, round 95, for the lattice).
3. Two registers, distinct temperatures: equal lines pair highest top with
   lowest bottom; distinct lines pair highest top with highest bottom.
4. Walsh transform d^{-1/2}((-1)^{x.y}) is unitary; a change of additive
   identification permutes the characters.
5. GHZ register volume (t - b) log d / (2 sqrt B) from the width of hub plus
   taps, independent of intermediate taps.
"""
import numpy as np, itertools
rng = np.random.default_rng(96)
fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1
def rank(M, p):
    M = np.array(M, int) % p; r = 0
    if M.size == 0: return 0
    for c in range(M.shape[1]):
        piv = [i for i in range(r, M.shape[0]) if M[i, c]]
        if not piv: continue
        M[[r, piv[0]]] = M[[piv[0], r]]; M[r] = M[r] * pow(int(M[r, c]), p - 2, p) % p
        for i in range(M.shape[0]):
            if i != r and M[i, c]: M[i] = (M[i] - M[i, c] * M[r]) % p
        r += 1
        if r == M.shape[0]: break
    return r
def span_rank(vs, p, n): return rank(np.array(vs).reshape(-1, n), p) if len(vs) else 0
def in_span(v, vs, p, n): return span_rank(list(vs) + [v], p, n) == span_rank(vs, p, n)
def U(a, f, t): return [f[i] for i in range(len(t)) if t[i] >= a]
def L(a, g, b): return [g[i] for i in range(len(b)) if b[i] <= a]
def top(e, f, t, p, n): return max(a for a in set(t) if in_span(e, U(a, f, t), p, n))
def bot(e, g, b, p, n): return min(a for a in set(b) if in_span(e, L(a, g, b), p, n))
def lift_basis(f, t, g, b, p, n):
    """The paper's construction: for each graded piece U_a / U_{>a} (from the top),
    take a basis adapted to the induced flag U_a cap L_c, each lift chosen in U_a cap L_c."""
    vecs = [np.array(v) for v in itertools.product(range(p), repeat=n) if any(v)]
    tvals = sorted(set(t), reverse=True); bvals = sorted(set(b))
    basis = []
    for k, a in enumerate(tvals):
        Ugt = [f[i] for i in range(len(t)) if t[i] > a]
        Ua = U(a, f, t)
        for j, c in enumerate(bvals):
            Lc = L(c, g, b); Llt = L(bvals[j - 1], g, b) if j else []
            inter = [v for v in vecs if in_span(v, Ua, p, n) and in_span(v, Lc, p, n)]
            lower = [v for v in vecs if in_span(v, Ua, p, n) and in_span(v, Llt, p, n)]
            base = Ugt + lower
            chosen = []
            for v in inter:
                if not in_span(v, base + chosen, p, n): chosen.append(v)
            basis += chosen
    return basis
ok1 = ok2 = True; n_cases = 0
for p in [2, 3]:
    for _ in range(25):
        n = int(rng.integers(2, 4))
        while True:
            f = [rng.integers(0, p, n) for _ in range(n)]; g = [rng.integers(0, p, n) for _ in range(n)]
            if span_rank(f, p, n) == n and span_rank(g, p, n) == n: break
        t = list(rng.integers(0, 3, n)); b = list(rng.integers(0, 3, n))
        e = lift_basis(f, t, g, b, p, n)
        if len(e) != n or span_rank(e, p, n) != n: ok1 = False; continue
        tops = [top(v, f, t, p, n) for v in e]; bots = [bot(v, g, b, p, n) for v in e]
        # adapted: every U_a and L_a spanned by the basis vectors it contains
        adapted = all(span_rank([v for v in e if in_span(v, U(a, f, t), p, n)], p, n) == span_rank(U(a, f, t), p, n) for a in set(t)) and \
                  all(span_rank([v for v in e if in_span(v, L(a, g, b), p, n)], p, n) == span_rank(L(a, g, b), p, n) for a in set(b))
        ok1 &= adapted and sorted(tops) == sorted(t) and sorted(bots) == sorted(b)
        for a in set(t):
            for a2 in set(b):
                cnt = sum(1 for x, y in zip(tops, bots) if x >= a and y <= a2)
                d_int = span_rank(U(a, f, t), p, n) + span_rank(L(a2, g, b), p, n) - span_rank(U(a, f, t) + L(a2, g, b), p, n)
                ok2 &= cnt == d_int
        n_cases += 1
check("1 successive lifting gives a jointly adapted basis with the right top and bottom multisets (%d cases)" % n_cases, ok1 and n_cases == 50)
check("2 pair counts = dim(U_a cap L_a'): the (top, bottom) pairing depends only on the filtrations", ok2)

# 3 two-register example over GF(3)
p, n = 3, 2; ok = True
for _ in range(100):
    while True:
        f = [rng.integers(0, p, n) for _ in range(n)]; g = [rng.integers(0, p, n) for _ in range(n)]
        if span_rank(f, p, n) == 2 and span_rank(g, p, n) == 2: break
    t = list(rng.permutation([0, 1])); b = list(rng.permutation([0, 1]))
    e = lift_basis(f, t, g, b, p, n)
    pairs = sorted((top(v, f, t, p, n), bot(v, g, b, p, n)) for v in e)
    ftop = f[int(np.argmax(t))]; glow = g[int(np.argmin(b))]
    same = span_rank([ftop, glow], p, n) == 1
    ok &= ((1, 0) in pairs) if same else ((1, 1) in pairs)
check("3 equal lines: highest top with lowest bottom; distinct lines: highest top with highest bottom", ok)

# 4 Walsh
ok = True
for m in range(1, 5):
    X = np.array(list(itertools.product(range(2), repeat=m)))
    Wm = (-1.0) ** ((X @ X.T) % 2) / np.sqrt(2**m)
    ok &= np.allclose(Wm @ Wm.T, np.eye(2**m))
    while True:
        A = rng.integers(0, 2, (m, m))
        if rank(A, 2) == m: break
    Y = (X @ A) % 2   # new additive identification x -> xA
    idx = {tuple(r): i for i, r in enumerate(X)}
    perm = [idx[tuple(r)] for r in Y]
    W2 = (-1.0) ** ((Y @ Y.T) % 2) / np.sqrt(2**m)
    # rows of W2 are characters of the old identification, in permuted order
    rows_old = {tuple(np.sign(r)) for r in Wm[:, perm]}
    ok &= all(tuple(np.sign(r)) in rows_old for r in W2)
check("4 Walsh transform unitary; a new additive identification permutes the characters", ok)

# 5 GHZ register volume
ok = True
th = np.linspace(0, 2 * np.pi, 200001); uu = np.stack([np.cos(th), np.sin(th)], 1)
for _ in range(20):
    B = rng.uniform(4, 100); bb, tt = np.sort(rng.uniform(-2, 2, 2)); h = 1e4
    taps = np.concatenate([[bb, tt], rng.uniform(bb, tt, int(rng.integers(0, 4)))])
    pts = np.vstack([[h, 0]] + [[0, x / np.sqrt(B)] for x in taps])
    W = 0.5 * np.trapezoid((pts @ uu.T).max(0), th)
    ok &= abs((W - h) - (tt - bb) / (2 * np.sqrt(B))) < 1e-3 / np.sqrt(B) + (bb**2 + tt**2) / (B * h)
check("5 GHZ register volume (t - b) log d/(2 sqrt B), independent of intermediate taps", ok)
print("ALL PASS" if fails == 0 else "FAILS: %d" % fails)
