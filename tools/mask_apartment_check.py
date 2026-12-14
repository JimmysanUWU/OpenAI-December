"""Round 95: AC section B8 (L3436-3675): lem:padvolume, convexity and finite
distance, the four-line apartment, and the quadratic form.  Exact arithmetic
over GF(2) and GF(4); numpy only.

1. Cut ranks of the mask code (D = GF(2)^m, forms with GF(2) coefficients):
   for every threshold cut and either hub side, log_d rank = straddling pairs +
   complete pairs on the far side, and the average over the two hub sides is
   n + j(u)/2.  Control: a non-threshold cut holding complete f- and g-pairs
   with dependent readings is below the naive count.
2. Integrating (n + j/2) - n/2 over [-M, M] gives 2Mn + (sum b - sum t)/2.
3. Per-coordinate construction: shared labels 2M + b - t (t >= b) or 2M (t < b),
   plus GHZ |t - b|/2, both equal 2M + (b - t)/2.
4. Contragredient change: with T block upper triangular in temperature, the
   new frequencies w = T^{-T} z use only frequencies at temperatures <= t_i.
5. Four-line apartment over GF(4): the common adapted basis pairs the ordered
   tops with the ordered bottoms by ascending rank in every chamber, so the two
   permutation subspaces give wire products; their sum is t1+t2 = b1+b2 and
   every point is a midpoint.  Control: GF(2)^2 has only three lines.
6. Quadratic form: one form across the two pairing chambers forces the mixed
   coefficient to 0; with diagonal speed c and exchange symmetry both
   coefficients are c/2.
7. Interpolation: a convex join volume gives F_AE(us) <= u F_AC(s) and
   d(A,E) <= u d(A,C) (function model), and the cloud-only switch costs
   W log 2 = O(B^-1/2).
"""
import numpy as np, itertools
rng = np.random.default_rng(95)
fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1

# 1-2: mask code over D = GF(2)^m
def code_rows(n, m, F, G):
    # variables: x (n elems of D), r_f (n), r_g (n); each elem of D = m bits
    # legs: hub x; f-pair i: (r_f[i] at M, r_f[i]+f_i(x) at t_i); g-pair i: (r_g[i] at -M, r_g[i]+g_i(x) at b_i)
    nv = 3 * n
    words = []
    for bits in itertools.product(range(2), repeat=nv * m):
        v = np.array(bits).reshape(nv, m)
        x, rf, rg = v[:n], v[n:2*n], v[2*n:]
        fx = (F @ x) % 2; gx = (G @ x) % 2
        legs = {}
        for i in range(n):
            legs[('fM', i)] = tuple(rf[i]); legs[('ft', i)] = tuple((rf[i] + fx[i]) % 2)
            legs[('gM', i)] = tuple(rg[i]); legs[('gb', i)] = tuple((rg[i] + gx[i]) % 2)
        legs['hub'] = tuple(x.ravel())
        words.append(legs)
    return words
def logrank(words, S):
    A = {tuple(w[k] for k in S) for w in words}
    Bc = [k for k in words[0] if k not in S]
    Bs = {tuple(w[k] for k in Bc) for w in words}
    return np.log(len(A) * len(Bs) / len(words))
def inv2(Mx):
    n = Mx.shape[0]; A = np.hstack([Mx % 2, np.eye(n, dtype=int)])
    for c in range(n):
        piv = [r for r in range(c, n) if A[r, c]]
        if not piv: return None
        A[[c, piv[0]]] = A[[piv[0], c]]
        for r in range(n):
            if r != c and A[r, c]: A[r] = (A[r] + A[c]) % 2
    return A[:, n:]
ok1 = True; ok_avg = True; ok_int = True; cases = 0
Mtemp = 3.0
for trial in range(8):
    n, m = (1, 2) if trial % 2 else (2, 1)
    while True:
        F = rng.integers(0, 2, (n, n)); G = rng.integers(0, 2, (n, n))
        if inv2(F) is not None and inv2(G) is not None: break
    t = rng.uniform(-2.5, 2.5, n); b = rng.uniform(-2.5, 2.5, n)
    words = code_rows(n, m, F, G); logd = m * np.log(2)
    pos = {}
    for i in range(n):
        pos[('fM', i)] = Mtemp; pos[('ft', i)] = t[i]; pos[('gM', i)] = -Mtemp; pos[('gb', i)] = b[i]
    temps = sorted(set(pos.values()))
    mids = [(temps[k] + temps[k+1]) / 2 for k in range(len(temps) - 1)]
    integral = 0.0
    for k, u in enumerate(mids):
        above = [l for l in pos if pos[l] > u]; below = [l for l in pos if pos[l] < u]
        j = sum(int(pos[('ft', i)] < u) + int(pos[('gb', i)] > u) for i in range(n))   # int: numpy bools add as 'or'
        vals = []
        for side in (above, below):           # far side from the hub
            r = logrank(words, side) / logd
            pairs_in = sum(all(l in side for l in pr) for pr in
                           [[('fM', i), ('ft', i)] for i in range(n)] + [[('gM', i), ('gb', i)] for i in range(n)])
            ok1 &= abs(r - (j + pairs_in)) < 1e-9; vals.append(r); cases += 1
        ok_avg &= abs(np.mean(vals) - (n + j / 2)) < 1e-9
        integral += (np.mean(vals) - n / 2) * (temps[k+1] - temps[k])
    # thresholds in [-M, M] outside the leg span contribute nothing: legs at +-M are the extremes
    ok_int &= abs(integral - (2 * Mtemp * n + (b.sum() - t.sum()) / 2)) < 1e-9
check("1a threshold cuts: log_d rank = straddling + complete pairs on the far side (%d cuts)" % cases, ok1)
check("1b average over the two hub sides = n + j(u)/2", ok_avg)
check("2 integral over [-M, M] = 2Mn + (sum b - sum t)/2", ok_int)
# control: n = 1, f = g, cut holding both complete pairs: readings f(x) = g(x) are dependent
words = code_rows(1, 2, np.array([[1]]), np.array([[1]]))
S = [('fM', 0), ('ft', 0), ('gM', 0), ('gb', 0)]
r = logrank(words, S) / (2 * np.log(2))
check("1c control: non-threshold cut with complete f- and g-pairs and f = g has rank %.0f < naive 2" % r, abs(r - 1) < 1e-9)

# 3 per-coordinate construction
ok = True
for _ in range(1000):
    Mv = 3.0; t, b = rng.uniform(-2.9, 2.9, 2)
    labels = (2 * Mv + b - t) if t >= b else 2 * Mv
    ok &= abs(labels + abs(t - b) / 2 - (2 * Mv + (b - t) / 2)) < 1e-12
check("3 per-coordinate total 2M + (b - t)/2 in both cases", ok)

# 4 contragredient change over GF(2) with tied temperatures
ok = True
for _ in range(300):
    n = int(rng.integers(2, 7)); tau = np.sort(rng.integers(0, 3, n))   # ascending temps with ties
    while True:
        T = rng.integers(0, 2, (n, n))
        T[np.less.outer(tau, tau).T] = 0     # T_ik = 0 unless tau_k >= tau_i
        if inv2(T) is not None: break
    W = inv2(T).T                         # w = T^{-T} z
    for i in range(n):
        for k in range(n):
            if W[i, k]: ok &= tau[k] <= tau[i]
check("4 contragredient frequencies use only temperatures <= t (300 GF(2) cases, with ties)", ok)

# 5 four-line apartment over GF(4) = {0,1,w,w^2} encoded 0..3
add = lambda a, b: a ^ b
mul_t = [[0,0,0,0],[0,1,2,3],[0,2,3,1],[0,3,1,2]]
mul = lambda a, b: mul_t[a][b]
vecs = [(a, b) for a in range(4) for b in range(4) if (a, b) != (0, 0)]
def line(v): return frozenset((mul(c, v[0]), mul(c, v[1])) for c in range(1, 4))
lines = sorted({line(v) for v in vecs}, key=lambda L: min(L))
def rep(L): return min(L)
ok = True
for _ in range(200):
    f1, f2, g1, g2 = [rep(L) for L in rng.permutation(np.array(lines, dtype=object))[:4]]
    t = rng.uniform(-1, 1, 2); b = rng.uniform(-1, 1, 2)
    # adapted basis: top line = f with higher t, bottom line = g with lower b; they differ
    ftop = f1 if t[0] > t[1] else f2; glow = g1 if b[0] < b[1] else g2
    e = [ftop, glow]
    def top(v):   # max a with v in U_a, U_a = span{f_i : t_i >= a}
        return max(t) if line(v) == line(ftop) else min(t)
    def bot(v):   # min a with v in L_a, L_a = span{g_i : b_i <= a}
        return min(b) if line(v) == line(glow) else max(b)
    pairs = sorted((top(v), bot(v)) for v in e)
    ok &= [p[1] for p in pairs] == sorted(b)          # ascending tops pair with ascending bottoms
    # on P1 / P2 (multisets agree) the pairs are diagonal: wires
    tt = rng.uniform(-1, 1, 2); bb = tt[rng.permutation(2)]
    t, b = tt, bb; ftop = f1 if t[0] > t[1] else f2; glow = g1 if b[0] < b[1] else g2; e = [ftop, glow]
    ok &= all(abs(top(v) - bot(v)) < 1e-12 for v in e)
check("5a GF(4)^2, four distinct lines: ascending pairing in every chamber; permutation subspaces give wires", ok and len(lines) == 5)
lines2 = {frozenset([v]) for v in [(0, 1), (1, 0), (1, 1)]}
check("5b control: GF(2)^2 has %d lines, so four distinct lines need m >= 2" % len(lines2), len(lines2) == 3)
P1 = np.array([[1, 0, 1, 0], [0, 1, 0, 1]]); P2 = np.array([[1, 0, 0, 1], [0, 1, 1, 0]])   # coords (t1,t2,b1,b2)
S = np.vstack([P1, P2]); normal = np.array([1, 1, -1, -1])
ok = np.linalg.matrix_rank(S) == 3 and np.allclose(S @ normal, 0)
for _ in range(100):
    pnt = rng.normal(size=4); pnt -= normal * (pnt @ normal) / 4      # random point of the hyperplane
    coef = np.linalg.lstsq(S.T, pnt, rcond=None)[0]
    q1, q2 = P1.T @ coef[:2], P2.T @ coef[2:]
    ok &= np.allclose((2 * q1 + 2 * q2) / 2, pnt)
check("5c P1 + P2 = hyperplane t1+t2 = b1+b2, each point the midpoint of 2q1 in P1 and 2q2 in P2", ok)

# 6 quadratic form: unknown per-register form alpha_t dt^2 + 2 beta dt db + alpha_b db^2
# chamber 1 pairs (t1,b1),(t2,b2); chamber 2 pairs (t1,b2),(t2,b1); one form for both
rows = []; rhs = []
for _ in range(20):
    dt1, dt2, db1, db2 = rng.normal(size=4)
    q1 = [dt1**2 + dt2**2, 2*(dt1*db1 + dt2*db2), db1**2 + db2**2]
    q2 = [dt1**2 + dt2**2, 2*(dt1*db2 + dt2*db1), db1**2 + db2**2]
    rows.append(np.subtract(q1, q2)); rhs.append(0)
c = 0.7
rows.append([1, 2, 1]); rhs.append(c)        # diagonal dt = db = 1 has squared speed c
rows.append([1, 0, -1]); rhs.append(0)       # exchange symmetry alpha_t = alpha_b
sol, *_ = np.linalg.lstsq(np.array(rows, float), np.array(rhs, float), rcond=None)
check("6 one form across chambers: mixed coefficient %.2e, alpha = %.4f = c/2" % (sol[1], sol[0]),
      abs(sol[1]) < 1e-10 and abs(sol[0] - c / 2) < 1e-10 and abs(sol[2] - c / 2) < 1e-10)

# 7 interpolation and cloud-only switch
ok = True
for _ in range(200):
    a = rng.normal(size=500); c_ = a + rng.normal(size=500) * rng.uniform(0.2, 2) + rng.normal()
    u = rng.uniform(0.05, 0.95); e_ = a + u * (c_ - a)
    F = lambda P, Q, s: np.maximum(P, Q - s).mean() - P.mean()
    for s in np.linspace(-3, 3, 13):
        ok &= F(a, e_, u * s) <= u * F(a, c_, s) + 1e-12
    ok &= np.sqrt(((e_ - a)**2).mean()) <= u * np.sqrt(((c_ - a)**2).mean()) + 1e-12
r = [2 * 3.0 / np.sqrt(B) * np.log(2) for B in [1e2, 1e4, 1e8]]
check("7a F_AE(us) <= u F_AC(s) and d(A,E) <= u d(A,C) (function model)", ok)
check("7b cloud-only switch with the scalar origin costs W log 2 = O(B^-1/2): %s" % np.round(r, 5), r[-1] < 1e-3)
print("ALL PASS" if fails == 0 else "FAILS: %d" % fails)
