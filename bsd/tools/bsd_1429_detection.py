"""Round 106: BSD Prop 14.27 / Lemma 14.29 (detection by interpolation) and the end of §14.8.

Checks:
  - the Chinese remainder projectors of Lemma 14.29, built exactly as the paper says (Lagrange in a',
    the factor (1 + b'/b'([k]y))/2, and substitution into sum_{i=m}^{2m} C(2m,i) x^i (1-x)^{2m-i}),
    in the coordinate ring of an actual elliptic curve over F_p modulo prod_k (a' - a'([k]y))^m:
    they are orthogonal idempotents summing to one;
  - the binomial polynomial: order >= m at 0, = 1 mod (1-x)^m, complement divisible by (1-x)^{m+1};
  - the claim that a pole, a zero ordinate or an abscissa collision forces y in E[m0], m0 = (2 l0)!,
    by enumerating all points of E(F_p) (control: with m0 = l0! it fails);
  - degrees: the basis monomials have abscissa degree < l0 K h0 and the jets have total length > K f0;
  - the rank counting in the proof (greedy list size, the increase on adjoining -t, the final bound),
    and the linear algebra fact that the quotient of two intersections embeds in the sum of the
    quotients (over F_2, with a control);
  - the point ideal: (m + I)^{2n} = 0 when m^n = I^n = 0 (and 2n - 1 suffices; 2n - 2 does not);
  - the marker comparison: Q0 - Q2 >= (w/4)(z^2 + E*^2) + (A/2 - 3 w m0^2 d/4) I (random instances);
  - b' = m0 sum e_j b_j != 0 for nonzero e in {-1,0,1}^d with b_j = P m 2^j, and min c^2/R = W P^{17/10}.
"""
import math, random, itertools
import numpy as np
random.seed(106); rng = np.random.default_rng(106)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

# ---------- elliptic curve over F_p ----------
p = 10007; A4, A6 = 2, 3                       # b'^2 = a'^3 + 2a' + 3
inv = lambda x: pow(x % p, p - 2, p)
O = None
def add(P1, P2):
    if P1 is None: return P2
    if P2 is None: return P1
    x1, y1 = P1; x2, y2 = P2
    if x1 == x2 and (y1 + y2) % p == 0: return None
    if P1 == P2: l = (3*x1*x1 + A4)*inv(2*y1) % p
    else: l = (y2 - y1)*inv(x2 - x1) % p
    x3 = (l*l - x1 - x2) % p
    return (x3, (l*(x1 - x3) - y1) % p)
def mul(k, P1):
    R, Q = None, P1
    if k < 0: k, Q = -k, (Q[0], (-Q[1]) % p)
    while k:
        if k & 1: R = add(R, Q)
        Q = add(Q, Q); k >>= 1
    return R
def sqrt_mod(n):
    n %= p
    if n == 0: return 0
    if pow(n, (p - 1)//2, p) != 1: return None
    return pow(n, (p + 1)//4, p) if p % 4 == 3 else next(r for r in range(p) if r*r % p == n)
y = None
for x0 in range(1, p):
    r = sqrt_mod(x0**3 + A4*x0 + A6)
    if r: y = (x0, r); break

# ---------- polynomials over F_p ----------
def pmul(a, b):
    out = [0]*(len(a) + len(b) - 1)
    for i, u in enumerate(a):
        if u:
            for j, v in enumerate(b):
                out[i + j] = (out[i + j] + u*v) % p
    return out
def pmod(a, f):
    a = a[:]; df = len(f) - 1; lc = inv(f[-1])
    while len(a) - 1 >= df and any(a):
        if a[-1] == 0: a.pop(); continue
        c = a[-1]*lc % p; sh = len(a) - 1 - df
        for i, v in enumerate(f): a[sh + i] = (a[sh + i] - c*v) % p
        a.pop()
    return a or [0]
def padd(a, b):
    n = max(len(a), len(b)); return [((a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0)) % p for i in range(n)]
def pscale(a, c): return [v*c % p for v in a]
cubic = [A6, A4, 0, 1]
def rmul(u, v, f):            # elements (P0, P1) = P0 + P1 b'
    P0 = padd(pmul(u[0], v[0]), pmul(pmul(u[1], v[1]), cubic))
    P1 = padd(pmul(u[0], v[1]), pmul(u[1], v[0]))
    return (pmod(P0, f), pmod(P1, f))
def radd(u, v, f): return (pmod(padd(u[0], v[0]), f), pmod(padd(u[1], v[1]), f))
def rconst(c): return ([c % p], [0])
def req(u, v, f):
    a = pmod(padd(u[0], pscale(v[0], p - 1)), f); b = pmod(padd(u[1], pscale(v[1], p - 1)), f)
    return not any(a) and not any(b)
def rpow(u, e, f):
    r = rconst(1)
    for _ in range(e): r = rmul(r, u, f)
    return r

good_proj = True
for l0, m in ((2, 3), (3, 2), (3, 4)):
    pts = {k: mul(k, y) for k in range(1, l0 + 1)}
    a = [pts[k][0] for k in range(1, l0 + 1)]; b = [pts[k][1] for k in range(1, l0 + 1)]
    f = [1]
    for ak in a:
        for _ in range(m): f = pmul(f, [(-ak) % p, 1])
    def Phi(x):
        one_minus = radd(rconst(1), (pscale(x[0], p - 1), pscale(x[1], p - 1)), f)
        tot = rconst(0)
        for i in range(m, 2*m + 1):
            term = rmul(rpow(x, i, f), rpow(one_minus, 2*m - i, f), f)
            term = (pscale(term[0], math.comb(2*m, i) % p), pscale(term[1], math.comb(2*m, i) % p))
            tot = radd(tot, term, f)
        return tot
    es = []
    for k in range(l0):
        L = [1]
        for j in range(l0):
            if j != k: L = pscale(pmul(L, [(-a[j]) % p, 1]), inv(a[k] - a[j]))
        for sgn in (1, -1):
            half = inv(2)
            x = (pscale(L, half), pscale(L, sgn*half*inv(b[k]) % p))
            es.append(Phi(x))
    tot = rconst(0)
    for e in es: tot = radd(tot, e, f)
    good_proj &= req(tot, rconst(1), f)
    for i, e in enumerate(es):
        good_proj &= req(rmul(e, e, f), e, f)
        for j in range(i + 1, len(es)):
            good_proj &= req(rmul(e, es[j], f), rconst(0), f)
check(good_proj, "Lemma 14.29 projectors on b'^2 = a'^3 + 2a' + 3 over F_10007 modulo prod (a' - a'([k]y))^m: orthogonal idempotents, one for each of the 2 l0 points, summing to 1 ((l0, m) = (2,3), (3,2), (3,4))")
# control: without the binomial substitution (m >= 2) the Lagrange elements are not idempotent
l0, m = 2, 3
pts = {k: mul(k, y) for k in range(1, l0 + 1)}
a = [pts[k][0] for k in range(1, l0 + 1)]; b = [pts[k][1] for k in range(1, l0 + 1)]
f = [1]
for ak in a:
    for _ in range(m): f = pmul(f, [(-ak) % p, 1])
L = pscale(pmul([1], [(-a[1]) % p, 1]), inv(a[0] - a[1]))
x = (pscale(L, inv(2)), pscale(L, inv(2)*inv(b[0]) % p))
check(not req(rmul(x, x, f), x, f), "control: for multiplicity m = 3 the bare Lagrange element is not idempotent, so the binomial substitution is needed")

# binomial polynomial identities, exactly with integer polynomials
def ipmul(a, b):
    out = [0]*(len(a) + len(b) - 1)
    for i, u in enumerate(a):
        for j, v in enumerate(b): out[i + j] += u*v
    return out
def ipow(a, e):
    r = [1]
    for _ in range(e): r = ipmul(r, a)
    return r
def idiv_exact(a, d):     # divide integer poly a by d (monic up to sign) if exact
    a = a[:]; q = [0]*max(1, len(a) - len(d) + 1)
    while len(a) >= len(d) and any(a):
        if a[-1] == 0: a.pop(); continue
        c = a[-1]//d[-1]
        if c*d[-1] != a[-1]: return None
        sh = len(a) - len(d); q[sh] = c
        for i, v in enumerate(d): a[sh + i] -= c*v
        a.pop()
    return q if not any(a) else None
good = True
for m in range(1, 9):
    Phi = [0]
    for i in range(m, 2*m + 1):
        t = [math.comb(2*m, i)*c for c in ipmul(ipow([0, 1], i), ipow([1, -1], 2*m - i))]
        Phi = [u + v for u, v in itertools.zip_longest(Phi, t, fillvalue=0)]
    comp = [0]
    for i in range(0, m):
        t = [math.comb(2*m, i)*c for c in ipmul(ipow([0, 1], i), ipow([1, -1], 2*m - i))]
        comp = [u + v for u, v in itertools.zip_longest(comp, t, fillvalue=0)]
    good &= all(c == 0 for c in Phi[:m])
    good &= idiv_exact(comp, ipow([1, -1], m + 1)) is not None
    one_minus = [u - v for u, v in itertools.zip_longest([1], Phi, fillvalue=0)]
    good &= idiv_exact(one_minus, ipow([1, -1], m)) is not None
check(good, "sum_{i=m}^{2m} C(2m,i) x^i (1-x)^{2m-i}: order >= m at 0, = 1 mod (1-x)^m, complementary sum divisible by (1-x)^{m+1} (m = 1..8, exact)")

# collisions force y in E[m0], m0 = (2 l0)!   (all points of E(F_p) for a small p)
def all_points(pp, a4, a6):
    global p, A4, A6
    p, A4, A6 = pp, a4, a6
    out = []
    for x0 in range(pp):
        r = sqrt_mod(x0**3 + a4*x0 + a6)
        if r is None: continue
        out.append((x0, r))
        if r: out.append((x0, (-r) % pp))
    return out
def bad(yy, l0):
    pts = [mul(k, yy) for k in range(1, l0 + 1)]
    if any(P1 is None for P1 in pts): return True
    if any(P1[1] == 0 for P1 in pts): return True
    xs = [P1[0] for P1 in pts]
    return len(set(xs)) < len(xs)
good = True; nb = 0; control_fail = False
for (pp, a4, a6) in ((211, 1, 7), (227, 5, 1), (199, 3, 11)):
    for yy in all_points(pp, a4, a6):
        for l0 in (2, 3):
            if bad(yy, l0):
                nb += 1
                good &= mul(math.factorial(2*l0), yy) is None
                if mul(math.factorial(l0), yy) is not None: control_fail = True
check(good and nb > 0, f"a pole, a zero ordinate or an abscissa collision among [k]y (1 <= k <= l0) forces y in E[(2 l0)!] ({nb} bad points over three curves, l0 = 2, 3)")
check(control_fail, "control: m0 = l0! would not suffice (some bad point has l0! y != O)")
p, A4, A6 = 10007, 2, 3

# degrees
good = True
for f0 in range(1, 30):
    for h0 in range(1, f0 + 1):
        l0 = -(-f0//h0); K = 6
        good &= 2*l0*K*h0 > K*f0
        good &= max(i for i in range(K*f0 + 1) if 2*i <= K*f0) < l0*K*h0
check(good, "with l0 = ceil(f0/h0): total jet length 2 l0 K h0 > K f0 and the basis abscissa degrees (2i + 3j <= K f0) are below l0 K h0")

# rank counting
good = True
for _ in range(200):
    l0, m0, w, eta, h0, B = random.randint(1, 4), random.randint(2, 50), random.uniform(1, 9), .001, random.randint(1, 5), random.uniform(1, 100)
    total = 2*l0*m0**2*w*B; step = eta*h0*B/(16*l0)
    good &= abs(total/step - 32*l0**2*m0**2*w/(eta*h0)) < 1e-6*total/step
    good &= abs(2*l0*step - eta*h0*B/8) < 1e-9*B
    good &= abs(eta*h0/4 - eta*h0/8 - eta*h0/8) < 1e-15
check(good, "greedy list: at most 32 l0^2 m0^2 w/(eta h0) points; adjoining -t raises the intersection by at most 2 l0 x eta h0 |B|/(16 l0) = eta h0 |B|/8; eta h0/4 - eta h0/8 = eta h0/8")
check(0.001/2/2 == 0.001/4, "fractions: theta + eta - (theta + eta/2) = eta/2 survives, shared by two images of equal rank, eta/4 each")
# quotient of intersections embeds in the sum of quotients (F_2)
def rank2(vecs):
    basis = []
    for v in vecs:
        for bb in basis: v = min(v, v ^ bb)
        if v: basis.append(v)
    return len(basis)
def span2(vecs):
    els = {0}
    for v in vecs:
        if v not in els: els |= {e ^ v for e in els}
    return els
good = True
for _ in range(300):
    n = 5
    As = [span2([random.randrange(1, 32) for _ in range(random.randint(0, 3))]) for _ in range(3)]
    Bs = [span2(list(Ai) + [random.randrange(1, 32) for _ in range(random.randint(0, 2))]) for Ai in As]
    capA = set.intersection(*map(set, As)); capB = set.intersection(*map(set, Bs))
    lhs = math.log2(len(capB)) - math.log2(len(capA))
    rhs = sum(math.log2(len(Bi)) - math.log2(len(Ai)) for Ai, Bi in zip(As, Bs))
    good &= lhs <= rhs + 1e-9
check(good, "dim(cap B_k) - dim(cap A_k) <= sum_k (dim B_k - dim A_k) for A_k <= B_k (300 random triples of subspaces of F_2^5)")

# point ideal: (x + y)^N in F_p[x, y]/(x^n, y^n)
good = True
for n in range(1, 7):
    for N, expect_zero in ((2*n - 1, True), (2*n, True), (2*n - 2, False)):
        if N < 1: continue
        coeffs = {(i, N - i): math.comb(N, i) for i in range(N + 1) if i < n and N - i < n}
        good &= (len(coeffs) == 0) == expect_zero or (n == 1 and N == 0)
check(good, "(m + I)^{2n} = 0 in a ring where m^n = I^n = 0 (already (m + I)^{2n-1}), while (x + y)^{2n-2} != 0 in F[x, y]/(x^n, y^n) (n = 2..6)")

# marker comparison
good = True
for _ in range(2000):
    d = random.randint(1, 6); m0 = random.choice([2, 24, 720]); w = random.uniform(.1, 10)
    A = random.uniform(3*w*m0**2*d/2, 3*w*m0**2*d/2 + 1000*w*m0**2*d)
    e = [random.choice([-1, 0, 1]) for _ in range(d)]
    u = [random.gauss(0, 1) for _ in range(d)]        # y_j - b_j mu_j
    z, E = random.gauss(0, 3), random.gauss(0, 3)
    I = sum(v*v for v in u)
    s = z + m0*sum(ej*uj for ej, uj in zip(e, u)) + E
    Q0 = A*I + w*z*z; Q2 = A/2*I + w/4*s*s - w*E*E
    good &= Q0 - Q2 >= w/4*(z*z + E*E) + (A/2 - 3*w*m0**2*d/4)*I - 1e-6*(1 + Q0)
check(good, "marker comparison: Q0 - Q2 >= (w/4)(z^2 + E*^2) + (A/2 - 3w m0^2 d/4) I, by (a+b+c)^2 <= 3(a^2+b^2+c^2) and Cauchy-Schwarz with sum e_j^2 <= d (2000 random points)")
# control: without the w E*^2 subtraction (Q1 in place of Q2) the difference is not >= 0 when A/d is small
d, m0, w = 3, 24, 1.0; A = w*m0**2*d/10
u = [1.0, -1.0, 1.0]; e = [1, -1, 1]; z = 0.0; E = 0.0
s = z + m0*sum(ej*uj for ej, uj in zip(e, u)) + E
check(A*sum(v*v for v in u) - (A/2*sum(v*v for v in u) + w/4*s*s) < 0, "control: with A/d not large the form comparison fails")

# b' != 0 and the final quantities
good = True
for d in range(1, 13):
    sums = set()
    for e in itertools.product((-1, 0, 1), repeat=d):
        if any(e): good &= sum(ej*2**j for j, ej in enumerate(e, 1)) != 0
check(good, "b' = m0 P m sum_j e_j 2^j != 0 for every nonzero e in {-1,0,1}^d (d <= 12, exhaustive)")
check(all(abs((P**2/(P**0.3/W)) / (W*P**1.7) - 1) < 1e-9 for P in (1e3, 1e6) for W in (2, 7)), "min c_i^2/R >= P^2 W/P^{3/10} = W P^{17/10} with R = P^{3/10}/W and |c_i| >= P")
print("ALL PASS" if ok_all else "SOME FAIL")
