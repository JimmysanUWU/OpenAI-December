#!/usr/bin/env python3
"""Round 31: proves-too-much test of ATG Lemma modular:lem:flux (boundary flux).

For an MDS-code tensor (support = codewords of an [n, kappa] MDS code over
F_p, entries 0/1), any kappa legs determine the rest, so I_g may be the top
kappa legs in direction g, and the flux is
    F_B = log p * Int sum_{top kappa} x_j.g dsigma(g),
with sigma normalized so that Int max_{v in P} v.g dsigma = Delta(P)
(in the plane: pi x uniform; Delta = half perimeter of the hull).
The lemma (with the exact B) says the value of B is at least F_B - o(N).
On the other hand B is a restriction of prod_{i in S} GHZ({i} u Rest) for
every information set S, whose value is log p * sum_i Delta({i} u Rest).
So flux <= min_S sum_i Delta({i} u Rest) must hold, or the trunk is
inconsistent.

Checks
 1. Normalization: sigma gives Delta(segment) = length, Delta(square) = 2.
 2. Flux is translation invariant (sum over I_g of r_j is constant in g).
 3. kappa = 1 (GHZ): flux = Delta(all), equal to the upper bound.
 4. kappa = n-1 (parity check): flux = Delta(all) (top n-1 = sum - min).
 5. All kappa, random planar and collinear placements, n = 3..6:
    flux <= best hypergraph upper bound (never exceeded).
 6. Square, kappa = 2: flux = 2 sqrt 2 (value p^sqrt2 at the spectral point
    2^(H/W)); every quantum functional gives p; best hypergraph bound 2+sqrt2.
"""
import numpy as np, itertools, math
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

th = np.linspace(0, 2*np.pi, 40000, endpoint=False)
G = np.stack([np.cos(th), np.sin(th)], 1)
def Delta(P): return np.pi*np.mean(np.max(np.asarray(P, float) @ G.T, axis=0))
def flux(P, kap):
    proj = np.sort(np.asarray(P, float) @ G.T, axis=0)[::-1]
    return np.pi*np.mean(np.sum(proj[:kap], axis=0))
def best_ub(P, kap):
    n = len(P)
    return min(sum(Delta(P[[i] + [j for j in range(n) if j not in S]]) for i in S)
               for S in map(list, itertools.combinations(range(n), kap)))

tol = 1e-6
sq = np.array([[0,0],[1,0],[1,1],[0,1]], float)
check("1  normalization: segment -> length, unit square -> 2",
      abs(Delta([[0,0],[3,4]]) - 5) < tol and abs(Delta(sq) - 2) < tol)
rng = np.random.default_rng(31)
g2 = g3 = g4 = g5 = True; cases = 0; eq = 0
for trial in range(300):
    n = int(rng.integers(3, 7))
    P = rng.normal(size=(n, 2))
    if trial % 4 == 0: P = np.outer(rng.uniform(0, 1, n), [1, 0.3])
    shift = rng.normal(size=2)
    for kap in range(1, n):
        F = flux(P, kap)
        if abs(F - flux(P + shift, kap)) > tol: g2 = False
        ub = best_ub(P, kap); cases += 1
        if F > ub + tol: g5 = False
        if abs(F - ub) < tol: eq += 1
        if kap == 1 and not (abs(F - Delta(P)) < tol and abs(ub - F) < tol): g3 = False
        if kap == n-1 and abs(F - Delta(P)) > tol: g4 = False
check("2  flux is translation invariant", g2)
check("3  kappa = 1: flux = Delta(all) = upper bound", g3)
check("4  kappa = n-1: flux = Delta(all)", g4)
check(f"5  flux never exceeds the best hypergraph upper bound ({cases} cases, {eq} with equality)", g5)
F = flux(sq, 2); ub = best_ub(sq, 2)
check(f"6  square kappa=2: flux {F:.6f} = 2 sqrt2, hypergraph bound {ub:.6f} = 2 + sqrt2",
      abs(F - 2*math.sqrt(2)) < 1e-5 and abs(ub - (2 + math.sqrt(2))) < 1e-5)
print("ALL PASS" if ok else "SOME FAIL")
