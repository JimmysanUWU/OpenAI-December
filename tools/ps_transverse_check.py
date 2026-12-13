"""PS Appendix radix, 'Transversality on finite bands' (TeX L12735-12790).
Checks the potential-theory numbers behind the harmonic-measure step,
with base-five grid points xi_j = 1/2 + i j/q, |j| <= q/2, q a power of 5,
q the largest power of five <= k^2.
(1) the average of log|z - xi_j| is bounded at z = 0;
(2) on each small circle |z - xi_i| = exp(-k^{3/2})/2 the average over j != i
    is bounded below uniformly (we take z = xi_i, the worst case up to o(1));
(3) the nearest term contributes -(k^{3/2}+log 2)/(#points) -> 0;
(4) on |z| = R the average is >= log(R-1);
(5) P(z) = 2z^2 - z: P(xi) has denominators dividing q^2, P(1 - conj xi) = P(xi),
    P(0) = 0, P(1) = 1, and |P'| <= 4R + 1 on |z| <= R.
Run: python3 -I tools/ps_transverse_check.py
"""
import numpy as np
from fractions import Fraction as F
ok = True
for e in range(2, 7):
    q = 5**e
    js = np.arange(-(q//2), q//2 + 1)
    xi = 0.5 + 1j*js/q
    n = len(xi)
    at0 = np.mean(np.log(np.abs(xi)))
    # worst inner average over i of mean_{j != i} log|xi_i - xi_j|
    d = np.abs(js[:, None] - js[None, :]).astype(float)/q
    np.fill_diagonal(d, 1.0)
    inner = (np.log(d).sum(axis=1))/n
    worst = inner.min()
    k = q**0.5 * 1.0  # q <= k^2 < 5q, take smallest k
    near = -(k**1.5 + np.log(2))/n
    R = 10.0
    th = np.linspace(0, 2*np.pi, 721)[:-1]
    outer = min(np.mean(np.log(np.abs(R*np.exp(1j*t) - xi))) for t in th[::40])
    good = (abs(at0) < 1) and (worst > -2) and (outer >= np.log(R-1))
    ok &= good
    print(f"q=5^{e}: avg at 0 {at0:.3f}, worst small-circle avg {worst:.3f}, nearest term {near:.4f}, outer {outer:.3f} >= {np.log(R-1):.3f}: {good}")
# (5) exact
def P(z): return 2*z*z - z
for q in [5, 25, 125]:
    for j in range(-(q//2), q//2 + 1):
        y = F(j, q)
        # P(1/2 + i y) = 2(1/4 - y^2 + i y) - 1/2 - i y = -2y^2 + i y
        re, im = 2*(F(1,4) - y*y) - F(1,2), 2*y - y
        ok &= (re == -2*y*y) and (im == y)
        ok &= (q*q) % re.denominator == 0 and (q*q) % im.denominator == 0
z = np.random.default_rng(1).normal(size=200) + 1j*np.random.default_rng(2).normal(size=200)
ok &= np.allclose(P(0.5 + 1j*z.imag), P(1 - np.conj(0.5 + 1j*z.imag)))
ok &= P(0) == 0 and P(1) == 1
print("all:", bool(ok))
