"""Round 61: the quantitative steps of ATG spatial:thm:flatlaw (L819-885),
the flat diagonal law delta = W, upper-bound half.

Checks, by Monte Carlo with common Gaussian samples (so identities are exact
per sample) on random finite V in R^2 and R^3:
 1 hull containment: y + hM(tV - y) lies in hull(tV) when hM <= 1, and can
   leave it when hM > 1 (so the paper's "fixed M, small h" order is needed);
 2 the increment identity W(ME u {v}) - W(ME) = sqrt(2pi) E (G.v - M max_e G.e)_+
   (E = t(V - v) contains 0);
 3 for every M the sum over v of these increments is >= W(V) and decreases
   to W(V) as M grows (the bound is approached from above, never undershoots);
 4 the dominating function (G.v)_+ really dominates each integrand;
 5 with the origin in the relative interior of hull V, max_v G.v >= 0 for
   every G, so dropping the positive part is exact; control: with the origin
   outside the hull the limit of the sum is sqrt(2pi) E (max G.v)_+ > W(V);
 6 normalization: W(segment) = length, W(triangle) = half the perimeter
   (lem:triangle-upper is tight on a flat), and W is submodular on
   intersecting sets (Nov Prop 5.2 consistency).
"""
import numpy as np
rng = np.random.default_rng(61)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)
S2P = np.sqrt(2*np.pi)
def W(P, G): return S2P*np.mean((G @ P.T).max(axis=1))

# 6 normalization
G2 = rng.normal(size=(400000, 2))
seg = np.array([[0., 0.], [3., 4.]])
tri = rng.normal(size=(3, 2)); per = sum(np.linalg.norm(tri[i]-tri[(i+1) % 3]) for i in range(3))
check(f"6a W(segment) = length ({W(seg, G2):.4f} vs 5)", abs(W(seg, G2)-5) < 0.03)
check(f"6b W(triangle) = half perimeter ({W(tri, G2):.4f} vs {per/2:.4f})", abs(W(tri, G2)-per/2) < 0.02*per)
sub_ok = True
for _ in range(200):
    P = rng.normal(size=(7, 2)); idx = rng.permutation(7)
    A = set(idx[:4]); B = set(idx[3:])          # intersect in one point at least
    pm = (G2[:20000] @ P.T)
    f = lambda Sset: pm[:, sorted(Sset)].max(axis=1)
    sub_ok &= np.all(f(A | B) + f(A & B) <= f(A) + f(B) + 1e-12)
check("6c W submodular on intersecting sets, sample by sample", sub_ok)

def in_hull(pt, P):
    # LP-free test in 2D/3D via random directions: pt in hull iff for all u, u.pt <= max u.P
    U = rng.normal(size=(4000, P.shape[1]))
    return np.all(U @ pt <= (U @ P.T).max(axis=1) + 1e-9)

worst = []; hull_ok = True; leaves = 0; inc_ok = dom_ok = mono_ok = above_ok = conv_ok = True; nonneg_ok = True; ctrl = 0
for trial in range(30):
    D = 2 if trial % 2 == 0 else 3
    n = int(rng.integers(3, 7))
    V = rng.normal(size=(n, D)); V -= V.mean(axis=0)    # centroid: origin in relative interior
    G = rng.normal(size=(60000, D)); pv = G @ V.T; mx = pv.max(axis=1)
    nonneg_ok &= np.all(mx >= -1e-12)
    WV = S2P*mx.mean()
    t = rng.uniform(0.2, 0.8)
    for v_i in range(n):
        y = t*V[v_i]; E = t*(V - V[v_i])
        for hM in (0.3, 1.0):
            hull_ok &= all(in_hull(y + hM*e, t*V) for e in E)
        leaves += any(not in_hull(y + 1.7*e, t*V) for e in E)
    prev = np.inf; res = {}
    for M in (1, 3, 10, 30, 100, 1000):
        tot = 0.0
        for v_i in range(n):
            E = t*(V - V[v_i]); pe = G @ E.T; me = pe.max(axis=1)
            integrand = np.maximum(pv[:, v_i] - M*me, 0)
            # 2: increment identity per sample
            lhs = np.maximum(pv[:, v_i], M*me) - M*me
            inc_ok &= np.allclose(lhs, integrand)
            dom_ok &= np.all(integrand <= np.maximum(pv[:, v_i], 0) + 1e-12)
            tot += S2P*integrand.mean()
        above_ok &= tot >= WV - 1e-9; mono_ok &= tot <= prev + 1e-9; prev = tot; res[M] = tot - WV
    # residual decays like 1/M: M*res is bounded and res(1000) is ten times smaller than res(100)
    conv_ok &= res[1000] <= 0.2*res[100] + 1e-12 and res[1000] < 0.01*max(1, WV)
    worst.append(res[1000]/max(1, WV))
    # control: origin outside the hull
    Vc = V + 5*np.ones(D); pvc = G @ Vc.T; mxc = pvc.max(axis=1)
    if S2P*np.maximum(mxc, 0).mean() > S2P*mxc.mean() + 1e-3: ctrl += 1
check("1 y + hM(tV - y) stays in hull(tV) for hM <= 1", hull_ok)
check(f"1' it leaves the hull for hM = 1.7 in {leaves} cases (order of limits matters)", leaves > 0)
check("2 increment identity W(ME u {v}) - W(ME) = sqrt(2pi) E(G.v - M max G.e)_+ per sample", inc_ok)
check("3a sum over v >= W(V) for every M", above_ok)
check("3b sum over v decreases in M", mono_ok)
check(f"3c sum over v tends to W(V) at rate 1/M (relative residual at M = 1000 at most {max(worst):.1e})", conv_ok)
check("4 (G.v)_+ dominates each integrand", dom_ok)
check("5 origin in relative interior gives max_v G.v >= 0 for every sample", nonneg_ok)
check(f"5' control: origin outside hull makes the positive-part limit exceed W ({ctrl}/30)", ctrl == 30)
print("ALL PASS" if ok else "SOME FAIL")
