"""Round 131: BSD Lemma 12.15 (slope law of a word) and the identification of the metric in §12.10.

Checks:
  - the cube expansion: for theta quadratic plus linear and signs with sum zero,
    sum eps_l theta(x_l) = sum eps_l theta(x_l - x) + P(x, sum eps_l x_l), P(x, y) = theta(x + y) - theta(x) - theta(y);
  - the lower Khintchine inequality with constant 1/sqrt 3: E|sum eps_l d_l| >= 3^{-1/2} (sum d_l^2)^{1/2}, exactly over
    all signs for random d (n <= 12), via ||Z||_2 <= ||Z||_1^{1/3} ||Z||_4^{2/3} and E Z^4 <= 3 (E Z^2)^2;
  - the chain 2E|S_n| >= E|sum D_l| >= sqrt(n/3) E|X - EX| on simulated laws (Jensen in the independent copy);
  - n = ceil(1/delta) in (12.15): C(1 + n^2 delta^2) <= 5C, so E|X - EX| = O(sqrt(delta));
  - detection: for a non-degenerate X with Y = -X in law (so E S_n = 0), E|S_n| grows like sqrt(n), while the bound
    (12.15) at delta = 0 would cap it, so (12.15) forces concentration;
  - metric identification: 2 int_0^inf (x - u)_+ du = x^2, and equal calls plus E[Z | Y] = Z0 give E(Z - Z0)^2 = 0.
"""
import itertools, math
import numpy as np
rng = np.random.default_rng(131)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

good = True
for _ in range(200):
    d = 3; Q = rng.normal(size=(d, d)); Q = Q + Q.T; b = rng.normal(size=d)
    th = lambda x: x@Q@x + b@x
    P = lambda x, y: th(x + y) - th(x) - th(y)
    m = 2*rng.integers(1, 5); eps = np.array([1]*(m//2) + [-1]*(m//2)); rng.shuffle(eps)
    xs = rng.normal(size=(m, d)); x = xs[0]
    lhs = sum(e*th(v) for e, v in zip(eps, xs)); rhs = sum(e*th(v - x) for e, v in zip(eps, xs)) + P(x, (eps[:, None]*xs).sum(0))
    good &= abs(lhs - rhs) < 1e-9
check(good, "cube expansion sum eps theta(x_l) = sum eps theta(x_l - x) + P(x, sum eps x_l) when sum eps = 0")

good = True; worst = 10
for n in range(1, 13):
    signs = np.array(list(itertools.product((-1, 1), repeat=n)))
    for _ in range(30):
        dd = rng.normal(size=n)*rng.choice([1, 0.01], size=n); Z = signs@dd
        r1 = np.mean(np.abs(Z))/math.sqrt(dd@dd); worst = min(worst, r1)
        good &= r1 >= 1/math.sqrt(3) - 1e-12 and np.mean(Z**4) <= 3*np.mean(Z**2)**2 + 1e-9
        good &= math.sqrt(np.mean(Z**2)) <= np.mean(np.abs(Z))**(1/3)*np.mean(Z**4)**(1/6) + 1e-9
check(good, f"lower Khintchine with 1/sqrt 3 (exact over all signs, n <= 12; worst ratio {worst:.4f} >= 0.5774), fourth moment <= 3 x square of the second, Holder interpolation")

good = True
for law in ("exp", "unif", "bern"):
    for n in (4, 16, 64):
        T = 20000
        if law == "exp": X = rng.exponential(size=(T, n)); X2 = rng.exponential(size=(T, n))
        elif law == "unif": X = rng.uniform(-1, 2, size=(T, n)); X2 = rng.uniform(-1, 2, size=(T, n))
        else: X = rng.choice([0., 3.], size=(T, n), p=[.8, .2]); X2 = rng.choice([0., 3.], size=(T, n), p=[.8, .2])
        Y = -rng.permutation(X.ravel()).reshape(T, n)
        Sn = X.sum(1) + Y.sum(1); Dsum = (X - X2).sum(1)
        mad = np.mean(np.abs(X - X.mean()))
        good &= 2*np.mean(np.abs(Sn)) >= np.mean(np.abs(Dsum))*0.97 and np.mean(np.abs(Dsum)) >= math.sqrt(n/3)*mad*0.97
check(good, "2E|S_n| >= E|sum D_l| >= sqrt(n/3) E|X - EX| on three laws (Monte Carlo, 3% slack)")

good = True
for delta in (0.5, 0.1, 0.01, 1e-4):
    n = math.ceil(1/delta); good &= 1 + n*n*delta*delta <= 5
    C = 1.0; bound = 2*C*5/math.sqrt(n/3); good &= bound <= 10*math.sqrt(3)*C*math.sqrt(delta) + 1e-12
check(good, "n = ceil(1/delta): 1 + n^2 delta^2 <= 5, so E|X - EX| <= 10 C sqrt(3)/sqrt(n) = O(sqrt delta)")

ns = [4, 16, 64, 256]; vals = []
for n in ns:
    X = rng.choice([-1., 1.], size=(20000, n)); Y = rng.choice([-1., 1.], size=(20000, n))
    vals.append(np.mean(np.abs(X.sum(1) + Y.sum(1)))/math.sqrt(n))
check(max(vals)/min(vals) < 1.1, "detection: a spread law gives E|S_n| ~ sqrt(n) (ratios E|S_n|/sqrt n = " + ", ".join(f"{v:.3f}" for v in vals) + "), which (12.15) forbids at small delta")

good = True
for _ in range(100):
    x = rng.uniform(0, 5); us = np.linspace(0, x + 1, 200001)
    good &= abs(2*np.trapezoid(np.maximum(x - us, 0), us) - x*x) < 1e-6
Z0 = rng.uniform(0, 2, size=200000); Z = Z0*rng.choice([0.5, 1.5], size=200000)   # E[Z | Z0] = Z0 but Z != Z0
calls_differ = any(abs(np.mean(np.maximum(Z - u, 0)) - np.mean(np.maximum(Z0 - u, 0))) > 0.01 for u in (0.5, 1.0, 2.0))
good &= calls_differ and np.mean(np.maximum(Z - 1.0, 0)) >= np.mean(np.maximum(Z0 - 1.0, 0))   # Jensen direction
check(good, "2 int (x - u)_+ du = x^2; with E[Z | Z0] = Z0 the calls of Z dominate those of Z0 (Jensen), with equality only if Z = Z0")
print("ALL PASS" if ok_all else "SOME FAIL")
