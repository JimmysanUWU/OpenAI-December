"""Round 9 checks for Vojta section 14 (A uniform bound for log canonical divisors).

1. lem geo:poles: the degree-nu part of the formal inverse of an integral
   Taylor series with linear part J has denominator dividing d^(2nu-1),
   d = det J (exact rationals, random integral maps in 2 and 3 variables),
   with a control showing d^(2nu-2) does not suffice in general.
2. Teichmuller scaling [a](1,y_1,...,y_m) = (a, a^p y_1, a^(p^2) y_2, ...)
   and the normalised boundary value [w_0]^{-1} w = [v_0]^{-1} v prod (1,y_i)^{a_i}
   (Witt arithmetic mod p from ghost-built polynomials).
3. Exponent bookkeeping: Teichmuller factor u^(nu(m+1)-l) v^nu >= clearing
   exponent, pole per factor ((2j-1)r+delta)p^j <= 2(r+delta) j p^j,
   lambda' = lambda - a c(alpha) >= beta t, w <= c <= (m+1) w.
Run: python3 -I vojta_geobound_check.py
"""
import itertools, random
from fractions import Fraction
from collections import defaultdict

FAIL = []
def rep(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: FAIL.append(name)

# ---------- 1. inverse series denominators ----------
def padd(a, b):
    r = defaultdict(Fraction)
    for k, v in a.items(): r[k] += v
    for k, v in b.items(): r[k] += v
    return {k: v for k, v in r.items() if v}
def pmul(a, b, maxdeg):
    r = defaultdict(Fraction)
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(x+y for x, y in zip(k1, k2))
            if sum(k) <= maxdeg: r[k] += v1*v2
    return {k: v for k, v in r.items() if v}
def deg_part(a, nu): return {k: v for k, v in a.items() if sum(k) == nu}
def det(M):
    n = len(M)
    if n == 1: return M[0][0]
    return sum((-1)**c * M[0][c] * det([r[:c]+r[c+1:] for r in M[1:]]) for c in range(n))
def inv(M):
    n = len(M); d = det(M)
    adj = [[(-1)**(i+j)*det([r[:j]+r[j+1:] for k, r in enumerate(M) if k != i]) for i in range(n)] for j in range(n)]
    return [[Fraction(adj[i][j], d) for j in range(n)] for i in range(n)], d

def inverse_series(n, J, hk, top):
    """h_l(x) = sum_c J[l][c] x_c + hk[l] (degree >= 2 integral polys). Return list g_nu."""
    Ji, d = inv(J)
    var = [{tuple(1 if t == c else 0 for t in range(n)): Fraction(1)} for c in range(n)]
    g = [dict() for _ in range(n)]           # truncated inverse, components
    parts = {}
    for c in range(n):
        g[c] = padd({}, {})
        for l in range(n):
            if Ji[c][l]: g[c] = padd(g[c], {k: Ji[c][l]*v for k, v in var[l].items()})
    parts[1] = [dict(x) for x in g]
    for nu in range(2, top+1):
        # nonlinear part of h evaluated at g, degree nu
        nl = []
        for l in range(n):
            acc = {}
            for mono, coef in hk[l].items():
                t = {(0,)*n: Fraction(coef)}
                for c, e in enumerate(mono):
                    for _ in range(e): t = pmul(t, g[c], nu)
                acc = padd(acc, t)
            nl.append(deg_part(acc, nu))
        new = []
        for c in range(n):
            s = {}
            for l in range(n):
                if Ji[c][l]: s = padd(s, {k: -Ji[c][l]*v for k, v in nl[l].items()})
            new.append(s)
        parts[nu] = new
        g = [padd(g[c], new[c]) for c in range(n)]
    return parts, d

random.seed(14)
ok = True; ctrl = False; cases = 0
for trial in range(40):
    n = random.choice([2, 2, 3])
    while True:
        J = [[random.randint(-3, 3) for _ in range(n)] for _ in range(n)]
        if abs(det(J)) >= 2: break
    hk = []
    for l in range(n):
        h = {}
        for mono in itertools.product(range(3), repeat=n):
            if 2 <= sum(mono) <= 3 and random.random() < 0.5:
                h[mono] = random.randint(-2, 2)
        hk.append({k: v for k, v in h.items() if v})
    top = 5 if n == 2 else 4
    parts, d = inverse_series(n, J, hk, top)
    for nu in range(1, top+1):
        for comp in parts[nu]:
            for v in comp.values():
                cases += 1
                ok &= (v * d**(2*nu-1)).denominator == 1
                if nu >= 2 and (v * d**(2*nu-2)).denominator != 1: ctrl = True
rep(f"inverse series: d^(2nu-1) clears the degree-nu part ({cases} coefficients, nu <= 5)", ok)
rep("control: d^(2nu-2) fails for some coefficient (the bound is attained)", ctrl)

# ---------- 2. Witt: Teichmuller scaling and log normalisation ----------
def ipadd(a, b):
    r = defaultdict(int)
    for k, v in a.items(): r[k] += v
    for k, v in b.items(): r[k] += v
    return {k: v for k, v in r.items() if v}
def ipmul(a, b):
    r = defaultdict(int)
    for k1, v1 in a.items():
        for k2, v2 in b.items(): r[tuple(x+y for x, y in zip(k1, k2))] += v1*v2
    return {k: v for k, v in r.items() if v}
def ippow(a, e, nv):
    r = {(0,)*nv: 1}
    for _ in range(e): r = ipmul(r, a)
    return r
def witt_polys(p, s):
    nv = 2*s
    var = lambda i: {tuple(1 if j == i else 0 for j in range(nv)): 1}
    X = [var(i) for i in range(s)]; Y = [var(s+i) for i in range(s)]
    def ghost(v, n):
        g = {}
        for k in range(n+1): g = ipadd(g, {kk: p**k*vv for kk, vv in ippow(v[k], p**(n-k), nv).items()})
        return g
    out = {}
    for op in ('add', 'mul'):
        res = []
        for n in range(s):
            gx, gy = ghost(X, n), ghost(Y, n)
            w = ipadd(gx, gy) if op == 'add' else ipmul(gx, gy)
            for k in range(n):
                w = ipadd(w, {kk: -p**k*vv for kk, vv in ippow(res[k], p**(n-k), nv).items()})
            assert all(v % p**n == 0 for v in w.values())
            res.append({kk: vv//p**n for kk, vv in w.items()})
        out[op] = res
    return out
def ev(poly, vals, p):
    t = 0
    for k, v in poly.items():
        m = v
        for x, e in zip(vals, k): m = m*pow(x, e, p) % p
        t = (t + m) % p
    return t
class W:
    def __init__(s_, p, s):
        s_.p, s_.s = p, s; s_.P = witt_polys(p, s)
    def add(s_, a, b): return [ev(s_.P['add'][j], a+b, s_.p) for j in range(s_.s)]
    def mul(s_, a, b): return [ev(s_.P['mul'][j], a+b, s_.p) for j in range(s_.s)]
    def teich(s_, c): return [c % s_.p] + [0]*(s_.s-1)
    def pw(s_, a, e):
        r = s_.teich(1)
        for _ in range(e): r = s_.mul(r, a)
        return r

random.seed(15)
ok1 = ok2 = True; nt = 0
for p, s in [(3, 3), (5, 3), (7, 2), (2, 3)]:
    Wr = W(p, s)
    for _ in range(60):
        a = random.randrange(1, p); y = [random.randrange(p) for _ in range(s-1)]
        lhs = Wr.mul(Wr.teich(a), [1] + y)
        ok1 &= lhs == [a] + [pow(a, p**j, p)*y[j-1] % p for j in range(1, s)]
        # normalisation: w = v * prod ([z_i0](1, y_i))^{a_i}
        l = random.choice([1, 2, 3])
        v = [random.randrange(1, p)] + [random.randrange(p) for _ in range(s-1)]
        z0 = [random.randrange(1, p) for _ in range(l)]
        ys = [[1] + [random.randrange(p) for _ in range(s-1)] for _ in range(l)]
        ex = [random.randrange(0, 4) for _ in range(l)]
        w = v
        for i in range(l): w = Wr.mul(w, Wr.pw(Wr.mul(Wr.teich(z0[i]), ys[i]), ex[i]))
        left = Wr.mul(Wr.teich(pow(w[0], -1, p)), w)
        right = Wr.mul(Wr.teich(pow(v[0], -1, p)), v)
        for i in range(l): right = Wr.mul(right, Wr.pw(ys[i], ex[i]))
        ok2 &= left == right and left[0] == 1; nt += 1
rep("[a](1, y_1, ..., y_m) = (a, a^p y_1, a^(p^2) y_2, ...) (p = 2, 3, 5, 7)", ok1)
rep(f"log normalisation [w_0]^-1 w = [v_0]^-1 v prod (1, y_i)^(a_i), base 1 ({nt} random cases)", ok2)

# ---------- 3. exponent bookkeeping ----------
ok = True
for m in range(1, 12):
    for nu in range(1, 15):
        for l in range(0, m+1):
            ok &= nu*(m+1) - l >= (2*nu - 1) + m - l
    for j in range(1, m+1):
        for nu in range(1, j+1):
            ok &= (2*nu - 1) + (j - nu) <= 2*j - 1
        for r, dl in itertools.product(range(4), range(4)):
            ok &= ((2*j-1)*r + dl) <= 2*(r+dl)*j
rep("Teichmuller factor exponent, slot-j clearing exponent and pole-per-factor inequalities", ok)
ok = True
random.seed(16)
for _ in range(20000):
    m = random.randint(1, 8); M = Fraction(random.randint(1, 50), random.randint(1, 7)); a = random.randint(1, 9)
    eps = Fraction(1, 2*M*a*(m+1)) * Fraction(random.randint(1, 99), 100)   # a(m+1)eps < 1/(2M)
    lam = random.randint(1, 10**6); t = M*lam; beta = 1/(2*M)
    # worst alpha with w(alpha) < eps t: c <= (m+1) w
    wmax = eps*t; cmax = (m+1)*wmax
    ok &= lam - a*cmax >= beta*t
    ok &= a*(m+1)*eps < 1/(2*M)
rep("lambda' = lambda - a c(alpha) >= beta t whenever w(alpha) < eps t (20000 random choices)", ok)
ok = True
for m in range(1, 8):
    for alpha in itertools.product(range(3), repeat=m+1):
        p = 3
        w = sum(p**j*alpha[j] for j in range(m+1)); c = sum((m+1-j)*p**j*alpha[j] for j in range(m+1))
        ok &= w <= c <= (m+1)*w
rep("w(alpha) <= c(alpha) <= (m+1) w(alpha)", ok)
print("ALL PASS" if not FAIL else f"{len(FAIL)} FAIL: {FAIL}")
