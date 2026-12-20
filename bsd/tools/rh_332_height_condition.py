"""Round 58: RH Section 3.3.2 (height condition (3.13)-(3.14)), a proves-too-much test with the classical rank functional.

Take H = log rank (trivial valuation) on matrices. For an integral T with p-adic Smith exponents e_1..e_r, a decomposition
T^{(x)k} = B + G with log rank B <= k(log r - delta) and p^{ka} | G forces B to carry every diagonal product with
valuation sum < ka, so rank B >= #{(i_1..i_k): sum e_{i_j} < ka}. This is <= r^k e^{-k delta} for large k iff
a < mean(e). So the best a_p is mean(e) log p = (1/r) ord_p(det T) log p, and (3.14) reads
sum_p (1/r) ord_p(det T) log p = (1/r) log|det T| <= h_inf(T) = log ||T||_F, which holds by AM-GM on singular values
(|det|^{2/r} <= ||T||_F^2 / r). So the classical rank functional satisfies the height condition, consistent with the
text's claim that Euclidean functionals do (it is not special to them), and the intro example diag(1, p^k) is the
equality-type case. Checks: the threshold behaviour for T = diag(1, p^2) and the determinant inequality.
"""
import math, numpy as np
rng = np.random.default_rng(58)
ok = True
# threshold for e = (0, 2): mean 1
for a in (0.8, 1.2):
    fr = []
    for k in (40, 160, 640):
        cnt = sum(math.comb(k, j) for j in range(k + 1) if 2 * j < k * a)
        fr.append(cnt / 2 ** k)
    trend = "-> 0" if fr[-1] < fr[0] else "-> 1"
    print(f"a = {a}: forced rank fraction {[f'{x:.2e}' for x in fr]} {trend}")
    ok &= (fr[-1] < 1e-5 and math.log(fr[-1]) / 640 < math.log(fr[1]) / 160 / 2) if a < 1 else (fr[-1] > 0.999)   # exponential decay below the mean
# determinant inequality on random integer matrices
worst = -1e9
for _ in range(2000):
    r = int(rng.integers(2, 6)); T = rng.integers(-9, 10, size=(r, r))
    d = abs(round(np.linalg.det(T)))
    if d == 0: continue
    lhs = math.log(d) / r; rhs = math.log(np.linalg.norm(T))
    worst = max(worst, lhs - rhs); ok &= lhs <= rhs + 1e-12
print(f"(1/r) log|det T| - log ||T||_F <= 0 on 2000 random integer matrices (max {worst:.3f})")
# intro example: diag(1, p) gives a_p = log p / 2 per (1/r) ord det ... and h_inf = log sqrt(1 + p^2)
for p in (2, 3, 101):
    ok &= math.log(p) / 2 <= 0.5 * math.log(1 + p * p)
print("diag(1, p): (1/2) log p <= log sqrt(1 + p^2)")
print("PASS" if ok else "FAIL")
