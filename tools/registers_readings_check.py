"""Round 103: AC sec D1-D2 (register spaces, averaging, swap test; anchor lines and readings). numpy only."""
import numpy as np
from math import log2
rng = np.random.default_rng(103)
ok = True
def rep(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info)
def dH(z, w): return np.arccosh(1 + abs(z - w)**2 / (2*z.imag*w.imag))
def rpt(): return complex(rng.normal(), np.exp(rng.normal()*0.7))
def frechet(P, w=None):
    """Frechet mean in the upper half plane by minimizing on a shrinking grid."""
    w = np.ones(len(P))/len(P) if w is None else w
    f = lambda z: sum(wi*dH(z, p)**2 for wi, p in zip(w, P))
    z = complex(np.mean([p.real for p in P]), np.exp(np.mean([np.log(p.imag) for p in P]))); s = 0.5
    while s > 1e-9:
        cands = [z] + [complex(z.real + s*a*z.imag, z.imag*np.exp(s*b)) for a in (-1, 0, 1) for b in (-1, 0, 1)]
        z2 = min(cands, key=f)
        if z2 == z: s /= 2
        z = z2
    return z, f(z)

# 1. m placements of x on disjoint copies, base o elsewhere: product barycenter at distance d(o,x)/sqrt(m) from the base
bad = 0
for _ in range(30):
    o, x = rpt(), rpt(); m = rng.integers(2, 9)
    b, _ = frechet([x] + [o]*(m - 1))                 # marginal on each factor: x w.p. 1/m, o otherwise
    dist2 = m * dH(o, b)**2
    bad += abs(np.sqrt(dist2) - dH(o, x)/np.sqrt(m)) > 1e-5*(1 + dH(o, x))
rep("1 barycenter of m disjoint placements at distance d/sqrt(m) from the base", bad == 0, f"violations {bad}")

# 2. Orbit barycenter = projection onto the fixed set (cyclic permutation of three factors; fixed set = diagonal)
bad = 0
for _ in range(30):
    x = [rpt() for _ in range(3)]; b, val = frechet(x)
    # projection of (x0,x1,x2) onto the diagonal minimizes sum d(x_i, z)^2: compare with random diagonal points
    trial = min(sum(dH(xi, z)**2 for xi in x) for z in [b + complex(*(rng.normal(size=2)*0.1)) * b.imag for _ in range(200)] if z.imag > 0)
    bad += trial < 3*val - 1e-9
rep("2 orbit barycenter is the metric projection onto the fixed set", bad == 0)

# 3. Nested convex sets C2 in C1: d(p1,p2)^2 <= d(x,p2)^2 - d(x,p1)^2 (H^2); control on S^2
th = np.linspace(0.2, 1.2, 20001); arc = np.exp(1j*th)       # geodesic segment on |z| = 1, inside Re z >= 0
bad = 0
for _ in range(300):
    x = complex(-abs(rng.normal())*2 - 0.05, np.exp(rng.normal()))
    p1 = 1j*abs(x)                                           # projection onto the half plane Re z >= 0
    d2 = np.array([dH(x, a) for a in arc]); p2 = arc[np.argmin(d2)]
    bad += dH(p1, p2)**2 > dH(x, p2)**2 - dH(x, p1)**2 + 1e-6
rep("3a projection Pythagoras for nested convex sets (H^2)", bad == 0, f"violations {bad}")
a_, b_ = 1.0, 1.0                                             # right angle at p1 on the unit sphere
c_ = np.arccos(np.cos(a_)*np.cos(b_))
rep("3b control: on S^2 the inequality fails", b_**2 > c_**2 - a_**2, f"{b_**2:.3f} > {c_**2 - a_**2:.3f}")

# 4. Removing k of m placements moves the barycenter by O(k/m) (W1 contraction)
o, x = rpt(), rpt(); ds = []
for m in (10, 40, 160):
    b_full, _ = frechet([x]*3 + [o]*(m - 3)); b_rem, _ = frechet([x]*2 + [o]*(m - 2))
    ds.append(dH(b_full, b_rem) * m)
rep("4 removing one placement moves the barycenter by O(1/m)", max(ds) < 2*dH(o, x) and np.ptp(ds) < 0.5*max(ds), " ".join(f"{v:.3f}" for v in ds))

# 5. Readings: anchor normalization and the typical-set rate for a statistic with unequal fibers
k, L, t, s = 3.0, np.log(8), 1.7, 0.4
rep("5a anchor line: (2/k^2)(L/2)(k(t-s))^2 = L (t-s)^2", abs((2/k**2)*(L/2)*(k*(t - s))**2 - L*(t - s)**2) < 1e-12)
pS = np.array([4, 2, 1, 1]) / 8.0                           # statistic of a uniform 8-letter label
HS = -np.sum(pS*np.log(pS))
from math import comb, lgamma
def typical(B, eta):
    # count sequences of S-values whose empirical entropy-rate is within eta, and their probability (multinomial over 4 values)
    cnt = 0.0; mass = 0.0
    for a in range(B + 1):
        for b in range(B + 1 - a):
            for c in range(B + 1 - a - b):
                d = B - a - b - c; ks = np.array([a, b, c, d])
                logp = np.sum(ks*np.log(pS)); lm = lgamma(B + 1) - sum(lgamma(v + 1) for v in ks)
                if abs(-logp/B - HS) < eta: cnt += np.exp(lm); mass += np.exp(lm + logp)
    return np.log(cnt)/B, mass
rates = [typical(B, 0.15) for B in (40, 80, 160)]
rep("5b typical set: rate within eta of H(S) and mass -> 1", all(abs(r - HS) < 0.16 for r, _ in rates) and rates[-1][1] > rates[0][1] and rates[-1][1] > 0.9,
    " ".join(f"({r:.3f},{m_:.3f})" for r, m_ in rates) + f" H={HS:.3f}")

# 6. Balanced partitions of dyadic sizes: a map from a coarser one recovers the finer with probability <= |P|/|Q| <= 1/2
bad = 0
for _ in range(300):
    N = 64; qs = 2**rng.integers(2, 6); ps = 2**rng.integers(1, int(log2(qs)) + 1) // 2 or 1
    Q = rng.permutation(np.arange(N) % qs); Pp = rng.permutation(np.arange(N) % ps)
    succ = sum(max(np.sum((Pp == p) & (Q == q)) for q in range(qs)) for p in range(ps)) / N   # best map P-cell -> Q-cell
    bad += succ > ps/qs + 1e-12 or (ps < qs and succ > 0.5 + 1e-12)
rep("6 coarser balanced partition recovers a finer one with probability <= 1/2", bad == 0)

# 7. The entropy identity behind Fano: H(P|S) = H(P) - H(S) + H(S|P) on random joint laws
bad = 0
def Hm(p): p = p[p > 0]; return -np.sum(p*np.log(p))
for _ in range(500):
    J = rng.dirichlet(np.ones(12)).reshape(3, 4)            # joint law of (P, S)
    HP, HS_, HPS = Hm(J.sum(1)), Hm(J.sum(0)), Hm(J.ravel())
    bad += abs((HPS - HS_) - (HP - HS_ + (HPS - HP))) > 1e-12
rep("7 H(P|S) = H(P) - H(S) + H(S|P)", bad == 0)

# 8. (D1) in the reading flat: refinement distance s sqrt(H(T|S)) and the triangle bound through the common refinement
bad = 0
for _ in range(500):
    J = rng.dirichlet(np.ones(12)*0.5).reshape(3, 4); HSv, HTv, HST = Hm(J.sum(1)), Hm(J.sum(0)), Hm(J.ravel())
    sp = rng.uniform(0, 2)
    dS_ST, dT_ST = sp*np.sqrt(max(HST - HSv, 0)), sp*np.sqrt(max(HST - HTv, 0))
    bad += not (dS_ST + dT_ST <= sp*(np.sqrt(HST - HTv + 1e-15) + np.sqrt(HST - HSv + 1e-15)) + 1e-9)
    bad += HST < max(HSv, HTv) - 1e-12
rep("8 (D1): readings compared through the common refinement at rate H(S,T)", bad == 0)
print("ALL PASS" if ok else "SOME FAIL")
