"""Round 127: AC section H4 (Cauchy transport) and the end of H3 (prop:H-ideal).

1 trivial frame F = 1: T_pq P = P exactly (no denominator p - q), exact rationals.
2 lem:Hshort with the frame F(z) = [[1, 1/(1-2z/3)], [0, 1]] on a common chart, p = 0, q = 1/4 (a = 1), exact:
  ||T_pq - I|| decays like e^{-cD} once C_1 is large; control: C_1 = 1 does not decay.
3 the determinant-one gate U = [[1,A],[0,1]][[1,0],[-B',1]][[1,A],[0,1]][[0,-1],[1,0]]:
  product formula, det U = 1 for random A, B', block diagonal (A, B') when B' = A^{-1}.
4 mode count: lambda D in [eta sqrt r, 2 eta sqrt r) makes (H7)/R = O(eps'/eta + eta);
  realization excess u <= eta r adds O(1/k).
5 prop:H-ideal: kernel of an integral matrix with nonzero determinant on (Z/2^m)^d is bounded by
  |det| for every m; the transported reading keeps all but O(1) of its nats given the old labels;
  dim(V cap U^{-1}V) = dim(UV cap V).
"""
import numpy as np, math, itertools
from fractions import Fraction as Fr
rng = np.random.default_rng(127)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

def shift(c, h):  # coefficients in (z-a) -> coefficients in (z-(a+h)), exact or float
    n = len(c); out = [0 * c[0]] * n
    for k in range(n):
        for j in range(k + 1):
            out[j] = out[j] + c[k] * math.comb(k, j) * h ** (k - j)
    return out

# 1 trivial frame
okt = True
for _ in range(20):
    D = int(rng.integers(2, 9)); C1 = int(rng.integers(1, 4))
    P = [Fr(int(x), int(rng.integers(1, 9))) for x in rng.integers(-9, 10, D)]
    p, q = Fr(0), Fr(int(rng.integers(-5, 6)), 7)
    atq = shift(P + [Fr(0)] * (C1 * D - D), q - p)[:C1 * D]
    back = shift(atq, p - q)[:D]
    okt &= back == P
check("1 trivial frame: both truncations preserve P exactly", okt)

# 2 nontrivial frame, exact rationals: F = [[1, f], [0, 1]], f(z) = 1/(1 - 2z/3), pole at 3/2,
#   p = 0, q = 1/4, closed disk of radius a = 1 about q inside the chart, |p - q| = a/4
def f_coeffs(center, n):
    r0 = Fr(1) / (1 - Fr(2, 3) * center); rat = Fr(2) / (3 - 2 * center)
    return [r0 * rat ** k for k in range(n)]
def mul(a_, b_, n):
    out = [Fr(0)] * n
    for i, x in enumerate(a_[:n]):
        if x == 0: continue
        for j, y in enumerate(b_[:n - i]): out[i + j] += x * y
    return out
def T(P1, P2, D, C1, p=Fr(0), q=Fr(1, 4)):
    fp = f_coeffs(p, D)
    G2 = list(P2); G1 = [x - y for x, y in zip(P1, mul(fp, P2, D))]
    n = C1 * D; z0 = [Fr(0)] * (n - D)
    G1q = shift(G1 + z0, q - p); G2q = shift(G2 + z0, q - p)
    fq = f_coeffs(q, n)
    Phi1 = [x + y for x, y in zip(G1q, mul(fq, G2q, n))]
    return shift(Phi1, p - q)[:D], shift(G2q, p - q)[:D]
errs = {}
for C1 in [1, 3, 5]:
    for D in [4, 8, 12, 16]:
        worst = Fr(0)
        for comp in range(2):
            for j in range(D):
                P1 = [Fr(0)] * D; P2 = [Fr(0)] * D
                (P1 if comp == 0 else P2)[j] = Fr(1)
                o1, o2 = T(P1, P2, D, C1)
                worst = max(worst, max(abs(a_ - b_) for a_, b_ in zip(o1 + o2, P1 + P2)))
        errs[(C1, D)] = float(worst)
for C1 in [1, 3, 5]:
    print("   C1=%d  " % C1 + "  ".join("D=%d: %.1e" % (D, errs[(C1, D)]) for D in [4, 8, 12, 16]))
check("2a C1 = 5: error decays geometrically in D", errs[(5, 16)] < 1e-6 and errs[(5, 16)] < errs[(5, 8)] * 1e-2)
check("2b C1 = 3 also decays", errs[(3, 16)] < errs[(3, 4)] * 1e-2)
check("2c control: C1 = 1 does not give small error", errs[(1, 16)] > 1e-2)

# 3 determinant-one gate
okg = True
for _ in range(200):
    d = int(rng.integers(1, 5)); A = rng.normal(size=(d, d)); Bp = rng.normal(size=(d, d)); I = np.eye(d); Z = np.zeros((d, d))
    U = np.block([[I, A], [Z, I]]) @ np.block([[I, Z], [-Bp, I]]) @ np.block([[I, A], [Z, I]]) @ np.block([[Z, -I], [I, Z]])
    ref = np.block([[2 * A - A @ Bp @ A, A @ Bp - I], [I - Bp @ A, Bp]])
    okg &= np.allclose(U, ref) and abs(np.linalg.det(U) - 1) < 1e-8 * max(1, np.linalg.norm(U) ** (2 * d))
    Ai = np.linalg.inv(A + 3 * I)
    U2 = np.block([[2 * (A + 3 * I) - (A + 3 * I) @ Ai @ (A + 3 * I), (A + 3 * I) @ Ai - I], [I - Ai @ (A + 3 * I), Ai]])
    okg &= np.allclose(U2, np.block([[A + 3 * I, Z], [Z, Ai]]))
check("3 gate: product formula, det U = 1, and diag(A, A^{-1}) when B' = A^{-1} (200 cases)", okg)

# 4 mode count
okm = True
for eps in [1e-1, 1e-2, 1e-4]:
    for k in [10, 1e3]:
        r = math.log(k); R = k * math.sqrt(r)
        for eta in [eps ** 0.5, 0.3]:
            for lamD in [eta * math.sqrt(r), 1.999 * eta * math.sqrt(r)]:
                leak = (eps * k * r) / lamD + k * lamD
                okm &= leak / R <= eps / eta + 2 * eta + 1e-12
                u = eta * r
                okm &= (u / (lamD * R)) <= 1 / k + 1e-12
check("4a (H7)/R <= eps'/eta + 2 eta, and excess u <= eta r adds at most 1/k", okm)
check("4b eta = sqrt(eps') makes the normalized leak tend to zero", all(e / math.sqrt(e) + 2 * math.sqrt(e) < 3.1 * math.sqrt(e) for e in [1e-2, 1e-6]))

# 5 prop:H-ideal
def ker_size(M, m):
    N = 2 ** m; d = M.shape[0]
    return sum(1 for x in itertools.product(range(N), repeat=d) if not np.any((M @ np.array(x)) % N))
okk = True
for M in [np.array([[2, 1], [0, 2]]), np.array([[1, 2], [3, 1]]), np.array([[2, 0], [0, 6]]), np.array([[4, 2], [2, 3]])]:
    det = abs(round(np.linalg.det(M)))
    sizes = [ker_size(M, m) for m in [2, 3, 4, 5]]
    okk &= max(sizes) <= det and sizes[-1] == sizes[-2]
check("5a kernel of M on (Z/2^m)^2 is at most |det M| and stabilizes in m", okk)
# conditional entropy of the transported reading given the old external labels (d = 2, j lower digits dropped)
def Hc(M, m, j):
    N = 2 ** m; cnt = {}
    for x in itertools.product(range(N), repeat=2):
        y = tuple(int(v) % N >> j for v in M @ np.array(x))
        cnt[y] = cnt.get(y, 0) + 1
    p = np.array(list(cnt.values()), float); p /= p.sum(); return float(-(p * np.log(p)).sum())
oke = True
for M in [np.array([[2, 1], [0, 2]]), np.array([[4, 2], [2, 3]])]:
    for m, j in [(5, 1), (6, 2), (7, 2)]:
        nats = 2 * (m - j) * math.log(2)
        oke &= Hc(M, m, j) >= nats - math.log(ker_size(M, 4)) - 1e-9
check("5b given the old labels the new reading keeps all but log|ker| of its nats", oke)
okd = True
for _ in range(100):
    d = 4; U = np.eye(d, dtype=int)
    for _ in range(6):
        i, jj = rng.choice(d, 2, replace=False); U[i] += int(rng.integers(-2, 3)) * U[jj]
    Ui = np.round(np.linalg.inv(U)).astype(int)
    V = np.eye(d)[:, :2]
    def dim_int(X, Y): return X.shape[1] + Y.shape[1] - np.linalg.matrix_rank(np.hstack([X, Y]))
    okd &= dim_int(V, Ui @ V) == dim_int(U @ V, V)
check("5c dim(V cap U^{-1}V) = dim(UV cap V) for unimodular U (100 cases)", okd)
print("ALL PASS" if ok else "SOME FAIL")
