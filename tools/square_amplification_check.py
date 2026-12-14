"""Round 139: AC section A4 (lem:Asquare and its microscopic and smoothing lemmas): increment averaging
for nearly nonexpanding maps, the CAT(0) interpolation bound in the hyperbolic plane, reflection coupling
for barycenter Lipschitz bounds, triangle excess on lines, and the lower/upper bookkeeping. C, 2026-12-14."""
import math
import numpy as np
rng = np.random.default_rng(139)
ok_all = True
def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))

# 1. folded map near the identity with Lipschitz 1+o(1): the box mean of D(x) = J(f(x) - f(x+w/J)),
#    f = distance to y = g(b + delta w), tends to |w|, and the scaled increment is |w| outside a vanishing set
def fold(x, rho, ell):                   # slope -1 on a fraction rho of each period ell, slope +1 elsewhere, renormalized
    per = np.floor(x / ell); u = x - per * ell; a = ell * (1 - rho)
    base = per * ell * (1 - 2 * rho) + np.where(u < a, u, a - (u - a))
    return base / (1 - 2 * rho)
errs = []; bad = []
for J, rho in ((10**3, 0.05), (10**4, 0.01), (10**5, 0.002)):
    ell = 1 / math.sqrt(J); delta = 0.2; b = np.array([0.5, 0.5]); w = np.array([1.0, 0.0])
    g = lambda P: np.stack([fold(P[:, 0], rho, ell), P[:, 1]], 1)
    y = g((b + delta * w)[None])[0]
    X = b + (rng.uniform(-1, 1, size=(200000, 2)) * 0.01)
    f0 = np.linalg.norm(g(X) - y, axis=1); f1 = np.linalg.norm(g(X + w / J) - y, axis=1)
    D = J * (f0 - f1); errs.append(abs(D.mean() - 1))
    inc = J * np.linalg.norm(g(X + w / J) - g(X), axis=1); bad.append(np.mean(np.abs(inc - 1) > 0.05))
check("1 folded nearly nonexpanding map: box mean of D -> |w| and the bad increment set -> 0", errs[-1] < 0.03 and bad[0] > bad[1] > bad[2] and bad[-1] < 0.01,
      "mean errors " + ", ".join("%.3f" % e for e in errs) + "; bad fractions " + ", ".join("%.4f" % v for v in bad))

# 2. CAT(0) interpolation bound in the hyperbolic plane (curvature -1), and equality in the Euclidean plane
def hyp(p):                              # point of the hyperboloid from polar-like coordinates
    x, yy = p; r = math.hypot(x, yy); th = math.atan2(yy, x)
    return np.array([math.cosh(r), math.sinh(r) * math.cos(th), math.sinh(r) * math.sin(th)])
mink = lambda u, v: u[0] * v[0] - u[1] * v[1] - u[2] * v[2]
dh = lambda u, v: math.acosh(max(1.0, mink(u, v)))
def geo(u, v, t):                        # point at fraction t of the geodesic from u to v
    d = dh(u, v)
    if d < 1e-14: return u.copy()
    return (math.sinh((1 - t) * d) * u + math.sinh(t * d) * v) / math.sinh(d)
ok2 = True; worst = -1e9
for trial in range(4000):
    G, P, Y = (hyp(rng.normal(size=2) * rng.uniform(0.1, 3)) for _ in range(3)); t = rng.uniform(0, 1)
    Q = geo(G, Y, t)
    lhs = dh(P, Q) ** 2; rhs = (1 - t) * dh(P, G) ** 2 + t * dh(P, Y) ** 2 - t * (1 - t) * dh(G, Y) ** 2
    worst = max(worst, lhs - rhs); ok2 &= lhs <= rhs + 1e-9
okE = True
for trial in range(500):
    G, P, Y = rng.normal(size=(3, 2)); t = rng.uniform(); Q = (1 - t) * G + t * Y
    okE &= abs(np.sum((P - Q) ** 2) - ((1 - t) * np.sum((P - G) ** 2) + t * np.sum((P - Y) ** 2) - t * (1 - t) * np.sum((G - Y) ** 2))) < 1e-9
check("2 d(P,Q)^2 <= (1-t)d(P,G)^2 + t d(P,y)^2 - t(1-t)d(G,y)^2 in H^2 (4000 cases), equality in R^2", ok2 and okE, "worst %.1e" % worst)

# 2b. algebra: J^2 times that bound with d(P,G) <= (1+o)|w|/J, d(P,y) = f - D/J, d(G,y) = f, t = 1/(J delta)
ok2b = True
for trial in range(2000):
    J = 10 ** rng.uniform(2, 6); delta = rng.uniform(0.05, 1); wn = rng.uniform(0.1, 3); f = rng.uniform(0.01, 3); D = rng.uniform(-3, 3); t = 1 / (J * delta)
    raw = J**2 * ((1 - t) * (wn / J) ** 2 + t * (f - D / J) ** 2 - t * (1 - t) * f ** 2)
    paper = (1 - t) * wn**2 - 2 * f * D / delta + t * D**2 + f**2 / delta**2
    ok2b &= abs(raw - paper) <= 1e-7 * (1 + abs(paper) + J**2 * t * f**2)
lim = 1 - 2 * 1 * 1 + 0 + 1                                             # f/delta -> |w| = 1, D -> 1, t -> 0
check("2b the paper's displacement expression is J^2 times the CAT(0) bound, and its limit is 0", ok2b and lim == 0)

# 3. reflection coupling for radial nonincreasing kernels: residual mass O(|h|), displacements nonnegative
#    multiples of h, mean displacement length |h|, reflected residual = the other residual
ok3 = True; info = []
n = 801; xs = np.linspace(-1.5, 1.5, n); XX, YY = np.meshgrid(xs, xs, indexing='ij'); dA = (xs[1] - xs[0]) ** 2
for name, K in (("cone", lambda r: np.clip(1 - r, 0, None)), ("bump", lambda r: np.where(r < 1, np.exp(-1 / np.clip(1 - r**2, 1e-12, None)), 0.0))):
    for hv in (np.array([0.05, 0.0]), np.array([0.03, 0.04]), np.array([0.0, 0.1])):
        Z = np.stack([XX, YY], -1); c0 = np.array([-hv[0] / 2, -hv[1] / 2]); c1 = c0 + hv
        k0 = K(np.linalg.norm(Z - c0, axis=-1)); k1 = K(np.linalg.norm(Z - c1, axis=-1))
        s = k0.sum() * dA; k0 /= s; k1 /= s
        res0 = np.clip(k0 - k1, 0, None)
        u = hv / np.linalg.norm(hv); proj = (Z @ u)                       # bisector is proj = 0
        disp_len = -2 * proj                                              # reflection moves z by -2 proj u
        mass = res0.sum() * dA; mean_len = (res0 * disp_len).sum() * dA
        onside = np.all(disp_len[res0 > 1e-12] >= -1e-9)                  # residual of k0 lies on the x side
        ok3 &= onside and abs(mean_len - np.linalg.norm(hv)) < 0.02 * np.linalg.norm(hv) and mass < 3 * np.linalg.norm(hv)
        info.append("%s |h|=%.2f mass=%.3f len=%.4f" % (name, np.linalg.norm(hv), mass, mean_len))
check("3 reflection coupling: residual on the near side, mass O(|h|), mean displacement exactly |h|", ok3, "; ".join(info[:2]))

# 4. on a line with pieces sharing endpoints: triangle excess at a point <= line excess + diameter of its piece,
#    and the point-average of the piece diameter is O(J^{-1/2}) times the sum of diameters
ok4 = True; ratios = []
for J in (100, 400, 1600):
    m = int(math.isqrt(J)); pts = [hyp(np.array([k / J * 2, 0.0]) + rng.normal(size=2) * 0.02) for k in range(J + 1)]
    pieces = [list(range(i, min(i + m, J) + 1)) for i in range(0, J, m)]
    diam = [max(dh(pts[a], pts[c]) for a in pc for c in pc) for pc in pieces]
    exc_line = sum(diam) - dh(pts[0], pts[J])
    for k, pc in enumerate(pieces):
        for z in pc:
            ok4 &= dh(pts[0], pts[z]) + dh(pts[z], pts[J]) - dh(pts[0], pts[J]) <= exc_line + diam[k] + 1e-9
    mean_d = sum(len(pc) * dk for pc, dk in zip(pieces, diam)) / sum(len(pc) for pc in pieces)
    ratios.append(mean_d / sum(diam) * math.sqrt(J))
ok4 &= max(ratios) < 3
check("4 triangle excess <= line excess + piece diameter; mean piece diameter * sqrt(J) / sum stays bounded", ok4, "ratios " + ", ".join("%.2f" % r for r in ratios))

# 5. lower estimate bookkeeping: if p(G_J) < (N-1)J with N = 2A + H(T) and scaffold >= (2A - o(1))J, the mean line excess
#    is <= (H(T)-1+o(1))/(2A) -> 0; and |Q| H(T) > H(T) - 1 then contradicts p(G_J) < (N-1)J
ok5 = True
for HT in (0.5, 3.0, 40.0, 500.0):
    for A in (10.0, 1e3, 1e5):
        J = 10**6; tot = (2 * A + HT - 1) * J; scaff_min = (2 * A - 1e-3) * J
        excess_mean = (tot - scaff_min) / A / (2 * (J + 1))
        ok5 &= excess_mean <= (HT - 1 + 1e-2) / (2 * A) + 1e-12
    Q = 1 - 0.5 / max(HT, 1); ok5 &= Q * HT > HT - 1 and 2 * 7.0 + Q * HT - 1e-3 > 2 * 7.0 + HT - 1
check("5 mean line excess <= (H(T)-1)/(2A) -> 0, and |Q| close to 1 gives the contradiction", ok5)

# 6. upper estimate bookkeeping: homothety r<1 gives limits r H(L) <= H(L) (values >= 0), and the scaffold
#    2(J+1) A (1 + c(1-r) + o(1)) <= (2A+1)J once (1-r) < 1/(4cA)
ok6 = True
for A in (1.0, 10.0, 300.0):
    for c in (1.0, 5.0):
        r = 1 - 1 / (8 * c * A); J = 10**7
        ok6 &= 2 * (J + 1) * A * (1 + c * (1 - r) + 1e-6) <= (2 * A + 1) * J
ok6 &= all(r * HL <= HL for r in (0.9, 0.99) for HL in (0.0, 1.0, 7.5))
check("6 homothety ratio close to one at fixed A gives scaffold <= (2A+1)J and tile limits r H(L) <= H(L)", ok6)

print("ALL PASS" if ok_all else "SOME FAIL")
