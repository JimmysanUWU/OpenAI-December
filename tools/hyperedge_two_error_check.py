#!/usr/bin/env python3
"""Round 34: checks for ATG section 'The two-error bound for products of
shared indices' (modular:thm:modular-hyper, its proof, thm:hyperedge,
cor:averaged).  Self-written; reads nothing from the release.

Checks
 1. Gram identity E V~*V~ = ||V||^2/d_in I under independent uniform signed
    permutations on each input leg (exact enumeration), with negative
    controls (signs only; permutations only).
 2. Binomial tail: sum_{j>ln} C(n,j) e^j (1+e)^(n-j) <= ((1+3e)2^-l)^n,
    and the bracket is < 1 exactly when l > alpha = log2(1+3e).
 3. Divisibility exponent: j > un copies of G give exponent >= uQn-(1-u)Bn,
    positive exactly when u > beta = B/(B+Q).
 4. Ratio [pL KL + pG KG + D h(p)]/pZ is nondecreasing in pL and pG
    (paper's derivative formula, finite differences, box maximum at the
    corner (l,u)); and the contradiction step: if d exceeds the theorem's
    bound, cutoffs l>alpha, u>beta with l+u<1 exist making every retained
    count vector strictly below.
 5. Selector + two probe copies: b(HJ+HP0)+(2-b)HP0 <= 2w(P0)+h(p)(D+delta),
    log2 multinomial <= t h(p), and h(p) < 2.
 6. Lattice-box code: for small label systems in the plane, for many
    generic directions g, (a) incoming external count equals
    t*sum(|P|-1)(M-R^r) (chamber independent), (b) the sweep order is
    acyclic, (c) over Z/p the code projects bijectively onto the incoming
    legs (rank computation), (d) the flux integral equals N w exactly
    (numerical quadrature).
 7. Count-vector overhead 3 R^r log2(t+1)/N -> 0 with t=R^3, N=tR^(r-1).
 8. Correlation theorem pieces: sign/permutation averaging is the orthogonal
    projection onto Y (exact enumeration); sharpness example cos^2=r/q;
    relative error 1/2 gives cosine >= sqrt(3)/2; matrix case
    rank(X) >= gamma^2 q (proves-too-much test, random low-rank X).
 9. Geometry: Delta(P) <= sum ||x-o|| (so chi >= 0) and
    chi <= diam(S) log2 D_Y.
10. Mod-2 corollary sanity on matrices and 3-tensors: integer Z = Y mod 2
    keeps every flattening rank >= q.
"""
import itertools, math, random
import numpy as np

ok_all = True
def check(name, cond, info=""):
    global ok_all
    print(("PASS " if cond else "FAIL ") + name + (" " + info if info else ""))
    ok_all &= bool(cond)

rng = np.random.default_rng(34)
random.seed(34)

# ---------- 1. Gram identity ----------
def signed_perms(q):
    out = []
    for perm in itertools.permutations(range(q)):
        for signs in itertools.product([1, -1], repeat=q):
            M = np.zeros((q, q))
            for i, j in enumerate(perm):
                M[j, i] = signs[i]
            out.append(M)
    return out

def kron_all(ms):
    out = np.ones((1, 1))
    for m in ms:
        out = np.kron(out, m)
    return out

def gram_avg(V, q, nin, group):
    acc = np.zeros((q ** nin, q ** nin))
    cnt = 0
    for combo in itertools.product(group, repeat=nin):
        O = kron_all(combo)
        W = V @ O
        acc += W.T @ W
        cnt += 1
    return acc / cnt

q, nin, nout = 2, 2, 2
V = rng.standard_normal((q ** nout, q ** nin))
SP = signed_perms(q)
G = gram_avg(V, q, nin, SP)
target = (np.linalg.norm(V) ** 2 / q ** nin) * np.eye(q ** nin)
check("1a Gram identity, q=2, two input legs", np.allclose(G, target), f"maxdev={np.abs(G-target).max():.2e}")
q3 = 3
V3 = rng.standard_normal((q3, q3))
G3 = gram_avg(V3, q3, 1, signed_perms(q3))
check("1b Gram identity, q=3, one input leg", np.allclose(G3, np.linalg.norm(V3) ** 2 / q3 * np.eye(q3)))
signs_only = [np.diag(s) for s in itertools.product([1, -1], repeat=q)]
Gs = gram_avg(V, q, nin, signs_only)
check("1c control: signs only give a diagonal but not constant Gram",
      np.allclose(Gs, np.diag(np.diag(Gs))) and not np.allclose(Gs, target))
perms_only = []
for perm in itertools.permutations(range(q)):
    M = np.zeros((q, q)); [M.__setitem__((j, i), 1) for i, j in enumerate(perm)]; perms_only.append(M)
Gp = gram_avg(V, q, nin, perms_only)
check("1d control: permutations only leave off-diagonal entries", not np.allclose(Gp, np.diag(np.diag(Gp))))
# ideal check tensor: one completion per input -> ratio one
qq = 3
chk = np.zeros((qq, qq * qq))
for a, b in itertools.product(range(qq), repeat=2):
    chk[(-a - b) % qq, a * qq + b] = 1
check("1e check tensor has ||V||^2 = d_in", np.isclose(np.linalg.norm(chk) ** 2, qq * qq))
# iterated sweep: chain of independent randomized tensors multiplies E||.||^2
qs = 2
T1 = rng.standard_normal((qs, qs)); T2 = rng.standard_normal((qs, qs))
sp = signed_perms(qs)
acc = 0.0
for A in sp:
    for B_ in sp:
        acc += np.linalg.norm((T2 @ B_) @ (T1 @ A)) ** 2
acc /= len(sp) ** 2
pred = qs * (np.linalg.norm(T1) ** 2 / qs) * (np.linalg.norm(T2) ** 2 / qs)
check("1f two-step sweep from identity: E||T||^2 = 2^A prod ||V||^2/d_in", np.isclose(acc, pred))

# ---------- 2. binomial tail ----------
bad = 0; tested = 0
for n in [5, 10, 20, 40, 80]:
    for e in [0.0, 0.01, 0.05, 0.1, 0.2, 0.3]:
        for l in [0.05, 0.1, 0.2, 0.3, 0.5, 0.7, 0.9]:
            lhs = sum(math.comb(n, j) * e ** j * (1 + e) ** (n - j) for j in range(n + 1) if j > l * n)
            rhs = ((1 + 3 * e) * 2 ** (-l)) ** n
            tested += 1
            if lhs > rhs * (1 + 1e-12) + 1e-300:
                bad += 1
check("2a binomial tail bound", bad == 0, f"{tested} cases")
bad = 0
for e in np.linspace(0, 0.33, 34):
    al = math.log2(1 + 3 * e)
    for l in np.linspace(0, 1, 101):
        if ((1 + 3 * e) * 2 ** (-l) < 1) != (l > al) and abs(l - al) > 1e-12:
            bad += 1
check("2b bracket < 1 iff l > alpha", bad == 0)

# ---------- 3. divisibility ----------
bad = 0; posbad = 0
for B in range(0, 6):
    for Q in range(1, 6):
        beta = B / (B + Q)
        for u in np.linspace(0.01, 0.99, 50):
            for n in [10, 37, 100]:
                for j in range(n + 1):
                    if j > u * n:
                        ex = j * Q - (n - j) * B
                        if ex < math.ceil((u * Q - (1 - u) * B) * n) - 1e-9:
                            bad += 1
                if (u * Q - (1 - u) * B > 0) != (u > beta) and abs(u - beta) > 1e-12:
                    posbad += 1
check("3a exponent >= ceil((uQ-(1-u)B)n) for j > un", bad == 0)
check("3b exponent positive iff u > B/(B+Q)", posbad == 0)

# ---------- 4. ratio monotonicity and contradiction ----------
def H(ps):
    return -sum(p * math.log2(p) for p in ps if p > 0)

def ratio(pL, pG, KL, KG, D):
    pZ = 1 - pL - pG
    return (pL * KL + pG * KG + D * H([pZ, pL, pG])) / pZ

bad = 0; fbad = 0
for _ in range(4000):
    pG = random.uniform(0, 0.6); pL = random.uniform(1e-4, 0.99 - pG)
    pZ = 1 - pL - pG
    # paper's derivative of h/pZ times pZ^2
    formula = -(1 - pG) * math.log2(pL) - (pG * math.log2(pG) if pG > 0 else 0)
    hh = 1e-7
    fd = (H([pZ - hh, pL + hh, pG]) / (pZ - hh) - H([pZ + hh, pL - hh, pG]) / (pZ + hh)) / (2 * hh) * pZ ** 2
    if abs(fd - formula) > 1e-4 * max(1, abs(formula)):
        fbad += 1
    if formula < -1e-12:
        bad += 1
check("4a derivative of h/pZ in pL equals -(1-pG)log pL - pG log pG", fbad == 0)
check("4b that derivative is >= 0", bad == 0)
bad = 0
for _ in range(400):
    KL, KG, D = random.uniform(0, 5), random.uniform(0, 5), random.uniform(0, 3)
    l = random.uniform(0.01, 0.6); u = random.uniform(0.01, 0.95 - l)
    corner = ratio(l, u, KL, KG, D)
    for pL in np.linspace(0, l, 9):
        for pG in np.linspace(0, u, 9):
            if ratio(pL, pG, KL, KG, D) > corner + 1e-9:
                bad += 1
check("4c ratio on the box [0,l]x[0,u] is maximal at the corner", bad == 0)
# contradiction step
bad = 0; tested = 0
for _ in range(500):
    eps = random.uniform(0, 0.25); B = random.randint(0, 4); Q = random.randint(1, 6)
    al = math.log2(1 + 3 * eps); be = B / (B + Q); th = 1 - al - be
    if th <= 0.02:
        continue
    KL, KG, D = random.uniform(0, 5), random.uniform(0, 5), random.uniform(0, 3)
    bound = (al * KL + be * KG + D * H([th, al, be])) / th
    d = bound + random.uniform(1e-3, 1)
    found = False
    for s in [10.0 ** (-k / 2) for k in range(2, 40)]:
        l, u = al + s, be + s
        if l + u < 1 and ratio(l, u, KL, KG, D) < d:
            found = True; break
    tested += 1
    if not found:
        bad += 1
    # and with d at most the bound, no cutoff works (consistency of direction)
    d2 = bound - 1e-3
    for s in [1e-2, 1e-4]:
        if al + s + be + s < 1 and ratio(al + s, be + s, KL, KG, D) < d2:
            bad += 1
check("4d d > bound <=> cutoffs l>alpha,u>beta exist with corner ratio < d", bad == 0, f"{tested} cases")

# ---------- 5. selector and probes ----------
bad = 0
for _ in range(3000):
    p = rng.dirichlet([1, 1, 1]); h = H(p)
    b = random.uniform(0, h); Dl = random.uniform(0, 3); wP0 = random.uniform(0, 3); de = random.uniform(0, 0.1)
    HP0 = random.uniform(-2, wP0)
    HJ = Dl + wP0 + de - HP0 - random.uniform(0, 1)
    lhs = b * (HJ + HP0) + (2 - b) * HP0
    if not (h < 2 and lhs <= 2 * wP0 + h * (Dl + de) + 1e-12):
        bad += 1
check("5a selector + two probe copies estimate", bad == 0)
bad = 0
for t in range(1, 40):
    for a in range(t + 1):
        for b_ in range(t + 1 - a):
            c = t - a - b_
            M = math.factorial(t) // (math.factorial(a) * math.factorial(b_) * math.factorial(c))
            if math.log2(M) > t * H([a / t, b_ / t, c / t]) + 1e-9:
                bad += 1
check("5b log2 multinomial <= t h(p)", bad == 0)
check("5c h(p) <= log2 3 < 2", math.log2(3) < 2)

# ---------- 6. lattice-box code ----------
def rank_mod_p(rows, ncols, p):
    rows = [r[:] for r in rows]
    rank = 0; col = 0
    nr = len(rows)
    for col in range(ncols):
        piv = None
        for i in range(rank, nr):
            if rows[i][col] % p:
                piv = i; break
        if piv is None:
            continue
        rows[rank], rows[piv] = rows[piv], rows[rank]
        inv = pow(rows[rank][col], p - 2, p)
        rows[rank] = [(v * inv) % p for v in rows[rank]]
        for i in range(nr):
            if i != rank and rows[i][col] % p:
                f = rows[i][col]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[rank])]
        rank += 1
    return rank

def half_perimeter(pts):
    # Delta(P) = int max x.g dsigma, sigma = pi * uniform on circle
    th = np.linspace(0, 2 * np.pi, 20000, endpoint=False)
    g = np.stack([np.cos(th), np.sin(th)], 1)
    return np.pi * np.mean(np.max(np.array(pts) @ g.T, axis=0))

systems = [
    # (points of tile, labels as (index list, q))
    ([(0, 0), (1, 0.2), (0.3, 1.1)], [([0, 1, 2], 2), ([0, 1], 3)]),
    ([(0, 0), (1, 0), (0.5, 0.9), (0.1, -0.7)], [([0, 1, 2, 3], 2), ([1, 3], 5), ([0, 2], 2)]),
    ([(0, 0), (2, 0.3)], [([0, 1], 3)]),
]
for si, (pts, labels) in enumerate(systems):
    r = len(pts); X = np.array(pts, float)
    R = 3 if r <= 3 else 2
    box = list(itertools.product(range(R), repeat=r))
    boxset = set(box)
    def e(i):
        v = [0] * r; v[i] = 1; return tuple(v)
    def add(a, b, s=1):
        return tuple(x + s * y for x, y in zip(a, b))
    def pi(y):
        return np.array(y, float) @ X
    w = sum(half_perimeter([pts[i] for i in P]) * math.log2(qv) for P, qv in labels)
    N = R ** (r - 1)
    checks = {}
    for li, (P, qv) in enumerate(labels):
        ys = sorted({add(o, e(x)) for o in box for x in P})
        checks[li] = ys
    A_formula = sum((len(P) - 1) * (len(checks[li]) - R ** r) * math.log2(qv) for li, (P, qv) in enumerate(labels))
    ths = np.linspace(0, 2 * np.pi, 3000, endpoint=False) + 1e-3
    countbad = dagbad = 0
    fluxsum = 0.0
    for th in ths:
        g = np.array([math.cos(th), math.sin(th)])
        Ain = 0.0; flux = 0.0
        for li, (P, qv) in enumerate(labels):
            xm = max(P, key=lambda i: X[i] @ g)
            for y in checks[li]:
                for x in P:
                    if x == xm:
                        continue
                    if add(y, e(x), -1) not in boxset:
                        Ain += math.log2(qv)
                        flux += math.log2(qv) * (pi(y) / R) @ g
                # DAG: inputs come from strictly higher projections
                for x in P:
                    if x != xm and not (g @ pi(add(y, e(x), -1)) > g @ pi(add(y, e(xm), -1)) + 1e-12):
                        dagbad += 1
        if abs(Ain - A_formula) > 1e-9:
            countbad += 1
        fluxsum += flux
    F = np.pi * fluxsum / len(ths)
    check(f"6a[{si}] incoming bit count = sum(|P|-1)(M-R^r)log q in every chamber", countbad == 0, f"A={A_formula:.3f}")
    check(f"6b[{si}] sweep order acyclic", dagbad == 0)
    check(f"6d[{si}] flux = N w", abs(F - N * w) < 2e-3 * max(1, N * w), f"F={F:.5f} Nw={N*w:.5f}")
    # 6c bijectivity over Z/p for prime q, per label, a few chambers
    bij_bad = 0
    for th in np.linspace(0.05, 2 * np.pi, 7, endpoint=False):
        g = np.array([math.cos(th), math.sin(th)])
        for li, (P, qv) in enumerate(labels):
            p = qv
            xm = max(P, key=lambda i: X[i] @ g)
            tiles = {o: k for k, o in enumerate(box)}
            var = len(box)
            ext_in = []; ext_out = []; eqs = []
            for y in checks[li]:
                row = {}
                for x in P:
                    src = add(y, e(x), -1)
                    if src in tiles:
                        row[tiles[src]] = row.get(tiles[src], 0) + 1
                    else:
                        row[var] = 1
                        (ext_out if x == xm else ext_in).append(var)
                        var += 1
                eqs.append(row)
            nv = var
            rows = [[row.get(c, 0) % p for c in range(nv)] for row in eqs]
            rk = rank_mod_p(rows, nv, p)
            dim = nv - rk
            # projection onto ext_in bijective <=> dim == len(ext_in) and
            # setting ext_in = 0 forces the zero solution
            rows2 = rows + [[1 if c == v else 0 for c in range(nv)] for v in ext_in]
            rk2 = rank_mod_p(rows2, nv, p)
            if not (dim == len(ext_in) and rk2 == nv):
                bij_bad += 1
    check(f"6c[{si}] code projects bijectively onto incoming legs (mod q, 7 chambers)", bij_bad == 0)

# ---------- 7. count-vector overhead ----------
vals = []
for r in [2, 3, 5]:
    seq = []
    for R in [4, 16, 64, 256]:
        t = R ** 3; N = t * R ** (r - 1)
        seq.append(3 * R ** r * math.log2(t + 1) / N)
    vals.append(seq)
check("7 count-vector overhead -> 0", all(all(a > b for a, b in zip(s, s[1:])) and s[-1] < 2e-3 for s in vals), str([f"{s[-1]:.1e}" for s in vals]))

# ---------- 8. correlation pieces ----------
def proj_avg(Xt, q, m):
    # average of the sign/permutation operation over the group, one label on m legs
    acc = np.zeros_like(Xt)
    cnt = 0
    for perm in itertools.permutations(range(q)):
        Pm = np.zeros((q, q)); [Pm.__setitem__((j, i), 1) for i, j in enumerate(perm)]
        for signs in itertools.product([1, -1], repeat=q * (m - 1)):
            Ds = [np.diag(signs[k * q:(k + 1) * q]) for k in range(m - 1)]
            last = np.eye(q)
            for Dm in Ds:
                last = last @ Dm
            ops = [Pm @ Dm for Dm in Ds] + [Pm @ last]
            T = Xt
            for ax, O in enumerate(ops):
                T = np.moveaxis(np.tensordot(O, T, axes=([1], [ax])), 0, ax)
            acc += T; cnt += 1
    return acc / cnt
qc, mc = 2, 3
Xt = rng.standard_normal((qc,) * mc)
Y = np.zeros((qc,) * mc); [Y.__setitem__((i,) * mc, 1) for i in range(qc)]
Pj = proj_avg(Xt, qc, mc)
check("8a sign/permutation average = orthogonal projection onto Y (q=2, 3 legs)",
      np.allclose(Pj, (Xt * Y).sum() / (Y * Y).sum() * Y))
qc, mc = 3, 2
Xt = rng.standard_normal((qc,) * mc)
Y = np.eye(qc)
check("8b same for q=3, 2 legs", np.allclose(proj_avg(Xt, qc, mc), np.trace(Xt) / qc * Y))
bad = 0
for qv in range(2, 12):
    for rr in range(1, qv + 1):
        Xs = np.zeros((qv, qv)); Xs[range(rr), range(rr)] = 1
        cos2 = (np.trace(Xs) / (np.linalg.norm(Xs) * math.sqrt(qv))) ** 2
        if not (abs(cos2 - rr / qv) < 1e-12 and abs(math.log2(rr) + math.log2(1 / cos2) - math.log2(qv)) < 1e-9):
            bad += 1
check("8c sharpness example: cos^2 = r/q and equality", bad == 0)
bad = 0
for _ in range(2000):
    Yv = rng.standard_normal(6); Dv = rng.standard_normal(6); Dv *= random.uniform(0, 0.5) * np.linalg.norm(Yv) / np.linalg.norm(Dv)
    Zv = Yv + Dv
    if abs(Zv @ Yv) / (np.linalg.norm(Zv) * np.linalg.norm(Yv)) < math.sqrt(3) / 2 - 1e-12:
        bad += 1
check("8d relative error <= 1/2 gives cosine >= sqrt(3)/2", bad == 0)
bad = 0; tight = 0
for _ in range(3000):
    qv = random.randint(2, 9); rk = random.randint(1, qv)
    Xm = rng.standard_normal((qv, rk)) @ rng.standard_normal((rk, qv))
    if random.random() < 0.2:
        Xm = np.zeros((qv, qv)); idx = random.sample(range(qv), rk); Xm[idx, idx] = 1
    gam = abs(np.trace(Xm)) / (np.linalg.norm(Xm) * math.sqrt(qv))
    if gam == 0:
        continue
    rr = np.linalg.matrix_rank(Xm)
    if math.log2(rr) + math.log2(gam ** -2) < math.log2(qv) - 1e-9:
        bad += 1
    if abs(math.log2(rr) + math.log2(gam ** -2) - math.log2(qv)) < 1e-9:
        tight += 1
check("8e matrices: log rank X + log gamma^-2 >= log q (no counterexample)", bad == 0, f"{tight} tight")

# ---------- 9. geometry ----------
bad = 0
for _ in range(500):
    m = random.randint(2, 6)
    P = rng.standard_normal((m, 2)); o = rng.standard_normal(2) * 2
    if half_perimeter(P) > np.linalg.norm(P - o, axis=1).sum() + 1e-3:
        bad += 1
check("9a Delta(P) <= sum ||x-o|| (chi >= 0)", bad == 0)
bad = 0
for _ in range(200):
    S = rng.standard_normal((5, 2))
    labs = [(random.sample(range(5), random.randint(2, 5)), random.randint(2, 7)) for _ in range(3)]
    w = sum(half_perimeter(S[P]) * math.log2(qv) for P, qv in labs)
    chi = min(sum(math.log2(qv) * np.linalg.norm(S[P] - o, axis=1).sum() for P, qv in labs) - w for o in S)
    diam = max(np.linalg.norm(a - b) for a in S for b in S)
    DY = sum(len(P) * math.log2(qv) for P, qv in labs)
    if chi > diam * DY + 1e-9:
        bad += 1
check("9b chi (min over points of S) <= diam(S) log2 D_Y", bad == 0)

# ---------- 10. mod-2 corollary sanity ----------
def rank_q(M):
    return np.linalg.matrix_rank(M.astype(float))
bad = 0
for _ in range(2000):
    qv = random.randint(2, 7)
    Zm = np.eye(qv, dtype=int) + 2 * rng.integers(-3, 4, (qv, qv))
    if rank_q(Zm) < qv:
        bad += 1
check("10a integer matrices = I mod 2 have full rank", bad == 0)
bad = 0
for _ in range(500):
    qv = random.randint(2, 4)
    Y3 = np.zeros((qv,) * 3, dtype=int)
    for i in range(qv):
        Y3[i, i, i] = 1
    Z3 = Y3 + 2 * rng.integers(-2, 3, (qv,) * 3)
    for ax in range(3):
        F = np.moveaxis(Z3, ax, 0).reshape(qv, -1)
        if rank_q(F) < qv:
            bad += 1
check("10b 3-tensors = GHZ mod 2 keep every flattening rank >= q", bad == 0)

print("ALL PASS" if ok_all else "SOME FAIL")
