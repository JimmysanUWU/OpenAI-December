#!/usr/bin/env python3
"""Round 91: Sha paper §28 in an honest arithmetic model.
Lattice: subspaces of Q^n (length dim/n). Test rho: A -> reduction mod p of the saturated lattice A ∩ Z^n
(order and length preserving). Height ht(A) = log covol(A ∩ Z^n)/(n log p) (>= 0, zero at both ends).
Checks: (28.1) for random cuts; Lemma 28.5 (28.7), (28.8) for random flags; Example 28.6; tau_2; the digit
bijection of §29.1; and the four-point final step of Thm 28.4 in the split model."""
import random, math, sys, itertools
from fractions import Fraction as Fr
random.seed(91)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c
n = 4; p = 3

def egcd(a, b):
    if b == 0: return (a, 1, 0) if a >= 0 else (-a, -1, 0)
    g, x, y = egcd(b, a % b); return g, y, x - (a // b)*y
def sat_basis(M):
    """integer k x n matrix of rank k -> basis of (Q-rowspace) ∩ Z^n, via column operations M W = [D|0]"""
    k = len(M); A = [r[:] for r in M]
    W = [[int(i == j) for j in range(n)] for i in range(n)]   # track W (columns ops applied to identity)
    for i in range(k):
        # make A[i][j] = 0 for j > i using column operations among columns i..n-1
        for j in range(i + 1, n):
            a, b = A[i][i], A[i][j]
            if b == 0: continue
            g, x, y = egcd(a, b)
            # new col i = x*col_i + y*col_j ; new col j = (-b/g) col_i + (a/g) col_j  (det 1)
            for R in (A, W):
                for r in R:
                    ci, cj = r[i], r[j]
                    r[i] = x*ci + y*cj; r[j] = (-b//g)*ci + (a//g)*cj
        assert A[i][i] != 0
    # saturation = first k rows of W^{-1}; compute W^{-1} exactly
    Wi = inv_int(W)
    return [Wi[i] for i in range(k)]
def inv_int(W):
    m = len(W); M = [[Fr(x) for x in r] + [Fr(int(i == j)) for j in range(m)] for i, r in enumerate(W)]
    for c in range(m):
        pv = next(r for r in range(c, m) if M[r][c] != 0); M[c], M[pv] = M[pv], M[c]
        iv = 1/M[c][c]; M[c] = [x*iv for x in M[c]]
        for r in range(m):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [a - f*b for a, b in zip(M[r], M[c])]
    out = [[x for x in r[m:]] for r in M]
    assert all(x.denominator == 1 for r in out for x in r)
    return [[int(x) for x in r] for r in out]
def qrank(vs):
    M = [[Fr(x) for x in v] for v in vs]; r = 0
    for c in range(n):
        pv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if pv is None: continue
        M[r], M[pv] = M[pv], M[r]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]/M[r][c]; M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        r += 1
    return r
def qbasis(vs):
    """integer basis of the Q-span"""
    out = []
    for v in vs:
        if qrank(out + [v]) > len(out): out.append(v)
    return out
def qintersect(A, B):
    if not A or not B: return []
    # solve a A = b B over Q, then clear denominators
    k1, k2 = len(A), len(B)
    rows = [[Fr(A[i][c]) for i in range(k1)] + [Fr(-B[j][c]) for j in range(k2)] for c in range(n)]
    # nullspace over Q
    M = [r[:] for r in rows]; piv = []; r = 0; m = k1 + k2
    for c in range(m):
        pv = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if pv is None: continue
        M[r], M[pv] = M[pv], M[r]; iv = 1/M[r][c]; M[r] = [x*iv for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    vecs = []
    for fc in [c for c in range(m) if c not in piv]:
        s = [Fr(0)]*m; s[fc] = Fr(1)
        for i, pc in enumerate(piv): s[pc] = -M[i][fc]
        v = [sum(s[i]*A[i][c] for i in range(k1)) for c in range(n)]
        den = 1
        for x in v: den = den*x.denominator//math.gcd(den, x.denominator)
        vecs.append([int(x*den) for x in v])
    return qbasis(vecs)
def covol(B):
    if not B: return 1.0
    k = len(B); G = [[Fr(sum(B[i][t]*B[j][t] for t in range(n))) for j in range(k)] for i in range(k)]
    d = Fr(1); M = [r[:] for r in G]
    for c in range(k):
        pv = next(r for r in range(c, k) if M[r][c] != 0)
        if pv != c: M[c], M[pv] = M[pv], M[c]; d = -d
        d *= M[c][c]
        for r in range(c + 1, k):
            f = M[r][c]/M[c][c]; M[r] = [a - f*b for a, b in zip(M[r], M[c])]
    return math.sqrt(float(d))
def ht(A):
    if not A or len(A) == n: return 0.0
    return math.log(covol(sat_basis(A)))/(n*math.log(p))
def prank(vs):
    M = [[x % p for x in v] for v in vs]; r = 0
    for c in range(n):
        pv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if pv is None: continue
        M[r], M[pv] = M[pv], M[r]; iv = pow(M[r][c], p-2, p); M[r] = [x*iv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [(a - f*b) % p for a, b in zip(M[i], M[r])]
        r += 1
    return r
def rho(A): return sat_basis(A) if A else []        # basis of the reduction (as integer vectors read mod p)
def len_q(A): return len(A)/n
def meet_len_q(A, B): return len(qintersect(A, B))/n if (A and B) else 0.0
def meet_len_p(A, B):
    if not A or not B: return 0.0
    return (prank(A) + prank(B) - prank(A + B))/n
def rand_sub(k, size=4):
    while True:
        vs = [[random.randint(-size, size) for _ in range(n)] for _ in range(k)]
        if qrank(vs) == k: return vs

# (28.1) for random cuts
worst = 1e9; cnt = 0; maxexc = 0
for trial in range(400):
    A = rand_sub(random.randrange(1, n)); Z = rand_sub(random.randrange(1, n))
    J = qbasis(A + Z); M = qintersect(A, Z)
    e = meet_len_p(rho(A), rho(Z)) - meet_len_q(A, Z)
    lhs = e + ht(J) + ht(M); rhs = ht(A) + ht(Z)
    worst = min(worst, rhs - lhs); cnt += 1; maxexc = max(maxexc, e)
check(worst >= -1e-9 and maxexc > 0, f"(28.1) for reduction mod {p} with ht = log covol/(n log p): excess + ht(A∨Z) + "
      f"ht(A∧Z) <= ht(A) + ht(Z) on {cnt} random pairs (some with positive excess, max {maxexc:.2f})")

# flags: finite-step, given as list of (score, cut basis) with nested cuts, scores decreasing, last cut = whole
def rand_flag(scores_span=2.0):
    k = random.randrange(1, n)
    vs = rand_sub(n)                # a random basis; cuts are spans of prefixes
    dims = sorted(random.sample(range(1, n), k))
    scores = sorted([random.uniform(-scores_span, scores_span) for _ in dims], reverse=True)
    cuts = [(s, vs[:d]) for s, d in zip(scores, dims)]
    lo = min(scores) - random.uniform(0.1, 1)
    cuts.append((lo, vs))
    return cuts
def coord_flag(perm, scores):
    E = [[int(i == j) for j in range(n)] for i in range(n)]
    vs = [E[i] for i in perm]
    return [(s, vs[:d+1]) for d, s in enumerate(scores)]
def pairing(X, F, meet):
    # E[XF] in the pair law; P(X >= x_i, F >= f_j) = meet(C_i, D_j)
    xs = [s for s, _ in X]; fs = [s for s, _ in F]
    def Q(i, j):
        if i < 0 or j < 0: return 0.0
        return meet(X[i][1], F[j][1])
    tot = 0.0
    for i in range(len(X)):
        for j in range(len(F)):
            pm = Q(i, j) - Q(i-1, j) - Q(i, j-1) + Q(i-1, j-1)
            tot += xs[i]*fs[j]*pm
    return tot
def cut_at(X, t):
    best = []
    for s, C in X:
        if s >= t: best = C
    return best
def d1(X, Y, meet, lenf):
    ts = sorted(set([s for s, _ in X] + [s for s, _ in Y]))
    tot = 0.0
    lo = min(ts) - 1
    pts = [lo] + ts
    for a, b in zip(pts, pts[1:]):
        t = b
        A, B = cut_at(X, t), cut_at(Y, t)
        lA = lenf(A) if A else 0.0; lB = lenf(B) if B else 0.0
        tot += (b - a)*(lA + lB - 2*(meet(A, B) if (A and B) else 0.0))
    return tot
def ht_flag(X):
    tot = 0.0
    for (s1, C1), (s2, C2) in zip(X, X[1:]):
        tot += (s1 - s2)*ht(C1)
    return tot
def interleave(F, G, R):
    ts = sorted(set([s for s, _ in F] + [s for s, _ in G]))
    probe = []
    for t in ts:
        for eps in (-1e-9, 1e-9): probe.append(t + eps); probe.append(t + R + eps); probe.append(t - R + eps)
    for t in probe:
        Ft = cut_at(F, t); Gp = cut_at(G, t + R); Gm = cut_at(G, t - R)
        if Gp and qrank(Gp + Ft) > len(Ft): return False
        if Ft and qrank(Gm + Ft) > len(Gm): return False
        if Ft and not Gm: return False
    return True
good7 = True; good8 = True; tried = 0; nontriv = 0
for trial in range(400):
    perm = list(range(n)); random.shuffle(perm)
    scF = sorted([random.uniform(-2, 2) for _ in range(n - 1)], reverse=True); scF.append(scF[-1] - 1)
    perm2 = perm[:]
    if random.random() < .6:
        i = random.randrange(n - 1); perm2[i], perm2[i+1] = perm2[i+1], perm2[i]
    R = random.uniform(0.2, 1.5)
    scG = [s + random.uniform(-R/2, R/2) for s in scF]
    scG = sorted(scG, reverse=True)
    F = coord_flag(perm, scF); Gf = coord_flag(perm2, scG)
    # make the last cut the whole space with a low score for both
    lowest = min(scF[-1], scG[-1]) - 1
    F[-1] = (lowest, F[-1][1]); Gf[-1] = (lowest, Gf[-1][1])
    Rint = None
    for Rt in (R/2, R, 1.5*R, 2*R, 3*R):
        if interleave(F, Gf, Rt): Rint = Rt; break
    if Rint is None: continue
    tried += 1
    X = rand_flag(); Y = rand_flag()
    lhs7 = abs(pairing(X, F, meet_len_q) - pairing(X, Gf, meet_len_q) - pairing(Y, F, meet_len_q) + pairing(Y, Gf, meet_len_q))
    rhs7 = Rint*d1(X, Y, meet_len_q, len_q)
    good7 &= lhs7 <= rhs7 + 1e-9
    rX = [(s, rho(C)) for s, C in X]; rF = [(s, rho(C)) for s, C in F]; rG = [(s, rho(C)) for s, C in Gf]
    before = pairing(X, F, meet_len_q) - pairing(X, Gf, meet_len_q)
    after = pairing(rX, rF, meet_len_p) - pairing(rX, rG, meet_len_p)
    good8 &= abs(after - before) <= 2*Rint*ht_flag(X) + 1e-9
    nontriv += abs(after - before) > 1e-9
check(tried > 100 and good7, f"(28.7) |<X - Y, F - G>| <= R d1(X, Y) for {tried} random flags X, Y and interleaved "
      "height-zero F, G in the subspace lattice of Q^4")
check(good8 and nontriv > 0, f"(28.8) |<rho X, rho F - rho G> - <X, F - G>| <= 2R ht(X) under reduction mod {p} "
      f"({nontriv} cases where reduction changes the difference)")

# control: (28.8) needs F, G of height zero. Take the cut A = span(e1 + p e2) (positive height) and
# X = indicator-like flag on Z = span(e1) (height zero): reduction makes A and Z meet, excess 1/4, while ht(X) = 0.
A = [[1, p, 0, 0]]; Zc = [[1, 0, 0, 0]]; W = [[int(i == j) for j in range(n)] for i in range(n)]
Rv = 0.7
F = [(1.0, A), (-3.0, W)]; Gf = [(1.0 + Rv, A), (-3.0, W)]
X = [(1.0, Zc), (-3.0, W)]
rX = [(s_, rho(C)) for s_, C in X]; rF = [(s_, rho(C)) for s_, C in F]; rG = [(s_, rho(C)) for s_, C in Gf]
before = pairing(X, F, meet_len_q) - pairing(X, Gf, meet_len_q)
after = pairing(rX, rF, meet_len_p) - pairing(rX, rG, meet_len_p)
check(ht(A) > 0 and ht_flag(X) == 0 and abs(after - before) > 2*Rv*ht_flag(X) + 1e-9,
      f"control: F, G with a cut of positive height (ht {ht(A):.3f}) and X of height zero: the change "
      f"{abs(after - before):.3f} exceeds 2R ht(X) = 0, so (28.8) really needs F, G of height zero")

# Example 28.6: three lines in F_2^2, flags +1 on the line, -1 on the quotient
def line_flag(L): return [(1.0, [L]), (-1.0, [[1, 0], [0, 1]])]
def meet2(A, B):
    def r2(vs):
        M = [v[:] for v in vs]; r = 0
        for c in range(2):
            pv = next((i for i in range(r, len(M)) if M[i][c] % 2), None)
            if pv is None: continue
            M[r], M[pv] = M[pv], M[r]
            for i in range(len(M)):
                if i != r and M[i][c] % 2: M[i] = [(a + b) % 2 for a, b in zip(M[i], M[r])]
            r += 1
        return r
    return (r2(A) + r2(B) - r2(A + B))/2
Af, Bf, Cf = line_flag([1, 0]), line_flag([0, 1]), line_flag([1, 1])
vA = pairing(Af, Af, meet2) - pairing(Af, Cf, meet2); vB = pairing(Bf, Af, meet2) - pairing(Bf, Cf, meet2)
check(abs(vA - 2) < 1e-12 and abs(vB) < 1e-12 and abs(pairing(Af, Bf, meet2) + 1) < 1e-12,
      "Example 28.6: <A, A - C> = 2, <B, A - C> = 0, and A, B are opposite (pairing -1), so their midpoint is the zero "
      "flag where the function is 0 < 1: a difference of pairings is not concave")

# tau_2(R) = E[(|G| - R)_+^2]^(1/2) is the distance between a + s and a + clip(s) in the split model
for Rv in (0.5, 1.0, 2.0, 3.0):
    # exact: E[(|G|-R)_+^2] = 2[(1 + R^2)(1 - Phi(R)) - R phi(R)]
    Phi = .5*(1 + math.erf(Rv/math.sqrt(2))); phi = math.exp(-Rv*Rv/2)/math.sqrt(2*math.pi)
    exact = math.sqrt(2*((1 + Rv*Rv)*(1 - Phi) - Rv*phi))
    xs = [random.gauss(0, 1) for _ in range(200000)]
    mc = math.sqrt(sum((x - max(-Rv, min(Rv, x)))**2 for x in xs)/len(xs))
    check(abs(mc - exact) < 4e-3, f"tau_2({Rv}) = {exact:.4f} (Monte Carlo {mc:.4f}); k* (R eps + 2 tau_2) is small "
          f"once R is large and eps << 1/R")

# §29.1: [r]^{k*} -> Gamma = (Z/D)^{2g}, D = r^{100Bg}, k* = 200 B g^2, bijective (small instance)
for (r, Bx, g) in ((2, 1, 1), (3, 1, 1), (2, 1, 2)):
    nd = 100*Bx*g                    # digits per coordinate: use a scaled-down instance with nd -> 3
    nd_small = 3
    D = r**nd_small; kst = 2*g*nd_small
    images = set()
    for bs in itertools.product(range(r), repeat=kst):
        coords = tuple(sum(bs[c*nd_small + a]*r**a for a in range(nd_small)) % D for c in range(2*g))
        images.add(coords)
    check(len(images) == D**(2*g) == r**kst, f"digit map [r]^k* -> X[D] bijective (r={r}, g={g}, {nd_small} digits "
          f"per coordinate; in the paper 100Bg digits, k* = 200Bg^2 = 2g·100Bg)")
check(200*7*3**2 == 2*3*100*7*3, "k* = 200Bg^2 equals 2g coordinates times 100Bg digits")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
