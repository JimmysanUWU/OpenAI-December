"""Round 35: RH Lemma 7.12 (separating permutations), the parts that can be checked by computation.

1. Walsh matrix H on F_2^m: H^2 = D*I, so H^{-1} = H/D, while the shear [[1,H],[0,1]] is integral and unimodular.
2. The transposition of F_2^m x F_2^m is three additions (XOR swap), and conjugating an addition by H on the index
   being changed gives the diagonal sign (-1)^{a.b} (character orthogonality), as the proof uses.
3. The greedy count for D = 2^{n r0} block-preserving permutations pairwise differing on >= r0/2 positions:
   available >= 2^{4 n r0 - O(r0)}, each choice excludes <= 2^{r0 + 2 n r0}; check log2 counts exactly.
4. Close Gaussian pairs: P(|y - y'| < delta sqrt n) <= (C delta)^n; with 2^{8n} pairs per block the union bound
   (256 C delta)^n -> 0 for small delta. Check the density-times-volume bound against the exact chi-square tail.
"""
import itertools, math
import numpy as np

def gammainc_lower_reg(a, x, terms=4000):
    # series: P(a,x) = x^a e^-x / Gamma(a+1) * sum_k x^k / ((a+1)...(a+k))
    term = 1.0; tot = 1.0
    for k in range(1, terms):
        term *= x / (a + k); tot += term
        if term < 1e-18 * tot: break
    return math.exp(a * math.log(x) - x - math.lgamma(a + 1)) * tot
ok = True
for m in (1, 2, 3):
    D = 2 ** m
    pts = list(itertools.product((0, 1), repeat=m))
    H = np.array([[(-1) ** (sum(x * y for x, y in zip(a, b)) % 2) for b in pts] for a in pts])
    ok &= np.array_equal(H @ H, D * np.eye(D, dtype=int))
    S = np.block([[np.eye(D, dtype=int), H], [np.zeros((D, D), dtype=int), np.eye(D, dtype=int)]])
    ok &= round(abs(np.linalg.det(S))) == 1
    idx = {(a, b): i for i, (a, b) in enumerate(itertools.product(range(D), range(D)))}
    xor = lambda a, b: pts.index(tuple((x + y) % 2 for x, y in zip(pts[a], pts[b])))
    def perm(f):
        P = np.zeros((D * D, D * D), dtype=int)
        for (a, b), i in idx.items():
            P[idx[f(a, b)], i] = 1
        return P
    A1 = perm(lambda a, b: (a, xor(a, b)))      # second += first
    A2 = perm(lambda a, b: (xor(a, b), b))      # first += second
    T = perm(lambda a, b: (b, a))
    ok &= np.array_equal(A1 @ A2 @ A1, T)
    W2 = np.kron(np.eye(D, dtype=int), H)
    C = W2 @ A1 @ W2 // D
    sign = np.diag([H[a, b] for (a, b) in itertools.product(range(D), range(D))])
    ok &= np.array_equal(C, sign)
    print(f"m={m}: H^2=DI, shear unimodular, XOR-swap = transposition, Walsh-conjugated addition = diagonal sign")
# when r0 < 2^{4n} the paper's blocks of size 2^{4n} need r0 >= 2^{4n}: 'r0 sufficiently large depending on n'
for n in (2, 3, 4):
    B = 2 ** (4 * n); r0 = 4 * B
    avail = (r0 / B) * math.lgamma(B + 1) / math.log(2)
    print(f"n={n} r0={r0}: log2 available {avail:.1f} = 4n r0 - {4*n*r0-avail:.1f}; need+exclude {3*n*r0+r0}")
    if n == 2:
        ok &= avail < 3 * n * r0 + r0   # control: the greedy count needs 4n - log2(e) > 3n + 1, i.e. n >= 3
        print("   (n = 2 fails as expected: the lemma is for sufficiently large n; threshold n >= 3)")
    else:
        ok &= avail > 3 * n * r0 + r0
# 4. Gaussian close pairs: y - y' ~ N(0, 2 I_n); P(|y-y'|^2 < delta^2 n) vs (C delta)^n with C = sqrt(e/2)*... check
for n in (10, 40, 160):
    for delta in (0.05, 0.1):
        exact = gammainc_lower_reg(n / 2, delta ** 2 * n / 4)  # |y-y'|^2/2 ~ chi2_n, so P(chi2_n < delta^2 n/2)
        # density bound: max density (4 pi)^{-n/2} times ball volume pi^{n/2} (delta sqrt n)^n / Gamma(n/2+1)
        bound = math.exp(-(n / 2) * math.log(4 * math.pi) + (n / 2) * math.log(math.pi) + n * math.log(delta * math.sqrt(n)) - math.lgamma(n / 2 + 1))
        Ceff = bound ** (1 / n) / delta
        ok &= exact <= bound * (1 + 1e-9)
        print(f"n={n} delta={delta}: exact {exact:.3e} <= bound {bound:.3e}, effective C = {Ceff:.3f}")
print("effective C -> sqrt(e/2) = %.4f; " % math.sqrt(math.e/2) + "union over 2^{8n} pairs needs 256*C*delta < 1: delta < %.4f with C <= %.3f" % (1 / (256 * 1.17), 1.17))
print("PASS" if ok else "FAIL")
