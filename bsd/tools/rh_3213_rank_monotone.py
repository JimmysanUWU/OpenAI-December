"""Round 60: RH Section 3.2.1.3 (modular comparison over a number field), rank monotonicity under supply.

The step: if the identity of rank R supplied the identity of rank r < R, then I_{R^n} - (2-divisible error) would be the
sum of a matrix of rank <= 2^{eps n} r^n and an error of operator norm <= R^n 2^{-cn}. (a) a matrix congruent to the
identity mod 2 has odd, hence nonzero, determinant; (b) by Weyl's inequality all but rank(A) singular values of A + E are
<= ||E||, so log|det(A+E)| <= rank(A) log(max sigma) + (N - rank A) log||E||, which is very negative for c > log R;
over Q (one embedding) |det| < 1 contradicts (a). Numerical check of (a), (b) and of the sign of the final bound.
"""
import numpy as np, math
rng = np.random.default_rng(60)
ok = True
for _ in range(200):
    N = int(rng.integers(2, 9)); M = rng.integers(-5, 6, size=(N, N))
    d = round(np.linalg.det(np.eye(N) + 2 * M))
    ok &= d % 2 == 1
print("(a) det(I + 2M) is odd for 200 random integer M")
for _ in range(200):
    N = 30; k = int(rng.integers(1, 10))
    A = rng.normal(size=(N, k)) @ rng.normal(size=(k, N)) * rng.uniform(1, 50)
    E = rng.normal(size=(N, N)); E *= 1e-6 / np.linalg.norm(E, 2)
    s = np.linalg.svd(A + E, compute_uv=False)
    ok &= np.all(s[k:] <= 1e-6 * (1 + 1e-9))
    bound = k * math.log(s[0]) + (N - k) * math.log(1e-6)
    ok &= math.log(abs(np.linalg.det(A + E)) + 1e-300) <= bound + 1e-6
print("(b) singular values beyond the rank are <= ||E||, and log|det| obeys the bound")
# (c) asymptotic sign: r = 2, R = 3, eps with 2^eps r < R, c > log2 R; entries 2^{O(n)} -> max sigma <= 2^{C n}
r, R, eps, C = 2, 3, 0.3, 4.0
c = math.log2(R) + 0.5
for n in (10, 20, 40):
    rank = (2 ** eps * r) ** n; Nn = R ** n
    log2det = rank * C * n + (Nn - rank) * (n * math.log2(R) - c * n)
    print(f"n={n}: log2 |det| <= {log2det:.3e}")
    ok &= (log2det < 0) if n >= 20 else True   # "for large powers": the bound is asymptotic (n = 10 is still positive)
print("PASS" if ok else "FAIL")
