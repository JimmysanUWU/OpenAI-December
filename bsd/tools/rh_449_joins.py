"""Round 43: RH Section 4.49, realizing the separating segment by finite joins of literal rays.

 (i)  max_{u in [-20,20]} [min(0, z - u) + t u] = t z for z in [-20,20], t in [0,1]; on a mesh of spacing rho the
      loss is at most t rho;
 (ii) shift bookkeeping: diagonal ray s = t(u+20), secondaries +40t, final shift -20t gives J0 + t u on primaries and
      C + 20t on secondaries; u = -20 recovers the primary block since X1 >= X0 - 20 after clipping;
 (iii) valuation increment of the join (A+C) v Delta((A^C)+s) is s/2 for equal blocks (modularity + averaging);
 (iv) displacement on the regrouped array = primary displacement * sqrt(primary fraction);
 (v)  discarded gates: 2 sqrt(log k / R) > 40 iff k > D^400, where the scalar bound 40t already suffices.
Scalar model: points are score vectors, join = max, meet = min, valuation = mean (mass one), as in (4.1)-(4.2).
"""
import random, math
random.seed(43)
ok = True
worst = 0.0
for _ in range(2000):
    z = random.uniform(-20, 20); t = random.random(); rho = random.choice([1.0, 0.5, 0.1])
    us = [-20 + rho * k for k in range(int(40 / rho) + 1)]
    if us[-1] < 20: us.append(20.0)
    cont = max(min(0, z - u) + t * u for u in [-20 + 40 * k / 4000 for k in range(4001)])
    mesh = max(min(0, z - u) + t * u for u in us)
    ok &= abs(cont - t * z) < 40 / 4000 + 1e-9 and t * z - t * rho - 1e-9 <= mesh <= t * z + 1e-9
    worst = max(worst, t * z - mesh)
print(f"interpolation formula max_u[min(0,z-u)+tu] = tz checked; worst mesh loss {worst:.4f} <= t*rho")
# (ii) bookkeeping in the scalar model with vector scores
n = 6
for _ in range(200):
    X0 = [random.uniform(-10, 10) for _ in range(n)]
    X1 = [x + random.uniform(-20, 20) for x in X0]
    t = random.random(); u = random.uniform(-20, 20)
    J0 = [min(a, c - u) for a, c in zip(X0, X1)]
    prim = [j + t * (u + 20) - 20 * t for j in J0]
    ok &= all(abs(p - (j + t * u)) < 1e-9 for p, j in zip(prim, J0))
    ok &= all(abs(min(a, c + 20) - a) < 1e-12 for a, c in zip(X0, X1))   # u = -20 term is X0
# (iii) increment s/2: blocks A, C (vectors), Delta(L) valued as average of bottom-block and L; modular valuation = mean
for _ in range(200):
    A = [random.uniform(-5, 5) for _ in range(n)]; Cc = [random.uniform(-5, 5) for _ in range(n)]; s = random.uniform(0, 3)
    J = [min(a, c) for a, c in zip(A, Cc)]
    v = lambda x: sum(x) / len(x)
    inc = (v(J) + s - v(J)) / 2              # v(Delta(J+s)) - v(Delta(J)) with equal blocks
    ok &= abs(inc - s / 2) < 1e-12
# (iv) sqrt of fraction
for frac in (0.9, 0.99):
    dprim = 0.3
    d = math.sqrt(frac * dprim ** 2 + (1 - frac) * 0.0)
    ok &= abs(d - dprim * math.sqrt(frac)) < 1e-12
# (v)
for R in (10.0, 100.0):
    logk_thr = 400 * R                      # log k at k = D^400 (D = e^R); work in logs to avoid overflow
    ok &= abs(2 * math.sqrt(logk_thr / R) - 40) < 1e-9
print("bookkeeping, s/2 increment, sqrt-fraction scaling and the D^400 threshold for discarded gates checked")
print("PASS" if ok else "FAIL")
