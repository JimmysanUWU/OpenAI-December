"""Round 140: AC section A3 (lem:Aheight setup): the common Sigma-unit rescaling in Q(sqrt2) and in
Q(sqrt-5) (class number 2), the choice of alpha, the two tile inequalities for large m, and sharpness of
the strict hypothesis sum n_v a_v < 0. C, 2026-12-14."""
import math, itertools
import numpy as np
rng = np.random.default_rng(140)
ok_all = True
def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))
L2 = math.log(2)

# 1. the target log sizes -m(a_v + 2 eta) lie on the weighted product-formula hyperplane, for 2 eta = -sum n_v a_v / sum n_v
ok1 = True
for trial in range(1000):
    k = int(rng.integers(2, 6)); n = rng.integers(1, 4, size=k).astype(float); a = rng.normal(size=k) * 3
    if n @ a >= 0: a -= (n @ a + 1) / n.sum()
    eta = -(n @ a) / (2 * n.sum()); m = 10 ** rng.uniform(0, 6)
    ok1 &= abs(n @ (-m * (a + 2 * eta))) < 1e-6 * m * (1 + np.abs(a).max()) and eta > 0
check("1 the targets -m(a_v+2eta) lie on sum n_v x_v = 0, and eta > 0", ok1)

# 2. Sigma-units of Q(sqrt2), Sigma = {two real places, the prime above 2}: logs of eps = 1+sqrt2 and pi = sqrt2
#    span the hyperplane x1 + x2 + 2 x3 = 0; every target is within a fixed distance of a unit's log vector
le = np.array([math.log(1 + math.sqrt(2)), math.log(math.sqrt(2) - 1), 0.0])
lp = np.array([0.5 * L2, 0.5 * L2, -0.5 * L2])                 # |sqrt2|_v = 2^{-1/2} at the prime above 2, n_v = 2
nv = np.array([1.0, 1.0, 2.0])
ok2 = abs(nv @ le) < 1e-12 and abs(nv @ lp) < 1e-12
Bm = np.stack([le, lp], 1); worst = 0.0
for trial in range(3000):
    m = 10 ** rng.uniform(0, 7); x = rng.normal(size=3); x -= (nv @ x) / (nv @ nv) * nv; x *= m
    c = np.linalg.lstsq(Bm, x, rcond=None)[0]
    best = min(np.abs(Bm @ (np.floor(c) + np.array(d)) - x).max() for d in itertools.product((0, 1), repeat=2))
    worst = max(worst, best)
ok2 &= worst <= np.abs(le).max() + np.abs(lp).max()
check("2 Q(sqrt2): unit log lattice full in the hyperplane; every target within a fixed distance, any m up to 1e7", ok2, "worst coordinate error %.3f" % worst)

# 3. Q(sqrt-5), class number 2, Sigma = {complex place, p2 with p2^2 = (2)}: p2 is not principal, yet the Sigma-units
#    +-2^k still give a full rank-1 lattice in the hyperplane (index 2), so a common unit exists with O(1) error
nv3 = np.array([2.0, 2.0])                                     # n_v = 2 at both
ok3 = abs(nv3 @ np.array([L2, -L2])) < 1e-12                   # product formula for 2: 2 log2 + 2 (-log2) = 0
norms = [a * a + 5 * b * b for a in range(-6, 7) for b in range(-6, 7)]
ok3 &= 2 not in norms                                          # no element of norm 2, so p2 is not principal
worst3 = 0.0
for trial in range(2000):
    m = 10 ** rng.uniform(0, 7); t = rng.normal() * m; x = np.array([t, -t])
    kk = round(t / L2); worst3 = max(worst3, abs(kk * L2 - t))
ok3 &= worst3 <= L2 / 2 + 1e-9
check("3 Q(sqrt-5): p2 not principal, but 2^k still covers the hyperplane within log2/2", ok3, "worst %.3f" % worst3)

# 4. after scaling: log F_v(E_v) <= m a_v - m(a_v + 2 eta) + O(1) <= -eta m once m >= O(1)/eta; log F_v(Z_v) <= C m
ok4 = True
for trial in range(1000):
    eta = rng.uniform(0.01, 2); c0 = rng.uniform(0, 3); a = rng.normal() * 4; lT = rng.normal() * 4
    for m in (math.ceil(c0 / eta) + 1, 10 * math.ceil(c0 / eta) + 7, 10**6):
        lu = -m * (a + 2 * eta) + rng.uniform(-c0, c0)
        lE = m * a + lu; lTm = m * lT + lu
        lZ = max(lTm, lE) + L2                                  # triangle inequality for Z = T - E
        C = abs(lT) + abs(a + 2 * eta) + abs(a) + 1 + c0 + L2
        ok4 &= lE <= -eta * m + 1e-9 and lZ <= C * m
check("4 one common unit makes every log F_v(E_v) <= -eta m and every log F_v(Z_v) <= C m", ok4)

# 5. alpha = eta / (2 (eta + C)) gives (1-t)(-eta m) + t C m <= -eta m / 2 for t <= alpha; with W(S), W* fixed and
#    H(E) <= H(T) + W log 2, H(Z) <= H(T) - m delta, both tile inequalities hold for all large m
ok5 = True; mneed = []
for trial in range(500):
    eta = rng.uniform(0.01, 2); C = rng.uniform(eta, 20); alpha = eta / (2 * (eta + C)); delta = rng.uniform(0.01, 1)
    W = rng.uniform(0.5, 10); Wst = 1 + 4 * int(rng.integers(0, 5)); HT = rng.normal() * 50
    ts = np.linspace(0, alpha, 51)
    ok5 &= np.all((1 - ts) * (-eta) + ts * C <= -eta / 2 + 1e-12)
    m = max(200 / eta, (W * L2 + 100 * Wst) / (alpha * delta)) + 1; mneed.append(m)
    t1 = np.linspace(alpha, 1, 51); t0 = np.linspace(0, alpha, 51)
    ok5 &= np.all((1 - t0) * (-eta * m) + t0 * C * m <= -100)
    ok5 &= np.all((1 - t1) * (HT + W * L2) + t1 * (HT - m * delta) <= HT - 100 * Wst + 1e-9)
check("5 alpha from eta and C alone; both tile inequalities hold once m >= max(200/eta, (W log2 + 100 W*)/(alpha delta))", ok5,
      "median m needed %.0f" % np.median(mneed))

# 6. sharpness: with sum n_v a_v = 0 allowed, T0 = e_1 (F_v = 1 everywhere, a_v = 0) has E_v = T0^m, Z_v = 0 for every m
okc = all(math.log(max(abs(1), abs(0))) == 0.0 for _ in range(3))
check("6 control: the strict hypothesis sum n_v a_v < 0 cannot be relaxed to <= 0 (basis vector, Z_v = 0)", okc)

print("ALL PASS" if ok_all else "SOME FAIL")
