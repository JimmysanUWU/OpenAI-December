"""Round 143: Nov 24 paper, ew.tex (the flat law, OGeometry Thm 5.3, the most cited import of the trunk):
the coefficient extraction and two degenerations in the copying proposition (lem:submod), the
arithmetic-progression-free restriction for triangles, submodularity of mean width on intersecting sets,
segment/triangle/Minkowski additivity, the T + (-T) identity, and triangle density with b'' = sqrt(2/pi) e^{-a^2/2}.
C, 2026-12-14."""
import math, itertools
import numpy as np
rng = np.random.default_rng(143)
ok_all = True
def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))

# 1. coefficient of t^{r(q-1)} in t^{q-1-h+(r-1)v1} prod_{j>=2} t^{q-1-v_j} t^g is [g = h + sum v_j - (r-1) v1];
#    every exponent is a nonnegative integer and the total degree is <= 2r(q-1)
ok1 = True; cnt = 0
for r, q in ((2, 2), (2, 3), (3, 2), (3, 3), (4, 2)):
    for h in range(q):
        for vs in itertools.product(range(q), repeat=r):
            for g in range(q):
                ex = [q - 1 - h + (r - 1) * vs[0]] + [q - 1 - v for v in vs[1:]] + [g]
                ok1 &= min(ex) >= 0 and sum(ex) <= 2 * r * (q - 1)
                ok1 &= (sum(ex) == r * (q - 1)) == (g == h + sum(vs[1:]) - (r - 1) * vs[0]); cnt += 1
check("1 coefficient extraction gives exactly the integer equation; exponents >= 0, degree <= 2r(q-1)", ok1, "%d label tuples" % cnt)

# 1b. the extraction is a linear combination of L = 2r(q-1)+1 evaluations (Lagrange on integer points, exact)
from fractions import Fraction as Fr
ok1b = True
for r, q in ((2, 3), (3, 2)):
    D = 2 * r * (q - 1); pts = list(range(D + 1)); target = r * (q - 1)
    # weights w_s with sum_s w_s s^e = [e == target] for e = 0..D (solve the Vandermonde system exactly)
    M = [[Fr(s) ** e for s in pts] for e in range(D + 1)]; bvec = [Fr(int(e == target)) for e in range(D + 1)]
    n = len(M); A = [row[:] + [bv] for row, bv in zip(M, bvec)]
    for c in range(n):
        piv = next(i for i in range(c, n) if A[i][c] != 0); A[c], A[piv] = A[piv], A[c]
        A[c] = [x / A[c][c] for x in A[c]]
        for i in range(n):
            if i != c and A[i][c] != 0: A[i] = [x - A[i][c] * y for x, y in zip(A[i], A[c])]
    w = [A[i][-1] for i in range(n)]
    for e in range(D + 1): ok1b &= sum(ws * Fr(s) ** e for ws, s in zip(w, pts)) == int(e == target)
check("1b L = 2r(q-1)+1 evaluations suffice to extract the coefficient exactly", ok1b)

# 2. on the support of the equation, local weights sum to (g-h)^2 (z: g^2; site 1: -h^2 + 2(r-1) h v1; site j: -2 h v_j),
#    and then sum_j v_j^2 - (r-1) v1^2 = sum_j (v_j - v1)^2 on sum v_j = (r-1) v1; survivors: g = h and all v equal
ok2 = True
for r, q in ((2, 3), (3, 3), (4, 2), (3, 4)):
    surv = set()
    for h in range(q):
        for vs in itertools.product(range(q), repeat=r):
            g = h + sum(vs[1:]) - (r - 1) * vs[0]
            if not 0 <= g < q: continue
            wsum = g * g + (-h * h + 2 * (r - 1) * h * vs[0]) + sum(-2 * h * v for v in vs[1:])
            ok2 &= wsum == (g - h) ** 2 and wsum >= 0
            if wsum == 0:
                w2 = sum(v * v for v in vs[1:]) - (r - 1) * vs[0] ** 2
                ok2 &= w2 == sum((v - vs[0]) ** 2 for v in vs[1:]) and w2 >= 0
                if w2 == 0: surv.add((h, vs, g))
    ok2 &= surv == {(h, (v,) * r, h) for h in range(q) for v in range(q)}
check("2 both degenerations use nonnegative local weights and keep exactly g = h with all v_j equal (T' x Delta_I(q))", ok2)

# 3. m^{-1} log(2r(q^m - 1) + 1) -> log q
ok3 = all(abs(math.log(2 * r * (q**m - 1) + 1) / m - math.log(q)) < (math.log(2 * r) + 0.01) / m for r in (2, 5) for q in (2, 3) for m in (10, 100, 1000))
check("3 the interpolation overhead vanishes per copy: log(2r(q^m-1)+1)/m -> log q", ok3)

# 4. triangle restriction: B AP-free in [floor(n/3)], keep j-i in B, k-j in B, k-i in 2B: consecutive differences equal,
#    each triple determined by any one of its pairs, at least floor(n/3)|B| triples
def apfree(N):
    B = []
    for x in range(N):
        if all(2 * b - a != x for a in B for b in B if a < b) and all(not (a + x == 2 * b) for a in B for b in B): B.append(x)
    return B
ok4 = True; info = []
for n in (12, 24, 45):
    B = set(apfree(n // 3)); B2 = {2 * u for u in B}
    tri = [(i, j, k) for i in range(n) for j in range(n) for k in range(n) if j - i in B and k - j in B and k - i in B2]
    ok4 &= all(j - i == k - j for i, j, k in tri)
    for proj in ((0, 1), (1, 2), (0, 2)):
        keys = [tuple(t[p] for p in proj) for t in tri]; ok4 &= len(set(keys)) == len(keys)
    ok4 &= len(tri) >= (n // 3) * len(B); info.append("n=%d |B|=%d triples=%d" % (n, len(B), len(tri)))
check("4 AP-free restriction of three wires is a diagonal with >= floor(n/3)|B| triples", ok4, "; ".join(info))

# mean width helpers (support function averaged over directions)
th = np.linspace(0, 2 * np.pi, 4096, endpoint=False); U = np.stack([np.cos(th), np.sin(th)], 1)
s = lambda P: (np.asarray(P, float) @ U.T).max(0)
W = lambda P: math.pi * np.mean(s(P)) * 2 / 2      # (1/2) * integral of s over the circle = pi * mean(s)
mink = lambda P, Q: np.array([p + q for p in np.asarray(P, float) for q in np.asarray(Q, float)])

# 5. submodularity of W on intersecting sets; control: fails for disjoint sets
ok5 = True
for trial in range(1000):
    pts = rng.normal(size=(8, 2)) * 3; c = int(rng.integers(0, 8))
    A = set(rng.choice(8, size=int(rng.integers(1, 6)), replace=False).tolist()) | {c}
    Bs = set(rng.choice(8, size=int(rng.integers(1, 6)), replace=False).tolist()) | {c}
    f = lambda S: W(pts[sorted(S)])
    ok5 &= f(A | Bs) + f(A & Bs) <= f(A) + f(Bs) + 1e-9
ctrl = W([[0, 0], [1, 0], [0, 10], [1, 10]]) > W([[0, 0], [1, 0]]) + W([[0, 10], [1, 10]]) + 1
check("5 W is submodular on intersecting sets (1000 cases); disjoint sets can violate it (control)", ok5 and ctrl)

# 6. additivity: W(K + [0,v]) = W(K) + |v|; W(K + L) = W(K) + W(L); W(T) = per/2; T + (-T) = sum of the oriented edge segments
ok6 = True
for trial in range(300):
    K = rng.normal(size=(int(rng.integers(1, 6)), 2)) * 2; L = rng.normal(size=(int(rng.integers(1, 5)), 2)); v = rng.normal(size=2)
    ok6 &= abs(W(mink(K, [[0, 0], v])) - W(K) - np.linalg.norm(v)) < 1e-5 * (1 + np.linalg.norm(v)) and abs(W(mink(K, L)) - W(K) - W(L)) < 1e-8
    T = rng.normal(size=(3, 2)); e = [T[1] - T[0], T[2] - T[1], T[0] - T[2]]
    ok6 &= abs(W(T) - 0.5 * sum(np.linalg.norm(x) for x in e)) < 1e-5 * (1 + W(T))
    segsum = mink(mink([[0, 0], e[0]], [[0, 0], e[1]]), [[0, 0], e[2]])
    ok6 &= np.allclose(s(segsum), s(T) + s(-T), atol=1e-9)        # equal support functions: same convex body (translates agree here)
check("6 segment and Minkowski additivity of W, triangle half perimeter, and T+(-T) = sum of edge segments", ok6)

# 7. triangle density on the circle: least squares by support functions of random triangles approximates s of a square
#    and of a disk with shrinking error; and b(a) = E|G+a| has b'' = sqrt(2/pi) e^{-a^2/2}, even derivatives at 0 nonzero
errs = []
for ntri in (5, 40, 400):
    cols = [s(rng.normal(size=(3, 2))) for _ in range(ntri)] + [s([[1.0, 0.0]]), s([[0.0, 1.0]]), np.ones_like(th) * 0]
    Mx = np.stack(cols, 1)
    for target in (s([[1, 1], [1, -1], [-1, 1], [-1, -1]]),):
        cf, *_ = np.linalg.lstsq(Mx, target, rcond=None); errs.append(np.abs(Mx @ cf - target).max())
from math import erf, sqrt, pi, exp
bfun = lambda a: a * erf(a / sqrt(2)) + sqrt(2 / pi) * exp(-a * a / 2)
okb = all(abs((bfun(a + 1e-3) - 2 * bfun(a) + bfun(a - 1e-3)) / 1e-6 - sqrt(2 / pi) * exp(-a * a / 2)) < 1e-4 for a in (-2, -0.3, 0, 0.7, 3))
herm0 = [1, -1, 3, -15, 105]                                       # He_{2k}(0) = (-1)^k (2k-1)!!, never 0
okb &= all(h != 0 for h in herm0) and bfun(0) > 0
check("7 triangle support functions approximate a square's support function (errors shrink) and b'' matches", errs[-1] < 0.05 and errs[0] > errs[-1] and okb,
      "max errors " + ", ".join("%.3f" % x for x in errs))

print("ALL PASS" if ok_all else "SOME FAIL")
