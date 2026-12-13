"""Round 9 checks for Vojta section 12 (Twisted Witt sections and heights).

Exact symbolic checks with multivariate polynomials over Z and mod p.
Witt addition and multiplication polynomials are built from the ghost
components over Z, then reduced mod p and composed mod p.
Run: python3 -I vojta_transfer_check.py
"""
import itertools, random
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

def wt(k, slotof, p): return sum(e*p**slotof[i] for i, e in enumerate(k) if slotof[i] is not None)
def en(k, slotof, p): return sum(e*slotof[i]*p**slotof[i] for i, e in enumerate(k) if slotof[i] is not None)

for p, s in [(2, 3), (3, 3), (2, 4)]:
    W = witt_polys(p, s)
    nv = 2*s; slot2 = list(range(s)) + list(range(s))
    WVo = WV(p, s, nv, W)
    # (a) homogeneity and energy of S_j, P_j
    ok_h = ok_bh = ok_e = True
    for j in range(s):
        for k in WVo.Sp['add'][j]:
            ok_h &= wt(k, slot2, p) == p**j; ok_e &= en(k, slot2, p) <= j*p**j
        for k in WVo.Sp['mul'][j]:
            kx = k[:s] + (0,)*s; ky = (0,)*s + k[s:]
            ok_bh &= wt(kx, slot2, p) == p**j and wt(ky, slot2, p) == p**j
            ok_e &= en(k, slot2, p) <= j*p**j
        ok_h &= all(all(e == 0 for e in k[j+1:s]) and all(e == 0 for e in k[s+j+1:]) for k in WVo.Sp['add'][j])
    rep(f"p={p} s={s}: slot j of sum homogeneous of weight p^j using slots <= j", ok_h)
    rep(f"p={p} s={s}: slot j of product bihomogeneous of weight p^j", ok_bh)
    rep(f"p={p} s={s}: slot j of sum and product has energy <= j p^j", ok_e)
    # (b) pure slots identity V^i[a] V^j[b] = V^{i+j}[a^{p^j} b^{p^i}]
    nv2 = 2
    WV2 = WV(p, s, nv2, W)
    a, b = pvar(0, 2), pvar(1, 2)
    ok = True
    for i in range(s):
        for j in range(s):
            u = [a if t == i else {} for t in range(s)]
            v = [b if t == j else {} for t in range(s)]
            prod = WV2.mul(u, v)
            want = [{} for _ in range(s)]
            if i+j < s: want[i+j] = {(p**j, p**i): 1}
            ok &= prod == want
    rep(f"p={p} s={s}: V^i[a]V^j[b] = V^(i+j)[a^(p^j) b^(p^i)], and 0 when i+j >= s", ok)
    # x = sum V^i[x_i]
    xs = [pvar(i, s) for i in range(s)]
    WV3 = WV(p, s, s, W)
    acc = [{} for _ in range(s)]
    for i in range(s):
        acc = WV3.add(acc, [xs[i] if t == i else {} for t in range(s)])
    rep(f"p={p} s={s}: x = sum_i V^i[x_i] under Witt addition", acc == xs)

# (c) the example formula for (z+Delta)_1, all p <= 7, and the index of x_1
from math import comb
ok = True
for p in [2, 3, 5, 7]:
    W = witt_polys(p, 2)
    S1 = {k: v % p for k, v in W['add'][1].items() if v % p}
    want = {(0, 1, 0, 0): 1, (0, 0, 0, 1): 1}
    for i in range(1, p):
        c = (-(comb(p, i)//p)) % p
        if c: want[(p-i, 0, i, 0)] = c
    ok &= S1 == want
rep("(z+D)_1 = z_1 + D_1 - sum binom(p,i)/p z_0^(p-i) D_0^i (p=2,3,5,7)", ok)
ok = True
for p in [2, 3, 5, 7]:
    W = witt_polys(p, 2)
    S1 = {k: v % p for k, v in W['add'][1].items() if v % p}
    for z0 in range(p):
        # substitute z_1=0, z_0=z0; index = least weight in D
        terms = defaultdict(int)
        for k, v in S1.items():
            if k[1]: continue
            terms[(k[2], k[3])] = (terms[(k[2], k[3])] + v*pow(z0, k[0], p)) % p
        idx = min(d0 + p*d1 for (d0, d1), v in terms.items() if v)
        ok &= idx == (1 if z0 else p)
rep("index of x_1 at a lift with z_1=0 is 1 over z_0 != 0 and p over z_0 = 0", ok)

# (d) Witt difference: slot j of A(z+D)-A(z) has D-weight >= p^j; ordinary difference fails
random.seed(12)
for p, s in [(2, 3), (3, 3)]:
    W = witt_polys(p, s)
    nv = 3*s  # z slots, D slots, c slots (constant coefficient vector)
    WVd = WV(p, s, nv, W)
    Z = [pvar(i, nv) for i in range(s)]; D = [pvar(s+i, nv) for i in range(s)]; C = [pvar(2*s+i, nv) for i in range(s)]
    slotD = [None]*s + list(range(s)) + [None]*s
    def A1(x): return WVd.add(WVd.mul(x, x), WVd.mul(C, x))        # x^2 + c x
    def A2(x): return WVd.add(WVd.mul(WVd.mul(x, x), x), C)        # x^3 + c
    ok = True; ok_ctrl = False
    for A in (A1, A2):
        zd = WVd.add(Z, D)
        diff = WVd.add(A(zd), WVd.neg(A(Z)))
        for j in range(s):
            ok &= all(wt(k, slotD, p) >= p**j for k in diff[j])
        Az, Azd = A(Z), A(zd)
        for j in range(1, s):
            od = padd(Azd[j], pneg(Az[j], p), p)
            if any(wt(k, slotD, p) < p**j for k in od): ok_ctrl = True
    rep(f"p={p} s={s}: Witt difference slot j has increment weight >= p^j (x^2+cx, x^3+c)", ok)
    rep(f"p={p} s={s}: control: ordinary slot differences do have lower weight", ok_ctrl)

# (e) symbol formula: y_j = (dy/dx)^(p^j) x_j + Q_j(lower slots), energy <= j p^j
for p, s in [(2, 3), (3, 3), (5, 2)]:
    W = witt_polys(p, s)
    nv = 2*s
    WVs = WV(p, s, nv, W)
    X = [pvar(i, nv) for i in range(s)]; Yv = [pvar(s+i, nv) for i in range(s)]
    slot2 = list(range(s)) + list(range(s))
    one = WVs.const([1] + [0]*(s-1)); two = WVs.const([2 % p] + [0]*(s-1)) if p != 2 else WVs.add(one, one)
    # f(x,y) = x^2 y + x + 2 y^3  (integer coefficients as Teichmuller-free integer images)
    def f(x, y):
        t = WVs.mul(WVs.mul(x, x), y)
        t = WVs.add(t, x)
        t = WVs.add(t, WVs.mul(two, WVs.mul(WVs.mul(y, y), y)))
        return t
    F = f(X, Yv)
    fx = padd(pmul(pconst(2, nv), pmul(X[0], Yv[0]), p), pconst(1, nv), p)
    fy = padd(pmul(X[0], X[0], p), pmul(pconst(6, nv), pmul(Yv[0], Yv[0]), p), p)
    ok = ok_e = True
    for j in range(1, s):
        lin = {}; rest = {}
        for k, v in F[j].items():
            if k[j] or k[s+j]: lin[k] = v
            else: rest[k] = v
            ok &= all(e == 0 for e in k[j+1:s]) and all(e == 0 for e in k[s+j+1:])
            ok_e &= en(k, slot2, p) <= j*p**j
        want = padd(pmul(ppow(fx, p**j, nv, p), X[j], p), pmul(ppow(fy, p**j, nv, p), Yv[j], p), p)
        ok &= lin == want
    rep(f"p={p} s={s}: y_j = sum (dy/dx_a)^(p^j) x_(a,j) + Q_j(lower slots), f = x^2y + x + 2y^3", ok)
    rep(f"p={p} s={s}: every slot of f has energy <= j p^j", ok_e)

# (f) energy preserved and weighted degree multiplied by d under substitution
for p, s in [(2, 3), (3, 3)]:
    W = witt_polys(p, s)
    nv = 2*s
    WVf = WV(p, s, nv, W)
    X = [pvar(i, nv) for i in range(s)]; C = [pvar(s+i, nv) for i in range(s)]
    slotX = list(range(s)) + [None]*s
    Ax = WVf.add(WVf.mul(WVf.mul(X, X), C), X)   # ordinary degree d = 2
    d = 2
    ok = True
    # every monomial g in slots y_0..y_{s-1} with small energy/weight
    for e in itertools.product(range(3), repeat=s):
        if sum(e) == 0: continue
        B = sum(e[j]*j*p**j for j in range(s)); Dw = sum(e[j]*p**j for j in range(s))
        g = pconst(1, nv)
        for j in range(s): g = pmul(g, ppow(Ax[j], e[j], nv, p), p)
        ok &= all(en(k, slotX, p) <= B and wt(k, slotX, p) <= d*Dw for k in g)
    rep(f"p={p} s={s}: substituting x^2 c + x keeps energy and multiplies weighted degree by <= 2", ok)

print("ALL PASS" if not FAIL else f"{len(FAIL)} FAIL: {FAIL}")
