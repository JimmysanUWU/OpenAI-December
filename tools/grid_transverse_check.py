"""Round 123: AC section G7 (transversality of opposite orientations), with AC's own parameters.

1 harmonic measure of the outer circle with dyadic grid spacing 2^-p, k^4/2 <= 2^p <= k^4,
  holes of radius exp(-k^{3/2})/2: bounded by (u(0)-m_h)/(m_o-m_h) for u = mean log|z-zeta|.
2 reflection z -> 1 - conj z fixes the grid; both parameters near the same grid point.
3 Smith enlargement: shear denominators divide 2^p <= k^4, p <= 4r/log2 < ceil(5r/log2), r = log k.
4 exp(Ck - k^{3/2}) -> 0 for every fixed C.
5 tensorization of centers: squared distances add over the two factors.
6 lattice step: (G4) with saturated pure edges forces b meet c = a (out) / b join c = a (in),
  in a distributive set model, and the length argument in the subspace lattice of F_2^4.
7 band restriction: if both edge lengths survive, d(b,c) and the meet-join difference survive.
Controls show each check can fail.
"""
import numpy as np, itertools, math
rng = np.random.default_rng(123)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

# 1 harmonic measure
res = {}
for k in [4, 8, 16]:
    p = math.floor(math.log2(k ** 4)); assert k ** 4 / 2 <= 2 ** p <= k ** 4
    ys = np.arange(-2 ** (p - 1), 2 ** (p - 1) + 1) / 2 ** p
    zeta = 0.5 + 1j * ys; N = len(zeta)
    u = lambda z: float(np.mean(np.log(np.abs(z - zeta))))
    u0 = u(0)
    lr = math.log(0.5) - k ** 1.5
    mh = np.inf
    for idx in list(range(0, N, max(1, N // 40))) + [N - 1, N // 2]:
        others = np.delete(zeta, idx)
        if True:
            z = zeta[idx]  # the hole is tiny, so the other points see its center
            val = (lr + float(np.sum(np.log(np.abs(z - others))))) / N
            mh = min(mh, val)
    for R in [10, 100]:
        mo = min(u(R * np.exp(1j * t)) for t in np.linspace(0, 2 * np.pi, 64, endpoint=False))
        res[(k, R)] = (u0, mh, mo, (u0 - mh) / (mo - mh))
for key, v in res.items():
    print("   k=%d R=%d u(0)=%.3f min_holes=%.3f min_outer=%.3f omega<=%.3f" % (key + v))
check("1a u(0) bounded and the same for every k", max(abs(res[(k, 10)][0] - res[(4, 10)][0]) for k in [8, 16]) < 0.01)
check("1b u bounded below on the holes uniformly in k", min(res[(k, 10)][1] for k in [4, 8, 16]) > -2.0)
check("1c u >= log(R-1) on the outer circle", all(res[(k, R)][2] >= math.log(R - 1) - 1e-9 for (k, R) in res))
check("1d omega bound small for large R, uniformly in k", max(res[(k, 100)][3] for k in [4, 8, 16]) < 0.4
      and all(res[(k, 100)][3] < res[(k, 10)][3] for k in [4, 8, 16]))
# nearest-hole contribution is -O(k^{3/2}/k^4)
check("1e nearest hole costs (log(1/2)-k^{3/2})/N -> 0",
      all(abs((math.log(0.5) - k ** 1.5) / (2 ** math.floor(math.log2(k ** 4)) + 1)) < 2 * k ** 1.5 / k ** 4 * 2 for k in [4, 8, 16, 64]))
# control: holes of radius exp(-k^4) would not be negligible
k = 16; N = 2 ** 16 + 1
check("1f control: holes of radius exp(-k^4) are not negligible", (k ** 4) / N > 0.9)

# 2 reflection
pts = 0.5 + 1j * rng.integers(-128, 129, 500) / 256
check("2a z -> 1 - conj(z) fixes every grid point", np.allclose(1 - np.conj(pts), pts))
eta = 1e-3 * (rng.normal(size=500) + 1j * rng.normal(size=500))
z = pts + eta
check("2b z and 1 - conj(z) are within |z - grid point| of it", np.all(np.abs(1 - np.conj(z) - pts) <= np.abs(z - pts) + 1e-15))
check("2c control: off the line Re z = 1/2 the reflection moves points",
      np.min(np.abs(1 - np.conj(pts + 0.1) - (pts + 0.1))) > 0.19)

# 3 Smith enlargement
good = True
for k in [4, 8, 16, 1e3, 1e6]:
    r = math.log(k); p = math.floor(math.log2(k ** 4))
    good &= p <= 4 * r / math.log(2) + 1e-9 < math.ceil(5 * r / math.log(2))
from fractions import Fraction as Fr
y = Fr(37, 256); zz = (Fr(1, 2), y)
den = max(x.denominator for x in zz)
check("3a shear by 1/2 + iy and its inverse have denominators dividing 2^p", den == 256 and all(256 % x.denominator == 0 for x in (Fr(-1, 2), -y)))
check("3b p <= 4r/log 2 < ceil(5r/log 2) with r = log k", good)
check("3c control: denominators k^6 would exceed the 5r/log 2 margin", math.log2(1e6 ** 6) > math.ceil(5 * math.log(1e6) / math.log(2)))

# 4 error exp(Ck - k^{3/2})
check("4 exp(Ck - k^{3/2}) -> 0 for C = 1, 5, 20",
      all(C * k - k ** 1.5 < -50 for C in [1, 5, 20] for k in [10 ** 4]))

# 5 tensorization
L1, L2 = rng.uniform(0.2, 1, 5), rng.uniform(0.2, 1, 5)
a, b, c = rng.normal(size=(3, 5))
d2 = lambda x, y, L: float(np.sum(L * (x - y) ** 2))
lhs = d2(np.r_[b, a], np.r_[a, c], np.r_[L1, L1])
check("5 squared distance of product centers = d(a,b)^2 + d(a,c)^2", abs(lhs - d2(a, b, L1) - d2(a, c, L1)) < 1e-12)

# 6a distributive set model, pure saturated edges: d(x,y)^2 = T^2 L(X sym Y)
n = 8; W = rng.uniform(0.2, 1, n); T = 0.6
def Lw(S): return float(sum(W[i] for i in S))
cnt = 0; okout = True; okin = True; ctrl = 0
for _ in range(3000):
    A = set(np.flatnonzero(rng.random(n) < 0.3))
    B = A | set(np.flatnonzero(rng.random(n) < 0.4)); C = A | set(np.flatnonzero(rng.random(n) < 0.4))
    g4 = T * T * (Lw(B - A) + Lw(C - A)) <= T * T * Lw(B ^ C) + 1e-12
    okout &= g4 == (B & C == A)
    ctrl += (not g4)
    Bi = set(np.flatnonzero(rng.random(n) < 0.5)) & A; Ci = set(np.flatnonzero(rng.random(n) < 0.5)) & A
    g4i = T * T * (Lw(A - Bi) + Lw(A - Ci)) <= T * T * Lw(Bi ^ Ci) + 1e-12
    okin &= g4i == (Bi | Ci == A)
check("6a outgoing: (G4) holds iff b meet c = a", okout)
check("6b incoming: (G4) holds iff b join c = a", okin)
check("6c control: (G4) fails in many random configurations", ctrl > 500)
# 6d length argument in the (modular, not distributive) subspace lattice of F_2^4
vecs = list(itertools.product([0, 1], repeat=4))
def span(gens):
    S = {(0, 0, 0, 0)}
    for g in gens:
        S |= {tuple((x + y) % 2 for x, y in zip(s, g)) for s in S}
    return frozenset(S)
subs = set()
for r_ in range(0, 5):
    for gens in itertools.combinations(vecs[1:], r_):
        subs.add(span(gens))
subs = list(subs); dim = {s: int(round(math.log2(len(s)))) for s in subs}
okl = True
for _ in range(4000):
    a_, b_, c_ = [subs[i] for i in rng.integers(0, len(subs), 3)]
    if not (a_ <= b_ and a_ <= c_): continue
    m = b_ & c_
    okl &= (dim[m] <= dim[a_]) == (m == a_)
    okl &= dim[span(list(b_ | c_))] + dim[m] == dim[b_] + dim[c_]
check("6d subspace lattice: l(b meet c) <= l(a) and a <= b meet c force equality; modular law", okl)

# 7 restriction to a band Q (coordinate subset)
okr = True; ctr = False
for _ in range(2000):
    A = set(np.flatnonzero(rng.random(n) < 0.3))
    B = A | set(np.flatnonzero(rng.random(n) < 0.4)); C = A | set(np.flatnonzero(rng.random(n) < 0.4))
    Q = set(np.flatnonzero(rng.random(n) < 0.7))
    keep = Lw((B - A) & Q) == Lw(B - A) and Lw((C - A) & Q) == Lw(C - A)
    if keep:
        okr &= abs(Lw((B ^ C) & Q) - Lw(B ^ C)) < 1e-12
        okr &= abs((Lw((B | C) & Q) - Lw(B & C & Q)) - (Lw(B | C) - Lw(B & C))) < 1e-12
    elif Lw((B ^ C) & Q) < Lw(B ^ C) - 1e-9:
        ctr = True
check("7a edges preserved by restriction keep d(b,c) and the meet-join difference", okr)
check("7b control: a shortened edge can shrink the meet-join difference", ctr)
print("ALL PASS" if ok else "SOME FAIL")
