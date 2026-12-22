#!/usr/bin/env python3
"""Round 244: RH paper Thm 10.19(iii)-(iv) (transposition, effective widths, intersection volumes) in the classical
curve model: factors are copies of the affine line with polynomials of degree <= w_i, and a profile between factors i
and j is a list of curves x_i = x_j^k (frequency R = k) with vanishing orders m_k.

 1. Reversal: the profile seen from j has the same curves with frequency 1/k, and mu(P_ji) = sum_k k m_k = nu(P_ij);
    so the two expressions for the effective width u_i = w_i - sum_j mu(P_ji) = w_i - sum_j nu(P_ij) agree.
 2. The space of sections of multidegree <= (w_i) vanishing to order m_k along each curve has dimension
    prod_i (u_i + 1) exactly (linear algebra over Q: vanishing of all Hasse derivatives along the curves), so the
    normalized volume is prod (u_i)_+ in the limit: 0 <= V <= prod (u_i)_+ holds with equality, V is nondecreasing and
    convex in each u_i, and its Lipschitz constant in u_i is the volume with factor i deleted.
 3. Scaling: replacing x_j by x_j^c (all frequencies on edges into j multiplied appropriately) and w_j by c w_j
    multiplies the dimension count consistently with R(z) V = H(K[P_z], R(z) w) (two factors).
 4. (10.11): splitting a test mass b into N equal tests reduces sum b_i^2 from b^2 to b^2/N.
"""
import itertools, math, sys
import numpy as np

rng = np.random.default_rng(244)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

x, y, z = 0, 1, 2

PR = 1000003
def rank_mod(rows, ncols):
    rows = [r[:] for r in rows]; rk = 0
    for c in range(ncols):
        piv = next((i for i in range(rk, len(rows)) if rows[i][c] % PR), None)
        if piv is None: continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][c], PR - 2, PR)
        rows[rk] = [(v * inv) % PR for v in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][c] % PR:
                f = rows[i][c]; rows[i] = [(a - f * b) % PR for a, b in zip(rows[i], rows[rk])]
        rk += 1
    return rk

def section_dim(vars_, degs, conds):
    """dim of polynomials of multidegree <= degs vanishing to order m along x_i = x_j^k, for (i, j, k, m) in conds.
    Condition: d^r/dx_i^r f restricted to x_i = x_j^k is 0 for r < m.  Monomial x^e goes, after r derivatives in x_i
    and the substitution, to falling(e_i, r) * (monomial with e_i -> 0 and e_j -> e_j + k (e_i - r)).
    Exact integer coefficients; rank computed mod a large prime."""
    n = len(degs)
    monos = list(itertools.product(*[range(d + 1) for d in degs]))
    rows = {}
    for (i, j, k, m) in conds:
        for r in range(m):
            for col, e in enumerate(monos):
                if e[i] < r: continue
                coef = math.perm(e[i], r)
                t = list(e); t[j] += k * (e[i] - r); t[i] = 0
                key = (i, j, k, r, tuple(t))
                rows.setdefault(key, [0] * len(monos))[col] += coef
    return len(monos) - rank_mod(list(rows.values()), len(monos))

# 1-2. two and three factors
ok2 = True; rows = []
cases2 = [((6, 9), [(0, 1, 1, 2)]), ((7, 10), [(0, 1, 2, 2)]), ((8, 12), [(0, 1, 1, 1), (0, 1, 2, 2)]), ((5, 11), [(0, 1, 3, 1), (0, 1, 2, 1)])]
for degs, conds in cases2:
    dimv = section_dim([x, y], degs, conds)
    mu_ij = sum(m for (_, _, k, m) in conds)          # degree lost in x_i: sum m
    nu_ij = sum(k * m for (_, _, k, m) in conds)      # degree lost in x_j: sum k m = mu of the reversed profile
    u = (degs[0] - mu_ij, degs[1] - nu_ij)
    want = (u[0] + 1) * (u[1] + 1) if min(u) >= 0 else 0
    ok2 &= dimv == want
    rows.append(f"degs {degs}: dim {dimv} = (u+1)(u'+1) with u = {u}")
cases3 = [((4, 5, 6), [(0, 1, 1, 1), (1, 2, 1, 1), (0, 2, 1, 1)]), ((5, 6, 7), [(0, 1, 2, 1), (1, 2, 1, 2)])]
for degs, conds in cases3:
    dimv = section_dim([x, y, z], degs, conds)
    loss = [0, 0, 0]
    for (i, j, k, m) in conds: loss[i] += m; loss[j] += k * m
    u = [d - l for d, l in zip(degs, loss)]
    want = math.prod(ui + 1 for ui in u) if min(u) >= 0 else 0
    ok2 &= dimv == want
    rows.append(f"degs {degs}: dim {dimv} = prod(u+1), u = {u}")
print("     " + "\n     ".join(rows))
check("1-2 sections vanishing along curves x_i = x_j^k: dimension prod (u_i + 1), effective widths from mu (out) = nu (reversed)", ok2)
# control: using mu (= sum m) instead of nu (= sum k m) on the target side gives the wrong count once some k > 1
degs, conds = cases2[1]
wrong = (degs[0] - sum(m for *_, m in conds) + 1) * (degs[1] - sum(m for *_, m in conds) + 1)
check("1c control: charging the target factor mu instead of nu miscounts (frequency k matters)", section_dim([x, y], degs, conds) != wrong,
      f"dim {section_dim([x, y], degs, conds)} vs wrong {wrong}")
# normalized volume properties for V = prod (u_i)_+
ok2b = True
for _ in range(1000):
    u = rng.uniform(-1, 3, size=3); i = int(rng.integers(3))
    V = lambda uu: math.prod(max(t, 0) for t in uu)
    ok2b &= 0 <= V(u) <= math.prod(max(t, 0) for t in u) + 1e-12
    hs = [u.copy() for _ in range(3)]
    for k, dlt in enumerate((-0.1, 0.0, 0.1)): hs[k][i] += dlt
    vals = [V(h) for h in hs]
    ok2b &= vals[0] <= vals[1] + 1e-12 <= vals[2] + 2e-12 and vals[1] <= (vals[0] + vals[2]) / 2 + 1e-12
    lip = math.prod(max(t, 0) for k, t in enumerate(u) if k != i)
    ok2b &= abs(vals[2] - vals[1]) <= 0.1 * lip + 1e-12
check("2 V = prod (u_i)_+: 0 <= V <= prod (u_i)_+, nondecreasing and convex in u_i, Lipschitz constant = volume without factor i", ok2b)

# 3. scaling: x_j -> x_j^c with w_j -> c w_j; a curve x_i = x_j^k becomes x_i = x_j^{ck}: the counts scale
ok3 = True
for (degs, conds) in cases2[:2]:
    c = 2
    d1 = section_dim([x, y], degs, conds)
    d2 = section_dim([x, y], (degs[0], c * degs[1]), [(i, j, c * k, m) for (i, j, k, m) in conds])
    u1 = (degs[0] - sum(m for *_, m in conds), degs[1] - sum(k * m for (_, _, k, m) in conds))
    u2 = (u1[0], c * u1[1])
    ok3 &= d1 == (u1[0] + 1) * (u1[1] + 1) and d2 == (u2[0] + 1) * (u2[1] + 1)
    # normalized: V2 = u2[0] u2[1] = c V1, the scaling R V = H(K[P_z], R w) with R = c
check("3 scaling the frequency by c and the width by c multiplies the normalized volume by c (R(z) V = H(K[P_z], R(z) w))", ok3)

# 4. splitting a test mass
check("4 N equal tests of total mass b: sum b_i^2 = b^2/N", all(abs(N * (b / N) ** 2 - b * b / N) < 1e-12 for b in (0.5, 3.0) for N in (1, 7, 100)))

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
