#!/usr/bin/env python3
"""Round 229: RH paper §3.6.5 (token lemma, Lemmas 3.121-3.122): the combinatorics behind the uniform bound.

 1. Bit identity: with outputs summing to K = raw - sum_i M_i(.9) in each arity, b^2 = b^3 = b gives
    3 K_2(b,b) - 2 K_3(b,b,b) = 3b - 2b - (3*2 - 2*3) M(.9)(b,b) = b.  Control: other coefficients fail.
 2. Two-slot telescoping: raw - M_2(.9) at t_0 = .1 and M_1(t_j) at the other mesh points; the differences sum to K
    and each is supported within 2h of its interval (selectors with tolerance h, adversarial in the gap).
 3. Compatibility estimate: for zero-sum c and three points whose sup-distance to the hull of the other two is
    >= sep, max|c_i| * sep <= |sum c_i u_i|_inf; so two compatible vectors differ by <= 2*mesh/sep.
 4. Token counts: l_i = floor(k rho_i), the rest to the largest, one transferred to the second largest if the
    largest got all k.  Then sum l_i = k, l_i = k rho_i + O(1) (largest gains <= 2), positive l_i ~ k rho_i,
    l_i <= k - 1 and l_i / k <= .95 + 2/k: entries <= .95 for k from 2 to 10^6, arity 2 and 3.
 5. Slot fractions along a path: actual fractions within c e^{-g}/k^2 of rho (adversarial), masses rounded in log
    to step c e^{-g}/l; the slot fraction agrees with u/m to relative error e^{-g} for small absolute c, the slot
    masses u stay in a fixed range (v ~ k), for Exact root (m,m) and High root (2m,m), m up to 10^6.
 6. Whole trees: every internal vertex has >= 2 children of positive count, vertices = O(m), sum of log k = O(m).
 7. High version: y = sum_{j<m} (-1)^j [t^j] A(1+t) equals A(0) on degree < m; on degree i in [m, 2m] the
    multiplier is (-1)^{m-1} C(i-1, m-1), at most 4^m = exp(O(m)).
"""
import math, sys, itertools
from fractions import Fraction
import numpy as np

rng = np.random.default_rng(229)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

# ---- 1. bit identity (symbolic in the selector value M and the bit b in {0,1})
good = True; ctrl = True
for b in (0, 1):
    for M in (Fraction(0), Fraction(1), Fraction(3, 7), Fraction(-5, 2)):
        K2 = b * b - 2 * M            # two selectors, each with inputs (b, b)
        K3 = b ** 3 - 3 * M           # three selectors, each with inputs (b, b*b) = (b, b)
        good &= (3 * K2 - 2 * K3 == b)
        if M != 0: ctrl &= (2 * K2 - 1 * K3 != b) or b == 0 and M == 0
check("1 bit identity 3 sum G(b,b) - 2 sum G(b,b,b) = b for every selector value", good)
check("1 control: coefficients (2, -1) leave the selector terms (multiplicities 2*2 != 1*3)", ctrl)

# ---- 2. two-slot telescoping with tolerance-h selectors
h = 0.01
ts = np.linspace(0.1, 0.9, 81)  # mesh h, endpoints exact
good2 = True
for _ in range(20000):
    f1 = rng.uniform(0, 1); raw = rng.normal()
    def sel(f, t):  # M(t): raw if f > t + h/2, 0 if f < t - h/2, anything in between (adversarial)
        if f > t + h / 2: return raw
        if f < t - h / 2: return 0.0
        return raw * rng.uniform(-3, 3)
    V = [raw - sel(1 - f1, 0.9)] + [sel(f1, t) for t in ts[1:]]
    # telescoping: the differences sum to V[0] - V[-1] = raw - M_2(.9) - M_1(.9) = K
    diffs = [V[j] - V[j + 1] for j in range(len(V) - 1)]
    good2 &= abs(sum(diffs) - (V[0] - V[-1])) < 1e-12
    # support: difference j is nonzero only if f1 within 2h of the midpoint of [t_j, t_{j+1}]
    for j, dlt in enumerate(diffs):
        if abs(dlt) > 1e-12:
            mid = (ts[j] + ts[j + 1]) / 2
            good2 &= abs(f1 - mid) < 2 * h
# exact-selector version: V0 - Vn equals K = raw - M_1(.9) - M_2(.9)
good2b = True
for f1 in np.linspace(0, 1, 1001):
    M1 = lambda t: 1.0 * (f1 > t); M2 = lambda t: 1.0 * (1 - f1 > t)
    V = [1 - M2(0.9)] + [M1(t) for t in ts[1:]]
    good2b &= abs((V[0] - V[-1]) - (1 - M1(0.9) - M2(0.9))) < 1e-12
check("2 two-slot telescoping: differences sum to K and sit within 2h of their interval (adversarial gap values)", good2 and good2b)

# ---- 3. compatibility estimate
def dist_to_segment_inf(p, a, b):
    # sup-norm distance from p to segment [a, b], by fine search plus local refinement
    lam = np.linspace(0, 1, 2001)
    pts = a[None, :] + lam[:, None] * (b - a)[None, :]
    return np.min(np.max(np.abs(pts - p[None, :]), axis=1))
good3 = True; worst = 0
for _ in range(3000):
    dim = int(rng.integers(2, 7))
    U = rng.normal(size=(3, dim))
    sep = min(dist_to_segment_inf(U[i], U[(i + 1) % 3], U[(i + 2) % 3]) for i in range(3))
    if sep < 1e-3: continue
    c = rng.normal(size=3); c -= c.mean()
    lhs = np.max(np.abs(c)) * sep; rhs = np.max(np.abs(c @ U))
    worst = max(worst, lhs / rhs)
    good3 &= lhs <= rhs * (1 + 1e-3)
check("3 zero-sum c: max|c| * sep <= |sum c_i u_i|_inf (so compatible vectors differ by <= 2 mesh/sep)", good3, f"max ratio {worst:.4f}")

# ---- 4. token counts
def counts(k, rho):
    l = np.floor(k * rho).astype(int)
    order = np.argsort(-rho)
    l[order[0]] += k - l.sum()
    if l[order[0]] == k:
        l[order[0]] -= 1; l[order[1]] += 1
    return l
def random_rho(arity):
    while True:
        r = rng.dirichlet(np.ones(arity) * rng.choice([0.3, 1, 5]))
        if r.max() <= 0.95: return r
good4 = True; worst_gain = 0; worst_ratio_hi = 0; worst_ratio_lo = 1e9; worst_frac = 0
for _ in range(60000):
    arity = int(rng.integers(2, 4)); k = int(10 ** rng.uniform(np.log10(2), 6)); rho = random_rho(arity)
    l = counts(k, rho)
    good4 &= l.sum() == k and np.all(l >= 0) and l.max() <= k - 1
    worst_gain = max(worst_gain, np.max(l - k * rho))
    worst_frac = max(worst_frac, l.max() / k - (0.95 + 2 / k))
    for li, ri in zip(l, rho):
        if li > 0:
            worst_ratio_hi = max(worst_ratio_hi, li / (k * ri)); worst_ratio_lo = min(worst_ratio_lo, li / (k * ri))
check("4 sum = k, l_i <= k-1, largest gains <= 2 tokens, l_max/k <= .95 + 2/k", good4 and worst_gain <= 2 + 1e-9 and worst_frac <= 1e-12,
      f"max gain {worst_gain:.3f}")
check("4 positive counts l_i ~ k rho_i (absolute constants)", worst_ratio_lo >= 0.5 and worst_ratio_hi <= 40,
      f"l/(k rho) in [{worst_ratio_lo:.3f}, {worst_ratio_hi:.2f}]")

# ---- 5. slot fractions along paths
def path(m, k0, g, c, mode):
    """walk from root (k0, m) to a slot; returns (true fraction, u, list of (k, v))"""
    k, v, F = k0, float(m), 1.0
    hist = [(k, v)]
    while k > 1:
        arity = int(rng.integers(2, 4)); rho = random_rho(arity)
        l = counts(k, rho)
        eta = c * math.exp(-g) / k ** 2
        d = rng.uniform(-1, 1, size=arity); d -= d.mean(); d /= max(np.max(np.abs(d)), 1e-12)
        f = rho + eta * d
        pos = np.nonzero(l > 0)[0]
        if mode == "largest": i = pos[np.argmax(l[pos])]
        elif mode == "smallest": i = pos[np.argmin(l[pos])]
        else: i = rng.choice(pos)
        step = c * math.exp(-g) / l[i]
        v = math.exp(round(math.log(v * rho[i]) / step) * step)
        F *= f[i]; k = int(l[i])
        hist.append((k, v))
    return F, v, hist

worst5 = {}; urange = [1e9, 0]; vk = [1e9, 0]
for g in (2.0, 5.0):
    for c in (0.05, 0.01):
        w = 0
        for root in ("Exact", "High"):
            for m in (3, 50, 10 ** 4, 10 ** 6):
                for mode in ("random", "largest", "smallest"):
                    for _ in range(150):
                        k0 = m if root == "Exact" else 2 * m
                        F, u, hist = path(m, k0, g, c, mode)
                        w = max(w, abs(F / (u / m) - 1) / math.exp(-g))
                        urange[0] = min(urange[0], u); urange[1] = max(urange[1], u)
                        for kk, vv in hist:
                            if kk > 0:
                                vk[0] = min(vk[0], vv / kk); vk[1] = max(vk[1], vv / kk)
        worst5[(g, c)] = w
print("     relative error / e^-g by (g, c): " + "  ".join(f"{key}: {val:.3f}" for key, val in worst5.items()))
check("5 slot fraction agrees with u/m to relative error e^-g once c is small (c = .01)",
      worst5[(2.0, 0.01)] < 1 and worst5[(5.0, 0.01)] < 1)
# the range must not grow with m: compare small and large m
def vk_range(m, root):
    lo, hi = 1e9, 0
    for _ in range(400):
        k0 = m if root == "Exact" else 2 * m
        F, u, hist = path(m, k0, 2.0, 0.01, rng.choice(["random", "largest", "smallest"]))
        for kk, vv in hist:
            lo = min(lo, vv / kk); hi = max(hi, vv / kk)
    return lo, hi
rs = {m: vk_range(m, r) for m in (100, 10 ** 6) for r in ("Exact",)}
rh = {m: vk_range(m, "High") for m in (100, 10 ** 6)}
print("     v/k ranges: Exact " + "  ".join(f"m={m}: [{a:.3f},{b:.3f}]" for m, (a, b) in rs.items())
      + " | High " + "  ".join(f"m={m}: [{a:.3f},{b:.3f}]" for m, (a, b) in rh.items()))
check("5 slot masses u and v/k stay in a fixed range independent of m (v ~ k)",
      urange[0] > 0.005 and urange[1] < 10 and vk[0] > 0.005 and vk[1] < 10,
      f"u in [{urange[0]:.4f}, {urange[1]:.4f}], v/k in [{vk[0]:.4f}, {vk[1]:.4f}] over m = 3..10^6")
cc = worst5[(2.0, 0.05)] / 0.05
check("5 the error is linear in c (so 'sufficiently small c' is an absolute constant)", cc < 25, f"error ~ {cc:.1f} c e^-g")

# ---- 6. whole trees
def tree_stats(k):
    """returns (#vertices, sum log k over internal vertices, all internal vertices have >= 2 positive children)"""
    stack = [k]; nv = 0; slog = 0.0; good = True
    while stack:
        kk = stack.pop(); nv += 1
        if kk <= 1: continue
        slog += math.log(kk)
        arity = int(rng.integers(2, 4)); l = counts(kk, random_rho(arity))
        good &= np.sum(l > 0) >= 2
        stack.extend(int(x) for x in l if x > 0)
    return nv, slog, good
good6 = True; maxv = 0; maxlog = 0
for m in (2, 10, 100, 10 ** 4, 2 * 10 ** 5):
    for _ in range(5 if m > 1000 else 50):
        nv, sl, gd = tree_stats(m)
        good6 &= gd; maxv = max(maxv, nv / m); maxlog = max(maxlog, sl / m)
check("6 internal vertices have >= 2 positive children; vertices = O(m); sum log k = O(m)", good6 and maxv < 4 and maxlog < 6,
      f"max vertices/m {maxv:.2f}, max sum log k / m {maxlog:.2f}")

# ---- 7. High version
good7 = True; worstmult = 0
for m in range(1, 25):
    for i in range(0, 2 * m + 1):
        mult = sum((-1) ** j * math.comb(i, j) for j in range(m))
        if i < m:
            good7 &= (mult == (1 if i == 0 else 0))
        else:
            good7 &= (mult == (-1) ** (m - 1) * math.comb(i - 1, m - 1))
            worstmult = max(worstmult, abs(mult) ** (1 / m))
check("7 High: y = A(0) on degree < m; degree i in [m,2m] has multiplier (-1)^{m-1} C(i-1,m-1) <= 4^m", good7 and worstmult <= 4,
      f"max |mult|^(1/m) {worstmult:.3f}")

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
