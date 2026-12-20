"""Round 139: Ш §26.6 (degree bound on branches fixing the ground field) and (26.10) of §26.7.

Model for the lattice facts: subspaces of R^n spanned by small integer matrices (numerical ranks), flags given by
a chain with decreasing scores; the joint measure of a flag and 1_M has cell masses r(M n C_j) - r(M n C_{j-1}).

Checks:
  - the pairing of a flag with a cut indicator: <Q, 1_M> computed from the joint score measure (mass r(Q_t meet M)
    on (t, inf) x (0, inf)) equals the layer-cake sum over gaps, -sum_gaps a (r(M) - r(M n H)) for a flag with
    scores <= 0, as used to bound the loss on a branch;
  - M -> <F, 1_M> is supermodular (r(F_t n M) is supermodular in M, the rank term is modular);
  - m <V, 1_M> <= sqrt(m) ||V|| for all m forces <V, 1_M> <= 0;
  - (26.10): substituting X + p commutes with truncation at X^k modulo p^{H_p} in degrees < k - H_p, for products of
    integer series (so discrepancies live in the last H_p rows), and fails in general in the top H_p rows (control).
"""
import random, math
import numpy as np
random.seed(139); rng = np.random.default_rng(139)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)
def rk(M): return 0 if M.shape[1] == 0 else int(np.linalg.matrix_rank(M, 1e-8))
def meet_dim(A, B): return rk(A) + rk(B) - rk(np.hstack([A, B]))

good = True; sup_ok = True
for _ in range(200):
    n = 6; basis = rng.integers(-3, 4, size=(n, n)).astype(float)
    while rk(basis) < n: basis = rng.integers(-3, 4, size=(n, n)).astype(float)
    cuts = sorted(random.sample(range(1, n), random.randint(1, n - 1)))
    levels = [0] + cuts + [n]                      # prefixes C_j = span(first levels[j] basis vectors), top scores first
    K = len(levels) - 1
    scores = sorted([-random.randint(0, 6) for _ in range(K)], reverse=True)   # decreasing, <= 0
    M = rng.integers(-3, 4, size=(n, random.randint(0, n))).astype(float)
    rM = rk(M)
    # pairing via increments: sum_j score_j (r(M n C_j) - r(M n C_{j-1}))  ... plus mass outside M has 1_M score 0
    pref = [basis[:, :levels[j]] for j in range(K + 1)]
    inc = [meet_dim(M, pref[j]) - meet_dim(M, pref[j - 1]) if j > 0 else 0 for j in range(K + 1)]
    pairing = sum(scores[j - 1]*inc[j] for j in range(1, K + 1))
    # layer cake: -Q = sum over gaps a * 1{below H}, gaps between consecutive scores and up to 0 from the top score
    lc = 0
    tops = [0] + scores                             # include the gap from 0 down to the top score
    for j in range(1, K + 1):
        a = tops[j - 1] - tops[j]                   # gap (>= 0)
        H = pref[j - 1]                             # upper cut above this gap
        lc += a*(rM - meet_dim(M, H))
    good &= abs(pairing + lc) < 1e-9
    # supermodularity of M -> pairing (summation by parts: nonnegative weights times r(M n C_j), plus a modular term)
    N = rng.integers(-3, 4, size=(n, random.randint(0, n))).astype(float)
    def pair(X):
        return sum(scores[j - 1]*(meet_dim(X, pref[j]) - meet_dim(X, pref[j - 1])) for j in range(1, K + 1))
    Jn = np.hstack([M, N])
    if M.shape[1] and N.shape[1]:
        S = np.hstack([M, -N]); _, sv, vt = np.linalg.svd(S); null = vt[int(np.sum(sv > 1e-8)):].T
        Mt = M@null[:M.shape[1], :] if null.size else np.zeros((n, 0))
    else:
        Mt = np.zeros((n, 0))
    sup_ok &= pair(Jn) + pair(Mt) >= pair(M) + pair(N) - 1e-9
check(good, "<Q, 1_M> from the joint measure = -(layer-cake sum of a (r(M) - r(M n H)) over gaps), flags with scores <= 0")
check(sup_ok, "M -> <F, 1_M> is supermodular (so vanishing on two cuts forces vanishing on their meet and join)")

good = True
for Vn in (0.5, 2.0, 7.0):
    for val in (-0.3, 0.0, 0.01, 0.2):
        holds_all = all(m*val <= math.sqrt(m)*Vn + 1e-12 for m in (1, 10, 10**4, 10**8, 10**12))
        good &= holds_all == (val <= 0)
check(good, "m <V, 1_M> <= sqrt(m) ||V|| for every m holds exactly when <V, 1_M> <= 0")

def polymul(a, b, k=None):
    out = [0]*(len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): out[i + j] += x*y
    return out if k is None else (out + [0]*k)[:k]
def subst(f, p):              # f(X + p) exactly
    out = [0]*len(f); pw = [1]
    for m, c in enumerate(f):
        for i in range(m + 1): out[i] += c*math.comb(m, i)*p**(m - i)
    return out
good = True; ctrl_bad = 0
for _ in range(300):
    p = random.choice([2, 3, 5, 7]); k = random.randint(6, 14); Hp = random.randint(1, 4); mod = p**Hp
    g = [random.randint(-5, 5) for _ in range(k + 6)]          # a series, known to degree k + 5
    f = [random.randint(-5, 5) for _ in range(k)]              # probe polynomial, degree < k
    lhs = subst(polymul(g, f, k), p)                           # V_p T(g) f : multiply, truncate at X^k, substitute
    rhs = polymul(subst(g, p), subst(f, p), k)                 # T(g+) V_p f with g+(X) = g(X + p), truncated
    good &= all((lhs[i] - rhs[i]) % mod == 0 for i in range(k - Hp))
    ctrl_bad += any((lhs[i] - rhs[i]) % mod != 0 for i in range(k - Hp, k))
check(good and ctrl_bad > 100, f"(26.10): V_p T(g) = T(g^+) V_p modulo p^Hp in degrees < k - Hp; the top Hp rows differ in {ctrl_bad}/300 cases (control)")
print("ALL PASS" if ok_all else "SOME FAIL")
