"""Round 205: BSD Lemma 3.23 (collision depth): at a nonexceptional finite place, the depth
delta_ij = -log ||sigma(t_j - t_i)||_v behaves like the formal-group valuation of t_j - t_i, so
delta_ik >= min(delta_ij, delta_jk) (addition in the formal group), and two points differing by nonzero
torsion cannot both be close to t_i (torsion separation).
Model: rational points P = a R1 + b R2 on y^2 = x^3 + 17 (rank 2, |a|,|b| <= 3), p = 5, 7, 11, 13; depth of
P - Q at p is k >= 1 when P - Q lies in E_k(Q_p) (v_p(x) = -2k, z = -x/y has v_p(z) = k), else 0.
Checks:
 1. ultrametric delta_ik >= min(delta_ij, delta_jk) on all triples (exhaustive over the chosen points);
 2. the depth of P - Q equals v_p(z(P - Q)) when positive, with z = -x/y, and equals -v_p(x)/2;
 3. torsion separation: E(Q) here has trivial torsion; using the 2-torsion of y^2 = x^3 - 25x (T = (5, 0), rank 1)
    instead, no point is within positive depth of both Q and Q + T at p = 3, 7, 11 (the formal group
    E_1(Q_p) has no 2-torsion for odd p).
"""
import itertools
from fractions import Fraction as Fr
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
def vp(q, p):
    q = Fr(q)
    if q == 0: return 10**9
    v = 0; n, d = q.numerator, q.denominator
    while n % p == 0: n //= p; v += 1
    while d % p == 0: d //= p; v -= 1
    return v
def make_add(a4):
    def add(P, Q):
        if P is None: return Q
        if Q is None: return P
        if P[0] == Q[0]:
            if P[1] + Q[1] == 0: return None
            l = (3*P[0]**2 + a4)/(2*P[1])
        else:
            l = (Q[1] - P[1])/(Q[0] - P[0])
        x3 = l*l - P[0] - Q[0]; return (x3, l*(P[0] - x3) - P[1])
    return add
add = make_add(0); neg = lambda P: None if P is None else (P[0], -P[1])
def mul(n, P):
    R = None; Q = P if n >= 0 else neg(P); n = abs(n)
    while n:
        if n & 1: R = add(R, Q)
        Q = add(Q, Q); n >>= 1
    return R
R1, R2 = (Fr(-2), Fr(3)), (Fr(-1), Fr(4))
pts = []
for a in range(-2, 3):
    for b in range(-2, 3):
        P = add(mul(a, R1), mul(b, R2))
        if P is not None: pts.append(P)
def depth(P, Q, p):
    D = add(P, neg(Q))
    if D is None: return 10**9
    v = vp(D[0], p)
    return -v//2 if v < 0 else 0
ok1 = ok2 = True; ntr = 0
for p in (5, 7, 11, 13):
    for P, Q in itertools.permutations(pts, 2):
        D = add(P, neg(Q))
        if D is None: continue
        k = depth(P, Q, p)
        if k > 0:
            ok2 &= vp(D[0], p) == -2*k and vp(-D[0]/D[1], p) == k
    for P, Q, R in itertools.permutations(pts, 3):
        ok1 &= depth(P, R, p) >= min(depth(P, Q, p), depth(Q, R, p)); ntr += 1
check(f"ultrametric delta_ik >= min(delta_ij, delta_jk) ({ntr} ordered triples, p = 5..13)", ok1)
check("positive depth k: v_p(x) = -2k and v_p(z) = k with z = -x/y", ok2)
# torsion separation on y^2 = x^3 - 25x (rank 1) with T = (5, 0)
add2 = make_add(-25); T = (Fr(5), Fr(0))
# rational points found by a small search
cand = []
for num in range(-200, 2001):
    for den in (1, 4, 9, 16, 25, 36, 49, 64, 100, 144):
        x = Fr(num, den); r = x**3 - 25*x
        if r > 0:
            n, d = r.numerator, r.denominator
            sn, sd = int(round(n**0.5)), int(round(d**0.5))
            if sn*sn == n and sd*sd == d: cand.append((x, Fr(sn, sd)))
ok3 = True; tested = 0; close = 0
negp = lambda P: None if P is None else (P[0], -P[1])
def depth2(P, Q, p):
    D = add2(P, negp(Q))
    if D is None: return 10**9
    v = vp(D[0], p); return -v//2 if v < 0 else 0
for p in (3, 7, 11):
    for Q in cand:
        QT = add2(Q, T)
        if QT is None: continue
        for P in cand:
            if P in (Q, QT): continue
            ok3 &= not (depth2(P, Q, p) > 0 and depth2(P, QT, p) > 0); tested += 1
            close += depth2(P, Q, p) > 0
check(f"no point is close to both Q and Q + T at p = 3, 7, 11 ({tested} tests on y^2 = x^3 - 25x)", ok3 and tested > 0)
check("the test is not vacuous: some pairs do have positive depth", close > 0, f"{close} close pairs")
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
