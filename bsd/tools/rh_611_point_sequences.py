"""Round 115: RH §§6.10-6.11 (slopes at points of large height, the diagonal rank bound): the arithmetic inputs
on an actual curve, y^2 = x^3 + 17 (rank 2, generators P1 = (-2, 3), P2 = (-1, 4)).

Checks, with exact rational arithmetic:
  - canonical heights by Tate's limit h(2^k P)/(2 * 4^k) (half the log height of x, as RH §6.6 normalizes);
    quadraticity: h(2P) = 4h(P), the parallelogram law, and |h(P + R) - h(P) - h(R)| <= 2 sqrt(h(P) h(R)), so
    adding a fixed point changes the height by O(sqrt H + 1) (used for (6.32) and (6.40));
  - the split of half the log height of X(P - Q) into finite contacts and the archimedean term: for points with
    |x| bounded at infinity the finite part (1/2) log den x = h + O(1) carries the height;
  - formal multiplication by k with p not dividing k keeps the contact depth: v_p(den x(kW)) = v_p(den x(W)) for
    W in the formal group at p (so the pairwise contact depths among Q, P_1, ..., P_m0 all equal L when p > m0);
  - the bookkeeping 0 < e < C/3 with N(s - e) > cA + C, and z < d0 < m0 e.
"""
import math, random
from fractions import Fraction as Fr
random.seed(115)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)
A, B = 0, 17
O = None
def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if x1 == x2 and y1 == -y2: return None
    l = (3*x1*x1 + A)/(2*y1) if P == Q else (y2 - y1)/(x2 - x1)
    x3 = l*l - x1 - x2
    return (x3, l*(x1 - x3) - y1)
def neg(P): return None if P is None else (P[0], -P[1])
def mul(k, P):
    R, Q = None, P
    if k < 0: k, Q = -k, neg(Q)
    while k:
        if k & 1: R = add(R, Q)
        Q = add(Q, Q); k >>= 1
    return R
def hx(P):
    x = P[0]; return math.log(max(abs(x.numerator), abs(x.denominator)))
def hhat(P, k=7):
    Q = P
    for _ in range(k): Q = add(Q, Q)
    return hx(Q)/(2*4**k)
P1 = (Fr(-2), Fr(3)); P2 = (Fr(-1), Fr(4))
for P in (P1, P2):
    assert P[1]**2 == P[0]**3 + A*P[0] + B
h1, h2 = hhat(P1), hhat(P2)
print(f"   hhat(P1) = {h1:.6f}, hhat(P2) = {h2:.6f} (half-x normalization)")
good = True
pts = [P1, P2, add(P1, P2), add(P1, neg(P2)), mul(2, P1), mul(3, P2)]
H = {i: hhat(P) for i, P in enumerate(pts)}
tol = 1e-3   # Tate's limit at k = 7 is accurate to O(4^-7) times the naive-canonical difference
errs = [abs(hhat(mul(2, P1)) - 4*h1), abs(hhat(mul(3, P2)) - 9*h2), abs(hhat(add(P1, P2)) + hhat(add(P1, neg(P2))) - 2*h1 - 2*h2)]
print('   quadraticity residuals: ' + ', '.join(f'{e:.1e}' for e in errs))
good &= max(errs) < tol
for a in range(1, 4):
    for b in range(-3, 4):
        Pn = add(mul(a, P1), mul(b, P2)) if b else mul(a, P1)
        if Pn is None: continue
        hp = hhat(Pn, 6)
        for R in (P1, P2, add(P1, P2)):
            hr = hhat(R, 6); hs = hhat(add(Pn, R), 6) if add(Pn, R) is not None else 0
            good &= abs(hs - hp - hr) <= 2*math.sqrt(hp*hr) + tol
check(good, "canonical height (Tate limit at k = 7, tolerance 1e-3): h(2P) = 4h(P), h(3P) = 9h(P), parallelogram law, |h(P + R) - h(P) - h(R)| <= 2 sqrt(h(P)h(R)) on combinations aP1 + bP2")

# finite vs archimedean split for P = Q + n V where x stays bounded at infinity
good = True; rows = []
Q = P2; V = P1
for n in range(4, 40):
    P = add(Q, mul(n, V))
    D = add(P, neg(Q))                      # P - Q = nV
    x = D[0]
    fin = 0.5*math.log(x.denominator)
    total = 0.5*hx(D)
    arch = total - fin
    hh = (n*n)*h1
    if abs(float(x)) < 10:                  # bounded at the archimedean place
        rows.append((n, fin/hh, arch))
        good &= abs(fin - hh) < 3 and arch < 2
check(good and len(rows) >= 5, f"for P - Q = nV with |x(nV)| < 10 at infinity, the finite contacts (1/2) log den x(nV) equal h(nV) + O(1) and the archimedean term stays bounded ({len(rows)} values of n up to 39; e.g. n = {rows[0][0]}: finite/height = {rows[0][1]:.4f})")

# contact depth preserved by formal multiplication by k with p not dividing k
def vp(n, p):
    n = abs(n); c = 0
    if n == 0: return 10**9
    while n % p == 0: n //= p; c += 1
    return c
good = True; cnt = 0
for p in (5, 7, 11, 13):
    # find W = mV in the formal group at p: p | den x(W)
    for m in range(1, 60):
        W = mul(m, P1)
        if W is None: continue
        L = vp(W[0].denominator, p)
        if L > 0:
            for k in range(1, 8):
                if k % p == 0: continue
                Wk = mul(k, W)
                good &= vp(Wk[0].denominator, p) == L
                cnt += 1
            break
check(good and cnt > 10, f"v_p(den x(kW)) = v_p(den x(W)) for W in the formal group at p and p not dividing k (p = 5, 7, 11, 13; {cnt} cases): contact depths stay equal under multiplication by 1..m0 when p > m0")
# control: k = p raises the depth
p = 5
for m in range(1, 60):
    W = mul(m, P1)
    if vp(W[0].denominator, p) > 0: break
check(vp(mul(5, W)[0].denominator, 5) > vp(W[0].denominator, 5), "control: multiplication by k = p raises the p-adic contact depth, so p > m0 is needed")

# bookkeeping
good = True
for _ in range(10000):
    A_, c, C = random.uniform(.1, 5), random.uniform(.1, 3), random.uniform(.1, 3)
    s = random.uniform(.01, 2); N = math.floor((c*A_ + C)/s) + 1 + random.randint(0, 3)
    # choose e with 0 < e < C/3 and N(s - e) > cA + C
    emax = min(C/3, s - (c*A_ + C)/N)
    if emax <= 0: continue
    e = emax/2
    good &= 0 < e < C/3 and N*(s - e) > c*A_ + C
    d0 = random.uniform(0, 10); m0 = math.floor(d0/e) + 1
    good &= m0*e > d0
check(good, "since N s > cA + C one can pick 0 < e < C/3 with N(s - e) > cA + C, and m0 with m0 e > d0")
print("ALL PASS" if ok_all else "SOME FAIL")
