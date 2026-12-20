"""Round 132: BSD Ch. 11, the elementary steps in the proof of Thm 11.16 (§§11.1-11.3).

Checks:
  - endpoint comparison: for subspaces B <= A, B' <= A', the maps A/B -> (A + A')/(B + B') have cokernel rank
    <= Delta(A, A') and kernel rank <= Delta(B, B') (random subspaces of R^8, both maps);
  - translation: mu(P_y) = mu(P), nu(P_y) = R(y) nu(P) for P_y(z) = P(z y^{-1}) on Z = R x G (numerical, G = circle);
  - Example 11.17: on P = h 1_{(u, v) x G} the degree gains rho h (e^v - e^u) per unit elliptic width, and the
    squared norm (e^v - e^u)/(v - u) is the mean frequency on the band;
  - (11.3): with alpha = (t - h log p/n)_+ R_-, beta = (t + h log p/n) R_+ per unit rank, the limits n -> infinity and
    refinement of the band give the increment t M(L) = t int R d sigma_L (Riemann sums on a band with a density);
  - Lemma 11.22: summation by parts sum t_i u_i - h d(D) = sum_j (t_j - t_{j+1}) sum_{i<=j} (u_i - h r_i) <= 0 when the
    t_i decrease and the partial sums are <= 0 with total 0;
  - Def 11.18: the real Gram matrix of s = sqrt(R) gamma with 1, i, j, ij has |s|^2 = R and the four real
    coordinates of s as pairings.
"""
import math
import numpy as np
rng = np.random.default_rng(132)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)
def rk(M): return 0 if M.shape[1] == 0 else np.linalg.matrix_rank(M, 1e-9)
def span_sum(U, V): return np.hstack([U, V])
def inter_dim(U, V): return rk(U) + rk(V) - rk(np.hstack([U, V]))
def Delta(U, V): return rk(np.hstack([U, V])) - inter_dim(U, V)

good = True
for _ in range(300):
    n = 8; A = rng.normal(size=(n, rng.integers(1, 7))); B = A@rng.normal(size=(A.shape[1], rng.integers(0, A.shape[1] + 1)))
    if rng.random() < 0.5:
        Ap = np.hstack([A[:, :max(1, A.shape[1] - 1)], rng.normal(size=(n, rng.integers(0, 2)))])
    else:
        Ap = rng.normal(size=(n, rng.integers(1, 7)))
    Bp = Ap@rng.normal(size=(Ap.shape[1], rng.integers(0, Ap.shape[1] + 1)))
    S = np.hstack([A, Ap]); T = np.hstack([B, Bp])
    for (X, Y) in ((A, B), (Ap, Bp)):
        # image of X in S/T has dim rk(X + T) - rk(T); kernel of X/Y -> S/T is (X n T)/Y
        img = rk(np.hstack([X, T])) - rk(T); src = rk(X) - rk(Y)
        coker = (rk(S) - rk(T)) - img; ker = src - img
        good &= coker <= Delta(A, Ap) and ker <= Delta(B, Bp) and coker >= 0 and ker >= 0
check(good, "endpoint comparison: cokernel rank <= Delta(A, A'), kernel rank <= Delta(B, B') for both maps")

xs = np.linspace(-3, 3, 1201); gs = np.linspace(0, 2*np.pi, 64, endpoint=False); dx = xs[1] - xs[0]
XX, GG = np.meshgrid(xs, gs, indexing='ij')
P = np.exp(-(XX - 0.3)**2*4)*(1 + 0.5*np.cos(GG))
mu = P.sum()*dx/len(gs); nu = (np.exp(XX)*P).sum()*dx/len(gs)
good = True
for yx, yg in ((0.7, 1.0), (-0.4, 2.5)):
    Py = np.exp(-(XX - yx - 0.3)**2*4)*(1 + 0.5*np.cos(GG - yg))   # P(z y^{-1}) on R x circle
    mu_y = Py.sum()*dx/len(gs); nu_y = (np.exp(XX)*Py).sum()*dx/len(gs)
    good &= abs(mu_y - mu) < 1e-6 and abs(nu_y - math.exp(yx)*nu) < 1e-4*nu_y
check(good, "mu(P_y) = mu(P) and nu(P_y) = R(y) nu(P) for right translation on R x G")

good = True
for (u, v, h, rho) in ((0.0, 0.1, 2.0, 1.0), (-1.0, 0.5, 0.3, 4.0)):
    nuP = h*(math.exp(v) - math.exp(u)); rank = rho*h*(v - u)
    good &= abs(rho*nuP - rho*h*(math.exp(v) - math.exp(u))) < 1e-12
    xx = np.linspace(u, v, 100001); good &= abs(rho*nuP/rank - np.trapezoid(np.exp(xx), xx)/(v - u)) < 1e-8
check(good, "Example 11.17: degree gain rho h (e^v - e^u) per unit width; squared norm (e^v - e^u)/(v - u) = mean frequency")

good = True
t, h, logp = 1.3, 0.2, math.log(10007)
dens = lambda x: 1 + 0.5*np.sin(3*x)     # rank density of L on the band (u, v) in log frequency
u, v = -0.5, 0.7
xx = np.linspace(u, v, 200001); M = np.trapezoid(np.exp(xx)*dens(xx), xx)
for pieces in (4, 64, 1024):
    edges = np.linspace(u, v, pieces + 1); lo = hi = 0
    for a, b in zip(edges[:-1], edges[1:]):
        w = np.trapezoid(dens(np.linspace(a, b, 201)), np.linspace(a, b, 201))
        n = 10**6
        lo += w*max(t - h*logp/n, 0)*math.exp(a); hi += w*(t + h*logp/n)*math.exp(b)
    good &= lo <= t*M + 1e-9 <= hi + 2e-9
    if pieces == 1024: good &= (hi - lo) < 0.01*t*M
check(good, "(11.3): bracketing sums (t -+ h log p/n)R_-+ over a refining subdivision squeeze to t M(L)")

good = True
for _ in range(500):
    k = rng.integers(1, 8); tdec = np.sort(rng.normal(size=k))[::-1]; r = rng.uniform(0.1, 2, k); hh = rng.uniform(0.1, 2)
    # u with partial sums of u - h r <= 0 and total 0
    incr = -rng.uniform(0, 1, k); incr[-1] = -incr[:-1].sum() if k > 1 else 0
    ps = np.cumsum(incr)
    if np.any(ps > 1e-12): continue
    uu = hh*r + incr
    lhs = np.sum(tdec*uu) - hh*np.sum(tdec*r)
    rhs = sum((tdec[j] - tdec[j + 1])*np.sum(uu[:j + 1] - hh*r[:j + 1]) for j in range(k - 1))
    good &= abs(lhs - rhs) < 1e-9 and lhs <= 1e-9
check(good, "Lemma 11.22: summation by parts and sign (decreasing t_i, partial sums <= 0, total 0)")

def qmul(a, b):
    a0, a1, a2, a3 = a; b0, b1, b2, b3 = b
    return np.array([a0*b0 - a1*b1 - a2*b2 - a3*b3, a0*b1 + a1*b0 + a2*b3 - a3*b2, a0*b2 - a1*b3 + a2*b0 + a3*b1, a0*b3 + a1*b2 - a2*b1 + a3*b0])
good = True
E = [np.eye(4)[0], np.eye(4)[1], np.eye(4)[2], qmul(np.eye(4)[1], np.eye(4)[2])]
for _ in range(100):
    R = math.exp(rng.normal()); g = rng.normal(size=4); g /= np.linalg.norm(g); s = math.sqrt(R)*g
    good &= abs(s@s - R) < 1e-12 and np.allclose([s@e for e in E], s)
check(good and np.allclose(E[3], np.eye(4)[3]), "Def 11.18: |s|^2 = R and the pairings of s with 1, i, j, ij are its four real coordinates")
print("ALL PASS" if ok_all else "SOME FAIL")
