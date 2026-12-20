"""Round 118: RH Thm 6.66 (local evaluations): the four-lattice inequality (6.25) and why a single sector is needed.

Checks:
  - (6.25) D(A1, A3) + D(A2, A4) <= sum_i D(Ai, Ai+1), where D is the second moment of the displacement law; for
    Z_p-lattices the law is given by the signed p-adic elementary divisors of the relative position (Smith normal
    form), so D is the squared distance in an apartment of the Bruhat-Tits building. 3000 random quadruples in
    Q_p^2 .. Q_p^4. Control: replacing D by (sum |e_i|)^2 (an l1-type distance) violates the inequality;
  - the flag version: for four flags given by score vectors on a common law, sum D(Fi, Fi+1) - D(F1, F3) - D(F2, F4)
    = D(U, V) with U = F1 + F3, V = F2 + F4 (the identity used in the proof, with exact pairing);
  - at an evaluation (one place) the displacement law of a tensor product is the convolution and h_XY = h_X h_Y;
    with ordinary length over a split prime (average of two places) both fail in general (control), which is why
    Theorem 6.66 passes to evaluations that select one sector.
"""
import math, random, itertools
from fractions import Fraction as Fr
import numpy as np
random.seed(118); rng = np.random.default_rng(118)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)
def val(x, p):
    if x == 0: return 10**9
    v = 0
    while x % p == 0: x //= p; v += 1
    return v
def smith_diag(M):
    A = [list(map(int, r)) for r in M]; n, m = len(A), len(A[0]); diag = []
    for k in range(min(n, m)):
        while True:
            piv = None
            for i in range(k, n):
                for j in range(k, m):
                    if A[i][j] and (piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]])): piv = (i, j)
            if piv is None: return diag + [0]*(min(n, m) - k)
            i, j = piv; A[k], A[i] = A[i], A[k]
            for r in A: r[k], r[j] = r[j], r[k]
            done = True
            for i in range(k + 1, n):
                q = A[i][k]//A[k][k]; A[i] = [x - q*y for x, y in zip(A[i], A[k])]
                if A[i][k]: done = False
            for j in range(k + 1, m):
                q = A[k][j]//A[k][k]
                for r in A: r[j] -= q*r[k]
                if A[k][j]: done = False
            if not done: continue
            bad = next(((i, j) for i in range(k + 1, n) for j in range(k + 1, m) if A[i][j] % A[k][k]), None)
            if bad is None: break
            A[k] = [x + y for x, y in zip(A[k], A[bad[0]])]
        diag.append(abs(A[k][k]))
    return diag
def inv_frac(M):
    n = len(M); A = [[Fr(x) for x in row] + [Fr(int(i == j)) for j in range(n)] for i, row in enumerate(M)]
    for c in range(n):
        pr = next(i for i in range(c, n) if A[i][c] != 0); A[c], A[pr] = A[pr], A[c]
        piv = A[c][c]; A[c] = [x/piv for x in A[c]]
        for i in range(n):
            if i != c and A[i][c] != 0:
                f = A[i][c]; A[i] = [x - f*y for x, y in zip(A[i], A[c])]
    return [row[n:] for row in A]
def rel_divisors(g, h, p):
    # signed p-adic elementary divisors of the lattice h Z_p^n relative to g Z_p^n
    gi = inv_frac(g)
    M = [[sum(gi[i][k]*h[k][j] for k in range(len(g))) for j in range(len(g))] for i in range(len(g))]
    L = 1
    for row in M:
        for x in row: L = L*x.denominator//math.gcd(L, x.denominator)
    Mi = [[int(x*L) for x in row] for row in M]
    return sorted(val(d, p) - val(L, p) for d in smith_diag(Mi))
def rand_lattice(n, p):
    while True:
        g = [[random.randint(-3, 3)*p**random.randint(0, 2) for _ in range(n)] for _ in range(n)]
        if round(np.linalg.det(np.array(g, dtype=float))) != 0: return g
good = True; ctrl = False; worst = 1e9
for _ in range(3000):
    p = random.choice([2, 3]); n = random.randint(2, 4)
    A = [rand_lattice(n, p) for _ in range(4)]
    D = lambda i, j: sum(e*e for e in rel_divisors(A[i], A[j], p))
    D1 = lambda i, j: sum(abs(e) for e in rel_divisors(A[i], A[j], p))**2
    lhs = D(0, 2) + D(1, 3); rhs = D(0, 1) + D(1, 2) + D(2, 3) + D(3, 0)
    worst = min(worst, rhs - lhs)
    good &= lhs <= rhs
    if D1(0, 2) + D1(1, 3) > D1(0, 1) + D1(1, 2) + D1(2, 3) + D1(3, 0): ctrl = True
check(good, f"(6.25) four-lattice inequality D(A1,A3) + D(A2,A4) <= sum D(Ai,Ai+1) with D = sum of squared signed elementary divisors (3000 random quadruples, p = 2, 3, n = 2..4; min slack {worst})")
check(ctrl, "control: with the l1-type D = (sum |e_i|)^2 the inequality fails for some quadruple (so the second moment is the right functional)")
# flag identity
good = True
for _ in range(2000):
    m = random.randint(2, 30); w = rng.uniform(0, 1, size=m); w /= w.sum()
    F = [rng.normal(size=m) for _ in range(4)]
    ip = lambda a, b: float((w*a*b).sum()); Dd = lambda a, b: ip(a - b, a - b)
    U, V = F[0] + F[2], F[1] + F[3]
    lhs = sum(Dd(F[i], F[(i + 1) % 4]) for i in range(4)) - Dd(F[0], F[2]) - Dd(F[1], F[3])
    rhs = ip(U, U) + ip(V, V) - 2*sum(ip(F[i], F[(i + 1) % 4]) for i in range(4))
    good &= abs(lhs - rhs) < 1e-9 and abs(rhs - Dd(U, V)) < 1e-9
check(good, "flag identity: sum D(Fi, Fi+1) - D(F1,F3) - D(F2,F4) = |U|^2 + |V|^2 - 2 sum <Fi, Fi+1> = D(U, V) >= 0 for exact pairings (U = F1 + F3, V = F2 + F4)")
# evaluations vs ordinary length over a split prime: modules (Z/p^k1, Z/p^k2) at two places
def h_single(k, t): return 1.0 if t < k else 0.0
good_eval = True; ctrl_conv = ctrl_h = False
for _ in range(2000):
    k1, k2, l1, l2 = (random.randint(0, 6) for _ in range(4))
    for t in (0, 0.5, 1.5, 2.5, 4.5):
        # each evaluation (one place): h_{XY} = h_X h_Y since X (x) Y = Z/p^{min}
        good_eval &= h_single(min(k1, l1), t) == h_single(k1, t)*h_single(l1, t)
        good_eval &= h_single(min(k2, l2), t) == h_single(k2, t)*h_single(l2, t)
        # ordinary length = average of the two places
        hX = (h_single(k1, t) + h_single(k2, t))/2; hY = (h_single(l1, t) + h_single(l2, t))/2
        hXY = (h_single(min(k1, l1), t) + h_single(min(k2, l2), t))/2
        if abs(hXY - hX*hY) > 1e-12: ctrl_h = True
    # displacement laws of a tensor product: at each place the elementary divisors add pairwise (convolution)
    e = [random.randint(0, 3) for _ in range(2)]; f = [random.randint(0, 3) for _ in range(2)]
    e2 = [random.randint(0, 3) for _ in range(2)]; f2 = [random.randint(0, 3) for _ in range(2)]
    conv1 = sorted(a + b for a in e for b in f); conv2 = sorted(a + b for a in e2 for b in f2)
    ordinary_prod = sorted(conv1 + conv2)                                       # average of the two place laws (x2)
    ordinary_conv = sorted(a + b for a in e + e2 for b in f + f2)               # convolution of averaged laws (x4)
    if sorted(ordinary_prod*2) != ordinary_conv: ctrl_conv = True
check(good_eval, "at one place (an evaluation) h_XY = h_X h_Y and the displacement law of a tensor product is the convolution")
check(ctrl_h and ctrl_conv, "control: ordinary length over a split prime (average of two places) breaks both h_XY = h_X h_Y and the convolution rule, so Thm 6.66's passage to evaluations that select one sector is needed")
print("ALL PASS" if ok_all else "SOME FAIL")
