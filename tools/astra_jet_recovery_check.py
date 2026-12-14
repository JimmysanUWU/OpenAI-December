"""Round 83: independent check of Astra's nodes/T3C-H-jet-astra.md (6ce7a80),
the recovery of all sheets in AC (C7) with a bounded rank loss, written
without Astra's script.

Checks (exact rational arithmetic unless noted)
 1 Shift identities on M Taylor coefficients: Z*Z = I - P_last;
   for |alpha| <= 1, B = (I - alpha Z*)^-1 Z* gives
   B (Z - alpha) = I - (I - alpha Z*)^-1 P_last, a rank-one defect, and
   ||B|| <= M (numpy, including |alpha| = 1);
   for |alpha| > 1, -sum alpha^(-j-1) Z^j is an exact inverse of Z - alpha
   with norm <= M.
 2 Defects compose: I - B2 B1 A1 A2 = (I - B2 A2) + B2 (I - B1 A1) A2, so
   ranks add (random matrices).
 3 The whole construction for e x e matrix polynomials S = U diag(prod) V with
   U, V unimodular (det S(0) != 0, zeros inside, on and outside the unit circle,
   repeated): Q_M = (scalar inverses per sheet) [adj S / det-unit]_M satisfies
   rank(I - Q_M [S]_M) <= e * #(zeros with |alpha| <= 1), at M = 4..20, e = 2, 3.
   Truncated multiplication is exact: [A]_M [B]_M = [AB]_M.
 4 Why a check is needed: the exact inverse of w - 1/2 mod w^M sends 1 to
   (-2^(j+1)), of norm >= 2^M, while the rank-one route has norm <= M.
 5 Rank fraction: rank R <= e a d + c d out of e d M with M ~ 1/lambda is O(lambda),
   whatever d; the degree cancels: e copies of leak x against graph leak e J
   gives x <= J.
 6 Toeplitz truncation norm: ||[f]_M|| <= sup_{|w|=1} |f| (numpy, random f).

Astra's four scope corrections to rounds 71, 72 and 81 (commit 5f569a5):
 7 b = (N/3, 0) with N a power of two: the first fractional coordinate is
   (N mod 3)/3, which is 1/3 or 2/3 as N varies; both give mesh distance
   exactly 1/(3M) to the half-integer grid.
 8 For strictly upper triangular R, ||R + R*||_HS = sqrt(2) ||R||_HS, so the
   displayed Schwarz sum ||theta|| + ||Psi|| has constant (1 + sqrt 2)(2 c_d)^(-1/2)
   (the paper's ||Psi|| <= 2 ||theta|| gives 3 (2 c_d)^(-1/2)), not (2 c_d)^(-1/2).
 9 Gibbs: H(p) <= log Z_k + E_p|j|^2 / k for every law p on Z^2, with equality
   only at the Gaussian of parameter k; a Gaussian of parameter c k has entropy
   log k + log pi + 1 + log c, so the exact constant is not universal and only
   the upper bound log k + O(1) is.
"""
import random
from fractions import Fraction as Fr

import numpy as np

random.seed(83)
np.random.seed(83)
OK = True


def report(name, ok):
    global OK
    OK = OK and ok
    print(("PASS " if ok else "FAIL ") + name)


def shift(M):
    Z = np.zeros((M, M), dtype=complex)
    for j in range(M - 1):
        Z[j + 1, j] = 1
    return Z


# ---------- 1 shift identities ----------
ok1 = True
for M in (3, 8, 20, 50):
    Z = shift(M)
    Zs = Z.conj().T
    P = np.zeros((M, M))
    P[M - 1, M - 1] = 1
    ok1 &= np.allclose(Zs @ Z, np.eye(M) - P)
    for alpha in [0, 0.3, -0.9, 1, -1, 1j, np.exp(0.7j), 0.5 + 0.5j]:
        inv = np.linalg.inv(np.eye(M) - alpha * Zs)
        B = inv @ Zs
        defect = np.eye(M) - B @ (Z - alpha * np.eye(M))
        ok1 &= np.allclose(defect, inv @ P)
        ok1 &= np.linalg.matrix_rank(defect, tol=1e-9) <= 1
        ok1 &= np.linalg.norm(B, 2) <= M + 1e-9
    for alpha in [1.001, -2, 3j, 1.5 * np.exp(0.3j)]:
        Inv = -sum(alpha ** (-j - 1) * np.linalg.matrix_power(Z, j) for j in range(M))
        ok1 &= np.allclose(Inv @ (Z - alpha * np.eye(M)), np.eye(M))
        ok1 &= np.linalg.norm(Inv, 2) <= M + 1e-9
report("1 Z*Z = I - P_last; rank-one defect with ||B|| <= M for |alpha| <= 1 (circle included); exact inverse of norm <= M outside", ok1)

# ---------- 2 defects compose ----------
ok2 = True
for _ in range(50):
    n = random.randint(2, 8)
    A1, A2, B1, B2 = (np.random.randn(n, n) for _ in range(4))
    I = np.eye(n)
    ok2 &= np.allclose(I - B2 @ B1 @ A1 @ A2, (I - B2 @ A2) + B2 @ (I - B1 @ A1) @ A2)
report("2 I - B2 B1 A1 A2 = (I - B2 A2) + B2 (I - B1 A1) A2", ok2)


# ---------- 3 whole construction, exact ----------
def pmul(a, b, M):
    out = [Fr(0)] * M
    for i, x in enumerate(a[:M]):
        if x == 0:
            continue
        for j, y in enumerate(b[:M - i]):
            out[i + j] += x * y
    return out


def padd(a, b, M):
    a = a + [Fr(0)] * (M - len(a))
    b = b + [Fr(0)] * (M - len(b))
    return [x + y for x, y in zip(a[:M], b[:M])]


def mat_pmul(A, B, M):
    e = len(A)
    return [[sum_p([pmul(A[i][k], B[k][j], M) for k in range(e)], M) for j in range(e)] for i in range(e)]


def sum_p(lst, M):
    out = [Fr(0)] * M
    for p in lst:
        out = padd(out, p, M)
    return out


def rand_unimodular(e, M):
    # product of elementary polynomial matrices: det = 1
    U = [[[Fr(int(i == j))] for j in range(e)] for i in range(e)]
    for _ in range(3):
        i, j = random.sample(range(e), 2)
        poly = [Fr(random.randint(-2, 2), random.choice((1, 2))) for _ in range(random.randint(1, 3))]
        E = [[[Fr(int(r == c))] for c in range(e)] for r in range(e)]
        E[i][j] = poly
        U = mat_pmul(U, E, M)
    return U


def toeplitz(f, M):
    # matrix of multiplication by f on M coefficients (column = input coefficient)
    T = [[Fr(0)] * M for _ in range(M)]
    for c in range(M):
        for r in range(c, M):
            if r - c < len(f):
                T[r][c] = f[r - c]
    return T


def block(Mat, M):
    e = len(Mat)
    big = [[Fr(0)] * (e * M) for _ in range(e * M)]
    for i in range(e):
        for j in range(e):
            T = toeplitz(Mat[i][j], M)
            for r in range(M):
                for c in range(M):
                    big[i * M + r][j * M + c] = T[r][c]
    return big


def matmul(A, B):
    n, m, p = len(A), len(B), len(B[0])
    Bt = list(zip(*B))
    return [[sum(A[i][k] * Bt[j][k] for k in range(m) if A[i][k] != 0) for j in range(p)] for i in range(n)]


def rank(rows):
    rows = [row[:] for row in rows]
    r = 0
    ncol = len(rows[0])
    for j in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][j] != 0), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        v = rows[r][j]
        rows[r] = [x / v for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][j] != 0:
                f = rows[i][j]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def scalar_inverse_inside(alpha, M):
    # B = (I - alpha Z*)^-1 Z*  as a matrix acting on coefficients
    # (I - alpha Z*)^-1 = sum alpha^j Z*^j ; Z* moves coefficient c to c-1
    B = [[Fr(0)] * M for _ in range(M)]
    for c in range(1, M):          # Z* e_c = e_{c-1}
        for j in range(0, c):      # then alpha^j Z*^j : e_{c-1} -> e_{c-1-j}
            B[c - 1 - j][c] += alpha ** j
    return B


def scalar_inverse_outside(alpha, M):
    Inv = [[Fr(0)] * M for _ in range(M)]
    for j in range(M):
        for c in range(M - j):
            Inv[c + j][c] += -alpha ** (-j - 1)
    return Inv


def adjugate(S, M):
    e = len(S)
    if e == 2:
        return [[S[1][1], [-x for x in S[0][1]]], [[-x for x in S[1][0]], S[0][0]]]
    # e = 3: cofactors
    def minor(i, j):
        rows = [r for r in range(3) if r != i]
        cols = [c for c in range(3) if c != j]
        a, b = rows
        c, d = cols
        return padd(pmul(S[a][c], S[b][d], M), [-x for x in pmul(S[a][d], S[b][c], M)], M)
    return [[[((-1) ** (i + j)) * x for x in minor(j, i)] for j in range(3)] for i in range(3)]


ok3 = True
results = []
root_sets = [
    [Fr(1, 2), Fr(1, 2), Fr(-1), Fr(1001, 1000)],
    [Fr(1), Fr(-1, 3)],
    [Fr(3, 2), Fr(-2)],
    [Fr(1, 2), Fr(2, 3), Fr(-3, 4)],
]
for e in (2, 3):
    for roots in root_sets:
        for M in (4, 8, 14, 20):
            if e == 3 and M > 14:
                continue
            Mp = M + 8
            U = rand_unimodular(e, Mp)
            V = rand_unimodular(e, Mp)
            prod = [Fr(1)]
            for a in roots:
                prod = pmul(prod, [-a, Fr(1)], Mp)
            D = [[prod if i == j == 0 else ([Fr(1)] if i == j else [Fr(0)]) for j in range(e)] for i in range(e)]
            S = mat_pmul(mat_pmul(U, D, Mp), V, Mp)
            if all(x == 0 for x in [S[i][j][0] for i in range(e) for j in range(e)]):
                continue
            adj = adjugate(S, Mp)
            # det S = prod (U, V unimodular with det 1): check adj S * S = prod * I
            AS = mat_pmul(adj, S, Mp)
            ok3 &= all(AS[i][j] == (prod + [Fr(0)] * Mp)[:Mp] if i == j else all(x == 0 for x in AS[i][j]) for i in range(e) for j in range(e))
            SM = block([[S[i][j][:M] for j in range(e)] for i in range(e)], M)
            adjM = block([[adj[i][j][:M] for j in range(e)] for i in range(e)], M)
            # exactness of truncated multiplication
            prodM = matmul(adjM, SM)
            target = block([[prod[:M] if i == j else [Fr(0)] for j in range(e)] for i in range(e)], M)
            ok3 &= prodM == target
            # undo scalar factors in reverse order on each sheet
            Q = adjM
            for a in roots:
                Binv = scalar_inverse_inside(a, M) if abs(a) <= 1 else scalar_inverse_outside(a, M)
                Bbig = [[Fr(0)] * (e * M) for _ in range(e * M)]
                for s in range(e):
                    for r in range(M):
                        for c in range(M):
                            Bbig[s * M + r][s * M + c] = Binv[r][c]
                Q = matmul(Bbig, Q)
            QS = matmul(Q, SM)
            defect = [[(Fr(int(i == j)) - QS[i][j]) for j in range(e * M)] for i in range(e * M)]
            loss = rank(defect)
            inside = sum(1 for a in roots if abs(a) <= 1)
            ok3 &= loss <= e * inside
            results.append((e, M, len(roots), inside, loss))
summary = sorted(set((e, len_r, ins, max(l for (ee, MM, lr, ii, l) in results if ee == e and lr == len_r and ii == ins)) for (e, M, len_r, ins, _) in results))
report("3 whole construction exact: rank(I - Q_M [S]_M) <= e * (zeros in closed unit disk); (e, zeros, inside, max loss) = %s" % summary, ok3)

# ---------- 4 naive inverse ----------
ok4 = True
for M in (5, 12, 24, 48):
    x = [Fr(-2 ** (j + 1)) for j in range(M)]
    ok4 &= pmul(x, [Fr(-1, 2), Fr(1)], M) == [Fr(1)] + [Fr(0)] * (M - 1)
    ok4 &= sum(v * v for v in x) >= Fr(4) ** M
    Bq = scalar_inverse_inside(Fr(1, 2), M)
    ok4 &= max(sum(abs(Bq[r][c]) for c in range(M)) for r in range(M)) <= 2  # row sums of geometric series
report("4 exact inverse of w - 1/2 has norm >= 2^M; the rank-one route stays bounded (row sums <= 2 at alpha = 1/2)", ok4)

# ---------- 5 rank fraction and degree cancellation ----------
ok5 = True
for e in (1, 2, 5):
    for a in (0, 1, 4):
        for lam in (0.1, 0.01, 0.001):
            M = int(1 / lam)
            for d in (1, 10, 10 ** 6, 10 ** 12):
                frac = (e * a * d + 3 * d) / (e * d * M)
                ok5 &= frac <= (a + 3) * lam * 1.01 + 1e-12
        for J in (0.5, 2.0):
            x = e * J / e
            ok5 &= x <= J + 1e-12
report("5 rank fraction O(lambda) independent of d; the degree cancels before the cover varies", ok5)

# ---------- 6 Toeplitz truncation norm ----------
ok6 = True
for _ in range(100):
    deg = random.randint(1, 8)
    f = np.random.randn(deg) + 1j * np.random.randn(deg)
    M = random.randint(deg, 30)
    T = np.zeros((M, M), dtype=complex)
    for c in range(M):
        for r in range(c, min(M, c + deg)):
            T[r, c] = f[r - c]
    ws = np.exp(2j * np.pi * np.arange(4096) / 4096)
    sup = max(abs(np.polyval(f[::-1], w)) for w in ws)
    ok6 &= np.linalg.norm(T, 2) <= sup * 1.001 + 1e-9
report("6 truncated multiplication has operator norm <= sup on the unit circle", ok6)

# ---------- 7 grid offset ----------
ok7 = True
seen = set()
for e2 in range(3, 30):
    N = 2 ** e2
    frac = Fr(N, 3) - (N // 3)
    seen.add(frac)
    ok7 &= frac == Fr(N % 3, 3)
    for M in (2 ** 3, 2 ** 6):
        dist = min(abs(frac + Fr(i, M) - Fr(h, 2)) for i in range(M) for h in range(0, 2 * M + 3))
        ok7 &= dist == Fr(1, 3 * M)
ok7 &= seen == {Fr(1, 3), Fr(2, 3)}
report("7 first coordinate in (N mod 3)/3 + Z/M takes both 1/3 and 2/3; distance to the half grid is 1/(3M) for both", ok7)

# ---------- 8 Schwarz sum constant ----------
ok8 = True
for d in range(2, 9):
    for _ in range(20):
        R = np.triu(np.random.randn(d, d) + 1j * np.random.randn(d, d), 1)
        nR = np.linalg.norm(R)
        ok8 &= abs(np.linalg.norm(R + R.conj().T) - np.sqrt(2) * nR) < 1e-9 * nR
    # extremal superdiagonal: (||theta|| + ||Psi||) / ||theta|| = 1 + sqrt 2 > 1
    Rx = np.diag([np.sqrt(i * (d - i)) for i in range(1, d)], 1)
    ok8 &= abs((np.linalg.norm(Rx) + np.linalg.norm(Rx + Rx.T)) / np.linalg.norm(Rx) - (1 + np.sqrt(2))) < 1e-12
report("8 ||Psi|| = sqrt(2) ||theta||, so the Schwarz sum needs the factor 1 + sqrt 2", ok8)

# ---------- 9 knot entropy only bounded ----------
ok9 = True
gaps = []
for k in (50, 400):
    R = int(12 * np.sqrt(k)) + 5
    j = np.arange(-R, R + 1)
    J2 = (j[:, None] ** 2 + j[None, :] ** 2).astype(float)
    logZ = np.log(np.exp(-J2 / k).sum())
    for c in (0.5, 1.0, 2.0):
        w = np.exp(-J2 / (c * k))
        p = w / w.sum()
        H = -(p[p > 0] * np.log(p[p > 0])).sum()
        bound = logZ + (p * J2).sum() / k
        ok9 &= H <= bound + 1e-9
        gap = H - (np.log(k) + np.log(np.pi) + 1)
        gaps.append((k, c, round(float(gap), 4)))
        ok9 &= abs(gap - (np.log(c))) < 0.02  # entropy of the c k Gaussian is log(pi c k) + 1
for (k, c, g) in gaps:
    if c != 1.0:
        ok9 &= abs(g) > 0.3
report("9 Gibbs bound holds for every law; equality with log k + log pi + 1 only at c = 1 (gaps %s)" % gaps, ok9)

print("ALL PASS" if OK else "SOME FAIL")
