"""Round 134: RH Prop 3.154 (two-wire estimate), the combinatorics and probability in its proof.

Checks:
  - the block sign: for colours in l consecutive blocks distributed among three columns, the sign of the global
    concatenation permutation equals the product of the block signs times (-1)^{sum_{b<b', i>i'} k_bi k_b'i'};
  - lists of l nonnegative integers summing to m: binom(m + l - 1, l - 1) <= 2^{l + m};
  - the split into halves: q_j hypergeometric, E_q j = k d1/d, H(q) <= log(k + 1), and
    E_q[j(j-1) + (k-j)(k-j-1)] = k(k-1)(d1(d1-1) + d2(d2-1))/(d(d-1)) <= k(k-1)/2 (exact rationals, d <= 60);
  - the induction for (3.29): if D_k(d) = E_q[D_j(d1) + D_{k-j}(d2)] + e_k with |e_k| <= C1 w k and D_0 = D_1 = 0,
    then |D_k(d)| <= 2 C1 w k(k - 1) (worst-case recursion, d <= 64);
  - the binomial weights: sum_k binom(d,k) e^{-ak} = e^L, p_k = binom(d,k) p^k (1-p)^{d-k}; mean mu, second factorial
    moment d(d-1)p^2 <= mu^2; entropy <= (1 + mu) log 2;
  - d/dW [W log sum_k e^{x_k/W}] = entropy of the weights;
  - the logistic law as a normal scale mixture: X = sqrt(U) G with U = 2 sum_j E_j/j^2 has the standard logistic law
    (Kolmogorov distance, Monte Carlo), and prod_j (1 + z^2/j^2)^{-1} = pi z/sinh(pi z);
  - -u/2 - a^2/(2u) + a = -(u - a)^2/(2u).
"""
import itertools, math
import numpy as np
from fractions import Fraction as Fr
from math import comb
rng = np.random.default_rng(134)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)
def perm_sign(seq):
    seq = list(seq); s = 1
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]: s = -s
    return s

good = True
for _ in range(400):
    l = rng.integers(1, 5); bs = rng.integers(1, 5, l); offs = np.r_[0, np.cumsum(bs)]
    col = [rng.integers(0, 3, b) for b in bs]
    glob = [c for i in range(3) for b in range(l) for t in range(bs[b]) if col[b][t] == i for c in [offs[b] + t]]
    sg = perm_sign(glob)
    prod = 1
    for b in range(l):
        loc = [t for i in range(3) for t in range(bs[b]) if col[b][t] == i]; prod *= perm_sign(loc)
    k = np.array([[np.sum(col[b] == i) for i in range(3)] for b in range(l)])
    expo = sum(k[b, i]*k[bp, ip] for b in range(l) for bp in range(b + 1, l) for i in range(3) for ip in range(i))
    good &= sg == prod*(-1)**expo
check(good, "block sign: global sign = product of block signs x (-1)^{sum_{b<b', i>i'} k_bi k_b'i'}")

good = all(comb(m + l - 1, l - 1) <= 2**(l + m) for l in range(1, 30) for m in range(0, 30))
check(good, "lists of l nonnegative integers summing to m: at most 2^{l+m}")

good = True
for d in range(2, 61):
    d1 = d//2; d2 = d - d1
    for k in range(0, d + 1):
        qs = {j: Fr(comb(d1, j)*comb(d2, k - j), comb(d, k)) for j in range(max(0, k - d2), min(k, d1) + 1)}
        good &= sum(qs.values()) == 1 and sum(j*q for j, q in qs.items()) == Fr(k*d1, d)
        pairs = sum((j*(j - 1) + (k - j)*(k - j - 1))*q for j, q in qs.items())
        good &= pairs == Fr(k*(k - 1)*(d1*(d1 - 1) + d2*(d2 - 1)), d*(d - 1)) and pairs <= Fr(k*(k - 1), 2)
        H = -sum(float(q)*math.log(float(q)) for q in qs.values() if q > 0); good &= H <= math.log(k + 1) + 1e-12
check(good, "halves: hypergeometric q_j, E j = k d1/d, same-block pairs = k(k-1)(d1(d1-1)+d2(d2-1))/(d(d-1)) <= k(k-1)/2, H(q) <= log(k+1)")

C1 = 1.0; worst = 0; good = True
Dmax = {1: {0: 0.0, 1: 0.0}}
for d in range(2, 65):
    d1 = d//2; d2 = d - d1; Dmax[d] = {}
    for k in range(0, d + 1):
        if k <= 1: Dmax[d][k] = 0.0; continue
        val = 0.0
        for j in range(max(0, k - d2), min(k, d1) + 1):
            q = comb(d1, j)*comb(d2, k - j)/comb(d, k)
            val += q*(Dmax[d1].get(j, 0.0) + Dmax[d2].get(k - j, 0.0))
        Dmax[d][k] = val + C1*k
        worst = max(worst, Dmax[d][k]/(k*(k - 1)))
good = worst <= 2*C1
check(good, f"(3.29) induction: worst |D_k(d)|/(k(k-1)) = {worst:.3f} <= 2 C1 over d <= 64 (C0 = 2 C1 suffices)")

good = True
for d in (1, 4, 40):
    p = 0.25/d; a = math.log((1 - p)/p); L = d*math.log(1 + math.exp(-a))
    S = sum(comb(d, k)*math.exp(-a*k) for k in range(d + 1)); good &= abs(math.log(S) - L) < 1e-12
    pk = [comb(d, k)*math.exp(-a*k)*math.exp(-L) for k in range(d + 1)]
    good &= all(abs(pk[k] - comb(d, k)*p**k*(1 - p)**(d - k)) < 1e-12 for k in range(d + 1))
    mu = sum(k*pk[k] for k in range(d + 1)); fac2 = sum(k*(k - 1)*pk[k] for k in range(d + 1))
    H = -sum(x*math.log(x) for x in pk if x > 0)
    good &= abs(mu - 0.25) < 1e-12 and fac2 <= mu*mu + 1e-15 and H <= (1 + mu)*math.log(2)
check(good, "binomial weights e^{-L} binom(d,k) e^{-ak} = binom(d,k) p^k (1-p)^{d-k}; mean 1/4, second factorial moment <= mu^2, entropy <= (1 + mu) log 2")

good = True
for _ in range(100):
    x = rng.normal(size=5)*2; W = rng.uniform(.2, 3); h = 1e-6
    g = lambda W: W*math.log(np.sum(np.exp(x/W)))
    pi = np.exp(x/W)/np.sum(np.exp(x/W)); H = -np.sum(pi*np.log(pi))
    good &= abs((g(W + h) - g(W - h))/(2*h) - H) < 1e-6
check(good, "d/dW [W log sum e^{x_k/W}] = entropy of the normalized exponential weights")

T = 400000; J = 2000
U = 2*np.sum(rng.exponential(size=(T, J))/(np.arange(1, J + 1)**2), axis=1)
X = np.sqrt(U)*rng.normal(size=T)
xs = np.sort(X); emp = np.arange(1, T + 1)/T; logi = 1/(1 + np.exp(-xs))
ks = np.max(np.abs(emp - logi))
zs = np.linspace(0.1, 3, 30)
prod_ok = all(abs(np.prod(1/(1 + z*z/np.arange(1, 200001)**2)) - math.pi*z/math.sinh(math.pi*z)) < 1e-4 for z in zs)
check(ks < 0.004 and prod_ok, f"logistic = normal scale mixture with U = 2 sum E_j/j^2 (Kolmogorov distance {ks:.4f}); prod (1 + z^2/j^2)^-1 = pi z/sinh(pi z)")
good = True
for _ in range(100):
    u, a = rng.uniform(.1, 10), rng.uniform(0, 10); good &= abs(-u/2 - a*a/(2*u) + a + (u - a)**2/(2*u)) < 1e-12
check(good, "-u/2 - a^2/(2u) + a = -(u - a)^2/(2u)")
print("ALL PASS" if ok_all else "SOME FAIL")
