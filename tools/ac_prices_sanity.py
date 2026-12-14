"""Small explicit tests (C, round 13) of the adelic comparison theorem
(AC Thm A.1, thm:Aprices).  Self-written; reads nothing from the release.

Facts used, all from the statement of Thm A.1 and its Section A setup:
- P_v is additive on products, P_v(c) = lam*log|c|_v for scalars, and maps
  at a single point of operator norm <= 1 cannot increase it;
- direct sum rule on S: soft_{W+lam/2} at infinity, soft_W at finite v;
- H(matrix on two points at distance W) = W*log(rank);
- F_v = Euclidean norm at infinity, max norm at finite v; n_v sums to 1
  over the places above each rational place, so rational data can be
  checked over Q with n_v = 1.

Consequence tested here: for a matrix on two points the axioms FIX P_v.
At a finite v, Smith normal form T = U D V with U, V in GL(O_v) (norm 1
both ways) gives P_v(T) = P_v(D); at infinity the SVD with unitary U, V
gives P_inf(T) = P_inf(diag(singular values)).  Then (3) becomes an
explicit arithmetic statement about matrices, which we test.
"""
import math, random
from fractions import Fraction
from itertools import combinations
import numpy as np

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1

def soft(w, vals):
    if w == 0:
        return max(vals)
    m = max(vals)
    return m + w*math.log(sum(math.exp((v - m)/w) for v in vals))

# --- 1. W(S) is half the perimeter of the convex hull (Monte Carlo) ------
rng = np.random.default_rng(13)
G = rng.standard_normal((400000, 2))
def W_mc(pts):
    return math.sqrt(2*math.pi)*np.max(G @ np.array(pts).T, axis=1).mean()
def half_perimeter(pts):
    # convex hull by monotone chain
    P = sorted(set(map(tuple, pts)))
    if len(P) == 1: return 0.0
    def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in P:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    hull = lo[:-1] + up[:-1]
    return sum(math.dist(hull[i], hull[(i+1) % len(hull)]) for i in range(len(hull)))/2
ok = True
for pts in [[(0,0),(1,0)], [(0,0),(3,4)], [(0,0),(1,0),(0,1)],
            [(0,0),(2,0),(2,1),(0,1)], [(0,0),(1,0),(.5,.2),(.3,.9)]]:
    ok &= abs(W_mc(pts) - half_perimeter(pts)) < 0.02*max(1, half_perimeter(pts))
check("W(S) = half-perimeter of the hull; segment gives its length", ok)
# monotone under adding a point, 1-Lipschitz in moving one point
ok = True
for _ in range(300):
    pts = [tuple(rng.uniform(-3, 3, 2)) for _ in range(rng.integers(2, 6))]
    z = tuple(rng.uniform(-3, 3, 2))
    ok &= half_perimeter(pts) <= half_perimeter(pts + [z]) + 1e-12
    d = rng.uniform(-1, 1, 2); moved = [(pts[0][0]+d[0], pts[0][1]+d[1])] + pts[1:]
    ok &= abs(half_perimeter(moved) - half_perimeter(pts)) <= math.hypot(*d) + 1e-12
check("W monotone in S and 1-Lipschitz in each point (restriction, moving a leg)", ok)

# --- 2. One point (W = 0): the lam/2 shift is forced -----------------------
# A vector c at one point is a restriction of the scalar ||c||_2 and back by
# maps of norm 1 and ||c||_2 / ... so P_inf(c) must equal lam*log||c||_2;
# the direct sum rule with W = 0 gives soft_{lam/2}(lam log|c_j|).
ok = True
for _ in range(2000):
    lam = 10**rng.uniform(-3, 1)
    c = rng.uniform(.01, 10, rng.integers(1, 7))
    ok &= abs(soft(lam/2, [lam*math.log(x) for x in c])
              - lam*math.log(np.linalg.norm(c))) < 1e-9*max(1, lam)
    ok &= abs(soft(0, [lam*math.log(x) for x in c]) - lam*math.log(max(c))) < 1e-12
check("W=0: soft_{lam/2} of lam log|c_j| is lam log||c||_2 (inf); soft_0 is max (finite)", ok)
# and any other shift mu would break the one-point consistency
check("W=0: shift mu != lam/2 gives a different value (e.g. mu = lam/4)",
      abs(soft(.25, [0, 0]) - math.log(math.sqrt(2))) > 1e-3)

# --- 3. Matrices: exact local values from Smith form and SVD -------------
def det(M):
    M = [[Fraction(x) for x in r] for r in M]; n = len(M); d = Fraction(1)
    for i in range(n):
        piv = next((r for r in range(i, n) if M[r][i] != 0), None)
        if piv is None: return 0
        if piv != i: M[i], M[piv] = M[piv], M[i]; d = -d
        d *= M[i][i]
        for r in range(i+1, n):
            f = M[r][i]/M[i][i]
            for cc in range(i, n): M[r][cc] -= f*M[i][cc]
    return int(d)
def minors_gcd(T, k):
    g = 0
    for R in combinations(range(len(T)), k):
        for C in combinations(range(len(T[0])), k):
            g = math.gcd(g, abs(det([[T[r][c] for c in C] for r in R])))
    return g
def vp(n, p):
    v = 0
    while n % p == 0: n //= p; v += 1
    return v
def primes_of(n):
    out, d = [], 2
    while d*d <= n:
        if n % d == 0:
            out.append(d)
            while n % d == 0: n //= d
        d += 1
    if n > 1: out.append(n)
    return out
def local_values(T, lam, Wd):
    """H, P_inf, {p: P_p}, F_inf, {p: F_p} for an integer matrix on a wire."""
    r = np.linalg.matrix_rank(np.array(T, dtype=float))
    gs = [1] + [minors_gcd(T, k) for k in range(1, r+1)]
    divs = [gs[k]//gs[k-1] for k in range(1, r+1)]     # elementary divisors
    sv = np.linalg.svd(np.array(T, dtype=float), compute_uv=False)[:r]
    a = Wd + lam/2
    H = Wd*math.log(r)
    Pinf = soft(a, [lam*math.log(s) for s in sv])
    ps = sorted(set(p for d in divs for p in primes_of(d)))
    Pp = {p: soft(Wd, [-lam*vp(d, p)*math.log(p) for d in divs]) for p in ps}
    Finf = math.sqrt(sum(x*x for row in T for x in row))
    Fp = {p: p**(-min(vp(abs(x), p) for row in T for x in row if x)) for p in ps}
    return r, H, Pinf, Pp, Finf, Fp, divs, sv

# 3a. the paper's example diag(1, p^m) and the 2x2 Hadamard matrix at p = 2
ok = True
for p in [2, 3, 5, 7]:
    for m in range(1, 6):
        for lam in [.1, .5, 1, 3]:
            r, H, Pinf, Pp, Finf, Fp, *_ = local_values([[1, 0], [0, p**m]], lam, 1.0)
            ok &= abs(Pp[p] - math.log(1 + p**(-m*lam))) < 1e-12   # paper L449
            a = 1 + lam/2; x = p**(m*lam)
            ok &= abs((Pinf - H) + (Pp[p] - H)
                      - (a*math.log(1 + x**(1/a)) + math.log(1 + 1/x) - 2*math.log(2))) < 1e-9
check("diag(1,p^m): P_p = log(1+p^(-m lam)) as the paper says; sum = a log(1+x^(1/a)) + log(1+1/x) - 2 log 2", ok)
ok = True
for lam in [.1, .5, 1, 3]:
    r, H, Pinf, Pp, Finf, Fp, *_ = local_values([[1, 1], [1, -1]], lam, 1.0)
    ok &= abs(Pinf - (1 + lam)*math.log(2)) < 1e-9          # sqrt2 * unitary
    ok &= abs(Pp[2] - math.log(1 + 2**(-lam))) < 1e-9       # Smith form diag(1,2)
    ok &= abs((Pinf - H) + (Pp[2] - H) - math.log((2**lam + 1)/2)) < 1e-9
    ok &= abs(Pinf - (H + lam*math.log(Finf))) < 1e-9       # (3) is tight at inf
check("Hadamard [[1,1],[1,-1]]: sum = log((2^lam+1)/2) > 0; bound at infinity is an equality", ok)
# (A round-12 mental note had P_2 = (1 - lam) log 2, which is only the lower
# bound from H*H = 2I; the Smith form gives the exact value log(1 + 2^-lam).)

# 3b/3c. random integer matrices: the two inequalities of (3), and the
# Jensen/Plucker lower bound for the sum
random.seed(13)
ok1 = ok2 = okJ = True; worst = 1e9; n_tested = 0
for trial in range(3000):
    nr, nc = random.randint(1, 4), random.randint(1, 4)
    B = random.choice([2, 3, 6, 20])
    T = [[random.randint(-B, B) for _ in range(nc)] for _ in range(nr)]
    if all(x == 0 for row in T for x in row): continue
    g = 0
    for row in T:
        for x in row: g = math.gcd(g, abs(x))
    T = [[x//g for x in row] for row in T]          # scalar invariance
    lam = random.choice([.01, .1, .5, 1, 2, 5, 20]); Wd = random.choice([.25, 1, 3])
    r, H, Pinf, Pp, Finf, Fp, divs, sv = local_values(T, lam, Wd)
    n_tested += 1
    ok1 &= Pinf <= H + lam*math.log(Finf) + 1e-9
    ok1 &= all(Pp[p] <= H + lam*math.log(Fp[p]) + 1e-12 for p in Pp)
    S = (Pinf - H) + sum(Pp[p] - H for p in Pp)
    ok2 &= S >= -1e-9
    # Jensen + product formula: S >= (lam/r) h(Plucker) + (lam/2) log r where
    # h = log sqrt(sum minors^2) - log gcd(minors) = sum_v log of Plucker norm
    pl = []
    for R in combinations(range(nr), r):
        for C in combinations(range(nc), r):
            pl.append(det([[T[i][j] for j in C] for i in R]))
    gp = 0
    for x in pl: gp = math.gcd(gp, abs(x))
    hpl = math.log(math.sqrt(sum(x*x for x in pl))) - math.log(gp)
    okJ &= S >= (lam/r)*hpl + (lam/2)*math.log(r) - 1e-9 and hpl >= -1e-12
    worst = min(worst, S)
check(f"random integer matrices ({n_tested}): P_v <= H + lam log F_v at every place", ok1)
check(f"random integer matrices: sum_v (P_v - H) >= 0 (min seen {worst:.3g})", ok2)
check("sum >= (lam/r) h(Plucker) + (lam/2) log r >= 0 (Jensen + product formula)", okJ)

# --- 4. adversarial search: minimise the sum over 2x2 and 3x3 matrices ---
best = (1e9, None)
for trial in range(4000):
    n = random.choice([2, 3])
    T = [[random.randint(-12, 12) for _ in range(n)] for _ in range(n)]
    if det(T) == 0: continue
    lam = random.choice([.05, .3, 1, 4])
    r, H, Pinf, Pp, *_ = local_values(T, lam, 1.0)
    S = (Pinf - H) + sum(Pp[p] - H for p in Pp)
    if S < best[0]: best = (S, T, lam)
check(f"adversarial search over 2x2, 3x3: min sum {best[0]:.3g} >= 0", best[0] >= -1e-9)

# --- 5. the triangle GHZ: restriction to an edge does not increase H or P_p
ok = True
for _ in range(300):
    pts = [tuple(rng.uniform(-2, 2, 2)) for _ in range(3)]
    q = int(rng.integers(2, 9))
    Wt = half_perimeter(pts); We = math.dist(pts[0], pts[1])
    ok &= We*math.log(q) <= Wt*math.log(q) + 1e-12          # H and P_p
    lam = 10**rng.uniform(-2, 1)
    # at infinity the contracting functional (1,...,1) has norm sqrt q:
    # (4) allows an increase of at most 0 + lam log sqrt q
    ok &= (We + lam/2)*math.log(q) <= (Wt + lam/2)*math.log(q) + lam*math.log(math.sqrt(q)) + 1e-12
check("triangle GHZ -> edge wire: no forbidden increase in H, P_p, P_inf", ok)

print("ALL PASS" if fails == 0 else f"{fails} FAILED")
