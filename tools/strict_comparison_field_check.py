#!/usr/bin/env python3
"""Round 147: Nov 24 paper, prices.tex, Lemma 2.2 (lem:spectral-comparison)
and Lemma 2.3 (lem:comparison, field change), cited by ATG
spatial:prop:spectral (L620) and by the ERH paper (L8126).

 1  extreme states are multiplicative: in the toy algebra of functions on a
    finite set (cone = nonnegative functions), the decomposition
    l = l(u) l(u.)/l(u) + l(v) l(v.)/l(v), u = s/(1+s), v = 1/(1+s), holds,
    u, v >= 1/(r+1) when 1 <= s <= r, and at point evaluations both parts
    equal l, giving l(sh) = l(s) l(h); control: a mixed state is not
    multiplicative
 2  trading: from cbY + w >= c(b+1)X + w and qcY >= w the chain gives
    q(b+1)cY >= q(b+1)cX, checked in a semiring without cancellation
 3  field change, the functional step: trilinear restrictions over
    Q(cbrt 2) with irrational maps and a rational result; expanding each map
    in the basis 1, cbrt2, cbrt4 and applying lambda (coefficient of 1)
    writes X as 27 rational scaled restrictions; control: a functional with
    lambda(1) != 1 does not recover X
 4  Zariski step: a restriction over Q(t) whose result is free of t
    specializes at rational t to restrictions over Q
 5  the closing limit: F(X)^m <= C F(Y)^m for all m fails once
    m > log C / log(F(X)/F(Y)), and b > rho/(1 - rho) gives
    bF(Y) > (b+1)F(X) when F(X)/F(Y) <= rho < 1
"""
import itertools, math, random
from fractions import Fraction as Fr

rnd = random.Random(147)
ok_all = True
def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(("PASS " if ok else "FAIL ") + name)

# ---- 1 ----------------------------------------------------------------
def check_states():
    ok = True; ctrl = 0
    for _ in range(300):
        n = rnd.randint(2, 6)
        s = [Fr(rnd.randint(1, 9), rnd.randint(1, 3)) for _ in range(n)]
        s = [max(x, Fr(1)) for x in s]
        r = math.ceil(max(s))
        h = [Fr(rnd.randint(-9, 9), rnd.randint(1, 4)) for _ in range(n)]
        u = [x / (1 + x) for x in s]; v = [1 / (1 + x) for x in s]
        ok &= all(a >= Fr(1, r + 1) and b >= Fr(1, r + 1) for a, b in zip(u, v))
        w = [Fr(rnd.randint(1, 5)) for _ in range(n)]; tot = sum(w); w = [x / tot for x in w]
        ell = lambda f, w=w: sum(a * b for a, b in zip(w, f))
        lu, lv = ell(u), ell(v)
        dec = lu * (ell([a * b for a, b in zip(u, h)]) / lu) + lv * (ell([a * b for a, b in zip(v, h)]) / lv)
        ok &= dec == ell(h) and lu + lv == 1
        # point evaluation: multiplicative
        i = rnd.randrange(n)
        pe = lambda f, i=i: f[i]
        ok &= pe([a * b for a, b in zip(s, h)]) == pe(s) * pe(h)
        ok &= pe([a * b for a, b in zip(u, h)]) / pe(u) == pe(h)
        if ell([a * b for a, b in zip(s, h)]) != ell(s) * ell(h): ctrl += 1
    report("1 states: decomposition exact, u,v >= 1/(r+1), point evaluations multiplicative; control: mixed state not multiplicative in %d of 300" % ctrl, ok and ctrl > 200)

# ---- 2 ----------------------------------------------------------------
def check_trading():
    # semiring N with an absorbing element: x + inf = inf (no cancellation):
    # elements are (finite part, has_inf); order: compare as extended reals
    INF = float('inf')
    ok = True; nocancel = 0
    for _ in range(2000):
        c, b, q = rnd.randint(1, 5), rnd.randint(1, 5), rnd.randint(1, 6)
        X = rnd.randint(1, 20); Y = rnd.randint(1, 20)
        w = rnd.choice([rnd.randint(0, 50), INF])
        hyp1 = c * b * Y + w >= c * (b + 1) * X + w
        hyp2 = q * c * Y >= w
        if not (hyp1 and hyp2): continue
        # trade q times: q b c Y + w >= q (b+1) c X + w, then drop w
        step = True
        cur_left = q * b * c * Y + w
        for k in range(q):
            # replace one cbY by c(b+1)X, valid by hyp1 with retained w
            step &= cur_left >= (q - k - 1) * b * c * Y + (k + 1) * c * (b + 1) * X + w
        ok &= step and q * (b + 1) * c * Y >= q * (b + 1) * c * X
    # without hyp2, cancellation fails when w is absorbing
    for _ in range(200):
        X, Y = 10, 1
        if 1 * 1 * Y + INF >= 1 * 2 * X + INF and not (Y >= X): nocancel += 1
    report("2 trading chain gives q(b+1)cY >= q(b+1)cX whenever both hypotheses hold; with an absorbing w and no bound qcY >= w the conclusion fails (%d of 200)" % nocancel, ok and nocancel == 200)

# ---- 3 ----------------------------------------------------------------
# elements of Q(cbrt 2): (a0, a1, a2) meaning a0 + a1 t + a2 t^2, t^3 = 2
def mul(x, y):
    z = [Fr(0)] * 5
    for i in range(3):
        for j in range(3):
            z[i + j] += x[i] * y[j]
    return (z[0] + 2 * z[3], z[1] + 2 * z[4], z[2])
def add(x, y): return tuple(a + b for a, b in zip(x, y))
ZERO = (Fr(0), Fr(0), Fr(0))
def scal(c): return (Fr(c), Fr(0), Fr(0))

def apply3(A1, A2, A3, Y):
    """restriction (A1 x A2 x A3) Y over the field, Y given as dict of field elements"""
    d1, d2, d3 = len(A1), len(A2), len(A3)
    X = {}
    for i in range(d1):
        for j in range(d2):
            for k in range(d3):
                acc = ZERO
                for (a, b, c), y in Y.items():
                    if y == ZERO: continue
                    acc = add(acc, mul(mul(mul(A1[i][a], A2[j][b]), A3[k][c]), y))
                X[(i, j, k)] = acc
    return X

def check_field():
    ok = True; ctrl_bad = 0
    t = (Fr(0), Fr(1), Fr(0))
    for trial in range(6):
        dims = [2, 2, 2]
        Y = {idx: scal(rnd.randint(-3, 3)) for idx in itertools.product(range(2), repeat=3)}
        M = [[[scal(rnd.randint(-2, 2)) for _ in range(2)] for _ in range(2)] for _ in range(3)]
        A = [[[mul(e, t) for e in row] for row in Mi] for Mi in M]   # each map times cbrt 2
        X = apply3(*A, Y)
        ok &= all(x[1] == 0 and x[2] == 0 for x in X.values())        # result rational (factor 2)
        # expand A_j = sum_beta e_beta A_{j,beta}; lambda = coefficient of 1
        parts = []
        for Ai in A:
            parts.append([[[(e[beta], Fr(0), Fr(0)) for e in row] for row in Ai] for beta in range(3)])
        basis = [(Fr(1), Fr(0), Fr(0)), t, mul(t, t)]
        S = {idx: Fr(0) for idx in X}; S2 = {idx: Fr(0) for idx in X}; nterms = 0
        for b1, b2, b3 in itertools.product(range(3), repeat=3):
            coeff = mul(mul(basis[b1], basis[b2]), basis[b3])
            lam = coeff[0]; lam_bad = coeff[0] + coeff[1]   # a functional with lambda(1)=1 but ... see below
            R = apply3(parts[0][b1], parts[1][b2], parts[2][b3], Y)
            nterms += 1
            for idx in X:
                S[idx] += lam * R[idx][0]
                S2[idx] += 2 * coeff[0] * R[idx][0]          # lambda' = 2 lambda, lambda'(1) = 2
        ok &= nterms == 27 and all(S[idx] == X[idx][0] for idx in X)
        if any(S2[idx] != X[idx][0] for idx in X if X[idx][0] != 0): ctrl_bad += 1
    report("3 field change: 6 trilinear restrictions over Q(cbrt 2) with irrational maps rebuilt exactly as 27 scaled rational restrictions via lambda(1)=1; control with lambda(1)=2 fails in %d of 6" % ctrl_bad, ok and ctrl_bad >= 5)

# ---- 4 ----------------------------------------------------------------
def check_zariski():
    ok = True
    for _ in range(200):
        Mm = [[Fr(rnd.randint(-3, 3)) for _ in range(2)] for _ in range(2)]
        N = [[Fr(rnd.randint(-3, 3)) for _ in range(2)] for _ in range(2)]
        def mm(P, Q): return [[sum(P[i][k] * Q[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
        target = mm(Mm, N)
        for t0 in [Fr(rnd.randint(-9, 9), rnd.randint(1, 5)) for _ in range(3)]:
            A = mm(Mm, [[1, t0], [0, 1]]); B = mm([[1, -t0], [0, 1]], N)   # X = A I B
            ok &= mm(A, B) == target
    report("4 Zariski step: a restriction over Q(t) with t-free result specializes at 600 rational values to restrictions over Q", ok)

# ---- 5 ----------------------------------------------------------------
def check_limits():
    ok = True
    for _ in range(1000):
        FY = rnd.uniform(1, 10); FX = FY * rnd.uniform(1.001, 3); C = rnd.uniform(1, 1e6)
        m = math.floor(math.log(C) / math.log(FX / FY)) + 1
        ok &= m * math.log(FX) > math.log(C) + m * math.log(FY)
        rho = rnd.uniform(0.01, 0.999); b = math.floor(rho / (1 - rho)) + 1
        FX2 = FY * rho
        ok &= b * FY > (b + 1) * FX2
    report("5 closing limit and the choice of b behave as stated", ok)

check_states(); check_trading(); check_field(); check_zariski(); check_limits()
print("ALL PASS" if ok_all else "SOME FAIL")
