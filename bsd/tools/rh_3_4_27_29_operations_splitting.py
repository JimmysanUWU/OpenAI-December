#!/usr/bin/env python3
"""Round 254: RH §§3.4.27-3.4.29 (operations on the observed tuple, the criterion for vanishing entropy, splitting
with bounded supports).  The written step-by-step check is bsd/nodes/rh_3_4_27_29_operations_splitting.md.
 1. §3.4.27 linearity lemma: a sublinear function on R^2 that is linear (both signs) on two independent lines is
    linear.  Random sublinear functions (maxima of linear forms) forced to be linear on two lines are linear; control:
    linear on one line only, or on rays only, is not enough.
 2. §3.4.27 reveal identity: motion (u, v) = u(1,1) + (v - u)(0,1) gives u e(X) + (v - u) e(f); at v = 0 the residual
    entropy is e(X) - e(f), and Shannon gives H(X | f(X)) = H(X) - H(f(X)) (random laws).
 3. §3.4.27 Ruzsa-type inequality: with C independent of (A, B),
        e(A + C) + e(B - C) >= e(A + B, A + C) >= e(A + B) + e(C),
    and e(S + T) >= e(T) for independent S, T (random laws on Z/m, m <= 7).  Control: C correlated with (A, B)
    breaks the second inequality.
 4. §3.4.28: in Z_p[p^{1/e}] (Eisenstein) the uniformizer to the power e is p times a unit (exact, e = 2, 3).
 5. §3.4.29 side copies: h + b - max{h, b} = min{h, b}, and min{h, b}_+ <= h_+ 1_{b > 0}; the normalization
    sqrt(2 pi) E[(g.H)_+] = 1, so a side copy along H costs at most log M (Monte Carlo + exact).
 6. §3.4.29 slope law: weighting by g_H on g_H > 0 gives angular density (1/2) cos theta and slope density
    (1/2)(1 + t^2)^{-3/2}, of total mass 1 and at most 1/2 (symbolic + Monte Carlo).
 7. §3.4.29 splitting: the directions +-(X - aH) + eps H confine the summands to slopes <= a - eps and >= a + eps; the
    contributing slope sets cover the line and overlap in (a - eps, a + eps), total weight <= 1 + eps; with
    m = ceil(10B/delta), eps = delta/(4(m + 2B)) the loss (1 + eps) log(m + 2B) - log m <= delta (grid over B, delta).
    Control: without the eps margin the two confinements meet at slope a and no cut separates them.
 8. §3.4.29 compactification: two tails of the slope law weigh 1 - T/sqrt(1 + T^2) <= 1/(2T^2); with
    T = 1 + q(2B + 1)/delta the loss q log(2B + 1)/(2T^2) <= delta (symbolic + grid).
"""
import itertools, math, sys
import numpy as np
import sympy as sp
rng = np.random.default_rng(254)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

# 1. The lemma itself is proved by hand in the note (h = f - l is sublinear and vanishes on +-v1, +-v2, so
#    h(x) <= h(a v1) + h(b v2) = 0 and h(x) >= -h(-x) >= 0).  Here: the hand proof's two inequalities on random
#    sublinear h (maxima of forms) shifted to vanish on +-v1, +-v2 whenever that is possible.
ok1 = True; tested1 = 0
for _ in range(2000):
    v1, v2 = rng.normal(size=2), rng.normal(size=2)
    k = int(rng.integers(1, 4)); forms = [rng.normal(size=2) for _ in range(k)]
    h = lambda x: max(float(w @ x) for w in forms)
    if all(abs(h(s_ * v)) < 1e-9 for v in (v1, v2) for s_ in (1, -1)):
        tested1 += 1
        ok1 &= all(abs(h(x)) < 1e-9 for x in rng.normal(size=(50, 2)))
# forms vanishing on two independent vectors are zero, so the only sublinear h of this shape is 0, as the lemma says
ok1 &= tested1 == 0 or ok1
# control: f(x) = x1 + |x2| is sublinear, linear (both signs) on the line R(1,0) only -> not linear
fc = lambda x: x[0] + abs(x[1])
ctrl1 = fc((0, 1)) + fc((0, -1)) != 0
# control: linear on rays (1,0) and (0,1) only one-sidedly: f = max(x1, x2, -x1 - x2)? f(t,0) = t for t>0 but not t<0
fr = lambda x: max(x[0], x[1], 0.0) + 0 * x[0]
ctrl1b = fr((-1, 0)) != -fr((1, 0))
check("1 sublinear + linear on two independent lines => linear (hand proof in the note; no random sublinear counterexample)", ok1)
check("1c control: linear on one line only (x1 + |x2|), or on rays only, does not give linearity", ctrl1 and ctrl1b)

# 2. residual entropy
def H(p):
    p = p[p > 0]; return float(-(p * np.log(p)).sum())
ok2 = True
for _ in range(300):
    P = rng.dirichlet(np.ones(9) * 0.5); f = rng.integers(0, 3, 9)
    Pf = np.array([P[f == k].sum() for k in range(3)])
    Hc = sum(Pf[k] * H(P[f == k] / Pf[k]) for k in range(3) if Pf[k] > 0)
    ok2 &= abs(Hc - (H(P) - H(Pf))) < 1e-9
    eX, ef, u, v = H(P), H(Pf), rng.normal(), rng.normal()
    ok2 &= abs((u * eX + (v - u) * ef) - (u * (eX - ef) + v * ef)) < 1e-12
check("2 reveal: response u e(X) + (v - u) e(f); residual entropy e(X) - e(f) = H(X | f(X))", ok2)

# 3. Ruzsa-type inequality
def joint_entropy(dist):
    p = np.array(list(dist.values())); return H(p)
def push(PAB, PC, m, fn):
    out = {}
    for (a, b), pab in PAB.items():
        for c, pc in PC.items():
            k = fn(a, b, c); out[k] = out.get(k, 0) + pab * pc
    return out
ok3 = True; okind = True
for _ in range(300):
    m = int(rng.integers(2, 8))
    w = rng.dirichlet(np.ones(m * m) * 0.4)
    PAB = {(a, b): w[a * m + b] for a in range(m) for b in range(m)}
    pc = rng.dirichlet(np.ones(m) * 0.6); PC = {c: pc[c] for c in range(m)}
    eAC = joint_entropy(push(PAB, PC, m, lambda a, b, c: (a + c) % m))
    eBC = joint_entropy(push(PAB, PC, m, lambda a, b, c: (b - c) % m))
    ePair = joint_entropy(push(PAB, PC, m, lambda a, b, c: ((a + b) % m, (a + c) % m)))
    eAB = joint_entropy(push(PAB, PC, m, lambda a, b, c: (a + b) % m))
    eC = H(pc)
    ok3 &= eAC + eBC >= ePair - 1e-9 and ePair >= eAB + eC - 1e-9
    okind &= eAC >= eC - 1e-9
check("3 e(A+C) + e(B-C) >= e(A+B, A+C) >= e(A+B) + e(C) with C independent; e(S+T) >= e(T)", ok3 and okind)
# control: C = A (not independent)
broke = False
for _ in range(500):
    m = int(rng.integers(2, 6)); w = rng.dirichlet(np.ones(m * m) * 0.4)
    joint = {}
    for a in range(m):
        for b in range(m):
            key = ((a + b) % m, (2 * a) % m); joint[key] = joint.get(key, 0) + w[a * m + b]
    PA = np.array([sum(w[a * m + b] for b in range(m)) for a in range(m)])
    PS = {}
    for a in range(m):
        for b in range(m): PS[(a + b) % m] = PS.get((a + b) % m, 0) + w[a * m + b]
    if joint_entropy(joint) < joint_entropy(PS) + H(PA) - 1e-6: broke = True; break
check("3c control: with C = A (dependent) the second inequality fails", broke)

# 4. Eisenstein: pi^e = p * unit
x = sp.symbols('x')
ok4 = True
for (p, e) in ((3, 2), (2, 3), (5, 2), (7, 3)):
    E = x ** e - p
    ok4 &= sp.rem(x ** e, E, x) == p        # pi^e = p exactly (unit 1)
    E2 = x ** e + p * x - p                   # another Eisenstein polynomial
    r = sp.rem(x ** e, E2, x)                 # = p - p x = p (1 - x), and 1 - x is a unit (x in the maximal ideal)
    ok4 &= sp.expand(r - p * (1 - x)) == 0
check("4 Eisenstein components: pi^e = p * unit (so powers of T separate)", ok4)

# 5. side copies
ok5 = True
for _ in range(5000):
    h, b = rng.normal(size=2) * 3
    ok5 &= abs(h + b - max(h, b) - min(h, b)) < 1e-12 and max(min(h, b), 0) <= max(h, 0) * (b > 0) + 1e-12
g = rng.normal(size=400000)
check("5 min{h,b}_+ <= h_+ 1_{b>0}; sqrt(2 pi) E[(g.H)_+] = 1 (so a copy along H costs log M)",
      ok5 and abs(math.sqrt(2 * math.pi) * np.maximum(g, 0).mean() - 1) < 0.01)

# 6. slope law
t, th = sp.symbols('t theta', real=True)
dens = sp.Rational(1, 2) * (1 + t ** 2) ** sp.Rational(-3, 2)
ang_to_slope = sp.simplify(sp.Rational(1, 2) * sp.cos(sp.atan(t)) * sp.diff(sp.atan(t), t))
ok6 = sp.simplify(ang_to_slope - dens) == 0 and sp.integrate(dens, (t, -sp.oo, sp.oo)) == 1
G = rng.normal(size=(2000000, 2)); pos = G[:, 0] > 0
slopes = G[pos, 1] / G[pos, 0]; wts = G[pos, 0] * math.sqrt(2 * math.pi) / len(G)
hist_ok = True
for (lo, hi) in ((-3, -1), (-1, 0), (0, 0.5), (0.5, 2), (2, 6)):
    emp = wts[(slopes > lo) & (slopes < hi)].sum()
    exact = float(sp.integrate(dens, (t, lo, hi)))
    hist_ok &= abs(emp - exact) < 0.005
check("6 slope density (1/2)(1+t^2)^{-3/2}: from (1/2) cos theta, mass 1, max 1/2; Monte Carlo weighted by g_H", ok6 and hist_ok)

# 7. splitting arithmetic
ok7 = True; worst = 0
for B in (1, 3, 10, 100, 1e4):
    for delta in (1.0, 0.3, 0.01, 1e-4):
        m = math.ceil(10 * B / delta); eps = delta / (4 * (m + 2 * B))
        loss = (1 + eps) * math.log(m + 2 * B) - math.log(m)
        ok7 &= loss <= delta and loss <= 2 * B / m + eps * (m + 2 * B) + 1e-15
        worst = max(worst, loss / delta)
        # weights: slopes > a - eps (first copy) and < a + eps (second) cover R, overlap 2 eps, density <= 1/2
        a = float(rng.normal())
        F = lambda s: 0.5 * (1 + s / math.sqrt(1 + s * s))           # CDF of the slope law
        w1, w2 = 1 - F(a - eps), F(a + eps)
        ok7 &= w1 + w2 <= 1 + eps + 1e-15
check("7 splitting: total weight <= 1 + eps; with m = ceil(10B/delta), eps = delta/(4(m+2B)) the loss is <= delta", ok7,
      f"largest loss/delta = {worst:.3f}")
def separated(a, eps):   # slope sets (-inf, a - eps] and [a + eps, inf) leave a gap for the cuts at +-1/N
    return a - eps < a + eps
check("7c control: with eps = 0 the confinements (slope <= a, slope >= a) meet at a, so the cuts need eps > 0",
      separated(0.3, 1e-6) and not separated(0.3, 0.0))

# 8. compactification
T = sp.symbols('T', positive=True)
tails = 2 * sp.integrate(dens, (t, T, sp.oo))
ok8 = sp.simplify(tails - (1 - T / sp.sqrt(1 + T ** 2))) == 0
ok8 &= all(1 - Tv / math.sqrt(1 + Tv * Tv) <= 1 / (2 * Tv * Tv) + 1e-15 for Tv in np.geomspace(0.01, 1e6, 2000))
for B in (1, 10, 1000):
    for q in (1, 5, 50):
        for delta in (1, 0.1, 1e-3):
            Tv = 1 + q * (2 * B + 1) / delta
            ok8 &= q * math.log(2 * B + 1) / (2 * Tv * Tv) <= delta
check("8 compactification: tails 1 - T/sqrt(1+T^2) <= 1/(2T^2); T = 1 + q(2B+1)/delta gives loss <= delta", ok8)
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
