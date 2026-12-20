#!/usr/bin/env python3
"""Round 101: Sha paper §4 (the packing theorem, Thm 4.4 = BSD Thm 14.26), first part: Example 4.3 (sharpness),
Example 4.12 (the scalar center), Lemma 4.13 (the minimizing center, (4.2), (4.3)) tested in a NON-classical
lattice: lines in the real plane, where three or more flags have no common law.
A flag on the plane is (line or None, high score, low score): high score on the line, low score off it.
Pair law of two flags: same line -> (hi,hi), (lo,lo) each 1/2; distinct lines -> (hi,lo), (lo,hi) each 1/2
(the lines meet in zero and span the plane); a constant flag pairs with the other's marginal."""
import math, random, sys
import numpy as np
random.seed(101)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c
def pair(F, G):
    (lf, fh, fl), (lg, gh, gl) = F, G
    if lf is None and lg is None: return [(fh, gh, 1.0)]
    if lf is None: return [(fh, gh, .5), (fh, gl, .5)]
    if lg is None: return [(fh, gh, .5), (fl, gh, .5)]
    if lf == lg: return [(fh, gh, .5), (fl, gl, .5)]
    return [(fh, gl, .5), (fl, gh, .5)]
def dist(F, G): return math.sqrt(sum(w*(a - b)**2 for a, b, w in pair(F, G)))
def action(b, X, Y): return b*sum(w*math.exp((y - x)/b) for x, y, w in pair(X, Y))

# Example 4.3: R = (1-x)D0, F_i = x D_i with D_i = 2*1_{L_i} - 1
for N in (2, 5, 50):
    for H in (0.0, .3*math.log(N), math.log(N)):
        x = H/math.log(N)
        R = (0, 1 - x, -(1 - x)); Fs = [(i + 1, x, -x) for i in range(N)]
        okd = all(abs(dist(R, F) - 1) < 1e-12 for F in Fs) and all(abs(dist(Fs[i], Fs[j]) - 2*x) < 1e-12
                                                                  for i in range(N) for j in range(i))
        check(okd, f"Example 4.3 N={N}, H={H:.2f}: endpoints at distance 1 from the root and 2H/log N = {2*x:.3f} "
              "from each other")
# Example 4.12: scalar center z = theta x0 + r theta log E e^{x_i/theta}, and (4.2), (4.3)
def scalar_m(x0, xs, th):
    r = 1 - th
    z = th*x0 + r*th*math.log(sum(math.exp(x/th) for x in xs)/len(xs))
    val = r*math.exp((z - x0)/r) + th*sum(math.exp((x - z)/th) for x in xs)/len(xs)
    return z, val
good = True
for trial in range(200):
    x0 = random.uniform(-1, 1); xs = [random.uniform(-2, 2) for _ in range(random.randrange(2, 6))]
    th = random.uniform(.1, .9); r = 1 - th
    z, val = scalar_m(x0, xs, th)
    zs = np.linspace(z - 1, z + 1, 2001)
    f = r*np.exp((zs - x0)/r) + th*np.mean([np.exp((x - zs)/th) for x in xs], axis=0)
    good &= f.min() >= val - 1e-9
    v0 = math.exp((z - x0)/r); v1 = sum(math.exp((x - z)/th) for x in xs)/len(xs)
    good &= abs(v0 - val) < 1e-9 and abs(v1 - val) < 1e-9
    # (4.3): -m'(theta) = E_i W_i log W_i - W0 log W0
    m = math.log(val); W0 = v0/val; Wi = [math.exp((x - z)/th)/val for x in xs]
    rhs = sum(w*math.log(w) for w in Wi)/len(Wi) - W0*math.log(W0)
    h = 1e-6
    mder = (math.log(scalar_m(x0, xs, th + h)[1]) - math.log(scalar_m(x0, xs, th - h)[1]))/(2*h)
    good &= abs(-mder - rhs) < 1e-5
check(good, "Example 4.12 and (4.2)-(4.3) for scalar inputs: z minimizes, incoming weight = average outgoing weight "
      "= e^m, and -m'(theta) = E_i W_i log W_i - W0 log W0 (200 random cases)")

# Lemma 4.13 on the plane: levelwise largest minimizers of D_z over the generated sublattice {0, input lines, V}
def restricted_score(X, L):
    lx, xh, xl = X
    if lx is None: return xh
    return xh if lx == L else xl
def marg(X):
    lx, xh, xl = X
    return [(xh, 1.0)] if lx is None else [(xh, .5), (xl, .5)]
def Dz(z, U, X0, Xs, th):
    r = 1 - th; a0 = -1/r; ai = 1/th
    if U == 0: return 0.0
    if U == 'V':
        inc = sum(w*math.exp(a0*(x - z)) for x, w in marg(X0))
        out = sum(sum(w*math.exp(ai*(x - z)) for x, w in marg(X)) for X in Xs)/len(Xs)
        return inc - out
    inc = .5*math.exp(a0*(restricted_score(X0, U) - z))
    out = sum(.5*math.exp(ai*(restricted_score(X, U) - z)) for X in Xs)/len(Xs)
    return inc - out
def center(X0, Xs, th, lines):
    cands = [0, 'V'] + lines
    rank = {0: 0, 'V': 2}
    def best(z):
        vals = [(Dz(z, U, X0, Xs, th), -rank.get(U, 1), U) for U in cands]
        mv = min(v for v, _, _ in vals)
        mins = [(rr, U) for v, rr, U in vals if v <= mv + 1e-12]
        return min(mins)[1]          # largest rank among minimizers
    # scan z to find the thresholds where the largest minimizer changes
    zs = np.linspace(-8, 8, 16001)
    seq = [best(z) for z in zs]
    # Z: score of V-level = sup{z : U_z = V}, line level: sup{z : U_z = line}
    zV = max(z for z, U in zip(zs, seq) if U == 'V')
    line_levels = [(z, U) for z, U in zip(zs, seq) if U not in (0, 'V')]
    if line_levels:
        zL = max(z for z, U in line_levels); L = line_levels[0][1]
        assert all(U == L for _, U in line_levels), "cuts not nested"
        return (L, zL, zV)
    return (None, zV, zV)
def value(Z, X0, Xs, th):
    r = 1 - th
    return action(r, X0, Z) + sum(action(th, Z, X) for X in Xs)/len(Xs)
good42 = True; goodmin = True; ncases = 0
for trial in range(25):
    lines = [1, 2, 3]
    def rflag():
        L = random.choice(lines); a, b = sorted([random.uniform(-1.5, 1.5), random.uniform(-1.5, 1.5)], reverse=True)
        return (L, a, b)
    X0 = rflag(); Xs = [rflag() for _ in range(random.randrange(2, 4))]
    th = random.uniform(.2, .8); r = 1 - th
    Z = center(X0, Xs, th, lines)
    val = value(Z, X0, Xs, th)
    # brute force over all two-step flags on input lines (and constants), fine grid then local refinement
    bestv = float('inf')
    for L in [None] + lines + [4]:       # 4 = a line outside the generated sublattice
        grid = np.linspace(-4, 4, 81)
        for zh in grid:
            for zl in grid:
                if zl > zh: continue
                v = value((L, zh, zl), X0, Xs, th)
                if v < bestv: bestv, bz = v, (L, zh, zl)
    # local refinement around the brute-force optimum
    step = .1
    while step > 1e-6:
        improved = False
        L, zh, zl = bz
        for dzh, dzl in ((step, 0), (-step, 0), (0, step), (0, -step), (step, step), (-step, -step)):
            cand = (L, zh + dzh, zl + dzl)
            if cand[2] <= cand[1]:
                v = value(cand, X0, Xs, th)
                if v < bestv - 1e-15: bestv, bz, improved = v, cand, True
        if not improved: step /= 2
    goodmin &= val <= bestv + 2e-3
    # (4.2): incoming weight = average outgoing weight = e^m
    v0 = sum(w*math.exp((z - x)/r) for x, z, w in pair(X0, Z))
    v1 = sum(sum(w*math.exp((x - z)/th) for z, x, w in pair(Z, X)) for X in Xs)/len(Xs)
    good42 &= abs(v0 - v1) < 5e-3*max(v0, v1)
    ncases += 1
check(goodmin, f"Lemma 4.13 on the plane: the levelwise largest minimizers of D_z (cuts from the generated sublattice) "
      f"give a center at least as good as brute force over all flags on input lines and on an outside line ({ncases} cases, grid 1e-3)")
check(good42, "(4.2) in this non-classical lattice: incoming weight = average outgoing weight at the center")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
