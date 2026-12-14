#!/usr/bin/env python3
"""Round 30: ATG Thm modular:thm:diagonals and Lemma modular:lem:diagonal-lift
(lower bound with both errors; the denominator price).

1. Threshold: R = ceil(4 + 4h/n + 4/delta), r = ceil(b/R) give h(r-1) < nb/4.
2. Case 3 lands in the lattice: d > (M+2)nb and denominator exponent < nb/4
   leave exponent >= ceil(M n b).
3. Generations: each return processes >= r new positions, so <= b/r <= R
   returns, hence <= R+1 generations.
4. Description length: log2(2R+3) <= log2(2+h) + log2(C_delta) with
   C_delta = 13 + 8/delta (n >= 1), so the per-copy rate is
   log2(2+h)/n + O_delta(1)/n.
5. Survivor count: p <= Mb/lambda + 1 < delta b/2 once lambda is large and b
   large; case 2 norm exponent (M+2+c')nb - lambda n (delta b/2) < 0.
6. Paper's example: A_ij = L^(i-j), L = D^(m^2), J = 2^m. Exact check for
   small m with D = 2: rank one, diagonal 1, below-diagonal entries divisible
   by L, above-diagonal magnitude <= 1/L, D^h A integral with h = m^2 (J-1),
   and log2(2+h) = m + 2 log2 m + O(1), the full leading term w_m = m.
"""
import math, random
from fractions import Fraction as F
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

rng = random.Random(30)
g1 = g2 = g3 = g4 = True
for _ in range(20000):
    n = rng.randint(1, 200); h = rng.randint(0, 10**6); b = rng.randint(1, 10**5)
    delta = rng.choice([0.5, 0.1, 0.01, 0.001]); M = rng.randint(1, 50)
    R = math.ceil(4 + 4*h/n + 4/delta); r = math.ceil(b/R)
    if h > 0 and not h*(r-1) < n*b/4: g1 = False
    d = math.floor((M+2)*n*b) + 1
    if not d - h*(r-1) >= math.ceil(M*n*b): g2 = False
    if not math.ceil(b/r) <= R + 1: g3 = False   # number of groups of >= r positions in b
    Cd = 13 + 8/delta
    if not math.log2(2*R+3) <= math.log2(2+h) + math.log2(Cd) + 1e-12: g4 = False
check("1  h(r-1) < nb/4", g1)
check("2  case-3 words land in D^ceil(Mnb) lattice", g2)
check("3  at most R+1 generations", g3)
check("4  log2(2R+3) <= log2(2+h) + log2(13 + 8/delta)", g4)

g5 = True
for M in [1, 5, 20]:
    for delta in [0.1, 0.01]:
        for cprime in [1, 10]:
            lam = max(4*M/delta, 2*(M+2+cprime)/delta) + 1
            for b in [10**3, 10**4]:
                p = M*b/lam + 1
                if not p < delta*b/2: g5 = False
                if not (M+2+cprime) - lam*delta/2 < 0: g5 = False
check("5  survivors have p < delta b/2; discarded branches are tiny once lambda is large", g5)

g6 = True
for m in [1, 2, 3]:
    J = 2**m; L = F(2)**(m*m)
    A = [[L**(i-j) for j in range(J)] for i in range(J)]
    # rank one: A_ij = L^i * L^-j
    if any(A[i][j] != L**i * L**(-j) for i in range(J) for j in range(J)): g6 = False
    for i in range(J):
        for j in range(J):
            x = A[i][j]
            if i == j and x != 1: g6 = False
            if i > j and (x / L).denominator != 1: g6 = False
            if i < j and abs(x) > 1/L: g6 = False
    hm = m*m*(J-1)
    if any(((F(2)**hm)*A[i][j]).denominator != 1 for i in range(J) for j in range(J)): g6 = False
    if ((F(2)**(hm-1))*A[0][J-1]).denominator == 1: g6 = False  # h is needed exactly
for m in [10, 20, 40, 80]:
    hm = m*m*(2**m - 1)
    lead = math.log2(2 + hm)
    if not (m <= lead <= m + 2*math.log2(m) + 1): g6 = False
check("6  paper's rank-one example: errors as stated, h = m^2(J-1) exact, log2(2+h) ~ m", g6)
print("ALL PASS" if ok else "SOME FAIL")
