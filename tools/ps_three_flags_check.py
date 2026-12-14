"""Round 153: PS Proposition seeds:flags (flags at two scales, TeX L7922-8232).

Checks, each with a control where one makes sense:
1. Size formula (seeds:size): the three increments eta_s, eta_a - eta_s, 1 - eta_a sum to one;
   repeating a flag in either pair gives the two-flag formula of Estimates Thm 5.2 at a or at s;
   one flag in all three slots gives a value independent of both splits.
2. The C^2 example: frame e1, e1 + eps e2 with eps = exp(-k^s) has inverse norm ~ 1/eps;
   the induced indices on the line C e1 are 0 (s-active, small entry kept) and 1, 1 (entry
   dropped), so the size is 2J + 2 - w with w = 2 eta_s; dropping the entry everywhere gives
   2J + 2 (the control: the difference is exactly w).
3. Maps respecting weights: an entry from marker m to marker m' <= m is scaled by
   L^(d_m - d_m') ~ k^(m'-m) <= O(1) in moving coordinates, so the shear stays tempered;
   control: an entry with m' > m grows like a positive power of k.
4. Chains: for block upper triangular frames, every diagonal block and its inverse are bounded by
   the norms of the frame and its inverse (the successive-quotient assertion); control: a
   frame that is not block triangular can have small diagonal blocks with huge inverses.
5. Isogenies of subpower index k^o(1) have normalized log order log(index)/log k -> 0.
6. Genericity: a monotone function of b has at most countably many jumps; in a model with jumps
   at a dense countable set, a random exponent avoids them (exclusion has measure zero).
"""
import math, random
import numpy as np
random.seed(153); rng = np.random.default_rng(153)
results = []
def report(name, ok, detail=""):
    results.append(ok); print(("PASS" if ok else "FAIL"), name, detail)

def size(J, ms, es, ea, h1, h2, h3):
    return 2*sum(J - m for m in ms) + 2*(es*h1 + (ea - es)*h2 + (1 - ea)*h3)
# 1
ok = True
for _ in range(5000):
    es = rng.uniform(0.01, 1); ea = rng.uniform(es, 1)
    J = rng.uniform(10, 100); ms = list(rng.integers(-3, 4, 3))
    h1, h2, h3 = rng.integers(-6, 7, 3)
    if abs(es + (ea - es) + (1 - ea) - 1) > 1e-12: ok = False
    two_a = 2*sum(J - m for m in ms) + 2*(ea*h1 + (1 - ea)*h3)
    two_s = 2*sum(J - m for m in ms) + 2*(es*h1 + (1 - es)*h2)
    if abs(size(J, ms, es, ea, h1, h1, h3) - two_a) > 1e-9: ok = False
    if abs(size(J, ms, es, ea, h1, h2, h2) - two_s) > 1e-9: ok = False
    s1 = size(J, ms, es, ea, h1, h1, h1); s2 = size(J, ms, rng.uniform(0, 1), rng.uniform(0, 1), h1, h1, h1)
    if abs(s1 - s2) > 1e-9: ok = False
report("1 increments add to one; repeated flags give the two-flag formulas; one flag is split-free", ok)

# 2 the C^2 example
ok = True
for k in (10.0, 30.0, 100.0):
    s = 0.5; eps = math.exp(-k**s)
    Fr = np.array([[1.0, 1.0], [0.0, eps]])
    inv = np.linalg.norm(np.linalg.inv(Fr), 2)
    if not (0.5/eps <= inv <= 3/eps): ok = False
es = 0.3; ea = 0.7; J = 50.0
line = size(J, [0], es, ea, 0, 1, 1)
dropped = size(J, [0], es, ea, 1, 1, 1)
if not (abs(line - (2*J + 2 - 2*es)) < 1e-12 and abs(dropped - line - 2*es) < 1e-12): ok = False
report("2 C^2 example: inverse frame ~ exp(k^s); line size 2J+2-w; dropping the entry adds exactly w", ok)

# 3 shears in moving coordinates
ok = True; ctrl = 0
L = 2
for _ in range(2000):
    k = rng.uniform(1e3, 1e8)
    m, mp = random.randint(-3, 3), random.randint(-3, 3)
    d = lambda mm: round(-mm*math.log(k)/math.log(L))     # L^d ~ k^-m
    scale = L**(d(m) - d(mp))                             # entry of D^{-1} f D from column m to row m'
    if mp <= m:
        if scale > 4.0: ok = False
    else:
        if scale > k**0.9: ctrl += 1
report("3 weight-respecting entries stay O(1) in moving coordinates", ok)
report("3b control: an entry raising the marker grows like a power of k", ctrl > 300, "%d cases" % ctrl)

# 4 block triangular frames
ok = True; ctrl = 0
for _ in range(500):
    n1, n2 = random.randint(1, 3), random.randint(1, 3)
    M = rng.normal(size=(n1 + n2, n1 + n2)); M[n1:, :n1] = 0
    M[:n1, :n1] += 3*np.eye(n1); M[n1:, n1:] += 3*np.eye(n2)
    Mi = np.linalg.inv(M)
    nM, nMi = np.linalg.norm(M, 2), np.linalg.norm(Mi, 2)
    for blk in (slice(0, n1), slice(n1, n1 + n2)):
        D = M[blk, blk]
        if np.linalg.norm(D, 2) > nM + 1e-9 or np.linalg.norm(np.linalg.inv(D), 2) > nMi + 1e-9: ok = False
    # control: a rotation is well conditioned, but its diagonal block can be nearly singular
    th = math.pi/2 - rng.uniform(1e-6, 1e-4)
    R = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
    if abs(1/R[0, 0]) > 1e3*np.linalg.norm(np.linalg.inv(R), 2): ctrl += 1
report("4 diagonal blocks of block-triangular frames keep the frame bounds", ok)
report("4b control: a non-triangular frame's diagonal block can blow up", ctrl == 500)

# 5 isogenies
ok = True
for k in (1e3, 1e6, 1e12, 1e24):
    idx = math.exp(math.sqrt(math.log(k)))        # subpower: k^o(1)
    ok = ok and abs(math.log(idx)/math.log(k) - 1/math.sqrt(math.log(k))) < 1e-12
vals = [1/math.sqrt(math.log(k)) for k in (1e3, 1e6, 1e12, 1e24, 1e96)]
ok = ok and all(x > y for x, y in zip(vals, vals[1:])) and vals[-1] < 0.07
report("5 subpower isogenies have normalized log order tending to zero", ok, "%.3f at k = 1e96" % vals[-1])

# 6 genericity
jumps = sorted({random.randint(1, 10**6)/10**6 for _ in range(10**5)})
jset = set(jumps)
hits = sum(1 for _ in range(10**5) if random.random() in jset)
f = lambda b: sum(1 for j in jumps[:2000] if j <= b)
mono = all(f(x) <= f(y) for x, y in zip(np.linspace(0, 1, 200)[:-1], np.linspace(0, 1, 200)[1:]))
report("6 monotone length functions: countably many jumps, a random exponent avoids them", hits == 0 and mono)

print("ALL PASS" if all(results) else "SOME FAIL", "(%d checks)" % len(results))
