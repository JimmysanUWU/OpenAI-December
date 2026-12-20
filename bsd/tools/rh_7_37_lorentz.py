"""Round 180: RH Def 7.34 (Lorentz product, future cone), the direction-independence of B(p)
in the proof of the charged energy inequality, and the moment bound at the end of Thm 7.37.

Lorentz product c.c' = ab' + ba' - 2k zz' on (a,b,z), 0 < k <= 1 (signature (1,2)).
Checks:
 1. m^2/2 = m_a m_b - k m_z^2 (the parenthesis of (7.23)).
 2. unit future p: p_a p_b = 1/2 + k p_z^2 > k p_z^2 >= k^2 p_z^2 (positive definite test).
 3. p.h >= 0 for h in the closed future cone (control: past cone).
 4. q.p > 0 for unit future q, p.
 5. r - s p, s = q.r/q.p, is Lorentz-orthogonal to q and has square <= 0; hence r^2/2 <= s p.r - s^2/2.
    Control: for a Euclidean form (k < 0) the orthogonal complement is not negative and it fails.
 6. q = (1,1,0)/sqrt2 is a unit future vector and q.c = (a+b)/sqrt2, so 2V(q) = V of a+b.
 7. Charges translate means along p: m^2 - (p.m)^2 is invariant under m -> m + lam p.
 8. (m_x, m_Y, m_xy) from a PSD 2x2 matrix lies in the closed future cone when k <= 1 (control k > 1).
 9. Lj moments of a degree-2 Gaussian chaos with unit L2 norm: hypercontractivity gives (j-1),
    well below the 5j of Thm 7.37 (exact for g1*g2, Monte Carlo for random bilinear forms).
"""
import math, random
import numpy as np
random.seed(180); np.random.seed(180)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1

def dot(c, d, k): return c[0]*d[1] + c[1]*d[0] - 2*k*c[2]*d[2]
def unit_future(k):
    pz = np.random.randn()*2; pa = math.exp(np.random.randn()); pb = (0.5 + k*pz*pz)/pa
    return np.array([pa, pb, pz])
def future_cone(k):
    u = math.exp(np.random.randn()); v = math.exp(np.random.randn())
    w = np.random.uniform(-1, 1)*math.sqrt(u*v/k)
    return np.array([u, v, w])

ok = [True]*8; ctrl5 = 0; ctrl3 = 0; ctrl8 = 0
for _ in range(5000):
    k = random.uniform(0.01, 1)
    m = np.random.randn(3)
    ok[0] &= abs(dot(m, m, k)/2 - (m[0]*m[1] - k*m[2]**2)) < 1e-12
    p = unit_future(k); q = unit_future(k)
    ok[1] &= abs(dot(p, p, k) - 1) < 1e-9 and p[0]*p[1] > k*p[2]**2 >= k*k*p[2]**2 - 1e-15
    h = future_cone(k)
    ok[2] &= dot(p, h, k) >= -1e-12
    ctrl3 += dot(p, -h, k) < 0
    ok[3] &= dot(q, p, k) > 0
    r = np.random.randn(3)*3
    s = dot(q, r, k)/dot(q, p, k); e = r - s*p
    ok[4] &= abs(dot(e, q, k)) < 1e-8*(1 + abs(s)) and dot(e, e, k) <= 1e-8*(1 + s*s)
    ok[4] &= dot(r, r, k)/2 <= s*dot(p, r, k) - s*s/2 + 1e-8*(1 + s*s)
    lam = np.random.randn()*3
    ok[6] &= abs((dot(m + lam*p, m + lam*p, k) - dot(p, m + lam*p, k)**2) - (dot(m, m, k) - dot(p, m, k)**2)) < 1e-8*(1 + lam*lam)
    A = np.random.randn(2, 2); S = A@A.T
    hh = np.array([S[0, 0], S[1, 1], S[0, 1]])
    ok[7] &= hh[0] >= 0 and hh[1] >= 0 and hh[0]*hh[1] >= k*hh[2]**2 - 1e-12
    kk = random.uniform(1.5, 4)
    ctrl8 += S[0, 0]*S[1, 1] < kk*S[0, 1]**2
# control for 5: "Euclidean" sign (k<0 and swap): use form ab'+ba'+2zz' restricted ... take k = -1:
for _ in range(2000):
    k = -1.0
    q = np.array([1.0, 1.0, 0.0]); p = np.array([1.0, 1.0, 0.0])/1.0
    r = np.random.randn(3)*3
    s = dot(q, r, k)/dot(q, p, k); e = r - s*p
    ctrl5 += dot(e, e, k) > 1e-9
names = ["m^2/2 = m_a m_b - k m_z^2", "unit future p is a positive definite test", "p.h >= 0 on future cone",
         "q.p > 0 for future units", "r - sp orthogonal to q, square <= 0, r^2/2 <= s p.r - s^2/2",
         None, "charge translation leaves m^2-(p.m)^2", "PSD gives closed future cone (k<=1)"]
for i, nm in enumerate(names):
    if nm: check(nm + " (5000 random cases)", ok[i])
check("control: past cone gives p.h < 0", ctrl3 > 4000, f"{ctrl3}/5000")
check("control: with z positive (k=-1) the complement is not negative", ctrl5 > 1000, f"{ctrl5}/2000")
check("control: k > 1 leaves the cone", ctrl8 > 100, f"{ctrl8}/5000")

# 6
q = np.array([1, 1, 0])/math.sqrt(2)
okq = True
for _ in range(100):
    k = random.uniform(0.01, 1); c = np.random.randn(3)
    okq &= abs(dot(q, q, k) - 1) < 1e-12 and abs(dot(q, c, k) - (c[0] + c[1])/math.sqrt(2)) < 1e-12
# centered energy is quadratic: V of (a+b)/sqrt2 = V(a+b)/2
w = np.random.dirichlet(np.ones(50)); deg = np.random.randn(50, 3)
def cen(x): mu = np.sum(w*x); return np.sum(w*(x - mu)**2)
okq &= abs(2*cen((deg[:, 0] + deg[:, 1])/math.sqrt(2)) - cen(deg[:, 0] + deg[:, 1])) < 1e-12
check("q = (1,1,0)/sqrt2 unit future, 2V(q) = V[x]+Y", okq)

# 9 moments of degree-2 chaos
def absmom(j): return 2**(j/2)*math.gamma((j + 1)/2)/math.sqrt(math.pi)
worst = 0
for j in range(2, 13):
    v = absmom(j)**(2/j)   # ||g1 g2||_j
    worst = max(worst, v/(j - 1))
    if v > 5*j: break
check("||g1 g2||_j <= j-1 <= 5j for j = 2..12 (exact)", worst <= 1 + 1e-12, f"max ratio to j-1 {worst:.3f}")
N = 400000; wr = 0
for _ in range(10):
    n = 6; A = np.random.randn(n, n); A /= np.linalg.norm(A)   # E B^2 = ||A||_F^2 = 1
    X = np.random.randn(N, n); Y = np.random.randn(N, n)
    B = np.einsum('ij,ni,nj->n', A, X, Y)
    for j in (4, 6, 8):
        mj = np.mean(np.abs(B)**j)**(1/j); wr = max(wr, mj/(5*j))
check("random bilinear chaos: Lj norm far below 5j (MC, j = 4,6,8)", wr < 0.3, f"max ratio {wr:.3f}")
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
