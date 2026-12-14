"""Round 126: AC section H3a-H3b (quadratic tails, tangent entropy bound, linear digit readings,
robustness under exponential errors).

1 unit bookkeeping: n R0^2 = n (Tk)^2 r / 2; the apartment midpoint of lem:H-tails.
2 tangent cone: d(g1(t), g2(t))/t is nondecreasing in t for geodesics from Q (hyperbolic plane),
  so the tangent distance is at most the endpoint distance.
3 random binning: E sum_j |Z_j - sum p / M| <= (M sum p_i^2)^{1/2}.
4 four-point step: Euclidean apartment identity pairing = d(C,C')^2 and d(A,A') >= d(C,C');
  CAT(0) four-point bound (pairing <= d(A,A') d(C,C')) in the hyperbolic plane.
5 cor:H-box on (Z/2^m)^2 with a second unimodular coordinate system: |A cap B'||U| <= |2A||2B'|,
  I(S;S') <= log(|Gamma||A cap B'|/(|C||D|)), the index K from a maximal disjoint family of
  translates of U, H(K|S) + H(K|S') and the gap I - H(K) bounded as m grows.
6 robustness: Neumann bound and the shift arithmetic 2 rho < c.
"""
import numpy as np, math, itertools
rng = np.random.default_rng(126)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

# 1
okb = all(abs(n * (T * k * math.sqrt(r) / math.sqrt(2)) ** 2 - n * (T * k) ** 2 * r / 2) < 1e-6 * n * (T * k) ** 2 * r
          for n in [1, 4, 64] for T in [0.3, 1] for k in [10, 1e3] for r in [math.log(10), math.log(1e3)])
a, b = 2.0, 5.0
mid = lambda P, Q: tuple(tuple((x + y) / 2 for x, y in zip(p, q)) for p, q in zip(P, Q))
E1 = ((0, 2 * b), (0, 2 * b)); E2 = ((2 * a, 0), (0, 2 * a))
check("1a n R0^2 = n (Tk)^2 r / 2 with R = k sqrt r, R0 = T R / sqrt 2", okb)
check("1b ((a,b),(0,a+b)) is the midpoint of ((0,2b),(0,2b)) and ((2a,0),(0,2a)); endpoint lists agree up to order",
      mid(E1, E2) == ((a, b), (0, a + b)) and sorted(E1[0]) == sorted(E1[1]) and sorted(E2[0]) == sorted(E2[1]))

# 2 hyperbolic plane (hyperboloid model)
def hpt(t, th):  # point at distance t from origin in direction th
    return np.array([math.cosh(t), math.sinh(t) * math.cos(th), math.sinh(t) * math.sin(th)])
def hd(p, q): return math.acosh(max(1.0, p[0] * q[0] - p[1] * q[1] - p[2] * q[2]))
mono = True; tang = True
for _ in range(300):
    t1, t2 = rng.uniform(0.2, 3, 2); th = rng.uniform(0.05, 3.1)
    fr = np.linspace(1e-4, 1, 60)
    rat = [hd(hpt(f * t1, 0), hpt(f * t2, th)) / f for f in fr]
    mono &= all(np.diff(rat) >= -1e-9)
    tan = math.sqrt(t1 * t1 + t2 * t2 - 2 * t1 * t2 * math.cos(th))
    tang &= abs(rat[0] - tan) < 1e-3 and tan <= hd(hpt(t1, 0), hpt(t2, th)) + 1e-9
check("2a d(g1(f), g2(f))/f is nondecreasing in the fraction f (300 cases)", mono)
check("2b its limit is the Euclidean law of cosines and is at most the endpoint distance", tang)

# 3 random binning
worst = 0
for _ in range(60):
    n = rng.integers(50, 400); M = 2 ** rng.integers(1, 6)
    p = rng.dirichlet(np.ones(n) * 0.5) * rng.uniform(0.5, 1)
    lhs = []
    for rep in range(300):
        Z = np.bincount(rng.integers(0, M, n), weights=p, minlength=M)
        lhs.append(np.abs(Z - p.sum() / M).sum())
    worst = max(worst, np.mean(lhs) / math.sqrt(M * (p ** 2).sum()))
check("3 E sum |Z_j - sum p / M| <= (M sum p^2)^{1/2} (60 cases, 300 draws each)", worst <= 1.0)

# 4 four-point step
okf = True
for _ in range(500):
    dims = 8; Bm = np.linalg.qr(rng.normal(size=(dims, dims)))[0]
    c, c2, u, u2 = [Bm[:, i] * rng.uniform(0.1, 2) for i in range(4)]
    A, A2, C, C2 = c + u, c2 + u2, c, c2
    pair = (np.sum((A - C2) ** 2) + np.sum((A2 - C) ** 2) - np.sum((A - C) ** 2) - np.sum((A2 - C2) ** 2)) / 2
    okf &= abs(pair - (C @ C + C2 @ C2)) < 1e-9 and abs(pair - np.sum((C - C2) ** 2)) < 1e-9
    okf &= np.linalg.norm(A - A2) >= np.linalg.norm(C - C2) - 1e-12
check("4a apartment: pairing = d(Q,C)^2 + d(Q,C')^2 = d(C,C')^2 and d(A,A') >= d(C,C') (500 cases)", okf)
worst = -1
for _ in range(5000):
    P = [hpt(rng.uniform(0, 3), rng.uniform(0, 2 * math.pi)) for _ in range(4)]
    A, A2, C, C2 = P
    pair = (hd(A, C2) ** 2 + hd(A2, C) ** 2 - hd(A, C) ** 2 - hd(A2, C2) ** 2) / 2
    worst = max(worst, pair - hd(A, A2) * hd(C, C2))
check("4b CAT(0) four-point bound pairing <= d(A,A') d(C,C') in the hyperbolic plane (5000 cases)", worst <= 1e-9)
# control: on the sphere (curvature +1) the bound fails for some quadruples
def sp(th, ph): return np.array([math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)])
def sd(p, q): return math.acos(max(-1, min(1, p @ q)))
bad = 0
for _ in range(5000):
    P = [sp(rng.uniform(0, 2.5), rng.uniform(0, 2 * math.pi)) for _ in range(4)]
    A, A2, C, C2 = P
    bad = max(bad, (sd(A, C2) ** 2 + sd(A2, C) ** 2 - sd(A, C) ** 2 - sd(A2, C2) ** 2) / 2 - sd(A, A2) * sd(C, C2))
check("4c control: on the sphere the four-point bound fails", bad > 1e-3)

# 5 cor:H-box on Gamma = (Z/2^m)^2
def H(cnt):
    p = np.array(list(cnt.values()), float); p /= p.sum(); return float(-(p * np.log(p)).sum())
g = np.array([[1, 1], [1, 2]])  # unimodular
rows = []
for m in [5, 6, 7]:
    N = 2 ** m; j1, j2 = 2, 1  # fixed fiber boxes: read upper digits above j1 (S) and above j2 (S', in g coordinates)
    pts = [(x, y) for x in range(N) for y in range(N)]
    S = {p: (p[0] >> j1, p[1] >> j1) for p in pts}
    gp = {p: tuple(int(v) % N for v in g @ np.array(p)) for p in pts}
    Sp = {p: (gp[p][0] >> j2, gp[p][1] >> j2) for p in pts}
    gi = np.round(np.linalg.inv(g)).astype(int)
    Cset = {(x, y) for x in range(2 ** j1) for y in range(2 ** j1)}
    Dset = {tuple(int(v) % N for v in gi @ np.array((x, y))) for x in range(2 ** j2) for y in range(2 ** j2)}
    sub = lambda X, Y: {((a[0] - b[0]) % N, (a[1] - b[1]) % N) for a in X for b in Y}
    add = lambda X, Y: {((a[0] + b[0]) % N, (a[1] + b[1]) % N) for a in X for b in Y}
    A = sub(Cset, Cset); Bp = sub(Dset, Dset); U = add(A, Bp)
    ineq1 = len(A & Bp) * len(U) <= len(add(A, A)) * len(add(Bp, Bp))
    cS, cSp, cJ = {}, {}, {}
    for p in pts:
        cS[S[p]] = cS.get(S[p], 0) + 1; cSp[Sp[p]] = cSp.get(Sp[p], 0) + 1
        cJ[(S[p], Sp[p])] = cJ.get((S[p], Sp[p]), 0) + 1
    I = H(cS) + H(cSp) - H(cJ)
    bound = math.log(N * N * len(A & Bp) / (len(Cset) * len(Dset)))
    # maximal disjoint family of translates z + U (greedy), K = some z with p in z + 2U
    U2 = add(U, U); covered = set(); Z = []
    for p in pts:
        tr = {((p[0] + u[0]) % N, (p[1] + u[1]) % N) for u in U}
        if not (tr & covered): Z.append(p); covered |= tr
    K = {}
    for p in pts:
        for z in Z:
            if ((p[0] - z[0]) % N, (p[1] - z[1]) % N) in U2: K[p] = z; break
    allK = len(K) == len(pts)
    cK, cKS, cKSp = {}, {}, {}
    for p in pts:
        cK[K[p]] = cK.get(K[p], 0) + 1
        cKS[(K[p], S[p])] = cKS.get((K[p], S[p]), 0) + 1; cKSp[(K[p], Sp[p])] = cKSp.get((K[p], Sp[p]), 0) + 1
    HK = H(cK); amb = (H(cKS) - H(cS)) + (H(cKSp) - H(cSp))
    rows.append((m, ineq1, I, bound, allK, HK >= math.log(N * N / len(U2)) - 1e-9, amb, I - HK))
for rrow in rows:
    print("   m=%d  |AnB'||U|<=|2A||2B'|: %s  I=%.3f  bound=%.3f  K defined: %s  H(K)>=log(|G|/|2U|): %s  H(K|S)+H(K|S')=%.3f  I-H(K)=%.3f" % rrow)
check("5a |A cap B'||U| <= |2A||2B'| for m = 5, 6, 7", all(rr[1] for rr in rows))
check("5b I(S;S') <= log(|Gamma||A cap B'|/(|C||D|))", all(rr[2] <= rr[3] + 1e-9 for rr in rows))
check("5c every point gets an index K in some z + 2U, and H(K) >= log(|Gamma|/|2U|)", all(rr[4] and rr[5] for rr in rows))
check("5d H(K|S) + H(K|S') and I - H(K) stay bounded as m grows", max(rr[6] for rr in rows) < 6 and max(rr[7] for rr in rows) < 6
      and rows[-1][6] <= rows[0][6] + 1.5)

# 6 robustness
okn = True
for _ in range(300):
    d = 6; E = rng.normal(size=(d, d)); eps = 10 ** rng.uniform(-8, -1); E *= eps / np.linalg.norm(E, 2)
    inv = np.linalg.inv(np.eye(d) + E) - np.eye(d)
    okn &= np.linalg.norm(inv, 2) <= eps / (1 - eps) + 1e-12
check("6a Neumann: ||(I+E)^{-1} - I|| <= eps/(1-eps)", okn)
oks = all((rho - c) <= -rho for c in [0.5, 2] for rho in np.linspace(0.01, c / 2 - 1e-9, 20))
check("6b an error e^{-c/lambda} moves scale e^{rho/lambda} to at most e^{-rho/lambda} when 2 rho <= c", oks)
check("6c control: for 2 rho > c it does not", (0.6 - 1.0) > -0.6)
print("ALL PASS" if ok else "SOME FAIL")
