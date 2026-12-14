"""Trunk attack, round 21: tests of the mean-width rule H(GHZ_S) = W(S) log q
against what is known about spectral points of tensors.  numpy only.

Checks
 1. Three points: theta_k = 1 - 2 d_ij / perimeter is >= 0 and reproduces every
    wire value (theta_i + theta_j = d_ij / W) and the GHZ value (sum = 1), so a
    quantum functional fits.
 2. Square: edges force sum(theta) = 1, diagonals force sum(theta) = sqrt 2, so no
    quantum functional fits four points (the four-point H must be new).
 3. Complete-graph EPR networks on k points: the planar supremum of
    sum d_ij / W(S) found by search never exceeds the largest cut floor(k^2/4),
    and comes close to it (k = 3..7).
 4. Necessary conditions from restrictions, on random point sets:
    tree length >= W(S); W(A u B) <= W(A) + W(B) when A, B share a point;
    triangle inequality for wires.
 5. Diagnostic: on the unit equilateral triangle, wire xy (+) wire yz has
    Gaussian cut average above the soft-rule value 2.5 log 2 (so the code-tensor
    cut formula must not be applied to such a direct sum).
"""
import itertools
import numpy as np

rng = np.random.default_rng(1)
fails = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails.append(name)


def hull(P):
    pts = sorted(map(tuple, P))
    def cr(o, a, b):
        return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0:
            lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0:
            up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]


def W(P):
    h = hull(P)
    if len(h) == 1:
        return 0.0
    return sum(np.hypot(*(np.subtract(h[i], h[(i+1) % len(h)]))) for i in range(len(h))) / 2


def dist(a, b):
    return float(np.hypot(*(np.subtract(a, b))))


# 1. three points
ok = True
for _ in range(2000):
    P = rng.normal(size=(3, 2))
    d = {(i, j): dist(P[i], P[j]) for i, j in itertools.combinations(range(3), 2)}
    per = sum(d.values())
    w = W(P)
    th = [1 - 2*d[tuple(sorted(set(range(3)) - {k}))]/per for k in range(3)]
    ok &= min(th) >= -1e-12 and abs(sum(th) - 1) < 1e-9
    ok &= all(abs(th[i] + th[j] - d[(i, j)]/w) < 1e-9 for i, j in d)
check("three points: quantum functional with theta >= 0 matches wires and GHZ", ok)

# 2. square: solve theta_i + theta_j = d_ij / W for all six pairs by least squares
Sq = np.array([[0, 0], [1, 0], [1, 1], [0, 1.]])
rows, rhs = [], []
for i, j in itertools.combinations(range(4), 2):
    r = np.zeros(4); r[i] = r[j] = 1; rows.append(r); rhs.append(dist(Sq[i], Sq[j]) / W(Sq))
sol, res, *_ = np.linalg.lstsq(np.array(rows), np.array(rhs), rcond=None)
resid = float(np.linalg.norm(np.array(rows) @ sol - np.array(rhs)))
check(f"square: no theta fits all six wires (least-squares residual {resid:.3f} > 0)", resid > 0.1)

# 3. complete-graph EPR networks
def ratio(P):
    return sum(dist(P[i], P[j]) for i, j in itertools.combinations(range(len(P)), 2)) / W(P)


for k in range(3, 8):
    best = 0.0
    for t in range(40):
        P = rng.normal(size=(k, 2)); r = ratio(P); step = 0.3
        for _ in range(300):
            Q = P + rng.normal(size=P.shape)*step; rq = ratio(Q)
            if rq > r:
                P, r = Q, rq
            else:
                step *= 0.995
        best = max(best, r)
    mc = k*k//4
    check(f"K_{k}: best planar ratio {best:.3f} <= max cut {mc} and within 15%", best <= mc + 1e-6 and best >= 0.85*mc)

# 4. necessary conditions
ok_tree = ok_union = ok_tri = True
for _ in range(1000):
    k = rng.integers(3, 7)
    P = rng.normal(size=(k, 2))
    # Prim minimum spanning tree
    inT = {0}; L = 0.0
    while len(inT) < k:
        c = min((dist(P[i], P[j]), j) for i in inT for j in range(k) if j not in inT)
        L += c[0]; inT.add(c[1])
    ok_tree &= L >= W(P) - 1e-9
    A = P[: k//2 + 1]; B = P[k//2:]
    ok_union &= W(P) <= W(A) + W(B) + 1e-9
    ok_tri &= dist(P[0], P[2]) <= dist(P[0], P[1]) + dist(P[1], P[2]) + 1e-12
check("spanning tree length >= W(S) (tree EPR network restricts to GHZ)", ok_tree)
check("W(A u B) <= W(A) + W(B) for A, B sharing a point", ok_union)
check("wire triangle inequality", ok_tri)

# 5. diagnostic on the equilateral triangle
P = {'x': np.array([0, 0.]), 'y': np.array([1, 0.]), 'z': np.array([0.5, np.sqrt(3)/2])}


def cutrank(left):
    def r(a, b):
        return 2 if ((a in left) != (b in left)) else 1
    return r('x', 'y') + r('y', 'z')


N = 100000; tot = 0.0
G = rng.normal(size=(N, 2))
for g in G:
    pr = sorted(P, key=lambda q: P[q] @ g); v = [P[q] @ g for q in pr]
    for i in range(2):
        tot += (v[i+1] - v[i]) * np.log(cutrank(set(pr[:i+1])))
avg = np.sqrt(2*np.pi)/2 * tot / N
soft = 2.5*np.log(2)
check(f"diagnostic: cut average {avg:.3f} > soft rule {soft:.3f} on wire xy (+) wire yz", avg > soft + 0.03)

print("ALL PASS" if not fails else f"{len(fails)} FAIL")
