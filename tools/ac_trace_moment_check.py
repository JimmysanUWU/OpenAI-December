#!/usr/bin/env python3
"""Round 44: checks for the lift-and-trace step of the product inequality
(AC sec:A6, L1302-1500, 'Approximation at the distinguished embeddings',
'Control at the remaining embeddings', 'The trace and the two errors').
Self-written; reads nothing from the release.

 1. Second moment with independent centred lifts: for a fixed input T and
    independent matrices with independent centred entries (Rademacher, by
    exact enumeration; Gaussian, by Monte Carlo), every cross term vanishes
    and E|out|^2 = sum_i |T_i|^2 prod sigma^2.  Control: reusing one random
    matrix at two points creates nonzero cross terms, so the independence
    per chunk and per map that the paper takes is needed.
 2. The union bound: rms <= e^{-10J^2 n} e^{C' theta n} e^{(s+1) delta n}
    with C' theta + (s+1) delta < J^2, at most e^{2 tau n} terms (L^2
    triangle inequality), Chebyshev at e^{-3J^2 n}, and e^{J^2 n/100}
    entries times finitely many embeddings: failure probability -> 0 for
    any tau < 2.7 J^2 (checked on a grid; the paper's tau is a small rate).
 3. Distinguished embeddings: keeping chunk-difference patterns of total
    length <= theta n, the discarded tail is <= 2^{n/d} e^{(-B'+c)theta n}
    and is <= 2^{-2hn} e^{-n} once B' theta > c theta + 2h ln 2 + ln 2/d + 1:
    B' is chosen after theta, as the paper says; 3^{n/d} <= e^{tau n} for
    d >= ln 3/tau.
 4. The unit step on a toy field: in Q(sqrt 2), units (1+sqrt2)^k are large
    at one embedding and tiny at the other, and randomized rounding of a
    target in the basis {1, sqrt2} is unbiased with error bounded by the
    basis size, independent of the target: the constant depends only on L.
"""
import itertools, math, random
import numpy as np

ok_all = True
def check(name, cond, info=""):
    global ok_all
    print(("PASS " if cond else "FAIL ") + name + (" " + info if info else ""))
    ok_all &= bool(cond)

rng = random.Random(44)
nrng = np.random.default_rng(44)

# ---------- 1. second moments ----------
def contract(T, Ms, o):
    # out_o = sum_i T[i1,i2,i3] M1[o1,i1] M2[o2,i2] M3[o3,i3]
    return float(np.einsum("abc,a,b,c->", T, Ms[0][o[0]], Ms[1][o[1]], Ms[2][o[2]]))

ok1 = True
for trial in range(20):
    T = nrng.normal(size=(2, 2, 2))
    o = (rng.randrange(2), rng.randrange(2), rng.randrange(2))
    # exact enumeration over Rademacher entries of the three 2x2 matrices
    tot = 0.0; num = 0
    for bits in itertools.product([-1.0, 1.0], repeat=12):
        b = np.array(bits).reshape(3, 2, 2)
        tot += contract(T, [b[0], b[1], b[2]], o) ** 2; num += 1
    ok1 &= abs(tot / num - float(np.sum(T ** 2))) < 1e-9
check("1a independent Rademacher lifts: E|out|^2 = ||T||^2 (exact)", ok1)
# Gaussian with variance s^2
ok1b = True
for trial in range(5):
    T = nrng.normal(size=(3, 3, 3)); s = [0.5, 1.3, 2.0]
    samples = []
    for _ in range(20000):
        Ms = [s[j] * nrng.normal(size=(1, 3)) for j in range(3)]
        samples.append(contract(T, Ms, (0, 0, 0)) ** 2)
    pred = float(np.sum(T ** 2)) * (0.5 * 1.3 * 2.0) ** 2
    ok1b &= abs(np.mean(samples) / pred - 1) < 0.06
check("1b independent Gaussian lifts: E|out|^2 = ||T||^2 prod sigma^2 (Monte Carlo)", ok1b)
# control: same matrix at two points
gaps = []
for trial in range(10):
    T = nrng.normal(size=(2, 2, 2))
    tot = 0.0; num = 0
    for bits in itertools.product([-1.0, 1.0], repeat=8):
        b = np.array(bits).reshape(2, 2, 2)
        tot += contract(T, [b[0], b[0], b[1]], (0, 0, 0)) ** 2; num += 1
    gaps.append(abs(tot / num - float(np.sum(T ** 2))))
check("1c control: reusing one lift at two points breaks the formula", max(gaps) > 1e-3,
      "max gap %.3f" % max(gaps))

# ---------- 2. union bound ----------
ok2 = True
for J in (1, 2, 4):
    for s in (2, 4, 8):
        Cp = 5.0
        theta = J * J / (4 * Cp); delta = J * J / (4 * (s + 1))
        assert Cp * theta + (s + 1) * delta < J * J
        for tau in (0.01, 0.5 * J * J, 2.6 * J * J):
            # log of: (#terms)^2 * rms^2 / threshold^2 * #entries * #embeddings, per n
            rate = 2 * (2 * tau) + 2 * (-10 * J * J + Cp * theta + (s + 1) * delta) \
                + 6 * J * J + J * J / 100
            ok2 &= rate < 0
check("2 Chebyshev + union bound: failure rate < 0 for tau < 2.7 J^2", ok2)

# ---------- 3. distinguished embeddings ----------
ok3 = True
for theta in (0.01, 0.1, 0.3):
    for h in (1, 3):
        for d in (10, 100):
            c = 3.0
            Bp = (c * theta + 2 * h * math.log(2) + math.log(2) / d + 1) / theta + 0.01
            # per n: log(2^{n/d}) - (Bp - c) theta n  <=  -2h ln2 n - n
            ok3 &= math.log(2) / d - (Bp - c) * theta <= -2 * h * math.log(2) - 1
for tau in (0.01, 0.1):
    d = math.ceil(math.log(3) / tau)
    ok3 &= math.log(3) / d <= tau
check("3 tail <= 2^{-2hn} e^{-n} once B' is chosen after theta; 3^{n/d} <= e^{tau n}", ok3)

# ---------- 4. unit step in Q(sqrt 2) ----------
r2 = math.sqrt(2)
ok4 = True
for k in range(1, 30):
    a, b = 1, 1
    x, y = 1, 0
    for _ in range(k):
        x, y = x * a + 2 * y * b, x * b + y * a   # (x + y r2)(1 + r2)
    e1 = x + y * r2
    # norm is exactly +-1, so the second embedding is +-1/e1 (avoids cancellation)
    ok4 &= abs(x * x - 2 * y * y) == 1
    e2 = 1 / e1
    ok4 &= e2 <= (r2 - 1) ** k * 1.0001 and e1 >= (1 + r2) ** k * 0.9999
# randomized rounding in basis {1, r2}: unbiased, error at each embedding <= 1 + r2
ok4b = True
for _ in range(200):
    tx, ty = rng.uniform(-50, 50), rng.uniform(-50, 50)
    samples = []
    for _ in range(400):
        fx = math.floor(tx); fy = math.floor(ty)
        X = fx + (1 if rng.random() < tx - fx else 0)
        Y = fy + (1 if rng.random() < ty - fy else 0)
        samples.append((X, Y))
        ok4b &= abs((X - tx) + (Y - ty) * r2) <= 1 + r2 and abs((X - tx) - (Y - ty) * r2) <= 1 + r2
    mx = np.mean([p[0] for p in samples]); my = np.mean([p[1] for p in samples])
    ok4b &= abs(mx - tx) < 0.1 and abs(my - ty) < 0.1
check("4a units (1+sqrt2)^k: norm 1, tiny at the second embedding", ok4)
check("4b randomized rounding: unbiased, error <= basis size at every embedding", ok4b)
print("ALL PASS" if ok_all else "SOME CHECK FAILED")
