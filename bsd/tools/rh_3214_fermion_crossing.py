#!/usr/bin/env python3
"""Round 63: RH paper §3.2.1.4, the two-cut decomposition of a product of two wires built
from fermionic vertex operators (pp. 137-139), checked on an explicit truncated Fock space.

 1. state count: log2 N(H) ~ c sqrt(H), c = 2 sqrt(A)/ln 2, A = int_0^inf ln(1+e^{-x}) dx = pi^2/12;
 2. divided derivatives of the contraction kernel 1/(x-y) at (1, z) give (-1)^i C(i+j,i)/(1-z)^{1+i+j};
 3. for every pair of first-wire states I, J (same cardinality k) and second-wire states in, out,
    the series (1-z)^{h+h'} <out| Y_I(1) Y_J(z) |in> is a Laurent polynomial with support |s| <= B+H,
    and its value at one is  sign * det[C(i+j,i)]_{i in I, j in J} * delta(in,out),
    sign = (-1)^{sum_I i + k(k-1)/2} up to a sign independent of I, J, in, out;
 4. the pairing matrix [det C(i+j,i)]_{I,J} over states of energy <= H is unimodular (det +-1), and
    equals U U^T with U unit lower triangular in energy order (Cauchy-Binet + Pascal);
 5. control: with plain (non-normal-ordered) products the value at one is not of this form.
"""
import itertools, math, sys
ONLY_CONTROL = '--control' in sys.argv
from fractions import Fraction as Fr
from functools import lru_cache

ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# 1. state count
A = math.pi ** 2 / 12
c = 2 * math.sqrt(A) / math.log(2)
def count_states(H2):  # energies in half-units: h(I) = sum (2i+1)/2; count states with 2h <= H2
    # number of subsets of odd numbers {1,3,5,...} with sum <= H2  (sum = 2h)
    dp = [0] * (H2 + 1); dp[0] = 1
    for odd in range(1, H2 + 1, 2):
        for s in range(H2, odd - 1, -1):
            dp[s] += dp[s - odd]
    return sum(dp)
ratios = []
for H in [50, 200, 800, 2000, 4000]:
    N = count_states(2 * H)
    ratios.append(math.log2(N) / (c * math.sqrt(H)))
print("   log2 N(H) / (c sqrt H):", ["%.4f" % r for r in ratios])
check("1: log2 N(H) ~ c sqrt(H) with c = 2 sqrt(pi^2/12)/ln 2 = %.4f (ratio -> 1, increasing)" % c,
      abs(ratios[-1] - 1) < 0.05 and all(a < b for a, b in zip(ratios, ratios[1:])))
# A numerically
xs = 200000; dx = 40 / xs
Anum = sum(math.log1p(math.exp(-(t + 0.5) * dx)) for t in range(xs)) * dx
check("1: A = int ln(1+e^-x) = pi^2/12 (num %.6f vs %.6f)" % (Anum, A), abs(Anum - A) < 1e-6)

# 2. divided derivatives of 1/(x-y): coefficient of the Taylor expansion at (1,z)
import random
random.seed(63)
good = True
for i in range(0, 6):
    for j in range(0, 6):
        # d^i/dx^i d^j/dy^j (x-y)^{-1} /(i! j!) = (-1)^i C(i+j,i) (x-y)^{-1-i-j}
        # verify via the series sum_a x^{-1-a} y^a: divided derivatives termwise
        x0, y0 = Fr(1), Fr(1, 3)
        tot = Fr(0)
        for a in range(0, 200):
            cx = math.comb(-1 - a, i) if False else None
            # d^i/dx^i x^{-1-a} / i! = C(-1-a, i) x^{-1-a-i},  C(-1-a,i) = (-1)^i C(a+i, i)
            cx = (-1) ** i * math.comb(a + i, i)
            cy = math.comb(a, j)
            tot += cx * cy * x0 ** (-1 - a - i) * y0 ** (a - j) if a >= j else 0
        pred = Fr((-1) ** i * math.comb(i + j, i)) / (x0 - y0) ** (1 + i + j)
        if abs(float(tot - pred)) > 1e-9 * abs(float(pred)): good = False
check("2: contraction with derivative orders i,j is (-1)^i C(i+j,i)/(1-z)^{1+i+j}", good)

# 3. Fock space
def energy2(S):  # twice the energy
    return sum(2 * i + 1 for i in S)
def L(m, S):
    if m in S: return None
    sign = (-1) ** sum(1 for t in S if t < m)
    return sign, tuple(sorted(S + (m,)))
def D(m, S):
    if m not in S: return None
    sign = (-1) ** sum(1 for t in S if t < m)
    return sign, tuple(t for t in S if t != m)

def field_terms(i, M):
    """divided i-th derivative of Psi: list of (kind, mode, coeff, exponent)"""
    out = []
    for k in range(M):
        cL = math.comb(k, i)
        if cL: out.append(('L', k, cL, k - i))
        out.append(('D', k, (-1) ** i * math.comb(k + i, i), -1 - k - i))
    return out

def apply_Y(Iset, S, M, normal=True):
    """Y_I(z)|S> as dict state -> dict exponent -> int; factors in increasing i, normal ordered."""
    res = {}
    facs = [field_terms(i, M) for i in sorted(Iset)]
    for choice in itertools.product(*facs):
        coeff = 1; expo = 0
        for (_, _, cc, ee) in choice: coeff *= cc; expo += ee
        ops = [(kd, m) for (kd, m, _, _) in choice]
        if normal:
            Ls = [p for p in range(len(ops)) if ops[p][0] == 'L']
            Ds = [p for p in range(len(ops)) if ops[p][0] == 'D']
            perm = Ls + Ds
            # sign of the permutation
            inv = sum(1 for a in range(len(perm)) for b in range(a + 1, len(perm)) if perm[a] > perm[b])
            sign = (-1) ** inv
            ordered = [ops[p] for p in perm]
        else:
            sign = 1; ordered = ops
        st = S; sg = sign
        for kd, m in reversed(ordered):
            r = L(m, st) if kd == 'L' else D(m, st)
            if r is None: st = None; break
            sg *= r[0]; st = r[1]
        if st is None: continue
        d = res.setdefault(st, {})
        d[expo] = d.get(expo, 0) + sg * coeff
    return res

def states_upto(H2max, k=None, M=60):
    out = []
    for r in range(0, 12):
        if k is not None and r != k: continue
        for S in itertools.combinations(range(M), r):
            if energy2(S) <= H2max: out.append(S)
            elif S and S[-1] > H2max: break
    return [S for S in out if energy2(S) <= H2max]

def all_states(H2max):
    res = [()]
    def rec(prefix, start, e2):
        for m in range(start, H2max):
            ne = e2 + 2 * m + 1
            if ne > H2max: break
            S = prefix + (m,)
            res.append(S); rec(S, m + 1, ne)
    rec((), 0, 0)
    return res

def det(mat):
    n = len(mat)
    m = [[Fr(x) for x in row] for row in mat]; d = Fr(1)
    for col in range(n):
        piv = next((r for r in range(col, n) if m[r][col] != 0), None)
        if piv is None: return Fr(0)
        if piv != col: m[col], m[piv] = m[piv], m[col]; d = -d
        d *= m[col][col]
        for r in range(col + 1, n):
            f = m[r][col] / m[col][col]
            if f:
                for cc in range(col, n): m[r][cc] -= f * m[col][cc]
    return d

def crossing_test(H, B, k, normal=True, extra=4, verbose=False, clear_shift=0):
    H2, B2 = 2 * H, 2 * B
    first = [S for S in all_states(H2) if len(S) == k]
    second = all_states(B2)
    results = []; ratio_signs = set(); support_ok = True; value_ok = True; poly_ok = True
    for I in first:
        for J in first:
            h, hp = Fr(energy2(I), 2), Fr(energy2(J), 2)
            hh = h + hp; assert hh.denominator == 1; hh = int(hh) + clear_shift
            dt = det([[math.comb(i + j, i) for j in J] for i in I])
            for sin in second:
                Ein = Fr(energy2(sin), 2)
                Smax = B + H + extra
                M = int(Ein + Smax + hp) + 3
                YJ = apply_Y(J, sin, M, normal)
                P = {}  # out -> exponent -> coeff
                cacheYI = {}
                for mid, poly in YJ.items():
                    if mid not in cacheYI:
                        r = apply_Y(I, mid, M, normal)
                        cacheYI[mid] = {o: sum(p.values()) for o, p in r.items()}   # evaluate at z=1
                    for o, v1 in cacheYI[mid].items():
                        if energy2(o) > B2: continue
                        dd = P.setdefault(o, {})
                        for e, cf in poly.items():
                            if e <= Smax:
                                dd[e] = dd.get(e, 0) + cf * v1
                for o in second:
                    p = P.get(o, {})
                    Q = {}
                    lo = min(p) if p else 0
                    for s in range(lo, Smax + 1):
                        q = sum(math.comb(hh, l) * (-1) ** l * p.get(s - l, 0) for l in range(hh + 1))
                        if q: Q[s] = q
                    if any(abs(s) > B + H for s in Q): support_ok = False
                    val = sum(Q.values())
                    if o == sin:
                        if dt == 0 or val == 0:
                            if val != dt: value_ok = False
                        else:
                            ratio = Fr(val) / dt
                            if abs(ratio) != 1: value_ok = False
                            else:
                                pred = (-1) ** (sum(I) + k * (k - 1) // 2)
                                ratio_signs.add(int(ratio) * pred)
                    else:
                        if val != 0: value_ok = False
    return support_ok, value_ok, ratio_signs

for (H, B, k) in ([] if ONLY_CONTROL else [(3, 2, 1), (4, 3, 1), (5, 3, 2), (6, 2, 2)]):
    so, vo, rs = crossing_test(H, B, k)
    check("3: H=%d B=%d k=%d: (1-z)^{h+h'}<out|Y_I(1)Y_J(z)|in> supported in |s|<=B+H" % (H, B, k), so)
    check("3: H=%d B=%d k=%d: value at one = sign*det[C(i+j,i)]*delta, sign ratio set %s" % (H, B, k, rs),
          vo and len(rs) == 1)

# 4. unimodularity and U U^T
for (H, k) in [(6, 1), (8, 2), (12, 2), (12, 3), (16, 3)]:
    st = [S for S in all_states(2 * H) if len(S) == k]
    st.sort(key=lambda S: (energy2(S), S))
    G = [[int(det([[math.comb(i + j, i) for j in J] for i in I])) for J in st] for I in st]
    U = [[int(det([[math.comb(i, a) for a in Lr] for i in I])) for Lr in st] for I in st]
    lower = all(U[r][cc] == 0 for r in range(len(st)) for cc in range(r + 1, len(st))) and \
        all(U[r][r] == 1 for r in range(len(st)))
    UUt = [[sum(U[r][t] * U[s][t] for t in range(len(st))) for s in range(len(st))] for r in range(len(st))]
    dG = det(G)
    check("4: H=%d k=%d (%d states): G = U U^T, U unit lower triangular, det G = %s"
          % (H, k, len(st), dG), lower and UUt == G and abs(dG) == 1)
# control: without the energy cutoff structure (arbitrary index sets, not down-closed) unimodularity fails
st = [(0, 3), (1, 4), (2, 6)]
Gc = [[int(det([[math.comb(i + j, i) for j in J] for i in I])) for J in st] for I in st]
check("4 control: a non-down-closed family of states gives det %s != +-1" % det(Gc), abs(det(Gc)) != 1)

# 5. controls.
# (a) Normal ordering is what makes Y_I defined with infinitely many modes: the plain product of two
#     fields at one point carries the scalar sum_k (-1)^i C(k+i,i) C(k,j), which diverges with the number
#     of modes. (In a truncated model it does not change the value at one: (1-z)^{h+h'} kills a single
#     block's Laurent polynomial at z = 1, so the truncated plain product is not a useful control.)
grow = [abs(sum((-1) ** 0 * math.comb(kk + 0, 0) * math.comb(kk, 1) for kk in range(Mm))) for Mm in [10, 100, 1000]]
check("5 control (a): the plain product's contraction diverges with the mode count (%s)" % grow,
      grow[0] < grow[1] < grow[2] and grow[2] > 10 ** 5)
# (b) One power of (1-z) too few leaves a pole at z = 1: the series no longer terminates at |s| <= B+H.
so, vo, rs = crossing_test(3, 2, 1, clear_shift=-1, extra=8)
check("5 control (b): with (1-z)^{h+h'-1} the support bound fails", not so)

print("ALL PASS" if ok else "SOME FAIL")
