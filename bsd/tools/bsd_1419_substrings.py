#!/usr/bin/env python3
"""Round 98: BSD §14.3, Lemma 14.19's counting step (14.12) and the shape of l0 (nondecreasing, concave,
1-Lipschitz), in an honest linear model over F_3: digits are coordinates; a family supported through N is built
from a subspace H_N closed under the left shift with zero fill, H_t = prefix projection (t <= N) or zero padding
(t > N); G(t, w) = words of width w all of whose width-t substrings lie in H_t."""
import random, sys, os
random.seed(98)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sha_278_block_counting.py")).read().split("T = 14")[0]
ns = {}; exec(src, ns)
rank, nullspace, p = ns["rank"], ns["nullspace"], ns["p"]
def span_basis(vs):
    out = []
    for v in vs:
        if rank(out + [v]) > len(out): out.append(v)
    return out
def shift(v): return v[1:] + [0]
def build(N, k):
    gens = [[random.randrange(p) for _ in range(N)] for _ in range(k)]
    H = []
    frontier = gens
    while frontier:
        new = []
        for v in frontier:
            if any(v) and rank(H + [v]) > len(H):
                H.append(v); new.append(shift(v))
        frontier = new
    return H
def Ht(H, N, t):
    if t <= 0: return []
    if t <= N: return span_basis([v[:t] for v in H])
    return [v + [0]*(t - N) for v in H]
def dimG(H, N, t, w):
    """dim of {x in F^w : every width-t substring lies in H_t}"""
    Hb = Ht(H, N, t)
    # complement equations: x[i:i+t] in span(Hb)  <=>  annihilators of span(Hb) vanish on it
    ann = nullspace(Hb, t) if Hb else [[int(a == b) for b in range(t)] for a in range(t)]
    rows = []
    for i in range(0, w - t + 1):
        for a in ann:
            rows.append([0]*i + a + [0]*(w - t - i))
    return w - (rank(rows) if rows else 0)
good_shape = good_1412 = True; cases = 0
for trial in range(25):
    N = random.randrange(4, 9); k = random.randrange(1, 3)
    H = build(N, k)
    l0 = [len(Ht(H, N, t)) for t in range(0, N + 4)]
    inc = [l0[t] - l0[t - 1] for t in range(1, len(l0))]
    good_shape &= all(0 <= d <= 1 for d in inc) and all(inc[i] >= inc[i + 1] for i in range(len(inc) - 1))
    for t in range(1, N + 3):
        r0 = l0[t] - l0[t - 1]
        for w in range(t, t + 6):
            good_1412 &= dimG(H, N, t, w) == l0[t] + (w - t)*r0
            cases += 1
check(good_shape, "l0 is nondecreasing, concave and 1-Lipschitz (25 random families supported through N)")
check(good_1412, f"(14.12) |G(t, w)| = l0(t) + (w - t) r0(t) with r0 the left increment, in all {cases} cases")
# control: a family that is not substring-compatible (H_N not closed under the shift) breaks (14.12)
bad = 0
for trial in range(25):
    N = random.randrange(4, 8)
    H = [[random.randrange(p) for _ in range(N)] for _ in range(2)]
    l0 = [len(Ht(H, N, t)) for t in range(0, N + 3)]
    for t in range(2, N + 2):
        r0 = l0[t] - l0[t - 1]
        for w in range(t + 1, t + 4):
            bad += dimG(H, N, t, w) != l0[t] + (w - t)*r0
check(bad > 0, f"control: without closure under substrings (14.12) fails ({bad} cases), so the proof's use of "
      "substring compatibility is needed")

# Def 14.15: the crossing primes between X and X e^c have sum of log l / l -> c (partial summation + PNT)
import math
def primes_upto(n):
    sv = bytearray([1])*(n + 1); sv[0] = sv[1] = 0
    for i in range(2, int(n**.5) + 1):
        if sv[i]: sv[i*i::i] = bytearray(len(sv[i*i::i]))
    return sv
sv = primes_upto(3*10**7)
for X, c in ((10**5, 1.0), (10**6, 1.0), (10**6, 2.0), (10**7, 1.0)):
    hi = int(X*math.exp(c))
    tot = sum(math.log(l)/l for l in range(X + 1, hi + 1) if sv[l])
    check(abs(tot - c) < 0.01, f"sum of log l/l over primes in ({X}, {X}e^{c:g}] = {tot:.4f} -> {c}: total duration / "
          "v_high -> (h_low - h_high)(l_low - l_high)")

# Lemma 14.16 upper bound: for a stable cut I (prefix and suffix projections of equal width coincide),
# |I_j| - |I_{j-1}| >= |I_1|, where I_j is the part supported on the first j blocks; hence |I_1| <= |I| a'/w.
fam = ns["family"]
def nopad_family(cons, l):
    # windows only inside the word (no padding): a stationary (shift of finite type) family
    def X(w):
        rows = []
        for s0 in range(0, w - l + 1):
            for c in cons:
                rows.append([0]*s0 + c + [0]*(w - l - s0))
        return nullspace(rows, w) if rows else [[int(a == b) for b in range(w)] for a in range(w)]
    return X
good = True; tested = 0
for trial in range(30):
    l = 3; cons = [[random.randrange(p) for _ in range(l)]]
    X = nopad_family(cons, l)
    a1, J = 3, 4; w = a1*J
    I = X(w)
    # stability check: prefix and suffix projections of width w - a1 coincide (as spans)
    pre = span_basis([v[:w - a1] for v in I]); suf = span_basis([v[a1:] for v in I])
    if not (len(pre) == len(suf) == len(span_basis(pre + suf))): continue
    tested += 1
    def supp_dim(j):
        # dim of {v in span I : v vanishes beyond the first j blocks}
        outside = list(range(j*a1, w))
        if not outside: return len(I)
        A = [[I[b][i] for b in range(len(I))] for i in outside]
        return len(nullspace(A, len(I)))
    d = [supp_dim(j) for j in range(0, J + 1)]
    good &= all(d[j] - d[j - 1] >= d[1] for j in range(1, J + 1)) and d[1]*J <= d[J]
check(good and tested >= 5, f"Lemma 14.16: for stable cuts I, |I_j| - |I_(j-1)| >= |I_1| and so |I_1| <= |I| a'/w "
      f"({tested} stationary families)")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
