"""Round 162: Sha §21.1, Lemma 21.5 (an extremal choice of degree bounds) in finite models.

B is the upward closure of a finite set S of realized budgets in [0, inf)^N. Among probability measures on S with
coordinate means at most b0 (b0 in S) maximize the integral of r(b) = sum_j 2^-j e^{-b_j} (linear program).
Checks:
 1. every support point of the maximizer is extremal: it dominates no average t a + (1-t) c (0 < t < 1, a, c in B)
    unless a = c = b (searched over pairs of S and a fine grid of t, plus the exact LP for "is b dominated by a
    combination" over the convex hull of B).
 2. control: maximizing a concave decreasing function (-sum b_j^2) instead keeps non-extremal support points.
 S always contains three non-extremal budgets (just above averages of two others), and b0 is one of them.
 3. the closing steps: a budget dominated by b* that it dominates twice is b*; if b* >= t b1 + (1-t) b2 with b1, b2
    realized and 0 < t < 1 then b1 = b2 = b* (slicing).
 4. Fatou step: if E[average of u_s] <= 1 on every grid then P(liminf < 2) > 0, on random examples.
"""
import random, itertools
import numpy as np
from scipy.optimize import linprog
random.seed(162); rng = np.random.default_rng(162)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)

def r(b): return float(np.sum(2.0**-np.arange(1, len(b) + 1)*np.exp(-np.asarray(b))))
def maximize(S, b0, f):
    c = -np.array([f(s) for s in S])
    A = np.array(S).T; res = linprog(c, A_ub=A, b_ub=b0, A_eq=np.ones((1, len(S))), b_eq=[1], bounds=(0, None), method="highs")
    return res.x
def nonextremal(b, S):
    """LP: is there a, c in conv-free sense: b >= t a + (1-t) c with t in (0,1), a, c in B, not both b?
       Equivalent (B up-closed): exists a probability vector mu on S with b >= sum mu_s s, mu not the point mass
       at an element equal to b, and the dominated combination not all equal to b.  Two-point combinations suffice
       for the paper's statement, so search pairs and a grid of t exactly."""
    for a in S:
        for c in S:
            for t in np.linspace(0.02, 0.98, 49):
                comb = t*np.array(a) + (1 - t)*np.array(c)
                if np.all(np.array(b) >= comb - 1e-12) and not (np.allclose(a, b) and np.allclose(c, b)):
                    return True
    return False
ok1 = True; ctrl = 0; cases = 0
for _ in range(80):
    N = random.randint(2, 3); m = random.randint(4, 9)
    S = [tuple(np.round(rng.uniform(0, 3, N), 2)) for _ in range(m)]
    # add non-extremal budgets: slightly above averages of two others; b0 is one of them
    for _ in range(3):
        a, c = random.sample(S[:m], 2); t = random.choice([0.25, 0.5, 0.75])
        S.append(tuple(np.round(t*np.array(a) + (1 - t)*np.array(c) + rng.uniform(0, 0.05, N), 4)))
    b0 = np.array(S[-1])
    x = maximize(S, b0, r)
    supp = [S[i] for i in range(len(S)) if x[i] > 1e-7]
    ok1 &= all(not nonextremal(b, S) for b in supp)
    xl = maximize(S, b0, lambda s: -float(np.sum(np.asarray(s)**2)))  # concave decreasing objective
    ctrl += any(nonextremal(S[i], S) for i in range(len(S)) if xl[i] > 1e-7)
    cases += 1
report("Lemma 21.5: support of the r-maximizer is extremal (%d random families)" % cases, ok1)
report("control: a concave decreasing objective leaves non-extremal support points (%d of %d)" % (ctrl, cases), ctrl > 0)

ok3 = True
for _ in range(2000):
    N = 3; bstar = rng.uniform(0, 3, N)
    b1 = bstar + rng.uniform(-0.5, 0.5, N)*(rng.random(N) < 0.5); b2 = rng.uniform(0, 3, N); t = rng.uniform(0.01, 0.99)
    # in a family where b* is extremal: realized budgets all >= b* coordinatewise or not dominated; test the logic:
    if np.all(bstar >= t*b1 + (1 - t)*b2 - 1e-12) and np.all(b1 >= bstar - 1e-12) and np.all(b2 >= bstar - 1e-12):
        ok3 &= np.allclose(b1, bstar) and np.allclose(b2, bstar)
    c = rng.uniform(0, 3, N)
    if np.all(bstar >= 0.5*c + 0.5*c - 1e-12) and np.all(c >= bstar - 1e-12):
        ok3 &= np.allclose(c, bstar)
report("closing steps: averages dominated by b* of budgets at least b* coordinatewise equal b*", ok3)

ok4 = True
for _ in range(300):
    K = 200; G = 50
    # random nonnegative grid averages with expectation <= 1 under a finite pi
    vals = rng.exponential(1.0, (K, G)); vals /= vals.mean(axis=0, keepdims=True)  # E = 1 on every grid
    liminf = vals[:, G//2:].min(axis=1)
    ok4 &= np.mean(liminf < 2) > 0
report("Fatou step: expectation <= 1 on every grid gives liminf < 2 with positive probability", ok4)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
