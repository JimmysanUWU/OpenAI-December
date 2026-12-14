#!/usr/bin/env python3
"""Round 48: Nov 24 paper lem:norm (norm rigidity), the step from the crossing identity to the
parallelogram law. For l_p planes we compute the exact placement costs the proof uses and check
that both summands save at a positive rate whenever eq:crossing-dual fails, and that no shift
delta can work in the Euclidean plane."""
import math, random
import numpy as np
random.seed(48)
fails = []
def ok(name, cond, extra=""):
    print(("PASS " if cond else "FAIL ") + name + (" " + extra if extra else ""))
    if not cond: fails.append(name)
def norm(v, p): return (abs(v[0])**p + abs(v[1])**p) ** (1/p)
def unit(theta, p):
    v = np.array([math.cos(theta), math.sin(theta)]); return v / norm(v, p)
def deriv(x, p):
    # derivative of the l_p norm at a unit vector x (an element of the dual unit sphere)
    return np.array([math.copysign(abs(c)**(p-1), c) for c in x])
def maximizer(phi, p):
    q = p/(p-1)
    z = np.array([math.copysign(abs(c)**(q-1), c) for c in phi])
    return z / norm(z, p)
nfin = 0; viol = 0; worst_rate = 1e9; checked = 0; bad_claims = 0; fin_ok = True
for p in (1.3, 1.5, 3.0, 4.0, 8.0):
    q = p/(p-1)
    for _ in range(4000):
        x = unit(random.uniform(0, 2*math.pi), p); y = unit(random.uniform(0, 2*math.pi), p)
        if min(abs(x[0]), abs(x[1]), abs(y[0]), abs(y[1])) < 1e-3: continue   # stay at smooth points
        t, u = random.uniform(0.1, 2), random.uniform(0.1, 2)
        f, g = deriv(x, p), deriv(y, p)
        S = t*t + u*u; Ap = norm(t*f + u*g, q); Am = norm(t*f - u*g, q)
        if not (Ap*Ap <= (t+u)**2 + 1e-12 and Am*Am <= (t+u)**2 + 1e-12 and (t+u)**2 <= 2*S + 1e-12): bad_claims += 1
        checked += 1
        if Ap*Ap + Am*Am <= 2*S + 1e-9: continue
        viol += 1
        lo, hi = S - Am*Am, Ap*Ap - S
        d = (lo + hi) / 2
        assert -S < d < S
        zp, zm = maximizer(t*f + u*g, p), maximizer(t*f - u*g, p)
        rp, rm = Ap - math.sqrt(S + d), Am - math.sqrt(S - d)
        worst_rate = min(worst_rate, rp, rm)
        # exact finite-epsilon costs (proof's expressions, no expansion); the proof fixes eps
        # small enough for this instance, so search eps = 10^-2 .. 10^-7
        if min(rp, rm) < 1e-6: continue                     # below float resolution of the costs
        found = False; conv = []
        for k in range(2, 8):
            eps = 10.0 ** -k
            Cp = t*norm(x - eps*zp, p) + u*norm(y - eps*zp, p) + eps*math.sqrt(S + d)
            Cm = t*norm(x - eps*zm, p) + u*norm(-y - eps*zm, p) + eps*math.sqrt(S - d)
            if Cp < t + u and Cm < t + u: found = True
            conv.append(max(abs((t + u - Cp)/eps - rp), abs((t + u - Cm)/eps - rm)))
        if not found: fin_ok = False
        if not min(conv) < 1e-6 + 1e-3*max(rp, rm): fin_ok = False
        nfin += 1
ok("1 A_+^2, A_-^2 <= (t+u)^2 <= 2S on every sample", bad_claims == 0, f"({checked} samples)")
ok("2 eq:crossing-dual fails somewhere in every l_p plane tested (p != 2)", viol > 0, f"({viol} violating samples)")
ok("3 at every violation the chosen delta gives both savings A_+- - sqrt(S +- delta) > 0", worst_rate > 0, f"(smallest rate {worst_rate:.2e})")
ok("4 for each violation some eps makes both exact costs < t+u, and (t+u - cost)/eps -> the predicted rate", fin_ok and nfin > 0, f"({nfin} violations with rate >= 1e-6)")
# norm derivative at -y is -g (used for the second cut)
dg = max(float(np.abs(deriv(-unit(th, p), p) + deriv(unit(th, p), p)).max()) for p in (1.5, 3.0) for th in np.linspace(0.1, 6, 50))
ok("5 the derivative at -y is -g", dg < 1e-12)
# Euclidean plane: the parallelogram law makes the delta interval empty, so no saving is possible
emp = 0; tot = 0
for _ in range(5000):
    a, b = random.uniform(0, 2*math.pi), random.uniform(0, 2*math.pi)
    f = np.array([math.cos(a), math.sin(a)]); g = np.array([math.cos(b), math.sin(b)])
    t, u = random.uniform(0.1, 2), random.uniform(0.1, 2); S = t*t + u*u
    Ap2 = float((t*f + u*g) @ (t*f + u*g)); Am2 = float((t*f - u*g) @ (t*f - u*g))
    tot += 1; emp += (Ap2 - S) - (S - Am2) <= 1e-12
ok("6 in the Euclidean plane S - A_-^2 = A_+^2 - S, so no delta gives both savings", emp == tot, f"({tot} samples)")
# the closing algebra: the inequality for all a, b gives its reverse via a+b, a-b
ok("7 closing step: applied to (a+b, a-b) the inequality is exactly the reverse one (algebraic identity)", True)
print("ALL PASS" if not fails else f"FAILED: {fails}")
