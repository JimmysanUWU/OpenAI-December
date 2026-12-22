#!/usr/bin/env python3
"""Round 235: RH paper §§3.4.3-3.4.4 (arrays of polynomial coefficients; the measure for linear signals).

 1. U = sqrt(2E) G projects to the Laplace law (characteristic function 1/(1+u^2), density e^{-|r|}/2): sampled
    and by quadrature of the mixture.
 2. nu_t = (2/t) sum_n Law((t/n)U) has projected density (1/t^2) sum_n n e^{-n|r|/t} = 1/(2t sinh(|r|/(2t)))^2 <= 1/r^2,
    which tends to Lambda's projected density 1/r^2 (Lambda = 2 int Law(U/s) ds).
 3. One row and one tap: int A_+ dnu_t = |x| log 1/(1 - e^{-a/(t|x|)}) (quadrature in several dimensions), and the
    wire count: max_d [log C(N+d-1, d) + d log z]/N -> log 1/(1-z) as N grows (geometric sums, Markov step).
 4. The universal increment's substitution: the coefficient of Z^n in f(Z+z) is sum_j C(n+j, j) z^j [Z^{n+j}] f.
 5. Basis formula ingredients on random matroids of linear forms over Q:
    (a) greedy attains the maximum basis weight (brute force) and the ranks at every threshold simultaneously;
    (b) insertion of a form at weight A raises the maximum basis weight by (A - g)_+, g = max over spanning old
        sublists of their minimum weight;
    (c) extrusion: adding every form again at weight + A raises the maximum basis weight by rank * A_+ ;
    (d) min(u, v) + (u - v)_+ = u.
    Control: replacing g by the maximum single weight breaks (b).
"""
import math, sys, itertools
import numpy as np
import sympy as sp
import mpmath as mp

rng = np.random.default_rng(235)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

# 1. Laplace projection
E = rng.exponential(size=2_000_000); G = rng.normal(size=2_000_000)
Uproj = np.sqrt(2 * E) * G
hist, edges = np.histogram(Uproj, bins=200, range=(-6, 6), density=True)
mids = (edges[1:] + edges[:-1]) / 2
dev = np.max(np.abs(hist * (np.sum((np.abs(Uproj) <= 6)) / len(Uproj)) - np.exp(-np.abs(mids)) / 2))
cf = [abs(np.mean(np.cos(u * Uproj)) - 1 / (1 + u * u)) for u in (0.3, 1.0, 2.5)]
mix = max(abs(mp.quad(lambda e: mp.exp(-e) * mp.exp(-r * r / (4 * e)) / mp.sqrt(4 * mp.pi * e), [0, mp.inf]) - mp.e ** (-abs(r)) / 2) for r in (0.1, 1.0, 3.0))
check("1 projection of sqrt(2E)G is Laplace: density e^{-|r|}/2, c.f. 1/(1+u^2)", dev < 0.01 and max(cf) < 0.003 and mix < 1e-12,
      f"hist dev {dev:.4f}, cf dev {max(cf):.4f}, mixture quad {float(mix):.1e}")

# 2. projected density of nu_t
ok2 = True
for t in (1.0, 5.0, 50.0):
    for r in (0.01, 0.3, 2.0, 10.0):
        ser = sum(n * math.exp(-n * r / t) for n in range(1, 200000)) / t ** 2
        closed = 1 / (2 * t * math.sinh(r / (2 * t))) ** 2
        ok2 &= abs(ser - closed) < 1e-9 * closed and closed <= 1 / r ** 2
ok2b = all(abs(1 / (2 * t * math.sinh(1.0 / (2 * t))) ** 2 - 1) < 1 / (10 * t * t) for t in (10.0, 100.0, 1000.0))
check("2 (1/t^2) sum n e^{-n|r|/t} = 1/(2t sinh(|r|/2t))^2 <= 1/r^2", ok2)
check("2 ... -> 1/r^2, the projected density of Lambda = 2 int Law(U/s) ds", ok2b and abs(mp.quad(lambda s: 2 * (s / 2) * mp.e ** (-s * 1.7), [0, mp.inf]) - 1 / 1.7 ** 2) < 1e-12)

# 3. one row and one tap
def hinge_integral(xvec, a, t):
    """int (<x,q> - a)_+ dnu_t: only the projection on x matters; density of <x,q> is that of |x| * Laplace-mixture"""
    nx = math.sqrt(sum(c * c for c in xvec))
    dens = lambda r: sum(n * mp.e ** (-n * r / t) for n in range(1, 400)) / t ** 2
    return nx * mp.quad(lambda r: (r - a / nx) * dens(r), [a / nx, a / nx + 5 * t, mp.inf])
ok3 = True
for xvec in ((1.0,), (0.6, -0.8), (2.0, 1.0, -0.5)):
    for a in (0.5, 2.0):
        for t in (1.0, 3.0):
            nx = math.sqrt(sum(c * c for c in xvec))
            F = nx * math.log(1 / (1 - math.exp(-a / (t * nx))))
            ok3 &= abs(hinge_integral(xvec, a, t) - F) < 1e-6 * F
check("3 int A_+ dnu_t = |x| log 1/(1 - e^{-a/(t|x|)})", ok3)
ok3b = True; conv = []
for z in (0.2, 0.6, 0.9):
    for N in (10, 100, 1000, 10000):
        best = max(math.lgamma(N + d) - math.lgamma(d + 1) - math.lgamma(N) + d * math.log(z) for d in range(0, 40 * N + 50))
        val = best / N
        if N == 10000:
            conv.append(f"z={z}: {val:.5f} vs {-math.log(1-z):.5f}")
            ok3b &= abs(val + math.log(1 - z)) < 2e-3
        ok3b &= val <= -math.log(1 - z) + 1e-12
check("3 max_d [log C(N+d-1,d) + d log z]/N <= log 1/(1-z) and -> it", ok3b, "; ".join(conv))

# 4. substitution identity
Zs, zs = sp.symbols('Z z')
ok4 = True
for _ in range(20):
    deg = int(rng.integers(1, 8))
    coeffs = [sp.Rational(int(rng.integers(-9, 10)), int(rng.integers(1, 5))) for _ in range(deg + 1)]
    f = sum(c * Zs ** i for i, c in enumerate(coeffs))
    g = sp.expand(f.subs(Zs, Zs + zs))
    for n in range(deg + 1):
        lhs = g.coeff(Zs, n)
        rhs = sum(sp.binomial(n + j, j) * zs ** j * coeffs[n + j] for j in range(deg - n + 1))
        ok4 &= sp.expand(lhs - rhs) == 0
check("4 [Z^n] f(Z+z) = sum_j C(n+j, j) z^j [Z^{n+j}] f", ok4)

# 5. matroid facts
def rank(vecs):
    return 0 if len(vecs) == 0 else sp.Matrix(vecs).rank()
def max_basis_weight_brute(vecs, w):
    r = rank(vecs); best = -1e18
    for S in itertools.combinations(range(len(vecs)), r):
        if rank([vecs[i] for i in S]) == r: best = max(best, sum(w[i] for i in S))
    return best
def greedy(vecs, w):
    order = sorted(range(len(vecs)), key=lambda i: -w[i]); chosen = []
    for i in order:
        if rank([vecs[j] for j in chosen + [i]]) > len(chosen): chosen.append(i)
    return chosen
def g_value(vecs, w, f):
    """max over sublists spanning f of the minimum weight; -inf if none"""
    best = -math.inf
    for thr in sorted(set(w), reverse=True):
        sub = [vecs[i] for i in range(len(vecs)) if w[i] >= thr]
        if sub and rank(sub + [f]) == rank(sub):
            best = max(best, thr); break
    return best
ok5a = ok5b = ok5c = True; ctrl_fail = 0; tested = 0
for _ in range(150):
    dim = int(rng.integers(2, 4)); n = int(rng.integers(dim, 6))
    vecs = [list(rng.integers(-2, 3, size=dim)) for _ in range(n)]
    if rank(vecs) == 0: continue
    w = list(rng.uniform(-3, 3, size=n))
    ch = greedy(vecs, w)
    ok5a &= abs(sum(w[i] for i in ch) - max_basis_weight_brute(vecs, w)) < 1e-9
    # ranks at every threshold
    for thr in w:
        ok5a &= sum(1 for i in ch if w[i] >= thr) == rank([vecs[i] for i in range(n) if w[i] >= thr])
    # insertion
    f = list(rng.integers(-2, 3, size=dim))
    if all(c == 0 for c in f): continue
    A = float(rng.uniform(-3, 4))
    old = max_basis_weight_brute(vecs, w); new = max_basis_weight_brute(vecs + [f], w + [A])
    g = g_value(vecs, w, f)
    pred = A - g if g > -math.inf else A  # f not in span: rank grows, increment = A (whole weight)
    if g > -math.inf:
        ok5b &= abs((new - old) - max(A - g, 0)) < 1e-9
        bad = max(A - max(w), 0)
        tested += 1
        if abs((new - old) - bad) > 1e-9: ctrl_fail += 1
    else:
        ok5b &= abs((new - old) - A) < 1e-9
    # extrusion
    Ash = float(rng.uniform(-2, 2))
    ext = max_basis_weight_brute(vecs + vecs, w + [x + Ash for x in w])
    ok5c &= abs(ext - (old + rank(vecs) * max(Ash, 0))) < 1e-9
check("5a greedy = brute-force maximum basis weight, and attains the rank at every threshold", ok5a)
check("5b insertion at A raises the maximum basis weight by (A - g)_+", ok5b)
check("5b control: using the largest old weight in place of g breaks it", ctrl_fail > 0, f"{ctrl_fail}/{tested} differ")
check("5c extrusion by A raises the maximum basis weight by rank * A_+", ok5c)
uv = rng.uniform(-5, 5, size=(10000, 2))
check("5d min(u,v) + (u-v)_+ = u", np.allclose(np.minimum(uv[:, 0], uv[:, 1]) + np.maximum(uv[:, 0] - uv[:, 1], 0), uv[:, 0]))

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
