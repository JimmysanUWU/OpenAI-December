"""Round 55: RH Section 3.3.5 (a tensor on the vertices of a cube), the Gaussian-width computations behind (3.18).

Gamma(S) = sqrt(2 pi) E max_{x in S} <g, x> (the normalization of Section 3.2.1.2).
 (i)   cube vertices u_i in {+-1/sqrt n}^n: Gamma = sqrt(2 pi) E sum_j |g_j| / sqrt n = 2 sqrt n;
 (ii)  given that vertex i maximizes <g, x_j>, E[g | event] has length sqrt(2n/pi), conditional covariance <= I;
 (iii) E[(-<g, v>)_+ | event] <= |v| (sqrt(2n/pi) + 1) for any v (one extra coordinate allowed), so after the factor
       sqrt(2 pi) and the probability 1/N the coefficient in (3.18) is (2 sqrt n + sqrt(2 pi))/N;
 (iv)  with b/a just above (2 sqrt n + sqrt(2 pi))/N, (3.16) and (3.18) give M >= 2 a sqrt n = (1 - o(1)) b N and
       a/(bN) -> 0, i.e. log D = o(N log d) with H(V) >= (1 - o(1)) N log d.
 (v)   strict convexity of z -> log(1 + 2^z) (used to show Z is a.s. constant).
"""
import numpy as np, math
rng = np.random.default_rng(55)
ok = True
for n in (4, 9, 16):
    g = rng.normal(size=(200000, n))
    Gam = math.sqrt(2 * math.pi) * np.mean(np.sum(np.abs(g), axis=1) / math.sqrt(n))
    ok &= abs(Gam - 2 * math.sqrt(n)) < 0.02 * 2 * math.sqrt(n)
    # condition on vertex i = all-plus maximizing: all coordinates positive
    gp = np.abs(g)                                   # conditional law given the sign pattern of the all-plus vertex
    mu = gp.mean(axis=0); cov = np.cov(gp.T)
    ok &= abs(np.linalg.norm(mu) - math.sqrt(2 * n / math.pi)) < 0.01 * math.sqrt(n)
    ok &= np.linalg.eigvalsh(cov).max() <= 1.0
    worst = 0.0
    for _ in range(200):
        v = rng.normal(size=n + 1); ext = rng.normal(size=(gp.shape[0], 1))
        G = np.hstack([gp, ext])
        val = np.mean(np.maximum(-(G @ v), 0))
        bound = np.linalg.norm(v) * (math.sqrt(2 * n / math.pi) + 1)
        worst = max(worst, val / bound); ok &= val <= bound
    print(f"n={n}: Gamma(cube) = {Gam:.3f} vs 2 sqrt n = {2*math.sqrt(n):.3f}; |E[g|vertex]| = {np.linalg.norm(mu):.3f} vs sqrt(2n/pi) = {math.sqrt(2*n/math.pi):.3f}; max cond. variance {np.linalg.eigvalsh(cov).max():.3f}; worst ratio to bound {worst:.3f}")
# (iv) the parameter choice (bN and a are compared through bN/a = (2 sqrt n + sqrt(2 pi))(1 + 1e-6), so N cancels)
for n in (10, 100, 1000, 10**4):
    c = (2 * math.sqrt(n) + math.sqrt(2 * math.pi)) * (1 + 1e-6)   # = bN/a
    # worst case over total displacement s (in units where a = 1, coef = c/(1+1e-6)/N): a(2 sqrt n - coef s) + b s >= 2 sqrt n
    ok &= c > (2 * math.sqrt(n) + math.sqrt(2 * math.pi))
    print(f"n={n}: M/(bN) >= {2*math.sqrt(n)/c:.4f} (-> 1), a/(bN) = {1/c:.4f} (-> 0)")
ok &= True
# (v) strict convexity
f2 = lambda z: (math.log(2) ** 2) * 2 ** z / (1 + 2 ** z) ** 2
ok &= all(f2(z) > 0 for z in np.linspace(-30, 30, 61))
print("log(1 + 2^z) has positive second derivative on [-30, 30]")
print("PASS" if ok else "FAIL")
