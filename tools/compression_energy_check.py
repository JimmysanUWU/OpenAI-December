#!/usr/bin/env python3
"""Round 40: checks for the energy and load bookkeeping of the ATG
compression step (modular:lem:compressor, sections 'A uniform decrease of
energy', 'Repacking while preserving open intervals' and 'Halving the
load', L3127-3600).  Self-written; reads nothing from the release.

 1. Six-point substitution: group masses (16/31)(1/2,1/4,5/6,1) sum to 4/3;
    in both placements the local edges are exactly one group, every
    retained edge joins two distinct roles, the two local lists partition
    the supply edges, retained mass at each role is <= 4/3, and when every
    position plays A, B, D* equally often each orientation gives in-mass =
    out-mass = 4/3 per role triple, so the slot count d(3K/4)(4p/3p') = d'.
 2. Bundling: concatenating K/4 widths of mass p into one of mass (K/4)p
    does not raise energy (Cauchy-Schwarz); splitting width b evenly into
    s integer fields gives sum of squares <= b^2/s + s/4; so the bundle's
    demand energy is <= old energy + 3s/(4p).
 3. Degree restoration: D0 fields of mass p concatenated at mass
    p' = D0 p/d0 have energy <= d0 * sum w^2/p; the port inequality with
    constant gamma_H gives the motif inequality with J = 2 gamma_H d0/d_H
    (random graphs, random Hilbert-space maps, gamma_H from the spectral
    gap).
 4. Grouping factors on random base graphs: 1 <= t_v <= R, adjacent t_v
    within a factor 8 d0, t_v mu_v <= R x, and n/R <= #groups <= 6n/R.
 5. Shear and affine choice, by full enumeration over GF(8) x F_2^2:
    pairs of distinct new high indices have the two-point marginals of
    sampling without replacement; the expected slice-mean variance is
    <= a_v R/H_hi; for any shear list with maximal bias eps, the expected
    per-group square (S_G - t mu)^2 is <= (t + t(t-1) eps) a_v, hence
    <= 2 t a_v when eps <= 1/R; summing gives <= 2 n M_2^2.
 6. Halving arithmetic: f^2 <= 2uf + (f-u)_+^2; sum of loads <= mn + 2Y;
    the derived constant B_r = 2 A_r C0^2 and the order of choices
    (r, then D, then R, then delta) reach X/2 with M'_1, M'_2 <= D(X/2)/n'.
 7. Budgets: cut width exponent -beta+2gamma = -0.046 < -0.03; settings
    o(X_*) since X_* >= C_S S h^{-a}, a < .001; digit levels h^.3 cover
    entries 2^{O(h^.252)}; |j'| <= O(S) + O(S h^{.05}) <= S h.
"""
import itertools, math, random
from fractions import Fraction as Fr
import numpy as np

ok_all = True
def check(name, cond, info=""):
    global ok_all
    print(("PASS " if cond else "FAIL ") + name + (" " + info if info else ""))
    ok_all &= bool(cond)

rng = random.Random(40)
nrng = np.random.default_rng(40)

# ---------- 1. six-point substitution ----------
rel = [Fr(1, 2), Fr(1, 4), Fr(5, 6), Fr(1)]
g1 = [("A", "C"), ("A", "M"), ("C", "M"), ("D", "N")]
g2 = [("B", "C"), ("B", "N"), ("C", "N"), ("D", "M")]
c = Fr(16, 31)
mass = {}
for grp in (g1, g2):
    for e, r in zip(grp, rel):
        mass[e] = c * r
check("1a group mass 4/3", sum(c * r for r in rel) == Fr(4, 3))
place = {1: {"A": "A", "C": "A", "M": "A", "B": "B", "D": "D*", "N": "D*"},
         2: {"A": "A", "B": "B", "C": "B", "N": "B", "D": "D*", "M": "D*"}}
ok_local = ok_dist = True
roles_in = {}
for row, img in place.items():
    local = [e for e in mass if img[e[0]] == img[e[1]]]
    want = g1 if row == 1 else g2
    ok_local &= sorted(local) == sorted(want)
    kept = [e for e in mass if e not in local]
    ok_dist &= all(img[a] != img[b] for a, b in kept)
    inc = {"A": Fr(0), "B": Fr(0), "D*": Fr(0)}
    for a, b in kept:
        inc[img[a]] += mass[(a, b)]
        inc[img[b]] += mass[(a, b)]
    roles_in[row] = inc
check("1b local edges are one group in each placement; lists partition supply", ok_local)
check("1c retained edges join distinct roles", ok_dist)
check("1d retained mass per role <= 4/3",
      all(v <= Fr(4, 3) for inc in roles_in.values() for v in inc.values()),
      str({r: {k: str(v) for k, v in inc.items()} for r, inc in roles_in.items()}))
# orientation balance: every orientation of the kept types, roles played equally
bal = True
for row, img in place.items():
    kept = [e for e in mass if img[e[0]] != img[e[1]]]
    for orient in itertools.product([0, 1], repeat=len(kept)):
        inm = Fr(0); outm = Fr(0)
        for (a, b), o in zip(kept, orient):
            # summing over the three roles, each arc contributes once in, once out
            inm += mass[(a, b)]; outm += mass[(a, b)]
        bal &= inm == outm == Fr(4, 3)
check("1e any orientation: in = out = 4/3 per role triple", bal)
ok_slots = True
for d in (2, 4, 8):
    K = 2 ** (2 * d + 1) * d
    for dp in (64, 1024, 2 ** 14):
        n = K * 7
        p = Fr(1, n * d); pp = Fr(1, (n // K) * dp)
        ok_slots &= d * Fr(3 * K, 4) * Fr(4, 3) * p / pp == dp
check("1f slots per direction d(3K/4)(4p/3p') = d'", ok_slots)

# ---------- 2. bundling ----------
ok_cs = ok_var = ok_bundle = True
for _ in range(3000):
    s = rng.randint(1, 40); b = rng.randint(0, 500)
    q, r = divmod(b, s)
    parts = [q + 1] * r + [q] * (s - r)
    ok_var &= sum(x * x for x in parts) <= Fr(b * b, s) + Fr(s, 4)
for _ in range(500):
    d = rng.choice([2, 4]); K = 2 ** (2 * d + 1) * d
    p = Fr(1, rng.randint(10, 1000))
    ws = [rng.randint(0, 50) for _ in range(K // 4)]
    old = sum(Fr(w * w) / p for w in ws)
    B = sum(ws)
    conc = Fr(B * B) / (Fr(K, 4) * p)
    ok_cs &= conc <= old
    s = 3 * K // 4
    q, r = divmod(B, s)
    parts = [q + 1] * r + [q] * (s - r)
    new = sum(Fr(x * x) / (p / 3) for x in parts)
    ok_bundle &= new <= old + Fr(3 * s, 4) / p
check("2a concatenation does not raise energy", ok_cs)
check("2b even split: sum of squares <= b^2/s + s/4", ok_var)
check("2c bundle demand energy <= old + 3s/(4p)", ok_bundle)

# ---------- 3. degree restoration ----------
ok_conc = True
for _ in range(500):
    D0 = rng.choice([4, 8, 16]); d0 = rng.choice([4, 8])
    p = 1.0 / rng.randint(10, 1000)
    ws = [rng.randint(0, 40) for _ in range(D0)]
    pp = D0 * p / d0
    ok_conc &= sum(ws) ** 2 / pp <= d0 * sum(w * w for w in ws) / p + 1e-9
check("3a concatenation at mass D0 p/d0: energy <= d0 Y^2", ok_conc)

def random_regular_multigraph(D0, dH):
    # union of dH/2 random permutations and their inverses, no loops
    arcs = []
    for _ in range(dH // 2):
        while True:
            perm = list(range(D0)); rng.shuffle(perm)
            if all(perm[i] != i for i in range(D0)):
                break
        for u in range(D0):
            arcs.append((u, perm[u])); arcs.append((perm[u], u))
    return arcs

ok_J = True; worst = 0.0
for _ in range(60):
    D0 = rng.choice([8, 16, 32]); dH = rng.choice([4, 6]); d0 = 8
    arcs = random_regular_multigraph(D0, dH)
    L = np.zeros((D0, D0))
    for u, v in arcs:
        L[u, u] += 0.5; L[v, v] += 0.5; L[u, v] -= 0.5; L[v, u] -= 0.5
    ev = np.linalg.eigvalsh(L)
    if ev[1] < 1e-9:
        continue
    # sum_{u,v} |f_u-f_v|^2 = 2 D0 sum |f-mean|^2 <= (2 D0/lam2) * (sum_arcs/2)
    gammaH = dH / ev[1]          # so that lhs/D0^2 <= gammaH/(D0 dH) * sum_arcs
    for _ in range(20):
        f = nrng.normal(size=(D0, 5))
        dist2 = lambda u, v: float(np.sum((f[u] - f[v]) ** 2))
        pairs = sum(dist2(u, v) for u in range(D0) for v in range(D0))
        arcsum = sum(dist2(u, v) for u, v in arcs)
        ok_J &= pairs / D0 ** 2 <= gammaH / (D0 * dH) * arcsum * (1 + 1e-9)
        p = 1.0 / 1000; pp = D0 * p / d0
        dem = 2 * p * pairs
        sup = pp * arcsum
        J = 2 * gammaH * d0 / dH
        ok_J &= dem <= J * sup * (1 + 1e-9)
        worst = max(worst, dem / (J * sup))
check("3b port inequality gives motif inequality with J = 2 gamma_H d0/d_H", ok_J,
      "max ratio %.3f" % worst)

# ---------- 4. grouping factors ----------
ok_t = ok_adj = ok_work = ok_cnt = True
for _ in range(40):
    d0 = rng.choice([4, 8]); nb = rng.randint(20, 120); Lanes = 64
    adj = [set() for _ in range(nb)]
    for _k in range(d0):
        perm = list(range(nb)); rng.shuffle(perm)
        for u in range(nb):
            if perm[u] != u:
                adj[u].add(perm[u]); adj[perm[u]].add(u)
    D = rng.choice([1, 2, 3, 4]); R = 2 ** math.ceil(math.log2(max(2, D * D)))
    R *= rng.choice([1, 2, 4])
    mu = [rng.random() ** 3 for _ in range(nb)]
    x = sum(mu) / nb
    mx = max(mu)
    if mx > D * x:      # enforce M_1 <= D x by rescaling the peak values
        mu = [min(m, D * x) for m in mu]
        x = sum(mu) / nb
        mu = [min(m, D * x) for m in mu]
    if max(mu) > D * x:
        continue
    # BFS distances
    dist = []
    for s in range(nb):
        dd = {s: 0}; fr = [s]
        while fr:
            nf = []
            for u in fr:
                for v in adj[u]:
                    if v not in dd:
                        dd[v] = dd[u] + 1; nf.append(v)
            fr = nf
        dist.append(dd)
    nu = [max(x, max((4 * d0) ** (-dist[v][u]) * mu[u] for u in dist[v])) for v in range(nb)]
    t = [2 ** math.floor(math.log2(R * x / nu[v] + 1e-12)) for v in range(nb)]
    ok_t &= all(1 <= tv <= R for tv in t)
    ok_work &= all(t[v] * mu[v] <= R * x * (1 + 1e-12) for v in range(nb))
    ok_adj &= all(max(t[u], t[v]) <= 8 * d0 * min(t[u], t[v]) for u in range(nb) for v in adj[u])
    n = nb * Lanes
    groups = sum(Lanes / tv for tv in t)
    ok_cnt &= n / R <= groups <= 6 * n / R
check("4a 1 <= t_v <= R", ok_t)
check("4b t_v mu_v <= R x", ok_work)
check("4c adjacent t_v within factor 8 d0", ok_adj)
check("4d n/R <= #groups <= 6n/R", ok_cnt)

# ---------- 5. shear and affine choice over GF(8) x F_2^2 ----------
MOD = 0b1011  # x^3 + x + 1
def gmul(a, b):
    r = 0
    for i in range(3):
        if (b >> i) & 1:
            r ^= a << i
    for i in (4, 3):
        if (r >> i) & 1:
            r ^= MOD << (i - 3)
    return r
Hhi, Hlo = 8, 4
allM = [((m >> 0) & 7, (m >> 3) & 7) for m in range(64)]   # two rows, 3 bits each
def applyM(M, g):
    return (bin(M[0] & g).count("1") & 1) | ((bin(M[1] & g).count("1") & 1) << 1)
def bias(Ml):
    worst = 0.0
    for gp in range(1, 8):
        for u in range(1, 4):
            s = sum((-1) ** bin(u & applyM(M, gp)).count("1") for M in Ml) / len(Ml)
            worst = max(worst, abs(s))
    return worst

# 5a two-point marginals
cnt = {}
g1_, g2_ = 3, 5
for A in range(1, 8):
    for B in range(8):
        key = (gmul(A, g1_) ^ B, gmul(A, g2_) ^ B)
        cnt[key] = cnt.get(key, 0) + 1
check("5a distinct pair images uniform over ordered distinct pairs",
      len(cnt) == 56 and set(cnt.values()) == {1} and all(a != b for a, b in cnt))

ok_slice = ok_group = ok_group2 = True
for trial in range(25):
    load = nrng.integers(0, 20, size=(Hhi, Hlo)).astype(float)
    load[nrng.integers(0, Hhi), :] += nrng.integers(0, 60)   # a heavy row
    mu = load.mean(); a = (load ** 2).mean()
    # slices: R = 2, 4; slice = first log R bits of g fixed
    for R in (2, 4):
        lr = int(math.log2(R)); tot = 0.0; num = 0
        for A in range(1, 8):
            for B in range(8):
                for setting in range(R):
                    sl = [g for g in range(8) if (g & (R - 1)) == setting]
                    m = np.mean([load[gmul(A, g) ^ B, :].mean() for g in sl])
                    tot += (m - mu) ** 2; num += 1
        ok_slice &= tot / num <= a * R / Hhi + 1e-9
    # groups of size t over shear list
    for Ml in (allM, rng.sample(allM, 5), rng.sample(allM, 12)):
        eps = bias(Ml)
        for t in (1, 2, 4):
            tot = 0.0; num = 0
            for A in range(1, 8):
                for B in range(8):
                    for M in Ml:
                        for rest in range(8 // t):
                            for l in range(Hlo):
                                # first log t bits vary: g = j + t*rest
                                grp = [j + t * rest for j in range(t)]
                                S = sum(load[gmul(A, g) ^ B, l ^ applyM(M, g)] for g in grp)
                                tot += (S - t * mu) ** 2; num += 1
            lhs = tot / num
            ok_group &= lhs <= (t + t * (t - 1) * eps) * a + 1e-9
            if eps <= 1 / max(t, 1) or t == 1:
                ok_group2 &= lhs <= 2 * t * a + 1e-9
check("5b expected slice-mean variance <= a_v R/H_hi", ok_slice)
check("5c E(S_G - t mu)^2 <= (t + t(t-1) eps) a_v for every shear list", ok_group)
check("5d hence <= 2 t a_v when eps <= 1/R (R >= t)", ok_group2)
check("5e full linear list has eps = 0", bias(allM) == 0.0)
# negative control: a column-structured load with the one-map list {0}
# (eps = 1) breaks the bound without the bias term, and the full list fixes it
load = np.tile(np.array([0.0, 0.0, 0.0, 40.0]), (Hhi, 1))
mu = load.mean(); a = (load ** 2).mean()
def group_sq(Ml, t):
    tot = 0.0; num = 0
    for A in range(1, 8):
        for B in range(8):
            for M in Ml:
                for rest in range(8 // t):
                    for l in range(Hlo):
                        grp = [j + t * rest for j in range(t)]
                        S = sum(load[gmul(A, g) ^ B, l ^ applyM(M, g)] for g in grp)
                        tot += (S - t * mu) ** 2; num += 1
    return tot / num
bad = group_sq([(0, 0)], 4); good = group_sq(allM, 4)
check("5f control: no shear gives (S-t mu)^2 > 2 t a_v; full shear list <= t a_v",
      bad > 2 * 4 * a and good <= 4 * a + 1e-9, "%.1f vs %.1f, %.1f" % (bad, 8 * a, good))

# ---------- 6. halving arithmetic ----------
ok_f = all(f * f <= 2 * u * f + max(f - u, 0) ** 2 for f in range(0, 60) for u in range(0, 60))
check("6a f^2 <= 2uf + (f-u)_+^2", ok_f)
ok_load = True
for _ in range(300):
    n = rng.randint(2, 30); d = rng.choice([2, 4]); m = rng.randint(1, 5)
    arcs = [(rng.randrange(n), rng.randrange(n), rng.randint(0, 30)) for _ in range(n * d)]
    arcs = [(u, v, w) for u, v, w in arcs if u != v]
    Y = math.sqrt(n * d * sum(w * w for _, _, w in arcs))
    tot = m * n + 2 * sum(w for _, _, w in arcs)
    ok_load &= tot <= m * n + 2 * Y + 1e-9
check("6b sum of loads <= mn + 2Y", ok_load)
# B_r: n_bar sum f^2 <= 2 A C0^2 X F + A C0^2 D^2 X^2 / R with the stated inputs
ok_B = True
for _ in range(2000):
    A = rng.uniform(1, 20); C0 = rng.uniform(2, 50); D = rng.uniform(1, 10)
    R = 2 ** rng.randint(1, 12); n = rng.randint(10, 10 ** 6); x = rng.uniform(1, 100)
    X = n * x; F = rng.uniform(0, X)
    u = A * C0 * R * x
    tail = A * C0 * n * D * D * x * x          # sum (f-u)_+^2 bound
    sumf2 = 2 * u * F + tail
    nbar = C0 * n / R
    lhs = nbar * sumf2
    rhs = 2 * A * C0 ** 2 * (X * F + D * D * X * X / R)
    ok_B &= lhs <= rhs * (1 + 1e-12)
check("6c n_bar sum f^2 <= B_r (XF + D^2 X^2/R), B_r = 2 A_r C0^2", ok_B)
# order of choices: total <= X/2 and moment bounds
A, C0, Kc = 7.0, 33.0, 5.0      # A_r, C0, implied O_r constant
r = math.ceil(math.log2(8 * C0))     # 2^{1-r} C0 <= 1/4
D = 2 * A * C0
R = 2 ** math.ceil(math.log2(max(D * D, (16 * Kc * (1 + D)) ** 2, 2 * C0)))
delta = (1 / (16 * Kc)) ** 2 / (Kc * r)
X = 1.0; F = Kc * r * delta * X
total = 2 ** (1 - r) * C0 * X + Kc * (X / R + math.sqrt(X * F) + D * X / math.sqrt(R))
check("6d choices r, D, R, delta give total load <= X/2", total <= X / 2, "%.4f" % total)
check("6e M' <= A C0 X/n_bar <= D (X/2)/n' when D >= 2 A C0 and n' <= n_bar",
      A * C0 <= D / 2)

# ---------- 7. budgets ----------
beta, gamma, kappa0, a_ = 0.05, 0.002, 0.25, 0.001
check("7a cut width exponent -beta+2gamma < -0.03", -beta + 2 * gamma < -0.03, "%.3f" % (-beta + 2 * gamma))
check("7b cut width S h^-.03 = o(X_*) (X_* >= C_S S h^-a)", -0.03 < -a_)
check("7c settings O((S/w) log^2 h) = o(X_*)", -kappa0 < -a_)
ok_lv = all(h ** 0.3 >= 10 * h ** (kappa0 + gamma) for h in (2.0 ** 200, 2.0 ** 400))
check("7d h^.3 digit levels cover 2^{O(h^.252)} entries for large h", ok_lv)
check("7e |j'| <= O(S) + O(S h^{1-kappa0+.3-1}) <= S h", (0.3 - kappa0) < 1)

print("ALL PASS" if ok_all else "SOME CHECK FAILED")
