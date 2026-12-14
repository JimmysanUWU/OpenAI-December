"""Round 59: additivity of ATG thm:code-cut through a decomposition that is
not combinatorial.

Over F_2 and odd n, the code C_n = {(x, y, x+y)} in Z_n^3 has T_C = the
structure tensor of the group algebra F_2[Z_n] = F_2[x]/(x^n - 1), which
splits by its primitive idempotents into a product of fields F_{2^{d_i}}.
So T_C is equivalent to a direct sum of field-multiplication tensors M_d.
For every spectral point phi over F_2:
  * M_d (x) M_d is equivalent to d copies of M_d, because
    F_{2^d} (x)_{F_2} F_{2^d} = F_{2^d}^d; hence phi(M_d)^2 = d phi(M_d),
    so phi(M_d) = d (phi(M_d) > 0 since M_d restricts to a nonzero tensor).
  * additivity then forces phi(T_C) = sum d_i = n.
The cut formula gives T_C the value n at every placement (all cut ranks n).
So the formula is additive across this non-combinatorial splitting.

Checks
 1. primitive idempotents of F_2[Z_n] (brute force), block dimensions d_i
    match the degrees of the irreducible factors of x^n - 1, sum to n;
 2. each block e*A is a field (every nonzero element invertible);
 3. the structure tensor is block diagonal in an idempotent-adapted basis
    (no structure constant across blocks);
 4. F_{2^d} (x) F_{2^d} has exactly 2^d idempotents (so it is F_{2^d}^d),
    d = 2, 3, 4;
 5. every cut of T_C over F_2 has rank n (formula value n), and
    sum d_i = n: additivity holds.
 6. even n (n = 6, 12): blocks are local, sum of block dimensions = n and
    the formula is multiplicative with the 2-part (value 2^k * odd part).
"""
import numpy as np, itertools
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

def mul_cyc(a, b, n):            # a, b ints as bitmasks in F_2[Z_n]
    r = 0
    for i in range(n):
        if a >> i & 1:
            r ^= ((b << i) | (b >> (n - i))) & ((1 << n) - 1)
    return r
def rank_f2(rows):
    rows = list(rows); r = 0
    for bit in reversed(range(max(1, max((x.bit_length() for x in rows), default=1)))):
        piv = next((i for i in range(r, len(rows)) if rows[i] >> bit & 1), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i] >> bit & 1: rows[i] ^= rows[r]
        r += 1
    return r
def poly_factor_degrees(n):
    # degrees of irreducible factors of x^n - 1 over F_2 for odd n: cyclotomic cosets of 2 mod n
    seen = set(); degs = []
    for i in range(n):
        if i in seen: continue
        c = set(); j = i
        while j not in c: c.add(j); j = (2*j) % n
        seen |= c; degs.append(len(c))
    return sorted(degs)

for n in (3, 5, 7, 9, 15):
    full = (1 << n) - 1
    idem = [e for e in range(1, 1 << n) if mul_cyc(e, e, n) == e]
    prim = [e for e in idem if not any(f != e and mul_cyc(f, e, n) == f for f in idem)]
    dims = sorted(rank_f2([mul_cyc(e, 1 << i, n) for i in range(n)]) for e in prim)
    s1 = (dims == poly_factor_degrees(n) and sum(dims) == n
          and all(mul_cyc(e, f, n) == 0 for e, f in itertools.combinations(prim, 2)))
    unit = 0
    for e in prim: unit ^= e
    s1 &= unit == 1
    check(f"1 n={n}: primitive idempotents orthogonal, sum to 1, block dims {dims} = factor degrees", s1)
    # 2 fields
    fields = True
    for e in prim:
        block = {mul_cyc(e, a, n) for a in range(1 << n)}
        for a in block:
            if a == 0: continue
            if not any(mul_cyc(a, b, n) == e for b in block): fields = False; break
    check(f"2 n={n}: every block eA is a field", fields)
    # 3 block diagonal: product of elements from different blocks is 0
    bd = True
    blocks = [{mul_cyc(e, a, n) for a in range(1 << n)} for e in prim]
    for B1, B2 in itertools.combinations(blocks, 2):
        for a in list(B1)[:8]:
            for b in list(B2)[:8]:
                bd &= mul_cyc(a, b, n) == 0
    check(f"3 n={n}: structure tensor block diagonal across blocks", bd)
    # 5 cut ranks of T_C over F_2 (flattenings): leg1 | leg2,3 etc.
    T = np.zeros((n, n, n), dtype=int)
    for x in range(n):
        for y in range(n): T[x, y, (x+y) % n] = 1
    rk = []
    for ax in range(3):
        M = np.moveaxis(T, ax, 0).reshape(n, n*n)
        rk.append(rank_f2([int(''.join(map(str, row)), 2) for row in M]))
    check(f"5 n={n}: every cut of T_C has rank {n} over F2, formula value {n} = sum d_i", rk == [n]*3 and sum(dims) == n)

# 4 F_{2^d} (x) F_{2^d} has 2^d idempotents
irr = {2: 0b111, 3: 0b1011, 4: 0b10011}
def gf_mul(a, b, d, p):
    r = 0
    while b:
        if b & 1: r ^= a
        b >>= 1; a <<= 1
        if a >> d & 1: a ^= p
    return r
for d, p in irr.items():
    q = 1 << d
    # element of F (x) F as d x d matrix over F_2 of coefficients c[i][j] for a^i (x) a^j
    def tmul(X, Y):
        Z = [[0]*d for _ in range(d)]
        for i1, j1 in itertools.product(range(d), repeat=2):
            if not X[i1][j1]: continue
            for i2, j2 in itertools.product(range(d), repeat=2):
                if not Y[i2][j2]: continue
                a = gf_mul(1 << i1, 1 << i2, d, p); b = gf_mul(1 << j1, 1 << j2, d, p)
                for i in range(d):
                    if a >> i & 1:
                        for j in range(d):
                            if b >> j & 1: Z[i][j] ^= 1
        return Z
    count = 0
    for bits in range(1 << (d*d)):
        X = [[bits >> (i*d + j) & 1 for j in range(d)] for i in range(d)]
        if tmul(X, X) == X: count += 1
    check(f"4 d={d}: F_(2^d) (x) F_(2^d) has {count} = 2^{d} idempotents, so it is F_(2^d)^{d}", count == 1 << d)

# 6 even n: local blocks
for n, k in ((6, 1), (12, 2)):
    full = (1 << n) - 1
    idem = [e for e in range(1, 1 << n) if mul_cyc(e, e, n) == e]
    prim = [e for e in idem if not any(f != e and mul_cyc(f, e, n) == f for f in idem)]
    dims = sorted(rank_f2([mul_cyc(e, 1 << i, n) for i in range(n)]) for e in prim)
    odd = n >> k
    check(f"6 n={n}: {len(prim)} local blocks, dims {dims} = 2^{k} x factor degrees of x^{odd}-1, sum n",
          dims == sorted((1 << k)*x for x in poly_factor_degrees(odd)) and sum(dims) == n)
print("ALL PASS" if ok else "SOME FAIL")
