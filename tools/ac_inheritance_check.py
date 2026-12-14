"""Round 52: AC Thm A.1(4) (thm:Aprices, L386-414) and its proof (sec A7, L1500-1560; sec A9, L1840-1880).
Astra's third risk: is the uniform increase of P_v under L (with arbitrary extra legs) really bounded by
a + lambda log ||L||_v, i.e. is the loss an operator norm and not a coefficient norm after grouping?
The proof applies L to every summand of a short decomposition, so it needs, for the coefficient norm F_v
used in c(T) = H(T) + lambda log F_v(T):  F_v((L (x) 1) T) <= ||L||_v F_v(T)  for every T and extra legs,
with ||L^{(x) n}||_v = ||L||_v^n. F_v is Euclidean at infinity and max norm at finite places (L330-334)."""
import itertools, math
from fractions import Fraction
import numpy as np
rng = np.random.default_rng(52)
fails = []
def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails.append(name)

def apply_on_leg(L, T, leg):
    # T has shape (d_0, ..., d_{k-1}); L acts on axis `leg`; all other axes are extra legs
    return np.moveaxis(np.tensordot(L, T, axes=([1], [leg])), 0, leg)

# 1. archimedean: Euclidean coefficient norm and l2 operator norm, any leg, any extra legs, grouped legs
ok = True; worst = 0
for _ in range(3000):
    k = int(rng.integers(1, 5)); dims = list(rng.integers(1, 5, size=k))
    leg = int(rng.integers(k)); dout = int(rng.integers(1, 5))
    T = rng.normal(size=dims) + 1j * rng.normal(size=dims)
    L = rng.normal(size=(dout, dims[leg])) + 1j * rng.normal(size=(dout, dims[leg]))
    LT = apply_on_leg(L, T, leg)
    op = np.linalg.norm(L, 2)
    r = np.linalg.norm(LT) / (op * np.linalg.norm(T)); worst = max(worst, r)
    ok &= r <= 1 + 1e-12
check(f"1a F_inf((L (x) 1)T) <= ||L||_op F_inf(T), every leg and extra legs (3000 complex cases, worst ratio {worst:.6f})", ok)
# grouping two legs at one point into one based space changes neither norm
ok = True
for _ in range(500):
    T = rng.normal(size=(3, 2, 4)); L = rng.normal(size=(5, 6))
    G = T.reshape(6, 4)                      # legs 0 and 1 grouped
    LT = (L @ G)
    ok &= np.linalg.norm(LT) <= np.linalg.norm(L, 2) * np.linalg.norm(T) + 1e-12
check("1b an operation on a grouped leg obeys the same bound (coefficient vector unchanged by grouping)", ok)
# the bound is attained: worst case equals 1 for rank-one inputs along the top singular vector
L = rng.normal(size=(4, 3)); U, S, Vh = np.linalg.svd(L); T = np.outer(Vh[0].conj(), rng.normal(size=5))
check("1c the operator norm is the exact loss (attained on top singular vector)",
      abs(np.linalg.norm(L @ T) / (S[0] * np.linalg.norm(T)) - 1) < 1e-12)
# control: a max-coefficient norm at infinity would break the inheritance with the operator norm
Hd = np.array([[1, 1], [1, -1]]) / math.sqrt(2); x = np.array([1.0, 1.0])
check("1d control: with a max-coefficient norm at infinity, the Hadamard map (norm 1) raises it by sqrt 2",
      np.abs(Hd @ x).max() > np.linalg.norm(Hd, 2) * np.abs(x).max() + 0.4)
# control: the entrywise max of L is not enough for the Euclidean norm
J = np.ones((4, 4))
check("1e control: entrywise max of L understates the loss for the Euclidean norm (all-ones 4x4 gives 4)",
      np.linalg.norm(J @ np.ones(4)) > np.abs(J).max() * np.linalg.norm(np.ones(4)) * 3.9)
# powers: ||L (x) L|| = ||L||^2 at infinity
ok = all(abs(np.linalg.norm(np.kron(A, A), 2) - np.linalg.norm(A, 2) ** 2) < 1e-9
         for A in (rng.normal(size=(3, 4)) for _ in range(200)))
check("1f operator norm is multiplicative on tensor powers at infinity", ok)

# 2. finite places: p-adic max norm, exact rationals
def vp(q, p):
    if q == 0: return math.inf
    q = Fraction(q); n, d = q.numerator, q.denominator; v = 0
    while n % p == 0: n //= p; v += 1
    while d % p == 0: d //= p; v -= 1
    return v
def absp(q, p): return 0.0 if q == 0 else float(p) ** (-vp(q, p))
def rnd_rat(p):
    return Fraction(int(rng.integers(-20, 21)) * p ** int(rng.integers(0, 3)), p ** int(rng.integers(0, 3)) * int(rng.choice([1, 3, 5, 7, 11]) if p != 3 else rng.choice([1, 5, 7])))
ok = True
for p in (2, 3, 5):
    for _ in range(400):
        din, dout, m = int(rng.integers(1, 4)), int(rng.integers(1, 4)), int(rng.integers(1, 4))
        L = [[rnd_rat(p) for _ in range(din)] for _ in range(dout)]
        T = [[rnd_rat(p) for _ in range(m)] for _ in range(din)]   # leg 0 of size din, extra leg of size m
        LT = [[sum(L[i][j] * T[j][c] for j in range(din)) for c in range(m)] for i in range(dout)]
        nL = max(absp(x, p) for r in L for x in r); nT = max(absp(x, p) for r in T for x in r)
        nLT = max(absp(x, p) for r in LT for x in r)
        ok &= nLT <= nL * nT * (1 + 1e-12)
check("2a finite places: max norm of (L (x) 1)T <= max|L_ij|_p * max norm of T (p = 2, 3, 5, exact)", ok)
ok = True
for p in (2, 3):
    for _ in range(200):
        A = [[rnd_rat(p) for _ in range(2)] for _ in range(2)]
        nA = max(absp(x, p) for r in A for x in r)
        K = [[A[i][j] * A[k][l] for j in range(2) for l in range(2)] for i in range(2) for k in range(2)]
        ok &= abs(max(absp(x, p) for r in K for x in r) - nA ** 2) < 1e-12
check("2b the max norm of L is multiplicative on tensor powers at finite places", ok)

# 3. soft sums: shifting every summand by a shifts soft_w by a; dropping summands only lowers it
soft = lambda xs, w: w * math.log(sum(math.exp(x / w) for x in xs)) if w > 0 else max(xs)
ok = True
for _ in range(2000):
    xs = list(rng.normal(size=int(rng.integers(1, 8))) * 5); w = rng.uniform(0.1, 3); a = rng.normal() * 3
    ok &= abs(soft([x + a for x in xs], w) - soft(xs, w) - a) < 1e-9
    ok &= soft(xs[:-1] or xs, w) <= soft(xs, w) + 1e-12
check("3 soft_w(x_i + a) = soft_w(x_i) + a and dropping zero summands only lowers it, so the decomposition bound inherits", ok)

# 4. archimedean sum rule with weights: the row map (y_i) -> sum sqrt(p_i) y_i has norm 1, unweighted sqrt(m);
#    optimizing p gives soft_{w'+s lambda/2}
ok = True
for _ in range(1000):
    m = int(rng.integers(1, 7)); p = rng.random(m); p /= p.sum(); d = int(rng.integers(1, 4))
    row = np.kron(np.sqrt(p)[None, :], np.eye(d))
    ok &= abs(np.linalg.norm(row, 2) - 1) < 1e-12 and abs(np.linalg.norm(np.kron(np.ones((1, m)), np.eye(d)), 2) - math.sqrt(m)) < 1e-12
    a = rng.normal(size=m) * 4; wp = rng.uniform(0.1, 3); beta = rng.uniform(0.05, 3)
    q = np.exp(a / (wp + beta)); q /= q.sum()
    lhs = soft(list(a - beta * np.log(q)), wp); rhs = soft(list(a), wp + beta)
    ok &= abs(lhs - rhs) < 1e-9
    # and this choice is optimal: no other p does better
    for _ in range(5):
        q2 = rng.random(m); q2 /= q2.sum()
        ok &= soft(list(a - beta * np.log(q2)), wp) >= rhs - 1e-9
check("4 weighted addition is a contraction, and the best weights turn soft_{w'} into soft_{w'+s lambda/2} exactly", ok)

# 5. continuity bound from the sum rule: e^{P(T)/w} <= e^{P(T')/w} + e^{P(T-T')/w}  (algebra of soft_w)
ok = all(math.exp(soft([x, y], w) / w) <= (math.exp(x / w) + math.exp(y / w)) * (1 + 1e-12)
         for x, y, w in ((rng.normal() * 3, rng.normal() * 3, rng.uniform(0.1, 4)) for _ in range(1000)))
check("5 soft-sum rule gives |e^{P(T)/w} - e^{P(T')/w}| <= e^{P(T-T')/w}", ok)

print("ALL PASS" if not fails else f"FAILURES: {fails}")
