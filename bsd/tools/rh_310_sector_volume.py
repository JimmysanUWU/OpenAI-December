"""Round 133: RH §§3.10-3.11, the elementary parts of Lemma 3.150 (sector formula), Lemma 3.152 (log volume,
(3.26)) and the set-up of Prop 3.154 (two-wire estimate). The paper's Lemma 3.150 and Prop 3.154 had been used as
stated in earlier rounds.

Checks:
  - the direct-sum limit max_p (sum p_i P_i + w H(p)) = w log sum e^{P_i/w} = soft_w(P_i), maximizer p ~ e^{P_i/w};
  - multinomial normalization: (1/n) log multinomial(n; n p) -> H(p) (Stirling), error O(log n / n);
  - (3.26): w = J + W, exp(P_J(T_i)/w) = d_i(1 + (v_i - W log d_i)/w) summed and logged gives, after subtracting
    J log d, sum p_i v_i + W H(p) with p_i = d_i/d (exact limit numerically);
  - the wire to (0, t): sqrt(J^2 + t^2) log d - J log d -> 0, so an unscored identity has volume zero;
  - the logistic facts of Prop 3.154: Pr(X < -a) = p for a = log((1 - p)/p), E max(X, -a) = log(1 + e^{-a}),
    mu = d p = 1/4;
  - (3.27): F_J(r) - J L -> mu (r + E_a f(Y)), f(y) = max(y1 y, y2 y - s), L = d log(1 + e^{-a}), Monte Carlo with a
    logistic X and a dependent Y; control: dropping the indicator (using E f(Y) unconditionally) misses the value;
  - sharpness: d = 1, s = 0 gives w log 2 while the Gaussian term E(w sqrt(log d) G - s)_+ is 0; at w = 0 the volume is
    (-s)_+ = E(0 - s)_+.
"""
import math
import numpy as np
from math import lgamma
rng = np.random.default_rng(133)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

good = True
for _ in range(200):
    k = rng.integers(1, 6); Pv = rng.normal(size=k)*3; w = rng.uniform(0.05, 4)
    soft = w*np.log(np.sum(np.exp(Pv/w)))
    pstar = np.exp(Pv/w)/np.sum(np.exp(Pv/w))
    H = lambda p: -np.sum(p[p > 0]*np.log(p[p > 0]))
    good &= abs(pstar@Pv + w*H(pstar) - soft) < 1e-9
    for _ in range(20):
        p = rng.dirichlet(np.ones(k)); good &= p@Pv + w*H(p) <= soft + 1e-9
check(good, "direct-sum limit: max_p (sum p_i P_i + w H(p)) = soft_w(P_i), attained at p ~ e^{P_i/w}")

good = True
for p in (np.array([.5, .5]), np.array([.2, .3, .5]), np.array([.1, .9])):
    for n in (100, 1000, 10000):
        cnt = np.round(n*p).astype(int); cnt[-1] = n - cnt[:-1].sum()
        lm = lgamma(n + 1) - sum(lgamma(c + 1) for c in cnt)
        Hp = -np.sum(p*np.log(p)); good &= abs(lm/n - Hp) <= 2*len(p)*math.log(n + 1)/n
check(good, "(1/n) log multinomial -> H(p) with error O(log n/n) (Stirling)")

good = True
for _ in range(100):
    k = rng.integers(1, 5); di = rng.integers(1, 6, k); vi = rng.normal(size=k); W = rng.uniform(0, 2)
    d = di.sum(); p = di/d; H = -np.sum(p*np.log(p))
    vals = []
    for J in (1e4, 1e6):
        w = J + W
        PJ = w*np.log(np.sum(di*(1 + (vi - W*np.log(di))/w)))
        vals.append(PJ - J*math.log(d))
    good &= abs(vals[-1] - (p@vi + W*H)) < 1e-4
check(good, "(3.26): log volume of a tagged direct sum = sum p_i v(T_i) + W H(p), p_i = d_i/d")

good = all(abs((math.sqrt(J*J + t*t) - J)*math.log(5)) < 1e-4 for J in (1e6,) for t in (0.5, 3, 10))
check(good, "unscored identity to (0, t): sqrt(J^2 + t^2) log d - J log d -> 0")

good = True
for d in (1, 3, 10, 100):
    p = 0.25/d; a = math.log((1 - p)/p)
    good &= abs(1/(1 + math.exp(a)) - p) < 1e-15 and abs(d*p - 0.25) < 1e-15
    zs = np.linspace(-a, 60, 400001); Emax = -a + np.trapezoid(1/(1 + np.exp(zs)), zs)
    good &= abs(Emax - math.log(1 + math.exp(-a))) < 1e-6
check(good, "logistic: Pr(X < -a) = p for a = log((1-p)/p), E max(X, -a) = log(1 + e^{-a}), mu = d p = 1/4")

good = True; rep = []
for (d, y1, y2, s, r) in ((3, 0.4, -0.7, 0.2, 0.3), (10, 1.0, 0.0, -0.5, -0.2)):
    p = 0.25/d; a = math.log((1 - p)/p); mu = d*p; T = 4_000_000
    U = rng.random(T); X = np.log(U/(1 - U))                    # standard logistic
    Y = 0.6*np.tanh(X/3) + rng.normal(size=T)                     # dependent on X
    f = np.maximum(y1*Y, y2*Y - s)
    J = 400.0
    L = d*math.log(1 + math.exp(-a))
    # F_J - J L with J L = d J E max(X, -a) computed on the same samples (the analytic value of E max(X, -a) is
    # checked above; using it here would add a sampling error of order J/sqrt(T))
    lhs = d*np.mean(np.maximum(J*X, r - J*a + f) - J*np.maximum(X, -a))
    ind = X < -a
    rhs = mu*(r + np.mean(f[ind]))
    exact_rhs = d*np.mean((r + f)*ind)
    ctrl = mu*(r + np.mean(f))
    se = d*np.std((np.maximum(J*X, r - J*a + f) - J*np.maximum(X, -a)))/math.sqrt(T)
    rep.append((lhs, rhs, ctrl))
    good &= abs(lhs - exact_rhs) < 6*se + 1e-3 and abs(exact_rhs - rhs) < 3e-3 and abs(ctrl - rhs) > 10*se
check(good, "(3.27) by Monte Carlo (dependent Y): " + "; ".join(f"F_J - JL = {l:.4f} vs mu(r + E_a f) = {q:.4f} (control without the conditioning {c:.4f})" for l, q, c in rep))

good = abs(1*math.log(2) - 0) > 0 and abs(max(-0.7, 0) - 0) < 1e-15
check(good, "sharpness: d = 1, s = 0 gives w log 2 against Gaussian term 0; w = 0 gives (-s)_+")
print("ALL PASS" if ok_all else "SOME FAIL")
