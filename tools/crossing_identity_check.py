#!/usr/bin/env python3
"""Round 47: exact machine check of the shifted crossing identity (Nov 24 paper, thm:crossing,
crossing-appendix: eq:crossing-field, the two factorizations, unimodularity, state count).

Free fermion over Z: modes i >= 0, states = finite subsets, c_i wedge on the left, a_i signed
deletion, energy h(I) = sum (i + 1/2). We keep doubled energies (integers) throughout.
psi(z) = sum_i (c_i z^i + a_i z^{-i-1}),  psi_j = d^{(j)} psi,  Y_I = :prod_{i in I} psi_i:.
All arithmetic is exact (Python integers, fractions for ranks).
"""
import itertools, math
from fractions import Fraction
from math import comb
fails = []
def ok(name, cond, extra=""):
    print(("PASS " if cond else "FAIL ") + name + (" " + extra if extra else ""))
    if not cond: fails.append(name)

def gbinom(b, j):
    # coefficient of v^j in (z+v)^b, i.e. binom(b, j) for any integer b
    if j < 0: return 0
    num = 1
    for t in range(j): num *= (b - t)
    return num // math.factorial(j)

CAP2 = 30                                   # doubled energy cap for states
NM = CAP2 // 2 + 1                          # modes 0..NM-1 (mode r has doubled energy 2r+1)
def e2(S): return sum(2*i + 1 for i in S)
states = []
def gen(start, cur, e):
    states.append(tuple(cur))
    for r in range(start, NM):
        if e + 2*r + 1 <= CAP2:
            cur.append(r); gen(r + 1, cur, e + 2*r + 1); cur.pop()
gen(0, [], 0)
idx = {s: k for k, s in enumerate(states)}
E2 = [e2(s) for s in states]

def apply_c(r, S):
    if r in S: return None
    sign = (-1) ** sum(1 for x in S if x < r)
    return sign, tuple(sorted(S + (r,)))
def apply_a(r, S):
    if r not in S: return None
    sign = (-1) ** sum(1 for x in S if x < r)
    return sign, tuple(x for x in S if x != r)

# 1. anticommutation a_i c_j + c_j a_i = [i = j] on every state below the cap
def op_apply(seq, S):
    # seq applied right to left: seq = [(kind, r), ...] as written left to right
    sign = 1
    for kind, r in reversed(seq):
        res = (apply_c if kind == 'c' else apply_a)(r, S)
        if res is None: return None
        s, S = res; sign *= s
        if e2(S) > CAP2 + 2*NM: return None
    return sign, S
good = True
for S in states:
    if e2(S) > CAP2 - 2*NM: continue
    for i in range(NM - 1):
        for j in range(NM - 1):
            acc = {}
            for seq in ([('a', i), ('c', j)], [('c', j), ('a', i)]):
                res = op_apply(seq, S)
                if res: acc[res[1]] = acc.get(res[1], 0) + res[0]
            acc = {k: v for k, v in acc.items() if v}
            want = {S: 1} if i == j else {}
            good &= (acc == want)
ok("1 canonical anticommutation a_i c_j + c_j a_i = [i=j], c's and a's on the truncated space", good)

# 2. coefficient matrices [z^p] Y_I as sparse maps {in_state: {out_state: coef}}
def field_terms(i, maxmode):
    # terms of psi_i(z): (kind, mode, exponent, coef)
    out = []
    for r in range(maxmode):
        cf = gbinom(r, i)
        if cf: out.append(('c', r, r - i, cf))
        cf = gbinom(-r - 1, i)
        if cf: out.append(('a', r, -r - 1 - i, cf))
    return out
_cache = {}
def Ycoef(I, p):
    key = (I, p)
    if key in _cache: return _cache[key]
    mat = {}
    lists = [field_terms(i, NM) for i in I]
    for choice in itertools.product(*lists):
        if sum(t[2] for t in choice) != p: continue
        coef = 1
        for t in choice: coef *= t[3]
        # normal order: creations left, stable; sign from (a before c) pairs
        inv = 0
        for x in range(len(choice)):
            for y in range(x + 1, len(choice)):
                if choice[x][0] == 'a' and choice[y][0] == 'c': inv += 1
        seq = [(t[0], t[1]) for t in choice if t[0] == 'c'] + [(t[0], t[1]) for t in choice if t[0] == 'a']
        coef *= (-1) ** inv
        for S in states:
            res = op_apply(seq, S)
            if res is None or res[1] not in idx: continue
            row = mat.setdefault(idx[S], {})
            o = idx[res[1]]
            row[o] = row.get(o, 0) + coef * res[0]
    mat = {k: {o: v for o, v in row.items() if v} for k, row in mat.items()}
    _cache[key] = mat
    return mat
def mul(A, B):
    # (A B): apply B first. maps in -> out
    out = {}
    for j, row in B.items():
        acc = {}
        for k, b in row.items():
            for i, a in A.get(k, {}).items():
                acc[i] = acc.get(i, 0) + a * b
        acc = {i: v for i, v in acc.items() if v}
        if acc: out[j] = acc
    return out
def h2(I): return sum(2*i + 1 for i in I)

# energy shift: [z^p]Y_I maps doubled energy e -> e + 2p + h2(I)
good = True
for I in [(0,), (1,), (0, 1), (0, 2)]:
    for p in range(-6, 6):
        for j, row in Ycoef(I, p).items():
            for o in row:
                good &= (E2[o] == E2[j] + 2*p + h2(I))
ok("2 a coefficient [z^b]Y_I shifts energy by b + h(I)", good)

def C_IJ(I, J):
    m = len(I)
    M = [[comb(i + j, i) for j in J] for i in I]
    d = det_int(M)
    return (-1) ** (comb(m, 2) + sum(I)) * d
def det_int(M):
    M = [[Fraction(x) for x in r] for r in M]; n = len(M); d = Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None: return 0
        if p != c: M[c], M[p] = M[p], M[c]; d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            for k in range(c, n): M[r][k] -= f * M[c][k]
    return int(d)

# 3. the crossing field identity, coefficientwise, on states of doubled energy <= EB2
EB2 = 6
small = [k for k in range(len(states)) if E2[k] <= EB2]
pairs = [((0,), (0,)), ((0,), (1,)), ((1,), (2,)), ((2,), (0,)), ((0, 1), (0, 1)), ((0, 1), (0, 2)), ((0, 2), (1, 2))]
checked = 0; good = True; nonzero_diag = 0
for I, J in pairs:
    m = len(I); L = (h2(I) + h2(J)) // 2 - 1; C = C_IJ(I, J)
    sgn = (-1) ** (m * m)
    hI, hJ = h2(I), h2(J)
    for P in range(-8, 6):
        for Q in range(-8, 6):
            # intermediate doubled energies must stay under the cap for the truncation to be exact
            if EB2 + 2*Q + hJ > CAP2 or EB2 + 2*P + hI > CAP2: continue
            tot = {}
            for a in range(L + 1):
                w = comb(L, a) * (-1) ** a
                p, q = P - L + a, Q - a          # (z-w)^L = sum_a C(L,a) z^{L-a} (-w)^a
                first = mul(Ycoef(I, p), Ycoef(J, q))
                rev = mul(Ycoef(J, q), Ycoef(I, p))
                for M_, f in ((first, w), (rev, -sgn * w)):
                    for j, row in M_.items():
                        if j not in small: continue
                        for o, v in row.items():
                            if E2[o] <= EB2:
                                tot[(o, j)] = tot.get((o, j), 0) + f * v
            for o in small:
                for j in small:
                    want = C if (o == j and P + Q == -1) else 0
                    got = tot.get((o, j), 0)
                    checked += 1
                    if got != want: good = False
                    if want: nonzero_diag += 1
ok("3 crossing identity (z-w)^L (Y_I(z)Y_J(w) - (-1)^{m^2} Y_J(w)Y_I(z)) = C_IJ sum_s z^{-s-1}w^s Id", good,
   f"({checked} matrix coefficients over {len(pairs)} pairs I,J, {nonzero_diag} of them nonzero)")
# control: drop the sign (-1)^{m^2} for m = 1 (it is -1 there) and the identity fails
I, J = (0,), (1,); L = 1; bad = False
for P, Q in [(-1, 0), (-2, 1)]:
    tot = {}
    for a in range(L + 1):
        w = comb(L, a) * (-1) ** a; p, q = P - L + a, Q - a
        for M_, f in ((mul(Ycoef(I, p), Ycoef(J, q)), w), (mul(Ycoef(J, q), Ycoef(I, p)), -w)):
            for j, row in M_.items():
                if j in small:
                    for o, v in row.items():
                        if E2[o] <= EB2: tot[(o, j)] = tot.get((o, j), 0) + f * v
    want = C_IJ(I, J)
    if any(tot.get((k, k), 0) != want for k in small): bad = True
ok("3' control: with the commutator in place of the anticommutator (wrong sign) the identity fails", bad)

# 4. the two factorizations: intermediate energies and ranks, then the sum equals C (x) Id
def rank_frac(rows):
    M = [[Fraction(x) for x in r] for r in rows]
    if not M: return 0
    n, mcols = len(M), len(M[0]); r = 0
    for c in range(mcols):
        p = next((i for i in range(r, n) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(n):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]
                for k in range(c, mcols): M[i][k] -= f * M[r][k]
        r += 1
        if r == n: break
    return r
def D2(e2max):
    return sum(1 for e in E2 if e <= e2max) if e2max >= 0 else 0
results = []
for H2, Eb2, s in [(5, 4, 0), (5, 4, 1), (5, 4, -1), (6, 4, 2), (6, 4, -2), (5, 6, 1)]:
    Is = [S for S in states if 0 < len(S) and h2(S) <= H2]
    al = [k for k in range(len(states)) if E2[k] <= Eb2]
    rowsP = {}; rowsM = {}; maxP = maxM = -1; bound_p = bound_m = 0
    target = {}
    for I in Is:
        for J in Is:
            if len(I) != len(J): continue
            m = len(I); L = (h2(I) + h2(J)) // 2 - 1; sgn = (-1) ** (m * m)
            bound_p += 0; target[(I, J)] = C_IJ(I, J)
            P, Q = -s - 1, s
            for a in range(L + 1):
                w = comb(L, a) * (-1) ** a; p, q = P - L + a, Q - a
                YJq, YIp = Ycoef(J, q), Ycoef(I, p)
                for b in al:
                    for g, v1 in YJq.get(b, {}).items():           # first product: Y_J then Y_I
                        maxP = max(maxP, E2[g])
                        for o, v2 in YIp.get(g, {}).items():
                            if E2[o] <= Eb2:
                                key = ((I, o), (J, b)); rowsP[key] = rowsP.get(key, 0) + w * v1 * v2
                    for g, v1 in YIp.get(b, {}).items():           # reversed: Y_I then Y_J
                        maxM = max(maxM, E2[g])
                        for o, v2 in YJq.get(g, {}).items():
                            if E2[o] <= Eb2:
                                key = ((I, b), (J, o)); rowsM[key] = rowsM.get(key, 0) - sgn * w * v1 * v2
    # sum check: T+ + T- = C (x) Id on (I,J,alpha,beta)
    tens = {}
    for ((I, o), (J, b)), v in rowsP.items(): tens[(I, J, o, b)] = tens.get((I, J, o, b), 0) + v
    for ((I, b), (J, o)), v in rowsM.items(): tens[(I, J, o, b)] = tens.get((I, J, o, b), 0) + v
    tens = {k: v for k, v in tens.items() if v}
    want = {(I, J, o, o): c for (I, J), c in target.items() if c for o in al}
    sum_ok = tens == want
    # ranks on the two cuts
    def matrix(rows):
        R = sorted({k[0] for k in rows}); Cc = sorted({k[1] for k in rows})
        ri = {x: i for i, x in enumerate(R)}; ci = {x: i for i, x in enumerate(Cc)}
        M = [[0] * len(Cc) for _ in R]
        for (r, c), v in rows.items(): M[ri[r]][ci[c]] = v
        return M
    rP = rank_frac(matrix(rowsP)) if rowsP else 0
    rM = rank_frac(matrix(rowsM)) if rowsM else 0
    nblocks_L = sum(((h2(I) + h2(J)) // 2) for I in Is for J in Is if len(I) == len(J))
    capP, capM = Eb2 + H2 + 2*s, Eb2 + H2 - 2*s
    results.append((H2, Eb2, s, sum_ok, maxP <= capP, maxM <= capM, rP, rM, D2(capP), D2(capM), nblocks_L))
allsum = all(r[3] for r in results); allint = all(r[4] and r[5] for r in results)
ok("4a T+ + T- equals C (x) Id_{D(E)} exactly, for every (H, E, s) tested", allsum)
ok("4b first product passes through energies <= E+H+s, reversed through <= E+H-s", allint)
ok("4c rank of T+ on (I,alpha)|(J,beta) <= sum_blocks (L+1) D(E+H+s); T- likewise with E+H-s",
   all(r[6] <= r[10] * r[8] and r[7] <= r[10] * r[9] for r in results))
for r in results:
    print(f"INFO H={r[0]/2}, E={r[1]/2}, s={r[2]}: rank T+ = {r[6]} (D(E+H+s) = {r[8]}), rank T- = {r[7]} (D(E+H-s) = {r[9]})")

# 5. unimodularity: each block C restricted to |I| = m, h(I) <= H is invertible over Z
good = True; sizes = []
for H2 in (7, 9, 11):
    for m in (1, 2, 3):
        Is = [S for S in states if len(S) == m and h2(S) <= H2]
        if not Is: continue
        M = [[C_IJ(I, J) for J in Is] for I in Is]
        d = det_int(M); sizes.append(len(Is)); good &= (abs(d) == 1)
ok("5 every block C_m (energy downset) has determinant +-1, so C^{-1} is integral", good, f"(block sizes {sizes})")
# Vandermonde: (P P^T)_{ij} = binom(i+j, i)
good = all(sum(comb(i, l) * comb(j, l) for l in range(min(i, j) + 1)) == comb(i + j, i) for i in range(30) for j in range(30))
ok("5' Vandermonde (P P^T)_{ij} = binom(i+j, i)", good)

# 6. counting states: log2 D(H) / sqrt(H) -> c = 2 sqrt(A)/ln 2, A = pi^2/12
A = math.pi**2 / 12; cc = 2 * math.sqrt(A) / math.log(2)
# D(H): distinct odd parts with sum <= 2H, by generating function
def Dcount(Hmax2):
    f = [0] * (Hmax2 + 1); f[0] = 1
    for part in range(1, Hmax2 + 1, 2):
        for t in range(Hmax2, part - 1, -1): f[t] += f[t - part]
    return f
f = Dcount(2 * 20000)
cum = list(itertools.accumulate(f))
ratios = [(Hh, math.log2(cum[2 * Hh]) / math.sqrt(Hh)) for Hh in (100, 1000, 5000, 20000)]
ok("6 log2 D(H)/sqrt(H) approaches c = 2 sqrt(A)/ln 2 from below", all(r < cc for _, r in ratios) and ratios[-1][1] > 0.97 * cc and
   all(b[1] > a[1] for a, b in zip(ratios, ratios[1:])), f"(c = {cc:.4f}; " + ", ".join(f"H={h}: {r:.4f}" for h, r in ratios) + ")")
num_A = sum(math.log1p(math.exp(-(k + 0.5) * 1e-3)) * 1e-3 for k in range(60000))
ok("6' A = int_0^inf ln(1+e^-x) dx = pi^2/12", abs(num_A - A) < 1e-6, f"({num_A:.7f} vs {A:.7f})")
print("ALL PASS" if not fails else f"FAILED: {fails}")
