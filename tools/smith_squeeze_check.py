"""Round 64: AC lem:smithsqueeze (L9915-9987), restriction bounds from Smith
normal form, with AC's canonical restriction rho_I (L8750-8770: keep the
kernel 2^c Z/2^b Z, then quotient by 2^d Z).

1 For random g in GL_m(Z[1/2]) with denominators of g and g^-1 dividing
  2^p, the Smith normal form of 2^p g has invariant factors 2^e with
  0 <= e <= 2p, so g = U diag(2^{e_i - p}) V with U, V in GL_m(Z) and
  shift exponents in [-p, p] (exact integer arithmetic, U D V == 2^p g).
2 Sharpness: g = diag(2^p, 2^-p) needs both ends of the margin, so
  I+ = [a-p, b+p) cannot be shortened in general.
3 Integral unimodular U commutes with canonical restriction to a common
  band: for x in the kernel (2^c Z/2^b Z)^m, rho(Ux) = U rho(x) in
  (2^c Z/2^d Z)^m; a non-unimodular integral matrix maps the kernel into
  itself too but is not invertible on the band (control: 2I loses the top
  digit).
4 A dyadic shift 2^s maps the band [c, d) onto [c+s, d+s), so the
  pullback of a common band I under shifts with |s| <= p lies in I+.
"""
import random
random.seed(64)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)
from fractions import Fraction as F

def matmul(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def ident(m): return [[int(i == j) for j in range(m)] for i in range(m)]
def rand_unimod(m, steps=8):
    U = ident(m)
    for _ in range(steps):
        i, j = random.sample(range(m), 2); c = random.randint(-3, 3)
        E = ident(m); E[i][j] = c; U = matmul(U, E)
    if random.random() < 0.5:
        P = ident(m); i, j = random.sample(range(m), 2); P[i], P[j] = P[j], P[i]; U = matmul(U, P)
    return U
def inv_frac(A):
    m = len(A); M = [[F(x) for x in row] + [F(int(i == j)) for j in range(m)] for i, row in enumerate(A)]
    for c in range(m):
        p = next(r for r in range(c, m) if M[r][c] != 0); M[c], M[p] = M[p], M[c]
        pv = M[c][c]; M[c] = [x/pv for x in M[c]]
        for r in range(m):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [x - f*y for x, y in zip(M[r], M[c])]
    return [row[m:] for row in M]
def smith(A):
    """returns (U, D, V) with U*A*V = D diagonal, U, V unimodular (so A = U^-1 D V^-1)"""
    m = len(A); A = [row[:] for row in A]; U = ident(m); V = ident(m)
    def rowop(i, j, c):  # row i += c row j
        A[i] = [x + c*y for x, y in zip(A[i], A[j])]; U[i] = [x + c*y for x, y in zip(U[i], U[j])]
    def colop(i, j, c):
        for r in range(m): A[r][i] += c*A[r][j]; V[r][i] += c*V[r][j]
    def rowswap(i, j): A[i], A[j] = A[j], A[i]; U[i], U[j] = U[j], U[i]
    def colswap(i, j):
        for r in range(m): A[r][i], A[r][j] = A[r][j], A[r][i]; V[r][i], V[r][j] = V[r][j], V[r][i]
    for t in range(m):
        while True:
            nz = [(abs(A[i][j]), i, j) for i in range(t, m) for j in range(t, m) if A[i][j] != 0]
            if not nz: return U, A, V
            _, i, j = min(nz); rowswap(t, i); colswap(t, j)
            done = True
            for i in range(t+1, m):
                q = A[i][t] // A[t][t]; rowop(i, t, -q)
                if A[i][t]: done = False
            for j in range(t+1, m):
                q = A[t][j] // A[t][t]; colop(j, t, -q)
                if A[t][j]: done = False
            if not done: continue
            bad = [(i, j) for i in range(t+1, m) for j in range(t+1, m) if A[i][j] % A[t][t]]
            if bad: rowop(t, bad[0][0], 1); continue
            if A[t][t] < 0:
                A[t] = [-x for x in A[t]]; U[t] = [-x for x in U[t]]
            break
    return U, A, V

c1 = True; maxe = 0; tests = 0
for trial in range(300):
    m = random.randint(2, 5); p = random.randint(1, 4)
    # g = U0 diag(2^s) V0 with s in [-p, p]: then g, g^-1 have denominators dividing 2^p
    s = [random.randint(-p, p) for _ in range(m)]
    U0, V0 = rand_unimod(m), rand_unimod(m)
    g = matmul(matmul([[F(x) for x in r] for r in U0], [[F(2)**s[i] if i == j else F(0) for j in range(m)] for i in range(m)]), [[F(x) for x in r] for r in V0])
    gi = inv_frac(g)
    pd = max(max((x.denominator for x in r), default=1) for r in g + gi)
    pp = pd.bit_length() - 1; assert 2**pp == pd
    A = [[int(x * 2**pp) for x in r] for r in g]
    U, D, V = smith(A)
    diag = [D[i][i] for i in range(m)]
    offd = all(D[i][j] == 0 for i in range(m) for j in range(m) if i != j)
    pow2 = all(d > 0 and d & (d-1) == 0 and d.bit_length()-1 <= 2*pp for d in diag)
    rec = matmul(matmul(U, A), V) == D
    c1 &= offd and pow2 and rec; tests += 1
    maxe = max(maxe, max(abs(d.bit_length()-1-pp) for d in diag) - pp)
check(f"1 SNF of 2^p g: invariant factors 2^e, 0 <= e <= 2p, so shift exponents lie in [-p, p] ({tests} matrices)", c1 and maxe <= 0)
for p in range(1, 6):
    g = [[F(2)**p, 0], [0, F(2)**-p]]
    A = [[int(x*2**p) for x in r] for r in g]; U, D, V = smith(A)
    es = sorted(D[i][i].bit_length()-1-p for i in range(2))
    if es != [-p, p]: ok = False
check("2 diag(2^p, 2^-p) uses shifts -p and p: the margin p at both ends of I+ is needed", ok)

def rho(x, c, d): return [(xi % 2**d) for xi in x]  # x already in the kernel 2^c Z; quotient by 2^d
c3 = True; ctrl = False
for _ in range(500):
    m = random.randint(2, 4); a = random.randint(-3, 0); c = a + random.randint(0, 3); d = c + random.randint(1, 4); b = d + random.randint(0, 3)
    U = rand_unimod(m)
    x = [random.randint(0, 2**(b-c)-1) * 2**c for _ in range(m)]  # kernel element of 2^c Z/2^b Z, scaled to integers when c >= 0
    # work with integers by shifting everything by -a (all exponents >= 0)
    sh = -min(a, 0); xs = [xi * 2**sh for xi in x]; cs, ds, bs = c+sh, d+sh, b+sh
    Ux = [sum(U[i][j]*xs[j] for j in range(m)) % 2**bs for i in range(m)]
    lhs = rho(Ux, cs, ds); rhs = [sum(U[i][j]*r for j, r in enumerate(rho(xs, cs, ds))) % 2**ds for i in range(m)]
    c3 &= lhs == rhs and all(v % 2**cs == 0 for v in Ux)
    # control: 2I is integral but not unimodular: not injective on the band
    y = [2**(ds-1)] + [0]*(m-1)
    if all((2*v) % 2**ds == 0 for v in y) and any(v % 2**ds for v in y): ctrl = True
check("3 unimodular U commutes with canonical restriction rho on kernel elements (500 cases)", c3)
check("3' control: 2I kills the top digit of the band, so non-unimodular integral factors are not invertible there", ctrl)
c4 = True
for _ in range(500):
    a, b, p = random.randint(-5, 5), 0, random.randint(0, 4); b = a + random.randint(1, 6); s = random.randint(-p, p)
    # shift by 2^s maps band [c, d) to [c+s, d+s); pullback of I = [a, b) is [a-s, b-s)
    lo, hi = a - s, b - s
    c4 &= a - p <= lo and hi <= b + p
check("4 pullback of a common band under shifts |s| <= p lies in I+ = [a-p, b+p)", c4)
print("ALL PASS" if ok else "SOME FAIL")
