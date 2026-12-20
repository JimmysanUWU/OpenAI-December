"""Toy model for [RH paper, Prop 9.43 / Lemma 6.55 / (9.43)]: jet conditions of orders a_i at points x_i of Z_p
on polynomials. The joint jet map Z_p[T]_{<sum a} -> (+)_i Z_p[T]/(T-x_i)^{a_i} is a confluent Vandermonde matrix;
the length of its cokernel (the 'saving' from coincidences mod p) should be sum_{i<j} a_i a_j v_p(x_i - x_j),
i.e. pairwise intersection multiplicities with each pair counted exactly once (no triple overcount), which is the
shape of (9.43) with eta = rate * v_p. Also checks the Hermite step: (T-x)^a (T-y)^c lies in (T-x)^{a+c-b+1}
modulo p^b when v_p(x-y) >= 1. Negative control: points pairwise distinct mod p give zero saving.
Usage: python3 -I rh_hermite_toy.py"""
import random, cypari2
pari = cypari2.Pari()
random.seed(11)
def vp(n, p):
    n = abs(int(n)); v = 0
    if n == 0: return 10**9
    while n % p == 0: n //= p; v += 1
    return v
def jetmatrix(xs, a):
    N = sum(a); rows = []
    for x, ai in zip(xs, a):
        for k in range(ai):  # k-th Taylor coefficient at x of T^m: binom(m,k) x^(m-k)
            rows.append([pari.binomial(m, k) * x**(m-k) if m >= k else 0 for m in range(N)])
    return pari.matrix(N, N, [e for r in rows for e in r])
ok = True; ctrl = True
for _ in range(200):
    p = random.choice([3, 5, 7]); n = random.randint(2, 4)
    base = random.randint(0, p-1); xs = []
    while len(xs) < n:
        x = base + p**random.randint(1, 3)*random.randint(1, 30) if random.random() < 0.7 else random.randint(0, 200)
        if x not in xs: xs.append(x)
    a = [random.randint(1, 4) for _ in range(n)]
    M = jetmatrix(xs, a); d = pari.matdet(M)
    pred = sum(a[i]*a[j]*vp(xs[i]-xs[j], p) for i in range(n) for j in range(i+1, n))
    ok &= vp(d, p) == pred
for _ in range(100):
    p = 7; xs = random.sample(range(p), 3); a = [random.randint(1, 4) for _ in range(3)]
    ctrl &= vp(pari.matdet(jetmatrix(xs, a)), p) == 0
# Hermite step
T = pari('x')
for _ in range(200):
    p = random.choice([3, 5]); x0 = random.randint(0, 50); y0 = x0 + p*random.randint(1, 20)
    a, c, b = random.randint(1, 5), random.randint(1, 5), random.randint(1, 4)
    f = (T - x0)**a * (T - y0)**c; g = (T - x0)**max(a + c - b + 1, 0)
    r = pari.lift(pari.Mod(1, p**b) * (f % g)) if a + c - b + 1 > 0 else 0
    ok &= (r == 0)
print('confluent-Vandermonde saving = sum of pairwise a_i a_j v_p (200 cases), Hermite step (200):', 'PASS' if ok else 'FAIL')
print('negative control (distinct mod p): zero saving:', 'PASS' if ctrl else 'FAIL')
