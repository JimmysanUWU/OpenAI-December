"""Round 113: BSD Lemma 5.3 (mass of the common quotients), Section 5.1.1.

Checks:
  - the lens integral int_{PI} s^-1 d log s = (e^r - 1)/(P b) for I = (u, b), r = log(b/u);
  - the ratio of lens length to bridge length, (1 + t/(Pw)) (1 - w/t)^-1 (e^r - 1)/r = 1 + O(eps) with
    eps = r/R' + w/t + t/(Nw) + N^{-2/5}/r, at P ~ N;
  - the prime sum sum_{s/b < q < s/u} log q = (s/u)(1 - e^-r) + O(N^{3/5}) = (sr/u)(1 + O(eps)) with actual primes
    (sieve to 2e7), and the identity (1 - e^-r) = r(1 + O(r));
  - the cancellation: weighting a frequency s by 1/s and summing the primes whose dilated interval contains s gives
    a constant r/u, so horizontal length becomes ordinary length (numerical integration over a band);
  - the input [36, Lemma 3.20]: sum_{Np <= x} log Np = x + O(x^0.6). For Q this is theta(x) = x + O(x^0.6), which is
    not known unconditionally; RH Lemma 3.20 takes it from ERH (Dec 12 family, [ERH, Thm 1.1]). Checked here on
    real primes: |theta(x) - x| / x^0.6 stays small to 2e7 (no proof, a consistency check).
"""
import math, random
import numpy as np
random.seed(113)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

# lens integral
good = True
for _ in range(200):
    u = random.uniform(1, 100); r = random.uniform(.001, .54); b = u*math.exp(r); P = random.uniform(1, 1e6)
    xs = np.linspace(math.log(P*u), math.log(P*b), 20001)
    val = np.trapezoid(np.exp(-xs), xs)              # int s^-1 d log s = int e^{-x} dx
    good &= abs(val - (math.exp(r) - 1)/(P*b)) < 1e-6*val
check(good, "lens: int_{PI} s^-1 d log s = (e^r - 1)/(P b)")
# ratio
good = True; worst = 0
for _ in range(2000):
    N = 10**random.uniform(4, 12); r = random.uniform(1e-4, .05); Rp = random.uniform(.1, .54)
    w = random.uniform(1e-6, 1e-3); t = w*10**random.uniform(1, 4); P = N*math.exp(random.uniform(-.54, .54))
    eps = r/Rp + w/t + t/(N*w) + N**-0.4/r
    ratio = (1 + t/(P*w))/(1 - w/t)*(math.exp(r) - 1)/r
    worst = max(worst, abs(ratio - 1)/eps)
    good &= abs(ratio - 1) <= 3*eps
check(good, f"lens/bridge ratio (1 + t/(Pw))(1 - w/t)^-1 (e^r - 1)/r = 1 + O(eps), worst |ratio - 1|/eps = {worst:.2f} (2000 random parameter sets)")

# primes
X = 20_000_000
sieve = np.ones(X + 1, dtype=bool); sieve[:2] = False
for i in range(2, int(X**.5) + 1):
    if sieve[i]: sieve[i*i::i] = False
pr = np.nonzero(sieve)[0]
logs = np.log(pr)
cum = np.concatenate([[0.0], np.cumsum(logs)])
def theta(x): return cum[np.searchsorted(pr, x, side='right')]
xs = [10**k for k in range(3, 8)] + [2*10**7]
ratios = [abs(theta(x) - x)/x**0.6 for x in xs]
print("   |theta(x) - x|/x^0.6 at x = " + ", ".join(f"{x:.0e}: {q:.3f}" for x, q in zip(xs, ratios)))
check(max(ratios) < 1, "theta(x) = x + O(x^0.6) holds with constant < 1 on real primes up to 2e7 (consistent with RH Lemma 3.20, which takes it from ERH)")
good = True; worst = 0
for _ in range(300):
    N = 10**random.uniform(4, 6.5); r = random.uniform(.01, .3); u = 1.0; s = N*u*math.exp(random.uniform(r, .5))
    b = u*math.exp(r)
    S = theta(s/u) - theta(s/b)
    main = (s/u)*(1 - math.exp(-r))
    worst = max(worst, abs(S - main)/N**0.6)
    good &= abs(S - main) <= 2*(s/u)**0.6 + 2*(s/b)**0.6
    good &= abs(main/(s*r/u) - 1) <= r
check(good, f"sum over s/b < q < s/u of log q = (s/u)(1 - e^-r) + O(N^0.6) on real primes (worst error/N^0.6 = {worst:.3f}), and (1 - e^-r) = r(1 + O(r))")

# cancellation of 1/s: for each s in a band, weight 1/s times the prime sum ~ (1/s)(s r/u) = r/u, constant
good = True
for _ in range(20):
    u = 1.0; r = random.uniform(.02, .2); b = math.exp(r)
    N = 10**random.uniform(5, 6.5)
    ss = np.exp(np.linspace(math.log(N) + r, math.log(N) + r + .5, 400))
    vals = np.array([(theta(s/u) - theta(s/b))/s for s in ss])
    good &= np.all(np.abs(vals/(r/u) - 1) < 3*(r + N**-0.4/r))
check(good, "the prime sum cancels the weight 1/s: (1/s) sum log q = (r/u)(1 + O(r + N^{-2/5}/r)) uniformly across the band")
print("ALL PASS" if ok_all else "SOME FAIL")
