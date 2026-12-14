"""Round 65: finite checks in AC thm:padenergy (L10000-10123), transport
energy on finite bands.

1 Invariant mean on the positive scalars (L10087-10096): for a finite set
  of scalars a_1..a_r and exponents uniform in {0..N-1}, multiplying by any
  a_i changes the average of a bounded f by at most 2||f||/N, also when the
  scalars are multiplicatively dependent (exact in rationals on random
  bounded functions, and the bound is attained up to a factor near 1 by a
  step function).
2 Grading for a preserved flag (L10050-10053): an integral unimodular
  matrix that is block upper triangular in the integral frame has diagonal
  blocks with determinant +-1, hence each block is unimodular and acts
  bijectively on every common band 2^c Z/2^d Z. Control: a rational block
  triangular matrix of determinant 1 with diagonal blocks of determinants 2
  and 1/2 is not integral, and its integral block 2 is not injective on a
  band.
3 Comparison (L10054-10055): the common action g on two copies preserves the
  diagonal and induces g on the difference coordinates.
"""
import random, itertools, math
from fractions import Fraction as F
random.seed(65)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# 1
c1 = True; tight = 0
for trial in range(200):
    r = random.randint(1, 3); N = random.randint(2, 6)
    base = random.choice([2, 3, 6])
    scal = [base**random.randint(1, 3) for _ in range(r)]  # multiplicatively dependent
    vals = {}
    def f(x):
        if x not in vals: vals[x] = F(random.randint(-10, 10), 10)
        return vals[x]
    def avg(mult):
        tot = F(0)
        for e in itertools.product(range(N), repeat=r):
            x = F(mult)
            for a, ei in zip(scal, e): x *= F(a)**ei
            tot += f(x)
        return tot / N**r
    A0 = avg(1); fmax = F(1)
    for a in scal:
        d = abs(avg(a) - A0)
        c1 &= d <= 2*fmax/N
# step function attaining the bound: f = 1 on exponent >= N, -1 below, single scalar
N = 50; a = 2
def step(x):
    e = round(math.log2(x)); return 1 if e >= N else -1
A0 = sum(step(a**e) for e in range(N))/N; A1 = sum(step(a**(e+1)) for e in range(N))/N
tight = abs(A1 - A0)
check(f"1 Folner bound 2||f||/N for the invariant mean (200 random cases, dependent scalars); step function attains {tight:.3f} = 2/N", c1 and abs(tight - 2/N) < 1e-12)

# 2
def matmul(A, B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def ident(m): return [[int(i == j) for j in range(m)] for i in range(m)]
def det(M):
    M = [[F(x) for x in r] for r in M]; n = len(M); d = F(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None: return F(0)
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for r in range(c+1, n):
            fct = M[r][c]/M[c][c]; M[r] = [x - fct*y for x, y in zip(M[r], M[c])]
    return d
def rand_unimod(m):
    U = ident(m)
    for _ in range(6):
        i, j = random.sample(range(m), 2); E = ident(m); E[i][j] = random.randint(-2, 2); U = matmul(U, E)
    return U
c2 = True
for _ in range(300):
    m1, m2 = random.randint(1, 3), random.randint(1, 3)
    A = rand_unimod(m1) if m1 > 1 else [[random.choice([1, -1])]]
    C = rand_unimod(m2) if m2 > 1 else [[random.choice([1, -1])]]
    B = [[random.randint(-5, 5) for _ in range(m2)] for _ in range(m1)]
    M = [A[i] + B[i] for i in range(m1)] + [[0]*m1 + C[i] for i in range(m2)]
    dM, dA, dC = det(M), det(A), det(C)
    c2 &= abs(dM) == 1 and abs(dA) == 1 and abs(dC) == 1
    # bijective on a band 2^c Z/2^d Z: work mod 2^(d-c) after scaling
    w = random.randint(1, 4); mod = 2**w
    for blk in (A, C):
        n = len(blk); imgs = set()
        for v in itertools.product(range(mod), repeat=n):
            imgs.add(tuple(sum(blk[i][j]*v[j] for j in range(n)) % mod for i in range(n)))
        c2 &= len(imgs) == mod**n
ctrlM = [[F(2), F(1)], [F(0), F(1, 2)]]
ctrl = det(ctrlM) == 1 and any(x.denominator != 1 for r in ctrlM for x in r) and len({(2*v) % 4 for v in range(4)}) < 4
check("2 integral unimodular block triangular matrices have unimodular diagonal blocks, bijective on every band (300 cases)", c2)
check("2' control: det-1 rational block triangular with blocks 2 and 1/2 is not integral; the block 2 is not injective on a band", ctrl)

# 3
c3 = True
for _ in range(200):
    m = random.randint(1, 3); g = rand_unimod(m) if m > 1 else [[random.choice([1, -1])]]
    x = [random.randint(-9, 9) for _ in range(m)]; y = [random.randint(-9, 9) for _ in range(m)]
    gx = [sum(g[i][j]*x[j] for j in range(m)) for i in range(m)]; gy = [sum(g[i][j]*y[j] for j in range(m)) for i in range(m)]
    diff_then = [sum(g[i][j]*(x[j]-y[j]) for j in range(m)) for i in range(m)]
    c3 &= [a - b for a, b in zip(gx, gy)] == diff_then and (x != y or gx == gy)
check("3 the common action on two copies preserves the diagonal and acts by g on the difference", c3)
print("ALL PASS" if ok else "SOME FAIL")
