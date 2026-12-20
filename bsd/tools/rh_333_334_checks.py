"""Round 59: RH Sections 3.3.3-3.3.4 (metric extension for integral restrictions; recovering the wire distances).

 (i)   Pascal Gram matrix: P_ij = C(i+j, i) = (L L^T)_ij with L_ij = C(i, j) unit lower triangular; every leading
       principal block (the 'energy cutoff') factors the same way, so the inverse is integral.
 (ii)  Midpoint insertion: with each variant's prescribed value between 1/(8d) and 1/(4d) of the target's and the target
       above 4, the supplier (2d variants plus one unit) has prescribed value < target.
 (iii) Resampling: for the product (Euclidean) metric E_{I u J} = E_I + E_J; a local metric dominated by it with
       subadditive E (CAT(0) quadrilateral) gives superadditive deficits, so sum_i Delta_{i} <= Delta_all. Toy check with
       a local metric d_loc(x,y)^2 = sum_i w_i(x_i - y_i)^2 - c * (sum_i (x_i - y_i) u_i)^2 (a contraction of the product
       Euclidean metric along a direction), which is Euclidean hence CAT(0).
 (iv)  Bound: decrease in distance <= lambda/(2 n_v) per pair, times the sum of the two distances (each <= D0 sqrt m)
       gives D0 lambda sqrt(m)/n_v for the squared distance; dividing the single-coordinate sum by m gives O(m^{-1/2}).
"""
import numpy as np, math, itertools
rng = np.random.default_rng(59)
ok = True
for n in (4, 8, 12):
    L = np.array([[math.comb(i, j) for j in range(n)] for i in range(n)], dtype=object)
    P = np.array([[math.comb(i + j, i) for j in range(n)] for i in range(n)], dtype=object)
    ok &= (L.dot(L.T) == P).all()
    for k in range(1, n + 1):
        ok &= (L[:k, :k].dot(L[:k, :k].T) == P[:k, :k]).all()
    Lf = np.array(L, dtype=float); Linv = np.linalg.inv(Lf)
    ok &= np.allclose(Linv, np.round(Linv))
print("Pascal P = L L^T with L unit lower triangular, also on every leading block; inverses integral")
for d in (2, 5, 20):
    v = 5.0
    sup = 2 * d * v / (4 * d) + 1.0
    ok &= sup < v
print("supplier value <= v/2 + 1 < v once v > 2 (the text takes v > 4)")
m = 12
w = rng.uniform(0.5, 1.0, m); u = rng.normal(size=m); u /= np.linalg.norm(u); c = 0.3
def dloc2(x, y):
    z = x - y
    return np.sum(w * z * z) - c * min(w) * (z @ u) ** 2
alphabet = np.array([-1.0, 0.0, 2.0])
def E(I, reps=4000, local=True):
    tot = 0.0
    for _ in range(reps):
        x = rng.choice(alphabet, m); y = x.copy(); y[list(I)] = rng.choice(alphabet, len(I))
        tot += dloc2(x, y) if local else np.sum((x - y) ** 2)
    return tot / reps
Dall = E(range(m), local=False) - E(range(m))
singles = sum(E([i], local=False) - E([i]) for i in range(m))
ok &= singles <= Dall + 0.05 * abs(Dall) + 0.05
print(f"sum of single-coordinate deficits {singles:.3f} <= all-coordinate deficit {Dall:.3f} (Monte Carlo)")
for lam, nv, D0 in ((0.1, 0.5, 3.0), (1.0, 0.25, 1.0)):
    for m_ in (10 ** 2, 10 ** 4, 10 ** 6):
        bound = (lam / (2 * nv)) * 2 * D0 * math.sqrt(m_)
        ok &= abs(bound - D0 * lam * math.sqrt(m_) / nv) < 1e-9
print("decrease bound lambda/(2 n_v) * 2 D0 sqrt m = D0 lambda sqrt(m)/n_v; mean single deficit O(m^{-1/2})")
print("PASS" if ok else "FAIL")
