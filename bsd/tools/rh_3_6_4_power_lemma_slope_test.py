#!/usr/bin/env python3
"""Round 228: RH paper §3.6.4 (power lemma, Lemma 3.118): the inclusion-exclusion and the slope test.

 1. Inclusion-exclusion: with K(S) = K(S minus i) for a high mark i in S and K(S) = 0 for a low mark in S,
    U = sum_{S proper subset of [k]} (-1)^{k-1-|S|} K(S) equals the prescribed value whenever a high mark exists
    (pairing S with S+i).  With every mark low the sum is (-1)^{k+1} * raw, not 0: that is why the slope test is
    needed to choose between U and zero.  Checked symbolically for k <= 6 with K(S) = raw * prod_{i in S}[f_i > a]
    and with random K values obeying only the two rules.
 2. Example 3.119 (P = 2): f1 + f2 = 1, so outside the tolerance interval exactly one of the two subtractions applies.
 3. The slope test.  Marks i = 1..k (k < P) with fractions f_i, slopes u_i in [L, 2L] on AB' (bins start at L/2),
    remainder of fraction 1 - sum f_i and slope -t < 0; b_i = u_i + t, theta = a sum b_i - t from bin midpoints,
    s = sum f_i u_i - (1 - sum f_i) t from true slopes (binning to relative precision h_{k-1} = h_k / H).
    Claim: if some |f_i - a| > h_k/4 and s <= 3L, then s >= theta forces a mark above a + h_{k-1}, and
    s <= theta forces a mark below a - h_{k-1}.  We sample adversarially, find the least H for which no violation
    occurs, compare with the paper's two bounds sum b_i <= 3(L+t)/a and <= 6(L+t)/a, and show that small H fails.
"""
import itertools, sys
import numpy as np

rng = np.random.default_rng(228)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

# ---- 1. inclusion-exclusion
good_ideal = True; allow_check = True
for k in range(1, 7):
    for x in itertools.product([0, 1], repeat=k):   # x_i = 1 high, 0 low
        U = sum((-1) ** (k - 1 - len(S)) * np.prod([x[i] for i in S]) if S else (-1) ** (k - 1)
                for r in range(k) for S in itertools.combinations(range(k), r))
        prescribed = np.prod(x)
        if any(x):
            good_ideal &= (U == prescribed)
        else:
            allow_check &= (U == (-1) ** (k + 1))
check("1 ideal model: U equals the prescribed value whenever some mark is high (k <= 6, all patterns)", good_ideal)
check("1 with every mark low, U = (-1)^{k+1} raw != 0, so the slope test must choose", allow_check)

# random K obeying only the rules: K(S) = 0 if S has a low mark, K(S) = K(S - i) for high i in S
good_rand = True
for _ in range(2000):
    k = int(rng.integers(1, 7)); x = rng.integers(0, 2, size=k)
    if not x.any(): continue
    # base values on subsets of low marks only matter if S has no low mark: S subset of high marks -> K(S)=K(empty)
    raw = rng.normal()
    def K(S):
        if any(x[i] == 0 for i in S): return 0.0
        return raw
    U = sum((-1) ** (k - 1 - r) * K(S) for r in range(k) for S in itertools.combinations(range(k), r))
    good_rand &= abs(U - K(tuple(range(k)))) < 1e-12
check("1 random values obeying the two rules: U = prescribed value K([k]) (2000 cases)", good_rand)
# the cancellation is by pairing: check the unpaired subset is the complement of the high mark
def pairing_ok(k, i):
    subsets = [frozenset(S) for r in range(k) for S in itertools.combinations(range(k), r)]
    unpaired = [S for S in subsets if (i not in S and (S | {i}) not in subsets) or (i in S and (S - {i}) not in subsets)]
    return unpaired == [frozenset(range(k)) - {i}]
check("1 pairing S <-> S+i leaves exactly the complement of the high mark", all(pairing_ok(k, i) for k in range(1, 7) for i in range(k)))

# ---- 2. Example 3.119
h = 0.05
fs = rng.uniform(0, 1, 100000)
ex = [(f1 > 0.5 + h) + (1 - f1 > 0.5 + h) for f1 in fs if abs(f1 - 0.5) > h]
check("2 Example 3.119: outside the tolerance exactly one subtraction applies", all(e == 1 for e in ex))

# ---- 3. slope test
def violations(P, k, H, eps=0.05, trials=200000, adversarial=True):
    a = 1.0 / P
    hk = eps * H ** (k - P); hk1 = hk / H
    L = 1.0
    bad = 0; maxsum3 = 0; maxsum6 = 0
    for _ in range(trials):
        t = L * 10 ** rng.uniform(-3, 2)
        u = rng.uniform(L, 2 * L, size=k)
        # true slopes within relative precision hk1 of midpoints
        ut = u * (1 + rng.uniform(-hk1, hk1, size=k)) if adversarial else u
        tt = t * (1 + rng.uniform(-hk1, hk1))
        # fractions: near a, one deviating mark by > hk/4, others within a small window, sum < 1
        f = a + rng.uniform(-hk1 * 1.5, hk1 * 1.5, size=k)
        j = rng.integers(k)
        f[j] = a + rng.choice([-1, 1]) * hk * rng.uniform(0.25, 3)
        if rng.random() < 0.3:  # also allow far-off marks
            f[rng.integers(k)] = rng.uniform(0, 2 * a)
        if np.any(f < 0) or f.sum() >= 1: continue
        if np.max(np.abs(f - a)) <= hk / 4: continue
        s = np.sum(f * ut) - (1 - f.sum()) * tt
        if s > 3 * L: continue
        b = u + t
        theta = a * b.sum() - t
        high = np.any(f > a + hk1); low = np.any(f < a - hk1)
        if s >= theta:
            maxsum3 = max(maxsum3, b.sum() / ((L + t) / a))
            if not high: bad += 1
        if not low:  # the paper's second bound is derived assuming no mark below a - h_{k-1}
            maxsum6 = max(maxsum6, b.sum() / ((L + t) / a))
        if s <= theta:
            if not low: bad += 1
    return bad, maxsum3, maxsum6

results = {}
for P in (2, 3, 5):
    for k in range(1, P):
        row = []
        for H in (2, 4, 8, 16, 32, 64, 128):
            bad, m3, m6 = violations(P, k, H, trials=40000)
            row.append((H, bad, m3, m6))
        results[(P, k)] = row
        least = next((H for H, bad, _, _ in row if bad == 0 and all(b == 0 for HH, b, _, _ in row if HH >= H)), None)
        print(f"     P={P} k={k}: violations by H " + " ".join(f"{H}:{b}" for H, b, _, _ in row) + f"  least safe H {least}")
# paper's bounds on sum b_i in the two cases (normalized by (L+t)/a)
m3 = max(r[2] for row in results.values() for r in row); m6 = max(r[3] for row in results.values() for r in row)
check("3 case s >= theta: sum b_i <= 3(L+t)/a", m3 <= 3 + 1e-9, f"max {m3:.3f}")
check("3 no mark below a - h_{k-1} and s <= 3L: sum b_i <= 6(L+t)/a", m6 <= 6 + 1e-9, f"max {m6:.3f}")
big = all(row[-1][1] == 0 and row[-2][1] == 0 for row in results.values())
check("3 dichotomy holds for large H (no violation at H = 64, 128 in any (P, k))", big)
small = any(row[0][1] > 0 for row in results.values())
check("3 control: it fails for small H, so 'H sufficiently large' is needed", small)
# confirm at large H with many more trials for the hardest case
bad, _, _ = violations(5, 4, 128, trials=300000)
check("3 P=5, k=4, H=128: 300000 adversarial samples, no violation", bad == 0, f"{bad}")

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
