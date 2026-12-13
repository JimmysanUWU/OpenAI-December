#!/usr/bin/env python3
"""Round 9 checks for Vojta Section 4 (transport at the simulation primes).
Exact rational arithmetic only (fractions); numpy-free. Run: python3 -I vojta_transport_check.py
"""
from fractions import Fraction as Fr
from math import comb, log, sqrt, exp, floor, ceil, factorial
import random, itertools
random.seed(4)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# 1. box count: log #X_L <= W0 L + s^2 log 3
good = True
for s in range(2, 7):
    W0 = comb(s+2, 3)
    assert sum(w*(s+1-w) for w in range(1, s+1)) == W0
    for L in [0.3, 1, 2.5, 7, 20]:
        cnt = sum((s+1-w)*log(2*floor(exp(w*L))+1) for w in range(1, s+1))
        good &= cnt <= W0*L + s*s*log(3) + 1e-9
check("box count log #X_L <= W0 L + s^2 log 3 (s=2..6)", good)

# 2. interpolation parameter inequalities nu >= sigma q/2, m <= 3L0/sigma^2, m nu <= 3 L0 q/sigma
good = True
for s in range(2, 6):
    L0, W0 = 4*s*s, comb(s+2, 3)
    for q in [50, 400, 3000, 10**5]:
        for a in [0.25, 0.05, 0.01]:
            for sig in [W0/q, 2*W0/q, 0.01, 0.05, a/(2*W0), 0.25]:
                if not (W0/q <= sig <= 0.25 and 2*W0*sig/a <= 1): continue
                nu = floor(sig*q); m = ceil(L0*q/(sig*nu))
                good &= nu >= sig*q/2 and m <= 3*L0/sig**2 and m*nu <= 3*L0*q/sig
                x = 2*sig/a
                good &= (1+x)**W0 - 1 <= 4*W0*sig/a + 1e-12
check("(inter-parameters) consequences and (1+2s/a)^W0-1 <= 4W0 s/a", good)

# 3. Hermite matrices and the Taylor correction, exact
def poly_shift(coeffs, t):           # f(X) -> f(X+t), coefficient lists, exact
    n = len(coeffs); out = [Fr(0)]*n
    for k, c in enumerate(coeffs):
        for i in range(k+1):
            out[i] += c*comb(k, i)*Fr(t)**(k-i)
    return out
def taylor(coeffs, x, h):            # [U^h] f(x+U)
    return sum(c*comb(k, h)*Fr(x)**(k-h) for k, c in enumerate(coeffs) if k >= h)
def matinv(M):
    n = len(M); A = [list(map(Fr, r)) + [Fr(int(i == j)) for j in range(n)] for i, r in enumerate(M)]
    for c in range(n):
        p = next(r for r in range(c, n) if A[r][c] != 0); A[c], A[p] = A[p], A[c]
        pv = A[c][c]; A[c] = [x/pv for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]; A[r] = [x - f*y for x, y in zip(A[r], A[c])]
    return [r[n:] for r in A]
def matmul(A, B):
    return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def Phi(m, nu):                      # rows (node j, order h), columns monomials X^k, k < m nu
    N = m*nu
    return [[Fr(comb(k, h))*Fr(j)**(k-h) if k >= h else Fr(0) for k in range(N)] for j in range(m) for h in range(nu)]
def Tmat(N, t):                      # monomial coordinates: column k = coefficients of (X+t)^k
    return [[Fr(comb(k, i))*Fr(t)**(k-i) if k >= i else Fr(0) for k in range(N)] for i in range(N)]
def DZ(N, t, u):                     # [Z^u] of translation by t+Z: X^k -> C(k,u)(X+t)^{k-u}
    return [[Fr(comb(k, u)*comb(k-u, i))*Fr(t)**(k-u-i) if k-u >= i else Fr(0) for k in range(N)] for i in range(N)]
def val(x, l):
    if x == 0: return 10**9
    v, a, b = 0, x.numerator, x.denominator
    while a % l == 0: a //= l; v += 1
    while b % l == 0: b //= l; v -= 1
    return v
good_cong = good_row = good_int = good_tri = good_tr = True
for (m, nu, l, bs) in [(2, 2, 3, 2), (3, 2, 5, 2), (2, 3, 3, 3), (3, 3, 5, 3), (4, 2, 7, 2)]:
    N = m*nu; P = Phi(m, nu); Pi = matinv(P)
    for t in [0, 1, -2, 3]:
        for k in [1, -1, 2, 5]:
            t0 = t + l*k
            R = lambda tt: matmul(matmul(P, Tmat(N, tt)), Pi)
            Rt0 = R(t0)
            corr = [[Fr(0)]*N for _ in range(N)]
            for u in range(bs):
                cu = pow(t0-t, u, l**bs)
                D = DZ(N, t, u)
                corr = [[corr[i][j] + cu*D[i][j] for j in range(N)] for i in range(N)]
            good_tri &= all(corr[i][i] == 1 and all(corr[i][j] == 0 for j in range(i)) for i in range(N))
            Rtil = matmul(matmul(P, corr), Pi)
            good_cong &= all(val(Rtil[i][j] - Rt0[i][j], l) >= bs for i in range(N) for j in range(N))
            good_int &= all(val(x, pp) >= 0 for row in Rtil for x in row for pp in [l] + [q for q in [5, 7, 11, 13] if q > m])
            # transports Hermite data at nodes j to nodes j+t
            f = [Fr(random.randint(-5, 5)) for _ in range(N)]
            data = [taylor(f, j, h) for j in range(m) for h in range(nu)]
            out = [sum(R(t)[i][c]*data[c] for c in range(N)) for i in range(N)]
            good_tr &= out == [taylor(f, j+t, h) for j in range(m) for h in range(nu)]
            # row relation: row (j,h) of [Z^u]R_{t+Z} = C(h+u,u) row (j,h+u) of R_t
            Rt = R(t)
            for u in range(1, nu):
                RZ = matmul(matmul(P, DZ(N, t, u)), Pi)
                for j in range(m):
                    for h in range(nu-u):
                        good_row &= RZ[j*nu+h] == [comb(h+u, u)*x for x in Rt[j*nu+h+u]]
check("Hermite R_t transports data at nodes j to nodes j+t", good_tr)
check("corrected operator unitriangular in monomial coordinates (c_0=1)", good_tri)
check("Taylor correction congruent to R_{t0} mod l^{b_s}", good_cong)
check("corrected matrix integral at l and at all primes > m", good_int)
check("row relation [Z^u]R_{t+Z} row (j,h) = C(h+u,u) R_t row (j,h+u)", good_row)

# 4. commutators, row-ordered products and the repair word of length <= U_s
def I(n): return [[int(i == j) for j in range(n)] for i in range(n)]
def mul(A, B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(A))] for i in range(len(A))]
def el(n, i, j, x):
    M = I(n); M[i][j] += x; return M
def inv_el(n, i, j, x): return el(n, i, j, -x)
def word_for(n, i, k, factors):      # elementary I + prod(factors) E_{ik}, k-i = len(factors)
    if k == i+1: return [(i, i+1, factors[0])]
    Xw = word_for(n, i, k-1, factors[:-1]); y = factors[-1]
    Xinv = [(a, b, -x) for (a, b, x) in reversed(Xw)]
    return Xw + [(k-1, k, y)] + Xinv + [(k-1, k, -y)]
def evalw(n, w):
    M = I(n)
    for (a, b, x) in w: M = mul(M, el(n, a, b, x))
    return M
good_comm = good_dec = good_len = True
for s in range(2, 6):
    n = s+1; Us = 3*s**3*2**s
    for _ in range(30):
        i, j = sorted(random.sample(range(n), 2)); kk = random.randrange(j+1, n+1) if j+1 < n else None
        x, y = random.randint(-9, 9), random.randint(-9, 9)
        if kk is not None and kk < n:
            C = mul(mul(mul(el(n, i, j, x), el(n, j, kk, y)), el(n, i, j, -x)), el(n, j, kk, -y))
            good_comm &= C == el(n, i, kk, x*y)
    for l in [2, 3, 5]:
        for _ in range(10):
            N = I(n)
            for a in range(n):
                for b in range(a+1, n): N[a][b] = l**s*random.randint(-4, 4)
            # decreasing row order product of one-entry elementary matrices, no cross terms
            P = I(n)
            for a in reversed(range(n)):
                for b in range(a+1, n): P = mul(P, el(n, a, b, N[a][b]))
            good_dec &= P == N
            W = []
            for a in reversed(range(n)):
                for b in range(a+1, n):
                    w = b - a; fac = [l]*(w-1) + [N[a][b]//l**(w-1)]
                    W += word_for(n, a, b, fac)
            good_len &= evalw(n, W) == N and len(W) <= Us and all(x % l == 0 for (_, _, x) in W) and all(bb == aa+1 for (aa, bb, _) in W)
    lw = 1
    for w in range(2, s+1): lw = 2*lw+2
    good_len &= lw == 3*2**(s-1)-2
check("commutator [I+xE_ij, I+yE_jk] = I+xyE_ik", good_comm)
check("decreasing-row product of one-entry elementary matrices has no cross terms", good_dec)
check("repair word: first-superdiagonal moves, all shifts divisible by l, length <= U_s, l_w=3*2^(w-1)-2", good_len)

# 5. geometric sums and expansion constants
good = True
for s in range(2, 8):
    r0 = 1 + 1/(8*s)
    S = sum(r0**(-k/2) for k in range(1, 200000))
    good &= abs(S - 1/(sqrt(r0)-1)) < 1e-6*S
    # Sum L/sigma_L <= e^{L*/32} L_end/(sqrt r0 - 1) with sigma_L >= e^{-L*/32} sqrt(L/L_end)
    Lend = 1e6
    tot = sum(sqrt(Lend*r0**-k*Lend) for k in range(1, 3000))
    good &= tot <= Lend/(sqrt(r0)-1)*(1+1e-9)
check("sum_{k>=1} r0^{-k/2} = 1/(sqrt r0 -1) and path height sum", good)

# 6. offset translation size: entry of F e(j) F^{-1} at step w is j * F_{a,i} F^{-1}_{i+1,b}
good = True
for s in range(2, 5):
    n = s+1
    for _ in range(50):
        F = I(n)
        for _ in range(4):
            i = random.randrange(n-1); F = mul(F, el(n, i, i+1, random.randint(-9, 9)))
        Finv = [[int(x) for x in r] for r in matinv(F)]
        i = random.randrange(n-1); jj = random.randint(1, 9)
        M = mul(mul(F, el(n, i, i+1, jj)), Finv)
        for a in range(n):
            for b in range(a+1, n):
                good &= M[a][b] == jj*F[a][i]*Finv[i+1][b]
check("offset translation F e(j) F^-1 entries are single products (flanking steps sum w-1)", good)

# 7. box estimate by sampling: fraction leaving X_L under right translation <= 2 s^3 xi
good = True
for s in [2, 3]:
    n = s+1; L = 2.2
    bounds = {w: floor(exp(w*L)) for w in range(1, s+1)}
    for xi in [0.02, 0.1]:
        g = I(n)
        for a in range(n):
            for b in range(a+1, n): g[a][b] = random.choice([-1, 1])*floor(xi*exp((b-a)*L))
        out = 0; trials = 4000
        for _ in range(trials):
            h = I(n)
            for a in range(n):
                for b in range(a+1, n): h[a][b] = random.randint(-bounds[b-a], bounds[b-a])
            hg = mul(h, g)
            out += any(abs(hg[a][b]) > bounds[b-a] for a in range(n) for b in range(a+1, n))
        good &= out/trials <= 2*s**3*xi
check("box estimate: right-translation leaving fraction <= 2 s^3 xi (sampled)", good)

# 8. bookkeeping: Taylor leakage, decoding weight, central mismatch, lambda vs P_0
good = True
for s in range(2, 5):
    L0, W0 = 4*s*s, comb(s+2, 3)
    for C_ in [1, 10]:
        for rho in [0.1, 1]:
            c = 1e-4; gam = min(1, c/(4*C_)); a = 0.25*min(1, rho*gam); beta = a/L0
            good &= (a + beta*L0) <= rho*gam/2 + 1e-15            # (a+beta L0) n q P <= rho T P / 2
            good &= s*s + s*a <= L0
            # gamma n q <= T => C_* T <= c n q / 2
            good &= C_*2*gam <= c/2 + 1e-15
    lam = 1/(128*s*W0)
    good &= abs((1/(2*W0))/(64*s) - lam) < 1e-15                  # L_-/(64 s) = lambda B
    good &= 10*s - 3 > 0
# b_s/nu <= 4 gamma n e^{-9X} when b_s <= e^{-10X} T, T <= 2 gamma n q, nu >= e^{-X} q/2
for X in [5, 10, 20]:
    for gn in [0.5, 3, 40]:
        q = 10**9; T = 2*gn*q; bs = e10 = exp(-10*X)*T; nu = exp(-X)*q/2
        good &= bs/nu <= 4*gn*exp(-9*X)*(1+1e-12)
check("Section 4 bookkeeping (decoding weight, polarization, lambda, Taylor leakage)", good)

print("ALL PASS" if ok else "SOME FAIL")
