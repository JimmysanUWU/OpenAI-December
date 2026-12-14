#!/usr/bin/env python3
"""Round 33: proof of ATG Lemma modular:lem:flux (poles, replication, copying).

Plane, legs at points x_j with r_j = 1 (one symbol of log p each), I_g = the
top-kappa legs in direction g (MDS-code tensor, a = kappa). Arrangement:
lines perpendicular to all x_i - x_j, plus the coordinate axes, so I_g is
constant on chambers.
 1. Poles: v_C = sum over arrangement normals of sign(n.g) n is the unique
    maximizing pole on chamber C, with v_C.g >= 1 for unit g.
 2. Copying increment identity: sum_j r_j (Delta(A_j u C_j) - Delta(A_j)),
    A_j = H P + x_j, C_j = (H+1){v : j in I(v)}, tends to
    Delta(P) a - F_B as H -> infinity (checked at H = 10^2, 10^3, 10^4 with
    the error shrinking).
 3. Bookkeeping: outer diagonal value (H+1) Delta(P) a minus adjusted bound
    H Delta(P) a + M + [Delta(P) a - F_B] equals F_B - M.
"""
import numpy as np, itertools, math
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

th = np.linspace(0, 2*np.pi, 60000, endpoint=False) + 1e-7
G = np.stack([np.cos(th), np.sin(th)], 1)
def supp(Q): return np.max(np.asarray(Q, float) @ G.T, axis=0)
def Delta(Q): return np.pi*np.mean(supp(Q))

rng = np.random.default_rng(33)
g1 = True; g2 = True; errs_all = []
for trial in range(6):
    n = int(rng.integers(3, 6)); kap = int(rng.integers(1, n))
    X = rng.normal(size=(n, 2))
    normals = [np.array([1.0, 0.0]), np.array([0.0, 1.0])]
    for i, j in itertools.combinations(range(n), 2):
        d = X[i] - X[j]; normals.append(d/np.linalg.norm(d))
    Nm = np.array(normals)
    signs = np.sign(Nm @ G.T)                      # (#normals, #dirs)
    keys = [tuple(col) for col in signs.T.astype(int)]
    chambers = {}
    for idx, k in enumerate(keys): chambers.setdefault(k, []).append(idx)
    poles = {k: (np.array(k)[:, None]*Nm).sum(0) for k in chambers}
    scale = 2*max(np.linalg.norm(X, axis=1)) + 1
    P = np.array([poles[k]*scale for k in chambers]); kl = list(chambers)
    # 1: each chamber's own pole is the unique max, and pole.g >= 1 before dilation
    for ci, k in enumerate(kl):
        ids = chambers[k]
        vals = P @ G[ids].T
        if not np.all(np.argmax(vals, axis=0) == ci): g1 = False
        if not np.all(poles[k] @ G[ids].T >= 1 - 1e-9): g1 = False
    # I(v): top-kappa legs in that chamber (constant on chamber)
    I = {}
    for ci, k in enumerate(kl):
        ids = chambers[k]
        tops = {tuple(sorted(np.argsort(-(X @ G[i]))[:kap])) for i in ids}
        if len(tops) != 1: g1 = False
        I[ci] = set(next(iter(tops)))
    a = kap
    F_B = np.pi*np.mean(np.sort(X @ G.T, axis=0)[::-1][:kap].sum(0))
    target = Delta(P)*a - F_B
    errs = []
    for H in [1e2, 1e3, 1e4]:
        tot = 0.0
        for j in range(n):
            A = H*P + X[j]
            C = [(H+1)*P[ci] for ci in range(len(kl)) if j in I[ci]]
            tot += Delta(np.vstack([A] + ([np.array(C)] if C else []))) - Delta(A)
        errs.append(abs(tot - target))
    errs_all.append(errs)
    if not (errs[2] < errs[0] and errs[2] < 1e-2*max(1, abs(target))): g2 = False
check("1  poles: unique maximizer per chamber, v.g >= 1; I_g constant on chambers", g1)
check("2  copying increments tend to Delta(P) a - F_B as H grows", g2)
print("   |error| at H = 1e2, 1e3, 1e4:", [[f"{e:.2e}" for e in es] for es in errs_all])
# 3 bookkeeping (symbolic)
H, DP, aa, M, FB = 37.0, 5.3, 4.0, 2.2, 3.1
check("3  bookkeeping: (H+1)DP a - (H DP a + M + DP a - F_B) = F_B - M",
      abs((H+1)*DP*aa - (H*DP*aa + M + DP*aa - FB) - (FB - M)) < 1e-12)
print("ALL PASS" if ok else "SOME FAIL")
