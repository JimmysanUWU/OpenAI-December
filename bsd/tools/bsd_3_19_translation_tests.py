"""Round 203: BSD Lemma 3.19 (translations and two sections), the explicit parts.
Checks:
 1. The addition formula used for the ordinate: (Y(P) - Y(Q))^2 = A^2 (X(P+Q) + X(P) + X(Q)),
    A = X(P) - X(Q), with P = p - b, Q = 2b, P + Q = p + b, on random points of y^2 = x^3 + a x + c over
    F_p (p = 101, 1009) and on rational points of y^2 = x^3 + 17 (exact).
 2. The Weierstrass-sigma identity behind a_{2b}/a_0 = X(p - b + w) - X(2b) up to a constant: as functions
    of u, X(u) - X(v) vanishes exactly at u = +-v (checked: zeros of X(u) - X(v) over F_p are u = v, -v).
 3. Non-vanishing at a test prime q: an ordinary point reduces to a point of order dividing D #E(F_q),
    while a torsion component of order l^k with l^k > #E(F_q) (l not dividing D) keeps its order, so the
    sum is never O mod q. Checked on y^2 = x^3 + 17 mod q: orders of reductions divide #E(F_q) <= q + 1 + 2 sqrt q.
"""
import random, math
from fractions import Fraction as Fr
random.seed(203)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
def make(p, a, c):
    inv = lambda v: pow(v % p, p - 2, p)
    def add(P, Q):
        if P is None: return Q
        if Q is None: return P
        if P[0] == Q[0] and (P[1] + Q[1]) % p == 0: return None
        l = (3*P[0]**2 + a)*inv(2*P[1]) % p if P == Q else (Q[1] - P[1])*inv(Q[0] - P[0]) % p
        x3 = (l*l - P[0] - Q[0]) % p
        return (x3, (l*(P[0] - x3) - P[1]) % p)
    pts = [(x, y) for x in range(p) for y in range(p) if (y*y - x**3 - a*x - c) % p == 0]
    return add, pts
ok1 = True; n1 = 0
for p in (101, 1009):
    a, c = 2, 5
    add, pts = make(p, a, c)
    neg = lambda P: None if P is None else (P[0], (-P[1]) % p)
    for _ in range(500):
        pp, b = random.choice(pts), random.choice(pts)
        P = add(pp, neg(b)); Q = add(b, b); S = add(pp, b)
        if P is None or Q is None or S is None or P[0] == Q[0]: continue
        A = (P[0] - Q[0]) % p
        ok1 &= ((P[1] - Q[1])**2 - A*A*(S[0] + P[0] + Q[0])) % p == 0; n1 += 1
# rational points on y^2 = x^3 + 17
def qadd(P, Q):
    if P[0] == Q[0]:
        l = 3*P[0]**2/(2*P[1])
    else:
        l = (Q[1] - P[1])/(Q[0] - P[0])
    x3 = l*l - P[0] - Q[0]; return (x3, l*(P[0] - x3) - P[1])
R1, R2 = (Fr(-2), Fr(3)), (Fr(-1), Fr(4))
gen = [R1, R2, qadd(R1, R2), qadd(R1, R1), qadd(R2, R2)]
for P in gen:
    for Q in gen:
        if P[0] == Q[0]: continue
        S = qadd(P, Q); A = P[0] - Q[0]
        ok1 &= (P[1] - Q[1])**2 == A*A*(S[0] + P[0] + Q[0]); n1 += 1
check(f"(Y(P) - Y(Q))^2 = A^2 (X(P+Q) + X(P) + X(Q)) ({n1} cases, F_101, F_1009 and Q)", ok1)
add, pts = make(101, 2, 5); ok2 = True
for v in random.sample(pts, 30):
    zeros = [u for u in pts if u[0] == v[0]]
    ok2 &= set(zeros) == {v, (v[0], (-v[1]) % 101)} or (v[1] == 0 and zeros == [v])
check("X(u) - X(v) vanishes exactly at u = +-v", ok2)
ok3 = True
for q in (5, 7, 11, 13, 19, 23, 29, 31, 37, 41, 43):
    add, pts = make(q, 0, 17)
    N = len(pts) + 1
    ok3 &= abs(q + 1 - N) <= 2*math.sqrt(q)
    for P in pts:
        k, Q = 1, P
        while Q is not None: Q = add(Q, P); k += 1
        ok3 &= N % k == 0
check("orders of points mod q divide #E(F_q) <= q + 1 + 2 sqrt q (y^2 = x^3 + 17, q <= 43)", ok3)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
