#!/usr/bin/env python3
"""Round 239: RH paper §§3.9.2.7-3.9.2.8 (a common finite average for the requests; Witt digit conditions on a cell).

 1. Matching two lists of frames (Hall): partition the circle group SO(2) into random arcs (Borel sets of small
    diameter), give arc i floor(K |A_i|) source copies and ceil(K |A_i|) target copies, and join source arc i to
    target arc j when some pair of frames has A_t^{-1} A_s = R0 (a fixed rotation).  Right multiplication preserves
    Haar measure, so Hall's condition holds and a source-saturating injection exists (bipartite matching).  Also on a
    finite group (S4 acting on itself) with blocks.  Control: rounding up at the source can break it.
 2. Exponent boxes for the scales: shifting by a required generator is injective from the source box into the target
    box extended by one in each positive direction; the length ratio tends to 1 as the box grows.
 3. Final bookkeeping: with L = C1 + log((2+b+R+(u+B)/m)/(eps lam)), delta = e^-L: U = u + O(bL) gives
    U/m = O(delta^-2), R + (u+B)/m <= delta^-1, b <= delta^-1, the deficit error O(delta^9 d (m+U) + b d delta^8)
    divided by dm is O(delta^7) <= eps; the enlarged band (a e^{-delta^9}, b) keeps log length < .62 and changes M by
    a relative O(delta^9/lam) = O(delta^8) since lam >= delta; the band transfer (rho a/(rho e^{delta^9}), rho b/rho).
 4. §3.9.2.8 in finite abelian p-groups (the use in Lemma 4.83): for U inside a sum of Z/p^{m_i}, the digit filtration
    (lower p-orders first within each entry) has successive quotients whose lengths add to length(U) = log_p |U|;
    a repeated row (the diagonal) has the length of one rectangle (Example 3.148); new rows cost length(V0/V1).
    Flatness: Tor_1^{Z/p^M}(Z/p, (Z/p^M)^k) = 0 while Tor_1(Z/p, Z/p) != 0 (control).
"""
import math, sys, itertools
import numpy as np
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import maximum_bipartite_matching

rng = np.random.default_rng(239)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

# 1. Hall on the circle
def circle_match(n_arcs, K, theta, src_round=math.floor, tgt_round=math.ceil):
    cuts = np.sort(rng.uniform(0, 1, n_arcs - 1)); edges = np.concatenate([[0], cuts, [1]])
    arcs = list(zip(edges[:-1], edges[1:])); lens = np.diff(edges)
    src = [src_round(K * l) for l in lens]; tgt = [tgt_round(K * l) for l in lens]
    def meets(a, b):  # arc a shifted by -theta (mod 1) meets arc b (open arcs)
        lo, hi = (a[0] - theta) % 1, (a[1] - theta) % 1
        segs = [(lo, hi)] if lo < hi else [(lo, 1.0), (0.0, hi)]
        return any(min(s[1], b[1]) > max(s[0], b[0]) for s in segs)
    rows, cols = [], []
    src_ids = [(i, c) for i in range(n_arcs) for c in range(src[i])]
    tgt_ids = [(j, c) for j in range(n_arcs) for c in range(tgt[j])]
    tgt_index = {}
    for k, (j, c) in enumerate(tgt_ids): tgt_index.setdefault(j, []).append(k)
    nbr = {i: [j for j in range(n_arcs) if meets(arcs[i], arcs[j])] for i in range(n_arcs)}
    for r_, (i, c) in enumerate(src_ids):
        for j in nbr[i]:
            for k in tgt_index.get(j, []):
                rows.append(r_); cols.append(k)
    if not src_ids: return True, 0, 0
    M = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(src_ids), len(tgt_ids)))
    match = maximum_bipartite_matching(M, perm_type='column')
    return bool(np.all(match >= 0)), len(src_ids), len(tgt_ids)
ok1 = True; ratios = []
for _ in range(60):
    n = int(rng.integers(5, 40)); K = int(rng.integers(50, 600)); th = rng.uniform(0, 1)
    good, ns, nt = circle_match(n, K, th)
    ok1 &= good; ratios.append(nt / max(ns, 1))
check("1 circle: floor at source, ceil at target, neighbors under R0: a source-saturating injection exists (60 cases)", ok1,
      f"target/source length ratio in [{min(ratios):.3f}, {max(ratios):.3f}]")
fails = 0
for _ in range(60):
    n = int(rng.integers(5, 40)); K = int(rng.integers(3, 20)); th = rng.uniform(0, 1)
    good, _, _ = circle_match(n, K, th, src_round=math.ceil, tgt_round=math.floor)
    fails += (not good)
check("1 control: rounding up at the source and down at the target breaks Hall in some cases", fails > 0, f"{fails}/60 fail")

# on a finite group: S4, blocks = cosets-agnostic random partition, Haar = counting
perms = list(itertools.permutations(range(4)))
idx = {p: i for i, p in enumerate(perms)}
def mul(p, q): return tuple(p[q[i]] for i in range(4))
def inv(p):
    r = [0] * 4
    for i, x in enumerate(p): r[x] = i
    return tuple(r)
ok1b = True
for _ in range(100):
    labels = rng.integers(0, 6, size=24)
    blocks = [np.nonzero(labels == b)[0] for b in range(6) if np.any(labels == b)]
    R0 = perms[int(rng.integers(24))]
    K = int(rng.integers(1, 5))
    src = [K * len(B) for B in blocks]; tgt = [K * len(B) for B in blocks]
    # neighbors: source block S, target block T joined if A_s R0^{-1} in T for some A_s in S
    nb = [[j for j, T in enumerate(blocks) if any(idx[mul(perms[s], inv(R0))] in set(T) for s in S)] for S in blocks]
    rows, cols = [], []
    sid = [(i, c) for i in range(len(blocks)) for c in range(src[i])]
    tid = [(j, c) for j in range(len(blocks)) for c in range(tgt[j])]
    tix = {}
    for k, (j, c) in enumerate(tid): tix.setdefault(j, []).append(k)
    for r_, (i, c) in enumerate(sid):
        for j in nb[i]:
            for k in tix[j]: rows.append(r_); cols.append(k)
    M = csr_matrix((np.ones(len(rows)), (rows, cols)), shape=(len(sid), len(tid)))
    ok1b &= bool(np.all(maximum_bipartite_matching(M, perm_type='column') >= 0))
check("1 finite group S4 with random blocks: right multiplication by R0^{-1} gives a perfect matching", ok1b)

# 2. exponent boxes
ok2 = True; rat = []
for n_gen in (1, 2, 3):
    for side in (3, 10, 30):
        src = set(itertools.product(*[range(side)] * n_gen))
        tgt = set(itertools.product(*[range(side + 1)] * n_gen))
        for g in range(n_gen):
            shift = tuple(1 if k == g else 0 for k in range(n_gen))
            img = {tuple(a + b for a, b in zip(v, shift)) for v in src}
            ok2 &= len(img) == len(src) and img <= tgt
        rat.append((n_gen, side, len(tgt) / len(src)))
check("2 unit shifts are injective from the source box into the extended target box; ratio -> 1", ok2 and all(r[2] < 1.11 for r in rat if r[1] == 30 and r[0] == 1),
      " ".join(f"({a},{b}):{c:.3f}" for a, b, c in rat))

# 3. final bookkeeping
ok3 = True; worst = 0
for _ in range(20000):
    b = int(rng.integers(1, 50)); R = rng.uniform(0, 20); u = rng.uniform(0, 1e4); B = rng.uniform(0, 10)
    m = int(rng.integers(1, 1000)); eps = 10 ** rng.uniform(-6, 0); lam = rng.uniform(1e-4, 0.61); d = int(rng.integers(1, 20))
    C1 = 20.0
    L = C1 + math.log((2 + b + R + (u + B) / m) / (eps * lam)); dl = math.exp(-L)
    U = u + 10 * b * L
    ok3 &= R + (u + B) / m <= 1 / dl and b <= 1 / dl and U / m <= 20 / dl ** 2
    err = (dl ** 9 * d * (m + U) + b * d * dl ** 8) / (d * m)
    worst = max(worst, err / dl ** 7)
    ok3 &= err <= eps and lam >= dl and lam + dl ** 9 < 0.62
    ok3 &= dl <= math.exp(-C1) * eps * lam / 2
    # band transfer
    rho = rng.uniform(0.1, 10); a, bb = rng.uniform(0.1, 1), rng.uniform(1.1, 2)
    lo, hi = rho * a / (rho * math.exp(dl ** 9)), rho * bb / rho
    ok3 &= abs(lo - a * math.exp(-dl ** 9)) < 1e-12 * a and abs(hi - bb) < 1e-12 * bb
    # relative change of M = m(1/a - 1/b) on enlarging the band
    Mold = m * (1 / a - 1 / bb); Mnew = m * (1 / (a * math.exp(-dl ** 9)) - 1 / bb)
    ok3 &= (Mnew - Mold) / Mold <= 10 * dl ** 9 / lam + 1e-15
check("3 deficit error / dm = O(delta^7) <= eps; U/m = O(delta^-2); band enlargement keeps lambda < .62, dM/M = O(delta^8)", ok3,
      f"max error/delta^7 = {worst:.3f}")

# 4. lengths in finite abelian p-groups
def subgroup(gens, mods):
    """all elements of the subgroup generated by gens in prod Z/mods (small)"""
    S = {tuple([0] * len(mods))}; frontier = list(S)
    while frontier:
        new = []
        for x in frontier:
            for g in gens:
                y = tuple((a + c) % mm for a, c, mm in zip(x, g, mods))
                if y not in S: S.add(y); new.append(y)
        frontier = new
    return S
def digits_vanish(x, j, order, p):
    for (e, k) in order[:j]:
        if (x[e] // p ** k) % p != 0: return False
    return True
ok4 = True
for p in (2, 3):
    for _ in range(40):
        ms = list(rng.integers(1, 3, size=int(rng.integers(1, 4))))
        mods = [p ** int(mm) for mm in ms]
        gens = [tuple(int(rng.integers(0, mm)) for mm in mods) for _ in range(int(rng.integers(1, 3)))]
        U = subgroup(gens, mods)
        order = [(e, k) for e in range(len(mods)) for k in range(int(ms[e]))]  # lower p-orders first within each entry
        sizes = [len([x for x in U if digits_vanish(x, j, order, p)]) for j in range(len(order) + 1)]
        lens = [round(math.log(sizes[j] / sizes[j + 1], p)) for j in range(len(order))]
        ok4 &= sizes[-1] == 1 and all(l in (0, 1) for l in lens) and sum(lens) == round(math.log(len(U), p))
check("4 digit filtration of U: each step has length 0 or 1, total = log_p |U| (lengths add)", ok4)
# repeated row: diagonal of two copies of Z/p^m has the length of one copy
ok4b = all(len(subgroup([(1, 1)], [p ** m, p ** m])) == p ** m for p in (2, 3, 5) for m in (1, 2, 3))
check("4 Example 3.148: the diagonal in two copies of a rectangle has the length of one", ok4b)
# new rows on V0: the joint image of new rows on V0 is V0/V1
ok4c = True
for _ in range(50):
    p = 3; mods = [9, 9, 3]
    gens = [tuple(int(rng.integers(0, mm)) for mm in mods) for _ in range(2)]
    V0 = subgroup(gens, mods)
    w = tuple(int(c) for c in rng.integers(0, 9, size=3))
    row = lambda x: sum(a * c for a, c in zip(x, w)) % 9
    V1 = {x for x in V0 if row(x) == 0}
    image = {row(x) for x in V0}
    ok4c &= len(V0) == len(V1) * len(image)
check("4 a new row on V0: |image| = |V0/V1|, so its cost is the length of V0/V1", ok4c)
# flatness: Tor_1^{Z/p^M}(Z/p, T) via the periodic resolution: ker(p on T)/im(p^{M-1} on T)
def tor1(p, M, T_mods):
    # T = prod Z/T_mods as Z/p^M-module; Tor_1(Z/p, T) = {t : p t = 0} / p^{M-1} T
    elems = list(itertools.product(*[range(mm) for mm in T_mods]))
    ker = [x for x in elems if all((p * a) % mm == 0 for a, mm in zip(x, T_mods))]
    im = {tuple((p ** (M - 1) * a) % mm for a, mm in zip(x, T_mods)) for x in elems}
    return len(ker) // len(im)
check("4 flatness: Tor_1^{Z/p^M}(Z/p, free) = 0; control Tor_1(Z/p, Z/p) != 0",
      all(tor1(p, M, [p ** M] * k) == 1 for p in (2, 3) for M in (2, 3) for k in (1, 2)) and tor1(3, 2, [3]) == 3)

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
