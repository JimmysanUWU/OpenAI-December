"""Round 126: Sha §§21.2-21.3 (equality in the comparison of squared norms; orthogonality of flags on disjoint
blocks; Lemma 21.9) and §23.1 (the slots and the matrix G of the pairing increment).

Checks:
  - (21.6): 1/2 d(Y, G lam)^2 + r = 1/2(||Y||^2 - ||lam||^2) when ||G lam|| = ||lam|| and r = <Y, G lam> - ||lam||^2;
  - the completed square: 1/2 d^2 + t<lamD, lamC> - t||lamD|| d >= t<lamD, lamC> - t^2||lamD||^2/2, so
    sum_C w_C <lamD, lamC> <= 0 after t -> 0 (weights summing to one);
  - the final polarization: ||lam_{C+D}||^2 <= ||lamC + lamD||^2 and <lam_{C+D}, lamC + lamD> >= ||lamC + lamD||^2
    force lam_{C+D} = lamC + lamD;
  - Lemma 21.9 on a non-flat CAT(0) cone (Euclidean cone over a circle of length 3 pi): for U the ray at angle 0 and
    V the geodesic line through the apex at angles +-pi/2 (orthogonal to U), addition (twice the midpoint) is an
    isometric embedding of U x V; control: a ray at angle 2 pi/3 in place of V is not orthogonal and the map is not
    isometric;
  - §23.1 with Thm 7.2's conventions: band (s, s e^0.1), thickness s gives rho = 0.1 in [.09, .11], mu = 0.1 s and
    nu = s(1/s - 1/(s e^0.1)) = 1 - e^{-0.1}; the probe size k >= ns L^2 is at least 2 floor(ns) once L >= 2;
  - the array theta^j binom(j, i): row j is [X^{k-1}] (theta(1 + X))^j f(X) with column i the coefficient of degree
    k - 1 - i; diagonal entries are the units theta^i; multiplying f by (theta(1 + X))^a advances the row index by a;
    G^{-1} = Pascal inverse (signed binomials) times diag(theta^{-j});
  - C0 for the Gaussian clipping (RMS error < 1e-3/sqrt(k*)) exists and grows like sqrt(2 log k*).
"""
import math
import numpy as np
from fractions import Fraction as Fr
from math import comb
rng = np.random.default_rng(126)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

good = True
for _ in range(500):
    lam = rng.normal(size=5); Q = np.linalg.qr(rng.normal(size=(5, 5)))[0]; Gl = Q@lam; Y = rng.normal(size=5)
    r = Y@Gl - lam@lam; d2 = np.sum((Y - Gl)**2)
    good &= abs(0.5*d2 + r - 0.5*(Y@Y - lam@lam)) < 1e-10
    a, b, t, d = rng.uniform(-2, 2), rng.uniform(0, 3), rng.uniform(0, 2), rng.uniform(0, 5)
    good &= 0.5*d*d + t*a - t*b*d >= t*a - t*t*b*b/2 - 1e-12
check(good, "(21.6) identity and the completed square 1/2 d^2 - t||lamD|| d >= -t^2||lamD||^2/2")

good = True
for _ in range(500):
    x = rng.normal(size=4); y = rng.normal(size=4); y -= (y@x)/(x@x)*x; s = x + y
    z = s + rng.normal(size=4)*rng.uniform(0, 1)
    if z@z <= s@s + 1e-12 and z@s >= s@s - 1e-12:
        good &= np.sum((z - s)**2) < 1e-6
    # direct: d^2 = |z|^2 + |s|^2 - 2<z,s> <= 0 under the two hypotheses
    if z@z <= s@s and z@s >= s@s: good &= (z@z + s@s - 2*z@s) <= 1e-12
check(good, "polarization: ||z||^2 <= ||s||^2 and <z, s> >= ||s||^2 force z = s (here z = lam_{C+D}, s = lamC + lamD)")

Lc = 3*math.pi
def angdist(a, b):
    d = abs(a - b) % Lc; return min(d, Lc - d)
def cdist(p, q):
    (r1, a1), (r2, a2) = p, q; th = min(angdist(a1, a2), math.pi)
    return math.sqrt(max(r1*r1 + r2*r2 - 2*r1*r2*math.cos(th), 0))
def midpoint2(p, q):
    """twice the midpoint of p, q in the cone over the circle of length 3 pi"""
    (r1, a1), (r2, a2) = p, q; th = angdist(a1, a2)
    if th >= math.pi:  # geodesic through the apex
        m = (r1 - r2)/2
        return (abs(2*m), a1 if m >= 0 else a2) if abs(m) > 1e-15 else (0.0, 0.0)
    # flat sector: work in the plane with p at angle 0, q at angle +-th
    sgn = 1 if ((a2 - a1) % Lc) <= Lc/2 else -1
    P = np.array([r1, 0.0]); Qv = np.array([r2*math.cos(th), r2*math.sin(th)]); S = P + Qv
    return (float(np.linalg.norm(S)), (a1 + sgn*math.atan2(S[1], S[0])) % Lc)
def lemma_test(Vangles, n=400):
    worst = 0
    for _ in range(n):
        x1, x2 = (rng.uniform(0, 3), 0.0), (rng.uniform(0, 3), 0.0)
        def randV():
            a = Vangles[rng.integers(len(Vangles))]; return (rng.uniform(0, 3), a)
        y1, y2 = randV(), randV()
        lhs = cdist(midpoint2(x1, y1), midpoint2(x2, y2))
        def vd(p, q): return cdist(p, q)
        rhs = math.sqrt(cdist(x1, x2)**2 + vd(y1, y2)**2)
        worst = max(worst, abs(lhs - rhs))
    return worst
w_orth = lemma_test([math.pi/2, (-math.pi/2) % Lc]); w_ctrl = lemma_test([2*math.pi/3])
check(w_orth < 1e-9 and w_ctrl > 0.1, f"Lemma 21.9 on the cone over a circle of length 3 pi: orthogonal ray and line embed isometrically (error {w_orth:.1e}); control at angle 2 pi/3: error {w_ctrl:.2f}")

good = True
for s in (0.3, 1.0, 7.5):
    a, b, t = s, s*math.exp(0.1), s
    rho = math.log(b/a); mu = t*rho; nu = t*(1/a - 1/b)
    good &= .09 <= rho <= .11 and abs(mu - 0.1*s) < 1e-12 and abs(nu - (1 - math.exp(-0.1))) < 1e-12
for n_, s, L in ((10**6, 0.5, 2.0), (10**8, 3.0, 5.0)):
    good &= n_*s*L*L >= 2*math.floor(n_*s)
check(good, "§23.1 slots in Thm 7.2's conventions: rho = 0.1, mu = 0.1 s, nu = 1 - e^{-0.1}; probe size >= 2 floor(ns) for L >= 2")

good = True
for k in (3, 5, 8):
    th = Fr(3, 2); nK = 2; f = [Fr(int(c)) for c in rng.integers(-5, 6, k)]   # f[deg]
    rows = (1 + nK)*k
    A = [[th**j*comb(j, i) for i in range(k)] for j in range(rows)]
    def poly_mul(p, q):
        out = [Fr(0)]*(len(p) + len(q) - 1)
        for i, a in enumerate(p):
            for j, b in enumerate(q): out[i + j] += a*b
        return out
    col = [f[k - 1 - i] for i in range(k)]   # column i = coefficient of degree k-1-i
    for j in range(rows):
        p = [Fr(1)]
        for _ in range(j): p = poly_mul(p, [th, th])
        prod = poly_mul(p, f); coef = prod[k - 1] if k - 1 < len(prod) else Fr(0)
        good &= sum(A[j][i]*col[i] for i in range(k)) == coef
    good &= all(A[i][i] == th**i for i in range(k))
    # shift: multiply f by (theta(1+X))^a, truncated to degree < k, then row j equals row j+a of f
    a = 2; p = [Fr(1)]
    for _ in range(a): p = poly_mul(p, [th, th])
    g = poly_mul(p, f)
    for j in range(rows - a):
        pj = [Fr(1)]
        for _ in range(j): pj = poly_mul(pj, [th, th])
        lhs = poly_mul(pj, g); rhs_ = poly_mul(poly_mul(pj, p), f)
        good &= lhs[k - 1] == rhs_[k - 1]
        pjr = [Fr(1)]
        for _ in range(j + a): pjr = poly_mul(pjr, [th, th])
        good &= lhs[k - 1] == (poly_mul(pjr, f)[k - 1])
    Gm = [[A[j][i] for i in range(k)] for j in range(k)]
    Ginv = [[Fr((-1)**(i - j)*comb(i, j))*th**(-j) for j in range(k)] for i in range(k)]
    prod = [[sum(Ginv[i][m]*Gm[m][j] for m in range(k)) for j in range(k)] for i in range(k)]
    good &= all(prod[i][j] == (1 if i == j else 0) for i in range(k) for j in range(k))
check(good, "§23.1 array theta^j binom(j, i): row j = [X^{k-1}](theta(1+X))^j f, unit diagonal theta^i, shift by powers, G^{-1} by binomial inversion (exact rationals)")

def rms_clip(C):
    from math import erf, exp, sqrt, pi
    # E[(X - clip(X))^2] = 2 int_C^inf (x - C)^2 phi(x) dx = 2[(1 + C^2) Q(C) - C phi(C)]
    phi = exp(-C*C/2)/sqrt(2*pi); Qc = 0.5*(1 - erf(C/sqrt(2)))
    return math.sqrt(max(2*((1 + C*C)*Qc - C*phi), 0))
good = True; Cs = []
for ks in (200, 200*4*9, 10**6):
    C0 = 2.0
    while rms_clip(C0) >= 1e-3/math.sqrt(ks): C0 += 0.01
    Cs.append(C0); good &= C0 <= math.sqrt(2*math.log(ks)) + 3
check(good and Cs[0] < Cs[1] < Cs[2], f"C0 for clipping RMS < 1e-3/sqrt(k*): {Cs[0]:.2f}, {Cs[1]:.2f}, {Cs[2]:.2f} at k* = 200, 7200, 1e6 (r0 = 64 C0)")
print("ALL PASS" if ok_all else "SOME FAIL")
