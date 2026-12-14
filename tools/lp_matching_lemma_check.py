"""Checks (C, round 15) of the Leopoldt paper's matching lemma
(applications:determinants:matching, Part III) and the cofactor formula's
linear algebra.  Self-written; reads nothing from the release.

Lemma: for permutation matrices P_g of a transitive action on n letters and
J = (1/n) all-ones, every nonempty proper square minor is a nonzero
polynomial on span_Q(P_g - J).
"""
import itertools, random
from fractions import Fraction as Fr
import numpy as np

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1

def compose(p, q): return tuple(p[i] for i in q)
def gen_group(gens):
    e = tuple(range(len(gens[0]))); G = {e}; fr = [e]
    while fr:
        new = []
        for x in fr:
            for s in gens:
                y = compose(s, x)
                if y not in G: G.add(y); new.append(y)
        fr = new
    return sorted(G)
def action_on(G, pts, act):
    idx = {p: i for i, p in enumerate(pts)}
    return [tuple(idx[act(g, p)] for p in pts) for g in G]

S3 = gen_group([(1, 0, 2), (1, 2, 0)])
S4 = gen_group([(1, 0, 2, 3), (1, 2, 3, 0)])
D4 = gen_group([(1, 2, 3, 0), (3, 2, 1, 0)])
A4 = gen_group([(1, 2, 0, 3), (0, 2, 3, 1)])
C5 = gen_group([(1, 2, 3, 4, 0)])
pairs4 = [frozenset(c) for c in itertools.combinations(range(4), 2)]
actions = {
    "S3 on 3": [g for g in S3],
    "S3 regular (6)": action_on(S3, S3, lambda g, x: compose(g, x)),
    "S4 on 4": S4, "D4 on 4": D4, "A4 on 4": A4, "C5 on 5": C5,
    "S4 on pairs (6)": action_on(S4, pairs4, lambda g, s: frozenset(g[i] for i in s)),
}
def perm_matrix(p):
    n = len(p); M = [[0]*n for _ in range(n)]
    for r in range(n): M[r][p[r]] = 1
    return M
def det(M):
    M = [row[:] for row in M]; n = len(M); d = Fr(1)
    for i in range(n):
        piv = next((r for r in range(i, n) if M[r][i] != 0), None)
        if piv is None: return Fr(0)
        if piv != i: M[i], M[piv] = M[piv], M[i]; d = -d
        d *= M[i][i]
        for r in range(i+1, n):
            f = M[r][i]/M[i][i]
            for c in range(i, n): M[r][c] -= f*M[i][c]
    return d

random.seed(15)
# 1. every proper minor of a random element of span(P_g - J) is nonzero
ok = True; counted = 0
for name, A in actions.items():
    n = len(A[0]); Ps = [perm_matrix(p) for p in A]
    for trial in range(3):
        y = [Fr(random.randint(-50, 50)) for _ in Ps]
        s = sum(y)
        X = [[sum(y[k]*Ps[k][r][c] for k in range(len(Ps))) - s/n for c in range(n)] for r in range(n)]
        for size in range(1, n):
            for R in itertools.combinations(range(n), size):
                for C in itertools.combinations(range(n), size):
                    counted += 1
                    if det([[X[r][c] for c in C] for r in R]) == 0:
                        ok = False
        ok &= det(X) == 0            # full determinant vanishes (columns sum to 0)
check(f"transitive actions: all {counted} proper minors nonzero, full det 0", ok)

# 2. hypothesis matters: an intransitive action has a vanishing 2x2 minor
A = [(0, 1, 2, 3), (1, 0, 3, 2)]       # C2 with orbits {0,1},{2,3}
Ps = [perm_matrix(p) for p in A]
y = [Fr(3), Fr(7)]; s = sum(y)
X = [[sum(y[k]*Ps[k][r][c] for k in range(2)) - s/4 for c in range(4)] for r in range(4)]
check("negative control: intransitive C2 on 4 letters has a zero 2x2 minor",
      det([[X[r][c] for c in (2, 3)] for r in (0, 1)]) == 0)

# 3. (X + tJ)^-1 = Y + J/t with Y the inverse of X on the sum-zero space;
#    Jacobi: det(X+tJ)[I1,I2] = +- t det'(X) det(Y+J/t)[I2c,I1c]
ok = True
for name in ["S4 on 4", "S4 on pairs (6)", "C5 on 5"]:
    A = actions[name]; n = len(A[0]); Ps = np.array([perm_matrix(p) for p in A], float)
    J = np.full((n, n), 1/n)
    y = np.random.default_rng(1).standard_normal(len(A))
    X = np.tensordot(y, Ps, 1) - y.sum()*J
    ok &= np.allclose(X @ J, 0) and np.allclose(J @ X, 0)
    for P in Ps: ok &= np.allclose(P @ J, J) and np.allclose(J @ P, J)
    t = 1.7
    Y = np.linalg.inv(X + t*J) - J/t
    ok &= np.allclose(Y @ J, 0) and np.allclose((X @ Y), np.eye(n) - J)
    dprime = np.linalg.det(X + t*J)/t
    for size in range(1, n):
        for I1 in itertools.combinations(range(n), size):
            for I2 in itertools.combinations(range(n), size):
                I1c = [i for i in range(n) if i not in I1]; I2c = [i for i in range(n) if i not in I2]
                lhs = np.linalg.det((X + t*J)[np.ix_(I1, I2)])
                rhs = t*dprime*np.linalg.det((Y + J/t)[np.ix_(I2c, I1c)])
                ok &= abs(abs(lhs) - abs(rhs)) < 1e-8*max(1, abs(lhs))
check("J central in the algebra; (X+tJ)^-1 = Y + J/t; Jacobi complementary-minor identity", ok)

# 4. the monomial z y_b^(c_b - 1) prod y_g^(c_g) has coefficient +- c_b/n
#    in det(sum y_g P_g + zJ)[rows, cols], with the greedy matching
def poly_mul(a, b):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(x + y for x, y in zip(ka, kb)); out[k] = out.get(k, 0) + va*vb
    return {k: v for k, v in out.items() if v != 0}
def poly_det(M):
    m = len(M); nv = len(next(iter(M[0][0])))
    tot = {}
    for sig in itertools.permutations(range(m)):
        sgn = 1
        for i in range(m):
            for j in range(i+1, m):
                if sig[i] > sig[j]: sgn = -sgn
        term = {tuple([0]*nv): Fr(sgn)}
        for i in range(m): term = poly_mul(term, M[i][sig[i]])
        for k, v in term.items(): tot[k] = tot.get(k, 0) + v
    return {k: v for k, v in tot.items() if v != 0}
ok = True; tested = 0
for name in ["S3 on 3", "S4 on 4", "D4 on 4", "A4 on 4", "C5 on 5"]:
    A = actions[name]; n = len(A[0]); G = len(A); nv = G + 1      # last var z
    for size in range(1, n):
        for R in itertools.combinations(range(n), size):
            for C in itertools.combinations(range(n), size):
                if random.random() > .35: continue
                tested += 1
                cell = {}
                for r in R:
                    for c in C:
                        e = {}
                        for k, p in enumerate(A):
                            if p[r] == c:
                                key = [0]*nv; key[k] = 1; e[tuple(key)] = Fr(1)
                        key = [0]*nv; key[G] = 1; e[tuple(key)] = Fr(1, n)
                        cell[(r, c)] = e
                M = [[cell[(r, c)] for c in C] for r in R]
                # greedy matching in a random variable order
                order = list(range(G)); random.shuffle(order)
                rows, cols = set(R), set(C); cnt = [0]*G; last = None
                for k in order:
                    for r in R:
                        c = A[k][r]
                        if r in rows and c in cols:
                            rows.discard(r); cols.discard(c); cnt[k] += 1; last = k
                ok &= not rows and not cols                       # perfect
                key = cnt[:]; key[last] -= 1; key = tuple(key + [1])
                coef = poly_det(M).get(key, 0)
                ok &= abs(coef) == Fr(cnt[last], n)
check(f"greedy matching is perfect and the monomial coefficient is +-c_b/n ({tested} minors)", ok)

# 5. cofactor formula: adj(T P) = det T * 1 q^T on W(F) + constants
ok = True
rng = np.random.default_rng(2)
for n in [2, 3, 4, 5]:
    d = rng.integers(1, 4, n).astype(float); q = d/d.sum()
    P = np.eye(n) - np.outer(np.ones(n), q)
    # T maps W = image of P = {v : q.v = 0} to itself and kills the constants
    A = P @ rng.standard_normal((n, n)) @ P
    # adjugate of A computed via cofactors
    cof = np.array([[(-1)**(i+j)*np.linalg.det(np.delete(np.delete(A, i, 0), j, 1))
                     for j in range(n)] for i in range(n)])
    adjA = cof.T
    # det of A on W: A + 1 q^T has eigenvalue 1 on constants... det'(A) = det(A + 1 q^T)
    detW = np.linalg.det(A + np.outer(np.ones(n), q))
    ok &= np.allclose(adjA, detW*np.outer(np.ones(n), q), atol=1e-8*max(1, abs(detW)))
check("adjugate of T P (zero on constants) is det'(T) * 1 q^T", ok)

print("ALL PASS" if fails == 0 else f"{fails} FAILED")
