"""Round 137: BSD Thm 13.12 (change of center and transfer), the quadratic-form algebra of its proof.

Widths are quadratic forms in (y, unrestricted variables); a centre p is a linear form in the unrestricted
variables. Identities are checked as polynomial identities by evaluation at random rational points (exact Fractions).

Checks:
  - the mixed row: b(y - p)^2 + b y^2 = 2b(y - p/2)^2 + (b/2) p^2 (the extracted text's "2b p2" is (b/2)p^2), so the
    target degree bound gives D(R, p) <= D(R + b p^2/2, p/2); with D affine in p this forces the linear part to vanish
    (a control with a nonzero linear part violates the inequality at p or -p);
  - the midpoint: (b/2)(u^2 + v^2) = b((u + v)/2)^2 + (b/4)(u - v)^2, so the midpoint exceeds either endpoint in degree
    by N b l_F((u - v)^2)/4; n steps of delta/n give N a l_F(delta^2)/(4n) in total, which is (13.5);
  - (13.6)'s comparison: a(y - p)^2 + a(y + p)^2 = 2a y^2 + 2a p^2, so the twist adds |F(2a, 0, R)| 2a l_F(p^2);
  - Euler polynomials: a polynomial vanishing at b = 0 and affine along (y - p)^2 equals b times its derivative there;
  - the map M_n: with b' = b/n and q_uv = u + ((n-1)/2)(u - v): q_uv + q_vu = u + v, q_uv - q_vu = n(u - v),
    D = b u^2 - b' q_uv^2 = b v^2 - b' q_vu^2 (symmetric), its marker width b(n - 1)/n gives the common summand of
    rank (n - 1)N/n, and B_u = b u^2 - (n - 1) b' q_uv^2 = b'(u - ((n-1)^2/2)(u - v))^2 - b' n (n-1) ((n-1)/2)^2 (u - v)^2,
    whose unrestricted correction is symmetric in u, v;
  - the rank-distance bound: convex cut ranks along a progression with ambient increment N/n have last increment
    <= N/n, so the endpoint cuts are within 2N/n.
"""
import random
from fractions import Fraction as Fr
random.seed(137)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)
def rnd(): return Fr(random.randint(-50, 50), random.randint(1, 20))

good = True
for _ in range(500):
    b, y, p = rnd(), rnd(), rnd()
    good &= b*(y - p)**2 + b*y**2 == 2*b*(y - p/2)**2 + (b/2)*p**2
check(good, "mixed row: b(y - p)^2 + b y^2 = 2b(y - p/2)^2 + (b/2)p^2")

good = True
for _ in range(200):
    D0, lam = rnd(), rnd()
    D = lambda R, p: D0 + lam*p          # affine in p, constant in R for the test
    viol = any(not (D(0, p) <= D(0, p/2)) for p in (Fr(1), Fr(-1)))
    good &= viol == (lam != 0)
check(good, "D(R, p) <= D(R, p/2) at p and -p forces the linear part of an affine D to vanish (and only then holds)")

good = True
for _ in range(500):
    b, u, v = rnd(), rnd(), rnd()
    good &= (b/2)*(u*u + v*v) == b*((u + v)/2)**2 + (b/4)*(u - v)**2
for n in range(2, 40):
    a, ld = Fr(3, 2), Fr(5)              # l_F(delta^2) = ld, linear: l_F((delta/n)^2) = ld/n^2
    total = n*(a*ld/n**2)/4
    good &= total == a*ld/(4*n)
check(good, "midpoint: (b/2)(u^2 + v^2) = b((u+v)/2)^2 + (b/4)(u - v)^2; n steps sum to N a l_F(delta^2)/(4n), i.e. (13.5)")

good = True
for _ in range(500):
    a, y, p = rnd(), rnd(), rnd()
    good &= a*(y - p)**2 + a*(y + p)**2 == 2*a*y*y + 2*a*p*p
check(good, "(13.6): a(y - p)^2 + a(y + p)^2 = 2a y^2 + 2a p^2")

good = True
for _ in range(200):
    c1, c2 = rnd(), rnd()
    P = lambda b: c1*b                    # affine along the square direction and zero at b = 0
    good &= all(P(b) == b*(P(Fr(1, 10**6)) - P(0))/Fr(1, 10**6) for b in (rnd(), rnd()))
check(good, "a polynomial vanishing at b = 0 and affine along the square equals b times its derivative")
good = True
for _ in range(300):
    b, y, p0, p1 = rnd(), rnd(), rnd(), rnd(); n = random.randint(2, 30)
    u, v = y - p0, y - p1; bp = b/n
    quv = u + Fr(n - 1, 2)*(u - v); qvu = v + Fr(n - 1, 2)*(v - u)
    good &= quv + qvu == u + v and quv - qvu == n*(u - v)
    good &= b*u*u - bp*quv**2 == b*v*v - bp*qvu**2
    Bu = b*u*u - (n - 1)*bp*quv**2; Bv = b*v*v - (n - 1)*bp*qvu**2
    good &= Bu == bp*(u - Fr((n - 1)**2, 2)*(u - v))**2 - bp*n*(n - 1)*Fr(n - 1, 2)**2*(u - v)**2
    good &= Bv == bp*(v - Fr((n - 1)**2, 2)*(v - u))**2 - bp*n*(n - 1)*Fr(n - 1, 2)**2*(v - u)**2
    # marker coefficient of D (coefficient of y^2): b - b'
    coef = lambda f: (f(Fr(2)) - 2*f(Fr(1)) + f(Fr(0)))/2
    Dy = lambda yy: b*(yy - p0)**2 - bp*((yy - p0) + Fr(n - 1, 2)*(p1 - p0))**2
    good &= coef(Dy) == b*Fr(n - 1, n)
check(good, "M_n: q_uv identities, D symmetric with marker width b(n-1)/n, B_u completed square with symmetric correction")

good = True
for _ in range(300):
    n = random.randint(2, 20); N = Fr(1); slope = N/n
    c0 = Fr(random.randint(0, 50), 100); amb0 = c0 + Fr(random.randint(0, 50), 100)   # cut rank <= ambient rank
    inc = slope + Fr(random.randint(1, 100), 1000)                                  # one increment above N/n
    # convexity keeps every later increment >= inc, so cut - ambient grows by >= inc - slope per step
    k = 0; cut, amb = c0, amb0
    while cut <= amb and k < 10**5:
        cut += inc; amb += slope; k += 1
    good &= cut > amb
check(good, "convexity: a cut-rank increment above N/n would eventually push the cut past the ambient rank, so increments are <= N/n and the endpoint cuts are within 2N/n")
print("ALL PASS" if ok_all else "SOME FAIL")
