"""Round 154: checks for PS section 6.1, selection of independent coordinates
and analytic sections (main.tex L3023-3189).

1. Small value forces a close root (exact p-adic, roots of any size):
   min |u - alpha| <= |u| (|P(u)| / (|l| min(1,|u|)^d))^(1/d). Control: without the
   leading coefficient bound a tiny value need not give a close root.
2. Root sizes at every place (Fujiwara at infinity, Newton polygon at p) and
   h(alpha) <= log||P|| + log 2 for irreducible quadratics and cubics.
3. Liouville separation in the compositum (sqrt n1, sqrt n2 in Z_7, both places)
   and the scale comparison 3 eps < 1 - 2 eps at eps = 1/8 (control eps = 1/5).
4. Gelfond's factor inequality with an O(deg P) loss, in one and two variables.
   Control: (x+1)^n (x-1)^n loses n log 2, so the O(deg) term cannot be dropped.
5. One factor keeps the small value (exact p-adic): min_i |F_i(x)| <= (|P(x)|/|c|_p)^(1/#).
6. Resultant identity |Res(P,P')| = |l|^(m-1) prod |P'(beta)| (exact Sylvester
   determinant, split integer polynomials, absolute value and 5-adic valuation), and
   the reciprocal bound for one derivative.
7. Newton contraction in the Tate algebra (exact 5-adic series): with M = 5^s and
   R0 = 5^-r, M^2 R0^(1/2) < 1 gives a fixed point with T(0)=0, norm <= R0^(1/2), and
   variation on a smaller disk scaled by (radius/R0). Control: r < 2s, branch point
   inside the disk, the formal root has coefficients growing with the degree, so it is
   not an element of the Tate algebra.
8. Elimination: char poly of multiplication by f in Q(A)[T]/(P) kills f at every root;
   l^k times the k-th power of the companion matrix is integral; surviving constant
   coefficient is small when the root y is small and nonzero.
"""
import math, random, itertools
from fractions import Fraction as Fr
import numpy as np

P5 = 5

def vp(x, p):
    x = Fr(x)
    if x == 0: return math.inf
    n, d, v = x.numerator, x.denominator, 0
    while n % p == 0: n //= p; v += 1
    while d % p == 0: d //= p; v -= 1
    return v

def absp(x, p):
    v = vp(x, p)
    return 0.0 if v == math.inf else float(p) ** (-v)

def pmul(a, b):
    r = [Fr(0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r

def peval(c, x):
    s = Fr(0)
    for co in reversed(c): s = s * x + co
    return s

def rand_frac(rng, p):
    k = rng.choice([-2, -1, 0, 0, 0, 1, 2])
    n = rng.randint(1, 30)
    while n % p == 0: n = rng.randint(1, 30)
    return Fr(n * rng.choice([1, -1])) * Fr(p) ** k

def check1(rng):
    p = 5; bad = 0; tests = 0
    for _ in range(3000):
        d = rng.randint(1, 5)
        roots = [rand_frac(rng, p) for _ in range(d)]
        poly = [Fr(1)]
        for a in roots: poly = pmul(poly, [-a, Fr(1)])
        # scale to a primitive integer polynomial
        den = 1
        for c in poly: den = den * c.denominator // math.gcd(den, c.denominator)
        ip = [int(c * den) for c in poly]
        g = 0
        for c in ip: g = math.gcd(g, c)
        ip = [c // g for c in ip]
        l = ip[-1]
        # gauss norm of a primitive integer polynomial is 1: |l| prod max(1,|alpha|) = 1
        lhs = absp(l, p) * math.prod(max(1.0, absp(a, p)) for a in roots)
        if abs(lhs - 1.0) > 1e-9: bad += 1
        u = roots[0] + rand_frac(rng, p) * Fr(p) ** rng.randint(0, 6)
        if u == 0: continue
        Pu = absp(peval([Fr(c) for c in ip], u), p)
        if Pu == 0: continue
        tests += 1
        uu = absp(u, p)
        bound = uu * (Pu / (absp(l, p) * min(1.0, uu) ** d)) ** (1.0 / d)
        md = min(absp(u - a, p) for a in roots)
        if md > bound * (1 + 1e-9): bad += 1
    # control: P = p^N (T - v) with |u - v| = 1: |P(u)| = p^-N tiny, no close root
    ctrl = 0
    for N in range(5, 25):
        v = Fr(1); u = Fr(2)
        Pu = absp(Fr(p) ** N * (u - v), p)
        if Pu <= p ** (-N) and absp(u - v, p) == 1.0: ctrl += 1
    return bad == 0 and tests > 2000 and ctrl == 20, (tests, bad, ctrl)

def mahler(ip):
    r = np.roots(ip[::-1])
    return abs(ip[-1]) * np.prod([max(1.0, abs(z)) for z in r]), r

def check2(rng):
    bad = 0; n = 0; worst = -9
    for _ in range(4000):
        d = rng.choice([2, 3])
        ip = [rng.randint(-50, 50) for _ in range(d + 1)]
        if ip[-1] == 0 or ip[0] == 0: continue
        g = 0
        for c in ip: g = math.gcd(g, c)
        if g != 1: continue
        # irreducibility over Q: no rational root (deg 2, 3)
        a0, an = ip[0], ip[-1]
        def divs(x): return [k for k in range(1, abs(x) + 1) if x % k == 0]
        rat = False
        for s in divs(a0):
            for t in divs(an):
                for sg in (1, -1):
                    if peval([Fr(c) for c in ip], Fr(sg * s, t)) == 0: rat = True
        if rat: continue
        n += 1
        M, r = mahler(ip)
        h = math.log(M) / d
        H = math.log(max(abs(c) for c in ip))
        worst = max(worst, h - H - math.log(2))
        if h > H + math.log(2) + 1e-9: bad += 1
        if M > math.sqrt(sum(c * c for c in ip)) * (1 + 1e-9): bad += 1
        # Fujiwara at infinity
        fb = 2 * max(abs(ip[d - i] / ip[d]) ** (1.0 / i) for i in range(1, d + 1))
        if max(abs(z) for z in r) > fb * (1 + 1e-9): bad += 1
    # p-adic root sizes: Newton polygon bound for rational roots of split polys
    p = 5
    for _ in range(2000):
        roots = [rand_frac(rng, p) for _ in range(rng.randint(1, 4))]
        poly = [Fr(1)]
        for a in roots: poly = pmul(poly, [-a, Fr(1)])
        d = len(roots)
        nb = max(absp(poly[d - i] / poly[d], p) ** (1.0 / i) for i in range(1, d + 1))
        if max(absp(a, p) for a in roots) > nb * (1 + 1e-9): bad += 1
    return bad == 0 and n > 1500, (n, bad, round(worst, 3))

def sqrt_mod(nv, p, N):
    # Hensel lift of a square root of nv in Z_p, nv a nonzero square residue, p odd
    x = next(k for k in range(1, p) if (k * k - nv) % p == 0)
    mod = p
    for _ in range(N):
        mod *= p
        x = (x - (x * x - nv) * pow(2 * x, -1, mod)) % mod
    return x, mod

def check3():
    p = 7; N = 40; bad = 0; cnt = 0; ctrl_ok = 0
    res = [k for k in range(2, 200) if pow(k, (p - 1) // 2, p) == 1 and k % p and int(math.isqrt(k)) ** 2 != k]
    for n1, n2 in itertools.combinations(res[:25], 2):
        if n1 * n2 == int(math.isqrt(n1 * n2)) ** 2: continue  # same quadratic field: degree 2 case, skip
        x1, mod = sqrt_mod(n1, p, N)
        x2, _ = sqrt_mod(n2, p, N)
        for s in (1, -1):
            diff = (x1 - s * x2) % mod
            v = 0
            while diff % p == 0 and v < N: diff //= p; v += 1
            if v >= N: bad += 1; continue
            h1, h2 = 0.5 * math.log(n1), 0.5 * math.log(n2)
            lb = math.exp(-4 * (h1 + h2 + math.log(2)))
            if p ** (-v) < lb: bad += 1
            # archimedean
            if abs(math.sqrt(n1) - s * math.sqrt(n2)) < lb: bad += 1
            cnt += 1
    # scale comparison: separation exp(-C K^{3e}) vs closeness exp(-K^{1-2e}/2)
    e = Fr(1, 8)
    ok_exp = 3 * e < 1 - 2 * e
    # with C = 10 the dyadic K beyond which 2 closeness < separation
    K0 = next(2 ** j for j in range(1, 200) if 0.5 * (2 ** j) ** 0.75 - math.log(2) > 10 * (2 ** (j + 1)) ** 0.375 * 3)
    e2 = Fr(1, 5)
    ctrl = not (3 * e2 < 1 - 2 * e2)
    return bad == 0 and cnt > 300 and ok_exp and ctrl, (cnt, bad, K0)

def pmul_int(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i + j] += x * y
    return r

def check4(rng):
    worst1 = 0.0; worst2 = 0.0; bad = 0
    for _ in range(1500):
        k = rng.randint(2, 6)
        fs = [[rng.randint(-9, 9) for _ in range(rng.randint(2, 5))] for _ in range(k)]
        fs = [f for f in fs if f[-1] != 0 and any(f)]
        if len(fs) < 2: continue
        P = [1]
        for f in fs: P = pmul_int(P, f)
        d = len(P) - 1
        ex = sum(math.log(max(abs(c) for c in f)) for f in fs) - math.log(max(abs(c) for c in P))
        worst1 = max(worst1, ex / d)
        if ex > d * math.log(2) + 0.5 * math.log(d + 1) + 1e-9: bad += 1
    for _ in range(400):
        k = rng.randint(2, 4)
        fs = []
        for _ in range(k):
            nr, nc = rng.randint(2, 3), rng.randint(2, 3)
            fs.append(np.array([[rng.randint(-5, 5) for _ in range(nc)] for _ in range(nr)], dtype=object))
        fs = [f for f in fs if np.any(f != 0)]
        if len(fs) < 2: continue
        P = fs[0]
        for f in fs[1:]:
            a, b = P, f
            R = np.zeros((a.shape[0] + b.shape[0] - 1, a.shape[1] + b.shape[1] - 1), dtype=object)
            for i in range(a.shape[0]):
                for j in range(a.shape[1]):
                    R[i:i + b.shape[0], j:j + b.shape[1]] += a[i, j] * b
            P = R
        dtot = (P.shape[0] - 1) + (P.shape[1] - 1)
        mx = max(abs(int(c)) for c in P.flat)
        ex = sum(math.log(max(abs(int(c)) for c in f.flat)) for f in fs) - math.log(mx)
        worst2 = max(worst2, ex / dtot)
        if ex > dtot * math.log(2) + math.log(P.size) + 1e-9: bad += 1
    # control: (x+1)^n (x-1)^n
    ctrl = []
    for n in (10, 20, 40, 80):
        F = [1]
        G = [1]
        for _ in range(n): F = pmul_int(F, [1, 1]); G = pmul_int(G, [-1, 1])
        P = pmul_int(F, G)
        ex = math.log(max(F)) + math.log(max(abs(c) for c in G)) - math.log(max(abs(c) for c in P))
        ctrl.append(ex / n)
    lin = all(abs(c - math.log(2)) < 0.15 for c in ctrl[1:])
    return bad == 0 and lin, (round(worst1, 3), round(worst2, 3), [round(c, 3) for c in ctrl])

def check5(rng):
    p = 5; bad = 0
    for _ in range(2000):
        k = rng.randint(2, 5)
        fs = [[rng.randint(-20, 20) for _ in range(rng.randint(2, 4))] for _ in range(k)]
        fs = [f for f in fs if f[-1] != 0]
        if not fs: continue
        c = rng.choice([1, 5, 25, 3, 125])
        x = Fr(rng.randint(-10 ** 6, 10 ** 6))
        vals = [absp(peval([Fr(a) for a in f], x), p) for f in fs]
        Pv = absp(c, p) * math.prod(vals)
        if Pv == 0: continue
        # each |F_i(x)|_p <= 1 (integer coefficients, x integral), so the min factor:
        if min(vals) > (Pv / absp(c, p)) ** (1.0 / len(fs)) * (1 + 1e-9): bad += 1
        if -math.log(absp(c, p)) > math.log(c) + 1e-12: bad += 1
    return bad == 0, bad

def det_int(M):
    M = [row[:] for row in M]; n = len(M); sign = 1; prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            sw = next((i for i in range(k + 1, n) if M[i][k] != 0), None)
            if sw is None: return 0
            M[k], M[sw] = M[sw], M[k]; sign = -sign
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                M[i][j] = (M[i][j] * M[k][k] - M[i][k] * M[k][j]) // prev
        prev = M[k][k]
    return sign * M[n - 1][n - 1]

def sylvester(f, g):
    # f, g coefficient lists low to high
    m, n = len(f) - 1, len(g) - 1
    rows = []
    for i in range(n): rows.append([0] * i + f[::-1] + [0] * (n - 1 - i))
    for i in range(m): rows.append([0] * i + g[::-1] + [0] * (m - 1 - i))
    return det_int(rows)

def check6(rng):
    bad = 0; n = 0
    for _ in range(600):
        m = rng.randint(2, 5)
        rs = rng.sample(range(-30, 31), m)
        l = rng.choice([1, 2, 3, 5, 10, 25, 7])
        P = [l]
        for r in rs: P = pmul_int(P, [-r, 1])
        dP = [i * P[i] for i in range(1, len(P))]
        R = sylvester(P, dP)
        der = [l * math.prod(r - s for s in rs if s != r) for r in rs]
        rhs = l ** (m - 1) * math.prod(der)
        if abs(R) != abs(rhs): bad += 1
        if vp(R, P5) != vp(rhs, P5): bad += 1
        # reciprocal of one derivative: 1/|P'(b1)| = |l|^{m-1} prod_{others}|P'(b)| / |Res|
        for i in range(m):
            others = math.prod(der[j] for j in range(m) if j != i)
            if Fr(1, abs(der[i])) != Fr(abs(l) ** (m - 1) * abs(others), abs(R)): bad += 1
        n += 1
    return bad == 0 and n == 600, (n, bad)

# 7. Newton contraction over Q_5 in a Tate algebra, exact series in A' (A = 5^r A').
def ser_mul(a, b, D):
    r = [Fr(0)] * (D + 1)
    for i, x in enumerate(a):
        if x == 0: continue
        for j in range(0, D + 1 - i):
            if b[j]: r[i + j] += x * b[j]
    return r

def newton(Pcoef, s, r, D, iters):
    """Pcoef[(i,k)] coefficient of A^i T^k; derivative at (0,0) is 5^s (unit part 1).
    Returns list of iterates T_n(A') as series in A' truncated at degree D."""
    dT0 = Pcoef[(0, 1)]
    T = [Fr(0)] * (D + 1)
    out = [T]
    for _ in range(iters):
        # P(5^r A', T)
        val = [Fr(0)] * (D + 1)
        Tp = [[Fr(1)] + [Fr(0)] * D]
        for k in range(1, 6): Tp.append(ser_mul(Tp[-1], T, D))
        for (i, k), c in Pcoef.items():
            if i > D: continue
            term = Tp[k][:]
            sh = [Fr(0)] * i + [x * c * Fr(P5) ** (r * i) for x in term[:D + 1 - i]]
            for j in range(D + 1): val[j] += sh[j]
        T = [T[j] - val[j] / dT0 for j in range(D + 1)]
        out.append(T)
    return out

def sernorm(S):
    # Gauss norm on the unit disk in A' (= disk |A| <= 5^-r): max |coef|_5
    return max((absp(c, P5) for c in S), default=0.0)

def check7():
    D = 6; bad = 0; info = []
    s, r = 1, 8  # M = 5, R0 = 5^-8; M^2 R0^(1/2) = 25 * 5^-4 < 1
    Pc = {(0, 1): Fr(5), (1, 0): Fr(1), (1, 1): Fr(3), (0, 2): Fr(2), (2, 0): Fr(7), (0, 3): Fr(1), (1, 2): Fr(4)}
    M = 5.0; R0 = 5.0 ** -r
    if not (M * M * R0 ** 0.5 < 1): bad += 1
    its = newton(Pc, s, r, D, 30)
    diffs = [sernorm([a - b for a, b in zip(its[k + 1], its[k])]) for k in range(len(its) - 1)]
    # contraction: successive differences shrink at least by the Lipschitz bound
    lip = M * M * R0 ** 0.5
    for k in range(1, len(diffs)):
        if diffs[k] > lip * diffs[k - 1] * (1 + 1e-9) and diffs[k - 1] > 0: bad += 1
    T = its[-1]
    if T[0] != 0: bad += 1
    if sernorm(T) > R0 ** 0.5 * (1 + 1e-9): bad += 1
    # residual P(5^r A', T) is 5-adically tiny
    val = [Fr(0)] * (D + 1)
    Tp = [[Fr(1)] + [Fr(0)] * D]
    for k in range(1, 6): Tp.append(ser_mul(Tp[-1], T, D))
    for (i, k), c in Pc.items():
        sh = [Fr(0)] * i + [x * c * Fr(P5) ** (r * i) for x in Tp[k][:D + 1 - i]]
        for j in range(D + 1): val[j] += sh[j]
    if sernorm(val) > 5.0 ** -60: bad += 1
    # variation on the smaller disk |A| <= 5^-r2: coefficients scale by 5^-(r2-r) per degree
    r2 = 20
    var_small = max(absp(T[j], P5) * (5.0 ** -(r2 - r)) ** j for j in range(1, D + 1))
    if var_small > (5.0 ** -r2 / R0) * sernorm(T) * (1 + 1e-9): bad += 1
    info.append((round(-math.log(sernorm(T), 5), 2), round(-math.log(var_small, 5), 2)))
    # control: P = 5^s T - T^2 + A with r < 2s: branch point A = -5^{2s}/4 inside the disk
    s2, rc = 3, 4
    Pc2 = {(0, 1): Fr(5) ** s2, (0, 2): Fr(-1), (1, 0): Fr(1)}
    its2 = newton(Pc2, s2, rc, D, 25)
    T2 = its2[-1]
    # the formal root exists coefficientwise, but its coefficients grow with the degree on
    # this disk (|c_j| = 5^(2j-3) in A'), so it is not an element of the Tate algebra
    cabs = [absp(T2[j], P5) for j in range(1, D + 1)]
    diverge = all(cabs[j + 1] > cabs[j] for j in range(len(cabs) - 1)) and cabs[-1] > 1.0 \
        and 5.0 ** (2 * s2) * (5.0 ** -rc) ** 0.5 > 1
    # good regime for the same family: r > 4s
    its3 = newton(Pc2, s2, 4 * s2 + 2, D, 25)
    d3 = [sernorm([a - b for a, b in zip(its3[k + 1], its3[k])]) for k in range(len(its3) - 1)]
    conv = d3[-1] < 5.0 ** -40
    info.append((diverge, conv))
    return bad == 0 and diverge and conv, (bad, info)

def check8(rng):
    bad = 0; n = 0
    for _ in range(300):
        m = rng.randint(2, 4)
        # P(A,T) = l(A) T^m + ... with integer coefficients; specialize A at an integer
        Aval = rng.randint(-6, 6)
        coeffs = [rng.randint(-5, 5) for _ in range(m)] + [rng.choice([1, 2, 3, 6])]
        coeffs = [c + rng.randint(-2, 2) * Aval for c in coeffs]
        l = coeffs[-1]
        if l == 0: continue
        fpol = [rng.randint(-4, 4) for _ in range(rng.randint(2, 5))]
        # companion matrix of T acting on basis 1..T^{m-1} (monic after dividing by l)
        C = [[Fr(0)] * m for _ in range(m)]
        for i in range(1, m): C[i][i - 1] = Fr(1)
        for i in range(m): C[i][m - 1] = Fr(-coeffs[i], l)
        # denominators: l^k C^k integral
        Ck = [[Fr(int(i == j)) for j in range(m)] for i in range(m)]
        for k in range(1, len(fpol)):
            Ck = [[sum(Ck[i][t] * C[t][j] for t in range(m)) for j in range(m)] for i in range(m)]
            if any((x * Fr(l) ** k).denominator != 1 for row in Ck for x in row): bad += 1
        # multiplication by f, char poly, root at f(beta)
        Mf = np.zeros((m, m)); Pk = np.eye(m); Cn = np.array([[float(x) for x in row] for row in C])
        for k, a in enumerate(fpol):
            Mf += a * Pk; Pk = Pk @ Cn
        chi = np.poly(Mf)
        for b in np.roots(coeffs[::-1]):
            y = sum(a * b ** k for k, a in enumerate(fpol))
            sc = max(1.0, abs(y)) ** m * max(1.0, np.max(np.abs(chi)))
            if abs(np.polyval(chi, y)) > 1e-6 * sc: bad += 1
        n += 1
    # surviving constant coefficient: Q0(y) = 0, y != 0 small => |Q0(0)| <= max|c_k| |y| (5-adic)
    for _ in range(500):
        y = Fr(rng.randint(1, 4)) * Fr(5) ** rng.randint(3, 12)
        cs = [Fr(rng.randint(-30, 30)) for _ in range(rng.randint(1, 4))]
        c0 = -sum(c * y ** (k + 1) for k, c in enumerate(cs))
        if c0 == 0: continue
        if absp(c0, 5) > max(absp(c, 5) for c in cs) * absp(y, 5) * (1 + 1e-9): bad += 1
    return bad == 0 and n > 200, (n, bad)

if __name__ == "__main__":
    rng = random.Random(154)
    results = []
    for name, f in [("1 small value forces close root (5-adic, exact)", lambda: check1(rng)),
                    ("2 root sizes at every place, height <= log||P|| + log 2", lambda: check2(rng)),
                    ("3 Liouville in the compositum, 3e < 1-2e", check3),
                    ("4 Gelfond factor inequality, O(deg) loss needed", lambda: check4(rng)),
                    ("5 one factor keeps the small value", lambda: check5(rng)),
                    ("6 resultant = l^(m-1) prod P'(beta), reciprocal bound", lambda: check6(rng)),
                    ("7 Newton contraction in the Tate algebra (+ branch-point control)", check7),
                    ("8 elimination by characteristic polynomial", lambda: check8(rng))]:
        ok, info = f()
        results.append(ok)
        print(("PASS " if ok else "FAIL ") + name + "  " + str(info))
    print("ALL PASS" if all(results) else "SOME FAIL")
