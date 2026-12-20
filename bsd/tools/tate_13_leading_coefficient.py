"""Round 181: Tate paper §13.2 (Lemma 13.7, Lemma 13.12, identity (13.1)): the bookkeeping of the
leading coefficient, on integer models and on a constant elliptic curve over F_p(t).
Checks:
 1. Degree 0 of Lemma 13.7: for finite-order g on M = Z^n, M^g cap (1-g)M = 0 and
    [M : M^g + (1-g)M] = |det'(1-g)| = |det'(1-g^-1)| = R > 0 (det' from the characteristic
    polynomial with the factors (t-1) removed). Control: dropping M^g (full det) gives 0.
 2. Finite groups: invariants and coinvariants of an automorphism of (Z/m)^2 have equal order.
 3. Divisible groups: on (Z/l^k)^2 the kernel of 1-g stabilizes at l^{v_l det(1-g)}.
 4. Degree two: #E(F_p) = det(1-F) = 1 - a_p + p (point counts).
 5. Lemma 13.12 and (13.1) for a constant curve E0 x F_p(t): the Euler product over the places of
    P^1 equals 1/(P0(t)P0(pt)) to degree 8 (so M = 0, N = 1, h = 0), d = b - chi - h = 1 - 1 - 0 = 0,
    and L(A,1) = q/#E0(F_q)^2 = q^{chi+d} R #D^g / #T(k0)^2.
"""
import itertools, math, random
from fractions import Fraction
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
random.seed(181)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1

t = sp.symbols('t')
blocks = {1: [[1]], -1: [[-1]], 3: [[0, -1], [1, -1]], 4: [[0, -1], [1, 0]],
          6: [[0, -1], [1, 1]], 5: [[0, 0, 0, -1], [1, 0, 0, -1], [0, 1, 0, -1], [0, 0, 1, -1]]}
def rand_unimodular(n):
    U = sp.eye(n)
    for _ in range(3*n):
        i, j = random.sample(range(n), 2); E = sp.eye(n); E[i, j] = random.choice([-2, -1, 1, 2]); U = E*U
    return U
def index_of(A, n):
    S = smith_normal_form(A, domain=sp.ZZ)
    diag = [S[i, i] for i in range(min(S.shape)) if S[i, i] != 0]
    return abs(math.prod(diag)) if len(diag) == n else 0

ok1 = True; ctrl1 = True; nc = 0
for _ in range(30):
    keys = random.choices([-1, 3, 4, 6, 5], k=random.randint(1, 3)) + [1]*random.randint(1, 2)
    random.shuffle(keys)
    G0 = sp.diag(*[sp.Matrix(blocks[k]) for k in keys]); n = G0.shape[0]
    U = rand_unimodular(n); G = U*G0*U.inv(); I = sp.eye(n)
    # fixed lattice of G0: coordinate vectors of the 1-blocks (saturated); transport by U
    pos = 0; fixcols = []
    for k in keys:
        sz = len(blocks[k])
        if k == 1: fixcols.append(U[:, pos])
        pos += sz
    assert all(((I - G)*c).is_zero_matrix for c in fixcols)
    A = sp.Matrix.hstack(*fixcols, I - G)
    idx = index_of(A, n)
    m = len(fixcols)
    detp = abs(sp.cancel(G.charpoly(t).as_expr()/(t - 1)**m).subs(t, 1))
    detpi = abs(sp.cancel(G.inv().charpoly(t).as_expr()/(t - 1)**m).subs(t, 1))
    ok1 &= idx == detp == detpi and detp > 0
    ok1 &= A.rank() == n and sp.Matrix.hstack(*fixcols).rank() + (I - G).rank() == n   # M^g cap (1-g)M = 0
    ctrl1 &= (I - G).det() == 0
    nc += 1
check(f"Lemma 13.7 degree 0: [M : M^g + (1-g)M] = |det'(1-g)| = |det'(1-g^-1)| > 0 ({nc} cases)", ok1)
check("control: the full det(1-g) vanishes, so the fixed part must be removed", ctrl1)

# 2. finite groups
ok2 = True; n2 = 0
for m in (4, 6, 8, 9, 12):
    els = list(itertools.product(range(m), repeat=2))
    for _ in range(25):
        a, b, c, d = [random.randrange(m) for _ in range(4)]
        if math.gcd((a*d - b*c) % m, m) != 1: continue
        f = lambda x: ((a*x[0] + b*x[1]) % m, (c*x[0] + d*x[1]) % m)
        inv = sum(1 for x in els if f(x) == x)
        img = {((x[0] - f(x)[0]) % m, (x[1] - f(x)[1]) % m) for x in els}
        ok2 &= inv*len(img) == len(els); n2 += 1
check(f"finite group: #invariants = #coinvariants ({n2} automorphisms)", ok2)

# 3. divisible groups
ok3 = True; n3 = 0
for l in (2, 3, 5):
    for _ in range(12):
        a, b, c, d = [random.randint(-5, 5) for _ in range(4)]
        D = (1 - a)*(1 - d) - b*c
        if D == 0: continue
        v = 0; DD = abs(D)
        while DD % l == 0: DD //= l; v += 1
        K = 3 if l == 5 else (4 if l == 3 else 6)
        if v >= K: continue
        sizes = []
        for k in range(1, K + 1):
            N = l**k
            sizes.append(sum(1 for x, y in itertools.product(range(N), repeat=2)
                             if ((1 - a)*x - b*y) % N == 0 and (-c*x + (1 - d)*y) % N == 0))
        ok3 &= sizes[-1] == l**v      # v < K, so the kernel at level K is the whole l-part
        n3 += 1
check(f"divisible: ker(1-g) on (Z/l^k)^2 stabilizes at l^v_l(det(1-g)) ({n3} cases)", ok3)

# 4. degree two
ok4 = True
for p in (5, 7, 11, 13):
    for (a, b) in [(1, 1), (2, 3), (0, 1), (3, 5)]:
        if (4*a**3 + 27*b**2) % p == 0: continue
        cnt = 1 + sum(1 for x in range(p) for y in range(p) if (y*y - x**3 - a*x - b) % p == 0)
        ap = p + 1 - cnt
        ok4 &= 1 - ap + p == cnt and ap*ap <= 4*p
check("#E(F_p) = det(1-F), Hasse bound", ok4)

# 5. constant curve over F_p(t), power series with exact integers
def count_irred(n, p):
    return sum(sp.mobius(d)*p**(n//d) for d in sp.divisors(n))//n
def mul(A, B, D): return [sum(A[i]*B[k - i] for i in range(k + 1)) for k in range(D + 1)]
def inv(A, D):
    R = [Fraction(1, 1)/A[0]] + [0]*D
    for k in range(1, D + 1): R[k] = -sum(A[i]*R[k - i] for i in range(1, k + 1))/A[0]
    return R
ok5 = True; DEG = 8
for p, (a, b) in [(5, (1, 1)), (7, (2, 3)), (11, (0, 1))]:
    cnt = 1 + sum(1 for x in range(p) for y in range(p) if (y*y - x**3 - a*x - b) % p == 0)
    ap = p + 1 - cnt
    s = [2, ap]
    for n in range(2, DEG + 1): s.append(ap*s[-1] - p*s[-2])
    prod = [Fraction(1)] + [Fraction(0)]*DEG
    for n in range(1, DEG + 1):
        loc = [0]*(DEG + 1); loc[0] = 1; loc[n] -= s[n]
        if 2*n <= DEG: loc[2*n] += p**n
        li = inv(loc, DEG)
        e = count_irred(n, p) + (1 if n == 1 else 0)
        base = li
        while e:                                  # binary powering
            if e & 1: prod = mul(prod, base, DEG)
            base = mul(base, base, DEG); e >>= 1
    P0 = [1, -ap, p] + [0]*(DEG - 2); P0q = [1, -ap*p, p**3] + [0]*(DEG - 2)
    rhs = inv(mul(P0, P0q, DEG), DEG)
    ok5 &= prod == rhs
    Lval = Fraction(1)/((1 - Fraction(ap, p) + Fraction(p, p*p))*(1 - ap + p))
    ok5 &= Lval == Fraction(p, cnt*cnt)
check("constant curve: Euler product = 1/(P0(t)P0(pt)) to degree 8; L(A,1) = q/#E0^2 (d = 0)", ok5)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
