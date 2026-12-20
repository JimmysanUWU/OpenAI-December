"""Round 202: BSD Lemma 3.27 (cost comparisons on a feasible system): the numbers and the
Brouwer step.
Checks:
 1. The margin in (3.10): if sum w (c_ix - (1+eps) c_ia) > 0 on the separated part (costs in [1, M])
    and a uniform choice among (i, x_i) is mixed in with probability eps/(8M), then
    sum rho c_ix >= (1 + eps/2) sum rho c_ia (random instances, worst cases).
 2. With delta = eps/(100M) and 1 <= u <= M: (1 + eps/2)(u - M delta) >= (1 + eps/3) u.
 3. T = ceil(10 log(2M)/eps) gives T log(1 + eps/3) >= T eps/4 > log M for 0 < eps < 1, M >= 2.
 4. The Brouwer map P -> (P_i - (AP)_i + (BP)_i)_i sends the product of simplices to itself on random
    finite instances (A uses at most the full mass at the original choice; A and B give each task
    the same mass), and a fixed point with AP = BP exists (found numerically, residual < 1e-9).
"""
import itertools, math, random
import numpy as np
from scipy.optimize import least_squares
random.seed(202); np.random.seed(202)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1

ok1 = True; worst = 1e9
for _ in range(20000):
    M = random.uniform(2, 50); eps = random.uniform(0.01, 0.99); k = random.randint(1, 5)
    w = np.random.dirichlet(np.ones(k))
    cia = np.random.uniform(1, M, k)
    # choose c_ix just above the separated threshold, in [1, M]
    cix = np.minimum(M, (1 + eps)*cia + np.random.uniform(0, 0.01, k))
    if np.sum(w*(cix - (1 + eps)*cia)) <= 0: continue
    eta = eps/(8*M); n_tasks = random.randint(1, 4)
    cself = np.random.uniform(1, M, n_tasks)          # c_{i x_i} for the mixed-in pairs
    lhs = (1 - eta)*np.sum(w*cix) + eta*np.mean(cself)
    rhs = (1 + eps/2)*((1 - eta)*np.sum(w*cia) + eta*np.mean(cself))
    ok1 &= lhs >= rhs - 1e-12
    worst = min(worst, (lhs - rhs)/eps)
check("(3.10): mixing eps/(8M) keeps the factor 1 + eps/2 (20000 cases)", ok1, f"min margin/eps {worst:.4f}")
ok2 = all((1 + e/2)*(u - M*e/(100*M)) >= (1 + e/3)*u - 1e-12
          for e in np.linspace(0.001, 0.999, 60) for M in (2, 10, 1e3) for u in np.linspace(1, M, 40))
check("(1 + eps/2)(u - M delta) >= (1 + eps/3)u for 1 <= u <= M", ok2)
ok3 = True
for e in np.linspace(0.001, 0.999, 200):
    for M in (2, 3, 10, 100, 1e6):
        T = math.ceil(10*math.log(2*M)/e)
        ok3 &= T*math.log(1 + e/3) >= T*e/4 > math.log(M)
check("T log(1 + eps/3) >= T eps/4 > log M", ok3)

ok4 = True; res_max = 0
for trial in range(30):
    n = random.randint(1, 3); sizes = [random.randint(1, 3) for _ in range(n)]
    arrays = list(itertools.product(*[range(s) for s in sizes]))
    eps, M = 0.5, 4.0; p = eps/(8*M*n)
    rho = {}
    for x in arrays:
        pairs = [(i, a) for i in range(n) for a in range(sizes[i])]
        wts = np.random.dirichlet(np.ones(len(pairs)))*(1 - eps/(8*M))
        r = dict(zip(pairs, wts))
        for i in range(n): r[(i, x[i])] += eps/(8*M)/n
        rho[x] = r
    def AB(Ps):
        A = [np.zeros(s) for s in sizes]; B = [np.zeros(s) for s in sizes]
        for x in arrays:
            px = math.prod(Ps[i][x[i]] for i in range(n))
            for (i, a), r in rho[x].items():
                A[i][x[i]] += px*r; B[i][a] += px*r
        return A, B
    for _ in range(20):
        Ps = [np.random.dirichlet(np.ones(s)) for s in sizes]
        A, B = AB(Ps)
        for i in range(n):
            new = Ps[i] - A[i] + B[i]
            ok4 &= np.all(new >= -1e-12) and abs(new.sum() - 1) < 1e-9
            ok4 &= np.all(A[i] <= Ps[i] + 1e-12) and abs(A[i].sum() - B[i].sum()) < 1e-12
    # fixed point AP = BP: solve on the product of simplices via softmax parameters
    def unpack(z):
        out = []; k = 0
        for s in sizes:
            v = np.exp(z[k:k + s] - z[k:k + s].max()); out.append(v/v.sum()); k += s
        return out
    best = 1e9
    for _ in range(10):
        z0 = np.random.randn(sum(sizes))
        f = lambda z: np.concatenate([a - b for a, b in zip(*AB(unpack(z)))])
        sol = least_squares(f, z0, xtol=1e-15, ftol=1e-15, gtol=1e-15)
        best = min(best, np.abs(f(sol.x)).max())
        if best < 1e-10: break
    res_max = max(res_max, best)
check("Brouwer map stays in the product of simplices; A dominated by P; equal task masses", ok4)
check("a fixed point with AP = BP exists on 30 random instances", res_max < 1e-9, f"largest residual {res_max:.1e}")
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
