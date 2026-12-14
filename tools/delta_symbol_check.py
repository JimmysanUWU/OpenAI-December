"""Round 63: the symbols Delta and delta in ATG, a "definition used in two
senses" audit.

ATG defines Delta(I) twice: in the introduction (L175) as half the
perimeter of the convex hull of a planar set, and in the rank-bound
section (L536) as the normalized Gaussian width sqrt(2 pi) E max g.x of a
planar set. Parts I-III then use Delta(P) for P in R^k (sec 6 L1467,
sec 7 L1873, sec 9 L2547) and the flat law (L823) asserts
delta = Delta = W in every dimension. Checks:
 1 Cauchy's formula: the two definitions agree on every finite planar set,
   including collinear sets (segment: length) and repeated points;
 2 on a line (k = 1, the only load-bearing case) both equal the diameter,
   so Delta_1 = Delta(S_1) = 2 for S_1 = {-1, 1};
 3 in R^3 the Gaussian width of 4 non-coplanar points is not half the
   perimeter of any face polygon or of the hull's planar shadows in
   general, so for k >= 3 only the Gaussian reading of L536 makes sense; it
   is the one the flat law fixes. Three points are always coplanar, so the
   readings agree for |P| <= 3 in every dimension.
"""
import numpy as np, itertools
rng = np.random.default_rng(63)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)
S2P = np.sqrt(2*np.pi)
def Wg(P, n=400000):
    G = rng.normal(size=(n, P.shape[1])); return S2P*(G @ P.T).max(axis=1).mean()
def hull_perimeter(P):
    P = np.unique(np.round(P, 12), axis=0)
    if len(P) == 1: return 0.0
    c = P.mean(0); ang = np.arctan2(P[:, 1]-c[1], P[:, 0]-c[0]); P = P[np.argsort(ang)]
    # Andrew monotone chain
    pts = sorted(map(tuple, P))
    def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 1e-15: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 1e-15: up.pop()
        up.append(p)
    h = np.array(lo[:-1]+up[:-1])
    return sum(np.linalg.norm(h[i]-h[(i+1) % len(h)]) for i in range(len(h)))
def W_circle(P, m=400000):
    # sqrt(2pi) E max g.x = E|g| sqrt(2pi) * mean over directions of h(u); E|g| = sqrt(pi/2) in 2D
    th = np.linspace(0, 2*np.pi, m, endpoint=False); U = np.stack([np.cos(th), np.sin(th)], 1)
    return S2P*np.sqrt(np.pi/2)*(U @ P.T).max(axis=1).mean()
c1 = True; worst = 0
for trial in range(200):
    kind = trial % 4
    n = int(rng.integers(1, 8))
    if kind == 0: P = rng.normal(size=(n, 2))
    elif kind == 1: d = rng.normal(size=2); P = np.outer(rng.normal(size=n), d) + rng.normal(size=2)  # collinear
    elif kind == 2: P = rng.normal(size=(n, 2)); P = np.vstack([P, P[:1]])  # repeated point
    else: P = rng.integers(-3, 4, size=(n, 2)).astype(float)
    a, b = W_circle(P), hull_perimeter(P)/2
    worst = max(worst, abs(a-b)/max(1, b)); c1 &= abs(a-b) <= 1e-6*max(1, b)
check(f"1 Cauchy: Gaussian width = half hull perimeter on 200 planar sets incl. collinear and repeated (max rel err {worst:.1e})", c1)
c2 = True
for _ in range(100):
    x = rng.normal(size=(int(rng.integers(2, 6)), 1)); c2 &= abs(W_circle(np.hstack([x, 0*x])) - (x.max()-x.min())) < 1e-6
c2 &= abs(W_circle(np.array([[-1., 0], [1, 0]])) - 2) < 1e-9
check("2 on a line both readings equal the diameter; Delta_1 = 2", c2)
T = np.array([[1., 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]])
wt = Wg(T, 1000000)
face = hull_perimeter(np.array([[0, 0], [np.sqrt(8), 0], [np.sqrt(2), np.sqrt(6)]]))/2
shadows = [hull_perimeter((T @ np.linalg.qr(rng.normal(size=(3, 3)))[0][:, :2]))/2 for _ in range(2000)]
check(f"3 regular tetrahedron: Gaussian width {wt:.4f}, half face perimeter {face:.4f}, shadows' half perimeters range {min(shadows):.3f}-{max(shadows):.3f}", abs(wt-face) > 0.05)
P3 = rng.normal(size=(3, 3)); Q, _ = np.linalg.qr(np.vstack([P3[1]-P3[0], P3[2]-P3[0], rng.normal(size=3)]).T)
pl = (P3-P3[0]) @ Q[:, :2]
check("3' three points in R^3: Gaussian width = half triangle perimeter", abs(Wg(P3, 1000000) - hull_perimeter(pl)/2) < 0.01*hull_perimeter(pl))
print("ALL PASS" if ok else "SOME FAIL")
