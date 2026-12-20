#!/usr/bin/env python3
"""Round 85: Sha paper §§24.4-24.6.
 (1) Thm 24.12 on an actual ramified example: E: y^2 = x^3 + 32x - 62 over Q (good at 7), the point
     a0 = (pi, 1 + 2pi - 2pi^2) over Q(cbrt 7), inertia gamma: pi -> omega pi at 7 (omega in Z_7).
     The differences gamma^i a0 - a0 have parameters t_i that are values at the nodes
     c_i = gamma^i(theta) - theta of a polynomial over O, so all divided differences are integral
     even though the three nodes have the same reduction.  Control: random values of the same size
     at the nodes do not interpolate integrally.
 (2) Lemma 24.13: one representative polynomial modulo prod (T - c_s)^k reproduces every local
     substitution T = c_s + h_s X modulo X^k, also with coincident nodes, and the series converges.
 (3) Lemma 24.14: truncation loss of rows at T = X + p is H_p, sharp.
 (4) Def 24.10: block elimination identity and the padding-row bound.
 (5) Prop 24.9 set-up: N/d^{2g} integral and unused coordinates O(J^-2).
"""
import math, random, sys, itertools
from fractions import Fraction as Fr
random.seed(85)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c

# ---------- exact field Q(omega, pi), omega^2 + omega + 1 = 0, pi^3 = 7 ----------
B = [(i, j) for i in (0, 1) for j in (0, 1, 2)]
def fmul(a, b):
    c = {k: Fr(0) for k in B}
    for (i1, j1), x in a.items():
        if not x: continue
        for (i2, j2), y in b.items():
            if not y: continue
            i, j, s = i1 + i2, j1 + j2, x*y
            if j >= 3: j -= 3; s *= 7
            if i == 2:   # omega^2 = -1 - omega
                c[(0, j)] -= s; c[(1, j)] -= s
            else:
                c[(i, j)] += s
    return c
def fadd(a, b, s=1): return {k: a[k] + s*b[k] for k in B}
def fconst(q): d = {k: Fr(0) for k in B}; d[(0, 0)] = Fr(q); return d
def fvec(a): return [a[k] for k in B]
def finv(a):
    # solve a*z = 1 : matrix of multiplication by a
    cols = []
    for k in B:
        e = {kk: Fr(1 if kk == k else 0) for kk in B}
        cols.append(fvec(fmul(a, e)))
    M = [[cols[c][r] for c in range(6)] + [Fr(1 if r == 0 else 0)] for r in range(6)]
    for c in range(6):
        piv = next(r for r in range(c, 6) if M[r][c] != 0)
        M[c], M[piv] = M[piv], M[c]
        inv = 1/M[c][c]; M[c] = [v*inv for v in M[c]]
        for r in range(6):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [vr - f*vc for vr, vc in zip(M[r], M[c])]
    return {k: M[i][6] for i, k in enumerate(B)}
def gamma(a, m=1):
    # pi -> omega^m pi
    out = {k: Fr(0) for k in B}
    w = fconst(1)
    om = {k: Fr(0) for k in B}; om[(1, 0)] = Fr(1)
    for _ in range(m): w = fmul(w, om)
    for (i, j), x in a.items():
        if not x: continue
        term = {k: Fr(0) for k in B}; term[(i, j)] = x
        for _ in range(j): term = fmul(term, w)
        out = fadd(out, term)
    return out
Acoef, Bcoef = 32, -62
def eadd(P, Q):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if fvec(x1) == fvec(x2):
        if fvec(fadd(y1, y2)) == [0]*6: return None
        num = fadd(fmul(fconst(3), fmul(x1, x1)), fconst(Acoef)); den = fmul(fconst(2), y1)
    else:
        num = fadd(y2, y1, -1); den = fadd(x2, x1, -1)
    l = fmul(num, finv(den))
    x3 = fadd(fadd(fmul(l, l), x1, -1), x2, -1)
    y3 = fadd(fmul(l, fadd(x1, x3, -1)), y1, -1)
    return (x3, y3)
def eneg(P): return (P[0], {k: -v for k, v in P[1].items()})
pi = {k: Fr(0) for k in B}; pi[(0, 1)] = Fr(1)
y0 = {k: Fr(0) for k in B}; y0[(0, 0)] = Fr(1); y0[(0, 1)] = Fr(2); y0[(0, 2)] = Fr(-2)
a0 = (pi, y0)
lhs = fmul(y0, y0); rhs = fadd(fadd(fmul(pi, fmul(pi, pi)), fmul(fconst(Acoef), pi)), fconst(Bcoef))
check(fvec(lhs) == fvec(rhs), "a0 = (pi, 1+2pi-2pi^2) lies on y^2 = x^3 + 32x - 62 over Q(cbrt 7)")
disc = -16*(4*Acoef**3 + 27*Bcoef**2)
check(disc % 7 != 0, f"the curve has good reduction at 7 (discriminant {disc})")

# 7-adic embedding: omega -> Teichmuller lift of 2 mod 7^M ; valuations in units of v(pi) = 1/3
M = 60; MOD = 7**M
om7 = 2
for _ in range(80): om7 = (om7 - (om7*om7 + om7 + 1)*pow(2*om7 + 1, -1, MOD)) % MOD
assert (om7*om7 + om7 + 1) % MOD == 0
def v7q(q):
    if q == 0: return 10**9
    n, d = q.numerator, q.denominator; v = 0
    while n % 7 == 0: n //= 7; v += 1
    while d % 7 == 0: d //= 7; v -= 1
    return v
def embed(a):
    """a -> (c0, c1, c2) in Q_7 with a = c0 + c1 pi + c2 pi^2, each c as (valuation-shift, unit mod 7^M)"""
    out = []
    for j in range(3):
        # c_j = a[(0,j)] + a[(1,j)] * omega  (rationals)
        terms = [a[(0, j)], a[(1, j)]]
        s = min(v7q(t) for t in terms)
        if s > 10**8: out.append(None); continue
        val = 0
        for t, w in zip(terms, (1, om7)):
            if t == 0: continue
            n, d = t.numerator, t.denominator
            vv = v7q(t) - s
            n2, d2 = n, d
            while d2 % 7 == 0: d2 //= 7
            while n2 % 7 == 0: n2 //= 7
            val += w * n2 * pow(d2, -1, MOD) * 7**vv
        out.append((s, val % MOD))
    return out
def vpi(a):
    best = 10**9
    for j, c in enumerate(embed(a)):
        if c is None: continue
        s, val = c
        if val == 0: continue
        w = 0
        while val % 7 == 0: val //= 7; w += 1
        best = min(best, 3*(s + w) + j)
    return best
theta = fadd(fconst(1), pi)
pts = [a0, eadd(a0, a0)]
pts.append(eadd(pts[1], a0))
res = []
for P in pts:
    vals, nodes = [], []
    for i in range(3):
        Q = eadd((gamma(P[0], i), gamma(P[1], i)), eneg(P))
        t = {k: Fr(0) for k in B} if Q is None else fmul(fconst(-1), fmul(Q[0], finv(Q[1])))
        vals.append(t); nodes.append(fadd(gamma(theta, i), theta, -1))
    # divided differences
    dd1 = [fmul(fadd(vals[i], vals[0], -1), finv(nodes[i])) for i in (1, 2)]
    dd2 = fmul(fadd(dd1[1], dd1[0], -1), finv(fadd(nodes[2], nodes[1], -1)))
    res.append((vpi(nodes[1]), vpi(fadd(nodes[2], nodes[1], -1)), vpi(vals[1]), vpi(vals[2]),
                vpi(dd1[0]), vpi(dd1[1]), vpi(dd2)))
for r in res:
    check(min(r[4:]) >= 0, f"Thm 24.12 nodes v(c1)={r[0]}/3, v(c2-c1)={r[1]}/3 (same reduction); "
          f"v(t1), v(t2) = {r[2]}/3, {r[3]}/3; divided differences v = {r[4]}/3, {r[5]}/3, {r[6]}/3 >= 0: integral")
# control: values of the same valuation that do not come from a polynomial in theta
vt = min(r[2] for r in res)
cvals = [fconst(0), fmul(fconst(7), pi), fmul(fconst(7), fmul(pi, fconst(2)))]
cvals = [fconst(0), fmul(pi, fmul(pi, fconst(1))), fmul(pi, fconst(1))]   # v = 2/3, 1/3
nodes = [fadd(gamma(theta, i), theta, -1) for i in range(3)]
d1 = [fmul(fadd(cvals[i], cvals[0], -1), finv(nodes[i])) for i in (1, 2)]
d2 = fmul(fadd(d1[1], d1[0], -1), finv(fadd(nodes[2], nodes[1], -1)))
check(vpi(d2) < 0, f"control: values pi^2, pi at nodes c1, c2 (each divisible by the node) give second divided "
      f"difference of valuation {vpi(d2)}/3 < 0, so integrality really uses the polynomial structure")

# ---------- (2) Lemma 24.13 CRT representative, p-adic ----------
p = 5; PM = 5**30
def poly_mulmod(a, b, D, mod):
    c = [0]*(len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i+j] = (c[i+j] + x*y) % mod
    return poly_rem(c, D, mod)
def poly_rem(c, D, mod):
    c = c[:]; dD = len(D) - 1  # D monic
    for i in range(len(c) - 1, dD - 1, -1):
        f = c[i]
        if f:
            for j in range(dD + 1): c[i - dD + j] = (c[i - dD + j] - f*D[j]) % mod
    return (c[:dD] + [0]*dD)[:dD]
def polymul(a, b, mod):
    c = [0]*(len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): c[i+j] = (c[i+j] + x*y) % mod
    return c
for trial, nodes in enumerate(([0, 5, 10], [0, 5, 5], [0, 25, 30, 5])):
    k = 4
    D = [1]
    for c in nodes:
        for _ in range(k): D = polymul(D, [(-c) % PM, 1], PM)
    # A(T) = sum a_n T^n with integral a_n (truncate at large n: T^n -> 0 in the quotient)
    an = [random.randrange(PM) for _ in range(400)]
    R = [0]*(len(D) - 1); Tn = [1]
    for n_, a in enumerate(an):
        R = [(r + a*t) % PM for r, t in zip(R, Tn + [0]*(len(R) - len(Tn)))]
        Tn = poly_mulmod(Tn, [0, 1], D, PM)
    # Tn after 400 steps should be divisible by a high power of 5
    vT = min((30 if x == 0 else next(e for e in range(31) if x % 5**(e+1))) for x in Tn)
    agree = True
    for c in nodes:
        h = random.randrange(1, PM) * 1 or 1
        while h % 5 == 0: h += 1
        # A(c + h X) mod X^k vs R(c + h X) mod X^k, both mod 5^(vT)
        def subst(coef):
            out = [0]*k; powr = [1] + [0]*(k-1); base = [c % PM, h % PM] + [0]*(k-2)
            for a in coef:
                out = [(o + a*q) % PM for o, q in zip(out, powr)]
                powr = polymul(powr, base, PM)[:k]
            return out
        mod = 5**vT
        agree &= all((x - y) % mod == 0 for x, y in zip(subst(an), subst(R)))
    check(agree and vT >= 20, f"Lemma 24.13 nodes {nodes} (k={k}{', coincident' if len(set(nodes)) < len(nodes) else ''}): "
          f"one representative of degree {len(D)-1} < k|C| reproduces every substitution mod X^k "
          f"(tail T^400 divisible by 5^{vT})")
# Pascal row: [X^{k-1}] W^j f, W = h(1+X): row entries h^j C(j,i) on f_{k-1-i}; times W^m shifts j -> j+m
h = 3; k = 6; f = [random.randrange(-9, 9) for _ in range(k)]
def ext(j, f):
    W = [h, h]; P = [1]
    for _ in range(j): P = [sum(P[a]*W[b-a] for a in range(len(P)) if 0 <= b-a < 2) for b in range(len(P)+1)]
    return sum(P[i]*f[k-1-i] for i in range(min(len(P), k)))
rows_ok = all(ext(j, f) == sum(h**j*math.comb(j, i)*f[k-1-i] for i in range(min(j, k-1)+1)) for j in range(12))
def times_W(m, f):
    W = [h, h]; P = f[:]
    for _ in range(m): P = [sum(P[a]*W[b-a] for a in range(len(P)) if 0 <= b-a < 2) for b in range(len(P)+1)]
    return P[:k]
shift_ok = all(ext(j, times_W(mm, f)) == ext(j + mm, f) for j in range(6) for mm in range(6))
check(rows_ok and shift_ok, "Lemma 24.13 Pascal rows: entries (h)^j C(j,i); multiplying the input by W^m gives row j+m")

# ---------- (3) Lemma 24.14: loss of rows H_p at T = X + p ----------
p = 7; PM = 7**40
def shift_series(a, k, p, mod, nterms):
    # coefficients of X^i, i<k, in sum a_l (X+p)^l
    return [sum(a[l]*math.comb(l, i)*p**(l-i) for l in range(i, nterms)) % mod for i in range(k)]
sharp_seen = False; all_ok = True
for trial in range(30):
    k = random.randrange(4, 12); n_ = 200
    # random integral matrix series (2x2) and integral truncated input
    A = [[[random.randrange(PM) for _ in range(n_)] for _ in range(2)] for _ in range(2)]
    u = [[random.randrange(PM) for _ in range(k)] for _ in range(2)]
    full = [[shift_series(A[r][c], k, p, PM, n_) for c in range(2)] for r in range(2)]
    trunc = [[shift_series(A[r][c], k, p, PM, k) for c in range(2)] for r in range(2)]
    def apply(M):
        return [[sum(M[r][c][j]*u[c][i-j] for c in range(2) for j in range(i+1)) % PM for i in range(k)] for r in range(2)]
    F, Tt = apply(full), apply(trunc)
    for Hp in range(1, k+1):
        for i in range(k - Hp):
            all_ok &= all((F[r][i] - Tt[r][i]) % p**Hp == 0 for r in range(2))
        # the tail at degree i is divisible by p^(k-i), so degree k - Hp also agrees (one row more than stated);
        # degree k - Hp + 1 generically does not
        i = k - Hp
        all_ok &= all((F[r][i] - Tt[r][i]) % p**Hp == 0 for r in range(2))
        if Hp >= 2:
            i = k - Hp + 1
            if any((F[r][i] - Tt[r][i]) % p**Hp for r in range(2)): sharp_seen = True
check(all_ok, "Lemma 24.14: A_<k(X+p) agrees with A(X+p) modulo p^Hp on output degrees < k - Hp (30 random "
      "integral 2x2 series, all Hp <= k); in fact also at degree k - Hp, so the stated loss is one row generous")
check(sharp_seen, "control: at output degree k - Hp + 1 the agreement fails, so the loss of Hp rows is sharp up to that one row")

# ---------- (4) Def 24.10 block elimination and padding rows ----------
P = 101
def rk(Mx):
    Mx = [r[:] for r in Mx]; r = 0
    for c in range(len(Mx[0])):
        pv = next((i for i in range(r, len(Mx)) if Mx[i][c] % P), None)
        if pv is None: continue
        Mx[r], Mx[pv] = Mx[pv], Mx[r]; inv = pow(Mx[r][c], P-2, P)
        Mx[r] = [x*inv % P for x in Mx[r]]
        for i in range(len(Mx)):
            if i != r and Mx[i][c]:
                f_ = Mx[i][c]; Mx[i] = [(a - f_*b) % P for a, b in zip(Mx[i], Mx[r])]
        r += 1
    return r
def mm(X, Y): return [[sum(X[i][t]*Y[t][j] for t in range(len(Y))) % P for j in range(len(Y[0]))] for i in range(len(X))]
def inv(X):
    n = len(X); Mx = [X[i][:] + [int(i == j) for j in range(n)] for i in range(n)]
    for c in range(n):
        pv = next(i for i in range(c, n) if Mx[i][c] % P)
        Mx[c], Mx[pv] = Mx[pv], Mx[c]; iv = pow(Mx[c][c], P-2, P); Mx[c] = [x*iv % P for x in Mx[c]]
        for i in range(n):
            if i != c and Mx[i][c]:
                f_ = Mx[i][c]; Mx[i] = [(a - f_*b) % P for a, b in zip(Mx[i], Mx[c])]
    return [r[n:] for r in Mx]
good = True; padbound = True
for trial in range(40):
    n_, a_ = random.randrange(3, 8), random.randrange(1, 6)
    while True:
        U = [[random.randrange(P) for _ in range(n_)] for _ in range(n_)]
        if rk(U) == n_: break
    V = [[random.randrange(P) for _ in range(n_)] for _ in range(a_)]
    Bm = [[random.randrange(P) for _ in range(a_)] for _ in range(n_)]
    Am = [[random.randrange(P) for _ in range(a_)] for _ in range(a_)]
    big = [U[i] + Bm[i] for i in range(n_)] + [[(-x) % P for x in V[i]] + Am[i] for i in range(a_)]
    S = [[(Am[i][j] + mm(mm(V, inv(U)), Bm)[i][j]) % P for j in range(a_)] for i in range(a_)]
    good &= rk(big) - rk(U) == rk(S)
    # padded pivot: zero out z rows of U (padding), completion replaces them; rank of block changes <= z
    z = random.randrange(1, n_)
    Upad = [r[:] if i >= z else [0]*n_ for i, r in enumerate(U)]
    bigpad = [Upad[i] + Bm[i] for i in range(n_)] + [[(-x) % P for x in V[i]] + Am[i] for i in range(a_)]
    padbound &= abs(rk(bigpad) - rk(big)) <= z
check(good, "Def 24.10: rk[[U, B], [-V, A]] - rk U = rk(A + V U^-1 B) (40 random cases over F_101)")
check(padbound, "replacing z padding rows of the pivot changes the rank of the block matrix by at most z")

# ---------- (5) Prop 24.9 set-up ----------
okc = True; worst = 0
for g in (1, 2, 3):
    for h0 in (1, 2, 5):
        e = math.factorial(g)*h0            # e = H^g = g! h0(H)
        for J in range(g+2, 40):
            Ncols = e*J**g // math.factorial(g)
            okc &= (e*J**g) % math.factorial(g) == 0
            Mdy = 1 << math.ceil(math.log2(J**(g+2)))
            copies = Mdy // Ncols
            unused = (Mdy - copies*Ncols)/Mdy
            worst = max(worst, unused*J*J/(e/math.factorial(g)))
check(okc and worst <= 1.0, f"Prop 24.9 set-up: N/d^2g = eJ^g/g! integral; unused fraction <= (e/g!)/J^2 "
      f"(worst ratio {worst:.3f})")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
