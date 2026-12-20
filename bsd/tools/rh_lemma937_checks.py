"""Round 54: RH Lemma 9.37 (excess vanishing at distant bands), the two quantitative steps.
 (i)  The weights rho_p = L_p/p = (log p)/p over primes with Y - L_p in a fixed window [a, b] have sum close to b - a,
      uniformly in Y (Mertens / PNT with partial summation). Checked with a sieve to e^16.
 (ii) Closing inequality r'(w + eps/2 - e^l (w + Ch)) <= o(h) + O(e^-Y): choosing l with e^l w <= w + eps/8 and then
      h with e^l C h <= eps/8 makes the coefficient >= eps/4, so r' <= 4(o(h) + O(e^-Y))/eps.
"""
import math, numpy as np
ok = True
N = int(math.exp(16.2))
sieve = np.ones(N + 1, dtype=bool); sieve[:2] = False
for i in range(2, int(N ** 0.5) + 1):
    if sieve[i]: sieve[i * i::i] = False
P = np.nonzero(sieve)[0].astype(float)
L = np.log(P); W = L / P
for (a, b) in ((0.0, 1.0), (0.5, 2.5)):
    vals = []
    for Y in np.arange(6.0, 16.0 + 1e-9, 1.0):
        m = (Y - L >= a) & (Y - L <= b)
        vals.append(W[m].sum())
    dev = max(abs(v - (b - a)) for v in vals)
    ok &= max(vals) <= (b - a) + 0.5          # the lemma needs only a uniform bound; the deviation shrinks with Y
    ok &= abs(vals[-1] - (b - a)) < 0.05
    print(f"window [a,b]=[{a},{b}]: sum of log p/p over Y=6..16 in [{min(vals):.3f}, {max(vals):.3f}] (b-a = {b-a}), max deviation {dev:.3f}")
for w, eps, C in ((1.0, 0.2, 5.0), (3.0, 0.05, 20.0)):
    l = math.log1p(eps / (8 * w)); h = eps / (8 * C * math.exp(l))
    coef = w + eps / 2 - math.exp(l) * (w + C * h)
    ok &= coef >= eps / 4 - 1e-12
    print(f"w={w}, eps={eps}: l={l:.4g}, h={h:.3g} give coefficient {coef:.4g} >= eps/4 = {eps/4}")
print("PASS" if ok else "FAIL")
