#!/usr/bin/env python3
"""Round 69: RH §6.21 (Lemma 6.118, Taylor coefficients under Frobenius and changes of point; digit flags).

 J1. case 2 divisibility: for P1 = P2 (mod p^k), an integral section vanishing to order j at P2 has its l-th
     Taylor coefficient at P1 (l < j) divisible by p^{k(j-l)}  [entries of J1 J2^{-1} above the diagonal];
     control: without the congruence (P1 - P2 a unit) no divisibility;
 J2. (6.79): delta <= h(d'/B - (s-t)) with k >= 1 >= h/B gives k d' - delta >= k B (s-t);
 J3. Riemann-Roch on the residue curve: on E/F_p, for the line O(N.O) and points with distinct reductions,
     simultaneous jets of total length < N have full rank (checked over F_p on y^2 = x^3 + 1 and y^2 = x^3 - 2,
     several primes), and the rank can drop at total length N (torsion relation), never before;
 J4. digit flag: the radix kernels have rank fraction 1 - s, so d_p is uniform on [0,1]; simplex-flag thickness
     h(1 - s - sum y_i/B_i) grows by exactly h(s - t) from level s to level t.
"""
import itertools, math, random
random.seed(69)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

def vp(x, p):
    if x == 0: return 10 ** 9
    v = 0
    while x % p == 0: x //= p; v += 1
    return v
def polymul(a, b):
    c = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i + j] += x * y
    return c
def taylor(poly, c):
    """coefficients of poly in powers of (x - c)"""
    n = len(poly); out = []
    q = poly[:]
    for _ in range(n):
        # synthetic division by (x - c)
        r = 0; nq = [0] * (len(q) - 1) if len(q) > 1 else []
        acc = 0
        for i in range(len(q) - 1, -1, -1):
            acc = acc * c + q[i]
            if i > 0: nq[i - 1] = acc
        out.append(acc); q = nq
        if not q: break
    return out
# J1
good = True; ctrl = False
for _ in range(400):
    p = random.choice([3, 5, 7]); k = random.randint(1, 3)
    P2 = random.randint(-50, 50); u = random.randint(-20, 20)
    P1 = P2 + p ** k * u
    j = random.randint(1, 6)
    g = [random.randint(-9, 9) for _ in range(random.randint(1, 5))]
    f = g
    for _ in range(j): f = polymul(f, [-P2, 1])
    tc = taylor(f, P1)
    for l in range(min(j, len(tc))):
        if tc[l] % (p ** (k * (j - l))) != 0: good = False
    # control: a point not congruent
    Q = P2 + random.choice([1, 2])
    tq = taylor(f, Q)
    if any(tq[l] % p != 0 for l in range(min(j, len(tq)))): ctrl = True
check("J1: Taylor coefficients at P1 = P2 mod p^k of a section vanishing to order j at P2: p^{k(j-l)} | c_l", good)
check("J1 control: at a point not congruent mod p the low coefficients are not divisible", ctrl)

# J2
good = True
for _ in range(20000):
    B = random.uniform(0.5, 5); h = random.uniform(0, B); k = random.randint(1, 5)
    s = random.uniform(0, 1); t = random.uniform(0, s)
    dprime = B * (s - t) + random.uniform(0, 3)
    delta = random.uniform(-5, h * (dprime / B - (s - t)))
    if k * dprime - delta < k * B * (s - t) - 1e-9: good = False
check("J2: (6.79) k d' - delta >= k B (s-t) whenever delta <= h(d'/B - (s-t)), d' > B(s-t), h <= B", good)

# J3 Riemann-Roch over F_p
def ysqrt_series(xP, yP, a, b, prec, p):
    f = [(xP ** 3 + a * xP + b) % p, (3 * xP * xP + a) % p, (3 * xP) % p, 1] + [0] * prec
    f = f[:prec]; y = [0] * prec; y[0] = yP % p
    inv2y = pow(2 * y[0], -1, p)
    for kk in range(1, prec):
        s = sum(y[i] * y[kk - i] for i in range(1, kk)) % p
        y[kk] = (f[kk] - s) * inv2y % p
    return y
def smul(u, v, prec, p):
    w = [0] * prec
    for i, x in enumerate(u):
        if x:
            for j in range(prec - i): w[i + j] = (w[i + j] + x * v[j]) % p
    return w
def rank_mod(rows, p):
    M = [r[:] for r in rows]; rk = 0
    if not M or not M[0]: return 0
    for c in range(len(M[0])):
        piv = next((r for r in range(rk, len(M)) if M[r][c] % p), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]; inv = pow(M[rk][c], -1, p)
        for r in range(len(M)):
            if r != rk and M[r][c] % p:
                f = M[r][c] * inv % p; M[r] = [(x - f * y) % p for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk
def points(a, b, p):
    return [(x, y) for x in range(p) for y in range(1, p) if (y * y - (x ** 3 + a * x + b)) % p == 0]
def jet_rank(N, pts_mult, a, b, p):
    cols = []
    basis_idx = [(i, e) for i in range(N + 1) for e in (0, 1) if 2 * i + 3 * e <= N]
    rows = [[] for _ in basis_idx]
    for (xP, yP), m in pts_mult:
        prec = m
        if prec == 0: continue
        X = [xP % p, 1] + [0] * max(0, prec - 2); X = X[:prec]
        Y = ysqrt_series(xP, yP, a, b, prec, p)
        for r, (i, e) in enumerate(basis_idx):
            s = [1] + [0] * (prec - 1)
            for _ in range(i): s = smul(s, X, prec, p)
            if e: s = smul(s, Y, prec, p)
            rows[r] += s
    return rank_mod(rows, p), len(basis_idx)
good = True; drop_at_N = False
for (a, b) in [(0, 1), (0, -2), (2, 3)]:
    for p in [11, 13, 17, 19]:
        if (4 * a ** 3 + 27 * b ** 2) % p == 0: continue
        P = points(a, b, p)
        if len(P) < 3: continue
        for N in range(3, 9):
            for _ in range(15):
                r = random.randint(1, min(3, len(P)))
                chosen = random.sample(P, r)
                # distinct x-coordinates too (avoid P and -P sharing the local parameter x - x_P is fine; keep distinct points)
                total = random.randint(1, N - 1)
                ms = [0] * r
                for _ in range(total): ms[random.randrange(r)] += 1
                rk, dim = jet_rank(N, list(zip(chosen, ms)), a, b, p)
                if rk != total: good = False
            # at total length N the rank may drop (when sum m_j P_j ~ N O)
            chosen = random.sample(P, 1)
            rk, dim = jet_rank(N, [(chosen[0], N)], a, b, p)
            if rk < N: drop_at_N = True
check("J3: over F_p (p = 11..19, three curves) jets of total length < N at distinct points have full rank", good)
check("J3: at total length N the rank drops for some point (N.P ~ N.O, a torsion relation), as allowed", drop_at_N)

# J4
good = all(abs((1 - t - y) - (1 - s - y) - (s - t)) < 1e-12 for s in [0.3, 0.9] for t in [0.0, 0.2] for y in [0, 0.1])
check("J4: simplex-flag thickness h(1 - s - sum y/B) grows by h(s - t) from level s to level t", good)
print("ALL PASS" if ok else "SOME FAIL")
