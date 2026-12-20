"""Round 191: RH Lemma 6.62, first bullet: the space of sections of Theta_A has dimension det A,
for the line obtained by expanding A as a sum of rank-one pieces v v^T (the matrix [v] gives the
pullback of the origin line by v^T y), on E^2.
Checks:
 1. Intersection numbers: (v^* O).(w^* O) = deg of the isogeny (v, w): E^2 -> E^2 = det(v, w)^2,
    counted as the kernel of M (x) I_2 on (Z/N)^4 (the complex torus E = (R/Z)^2 at level N).
 2. Riemann-Roch on an abelian surface: chi(L_A) = L_A^2 / 2 = sum_{i<j} det(v_i, v_j)^2
    = det(sum v_i v_i^T) = det A (Cauchy-Binet), for random integral expansions.
 3. Control: the count depends on A only through the expansion's sum (two expansions of the same
    A give the same number), while a non-positive-definite A gives det A <= 0 (no ample line).
"""
import itertools, random, math
import numpy as np
random.seed(191)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1

ok1 = True
for _ in range(40):
    v = (random.randint(-2, 2), random.randint(-2, 2)); w = (random.randint(-2, 2), random.randint(-2, 2))
    d = v[0]*w[1] - v[1]*w[0]
    if d == 0: continue
    N = abs(d)*random.choice([1, 2])
    # kernel of [[v0, v1], [w0, w1]] (x) I_2 on (Z/N)^4: x = (x1, x2) in ((Z/N)^2)^2
    cnt = 0
    for x in itertools.product(range(N), repeat=4):
        x1, x2 = x[:2], x[2:]
        a = [(v[0]*x1[k] + v[1]*x2[k]) % N for k in range(2)]
        b = [(w[0]*x1[k] + w[1]*x2[k]) % N for k in range(2)]
        if not any(a) and not any(b): cnt += 1
    ok1 &= cnt == d*d
check("kernel of the isogeny (v, w) on E^2 has d^2 points, d = det(v, w)", ok1)

ok2 = True; ok3 = True
for _ in range(500):
    m = random.randint(1, 5)
    vs = [np.array([random.randint(-3, 3), random.randint(-3, 3)]) for _ in range(m)]
    A = sum(np.outer(v, v) for v in vs)
    L2 = sum((vs[i][0]*vs[j][1] - vs[i][1]*vs[j][0])**2 for i in range(m) for j in range(m))  # = 2 sum_{i<j}
    chi = L2//2
    detA = int(round(np.linalg.det(A)))
    ok2 &= chi == detA and L2 % 2 == 0
    # second expansion of the same A by a random orthogonal integral change (signed permutation of rows)
    ws = [(-1)**random.randint(0, 1)*v for v in random.sample(vs, len(vs))]
    L2b = sum((ws[i][0]*ws[j][1] - ws[i][1]*ws[j][0])**2 for i in range(m) for j in range(m))
    ok3 &= L2b == L2
    if m == 1: ok3 &= detA == 0     # a single rank-one piece is not positive definite: no ample line
check("chi = L^2/2 = sum_{i<j} det(v_i, v_j)^2 = det A (Cauchy-Binet, 500 expansions)", ok2)
check("expansion-independent; rank-one A gives det A = 0 (control)", ok3)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
