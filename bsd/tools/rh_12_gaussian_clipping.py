"""Round 167: RH Ch. 12 (Def 12.1, Thm 12.3 Gaussian clipping, Cor 12.4 positive lags, Cor 12.5, Example 12.6).

Checks:
 1. Gaussian facts in Thm 12.3's proof: for g ~ N(0, 2 I_4), |g|^2/4 has density x e^-x; E[|g|^2 1{|g| > R}] =
    4(u^2 + 2u + 2) e^-u with u = R^2/4 (quadrature and Monte Carlo), which is <= C e^{-R^2/8} and <= C(1 + R^4) e^{-R^2/4}.
 2. for unit quaternions gamma, h (Re h = cos theta): <gamma, gamma h^j> = Re(h^j) = cos(j theta), so the projections of g
    onto gamma and gamma h^j have variance 2 and covariance 2 cos(j theta) (Monte Carlo), as Def 12.1 needs; C_id,id = 2 cos.
 3. clipping is invisible when |g| <= R (|<g,gamma>| <= |g|); clipped functions are odd (Haar mean zero); pointwise
    |C_psi,phi(theta) - 2 cos theta| <= E[|g_2|^2 1{|g_2| > R}] = 4(u + 1) e^-u for clips of radii >= R (2-dim Gaussian).
 4. Cor 12.4's prime facts: sum_j j L_p w_{p,j} = (log p)^2 sqrt p/(sqrt p - 1)^2 with w_{p,j} = log p p^{-j/2}; bounded in p and
    summable after multiplying by p^-1 (partial sums to 10^6); the correction Delta has bounded total variation
    (1 - omega_p <= 1/p, |b(p^j)| <= 2).
 5. the second-primitive step of Cor 12.4: with F(x) = (r/2) x_+^2 + c x_+, the four endpoint differences
    F(b2 - a1) - F(b2 - b1) - F(a2 - a1) + F(a2 - b1) = r area{(x,y) in I x J: y > x} + c |I n J| (random intervals, exact).
 6. Cor 12.5's two inequalities for L_k, L_l >= 1, and Example 12.6's area L^2/2 and overlap L.
 Control: the sum of the prime weights w_pj over jL_p <= d grows like 2e^{d/2}, which is why the proof uses one Gaussian
 vector for all prime powers instead of a tail bound for each.
"""
import math, random
import numpy as np
random.seed(167); rng = np.random.default_rng(167)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)

g = rng.normal(0, math.sqrt(2), (2_000_000, 4)); n2 = np.sum(g*g, axis=1)
ok = True
# density of |g|^2/4: compare CDF with 1 - (1 + x) e^-x
for x in (0.3, 1.0, 2.0, 4.0):
    ok &= abs(np.mean(n2/4 <= x) - (1 - (1 + x)*math.exp(-x))) < 2e-3
worst = 0
for R in (1.0, 2.0, 3.0, 4.0, 5.0):
    u = R*R/4; exact = 4*(u*u + 2*u + 2)*math.exp(-u)
    xs = np.linspace(u, u + 60, 600001); quad = 4*np.trapezoid(xs*xs*np.exp(-xs), xs)
    mc = np.mean(n2*(n2 > R*R))
    ok &= abs(quad - exact) < 1e-6*max(exact, 1e-9) + 1e-12 and abs(mc - exact) < 0.02*exact + 2e-3
    worst = max(worst, exact/math.exp(-R*R/8), exact/((1 + R**4)*math.exp(-R*R/4)))
ok &= worst < 40
report("|g|^2/4 ~ x e^-x; tail E[|g|^2 1{|g|>R}] = 4(u^2+2u+2)e^-u (quadrature, Monte Carlo); ratio to both bounds <= %.1f" % worst, ok)

def qmul(a, b):
    a1, b1, c1, d1 = a; a2, b2, c2, d2 = b
    return np.array([a1*a2 - b1*b2 - c1*c2 - d1*d2, a1*b2 + b1*a2 + c1*d2 - d1*c2,
                     a1*c2 - b1*d2 + c1*a2 + d1*b2, a1*d2 + b1*c2 - c1*b2 + d1*a2])
ok = True
G = g[:400_000]
for _ in range(20):
    gam = rng.normal(size=4); gam /= np.linalg.norm(gam)
    th = rng.uniform(0, math.pi); u = rng.normal(size=3); u /= np.linalg.norm(u)
    h = np.array([math.cos(th), *(math.sin(th)*u)])
    j = random.randint(1, 5)
    hj = np.array([1., 0, 0, 0])
    for _ in range(j): hj = qmul(hj, h)
    v = qmul(gam, hj)
    ok &= abs(float(gam @ v) - math.cos(j*th)) < 1e-12
    X = G @ gam; Xp = G @ v
    ok &= abs(np.var(X) - 2) < 0.03 and abs(np.mean(X*Xp) - 2*math.cos(j*th)) < 0.03
report("projections onto gamma and gamma h^j: variance 2, covariance 2 cos(j theta); <gamma, gamma h^j> = Re h^j", ok)

def clip(x, c): return np.clip(x, -c, c)
def C(psi_c, phi_c, theta, N=200):
    # Gauss-Hermite quadrature for X, Y ~ N(0, 2) independent
    z, w = np.polynomial.hermite.hermgauss(N)
    X = 2*z[:, None]; Y = 2*z[None, :]; W = (w[:, None]*w[None, :])/math.pi   # x = sqrt(2*var) z = 2 z
    Xp = X*math.cos(theta) + Y*math.sin(theta)
    return float(np.sum(W*clip(X, psi_c)*clip(Xp, phi_c)))
ok = True; worst = 0
for _ in range(200):
    th = rng.uniform(-math.pi, math.pi)
    ok &= abs(C(np.inf, np.inf, th) - 2*math.cos(th)) < 1e-9
    R = rng.uniform(0.5, 5); c1, c2 = R + rng.exponential(1), R + rng.exponential(1)
    u = R*R/4; bound = 4*(u + 1)*math.exp(-u)
    d = abs(C(c1, c2, th) - 2*math.cos(th))
    ok &= d <= bound + 1e-9; worst = max(worst, d/bound)
    # invisibility for |g| <= R and oddness
    v = rng.normal(size=4); v *= rng.uniform(0, R)/np.linalg.norm(v); gam = rng.normal(size=4); gam /= np.linalg.norm(gam)
    ok &= clip(v @ gam, c1) == v @ gam and clip(-(v @ gam), c1) == -clip(v @ gam, c1)
report("C_id,id = 2 cos; clipping invisible for |g| <= R and odd; |C_psi,phi - 2cos| <= 4(u+1)e^-u (worst ratio %.2f)" % worst, ok)

def primes(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]
P = primes(1_000_000).astype(float)
ok = True
for p in P[:200]:
    lp = math.log(p); direct = sum(j*lp*lp*p**(-j/2) for j in range(1, 200))
    ok &= abs(direct - lp*lp*math.sqrt(p)/(math.sqrt(p) - 1)**2) < 1e-9*direct
vals = np.log(P)**2*np.sqrt(P)/(np.sqrt(P) - 1)**2
ok &= vals.max() < 15
partial = np.cumsum(vals/P)
tv = np.cumsum((1/P)*2*np.log(P)/(np.sqrt(P) - 1))
ok &= partial[-1] - partial[len(P)//2] < 0.1*partial[len(P)//2] and tv[-1] < 10
report("sum_j j L_p w_pj = (log p)^2 sqrt p/(sqrt p - 1)^2, max %.2f; sums over p <= 1e6: %.3f (first moment), %.3f (TV)" % (vals.max(), partial[-1], tv[-1]), ok)

ok = True
F = lambda x, r, c: r/2*max(x, 0)**2 + c*max(x, 0)
for _ in range(5000):
    a1, b1 = sorted(rng.uniform(-5, 5, 2)); a2, b2 = sorted(rng.uniform(-5, 5, 2)); r, c = rng.normal(size=2)
    lhs = F(b2 - a1, r, c) - F(b2 - b1, r, c) - F(a2 - a1, r, c) + F(a2 - b1, r, c)
    # exact area of {x in I, y in J, y > x}: integrate over x the length of J above x
    def above(x): return max(0.0, b2 - max(a2, x))
    # piecewise linear in x: integrate exactly with breakpoints
    pts = sorted({a1, b1, min(max(a2, a1), b1), min(max(b2, a1), b1)})
    area = sum((above(p) + above(q))/2*(q - p) for p, q in zip(pts, pts[1:]))
    overlap = max(0.0, min(b1, b2) - max(a1, a2))
    ok &= abs(lhs - (r*area + c*overlap)) < 1e-9
report("Cor 12.4 second primitive: four endpoint differences = r area{y > x} + c |I n J| (5000 interval pairs)", ok)

ok = True
for _ in range(20000):
    Lk, Ll = 1 + rng.exponential(5, 2)
    ok &= (1 + min(Lk, Ll))/(Lk*Ll) <= 2/math.sqrt(Lk*Ll) + 1e-12 and (1 + Lk)*(1 + Ll)/(Lk*Ll) <= 4 + 1e-12
for L in (1.0, 2.5, 10.0):
    pts = [0, L]; area = L*L/2
    ok &= abs(F(L - 0, 1, 0) - F(L - L, 1, 0) - F(0 - 0, 1, 0) + F(0 - L, 1, 0) - area) < 1e-12
    ok &= abs(F(L, 0, 1) - F(0, 0, 1) - F(0, 0, 1) + F(-L, 0, 1) - L) < 1e-12
report("Cor 12.5 inequalities for L >= 1; Example 12.6 area L^2/2 and overlap L", ok)
# why one Gaussian: per-prime-power tail bounds would cost the sum of the weights, which grows like 2 e^{d/2}
ok = True; rows = []
for d in (6.0, 9.0, 12.0, 13.8):
    S = 0.0
    for p in P[P <= math.exp(d)]:
        lp = math.log(p); j = 1
        while j*lp <= d:
            S += lp*p**(-j/2); j += 1
    rows.append((d, S, S/(2*math.exp(d/2))))
ok = all(0.5 < r[2] < 1.5 for r in rows) and rows[-1][1] > 10*rows[0][1]
report("control: sum of w_pj over jL_p <= d grows like 2e^(d/2) (%s)" % ", ".join("d=%.1f: %.0f" % r[:2] for r in rows), ok)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
