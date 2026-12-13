"""Round 9 checks for Vojta Appendix B (Agreement of ambient Witt jets).

1. Lemma lem:lift: the twist lost along the tensor product of Koszul
   complexes, sum p^j(u_j - v_j) + c sum_{v_j>0} p^j <= (1+c) sum j p^j u_j.
2. (eq:denominator): (Q - [q])^s = 0 for a generic Witt vector Q with base q,
   hence Q | [q]^s; and [q]^s scales slot j by q^(s p^j) (exact, mod p).
3. Prop prop:witness bookkeeping with exact rationals: bidegrees of the
   initial lift, the P_ij, the cleared P'_ij and the f_ij; the common
   restriction exponent; the surviving divisor exponent (l + 3 rho) D;
   the choice l - 1 >= J + (1+c) M makes Lemma lem:lift applicable.
Run: python3 -I vojta_ambient_check.py
"""
import itertools, random, math
from fractions import Fraction
from collections import defaultdict

FAIL = []
def rep(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: FAIL.append(name)

# polynomials: dict exponent-tuple -> int, NV variables
def padd(a, b, m=None):
    r = defaultdict(int)
    for k, v in a.items(): r[k] += v
    for k, v in b.items(): r[k] += v
    return {k: (v % m if m else v) for k, v in r.items() if (v % m if m else v)}
def pneg(a, m=None): return {k: (-v % m if m else -v) for k, v in a.items()}
def pmul(a, b, m=None):
    r = defaultdict(int)
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            r[tuple(x+y for x, y in zip(k1, k2))] += v1*v2
    return {k: (v % m if m else v) for k, v in r.items() if (v % m if m else v)}
def ppow(a, e, nv, m=None):
    r = {(0,)*nv: 1}
    for _ in range(e): r = pmul(r, a, m)
    return r
def pconst(c, nv): return {(0,)*nv: c} if c else {}
def pvar(i, nv): return {tuple(1 if j == i else 0 for j in range(nv)): 1}
def pdivint(a, d):
    assert all(v % d == 0 for v in a.values()); return {k: v//d for k, v in a.items()}
def psubst(poly, vals, nv, m):
    """substitute polynomial vals[i] for variable i (mod m)."""
    r = {}
    cache = {}
    for k, v in poly.items():
        t = pconst(v, nv)
        for i, e in enumerate(k):
            if e:
                if (i, e) not in cache: cache[(i, e)] = ppow(vals[i], e, nv, m)
                t = pmul(t, cache[(i, e)], m)
        r = padd(r, t, m)
    return r

def witt_polys(p, s):
    """S_j, P_j over Z in 2s variables x_0..x_{s-1}, y_0..y_{s-1}."""
    nv = 2*s
    X = [pvar(i, nv) for i in range(s)]; Y = [pvar(s+i, nv) for i in range(s)]
    def ghost(v, n):
        g = {}
        for k in range(n+1): g = padd(g, pmul(pconst(p**k, nv), ppow(v[k], p**(n-k), nv)))
        return g
    out = {}
    for op in ('add', 'mul'):
        res = []
        for n in range(s):
            gx, gy = ghost(X, n), ghost(Y, n)
            w = padd(gx, gy) if op == 'add' else pmul(gx, gy)
            for k in range(n): w = padd(w, pneg(pmul(pconst(p**k, nv), ppow(res[k], p**(n-k), nv))))
            res.append(pdivint(w, p**n))
        out[op] = res
    return out

# Witt vectors of polynomials mod p: list of s polys in nv vars
class WV:
    def __init__(self, p, s, nv, W):
        self.p, self.s, self.nv, self.W = p, s, nv, W
        self.Sp = {op: [{k: v % p for k, v in P.items() if v % p} for P in W[op]] for op in W}
    def op(self, op, a, b):
        vals = list(a) + list(b)
        # pad: vals are polys in self.nv vars; S_j are in 2s vars
        return [psubst(self.Sp[op][j], vals, self.nv, self.p) for j in range(self.s)]
    def add(self, a, b): return self.op('add', a, b)
    def mul(self, a, b): return self.op('mul', a, b)
    def neg(self, a):
        p, s = self.p, self.s
        if p == 2:  # -1 = (1,1,1,...) in W(F_2)
            m1 = [pconst(1, self.nv) for _ in range(s)]
            return self.mul(m1, a)
        return [pneg(x, p) for x in a]  # odd p: -x slotwise
    def const(self, c): return [pconst(ci % self.p, self.nv) for ci in c]

# ---------- 1 ----------
ok = True; n = 0
for p in [2, 3, 5, 7, 101]:
    for m in range(1, 5):
        for c in range(0, 6):
            for u in itertools.product(range(4), repeat=m):
                for v in itertools.product(*[range(x+1) for x in u]):
                    lhs = sum(p**(j+1)*(u[j]-v[j]) for j in range(m)) + c*sum(p**(j+1) for j in range(m) if v[j] > 0)
                    rhs = (1+c)*sum((j+1)*p**(j+1)*u[j] for j in range(m))
                    ok &= lhs <= rhs; n += 1
rep(f"lem:lift twist loss <= (1+c) * energy ({n} cases)", ok)

# ---------- 2 ----------
ok = ok2 = True
for p, s in [(2, 2), (2, 3), (3, 2), (3, 3), (5, 2)]:
    Wp = witt_polys(p, s)
    nv = s
    WVq = WV(p, s, nv, Wp)
    Qv = [pvar(i, nv) for i in range(s)]
    teich = [Qv[0]] + [{} for _ in range(s-1)]
    Dv = WVq.add(Qv, WVq.neg(teich))
    ok &= Dv[0] == {}
    pw = WVq.const([1] + [0]*(s-1))
    for _ in range(s): pw = WVq.mul(pw, Dv)
    ok &= all(x == {} for x in pw)
    # [q]^s scales slot j by q^(s p^j)
    X = [pvar(i, nv) for i in range(s)]
    qs = WVq.const([1] + [0]*(s-1))
    for _ in range(s): qs = WVq.mul(qs, teich)
    prod = WVq.mul(qs, X)
    want = [pmul(ppow(Qv[0], s*p**j, nv, p), X[j], p) for j in range(s)]
    ok2 &= prod == want
rep("(Q - [q])^s = 0 for generic Q with base q (p, s) in {(2,2),(2,3),(3,2),(3,3),(5,2)}", ok)
rep("[q]^s x has slot j equal to q^(s p^j) x_j", ok2)

# ---------- 3 ----------
random.seed(17)
ok = True
for _ in range(5000):
    a, b = random.randint(2, 9), random.randint(2, 9)
    J, c, M = random.randint(0, 20), random.randint(0, 5), Fraction(random.randint(1, 40), random.randint(1, 6))
    ell = max(2, math.ceil(J + (1+c)*M) + 1 + random.randint(0, 3))
    ok &= ell - 1 >= J + (1+c)*M
    T0 = random.randint(1, 6); P = random.choice([3, 5, 7])**random.randint(1, 3); D0 = T0*P
    # initial lift: bidegree ((l+1)D0, (l-1)D0), min >= J + (1+c) * (energy <= M D0)
    ok &= min((ell+1)*D0, (ell-1)*D0) >= J + (1+c)*M*D0
    rho = Fraction(1, random.randint(10, 400)); delta = Fraction(random.randint(1, 99), 100)
    sQ = random.randint(2, 4); dYQ, dZQ = random.randint(0, 6), random.randint(0, 6)
    if rho*(6*a + 2*sQ*dYQ) > delta or rho*(6*b + 2*sQ*dZQ) > delta: continue
    T = T0*random.randint(1, 5)*rho.denominator; D = T*P
    mu = ell + 6*rho
    # P_ij = B^{mu D} (Y_i Z_j)^{6 rho D} (U0)^{D/D0}
    degY = (a-1)*mu*D + 6*rho*D + Fraction(D, D0)*(ell+1)*D0
    degZ = (b-1)*mu*D + 6*rho*D + Fraction(D, D0)*(ell-1)*D0
    ok &= degY == (a*mu+1)*D and degZ == (b*mu-1)*D
    # restriction exponent of each base coordinate: B gives mu D, Y_i gives 6 rho D + l D
    ok &= 6*rho*D + ell*D == mu*D
    # P' after clearing by q^{2 s rho D}
    degYp = degY + 2*sQ*rho*D*dYQ; degZp = degZ + 2*sQ*rho*D*dZQ
    ok &= degYp <= (a*ell+1+delta)*D and degZp <= (b*ell-1+delta)*D
    # divisor: lose <= 2 rho D in truncation, <= rho D in the derivative
    ok &= mu*D - 2*rho*D - rho*D == (ell+3*rho)*D
    # index: (D/D0) * ind < (D/D0) rho D0 = rho D
    ok &= Fraction(D, D0)*rho*D0 == rho*D
rep("prop:witness bookkeeping: bidegrees (a mu+1)D, (b mu-1)D; restriction exponent mu D; witness degrees; divisor (l+3 rho)D", ok)

print("ALL PASS" if not FAIL else f"{len(FAIL)} FAIL: {FAIL}")
