"""Round 94: AC section B7 (L3140-3436), lem:coldwire, the quantitative steps.
(Round 46 already checked the finite-length error of the scored exterior power.)
numpy + math only.

1. Logistic tail: a = log((1-p)/p) gives Pr(Z < -a) = p and
   E max(Z, -a) = log(1 + e^{-a}).
2. Sector expansion: (h+w) log sum_k C(d,k)^{h/(h+w)} e^{(-hak+v_k)/(h+w)}
   - h d log(1+e^{-a}) -> sum p_k v_k + w H(p_k), error O(1/h).
3. Error budget: H(Binomial(d,p)) <= g(mu); mu - p_1 <= d(d-1)p^2 = sum k(k-1)p_k;
   g(mu)/mu ~ log(1/mu), so with mu = B^{-4} the errors divided by mu are
   O(log B / sqrt B); C(l+zl, l) <= e^{l g(z)}.
4. Block sign: the permutation from column order (i, b, j) to block order
   (b, i, j) has sign (-1)^nu with nu = sum_{b<b', i>i'} k_{bi} k_{b'i'}.
5. Scale mixture: with S = 2 sum E_j/j^2 and f_S(s) = (1/2) e^{-s/2} E[e^{R/2}; R<s]
   (R the j >= 2 part), int f_S(s) Phi(-a/sqrt s) ds = 1/(1+e^a) (the logistic
   tail), f_S(s) <= e^{-s/2}, and under Z_x < -a, S/a -> 1.
6. Gaussian switch: E max(t1 G, t2 G - s) = E((t2 - t1)G - s)+, the tail
   integral of N(0, c(t1-t2)^2).
"""
import numpy as np, math, itertools
rng = np.random.default_rng(94)
fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1
def lse(x): m = np.max(x); return m + np.log(np.exp(x - m).sum())
lgam = np.vectorize(math.lgamma)
def logC(d, k): return lgam(d + 1) - lgam(k + 1) - lgam(d - k + 1)

# 1
ok = True
for p in [0.3, 1e-3, 1e-8]:
    a = math.log((1 - p) / p)
    ok &= abs(1 / (1 + math.exp(a)) - p) < 1e-12 * max(1, 1/p) * p + 1e-15
    x = np.linspace(-a - 60, 60, 2000001); dens = np.exp(-np.abs(x)) / (1 + np.exp(-np.abs(x)))**2
    ok &= abs(np.trapezoid(np.maximum(x, -a) * dens, x) - math.log1p(math.exp(-a))) < 1e-6
check("1 logistic: Pr(Z<-a) = p and E max(Z,-a) = log(1+e^{-a})", ok)

# 2 sector soft max expansion
ok = True; errs = []
for _ in range(30):
    d = int(rng.integers(3, 12)); p = rng.uniform(0.01, 0.2); a = math.log((1 - p) / p)
    w = rng.uniform(0.05, 1); k = np.arange(d + 1)
    v = np.concatenate([[0.0], rng.normal(size=d) * k[1:]])
    q = logC(d, k) - a * k; pk = np.exp(q - lse(q)); H = -(pk * np.log(pk)).sum()
    tgt = (pk * v).sum() + w * H
    e = []
    for h in [1e3, 1e4, 1e5]:
        val = (h + w) * lse((h * logC(d, k) - h * a * k + v) / (h + w)) - h * d * math.log1p(math.exp(-a))
        e.append(abs(val - tgt) * h)
    errs.append(max(e)); ok &= abs(e[-1] - e[-2]) < 0.05 * max(1, e[-1])
check("2 sector soft max = h d log(1+e^-a) + sum p_k v_k + w H(p) + O(1/h) (max h*err %.2f)" % max(errs), ok)

# 3 error budget
g = lambda z: (1 + z) * math.log1p(z) - (z * math.log(z) if z > 0 else 0.0)
ok = True
for _ in range(200):
    d = int(rng.integers(2, 400)); mu = 10 ** rng.uniform(-8, 0.5); p = mu / d
    if p >= 1: continue
    k = np.arange(d + 1); lp = logC(d, k) + k * math.log(p) + (d - k) * math.log1p(-p); pk = np.exp(lp)
    H = -(pk[pk > 0] * lp[pk > 0]).sum()
    ok &= H <= g(mu) + 1e-12
    fm2 = (k * (k - 1) * pk).sum()
    ok &= abs(fm2 - d * (d - 1) * p * p) < 1e-9 * max(1, fm2) and mu - pk[1] <= fm2 + 1e-15
for l in range(1, 30):
    for tot in range(0, 60):
        z = tot / l
        ok &= math.comb(l + tot, l) <= math.exp(l * g(z)) * (1 + 1e-12)
check("3a H(Binomial) <= g(mu); mu - p_1 <= second factorial moment = d(d-1)p^2; C(l+zl,l) <= e^{l g(z)}", ok)
r = [g(B**-4) / B**-4 / math.sqrt(B) for B in [1e2, 1e4, 1e8]]
check("3b errors / mu = O(g(mu)/(mu sqrt B)) = O(log B/sqrt B) -> 0: %s" % np.round(r, 5), r == sorted(r, reverse=True) and r[-1] < 1e-2)

# 4 block sign
def perm_sign(seq):
    seq = list(seq); s = 1
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]: s = -s
    return s
ok = True
for _ in range(300):
    l, ncol = int(rng.integers(1, 4)), int(rng.integers(1, 4))
    K = rng.integers(0, 3, size=(l, ncol))      # k[b][i]
    items_col = [(i, b, j) for i in range(ncol) for b in range(l) for j in range(K[b, i])]
    pos = {it: n for n, it in enumerate(sorted(items_col, key=lambda t: (t[1], t[0], t[2])))}
    sgn = perm_sign([pos[it] for it in items_col])
    nu = sum(K[b, i] * K[b2, i2] for b in range(l) for b2 in range(l) for i in range(ncol) for i2 in range(ncol) if b < b2 and i > i2)
    ok &= sgn == (-1) ** nu
check("4 sign from column order to block order is (-1)^nu (300 degree tables)", ok)

# 5 scale mixture conditioned on Z_x < -a
J = 4000; jj = np.arange(2, J + 1)
R = 2 * (rng.exponential(size=(20000, J - 1)) / jj**2).sum(1) + 2 * (1 / (J + 0.5))   # tail mean correction
s = np.linspace(1e-4, 2000, 400001)
fS = 0.5 * np.exp(-s / 2) * np.array([np.mean(np.exp(R / 2) * (R < x)) if x < 40 else np.mean(np.exp(R / 2)) for x in s[:: 100]]).repeat(100)[: len(s)]
Phi = np.vectorize(lambda z: 0.5 * math.erfc(-z / math.sqrt(2)))
mid = s < 600   # avoid subnormal floats
ok_bound = (fS[mid] <= np.exp(-s[mid] / 2) * 1.02).all()   # E e^{R/2} = prod 1/(1-1/j^2) = 2, Monte Carlo within 1%
ok = True; ratios = []
for a in [5.0, 20.0, 80.0, 300.0]:
    wgt = fS * Phi(-a / np.sqrt(s))
    tailp = np.trapezoid(wgt, s)
    ok &= abs(tailp * (1 + math.exp(a)) - 1) < 0.03
    ratios.append(np.trapezoid(s * wgt, s) / tailp / a)
check("5a mixture reproduces the logistic tail 1/(1+e^a) for a = 5..300", ok)
check("5b f_S(s) <= e^{-s/2}", ok_bound)
check("5c E[S/a | Z_x < -a] -> 1: %s" % np.round(ratios, 3), abs(ratios[-1] - 1) < 0.02 and abs(ratios[-1] - 1) < abs(ratios[0] - 1))

# 6 Gaussian switch
ok = True
G = np.sort(rng.normal(size=400000))
for _ in range(50):
    t1, t2, sh, c = rng.normal(), rng.normal(), rng.normal(), rng.uniform(0.1, 2)
    Gc = math.sqrt(c) * G
    lhs = np.maximum(t1 * Gc, t2 * Gc - sh).mean()
    sd = math.sqrt(c) * abs(t2 - t1)
    exact = sd * math.exp(-sh * sh / (2 * sd * sd)) / math.sqrt(2 * math.pi) - sh * 0.5 * math.erfc(sh / (sd * math.sqrt(2))) if sd > 0 else max(-sh, 0)
    ok &= abs(lhs - exact) < 0.01 + 0.01 * abs(exact)
check("6 E max(t1 G, t2 G - s) = tail integral of N(0, c(t1-t2)^2) at s", ok)
print("ALL PASS" if fails == 0 else "FAILS: %d" % fails)
