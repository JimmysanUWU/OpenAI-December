#!/usr/bin/env python3
"""Round 70: RH Ch. 8 brackets and quaternionic test identities (Def 8.9, (8.3), (8.4), Prop 8.35 (8.13)-(8.14),
(8.18)-(8.19)), checked in the classical model where lengths are determinants of width matrices.

 B1. For P = det W (affine along rank-one directions), u(x)^2 P = 0 and the polarized identity (8.3)
     e(x,y)e(z,t) + e(x,z)e(y,t) + e(x,t)e(y,z) = 0 hold (e(x,y) = u(x-y) - u(x) - u(y));
 B2. (8.13): at A + B = I_n the mixed real derivative of det(A+B) is -2; (8.14): it is +-2 in the imaginary
     direction for det(A+B) alone (control), and 0 for the average of the two realizations related by
     conjugating B, as in the proof of Prop 8.35, while (8.13) stays -2;
 B3. (8.4) for cycles of length m = 1, 2, 3 in the Gram/Moore-determinant model of a quaternionic test
     family (test i = vector with 1 at mark a_i and q_i at mark b_i; joint polynomial = Moore det of the Gram
     matrix): prod e(b_i, a_{i+1}) P (0) = -2 Re(q_m ... q_1), with the paper's order (last label leftmost);
     control: Re(q_1 q_2 q_3) differs for noncommuting labels, so the order convention is forced;
     reading a test backwards (marks swapped, label conjugated) leaves the polynomial unchanged.
"""
import itertools, random
from fractions import Fraction as Fr
random.seed(70)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# --- real/complex determinant helpers (Fractions; complex as pairs) ---
def cdet(M):
    n = len(M)
    if n == 1: return M[0][0]
    tot = (Fr(0), Fr(0))
    for j in range(n):
        minor = [r[:j] + r[j + 1:] for r in M[1:]]
        d = cdet(minor); a = M[0][j]
        prod = (a[0] * d[0] - a[1] * d[1], a[0] * d[1] + a[1] * d[0])
        sgn = 1 if j % 2 == 0 else -1
        tot = (tot[0] + sgn * prod[0], tot[1] + sgn * prod[1])
    return tot
def cadd(M, N, t=Fr(1)): return [[(a[0] + t * b[0], a[1] + t * b[1]) for a, b in zip(r, s)] for r, s in zip(M, N)]
def outer(x, y):  # x y^* for complex vectors
    return [[(a[0] * b[0] + a[1] * b[1], a[1] * b[0] - a[0] * b[1]) for b in y] for a in x]
def mixed(f, nvars, h=Fr(1, 3)):
    """exact mixed partial d^n f / dr_1..dr_n at 0 for f polynomial of degree <= 2 in each variable"""
    tot = Fr(0)
    for signs in itertools.product([1, -1], repeat=nvars):
        val = f([s * h for s in signs])
        tot += (1 if signs.count(-1) % 2 == 0 else -1) * val
    return tot / (2 * h) ** nvars

# B1: real symmetric det
good_u = good_83 = True
for _ in range(60):
    n = random.randint(2, 4)
    W = [[(Fr(random.randint(-4, 4)), Fr(0)) for _ in range(n)] for _ in range(n)]
    W = [[(W[i][j][0] + W[j][i][0], Fr(0)) for j in range(n)] for i in range(n)]
    vec = lambda: [(Fr(random.randint(-3, 3)), Fr(0)) for _ in range(n)]
    x, y, z, t = vec(), vec(), vec(), vec()
    def u_dir(v): return outer(v, v)
    # u(x)^2 det = 0: second derivative along xx^T
    f = lambda r: cdet(cadd(cadd(W, u_dir(x), r[0]), u_dir(x), r[1]))[0]
    if mixed(f, 2) != 0: good_u = False
    def E(a, b):   # direction of e(a,b): -(a b^* + b a^*)
        o1, o2 = outer(a, b), outer(b, a)
        return [[(-(p[0] + q[0]), -(p[1] + q[1])) for p, q in zip(r1, r2)] for r1, r2 in zip(o1, o2)]
    val = (mixed(lambda r: cdet(cadd(cadd(W, E(x, y), r[0]), E(z, t), r[1]))[0], 2)
           + mixed(lambda r: cdet(cadd(cadd(W, E(x, z), r[0]), E(y, t), r[1]))[0], 2)
           + mixed(lambda r: cdet(cadd(cadd(W, E(x, t), r[0]), E(y, z), r[1]))[0], 2))
    if val != 0: good_83 = False
check("B1: u(x)^2 det = 0 (det affine along rank-one directions)", good_u)
check("B1: (8.3) e(x,y)e(z,t) + e(x,z)e(y,t) + e(x,t)e(y,z) = 0 on det (exact, 60 cases)", good_83)

# B2: (8.13), (8.14) at A + B = I_n
n = 4; j, l = 1, 3
I = [[(Fr(int(a == b)), Fr(0)) for b in range(n)] for a in range(n)]
ej = [(Fr(int(k == j)), Fr(0)) for k in range(n)]; el = [(Fr(int(k == l)), Fr(0)) for k in range(n)]
iej = [(Fr(0), Fr(int(k == j))) for k in range(n)]
def Edir(a, b):
    o1, o2 = outer(a, b), outer(b, a)
    return [[(-(p[0] + q[0]), -(p[1] + q[1])) for p, q in zip(r1, r2)] for r1, r2 in zip(o1, o2)]
def conjM(M): return [[(a[0], -a[1]) for a in r] for r in M]
A0 = [[(Fr(1, 2) if a == b else Fr(0), Fr(0)) for b in range(n)] for a in range(n)]
B0 = A0
def chi(A, B, average):
    d1 = cdet(cadd(A, B))[0]
    if not average: return d1
    return (d1 + cdet(cadd(A, conjM(B)))[0]) / 2
for average in [False, True]:
    real = mixed(lambda r: chi(cadd(A0, Edir(ej, el), r[0]), cadd(B0, Edir(ej, el), r[1]), average), 2)
    imag = mixed(lambda r: chi(cadd(A0, Edir(iej, el), r[0]), cadd(B0, Edir(iej, el), r[1]), average), 2)
    if average:
        check("B2: averaged realizations: (8.13) real mixed derivative = %s, (8.14) imaginary = %s" % (real, imag),
              real == -2 and imag == 0)
    else:
        check("B2 control: det(A+B) alone gives real %s but imaginary %s != 0, so the averaging is needed" % (real, imag),
              real == -2 and imag != 0)

# B3: quaternions
def qm(a, b):
    a1, a2, a3, a4 = a; b1, b2, b3, b4 = b
    return (a1 * b1 - a2 * b2 - a3 * b3 - a4 * b4, a1 * b2 + a2 * b1 + a3 * b4 - a4 * b3,
            a1 * b3 - a2 * b4 + a3 * b1 + a4 * b2, a1 * b4 + a2 * b3 - a3 * b2 + a4 * b1)
def qc(a): return (a[0], -a[1], -a[2], -a[3])
def qa(a, b): return tuple(x + y for x, y in zip(a, b))
def qs(a, t): return tuple(x * t for x in a)
Z = (Fr(0),) * 4; ONE = (Fr(1), Fr(0), Fr(0), Fr(0))
def rq(): return tuple(Fr(random.randint(-3, 3)) for _ in range(4))
def moore(G):
    m = len(G); re = lambda q: q[0]
    if m == 1: return re(G[0][0])
    if m == 2: return re(G[0][0]) * re(G[1][1]) - re(qm(G[0][1], G[1][0]))
    g = G
    return (re(g[0][0]) * re(g[1][1]) * re(g[2][2]) - re(g[0][0]) * re(qm(g[1][2], g[2][1]))
            - re(g[1][1]) * re(qm(g[0][2], g[2][0])) - re(g[2][2]) * re(qm(g[0][1], g[1][0]))
            + re(qm(qm(g[0][1], g[1][2]), g[2][0])) + re(qm(qm(g[0][2], g[2][1]), g[1][0])))
def gram(tests, Wentries):
    """tests: list of dicts mark -> quaternion coefficient; W: dict (mark, mark') -> quaternion (Hermitian)"""
    m = len(tests); G = [[Z] * m for _ in range(m)]
    for i in range(m):
        for k in range(m):
            s = Z
            for a, ca in tests[i].items():
                for b, cb in tests[k].items():
                    if (a, b) in Wentries:
                        s = qa(s, qm(qm(qc(ca), Wentries[(a, b)]), cb))
            G[i][k] = s
    return G
def cycle_value(qs_, backwards=None):
    m = len(qs_)
    tests = []
    for i, q in enumerate(qs_):
        a, b = ('a', i), ('b', i)
        if backwards and i in backwards:   # read backwards: marks swapped, label conjugated
            tests.append({b: ONE, a: qc(q)})
            # rescale: the backward reading of (a,b,q) is (b,a,conj q); as a vector it is w q^{-1}... use as is
        else:
            tests.append({a: ONE, b: q})
    def P(rs):
        W = {}
        for i in range(m):
            b, a2 = ('b', i), ('a', (i + 1) % m)
            W[(b, a2)] = qa(W.get((b, a2), Z), qs(ONE, -rs[i]))
            W[(a2, b)] = qa(W.get((a2, b), Z), qs(ONE, -rs[i]))
        return moore(gram(tests, W))
    return mixed(P, m)
good = {1: True, 2: True, 3: True}; order_matters = False
for _ in range(150):
    for m in (1, 2, 3):
        qs_ = [rq() for _ in range(m)]
        val = cycle_value(qs_)
        prod = ONE
        for q in qs_: prod = qm(q, prod)        # q_m ... q_1
        if val != -2 * prod[0]: good[m] = False
        if m == 3:
            rev = qm(qm(qs_[0], qs_[1]), qs_[2])
            if rev[0] != prod[0]: order_matters = True
for m in (1, 2, 3):
    check("B3: (8.4) for cycles of length %d: prod e(b_i,a_{i+1}) P(0) = -2 Re(q_m...q_1) (150 random rational labels)" % m, good[m])
check("B3 control: Re(q1 q2 q3) != Re(q3 q2 q1) for some labels, so the paper's order convention is forced", order_matters)
# backwards reading with unit labels: w q-bar gives the backward test, Moore det unchanged
good = True
units = [ONE, (Fr(0), Fr(1), Fr(0), Fr(0)), (Fr(0), Fr(0), Fr(1), Fr(0)), (Fr(0), Fr(0), Fr(0), Fr(1)),
         (Fr(1, 2), Fr(1, 2), Fr(1, 2), Fr(1, 2)), (Fr(3, 5), Fr(4, 5), Fr(0), Fr(0))]
for _ in range(60):
    qs_ = [random.choice(units) for _ in range(3)]
    if cycle_value(qs_) != cycle_value(qs_, backwards={1}): good = False
check("B3: reading a test backwards (marks swapped, unit label conjugated) leaves (8.4) unchanged", good)
print("ALL PASS" if ok else "SOME FAIL")
