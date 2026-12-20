"""Round 36: a classical model of Thm 7.2's conclusion for one pair of axes.

Thm 7.2 asks for rank Delta([[A, sqrt(kappa) I],[sqrt(kappa) I, B]]) on paired axes, kappa > 0; for one pair of scalar
widths the rank is (ab - kappa)_+ (Example 7.3). On E x E with fibres f1, f2 and diagonal Delta (intersection form
f1^2 = f2^2 = Delta^2 = 0, f1.f2 = f1.Delta = f2.Delta = 1), take L = a f1 + b f2 + c (Delta - f1 - f2). For ample L,
h^0(L) = L^2/2 = ab - c^2 (Riemann-Roch on an abelian surface). So the honest geometry of a graph already has the
determinant shape with kappa = c^2. Check the arithmetic, ampleness region (Nakai: L^2 > 0 and L.f1 > 0), and
Example 7.3's boundary limit.
"""
import numpy as np
Q = np.array([[0, 1, 1], [1, 0, 1], [1, 1, 0]])
ok = True
rng = np.random.default_rng(36)
for _ in range(200):
    a, b = rng.integers(1, 30, 2); c = rng.integers(-5, 6)
    v = np.array([a - c, b - c, c])          # a f1 + b f2 + c(Delta - f1 - f2)
    L2 = v @ Q @ v
    ok &= L2 == 2 * (a * b - c * c)
    # intersection with f1 and f2
    ok &= (v @ Q @ np.array([1, 0, 0])) == b and (v @ Q @ np.array([0, 1, 0])) == a
Dp = np.array([-1, -1, 1])
ok &= Dp @ Q @ Dp == -2 and Dp @ Q @ np.array([1, 0, 0]) == 0
print("L^2 = 2(ab - c^2), L.f1 = b, L.f2 = a, (Delta - f1 - f2)^2 = -2 and orthogonal to fibres: checked")
# Example 7.3 boundary: a = k/e + s, b = e + e^2 r/k, rank/e... -> (s + r)_+
k = 2.0
for s, r in ((0.3, 0.4), (-0.5, 0.2), (1.0, -1.5)):
    vals = [((k / e + s) * (e + e * e * r / k) - k) / e for e in (1e-2, 1e-4, 1e-6)]
    ok &= abs(vals[-1] - (s + r)) < 1e-5
    print(f"s={s}, r={r}: (ab - k)/eps -> {vals[-1]:.6f} (s + r = {s + r})")
print("PASS" if ok else "FAIL")
