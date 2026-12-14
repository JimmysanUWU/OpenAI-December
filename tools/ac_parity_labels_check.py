#!/usr/bin/env python3
"""Round 37: checks for AC lem:Alabels (L1685-1785), the adaptation of the
ATG section 8.2 parity construction that gives 1/2 lambda log 2 per shared
bit.  Self-written; reads nothing from the release.

 1. Parity network in a lattice box (one binary label on 2, 3, 4 planar
    points): over F_2, the cut rank dim(high projection) + dim(low
    projection) - dim(code) equals the number of copies straddling the cut,
    for random directions and thresholds (the paper proves >= and gets <=
    from the local construction).
 2. Normalization: sqrt(pi/2) E_g int (#straddling) ds = M W(S), W = half
    perimeter, so H(U) = M H(T) for the label.
 3. Norm multiplier: with independent uniform flips and sign characters on
    internal ports, E||U||^2 = prod ||T_o||^2 prod_a 2^{|S_a|-1-b_a}
    (exhaustive on a small network; Monte Carlo on a larger one).
 4. Per power: interior checks give -1 each, boundary checks O(R^{r-1}),
    so log2 multiplier per copy -> -k (here k = 1).
"""
import itertools, math, random
import numpy as np

ok_all = True
def check(name, cond, info=""):
    global ok_all
    print(("PASS " if cond else "FAIL ") + name + (" " + info if info else ""))
    ok_all &= bool(cond)
random.seed(37); rng = np.random.default_rng(37)

def rank2(vecs):
    basis = []
    for r in vecs:
        for b in basis:
            r = min(r, r ^ b)
        if r:
            basis.append(r)
    return len(basis)

def toint(v):
    out = 0
    for i, b in enumerate(v):
        if b:
            out |= 1 << i
    return out

def build(pts, R):
    r = len(pts); X = np.array(pts, float)
    box = list(itertools.product(range(R), repeat=r)); bs = set(box)
    e = lambda i: tuple(1 if j == i else 0 for j in range(r))
    add = lambda a, b, s=1: tuple(x + s * y for x, y in zip(a, b))
    checks = sorted({add(o, e(x)) for o in box for x in range(r)})
    return r, X, box, bs, e, add, checks

def code_ext(pts, R):
    r, X, box, bs, e, add, checks = build(pts, R)
    var = {}; nv = 0
    for o in box:
        var[('c', o)] = nv; nv += 1
    ext = []; eqs = []
    for y in checks:
        row = []
        for x in range(r):
            src = add(y, e(x), -1)
            if src in bs:
                row.append(var[('c', src)])
            else:
                ext.append((nv, np.array(y, float) @ X)); row.append(nv); nv += 1
        eqs.append(row)
    A = np.zeros((len(eqs), nv), dtype=np.uint8)
    for i, row in enumerate(eqs):
        for c in row:
            A[i, c] ^= 1
    m, n = A.shape; piv = []; rr = 0
    for c in range(n):
        p = next((i for i in range(rr, m) if A[i, c]), None)
        if p is None:
            continue
        A[[rr, p]] = A[[p, rr]]
        for i in range(m):
            if i != rr and A[i, c]:
                A[i] ^= A[rr]
        piv.append(c); rr += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        v = np.zeros(n, dtype=np.uint8); v[f] = 1
        for i, c in enumerate(piv):
            if A[i, f]:
                v[c] = 1
        basis.append(v)
    B = np.array(basis)
    idx = [i for i, _ in ext]
    return B[:, idx], [p for _, p in ext], box, X

systems = [([(0, 0), (1, 0.3)], 5), ([(0, 0), (1, 0.2), (0.3, 1.1)], 4),
           ([(0, 0), (1, 0), (0.5, 0.9), (0.1, -0.7)], 3)]
for si, (pts, R) in enumerate(systems):
    Bext, extpos, box, X = code_ext(pts, R)
    dimc = rank2([toint(v) for v in Bext])
    bad = 0; tests = 0
    for _ in range(80):
        th = random.uniform(0, 2 * math.pi); g = np.array([math.cos(th), math.sin(th)])
        proj = [p @ g for p in extpos]
        s = random.uniform(min(proj), max(proj))
        hi = [i for i, pv in enumerate(proj) if pv > s]; lo = [i for i, pv in enumerate(proj) if pv <= s]
        rk = rank2([toint(v[hi]) for v in Bext]) + rank2([toint(v[lo]) for v in Bext]) - dimc
        strad = 0
        for o in box:
            pp = [np.array(o, float) @ X @ g + X[x] @ g for x in range(len(pts))]
            if min(pp) < s < max(pp):
                strad += 1
        tests += 1
        if rk != strad:
            bad += 1
    check(f"1[{si}] cut rank = copies straddling the cut ({len(pts)} points, R={R}, code dim {dimc})", bad == 0, f"{tests} cuts")

# 2 normalization
bad = 0
for _ in range(50):
    m = random.randint(2, 6); P = rng.standard_normal((m, 2))
    G = rng.standard_normal((200000, 2))
    widths = (P @ G.T).max(0) - (P @ G.T).min(0)
    lhs = math.sqrt(math.pi / 2) * widths.mean()
    th = np.linspace(0, 2 * np.pi, 20000, endpoint=False)
    U = np.stack([np.cos(th), np.sin(th)], 1)
    W = np.pi * np.mean((P @ U.T).max(0))
    if abs(lhs - W) > 0.01 * W:
        bad += 1
check("2 sqrt(pi/2) E_g width_g(S) = W(S) (half perimeter)", bad == 0)

# 3 norm multiplier
def contract(pts, R, T, twirl):
    """U as a dict ext-assignment -> value. T: dict copy -> array of shape (2,)*r.
    twirl: dict (copy, x) -> (flip, sign)."""
    r, X, box, bs, e, add, checks = build(pts, R)
    # internal ports: (copy, x); each in check y = copy + e_x
    ext_legs = []
    for y in checks:
        for x in range(r):
            if add(y, e(x), -1) not in bs:
                ext_legs.append((y, x))
    ports = [(o, x) for o in box for x in range(r)]
    U = {}
    for ib in itertools.product([0, 1], repeat=len(ports)):
        val = 1.0
        bits = dict(zip(ports, ib))
        for o in box:
            idx = []
            for x in range(r):
                f, sg = twirl[(o, x)]
                b = bits[(o, x)]
                idx.append(b ^ f)
                if sg and b:
                    val = -val
            val *= T[o][tuple(idx)]
        if val == 0:
            continue
        # external legs are determined by parity: each check's external bits
        # must make total parity even; enumerate external assignments
        per_check = []
        ok = True
        for y in checks:
            par = 0; exts = []
            for x in range(r):
                src = add(y, e(x), -1)
                if src in bs:
                    par ^= bits[(src, x)]
                else:
                    exts.append((y, x))
            if not exts:
                if par:
                    ok = False; break
                per_check.append([()])
            else:
                opts = []
                for eb in itertools.product([0, 1], repeat=len(exts)):
                    if (sum(eb) + par) % 2 == 0:
                        opts.append(tuple(zip(exts, eb)))
                per_check.append(opts)
        if not ok:
            continue
        for combo in itertools.product(*per_check):
            key = tuple(sorted(sum((list(c) for c in combo), [])))
            U[key] = U.get(key, 0.0) + val
    return U, checks, box, r, bs, e, add

def predicted(pts, R, T):
    r, X, box, bs, e, add, checks = build(pts, R)
    logm = 0
    for y in checks:
        b = sum(1 for x in range(r) if add(y, e(x), -1) in bs)
        logm += r - 1 - b
    return np.prod([np.linalg.norm(T[o]) ** 2 for o in box]) * 2.0 ** logm

# 3a exhaustive: triangle label, R=1 (3 internal ports, 4^3 twirls)
pts = [(0, 0), (1, 0.2), (0.3, 1.1)]; R = 1
_, _, box, _, _, _, _ = build(pts, R)
T = {o: rng.standard_normal((2, 2, 2)) for o in box}
ports = [(o, x) for o in box for x in range(3)]
acc = 0.0; cnt = 0
for choice in itertools.product([(0, 0), (0, 1), (1, 0), (1, 1)], repeat=len(ports)):
    U, *_ = contract(pts, R, T, dict(zip(ports, choice)))
    acc += sum(v * v for v in U.values()); cnt += 1
pred = predicted(pts, R, T)
check("3a E||U||^2 = prod||T||^2 prod 2^{|S_a|-1-b_a}, exhaustive (triangle, one copy)", abs(acc / cnt - pred) < 1e-9 * pred)
# 3b exhaustive: wire label, R=2 (4 copies, 8 internal ports, 4^8 twirls) - too slow in pure python;
# use the twirl identity per port (average of P (x) P over {I,X,Z,XZ} is depolarizing) and Monte Carlo
pts = [(0, 0), (1, 0.3)]; R = 2
_, _, box, _, _, _, _ = build(pts, R)
T = {o: rng.standard_normal((2, 2)) for o in box}
ports = [(o, x) for o in box for x in range(2)]
vals = []
for _ in range(6000):
    tw = {p: (random.randint(0, 1), random.randint(0, 1)) for p in ports}
    U, *_ = contract(pts, R, T, tw)
    vals.append(sum(v * v for v in U.values()))
mc = np.mean(vals); se = np.std(vals) / math.sqrt(len(vals))
pred = predicted(pts, R, T)
check("3b same, Monte Carlo (wire, 2x2 box, 6000 samples)", abs(mc - pred) < 4 * se + 1e-9, f"mc={mc:.4f}+-{se:.4f} pred={pred:.4f}")
# twirl identity itself
Pa = [np.eye(2), np.array([[0, 1], [1, 0]]), np.diag([1, -1]), np.array([[0, 1], [1, 0]]) @ np.diag([1, -1])]
rho = rng.standard_normal((2, 2)); rho = rho @ rho.T
avg = sum(P @ rho @ P.T for P in Pa) / 4
check("3c flip+sign twirl is completely depolarizing", np.allclose(avg, np.trace(rho) / 2 * np.eye(2)))

# 4 per-copy exponent
res = []
for pts in [[(0, 0), (1, 0.3)], [(0, 0), (1, 0.2), (0.3, 1.1)]]:
    seq = []
    for R in [4, 8, 16, 32]:
        r, X, box, bs, e, add, checks = build(pts, R)
        tot = 0
        for y in checks:
            b = sum(1 for x in range(r) if add(y, e(x), -1) in bs)
            tot += r - 1 - b
        seq.append(tot / len(box))
    res.append(seq)
check("4 log2 multiplier per copy -> -1 per label as R grows", all(abs(s[-1] + 1) < abs(s[0] + 1) and abs(s[-1] + 1) < 0.25 for s in res), str([[round(v, 3) for v in s] for s in res]))
print("ALL PASS" if ok_all else "SOME FAIL")
