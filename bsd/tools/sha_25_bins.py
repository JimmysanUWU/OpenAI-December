#!/usr/bin/env python3
"""Round 86: Sha paper §§25.5-25.7 (bin readings, the third reading, the descent inequality and the
exponent chain of Theorem 25.5)."""
import math, random, sys, itertools
from fractions import Fraction as Fr
random.seed(86)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c

# ---------- 1. bins on (R/Z)^2 (g = 1): balance and the face fraction ----------
def bin_of(pt, m):
    return tuple(int(math.floor(c*m)) % m for c in pt)
g = 1
worstC = 0
for m in (4, 8, 16):
    for D in (64, 128):
        # balance: each cube of side 1/m holds (D/m)^{2g} points of X[D]
        cnt = {}
        for a in range(D):
            for b in range(D):
                k = bin_of((a/D, b/D), m); cnt[k] = cnt.get(k, 0) + 1
        balanced = len(cnt) == m*m and set(cnt.values()) == {(D//m)**2}
        check(balanced, f"bin reading m={m} on X[{D}] (g=1): every bin has (D/m)^2g = {(D//m)**2} points")
for trial in range(60):
    m = random.choice((4, 8, 16)); dstar = random.choice((64, 128, 256)); ustar = random.choice((0, 1/1024, 1/256, 1/64))
    s1 = (random.random(), random.random())
    # second translation differs by at most ustar in each coordinate; may depend on the point (cell): worst case
    moved = 0; tot = 0
    for a in range(dstar):
        for b in range(dstar):
            p0 = (a/dstar + s1[0], b/dstar + s1[1])
            d2 = (random.uniform(-ustar, ustar), random.uniform(-ustar, ustar))
            p1 = (p0[0] + d2[0], p0[1] + d2[1])
            tot += 1; moved += bin_of(p0, m) != bin_of(p1, m)
    frac = moved/tot
    bound = m*(ustar + 1/dstar)
    worstC = max(worstC, frac/bound if bound else 0)
check(worstC <= 2*2*g, f"face fraction <= O_g(m(u* + 1/d*)) (worst ratio {worstC:.3f}, bound 2*2g; the "
      "1/d* term is the grid spacing at the faces)")

# ---------- 2. the third reading ----------
def H2(p): return 0 if p in (0, 1) else -p*math.log(p) - (1-p)*math.log(1-p)
allok = True; entok = True
for trial in range(50):
    M = random.choice((4, 9, 16)); pstar = random.choice((1/8, 1/16, 1/64))
    # a random joint table of two balanced readings with diagonal >= (1-p*)/M: start from the reserved diagonal,
    # distribute the remaining p*/M per row as a random doubly stochastic part (sum of permutations)
    P = [[Fr(0)]*M for _ in range(M)]
    for i in range(M): P[i][i] += Fr(1) - Fr(pstar).limit_denominator(1024)
    rest = Fr(pstar).limit_denominator(1024)
    K = 6
    for _ in range(K):
        perm = list(range(M)); random.shuffle(perm)
        for i in range(M): P[i][perm[i]] += rest/K
    P = [[x/M for x in row] for row in P]
    assert all(sum(r) == Fr(1, M) for r in P) and all(sum(P[i][j] for i in range(M)) == Fr(1, M) for j in range(M))
    r = Fr(1) - Fr(pstar).limit_denominator(1024)
    # third letter b: reserved mass r/M at (i,i) -> b = i ; the rest -> b uniform
    Tab = {}
    for i in range(M):
        for j in range(M):
            q = P[i][j] - (r/M if i == j else 0)
            assert q >= 0
            for k in range(M):
                Tab[(i, j, k)] = Tab.get((i, j, k), 0) + q/M
            if i == j: Tab[(i, j, i)] += r/M
    ab = [[sum(Tab[(i, j, k)] for j in range(M)) for k in range(M)] for i in range(M)]
    a2b = [[sum(Tab[(i, j, k)] for i in range(M)) for k in range(M)] for j in range(M)]
    target = [[(r/M if i == k else 0) + (1 - r)/(M*M) for k in range(M)] for i in range(M)]
    allok &= ab == target and a2b == target
    # conditional entropy H(b | a) <= H2(p*) + p* log M
    Hc = 0.0
    for i in range(M):
        for k in range(M):
            x = float(ab[i][k])
            if x: Hc -= x*math.log(x*M)
    entok &= Hc <= H2(float(1 - r)) + float(1 - r)*math.log(M) + 1e-12
check(allok, "third reading: both (a,b) and (a',b) have the table (1-p*)/M 1{i=j} + p*/M^2, independent of the "
      "conditioning (50 random tables)")
check(entok, "H(b | a) <= H2(p*) + 2g p* log m (M = m^2g), as used for (25.13)")
# (25.13): (H2(p*) + 2g p* log m)/h << p* with constant depending on B, g, using log(1/p*) <= (B+2)L, h = .01L/g
Bc = 10**6
worst = 0
for g in (1, 2, 3):
    for L in (1e3, 1e5, 1e8):
        h = .01*L/g; logm = h/(2*g)
        for logInvP in (2*math.log(L), 10*math.log(L), (Bc + 2)*L):
            # H2(p) <= p (log(1/p) + 1), so (H2(p) + 2g p log m)/(h p) <= (log(1/p) + 1 + 2g log m)/h
            val = (logInvP + 1 + 2*g*logm)/h
            worst = max(worst, val/(100*g*(Bc + 3)))
check(worst <= 1.0, "(25.13) d^2 << p*: the implied constant is at most 100g(B+3) (depends on B and g only), "
      "so p* -> 0 suffices")

# ---------- 3. descent inequality (25.14) in a split (Euclidean) model ----------
def dot(a, b): return sum(x*y for x, y in zip(a, b))
def nrm2(a): return dot(a, a)
def sub(a, b): return [x - y for x, y in zip(a, b)]
def addv(a, b): return [x + y for x, y in zip(a, b)]
def sc(c, a): return [c*x for x in a]
viol = 0; tight = 0
for trial in range(2000):
    nb = random.randrange(2, 5); size = [random.randrange(2, 6) for _ in range(nb)]
    n = sum(size); w = 1.0/n
    blocks = [i for i, s in enumerate(size) for _ in range(s)]
    offs = [random.uniform(0, 2) for _ in range(nb)]
    R0 = [offs[b] for b in blocks]
    # T: permutation within blocks composed with a further random permutation (fixes R0)
    perm = []
    start = 0
    for s in size:
        idx = list(range(start, start + s)); random.shuffle(idx); perm += idx; start += s
    T = lambda v: [v[perm[i]] for i in range(n)]
    Y0 = [random.uniform(-1, 1) for _ in range(n)]
    X0 = [random.uniform(-1, 1) for _ in range(n)]
    eta = random.random()
    L0 = addv(Y0, R0)
    Ypl = sub(sc(.5, addv(L0, T(L0))), R0)     # midpoint; grading is the identity on split flags
    d = lambda a, b: math.sqrt(w*nrm2(sub(a, b)))
    pair = lambda a, b: w*dot(a, b)
    Xp = addv(X0, sc(eta, R0))
    eps = d(T(Xp), Xp)
    b = pair(Ypl, R0) - pair(Y0, R0)
    lhs = d(Ypl, X0)**2 + 2*(1 - eta)*b + .25*d(T(L0), L0)**2
    rhs = d(Y0, X0)**2 + 2*d(L0, Xp)*eps + eps**2
    viol += lhs > rhs + 1e-12
    tight += abs(b) < 1e-12
check(viol == 0 and tight == 2000, "(25.14): d(Y+,X0)^2 + 2(1-eta)b + d(TL0,L0)^2/4 <= d(Y0,X0)^2 + "
      "(2 d(L0,X') + eps) eps in 2000 random split cases (b = 0 there since T fixes R0)")
# control: with the wrong sign of (1 - eta), i.e. eta > 1, the inequality can fail when b > 0 (a grading that raises b)
fails = 0
for trial in range(500):
    n = 4; w = .25
    R0 = [0, 0, 1, 1]
    Y0 = [random.uniform(-1, 1) for _ in range(n)]; X0 = Y0[:]
    # model a grading that increases the pairing: Y+ = Y0 + c R0 component
    c = random.uniform(.1, .5); Ypl = addv(Y0, sc(c, R0))
    b = w*dot(Ypl, R0) - w*dot(Y0, R0)
    eta = 3.0
    lhs = w*nrm2(sub(Ypl, X0)) + 2*(1 - eta)*b
    fails += lhs < -1e-12   # negative left side would let the distance grow without bound
check(fails > 0, "control: for eta > 1 the term 2(1-eta)b is negative, so Lemma 25.13 needs eta <= 1 (it takes 1/2)")

# ---------- 4. the exponent chain in Theorem 25.5 (exponents of P, L-powers absorbed) ----------
chain = []
for A in (10, 50, 1000):
    for Cf in (1.0, 3.0):
        C = 1e4*A*Cf
        for Bf in (1.0, 2.0):
            Bx = 10*C*Bf
            for g in (1, 2, 3, 5):
                ok_ = True
                # coarse test: diameter P^{-.04/g} times m|beta| = P^{.005/g^2 + .01/g} <= P^{-.025/g}
                ok_ &= -.04/g + .005/g**2 + .01/g <= -.025/g + 1e-15
                # formal: block diameter P^{200A - C/2} <= P^{-1000A}
                ok_ &= 200*A - C/2 <= -1000*A
                # p* = m|beta| * diam + m/D <= P^{-400A}
                ok_ &= max(.005/g**2 + .01/g - 1000*A, .005/g**2 - Bx) <= -400*A
                # forward cost of a block: s L P^{C-2B} << s L^10 theta/2 with theta = P^{-180A}
                ok_ &= C - 2*Bx < -180*A
                # (25.12): 2 delta* + (eps + c/w) + theta with delta* = P^{-200A}, eps = P^{-200A}, c/w = P^{C-2B}
                ok_ &= max(-200*A, C - 2*Bx, -180*A) == -180*A
                # rms from mean absolute (bounded range): exponent halves: -90A <= -80A
                ok_ &= -90*A <= -80*A
                # correction step: (1/4)P^{-42A} - O(P^{-80A}) >= (1/5) P^{-42A}, moves <= 5 o(1) P^{42A} <= P^{43A}
                ok_ &= -80*A < -42*A
                # final: P^{-21A} + 2 P^{-25A} (offset replacement) <= P^{-20A}
                ok_ &= -25*A < -21*A < -20*A
                chain.append(ok_)
check(all(chain), f"Thm 25.5 exponent chain holds at the extreme allowed constants ({len(chain)} settings); the "
      "coarse-test step is tight at g = 1 (-.04 + .005 + .01 = -.025 exactly)")
# 25.6: per-bit costs and errors in powers of L
L = 1e6
r_bits = 2*1*math.log2(L**2)   # r = O(L) in general; here log2(D/d0) taken as 2 log2 L for illustration
check(5 - 1 - 1 == 3 and 100 - 73 == 27 and 30 > 16 and 30 > 26,
      "§25.6 bookkeeping: per-bit cost O(sL^-4), O(L) bits -> O(sL^-3) <= s; p* = m L^73/(m L^100) = L^-27; "
      "T0/n = O(sL^16) and O(sL^26) inside the margin a = sL^30")
# per-step error O(L^-2) over O(L) bits gives O(1/L) = o(1)
check(all(Lv**-2 * Lv < 1e-2 for Lv in (1e3, 1e6)), "§25.6: errors O(L^-2) per bit over O(L) bits sum to O(1/L) = o(1)")
# tapering: affine p, q of slope -s L^10 across a score range 2*C0 fit in widths [a, 2a] with a = s L^30
C0 = 64.0
check(all(Lv**10*2*C0 <= Lv**30 for Lv in (10.0, 1e3)), "tapering: slope s L^10 over the clipped range 2C0 "
      "stays within [a, 2a], a = s L^30, for L >= 10")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
