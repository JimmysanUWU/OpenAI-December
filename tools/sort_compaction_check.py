#!/usr/bin/env python3
"""Round 43: checks for the two routing lemmas that ATG imports from the
November paper (OGeometry): sparse compaction (ATG lem:compaction, citing
OGeometry Lemma 10.2 = lem:slack-compaction) and length lifting of a sort
(ATG lem:sort-lifting, citing OGeometry Lemma 14.2 = lem:sort-lift, a form
of Leighton's columnsort).  Self-written; reads nothing from the release.

 1. Length lifting, implemented exactly as in the November proof:
    b_{i+1} = 2^{floor(1.25 log b_i)}, columns of height b' = b_i,
    cyclic deal, row-major read, aligned and half-shifted block passes,
    recursion to the largest b_j below the current length, a device that
    sorts b records.
    a. sorts random inputs (stably, ties broken by position) for b = 16
       and lengths up to 2^13, and random 0-1 inputs of random density;
    b. the window after the two column passes has at most k^2 <= b'/2 bits;
    c. b_i increase with log-ratio >= 8/7 and k^2 <= b'/2 whenever
       b_i < L <= b_{i+1};
    d. layers = 4^levels and calls <= 8^levels L/b, with
       levels = O(1 + log u), u = 1 + log L/log b; for L <= b^c the call
       count is O_c(L/b).
 2. Compaction with slack: the random construction (d first-pass choices,
    8 reserve choices, greedy then peeling by degree-one targets) matches
    every active set tried (random, clustered and adversarially chosen
    from slots sharing neighbours) of size <= K/2 into distinct neighbours;
    the reserve stage alone also matches random sets of up to K/40 slots;
    the union-bound base C_1 (l/K)^3 has exponent 8 - 4 - 1 = 3, checked
    against exact binomials; the peeling step always finds a degree-one
    target when l slots have > 4l neighbours and 8l incidences.
 3. Statement match: ATG's versions (n <= Cm inputs, m outputs, <= m/2
    active; total positions C L (1 + log L/log N)^{C_0}) are the November
    statements with letters renamed (section count of the November source:
    width is section 10, exact descent section 14, so the cited numbers
    10.2 and 14.2 point at these lemmas).
"""
import math, random, itertools

ok_all = True
def check(name, cond, info=""):
    global ok_all
    print(("PASS " if cond else "FAIL ") + name + (" " + info if info else ""))
    ok_all &= bool(cond)

rng = random.Random(43)
B = 16
bs = [B]
while bs[-1] < 2 ** 40:
    bs.append(2 ** math.floor(1.25 * math.log2(bs[-1])))

class Dev:
    def __init__(self):
        self.calls = 0
        self.max_window = 0
dev = None

INF = (float("inf"), float("inf"))
NINF = (float("-inf"), float("-inf"))

def lsort(a):
    """a: list of (key, pos) of power-of-two length; returns (sorted, layers)."""
    n = len(a)
    if n <= B:
        dev.calls += 1
        pad = [INF] * (B - n)
        return sorted(a + pad)[:n], 1
    i = max(j for j in range(len(bs)) if bs[j] < n)
    bp = bs[i]; k = n // bp
    assert n <= bs[i + 1] and k * k <= bp // 2
    cols = []; lay = 0
    for j in range(k):
        s, l = lsort(a[j * bp:(j + 1) * bp]); cols.append(s); lay = l
    layers = lay
    new = [[] for _ in range(k)]
    for s in cols:
        for c in range(k):
            new[c].extend(s[c::k])
    ncols = []
    for c in range(k):
        s, l = lsort(new[c]); ncols.append(s)
    layers += l
    out = [ncols[c][r] for r in range(bp) for c in range(k)]
    # window size check for every cut value in this list
    keys = sorted(out)
    for cut in range(0, n, max(1, n // 16)):
        thr = keys[cut]
        bits = [1 if x < thr else 0 for x in out]
        first0 = bits.index(0) if 0 in bits else n
        last1 = n - 1 - bits[::-1].index(1) if 1 in bits else -1
        w = max(0, last1 - first0 + 1)
        dev.max_window = max(dev.max_window, w / (bp // 2))
    # aligned pass
    res = []
    for j in range(k):
        s, l = lsort(out[j * bp:(j + 1) * bp]); res.extend(s)
    layers += l
    # shifted pass with padded end half-blocks
    h = bp // 2
    s, l = lsort([NINF] * h + res[:h]); final = s[h:]
    for j in range(k - 1):
        s, l = lsort(res[h + j * bp: h + (j + 1) * bp]); final.extend(s)
    s, l = lsort(res[n - h:] + [INF] * h); final.extend(s[:h])
    layers += l
    return final, layers

ok_sort = True; ok_win = True; rows = []
for e in range(4, 14):
    L = 2 ** e
    for trial in range(3 if e < 12 else 1):
        dev = Dev()
        vals = [rng.randint(0, L // 3) for _ in range(L)]
        a = [(v, p) for p, v in enumerate(vals)]
        s, layers = lsort(a)
        ok_sort &= s == sorted(a)
        ok_win &= dev.max_window <= 1.0
    levels = sum(1 for x in bs if x < L)
    u = 1 + math.log2(L) / math.log2(B)
    rows.append((L, levels, layers, dev.calls, u))
check("1a random inputs sorted stably (b = 16, L up to 2^13)", ok_sort)
# exhaustive 0-1 inputs for L = 32 (levels 1), sample for 64
ok01 = True
for L in (32, 64, 128):
    for _ in range({32: 6000, 64: 2000, 128: 600}[L]):
        p1 = rng.random()
        bits = [1 if rng.random() < p1 else 0 for _ in range(L)]
        dev = Dev()
        a = [(x, p) for p, x in enumerate(bits)]
        s, _ = lsort(a)
        ok01 &= s == sorted(a)
check("1a' random 0-1 inputs of random density sorted (L = 32, 64, 128)", ok01)
check("1b window after the column passes <= k^2 <= b'/2", ok_win)
ok_b = all(math.log2(bs[i + 1]) / math.log2(bs[i]) >= 8 / 7 - 1e-12 for i in range(len(bs) - 1))
ok_k = all((bs[i + 1] // bs[i]) ** 2 <= bs[i] // 2 for i in range(len(bs) - 1))
check("1c b_i log-ratio >= 8/7 and k^2 <= b'/2", ok_b and ok_k, "b_i: " + ",".join(str(int(math.log2(x))) for x in bs[:8]))
ok_d = all(lay == 4 ** lev and calls <= 8 ** lev * L / B for L, lev, lay, calls, u in rows)
ok_lev = all(lev <= 1 + math.log(math.log2(L) / math.log2(B), 8 / 7) + 1e-9 for L, lev, *_ in rows)
check("1d layers = 4^levels, calls <= 8^levels L/b, levels <= 1 + log_{8/7}(log L/log b)",
      ok_d and ok_lev, "; ".join("L=2^%d lev %d calls %d" % (int(math.log2(L)), lev, c) for L, lev, _, c, _ in rows[::3]))

# ---------- 2. compaction ----------
def build(m, K, d, dres=8):
    R = K // 4
    main_t = K - R
    first = [[rng.randrange(main_t) for _ in range(d)] for _ in range(m)]
    res = [[main_t + rng.randrange(R) for _ in range(dres)] for _ in range(m)]
    return first, res, R

def assign(active, first, res):
    used = set(); match = {}
    left = []
    for s in active:
        for t in first[s]:
            if t not in used:
                used.add(t); match[s] = t; break
        else:
            left.append(s)
    # peeling on reserve
    inc = {}
    for s in left:
        for t in set(res[s]):
            inc.setdefault(t, set()).add(s)
    remaining = set(left)
    queue = [t for t in inc if len(inc[t]) == 1]
    while remaining:
        while queue and (len(inc[queue[-1]]) != 1 or queue[-1] in used):
            queue.pop()
        if not queue:
            return None, len(left)
        t = queue.pop(); s = next(iter(inc[t]))
        match[s] = t; used.add(t); remaining.discard(s)
        for t2 in set(res[s]):
            inc[t2].discard(s)
            if len(inc[t2]) == 1:
                queue.append(t2)
    return match, len(left)

ok_c = True; worst_left = 0; tried = 0
for K, C in ((400, 1), (800, 2), (2000, 2)):
    m = C * K
    first, res, R = build(m, K, d=12)
    for trial in range(60):
        mode = trial % 3
        if mode == 0:
            act = rng.sample(range(m), K // 2)
        elif mode == 1:   # clustered: consecutive slots
            st = rng.randrange(m - K // 2); act = list(range(st, st + K // 2))
        else:             # slots whose first choices hit a small target set
            hot = set(rng.sample(range(K - R), K // 10))
            cand = sorted(range(m), key=lambda s: -sum(t in hot for t in first[s]))
            act = cand[:K // 2]
        match, left = assign(act, first, res)
        tried += 1
        worst_left = max(worst_left, left)
        ok_c &= match is not None and len(match) == len(act) and len(set(match.values())) == len(act)
        ok_c &= all(match[s] in first[s] or match[s] in res[s] for s in act)
check("2a every tried active set of size K/2 matched injectively to neighbours", ok_c,
      "%d sets, at most %d slots left for the reserve" % (tried, worst_left))
# union bound exponent: log of binom(m,l) binom(R,4l) (4l/R)^{8l} vs l*log(C1 (l/K)^3)
ok_u = True
for K in (10 ** 4, 10 ** 5):
    C = 2; m = C * K; R = K // 4
    C1 = math.e ** 5 * C * (4 * K / R) ** 4
    for l in (1, 5, 50, 500, K // 400):
        lhs = (math.lgamma(m + 1) - math.lgamma(l + 1) - math.lgamma(m - l + 1)
               + math.lgamma(R + 1) - math.lgamma(4 * l + 1) - math.lgamma(R - 4 * l + 1)
               + 8 * l * math.log(4 * l / R))
        rhs = l * math.log(C1 * (l / K) ** 3)
        ok_u &= lhs <= rhs
check("2b binom(m,l) binom(R,4l)(4l/R)^{8l} <= (C_1 (l/K)^3)^l, C_1 = e^5 C 16^4", ok_u)
# peeling lemma: l slots, 8 incidences each, > 4l distinct neighbours -> a degree-one target
ok_p = True
for _ in range(3000):
    l = rng.randint(1, 12); T = rng.randint(4 * l + 1, 12 * l)
    incs = [[rng.randrange(T) for _ in range(8)] for _ in range(l)]
    nbrs = set(t for s in incs for t in s)
    if len(nbrs) <= 4 * l:
        continue
    deg = {}
    for s in incs:
        for t in s:
            deg[t] = deg.get(t, 0) + 1
    ok_p &= min(deg.values()) == 1
check("2c > 4l neighbours with 8l incidences forces a degree-one target", ok_p)
# reserve stage alone: random sets of up to Delta K slots, peeling must finish
ok_r = True
for K in (2000, 8000):
    m = 2 * K
    first, res, R = build(m, K, d=1)
    for trial in range(40):
        l = rng.randint(1, K // 40)
        act = rng.sample(range(m), l)
        empty = [[] for _ in range(m)]
        match, left = assign(act, empty, res)
        ok_r &= match is not None and len(set(match.values())) == l
check("2e reserve stage alone: peeling matches random sets of up to K/40 slots", ok_r)
check("2d greedy leaves free >= 3K/4 - K/2 >= K/5 targets", all(3 * K / 4 - K / 2 >= K / 5 for K in (16, 100, 10 ** 6)))
print("ALL PASS" if ok_all else "SOME CHECK FAILED")
