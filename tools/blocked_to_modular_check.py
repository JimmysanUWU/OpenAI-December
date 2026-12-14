#!/usr/bin/env python3
"""Round 29: AC Lemma lem:Apreorder, last paragraph (blocked comparison over K
implies ATG's rational modular comparison).

The proof projects onto the first rational coordinate in an integral basis of
O_K containing 1. Checks, exactly, in K = Q(zeta_8) (basis 1, z, z^2, z^3,
z^4 = -1, contains i = z^2) and K = Q(i):
 1. Structure constants: the first coordinate of a product of basis elements
    is an integer, so a product of p point maps expands into at most
    [K:Q]^p rational terms with integer coefficients.
 2. High error: coordinates of elements of 2^c O_K lie in 2^c Z.
 3. Low error: |first coordinate| <= C * max over archimedean places |x|_v,
    with C fixed (C = 1 for these power bases, by averaging over Galois).
 4. Expansion identity: first coordinate of prod_i a_i equals
    sum over index tuples of c_b * prod_i a_{i,b_i}  (random exact test).
"""
import itertools, random, cmath, math
from fractions import Fraction as F
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

def make_field(n):  # Q(zeta_{2n}) with zeta^n = -1, power basis of size n
    def mul(a, b):
        c = [F(0)]*n
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                k = i + j
                if k >= n: c[k-n] -= x*y
                else: c[k] += x*y
        return c
    def basis(i):
        v = [F(0)]*n; v[i] = F(1); return v
    embeds = [cmath.exp(1j*math.pi*(2*t+1)/n) for t in range(n)]
    def emb(a, z): return sum(complex(x)*z**i for i, x in enumerate(a))
    return mul, basis, embeds, emb

rng = random.Random(29)
for n, name in [(2, "Q(i)"), (4, "Q(zeta_8)")]:
    mul, basis, embeds, emb = make_field(n)
    # 1
    good1 = True
    for p in [2, 3, 4]:
        for tup in itertools.product(range(n), repeat=p):
            prod = basis(0)
            for b in tup: prod = mul(prod, basis(b))
            if any(x.denominator != 1 for x in prod): good1 = False
    check(f"1  {name}: products of basis elements are integral (first coordinate in Z)", good1)
    # 2
    good2 = True
    for _ in range(500):
        c = rng.randint(1, 12)
        a = [F(rng.randint(-50, 50)) for _ in range(n)]
        x = [v*2**c for v in a]  # element of 2^c O_K (power basis is an integral basis)
        y = mul(x, [F(rng.randint(-9, 9)) for _ in range(n)])  # still in the ideal
        if any((v / 2**c).denominator != 1 for v in y): good2 = False
    check(f"2  {name}: 2^c O_K has coordinates in 2^c Z", good2)
    # 3
    good3 = True
    for _ in range(2000):
        a = [F(rng.randint(-100, 100), rng.choice([1, 2, 4, 8])) for _ in range(n)]
        m = max(abs(emb(a, z)) for z in embeds)
        if abs(float(a[0])) > m + 1e-9: good3 = False
    check(f"3  {name}: |first coordinate| <= max archimedean size", good3)
    # 4
    good4 = True
    for _ in range(200):
        p = 3
        elems = [[F(rng.randint(-20, 20), rng.choice([1, 2, 4])) for _ in range(n)] for _ in range(p)]
        lhs = basis(0)
        for e in elems: lhs = mul(lhs, e)
        rhs = F(0)
        for tup in itertools.product(range(n), repeat=p):
            prod = basis(0)
            for b in tup: prod = mul(prod, basis(b))
            coef = prod[0]
            term = coef
            for i, b in enumerate(tup): term *= elems[i][b]
            rhs += term
        if lhs[0] != rhs: good4 = False
    check(f"4  {name}: projection of a product = sum of [K:Q]^p integer-weighted rational products", good4)
print("ALL PASS" if ok else "SOME FAIL")
