#!/usr/bin/env python3
"""Round 74: RH §6.27 (end of Prop 6.123's proof): weighted orders under the section injection.

 W1. for a polynomial matrix M and vector s (weighted order = min over entries of the lowest weight of a monomial),
     ord s <= ord(M s) <= ord s + ord(det M), the upper bound via the adjugate and additivity on scalar products;
     control: without additivity (e.g. over Z/4, a non-domain) the upper bound can fail;
 W2. a smooth divisor with a nonzero linear term in the normal parameters has weighted order <= the largest weight;
 W3. (6.94)'s comparison: grid/fibre order losses n beta/L and n eps' are o(n) in the successive limits.
"""
import itertools, random
random.seed(74)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

def pmul(f, g, mod=None):
    h = {}
    for a, c in f.items():
        for b, e in g.items():
            m = (a[0] + b[0], a[1] + b[1]); h[m] = h.get(m, 0) + c * e
    if mod: h = {m: c % mod for m, c in h.items()}
    return {m: c for m, c in h.items() if c}
def padd(f, g, mod=None):
    h = dict(f)
    for m, c in g.items(): h[m] = h.get(m, 0) + c
    if mod: h = {m: c % mod for m, c in h.items()}
    return {m: c for m, c in h.items() if c}
def pneg(f): return {m: -c for m, c in f.items()}
def word(f, w):
    return min((w[0] * a + w[1] * b for (a, b), c in f.items() if c), default=float('inf'))
def vord(v, w): return min(word(f, w) for f in v)
def matvec(M, s, mod=None):
    out = []
    for row in M:
        acc = {}
        for a, b in zip(row, s): acc = padd(acc, pmul(a, b, mod), mod)
        out.append(acc)
    return out
def det(M, mod=None):
    n = len(M)
    if n == 1: return M[0][0]
    tot = {}
    for j in range(n):
        minor = [r[:j] + r[j + 1:] for r in M[1:]]
        term = pmul(M[0][j], det(minor, mod), mod)
        tot = padd(tot, term if j % 2 == 0 else pneg(term), mod)
    return tot
def rpoly(maxdeg=3, mod=None, allow_zero=False):
    f = {}
    for _ in range(random.randint(1, 4)):
        m = (random.randint(0, maxdeg), random.randint(0, maxdeg))
        c = random.randint(-3, 3)
        if mod: c %= mod
        if c: f[m] = f.get(m, 0) + c
    return {m: c for m, c in f.items() if c} or {(random.randint(0, maxdeg), 0): 1}
good = True; tested = 0
for _ in range(3000):
    n = random.randint(1, 3); w = (random.choice([1, 2, 0.7, 1.3]), random.choice([1, 3, 0.4]))
    M = [[rpoly() for _ in range(n)] for _ in range(n)]
    D = det(M)
    if not D: continue
    s = [rpoly() for _ in range(n)]
    Ms = matvec(M, s)
    if all(not f for f in Ms): good = False; continue
    lo, mid, hi = vord(s, w), vord([f for f in Ms if f] or [{}], w), vord(s, w) + word(D, w)
    if not (lo - 1e-9 <= mid <= hi + 1e-9): good = False
    tested += 1
check("W1: ord s <= ord(Ms) <= ord s + ord(det M) for %d random polynomial matrices (two variables, real weights)" % tested, good)
# control: over Z/4 (not a domain) the upper bound can fail, since 2*2 = 0 kills lowest-weight forms
bad = False
for _ in range(20000):
    w = (1, 1)
    M = [[rpoly(2, 4) for _ in range(2)] for _ in range(2)]
    D = det(M, 4)
    if not D: continue
    s = [rpoly(2, 4) for _ in range(2)]
    Ms = matvec(M, s, 4)
    nz = [f for f in Ms if f]
    if not nz: continue
    if vord(nz, w) > vord(s, w) + word(D, w) + 1e-9: bad = True; break
check("W1 control: over Z/4 (zero divisors) ord(Ms) can exceed ord s + ord det M", bad)
# W2
good = True
for _ in range(2000):
    w = (random.uniform(0.1, 3), random.uniform(0.1, 3))
    lin = {(1, 0): random.randint(-3, 3), (0, 1): random.randint(-3, 3)}
    lin = {m: c for m, c in lin.items() if c}
    if not lin: continue
    f = padd(lin, {(random.randint(1, 3), random.randint(1, 3)): random.randint(1, 3)})
    if word(f, w) > max(w) + 1e-12: good = False
check("W2: a divisor with nonzero linear term has weighted order <= the largest weight", good)
# W3
good = all(n * beta / L / n < 1e-3 for n in [10 ** 6] for beta in [0.5, 3] for L in [10 ** 4, 10 ** 6])
check("W3: grid loss n beta / L is o(n) as L -> infinity", good)
# W4 (§6.28): in k[t]/(t^l) multiplication by a germ of order e has kernel of dimension min(e, l)
def kernel_dim(germ, l, p):
    # matrix of multiplication on basis 1, t, ..., t^{l-1}
    M = [[0] * l for _ in range(l)]
    for j in range(l):
        for i, c in enumerate(germ):
            if j + i < l: M[j + i][j] = (M[j + i][j] + c) % p
    # rank mod p
    A = [r[:] for r in M]; rk = 0
    for c in range(l):
        piv = next((r for r in range(rk, l) if A[r][c] % p), None)
        if piv is None: continue
        A[rk], A[piv] = A[piv], A[rk]; inv = pow(A[rk][c], -1, p)
        for r in range(l):
            if r != rk and A[r][c] % p:
                f = A[r][c] * inv % p; A[r] = [(x - f * y) % p for x, y in zip(A[r], A[rk])]
        rk += 1
    return l - rk
good = True
for _ in range(500):
    p = random.choice([3, 5, 7]); l = random.randint(1, 12); e = random.randint(0, 15)
    germ = [0] * e + [random.randint(1, p - 1)] + [random.randrange(p) for _ in range(5)]
    if kernel_dim(germ, l, p) != min(e, l): good = False
check("W4: in k[t]/(t^l), a germ of order e has multiplication kernel of dimension min(e, l)", good)
# W5 (§6.28): det(sum a_j [v_j] - d [v_i]) = b (a_i - d) prod_{j != i} a_j: linear in d, zero at d = a_i
from fractions import Fraction as Fr
def detF(M):
    n = len(M); m = [r[:] for r in M]; d = Fr(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if m[r][c] != 0), None)
        if piv is None: return Fr(0)
        if piv != c: m[c], m[piv] = m[piv], m[c]; d = -d
        d *= m[c][c]
        for r in range(c + 1, n):
            f = m[r][c] / m[c][c]
            for cc in range(c, n): m[r][cc] -= f * m[c][cc]
    return d
good = True
for _ in range(300):
    g = random.randint(1, 4)
    V = [[Fr(random.randint(-3, 3)) for _ in range(g)] for _ in range(g)]
    if detF(V) == 0: continue
    a = [Fr(random.randint(1, 9), random.randint(1, 4)) for _ in range(g)]
    i = random.randrange(g); d = Fr(random.randint(0, 20), 7)
    A = [[sum((a[k] - (d if k == i else 0)) * V[r][k] * V[c][k] for k in range(g)) for c in range(g)] for r in range(g)]
    pred = detF(V) ** 2 * (a[i] - d) * eval('1' if g == 1 else '*'.join(['1'] + ['a[%d]' % k for k in range(g) if k != i]))
    if detF(A) != pred: good = False
check("W5: imposing wall thickness d on column i makes det linear in d, vanishing at d = a_i (exact)", good)

print("ALL PASS" if ok else "SOME FAIL")
