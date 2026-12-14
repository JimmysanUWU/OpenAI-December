"""Round 50: ATG §14 (modular:sec:assembly, L4778-5101), Lemma modular:lem:descent and
Theorem modular:thm:accelerate. Checks the bookkeeping that delivers the uniform objects used in §15:
 1 cyclic distribution of enabled calls; 2 parent counts and slot fractions; 3 heights and volume factor;
 4 rail geometry with catalyst pairs in series (exact Euclidean lengths, k = 2, 3);
 5 precision window; 6 size recursion of the theorem; 7 Benes routing of all permutations."""
import math, itertools
import numpy as np
rng = np.random.default_rng(50)
fails = []
def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails.append(name)

# 1. cyclic assignment in decreasing order: each cell <= average + largest block
ok = True; ok2 = True
for _ in range(3000):
    r = int(rng.integers(1, 9)); db = 2 ** int(rng.integers(0, 5)); nb = r * db
    loads = rng.integers(0, 1000, size=nb) * (rng.random(nb) < rng.random())
    order = sorted(range(nb), key=lambda b: (-loads[b], b))
    cells = np.zeros(r)
    for pos, b in enumerate(order): cells[pos % r] += loads[b]
    ok &= cells.max() <= loads.sum() / r + loads.max() + 1e-9
    # with the paper's bounds: total enabled <= W/16, each block <= physical = C W/(r db), db >= 16C
    C = 1.0; W = 16 * loads.sum() + 1
    if loads.max() <= C * W / (r * db) and db >= 16 * C:
        ok2 &= cells.max() <= W / (8 * r) + 1e-9
check("1a cyclic assignment in decreasing order: max cell <= average + largest block (3000 cases)", ok)
check("1b under total <= W/16, block <= CW/(r d_b), d_b >= 16C: every cell <= W/(8r)", ok2)

# 2. parents: m = ceil(W/(rR)), U = rmR in [W, 2W] when rR <= W; enabled slots <= m/8
ok = True
for _ in range(5000):
    W = int(rng.integers(1, 10**9)); r = int(rng.integers(1, 1000)); R = int(rng.integers(1, max(2, W // r + 1)))
    if r * R > W: continue
    m = -(-W // (r * R)); U = r * m * R
    ok &= W <= U <= 2 * W and (W / (8 * r)) / R <= m / 8 + 1e-12
check("2 U = rmR lies in [W, 2W] and cell volume W/(8r) fills at most m/8 slots of size R", ok)

# 3. heights: g_{i+1} = floor(t g_i) - b0, J <= 1 + log2 h / log2(1/t), 2^{13J} = O(h^kappa)
ok = True
for h in (2**20, 2**40, 2**80, 2**160):
    for t in (0.5, 2**-20, 2**-60):
        for b0 in (0, 3):
            A = 5; lh = math.log2(h); g = h - (A + 10) * lh; J = 0
            while g >= lh ** 2: g = math.floor(t * g) - b0; J += 1
            kappa = 13 / math.log2(1 / t) * 1.0001
            ok &= J <= 1 + lh / math.log2(1 / t) and 13 * J <= 13 + kappa * lh
check("3 height sequence: J <= 1 + log h/log(1/t), total volume factor 2^{13J} <= 2^13 h^kappa", ok)
check("3b enabled bound propagates: 100 U <= 200 W_i < 2^13 W_i / 16 = 512 W_i", 200 < 2**13 / 16)

# 4. rail geometry: k-dim grid of q^k cells, spacing 3, centered; catalyst ports at center +- e_j;
# rail from -L e_j to +L e_j through original cell's pins (at its center, both) and catalyst pairs in axial order.
def rails_total(k, q, L0, nrails_per_cell, pairs_per_cell, rng):
    L = L0 * q
    coords = [(np.arange(q) - (q - 1) / 2) * 3 for _ in range(k)]
    cells = list(itertools.product(*[range(q)] * k))
    pos = {c: np.array([coords[d][c[d]] for d in range(k)]) for c in cells}
    total = 0.0; npairs = 0; E = 0; maxexcess = 0.0
    rails = []  # (cell, direction, index)
    for c in cells:
        for j in range(k):
            for i in range(nrails_per_cell): rails.append((c, j, i))
    E = len(rails)
    users = {rl: [] for rl in rails}
    for c in cells:
        for j in range(k):
            others = [rl for rl in rails if rl[1] == j and rl[0] != c and
                      all(rl[0][d] == c[d] for d in range(k) if d != j)]
            pick = rng.choice(len(others), size=min(pairs_per_cell, len(others)), replace=False)
            for p in pick: users[others[p]].append(c)  # distinct rails per cell
    for rl, us in users.items():
        c0, j, _ = rl; ej = np.eye(k)[j]
        pts = [-L * ej]
        events = [(pos[c0][j], [pos[c0], pos[c0]])]
        for c in us: events.append((pos[c][j], [pos[c] - ej, pos[c] + ej])); npairs += 1
        for _, ps in sorted(events, key=lambda e: e[0]): pts += ps
        pts.append(L * ej)
        seg = sum(np.linalg.norm(pts[i + 1] - pts[i]) for i in range(len(pts) - 1))
        cat = 2 * len(us)                      # catalyst segments, already counted in the cell bound
        conn = seg - cat
        total += conn
        maxexcess = max(maxexcess, conn - (2 * L - cat))
    return total, E, npairs, L, maxexcess
ok = True; okx = True
for k in (2, 3):
    for q in (2, 4, 8):
        for L0 in (4, 16, 64):
            tot, E, P, L, mx = rails_total(k, q, L0, 2, 1 if k == 3 else 2, rng)
            # bound: 2LE - 2P + C_k E q^2 / L, C_k = (3/2)^2 (k-1) / (1 - 3/(2 L0)) is enough
            Ck = (1.5 ** 2) * (k - 1) / (1 - 1.5 / L0)
            ok &= tot <= 2 * L * E - 2 * P + Ck * E * q * q / L + 1e-9
            okx &= mx <= Ck * q * q / L + 1e-9 and mx >= -1e-9
check("4a connecting wires total <= 2LE - 2(#catalyst pairs) + C_k E q^2/L, exact lengths (k=2,3; q=2,4,8)", ok)
check("4b per-rail excess over axial projection is between 0 and C_k q^2/L (only end segments slope)", okx)
# unit-frame value: 2E + C/L0^2 E - U/(2 M L0 q) with U/q >= c E; gain wins for large L0
ok = True
for M in (1, 10, 1000):
    for c in (0.01, 1):
        L0 = max(16, math.ceil(8 * 2.25 * M / c))
        delta = c / (2 * M * L0) - 2.25 * 2 / L0 ** 2
        ok &= delta > 0
check("4c the decrease c/(2 M L0) per rail beats the O(1/L0^2) excess once L0 > 36 M / c", ok)

# 5. precision window with c > C1 + 5000 and U >= W >= E
ok = True; ctrl = False
for _ in range(20000):
    E = rng.integers(1, 10**6); W = E * rng.integers(1, 10**4); U = W * (1 + rng.random())
    C1 = rng.integers(0, 10**4); c = C1 + 5001
    jlo = -2048 * E - (C1 + 2) * W
    ok &= (c * U + jlo >= 2048 * E) and (C1 * W + 2048 * E - c * U <= -2048 * E)
    c2 = C1 + 1
    ctrl |= (C1 * W + 2048 * E - c2 * U > -2048 * E)
check("5a retained exponents keep high errors multiples of 2^{2048E}; low error <= 2^{-2048E}", ok)
check("5b control: precision c = C1 + 1 does not suffice", ctrl)
check("5c O(log h) 2^{-2048E} <= 2^{-1800E} once log2(log h) + O(1) <= 248 E", all(math.log2(60 * lh) <= 248 for lh in (10, 10**6)))

# 6. size recursion Y -> h^{-(a-4k)} Y + e h^{4k} (log2 arithmetic, e = 1)
def lse2(x, y): m = max(x, y); return m + math.log2(2 ** (x - m) + 2 ** (y - m))
ok = True
for A in (1, 3, 7):
    for a in (0.5, 1.0):
        for eps in (0.4, 1.0):
            kap = min(a / 10, eps / 8) * 0.99; s_ = a - 4 * kap
            for lh in (200, 2000):
                y = A * lh; j = 0
                while y > lh * eps / 2 and j < 1000:
                    y = lse2(y - s_ * lh, 4 * kap * lh); j += 1
                    bnd = lse2((A - j * s_) * lh, 4 * kap * lh - math.log2(1 - 2 ** (-s_ * lh)))
                    ok &= y <= bnd + 1e-9
                ok &= y <= lh * eps / 2 and j <= math.floor(A / s_) + 1
check("6 descents: size/e <= h^{A-j(a-4kappa)} + h^{4kappa}/(1-h^{-(a-4kappa)}), reaches h^{eps/2} in <= A/(a-4kappa)+1 steps", ok)

# 7. Benes network: route every permutation of 2^n by two-colouring the 2-regular pair graph
def benes(perm):
    n = len(perm)
    if n == 2: return True
    inv = [0] * n
    for i, p in enumerate(perm): inv[p] = i
    col = [None] * n
    for start in range(n):
        if col[start] is not None: continue
        i = start
        while col[i] is None:
            col[i] = 0; col[i ^ 1] = 1
            o = perm[i ^ 1] ^ 1          # partner output of the one sent to subnet 1 must come from subnet 0
            i = inv[o]
            if col[i] is not None:
                assert col[i] == 0
    up = [None] * (n // 2); lo = [None] * (n // 2)
    for i in range(n):
        (up if col[i] == 0 else lo)[i // 2] = perm[i] // 2
    if sorted(up) != list(range(n // 2)) or sorted(lo) != list(range(n // 2)): return False
    return benes(up) and benes(lo)
def benes_apply(perm):
    try: return benes(perm)
    except AssertionError: return False
ok = all(benes_apply(list(p)) for p in itertools.permutations(range(8)))
for nbits in (4, 6, 8):
    for _ in range(200): ok &= benes_apply(list(rng.permutation(2 ** nbits)))
check("7 two-colouring splits every permutation into two half permutations (all 8!, random 2^4..2^8)", ok)

print("ALL PASS" if not fails else f"FAILURES: {fails}")
