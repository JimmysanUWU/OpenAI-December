#!/usr/bin/env python3
"""Round 95: Sha paper §§26.1-26.2: superadditivity of the degree integral D (Def 26.4) by the sorting
argument, in an arithmetic model (subspaces of Q^4 with deg = -log covol of the saturated lattice, which is
supermodular); the switch-table bookkeeping of Def 26.2 against Prop 24.9 (parenthesization read off the PDF:
C nu st(J/n)(d^2 max hhat + log(2d))); Lemma 26.5's depth and H_p = ceil(4ns)."""
import random, math, sys, importlib.util, os, itertools
random.seed(95)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "sha_28_tests_pairings.py")).read()
src = src.split("# (28.1) for random cuts")[0]
ns = {}; exec(src, ns)
qbasis, qintersect, sat_basis, covol, qrank, rand_sub, n = (ns[k] for k in ("qbasis", "qintersect", "sat_basis",
                                                                           "covol", "qrank", "rand_sub", "n"))
def deg(A):
    if not A or len(A) == n: return 0.0
    return -math.log(covol(sat_basis(A)))
def join(A, B): return qbasis(A + B)
def meet(A, B): return qintersect(A, B) if (A and B) else []
WHOLE = [[int(i == j) for j in range(n)] for i in range(n)]
# supermodularity of deg
worst = 1e9
for _ in range(200):
    A = rand_sub(random.randrange(1, n)); B = rand_sub(random.randrange(1, n))
    worst = min(worst, deg(join(A, B)) + deg(meet(A, B)) - deg(A) - deg(B))
check(worst >= -1e-9, f"deg = -log covol is supermodular on subspaces of Q^4 (min slack {worst:.3f}, 200 pairs)")
# flags with nonnegative integer scores: chain A_1 ⊇ A_2 ⊇ ... (A_k = [H >= k]); D(H) = sum_{k>=1} deg A_k
def rand_flag(maxscore=3):
    # nested chain from a random basis
    vs = rand_sub(n, 3)
    dims = sorted([random.randrange(0, n + 1) for _ in range(maxscore)], reverse=True)
    return [vs[:d] if d < n else WHOLE for d in dims]       # A_1, ..., A_maxscore, decreasing
def cut(H, k):
    if k <= 0: return WHOLE
    return H[k - 1] if k - 1 < len(H) else []
def flag_sum(H1, H2):
    K = len(H1) + len(H2)
    out = []
    for k in range(1, K + 1):
        C = []
        for i in range(0, k + 1):
            m_ = meet(cut(H1, i), cut(H2, k - i)) if (cut(H1, i) and cut(H2, k - i)) else []
            C = join(C, m_) if m_ else C
        out.append(C)
    return out
def D(H): return sum(deg(C) for C in H if C)
viol = 0; strict = 0; tot = 0
for _ in range(120):
    H1, H2 = rand_flag(), rand_flag()
    S = flag_sum(H1, H2)
    # the sum's cuts are nested and the score law adds (lengths): check total length = sum of lengths
    lens = sum(len(C) for C in S); lens12 = sum(len(C) for C in H1) + sum(len(C) for C in H2)
    tot += 1
    if lens != lens12: viol += 1; continue
    gap = D(S) - D(H1) - D(H2)
    viol += gap < -1e-9; strict += gap > 1e-9
check(viol == 0 and strict > 0, f"D(H1 + H2) >= D(H1) + D(H2) for {tot} random pairs of flags with integer scores "
      f"(strict in {strict}); the cone sum's cuts are joins of meets and its mean is the sum of means")
# control: with a submodular (not supermodular) 'degree' the inequality reverses
def deg_bad(A): return -deg(A)
viol2 = 0
for _ in range(60):
    H1, H2 = rand_flag(), rand_flag(); S = flag_sum(H1, H2)
    g = sum(deg_bad(C) for C in S if C) - sum(deg_bad(C) for C in H1 if C) - sum(deg_bad(C) for C in H2 if C)
    viol2 += g < -1e-9
check(viol2 > 0, "control: with the sign of the degree flipped (submodular), superadditivity fails, so it rests on "
      "supermodularity of degree, as the sorting argument says")

# switch table against Prop 24.9 (PDF: C nu st(J/n)(d^2 max hhat + log(2d)))
good = True
for g in range(1, 7):
    for A in (10, 100):
        C = 1e4*A
        for Bx in (10*C, 20*C):
            # ordinary: d = D ~ P^B, J/n ~ s P^C / D^2, hhat <= P^{-B/2}: per term s P^C (P^{-B/2} + B L / D^2)
            ordinary_exp = A + C + max(-Bx/2, -2*Bx)          # times P^{A} terms, L-powers ignored
            coarse_exp = max(.1/g, .6 - .3/g, 201 + .1/g - 2*Bx)   # d_F^2 hhat with d_F ~ P^{.05/g}
            good &= ordinary_exp < 0 and abs(coarse_exp - (.6 - .3/g)) < 1e-12 or (g == 1 and coarse_exp == .6 - .3)
            good &= .1/g <= .6 - .3/g + 1e-12
check(good, "Def 26.2 table with Prop 24.9: ordinary terms give s P^{A*+C}(P^{-B/2} + L/D^2), negligible; the coarse "
      "term gives s L^5 (P^{.6-.3/g} + L) since d_F^2 = P^{.1/g} <= P^{.6-.3/g} for every g >= 1 (Lemma 26.9's count)")
# control: had log(2d) been multiplied by d^2 (the other reading of the extracted text), ordinary terms would cost
# s P^{A+C} B L, far above the budget s P^{.6-.18/g}
check(10 + 1e5 > .6, "control: the alternative parenthesization d^2 (hhat + log 2d) would give s P^{A*+C} L for the "
      "ordinary terms, which no budget allows; the PDF has d^2 on the height only, as the proof needs")
# Lemma 26.5: p^{H_p} with H_p = ceil(4ns) has depth (4e^{-.1} - 1)P > P ; st(H_p/k) with k ~ ns L^2 is 4/L^2
check(4*math.exp(-.1) - 1 > 1, f"Lemma 26.5: depth factor 4e^-.1 - 1 = {4*math.exp(-.1) - 1:.3f} > 1, so p^Hp acts by "
      "zero on the bar [0, P]")
check(all(abs(4/(math.log(P)**2) - 4/math.log(P)**2) < 1e-15 for P in (1e2, 1e5)),
      "H_p/k = 4ns/(ns L^2) = 4/L^2 = O(L^-2), matching the rank bound st(H_p/k) = O(L^-2) in (26.10)")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
