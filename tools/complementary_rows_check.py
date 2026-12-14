"""Round 86: trunk attack on AC lem:cloud-complement and the dual presentations of
section B4 (L2657-2800), the duality v(U*) = -v(U) that the jet lower bound of
lem:hole-jets (round 85) uses.

 1 Sector arithmetic (L2738-2765). Soft-summing the sector values
   (2h + lambda/2) log r and (2h + lambda) log c - (lambda/2) log D + f/c at width
   2h + lambda/2 gives (2h + lambda/2) log D + f/D - (lambda/2)(c/D) log(D/c) + O(1/h);
   the correction is at most lambda/(2e) in absolute value, for every c.
 2 Why "mod o(D)" holds although the correction is a fixed fraction per dimension:
   the proof only gives f^opp(S^c) <= f(S) + (lambda/2) c log(D/c) and, with the hubs
   interchanged, f(S) <= f^opp(S^c) + (lambda/2) r log(D/r); the slack is at most
   lambda D/(2e), which is o(D) only because lambda <= B^{-1/2} -> 0 (AC L2043).
   The tensor entropy term w H(p) with w = O(B^{-1/2}) is o(D) for the same reason.
   Control: at a fixed lambda the slack is a fixed fraction of D.
 3 Model where the lemma is exact: for the singular-value model of the definition
   (f(U) = lambda sum log sigma_i(U), AC L2078) and dual rows G^{-T}, Jacobi's
   complementary-minor identity gives f(S) = f^opp(S^c) + lambda log|det G| exactly,
   for every subset S (random complex G, D up to 9, all subsets).
 4 Gram-Schmidt step (L2767-2773): with G = L Q, L block lower triangular with
   diagonal blocks G1 (on S) and G2, the dual rows on S^c are G2^{-T} times
   orthonormal dual rows, and log|det G| = log|det G1| + log|det G2|.
 5 Dual presentations (L2775-2790): subtracting the identities for (R, S) and R
   gives V_tot(dual) = -V_tot(A) in the same model.
"""
import itertools
import math
import random

import numpy as np

random.seed(86)
np.random.seed(86)
OK = True


def report(name, ok):
    global OK
    OK = OK and ok
    print(("PASS " if ok else "FAIL ") + name)


# ---------- 1 sector arithmetic ----------
ok1 = True
for _ in range(2000):
    D = random.randint(2, 500)
    r = random.randint(1, D - 1)
    c = D - r
    lam = random.uniform(1e-3, 1)
    h = 10 ** random.uniform(4, 7)
    f = random.uniform(-3, 3) * c
    W = 2 * h + lam / 2
    P1 = (2 * h + lam / 2) * math.log(r)
    P2 = (2 * h + lam) * math.log(c) - (lam / 2) * math.log(D) + f / c
    # soft sum: W log(e^{P1/W} + e^{P2/W}), computed stably
    m = max(P1, P2) / W
    soft = W * (m + math.log(math.exp(P1 / W - m) + math.exp(P2 / W - m)))
    claim = W * math.log(D) + f / D - (lam / 2) * (c / D) * math.log(D / c)
    ok1 &= abs(soft - claim) < 50 * (1 + abs(f) / c + lam * math.log(D)) ** 2 / h
    ok1 &= abs((lam / 2) * (c / D) * math.log(D / c)) <= lam / (2 * math.e) + 1e-15
report("1 soft sum of the two sectors gives the paper's value; correction <= lambda/(2e)", ok1)

# ---------- 2 slack is o(D) only because lambda -> 0 ----------
ok2 = True
fr_B = []
for B in (10 ** 2, 10 ** 4, 10 ** 8, 10 ** 16):
    lam = B ** -0.5
    D = 10 ** 6
    worst = max(0.5 * lam * c * math.log(D / c) for c in range(1, D, 997)) / D
    w = 1.0 / (2 * math.sqrt(B))
    ent = w * math.log(B ** 3)  # polynomially many blocks
    fr_B.append((B, round(worst, 6), round(ent, 6)))
ok2 &= fr_B[-1][1] < 1e-8 and fr_B[-1][2] <= 1e-6
ok2 &= all(fr_B[i][1] > fr_B[i + 1][1] for i in range(len(fr_B) - 1))
fixed = 0.5 * 0.3 * (10 ** 6 / math.e) / 10 ** 6
ok2 &= fixed > 0.05
report("2 slack per dimension (B, slack/D, entropy/D) = %s tends to 0; at fixed lambda = 0.3 it stays %.3f" % (fr_B, fixed), ok2)


# ---------- 3 exact model: Jacobi ----------
def f_rows(U, lam):
    if U.shape[0] == 0:
        return 0.0
    s = np.linalg.svd(U, compute_uv=False)
    return lam * float(np.sum(np.log(s)))


ok3 = True
count = 0
for D in range(2, 10):
    for _ in range(3):
        G = np.random.randn(D, D) + 1j * np.random.randn(D, D)
        H = np.linalg.inv(G).T  # dual rows
        lam = random.uniform(0.01, 1)
        ldet = math.log(abs(np.linalg.det(G)))
        idx = list(range(D))
        subsets = itertools.chain.from_iterable(itertools.combinations(idx, k) for k in range(D + 1))
        for S in subsets:
            Sc = [i for i in idx if i not in S]
            lhs = f_rows(G[list(S), :], lam)
            rhs = f_rows(H[Sc, :], lam) + lam * ldet
            ok3 &= abs(lhs - rhs) < 1e-8 * (1 + abs(lhs))
            count += 1
report("3 singular-value model: f(S) = f^opp(S^c) + lambda log|det G| exactly on %d subsets" % count, ok3)

# ---------- 4 Gram-Schmidt split ----------
ok4 = True
for _ in range(200):
    D = random.randint(2, 9)
    r = random.randint(1, D - 1)
    G = np.random.randn(D, D) + 1j * np.random.randn(D, D)
    # orthonormal basis starting with the rows in S (first r rows): QR of G^H
    Qh, Rh = np.linalg.qr(G.conj().T)
    L = Rh.conj().T  # G = L Q with Q = Qh^H, L lower triangular
    Q = Qh.conj().T
    ok4 &= np.allclose(L @ Q, G)
    ok4 &= np.allclose(L[:r, r:], 0)
    G1, G2 = L[:r, :r], L[r:, r:]
    H = np.linalg.inv(G).T
    Qd = np.linalg.inv(Q).T
    ok4 &= np.allclose(H[r:, :], np.linalg.inv(G2).T @ Qd[r:, :])
    ok4 &= abs(math.log(abs(np.linalg.det(G))) - math.log(abs(np.linalg.det(G1))) - math.log(abs(np.linalg.det(G2)))) < 1e-9
report("4 dual rows on S^c are G2^{-T} times orthonormal dual rows; log|det G| splits", ok4)

# ---------- 5 dual presentation volume ----------
ok5 = True
for _ in range(300):
    D = random.randint(3, 9)
    nR = random.randint(0, D - 2)
    nS = random.randint(1, D - nR - 1) if D - nR - 1 >= 1 else 1
    G = np.random.randn(D, D) + 1j * np.random.randn(D, D)
    H = np.linalg.inv(G).T
    lam = 0.37
    R = list(range(nR))
    S = list(range(nR, nR + nS))
    T = list(range(nR + nS, D))
    V = f_rows(G[R + S, :], lam) - f_rows(G[R, :], lam)
    Vd = f_rows(H[T + S, :], lam) - f_rows(H[T, :], lam)
    ok5 &= abs(V + Vd) < 1e-8
report("5 dual presentation (equations T, outputs S at the opposite hub) has total volume -V_tot(A)", ok5)

print("ALL PASS" if OK else "SOME FAIL")
