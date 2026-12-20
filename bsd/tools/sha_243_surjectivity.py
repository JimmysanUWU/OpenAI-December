#!/usr/bin/env python3
"""Round 84: Sha paper Lemma 24.3 (surjectivity of evaluation on the torsion grid) on actual
elliptic curves over F_p, Lemma 24.5 (height of the frame, scalar Minkowski), Lemma 24.7
(denominators after truncation), with controls.

g = 1, d = 2, H = O(e*O).  Then [2]^*H^J = O(eJ * sum_{T in E[2]} T), N = 4eJ sections, and the
packet at each grid point t+T is the jet of order < e(J-1).  The lemma says the 4e(J-1) x 4eJ
evaluation matrix has full row rank for every t.  Control: with e*J coefficients (no "-g" margin)
the rank drops exactly when 4eJ*t = O, because the kernel is L of a degree-0 divisor whose sum in
the group is -4eJ*t.
"""
import itertools, math, random, sys
from fractions import Fraction

random.seed(84)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg)
    ok = ok and c

# ---------- curve y^2 = x(x-1)(x-lam) over F_p ----------
def curve_points(p, A):
    a1, a2, a3 = A
    sq = {}
    for y in range(p):
        sq.setdefault(y*y % p, []).append(y)
    pts = [None]
    for x in range(p):
        r = (x-a1)*(x-a2)*(x-a3) % p
        for y in sq.get(r, []):
            pts.append((x, y))
    return pts

def add(P, Q, p, A):
    # y^2 = x^3 + c2 x^2 + c1 x + c0 with roots A
    a1, a2, a3 = A
    c2 = (-(a1+a2+a3)) % p
    if P is None: return Q
    if Q is None: return P
    x1, y1 = P; x2, y2 = Q
    if x1 == x2 and (y1 + y2) % p == 0: return None
    if P == Q:
        c1 = (a1*a2 + a1*a3 + a2*a3) % p
        l = (3*x1*x1 + 2*c2*x1 + c1) * pow(2*y1, p-2, p) % p
    else:
        l = (y2 - y1) * pow(x2 - x1, p-2, p) % p
    x3 = (l*l - c2 - x1 - x2) % p
    y3 = (l*(x1 - x3) - y1) % p
    return (x3, y3)

def mul(k, P, p, A):
    R = None
    Q = P
    while k:
        if k & 1: R = add(R, Q, p, A)
        Q = add(Q, Q, p, A); k >>= 1
    return R

def order(P, p, A, n):
    for k in range(1, n+1):
        if n % k == 0 and mul(k, P, p, A) is None:
            return k

# ---------- power series mod p, truncated at length L ----------
def smul(a, b, p, L):
    c = [0]*L
    for i, ai in enumerate(a[:L]):
        if ai:
            for j, bj in enumerate(b[:L-i]):
                c[i+j] = (c[i+j] + ai*bj) % p
    return c
def sinv(a, p, L):
    inv0 = pow(a[0], p-2, p)
    b = [0]*L; b[0] = inv0
    for k in range(1, L):
        s = sum(a[i]*b[k-i] for i in range(1, min(k, len(a)-1)+1)) % p
        b[k] = (-s*inv0) % p
    return b
def spow(a, n, p, L):
    if n < 0: a, n = sinv(a, p, L), -n
    r = [1] + [0]*(L-1)
    base = a[:L] + [0]*(L - len(a[:L]))
    while n:
        if n & 1: r = smul(r, base, p, L)
        base = smul(base, base, p, L); n >>= 1
    return r
def ssqrt(g, y0, p, L):
    y = [0]*L; y[0] = y0
    inv = pow(2*y0, p-2, p)
    for k in range(1, L):
        s = sum(y[i]*y[k-i] for i in range(1, k)) % p
        y[k] = ((g[k] if k < len(g) else 0) - s) * inv % p
    return y

def rank_mod_p(M, p):
    M = [row[:] for row in M]
    r = 0; cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = None
        for i in range(r, len(M)):
            if M[i][c] % p: piv = i; break
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        inv = pow(M[r][c], p-2, p)
        M[r] = [v*inv % p for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(vi - f*vr) % p for vi, vr in zip(M[i], M[r])]
        r += 1
    return r

def candidates(m):
    """functions y^b prod (x-a_i)^{n_i} with poles <= m at each 2-torsion point"""
    out = []
    R = range(-m, m+1)
    for b in (0, 1):
        for n in itertools.product(R, repeat=3):
            if all(2*ni + b >= -m for ni in n) and -2*sum(n) - 3*b >= -m:
                out.append((b, n))
    return out

def jets(funcs, P, p, A, L):
    x0, y0 = P
    g = smul(smul([(x0-A[0]) % p, 1], [(x0-A[1]) % p, 1], p, L), [(x0-A[2]) % p, 1], p, L)
    y = ssqrt(g, y0, p, L)
    lin = [[(x0-a) % p, 1] for a in A]
    cache = {}
    rows = []
    for b, n in funcs:
        s = [1] + [0]*(L-1)
        for i in range(3):
            key = (i, n[i])
            if key not in cache: cache[key] = spow(lin[i], n[i], p, L)
            s = smul(s, cache[key], p, L)
        if b: s = smul(s, y, p, L)
        rows.append(s)
    return rows  # rows indexed by function, columns by coefficient

def find_curve():
    for p in range(31, 400):
        if any(p % q == 0 for q in range(2, int(p**.5)+1)): continue
        for lam in range(2, p-1):
            A = (0, 1, lam)
            pts = curve_points(p, A)
            n = len(pts)
            P4 = [P for P in pts if P is not None and order(P, p, A, n) == 4]
            P3 = [P for P in pts if P is not None and order(P, p, A, n) == 3]
            P5 = [P for P in pts if P is not None and order(P, p, A, n) == 5]
            if P4 and P3 and P5 and n >= 40:
                return p, A, pts, P4[0], P3[0], P5[0]
    raise SystemExit("no curve")

p, A, pts, t4, t3, t5 = find_curve()
n = len(pts)
T = [None, (A[0], 0), (A[1], 0), (A[2], 0)]
print(f"curve y^2 = x(x-1)(x-{A[2]}) over F_{p}, #E = {n}; points of order 4,3,5: {t4}, {t3}, {t5}")

def eval_matrix(e, J, t, K):
    m = e*J
    funcs = candidates(m)
    grid = [add(t, Ti, p, A) for Ti in T]
    assert all(P is not None and P[1] != 0 for P in grid)
    # span dimension: jets of order 4m+1 at a generic point determine a section of degree 4m
    gen = [P for P in pts if P is not None and P[1] and P not in grid][7]
    span = rank_mod_p(jets(funcs, gen, p, A, 4*m + 1), p)
    cols = []
    for P in grid:
        cols.append(jets(funcs, P, p, A, K))
    # matrix rows = (grid point, coefficient), columns = functions; rank via transpose
    M = [sum((c[f] for c in cols), []) for f in range(len(funcs))]
    return span, rank_mod_p(M, p)

generic = [P for P in pts if P is not None and order(P, p, A, n) > 40]
tg = generic[0] if generic else max((P for P in pts if P is not None), key=lambda P: order(P, p, A, n))
print("generic t of order", order(tg, p, A, n))

# 1. surjectivity with the paper's packet size e(J-1)
for e in (1, 2, 3):
    for J in (2, 3, 4):
        for t in (tg, t3, t4, t5):
            span, r = eval_matrix(e, J, t, e*(J-1))
            check(span == 4*e*J and r == 4*e*(J-1),
                  f"Lemma 24.3, e={e} J={J} t of order {order(t,p,A,n)}: N = {span} = 4eJ, rank {r} = m = 4e(J-1)")

# 2. control: full jets of order eJ (packet without the -g margin); rank 4eJ - 1 iff 4eJ t = O
for e, J in ((1, 2), (1, 3), (2, 2), (1, 5)):
    for t in (tg, t3, t4, t5):
        span, r = eval_matrix(e, J, t, e*J)
        kills = mul(4*e*J, t, p, A) is None
        expect = 4*e*J - (1 if kills else 0)
        check(r == expect, f"control e={e} J={J}, ord t={order(t,p,A,n)}: rank {r} (4eJ t = O: {kills}), "
                           f"so the margin J-g is needed for 'every t'")

# ---------- 3. Lemma 24.5: sum_v n_v log(1/rho_v) = d^2 hhat_H(t) + O(1) on y^2 = x^3 + 17 ----------
def qadd(P, Q):
    if P is None: return Q
    if Q is None: return P
    (x1, y1), (x2, y2) = P, Q
    if x1 == x2 and y1 == -y2: return None
    l = (3*x1*x1/(2*y1)) if P == Q else (y2 - y1)/(x2 - x1)
    x3 = l*l - x1 - x2
    return (x3, l*(x1 - x3) - y1)
P = (Fraction(-2), Fraction(3))
pts_d = {}
Q = None
for d in range(1, 65):
    Q = qadd(Q, P)
    pts_d[d] = Q
def proj(Q):
    x, y = Q
    c = x.denominator
    c = math.isqrt(c); assert c*c == x.denominator and y.denominator == c**3
    X, Y, Z = x.numerator*c, y.numerator, c**3
    g = math.gcd(math.gcd(X, Y), Z); return X//g, Y//g, Z//g
def logabs(n):
    n = abs(n)
    return math.log(n) if n.bit_length() < 1000 else (n.bit_length() - 1000)*math.log(2) + math.log(n >> (n.bit_length()-1000))
def frame_sum(Q):
    X, Y, Z = proj(Q)
    b = X + Y + Z          # a fixed section of H = O(3O), nonzero at these points
    assert b != 0
    # finite places: primitive integer vector, b integral, so log max(1, max|.|_p/|b|_p) = -log|b|_p;
    # these sum to log|b|_inf by the product formula; the archimedean term is log max(1, M/|b|).
    M = max(logabs(X), logabs(Y), logabs(Z))
    return max(0.0, M - logabs(b)) + logabs(b)
hh = frame_sum(pts_d[64]) / 64**2
diffs = [frame_sum(pts_d[d]) - d*d*hh for d in range(1, 65)]
check(max(abs(v) for v in diffs) < 3.0,
      f"Lemma 24.5 height identity on y^2=x^3+17, P=(-2,3): hhat_3O ~ {hh:.6f}; "
      f"sum_v n_v log(1/rho_v) - d^2 hhat in [{min(diffs):.3f}, {max(diffs):.3f}] for d <= 64")

# ---------- 4. scalar Minkowski over a field with two real places and class number 2 ----------
# K = Q(sqrt 10), O_K = Z[w], w = sqrt 10.  Ideal I with norm N(I); want a in I, a != 0 with
# |a|_v <= exp(B - lambda_v + C_K) at both real places, B = sum n_v lambda_v (n_v = 1/2).
D10 = 10
def ideals_of_norm(q):
    """ideals of prime norm q (split) as (q, w - r), r^2 = 10 mod q, plus principal (k)"""
    return [(q, r) for r in range(q) if (r*r - D10) % q == 0]
def in_ideal(a, b, I):
    q, r = I      # ideal q Z + (w - r) Z ; a + b w in I iff a + b r = 0 mod q
    return (a + b*r) % q == 0
cK = math.sqrt(4*D10)       # Minkowski for the box: R1 R2 >= covolume = N(I) sqrt(disc), disc = 40
CK = 0.5*math.log(cK)
worst = 0; ntest = 0; nonprin = 0
primes = [q for q in range(3, 400) if all(q % s for s in range(2, int(q**.5)+1)) and ideals_of_norm(q)]
for q in primes:
    for I in ideals_of_norm(q):
        # is I principal?  exists a + b w with a^2 - 10 b^2 = +-q
        prin = any(math.isqrt(abs(10*b*b + s*q))**2 == abs(10*b*b + s*q) for b in range(0, 200) for s in (1, -1)
                   if 10*b*b + s*q >= 0)
        nonprin += not prin
        for trial in range(3):
            l1 = random.uniform(0, 4); l2 = random.uniform(0, 4)
            B = 0.5*math.log(q) + 0.5*l1 + 0.5*l2          # finite lambda: n_p lambda_p = log N(p)/[K:Q]
            R1 = math.exp(B - l1 + CK); R2 = math.exp(B - l2 + CK)
            # search a + b sqrt10 with |a + b s| <= R1, |a - b s| <= R2
            s = math.sqrt(D10); found = None
            bmax = int((R1 + R2)/(2*s)) + 1
            for b in range(-bmax, bmax+1):
                lo = math.ceil(-R1 - b*s); hi = math.floor(R1 - b*s)
                for a in range(lo, hi+1):
                    if (a or b) and abs(a - b*s) <= R2 and in_ideal(a, b, I):
                        found = (a, b); break
                if found: break
            ntest += 1
            if found is None: worst += 1
check(ntest > 100 and nonprin > 5 and worst == 0,
      f"scalar Minkowski over Q(sqrt10) (two real places, class number 2): {ntest} boxes, {nonprin} non-principal "
      f"ideals, a nonzero a in I always found with C_K = (1/2)log sqrt(disc)")
# control: shrink the boxes by e^{-1} at one place and the area bound fails for some ideal
fails = 0
for q in primes[:40]:
    for I in ideals_of_norm(q):
        R1 = math.exp(0.5*math.log(q) - 1.2); R2 = math.exp(0.5*math.log(q) - 1.2)
        s = math.sqrt(D10); hit = False
        for b in range(-int((R1+R2)/(2*s))-1, int((R1+R2)/(2*s))+2):
            for a in range(math.ceil(-R1 - b*s), math.floor(R1 - b*s)+1):
                if (a or b) and abs(a - b*s) <= R2 and in_ideal(a, b, I): hit = True
        fails += not hit
check(fails > 0, f"control: with boxes of area below N(I) ({fails} ideals) no element exists, so C_K is needed")

# ---------- 5. Lemma 24.7: denominators of u(delta(Y) + xi(X)) are p-powers of size O(J + k) ----------
# formal group law of y^2 = x^3 + 17 in t = -x/y; integral (Weierstrass, a_i in Z).  Rescaled parameter
# u = q t (q = 3): F_u(Y, Z) = q F(Y/q, Z/q), coefficient of degree n gets q^{1-n}: denominators q^{n-1}.
NN = 12
# w(t) = t^3 (1 + ...) from w = t^3 + a6 w^3 (a1=a2=a3=a4=0, a6 = 17)
w = [Fraction(0)]*(3*NN)
w[3] = Fraction(1)
for it in range(NN):
    w3 = [Fraction(0)]*(3*NN)
    # compute w^3
    sq = [sum(w[i]*w[k-i] for i in range(k+1)) for k in range(3*NN)]
    cu = [sum(sq[i]*w[k-i] for i in range(k+1)) for k in range(3*NN)]
    neww = [Fraction(0)]*(3*NN); neww[3] = Fraction(1)
    for k in range(3*NN): neww[k] += 17*cu[k]
    w = neww
# formal group law via the invariant differential / logarithm: log(t) = int omega, omega = dt (1 + ...)
# for a1=a3=0: omega = dx/(2y) = (1 + 2 a2 t^2 + ... ); use log coefficients from x = t/w, y = -1/w
L = 3*NN
inv_w = None
# x(t) = t / w(t) = t^{-2} * (1/(1 + 17 w^3 / t^3 ...)) -- compute series of w/t^3
u_ser = [w[k+3] for k in range(L-3)]             # w/t^3
inv_u = [Fraction(0)]*(L-3); inv_u[0] = Fraction(1)
for k in range(1, L-3):
    inv_u[k] = -sum(u_ser[i]*inv_u[k-i] for i in range(1, k+1))
# x = t^{-2} inv_u, y = -t^{-3} inv_u ; omega = dx/(2y) ; dx/dt = sum (k-2) inv_u[k] t^{k-3}
# dx/(2y) = (sum (k-2) c_k t^{k-3}) / (-2 t^{-3} sum c_k t^k) = -(1/2) (sum (k-2) c_k t^k) / (sum c_k t^k)
num = [Fraction(k-2)*inv_u[k] for k in range(L-3)]
den_inv = u_ser  # 1/inv_u = u_ser
omega = [-Fraction(1, 2)*sum(num[i]*den_inv[k-i] for i in range(k+1)) for k in range(L-3)]
check(omega[0] == 1 and all(c.denominator == 1 for c in omega[:20]),
      "invariant differential of y^2=x^3+17 in t=-x/y is integral (omega = (1 + ...) dt)")
logc = [Fraction(0)] + [omega[k-1]/k for k in range(1, len(omega)+1)]
# F(Y,Z) = exp(log Y + log Z); compute exp = inverse of log, then F coefficients, check integrality
def ser_comp_inverse(f, n):
    g = [Fraction(0), Fraction(1)] + [Fraction(0)]*(n-2)
    for k in range(2, n):
        # coefficient of t^k in f(g(t)) must vanish
        pw = [Fraction(1)] + [Fraction(0)]*(n-1)
        tot = Fraction(0)
        for j in range(1, n):
            pw = [sum(pw[i]*g[m-i] for i in range(m+1)) for m in range(n)]
            if j < len(f): tot += f[j]*pw[k]
        g[k] -= tot
    return g
n2 = 14
expc = ser_comp_inverse(logc, n2)
# F(Y,Z) coefficients up to total degree n2-1
from collections import defaultdict
def bi_mul(A_, B_, n):
    C = defaultdict(Fraction)
    for (i, j), a in A_.items():
        for (k, l), b in B_.items():
            if i+j+k+l < n: C[(i+k, j+l)] += a*b
    return C
S = defaultdict(Fraction)
for k in range(1, n2):
    S[(k, 0)] += logc[k] if k < len(logc) else 0
    S[(0, k)] += logc[k] if k < len(logc) else 0
F = defaultdict(Fraction); pw = {(0, 0): Fraction(1)}
for j in range(1, n2):
    pw = bi_mul(pw, S, n2)
    for key, v in pw.items(): F[key] += expc[j]*v
F = {k: v for k, v in F.items() if v != 0}
check(all(v.denominator == 1 for v in F.values()) and F.get((1, 0)) == 1 and F.get((0, 1)) == 1,
      f"formal group law F(Y,Z) of y^2=x^3+17 has integer coefficients to degree {n2-1} ({len(F)} terms): "
      f"substitution integral at every place for the integral parameter")
q = 3
Fu = {k: v * Fraction(q)**(1 - k[0] - k[1]) for k, v in F.items()}
worst_ratio = max((math.log(v.denominator)/math.log(q))/(k[0]+k[1]) for k, v in Fu.items() if v.denominator > 1)
check(all(v.denominator in (1,) or all(pp == q for pp in [q]) and v.denominator % q == 0 and
          q**(k[0]+k[1]-1) % v.denominator == 0 for k, v in Fu.items()) and worst_ratio < 1,
      f"rescaled parameter u = {q}t: denominators are powers of {q} with exponent <= degree - 1 "
      f"(max exponent/degree {worst_ratio:.3f}), i.e. log size O(J + k) from a fixed finite set of primes")
# control: the formal logarithm (a non-etale-algebraic parameter) has denominators at every prime
dens = set()
for k in range(1, len(logc)):
    if logc[k] != 0:
        dd = logc[k].denominator
        for pr in range(2, 40):
            if dd % pr == 0 and all(pr % s for s in range(2, pr)): dens.add(pr)
check(len(dens) >= 4, f"control: the formal logarithm has denominators at primes {sorted(dens)}, so Lemma 24.7 "
                      f"needs u etale algebraic (Def 24.1 takes etale parameters), not a logarithmic coordinate")

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
