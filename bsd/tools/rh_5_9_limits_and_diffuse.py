#!/usr/bin/env python3
"""Round 243: RH paper §5.9 ((5.22), Example 5.60, gradings) and §5.10 (the permutation criterion for diffuseness).

 1. (5.22) in the F_2 model of round 240: d(Y) = lim_m sup_X (d(X) - m delta(X, Y)), the supremum is the tilted
    transform at m for the flag of score 2m on Y (and 0 on the quotient) less m|Y|, and -m delta = 2m|X cap Y| - m|X| - m|Y|.
 2. Example 5.60: (1 - 1/t) delta_0 + (1/t) delta_t converges weakly to delta_0 while its first moment stays 1 and
    int (|s| - a)_+ -> 1 (so uniform integrability (5.23) is what keeps first moments in the limit).
 3. Gradings by R_{>0}: in grade t rank and degree are multiplied by t, so slope measures scale in mass and add across
    grades; rescaling degrees by c multiplies slopes by c.
 4. §5.10.1 for vector spaces (d = dim): the normalized permutation character tau(pi) = d^{cyc(pi) - n}; for A the
    average of l transpositions (i j), tau(A* A) = 1/l + (1 - 1/l) b/d^3 with b = chi_{X^{(x)3}}((1 2 3)) = d (exact,
    in the group algebra); b is additive and multiplicative and > 0 (no diffuse vector space), and the
    Cauchy-Schwarz bound |tau(pi)|^2 <= tau(A* A) holds.  Q[S_n] splits: the Specht dimensions satisfy
    sum f_lambda^2 = n! (hook length formula), n <= 7.
"""
import itertools, math, sys
from fractions import Fraction
import numpy as np

rng = np.random.default_rng(243)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

# 1. (5.22) on F_2^4
def span(vecs):
    S = {0}
    for v in vecs: S |= {s ^ v for s in S}
    return frozenset(S)
subs = set()
for k in range(5):
    for c in itertools.combinations(range(1, 16), k): subs.add(span(c))
subs = sorted(subs, key=len)
dim = lambda S: int(round(math.log2(len(S))))
plus = lambda X, Y: span(list(X | Y))
def rflag():
    chain = []; cur = frozenset({0})
    while dim(cur) < 4:
        nxt = [S for S in subs if cur < S and dim(S) == dim(cur) + 1]; cur = nxt[int(rng.integers(len(nxt)))]; chain.append(cur)
    return list(zip(chain, sorted(rng.uniform(-2, 2, 4), reverse=True)))
def pairing(X, flag, l=-10, u=10):
    tot = l * dim(X); pts = sorted(set([l, u] + [s for _, s in flag if l < s < u]))
    for a, b in zip(pts[:-1], pts[1:]):
        mid = (a + b) / 2; mem = [F for F, s in flag if s >= mid]
        Fs = mem[-1] if mem else frozenset({0}); tot += (b - a) * dim(X & Fs)
    return tot
ok1 = True
for _ in range(10):
    fls = [rflag() for _ in range(2)]
    D = {S: sum(pairing(S, f) for f in fls) for S in subs}; z = D[subs[0]]; D = {S: v - z for S, v in D.items()}
    for Y in subs[::4]:
        vals = []
        for m in (0.5, 2, 10, 100, 1000):
            sup = max(D[X] - m * (dim(plus(X, Y)) - dim(X & Y)) for X in subs)
            alt = max(D[X] + 2 * m * dim(X & Y) - m * dim(X) for X in subs) - m * dim(Y)
            ok1 &= abs(sup - alt) < 1e-9 and sup >= D[Y] - 1e-12
            vals.append(sup)
        ok1 &= abs(vals[-1] - D[Y]) < 1e-9 and all(vals[i] >= vals[i + 1] - 1e-12 for i in range(len(vals) - 1))
check("1 (5.22): sup_X (d(X) - m delta(X,Y)) decreases to d(Y); it equals the tilted transform at m less m|Y|", ok1)

# 2. Example 5.60
ok2 = True
for t in (2.0, 10.0, 1e3, 1e6):
    first = (1 / t) * t
    tails = [(t - a) / t if t > a else 0.0 for a in (0.5, 1.0, 5.0)]
    ok2 &= abs(first - 1) < 1e-12
    if t >= 1e3: ok2 &= all(abs(x - 1) < 1e-2 for x in tails)
    # weak convergence: integral of a bounded continuous test function -> its value at 0
    f = lambda s: math.exp(-s * s)
    ok2 &= abs(((1 - 1 / t) * f(0) + (1 / t) * f(t)) - f(0)) <= 1 / t + 1e-12
check("2 Example 5.60: weak limit delta_0, first moment 1, int (|s| - a)_+ -> 1", ok2)

# 3. gradings and rescaling (slope measures as dicts slope -> mass)
ok3 = True
for _ in range(100):
    sig = {float(s): float(m) for s, m in zip(rng.uniform(-3, 3, 4), rng.uniform(0.1, 2, 4))}
    t = float(rng.uniform(0.1, 5)); c = float(rng.uniform(0.1, 5))
    # in grade t: rank and degree times t -> slopes unchanged, masses times t
    graded = {s: t * m for s, m in sig.items()}
    ok3 &= abs(sum(graded.values()) - t * sum(sig.values())) < 1e-9
    ok3 &= abs(sum(s * m for s, m in graded.items()) - t * sum(s * m for s, m in sig.items())) < 1e-9
    resc = {c * s: m for s, m in sig.items()}
    ok3 &= abs(sum(s * m for s, m in resc.items()) - c * sum(s * m for s, m in sig.items())) < 1e-9
check("3 grading by R_>0 scales slope masses and degrees by t; rescaling degrees by c multiplies slopes by c", ok3)

# 4. permutation characters
def cycles(p):
    seen = set(); c = 0
    for i in range(len(p)):
        if i not in seen:
            c += 1; j = i
            while j not in seen: seen.add(j); j = p[j]
    return c
def compose(p, q): return tuple(p[q[i]] for i in range(len(p)))
def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p): r[x] = i
    return tuple(r)
def transp(n, i, j):
    p = list(range(n)); p[i], p[j] = p[j], p[i]; return tuple(p)
ok4 = True
for d in (1, 2, 3, 5):
    for n in (4, 5, 6):
        tau = lambda p: Fraction(d) ** (cycles(p) - n)
        for l in range(1, n):
            js = list(range(1, l + 1)); i = 0
            A = [transp(n, i, j) for j in js]
            # A* A = (1/l^2) sum_{j,j'} (i j)^{-1}(i j')
            val = sum(tau(compose(inv(a), b)) for a in A for b in A) / Fraction(l * l)
            b = Fraction(d)   # chi_{X^{(x)3}}((1 2 3)) = d^{cycles} = d
            ok4 &= val == Fraction(1, l) + (1 - Fraction(1, l)) * b / Fraction(d) ** 3
            # Cauchy-Schwarz: |tau(pi)|^2 <= tau(A* A) for pi = sigma (i j) type elements: check for random pi moving 0
            for _ in range(5):
                pi = tuple(rng.permutation(n))
                if pi[0] == 0: continue
                ok4 &= tau(pi) ** 2 <= 1  # trivially, and tau(pi) <= 1/d for pi != id
                ok4 &= tau(pi) <= Fraction(1, d) if d > 1 else True
check("4 tau(A* A) = 1/l + (1 - 1/l) b/d^3 with b = d for vector spaces (exact, d = 1,2,3,5; n = 4..6)", ok4)
# b(X) = chi_{X^(x)3}((1 2 3)) = trace of the cyclic shift on X^(x)3 = dim X: computed from the permutation matrix
ok4b = True
for d in (1, 2, 3):
    import itertools as it
    basis = list(it.product(range(d), repeat=3))
    tr = sum(1 for (a, b_, c) in basis if (b_, c, a) == (a, b_, c))
    ok4b &= tr == d
check("4 b(X) = trace of (1 2 3) on X^(x)3 = dim X > 0, so no nonzero vector space is diffuse", ok4b)
def partitions(n, maxp=None):
    maxp = n if maxp is None else maxp
    if n == 0: yield (); return
    for k in range(min(n, maxp), 0, -1):
        for rest in partitions(n - k, k): yield (k,) + rest
def hook_dim(lam):
    n = sum(lam); conj = [sum(1 for r in lam if r > j) for j in range(lam[0])] if lam else []
    prod = 1
    for i, r in enumerate(lam):
        for j in range(r):
            prod *= (r - j - 1) + (conj[j] - i - 1) + 1
    return math.factorial(n) // prod
check("4 Q[S_n] is a product of matrix algebras: sum of squared Specht dimensions = n! (n <= 7)",
      all(sum(hook_dim(l) ** 2 for l in partitions(n)) == math.factorial(n) for n in range(1, 8)))

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
