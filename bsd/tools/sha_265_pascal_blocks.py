#!/usr/bin/env python3
"""Round 87: Sha paper §26.5 (Lemma 26.9): the Pascal-block identity (26.8), integrality of D_r and of
G^-1, the 1/64 column count in the last step, and the exponent bookkeeping, with Assumption 26.1's
parameters (D = r^{100Bg}, k* = 200Bg^2)."""
import math, random, sys
from fractions import Fraction as Fr
random.seed(87)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c

def pascal_array(h, k, nK):
    return [[Fr(h)**j * math.comb(j, i) for i in range(k)] for j in range((1 + nK)*k)]
def matmul(A, B):
    return [[sum(A[i][t]*B[t][j] for t in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def inv(A):
    n = len(A); M = [r[:] + [Fr(int(i == j)) for j in range(n)] for i, r in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0); M[c], M[p] = M[p], M[c]
        iv = 1/M[c][c]; M[c] = [x*iv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [a - f*b for a, b in zip(M[r], M[c])]
    return [r[n:] for r in M]
def mult_matrix(P, h, k):
    """matrix of f -> P(W) f mod X^k, W = h(1+X), in reversed coordinates (column i <-> degree k-1-i)"""
    # P(W) as a series in X
    ser = [Fr(0)]*k
    Wpow = [Fr(1)] + [Fr(0)]*(k-1)
    for c in P:
        ser = [s + c*w for s, w in zip(ser, Wpow)]
        Wpow = [h*(Wpow[i] + (Wpow[i-1] if i else 0)) for i in range(k)]
    # (ser * f) coefficient of degree d = sum_{e<=d} ser[d-e] f[e]
    M = [[Fr(0)]*k for _ in range(k)]
    for d in range(k):
        for e in range(d+1):
            M[k-1-d][k-1-e] += ser[d-e]
    return M
allok = True; integral = True; ginv_int = True
for trial in range(12):
    k = random.randrange(2, 6); nK = random.randrange(1, 4)
    h = random.choice((1, -1, 2, 3, 5))     # a "unit" at the relevant place: test integrality away from h
    P = [Fr(random.randrange(-9, 10)) for _ in range(k*nK)]   # degree < k nK
    A = pascal_array(h, k, nK)
    G = [A[j] for j in range(k)]
    Gr = [[A[r*k + j] for j in range(k)] for r in range(nK + 1)]
    Mx = mult_matrix(P, Fr(h), k)
    lhs = matmul(G, Mx)
    D = [[[Fr(0)]*k for _ in range(k)] for _ in range(nK + 1)]
    for j in range(k):
        for m_, c in enumerate(P):
            r = (j + m_)//k
            D[r][j][j + m_ - r*k] += c
    rhs = [[Fr(0)]*k for _ in range(k)]
    for r in range(nK + 1):
        prod = matmul(D[r], Gr[r])
        rhs = [[a + b for a, b in zip(ra, rb)] for ra, rb in zip(rhs, prod)]
    allok &= lhs == rhs
    Gi = inv(G)
    lhs2 = matmul(matmul(G, Mx), Gi)
    rhs2 = [[Fr(0)]*k for _ in range(k)]
    for r in range(nK + 1):
        prod = matmul(matmul(D[r], Gr[r]), Gi)
        rhs2 = [[a + b for a, b in zip(ra, rb)] for ra, rb in zip(rhs2, prod)]
    allok &= lhs2 == rhs2
    integral &= all(x.denominator == 1 for Dr in D for row in Dr for x in row)
    # G^-1 has denominators only from h (binomial inversion): entries times h^(k-1) integral
    ginv_int &= all((x*Fr(h)**(k-1)).denominator == 1 for row in Gi for x in row)
check(allok, "(26.8): G B(gamma) G^-1 = sum_{r=0}^{nK} D_r G_r G^-1 exactly, for a polynomial of degree < k nK in "
      "W = h(1+X) (12 random cases, k <= 5, nK <= 3)")
check(integral, "the D_r have the polynomial's coefficients as entries, hence integral (preserve L)")
check(ginv_int, "G^-1 is integral up to powers of h (binomial inversion; h is a unit at the place)")
# control: a polynomial of degree k nK + 1 needs a block G_{nK+1} that the probe does not have
k, nK, h = 3, 2, 2
P = [Fr(0)]*(k*nK + 1) + [Fr(1)]
need = max((j + len(P) - 1)//k for j in range(k))
check(need == nK + 1, "control: degree k nK + 1 would need block nK + 1, beyond the 1 + nK blocks of the probe, "
      "which is why Lemma 24.13's degree bound k|C| <= k nK matters")

# ---------- last step: the first 1/64 of the columns ----------
C0 = 2.0; r0 = 64*C0
good = True
for kk in (64, 1024, 4096):
    for delta in (1/64, 1/256, 1/1024):
        cols = range(kk)
        xi = [delta*math.floor(i/(kk*delta)) for i in cols]
        R = [-r0*x for x in xi]
        first = [R[i] for i in range(kk//64)]
        good &= all(-C0 <= x <= 0 for x in first)
        Ip = (-3*C0, 2*C0); I = (-2*C0, 2*C0)
        good &= all(Ip[0] - x <= I[0] and Ip[1] - x >= I[1] for x in first)
check(good, "last step of Lemma 26.9: with r0 = 64 C0 the first 1/64 of the columns have -C0 <= R <= 0 and "
      "I' - R contains I = [-2C0, 2C0], so the integral is at least 1/64 of that for J on I")

# ---------- exponents ----------
okx = True
for g in range(1, 9):
    okx &= .6 - .18/g > 0                         # the coarse L-term s L^6 is absorbed
    okx &= .6 - .3/g < .6 - .18/g                 # s L^5 P^{.6-.3/g} absorbed with room P^{.12/g}
check(okx, "coarse term s L^5 (P^{.6-.3/g} + L) = O(s P^{.6-.18/g}) for every g (room P^{.12/g} for the L powers)")
okx = True
for A in (10, 100):
    for C in (1e4*A, 3e4*A):
        for Bx in (10*C, 20*C):
            okx &= A + C - Bx/2 < .6 - .18          # ordinary terms s P^{A+C}(P^{-B/2} + L/D^2) negligible
            okx &= A + C - 2*Bx < 0
check(okx, "ordinary terms s P^{A*+C}(P^{-B/2} + L/D^2) are far below the coarse term when B >= 10C")
# Assumption 26.1: D = r^{100Bg}, r = 2^{floor(h/log 2)}, h = .01L/g ; Gy/h -> k* = 200 B g^2 ; D ~ P^B
for g in (1, 2):
    Bx = 100
    for L in (1e3, 1e5):
        h = .01*L/g; logr = math.floor(h/math.log(2))*math.log(2)
        logD = 100*Bx*g*logr
        Gy = 2*g*logD
        ratio = Gy/h/(200*Bx*g*g)
        okD = abs(logD/(Bx*math.exp(math.log(L))) - 1) < 0.01 + 100*Bx*g*math.log(2)/(Bx*L)
        check(abs(ratio - 1) < 100*g*math.log(2)/h + 1e-9 and okD,
              f"Assumption 26.1 g={g} L={L:g}: Gy/h = {ratio:.5f} k*, log D/(B log P) = {logD/(Bx*L):.5f}")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
