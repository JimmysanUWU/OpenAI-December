#!/usr/bin/env python3
"""Round 62: RH paper §3.2.2.3 (extracting a tensor that violates modular comparison),
pp. 149-156. Checks the computable steps of the extraction:

 A. lattice step: max(P(U),P(V)) <= P(U^m (+) V^m)/m <= max + W/m for spectral points
    (additive on direct sums in 2^{P/W}, multiplicative on products);
 B. common-tensor trick: rational combinations become P(D)-P(C) over k with ONE C for both;
 C. interpolation pairs (h-2,h-4) / (min(-1,h-2), max(AW+1,h-4)) survive 1/4-approximation;
 D. upper bound nN/J(h-m delta+2+2L log r*) + nkM < nkM(h-5) from (3.5), N/(kJM)->1;
 E. the monoid of nonnegative-weight multiplicity vectors: axes + balancing rays + bounded
    remainders generate every integer point (constructive, exact rationals);
 F. histogram count <= (l+1)^{r*} per position;
 G. sparse use of errors: parameter order p*, alpha, b, (b0 indep of q), q, u0;
    control: if b0 grew like q*alpha no q works;
 H. (3.11) second moment identity for random signed binary digits, exact enumeration;
    and the chunk product bound with C3 beta < 1/2, (log C2)/(2 ell) < 1/2;
 I. separating the finite places over Q (partial fractions, CRT, size reduction);
 J. final error budget and the general exponent nM+j.
"""
import itertools, math, random
from fractions import Fraction as Fr

random.seed(62)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok &= bool(cond)

# A. lattice step on spectral points: 2^{P(X)/W} is a semiring hom (sum, product)
worst = 0.0
for _ in range(20000):
    W = random.uniform(0.1, 3)
    pu, pv = random.uniform(-5, 20), random.uniform(-5, 20)
    m = random.randint(1, 60)
    # P(U^m (+) V^m) = W log2(2^{m pu/W} + 2^{m pv/W})
    a, b = m * pu / W, m * pv / W
    mx = max(a, b)
    val = W * (mx + math.log2(2 ** (a - mx) + 2 ** (b - mx))) / m
    lo, hi = max(pu, pv), max(pu, pv) + W / m
    if not (lo - 1e-9 <= val <= hi + 1e-9):
        worst = float('inf')
    worst = max(worst, (val - lo) / (W / m))
check("A: max <= P(U^m+V^m)/m <= max + W/m (equality ratio max %.4f, attained at pu=pv)" % worst,
      worst <= 1 + 1e-9)

# B. common-tensor trick: coefficients q_i for D and r_i for Y over common k
for _ in range(2000):
    nT = random.randint(2, 6)
    qs = [Fr(random.randint(-30, 30), random.randint(1, 12)) for _ in range(nT)]
    rs = [Fr(random.randint(-30, 30), random.randint(1, 12)) for _ in range(nT)]
    k = 1
    for x in qs + rs:
        k = k * x.denominator // math.gcd(k, x.denominator)
    a = [int(x * k) for x in qs]; b = [int(x * k) for x in rs]
    c = [max(0, -ai, -bi) for ai, bi in zip(a, b)]          # common C exponents
    dexp = [ai + ci for ai, ci in zip(a, c)]; yexp = [bi + ci for bi, ci in zip(b, c)]
    assert min(dexp + yexp + c) >= 0
    vals = [random.uniform(-3, 7) for _ in range(nT)]         # P(T_i), P multiplicative
    P = lambda e: sum(ei * v for ei, v in zip(e, vals))
    sD = (P(dexp) - P(c)) / k; sY = (P(yexp) - P(c)) / k
    tD = sum(float(x) * v for x, v in zip(qs, vals)); tY = sum(float(x) * v for x, v in zip(rs, vals))
    if abs(sD - tD) > 1e-9 or abs(sY - tY) > 1e-9:
        check("B", False); break
else:
    check("B: one common C and one k realise both rational combinations exactly", True)

# C. interpolation and 1/4-approximation
bad = 0
for _ in range(200000):
    h = random.uniform(-10, 30); A = random.uniform(0, 5); W = random.uniform(0.1, 3)
    f = random.choice([0.0, 1.0, random.random()])
    inU = f > 0 or random.random() < 0.5      # outside U forces f = 0
    if not inU: f = 0.0
    sD = f * (h - 2) + (1 - f) * min(-1, h - 2) + random.uniform(-0.2499, 0.2499)
    sY = f * (h - 4) + (1 - f) * max(A * W + 1, h - 4) + random.uniform(-0.2499, 0.2499)
    if inU:
        bad += not (sD < h - 1 and sY > h - 5)
    else:
        bad += not (sD < 0 and sY > A * W)
for _ in range(20000):   # at H, f = 1
    h = random.uniform(-10, 30)
    sDH = h - 2 + random.uniform(-0.2499, 0.2499); sYH = h - 4 + random.uniform(-0.2499, 0.2499)
    bad += not (sDH > sYH)
check("C: interpolated pairs keep all six inequalities after 1/4 approximation (violations %d)" % bad,
      bad == 0)
# control: approximation within 1/2 can break sD(H) > sY(H)? margin is 2 -> no; break sD<0 outside U
h = 1.5; sD_out = min(-1, h - 2) + 1.1  # error 1.1 > margin
check("C control: error 1.1 breaks sD<0 outside U (margin there is exactly 1)", not sD_out < 0)

# D. upper bound from (3.5)
for trial in range(2000):
    L = random.randint(1, 30); rstar = random.randint(2, 10 ** 6)
    md = 21 + 2 * L * math.log2(rstar) + random.uniform(1e-6, 5)   # m delta - 1 > 20 + 2L log r*
    h = random.uniform(-50, 200); n = random.randint(1, 50); k = random.randint(1, 20)
    d = random.randint(1, 4)
    X = h - md + 2 + 2 * L * math.log2(rstar)
    # N = kJ J^d + O(J^{d-1}); take the worst O-term with constant 10
    okJ = None
    for J in [10 ** e for e in range(1, 9)]:
        M = J ** d; N = k * J * J ** d + 10 * k * J ** (d - 1) * (1 if X > 0 else -1)
        lhs = n * N / J * X + n * k * M; rhs = n * k * M * (h - 5)
        if lhs < rhs: okJ = J; break
    if okJ is None:
        check("D", False); break
else:
    check("D: nN/J(h-md+2+2L log r*) + nkM < nkM(h-5) for large J (margin = md-8-2L log r* > 13)", True)

# E. monoid generation
def gen_rays(w):
    n = len(w); rays = []
    for i in range(n):
        if w[i] >= 0:
            e = [Fr(0)] * n; e[i] = Fr(1); rays.append(e)
    for i in range(n):
        for j in range(n):
            if w[i] > 0 and w[j] < 0:
                v = [Fr(0)] * n; v[i] = -w[j]; v[j] = w[i]   # weight zero
                den = 1
                for x in v: den = den * x.denominator // math.gcd(den, x.denominator)
                v = [x * den for x in v]
                g = 0
                for x in v: g = math.gcd(g, int(x))
                rays.append([x / g for x in v])
    return rays

def decompose(x, w, rays):
    """balance negative coordinates using positive weight, as in the text"""
    n = len(w); x = [Fr(t) for t in x]; coeffs = {}
    neg = [j for j in range(n) if w[j] < 0]; pos = [i for i in range(n) if w[i] > 0]
    rem = list(x)
    for j in neg:
        need = rem[j]
        for i in pos:
            if need == 0: break
            # ray (i,j) has coordinates (-w_j*s, w_i*s) scaled; amount of j it covers per unit
            r = next(r for r in rays if r[i] > 0 and r[j] > 0 and all(r[t] == 0 for t in range(n) if t not in (i, j)))
            # max t with t*r[j] <= need and t*r[i] <= rem[i]
            t = min(need / r[j], rem[i] / r[i])
            if t > 0:
                coeffs[(i, j)] = coeffs.get((i, j), 0) + t
                rem[i] -= t * r[i]; rem[j] -= t * r[j]; need = rem[j]
        if need != 0: return None
    for i in range(n):
        if w[i] >= 0 and rem[i] != 0:
            coeffs[('axis', i)] = rem[i]; rem[i] = 0
    assert all(r == 0 for r in rem)
    return coeffs

def ray_of(key, w, rays):
    n = len(w)
    if key[0] == 'axis':
        e = [Fr(0)] * n; e[key[1]] = Fr(1); return e
    i, j = key
    return next(r for r in rays if r[i] > 0 and r[j] > 0 and all(r[t] == 0 for t in range(n) if t not in (i, j)))

allgood = True; maxrem = 0
for _ in range(400):
    n = random.randint(2, 5)
    w = [Fr(random.randint(-9, 9), random.randint(1, 4)) for _ in range(n)]
    if all(x <= 0 for x in w): w[0] = Fr(1)
    rays = gen_rays(w)
    bound = sum(sum(abs(x) for x in r) for r in rays)
    for _ in range(30):
        x = [random.randint(0, 40) for _ in range(n)]
        if sum(a * b for a, b in zip(w, x)) < 0: continue
        co = decompose(x, w, rays)
        if co is None: allgood = False; break
        r = [Fr(t) for t in x]
        for key, t in co.items():
            ft = math.floor(t); v = ray_of(key, w, rays)
            r = [a - ft * b for a, b in zip(r, v)]
        integral = all(a.denominator == 1 for a in r)
        incone = all(a >= 0 for a in r) and sum(a * b for a, b in zip(w, r)) >= 0
        size = sum(r)
        maxrem = max(maxrem, float(size / bound) if bound else 0)
        if not (integral and incone and size <= bound): allgood = False
check("E: every integer cone point = integer comb. of ray vectors + bounded integral remainder "
      "(remainder/bound max %.3f)" % maxrem, allgood)

# F. histograms
good = all(math.comb(l + r - 1, r - 1) <= (l + 1) ** r for l in range(1, 60) for r in range(1, 40))
check("F: #histograms of l letters over r* summands <= (l+1)^{r*}", good)

# G. sparse use of errors: order of choices
def chain(C1, b0_of_q, p_star, eta_target):
    alpha = 0.01
    b = (C1 + p_star + 2) / alpha + 1          # b large compared with p*/alpha and growth C1
    q = None
    for t in range(1, 60):          # try q = 2^t
        if alpha * 2 ** t > b0_of_q(2 ** t, b) + p_star + 2:
            q = 2 ** t; break
    if q is None:
        return None
    u0 = 1000
    low = 1 / u0 + C1 - b * alpha                 # exponent of discarded low terms per n
    high_div = alpha * q - b0_of_q(q, b)          # divisibility left per n
    return low <= -p_star and high_div >= p_star + 2, q
p_star = 7.0
res = chain(5.0, lambda q, b: b + 5 + 0.0 * q + 3, p_star, 0.1)
check("G: with b0 independent of q the choices close (q=%s)" % (res[1] if res else None), res and res[0])
res2 = chain(5.0, lambda q, b: b + 8 + 0.02 * q, p_star, 0.1)
check("G control: if b0 grew like 2*alpha*q no q works", res2 is None)
# term count per bundle: 2 alpha log diment Z + log 3 / u0 + eta, small when alpha, eta small, u0 large
dimZ_log = 50.0
for alpha, u0, eta in [(1e-4, 10 ** 6, 1e-4)]:
    check("G: log #terms per bundle small (%.4f)" % (2 * alpha * dimZ_log + math.log2(3) / u0 + eta),
          2 * alpha * dimZ_log + math.log2(3) / u0 + eta < 0.02)

# H. (3.11) second moment identity, exact enumeration
def signed_digits(x, nd, signs):
    ds = []; s = iter(signs)
    for _ in range(nd):
        if x % 2 == 0: d = 0
        else: d = next(s)
        ds.append(d); x = (x - d) // 2
    return ds, x
def n_odd_steps(x, nd, signs):
    c = 0; s = iter(signs)
    for _ in range(nd):
        if x % 2: d = next(s); c += 1
        else: d = 0
        x = (x - d) // 2
    return c
allok = True
for trial in range(60):
    # two parties, 2x2 "local matrices" -> entries e1 (party 1, index i1), e2 (party 2, i2)
    e1 = [random.randint(-9, 9) for _ in range(2)]; e2 = [random.randint(-9, 9) for _ in range(2)]
    X = [[random.uniform(-3, 3) for _ in range(2)] for _ in range(2)]
    nd = 4; j = random.randrange(nd)
    ent = e1 + e2
    # enumerate all sign sequences (nd signs per entry, enough)
    tot = 0.0; tot2 = 0.0; cnt = 0
    ed2 = [0.0] * 4
    for sg in itertools.product([1, -1], repeat=4 * nd):
        dig = [signed_digits(ent[t], nd, sg[t * nd:(t + 1) * nd])[0][j] for t in range(4)]
        out = sum(X[a][b] * dig[a] * dig[2 + b] for a in range(2) for b in range(2))
        tot += out; tot2 += out * out; cnt += 1
        for t in range(4): ed2[t] += dig[t] ** 2
    ed2 = [v / cnt for v in ed2]
    pred = sum(X[a][b] ** 2 * ed2[a] * ed2[2 + b] for a in range(2) for b in range(2))
    if abs(tot / cnt) > 1e-9 or abs(tot2 / cnt - pred) > 1e-9: allok = False
check("H: E out = 0 and E|out|^2 = sum |X_i|^2 prod E|d|^2 exactly (signed digits, conditional mean 0)",
      allok)
# control: unsigned binary digits (no random sign) break mean zero
mean = sum(((x >> 1) & 1) for x in [3, 5, 7, 9]) / 4
check("H control: deterministic binary digits have nonzero mean", mean != 0)
# chunk product bound
for C2, C3 in [(4.0, 3.0), (100.0, 10.0), (1e6, 50.0)]:
    beta = 0.49 / C3; ell = math.ceil(math.log2(C2) / 1.0) + 1      # (log C2)/(2 ell) < 1/2
    n = 10 ** 5; logB = 2.7
    # exceptional total length <= beta n; others count <= n/ell
    bound = C3 * beta * n + (n / ell) * math.log2(C2) / 2 + n * logB
    check("H: chunk bound <= n(log||B||+1) for C2=%g C3=%g" % (C2, C3), bound <= n * (logB + 1))

# I. separating the finite places over Q
allok = True
primes = [2, 3, 5, 7, 11, 13]
for _ in range(500):
    ps = random.sample(primes[1:], random.randint(1, 3))   # witnessing places, 2 kept apart
    es = {p: random.randint(1, 6) for p in ps}
    den = 1
    for p in ps: den *= p ** es[p]
    z = Fr(random.randint(-10 ** 6, 10 ** 6), den)
    zs = {}
    for p in ps:
        J = 1
        for q in ps:
            if q != p: J *= q ** (es[q] + 3)      # J_{n,v}: powers of the other primes
        pe = p ** es[p]
        # want c/pe with c = 0 mod J and c/pe - z integral at p
        target = (z * pe) % pe if True else None   # z*pe is p-integral; reduce mod pe
        tnum = (z * pe).numerator * pow((z * pe).denominator, -1, pe) % pe
        c = J * (tnum * pow(J, -1, pe) % pe)
        zp = Fr(c, pe)
        # size reduction modulo a rational integer in every J (multiple of all J's and pe)
        Mred = pe
        for q in ps: Mred *= q ** (es[q] + 3)
        c_red = c % (Mred)
        zp2 = Fr(c_red, pe)
        zs[p] = zp2
        diff = zp2 - z
        vp = 0; dd = diff.denominator
        if dd % p == 0: allok = False
        if (c_red % J) != 0: allok = False
    z0 = z - sum(zs.values())
    if z0.denominator != 1: allok = False
check("I: z = z0 + sum z_v with z0 integral, z_v in I_v^{-1}J_v, z_v - z integral at v (CRT)", allok)

# J. final budget and general exponent
good = all(2 * 2 ** (-2 * N) + 2 * 2 ** (-N) < 1   # both sides times 2^{cnM}
           for c in [0.1, 1, 5, 20] for N in range(3, 200))
check("J: 2*2^{-(c+2)nM} + 2*2^{-(c+1)nM} < 2^{-cnM} once nM >= 3", good)
c, M = 3.7, 50
check("J: (c+1)nM - c(nM+j) = nM - cj -> infinity uniformly in 0<=j<M",
      min((c + 1) * n * M - c * (n * M + j) for j in range(M) for n in [1000]) > 1000 * M - c * M - 1)

# K. (3.9) is reachable for large J, and it gives Minkowski's volume margin for (3.12)
allok = True
for _ in range(2000):
    gap = random.uniform(1e-3, 2)               # sum n_v a_v - h_inf(T^m) > 0 by (3.5)
    hT = random.uniform(0, 100); hC = random.uniform(0, 100)
    A = random.uniform(0, 10); k = random.randint(1, 20); c = random.uniform(0, 10)
    Cp = c + 4 + random.uniform(0, 10); d = random.randint(1, 3)
    J = 1
    while True:
        M = J ** d; N = k * J * M
        hB = N * hT + M * hC + A * k * M / 2
        if N * (hT + gap) > hB + (Cp + c + 2) * M: break
        J *= 2
        if J > 2 ** 40: allok = False; break
    # Minkowski: avg log radii -n(hB + C'M) minus normalized log norm b_n - nN sum n_v a_v
    n = 1000; bn = math.ceil((c + 1) * n * M)
    margin = -n * (hB + Cp * M) - (bn - n * N * (hT + gap))
    if margin < n * M - 2: allok = False          # grows linearly in n (at least ~ nM)
check("K: (3.9) holds for large J and leaves a margin ~nM in the Minkowski volume comparison", allok)

print("ALL PASS" if ok else "SOME FAIL")
