#!/usr/bin/env python3
"""Round 247: Ш paper Thm 8.45, the Wishart estimate (statement read from the page image, p. 204).
X is l x J and Y is m x l with independent centred circular complex Gaussian entries of second moments A and B.
 1. Claim: if J <= l, m >= l and (m - l)B >= (1 - eta) l A with eta >= 0, then
        E tr (X X* - Y* Y)_+  <=  l J A (eta + sqrt(J/l) + (B/A) sqrt(J m)/l),
    so h(lJA - E tr(...)_+) >= h l J A (1 - eta - sqrt(J/l) - (B/A) sqrt(Jm)/l).  Monte Carlo over a grid of
    (l, J, m, A, B, eta) at the boundary (m - l)B = (1 - eta) l A, with 4-sigma error bars.
 2. Controls: with m = l (no room) and small B, or with (m - l)B well below (1 - eta)lA, the bound fails, so both
    hypotheses are needed.
 3. l = m = 1 with arbitrary X-masses A_j summing to M: E (sum |x_j|^2 - |y|^2)_+ = M - B + B prod_j (1 + A_j/B)^{-1}
    exactly, and this is <= M^2/B, which is the claim cost >= hM(1 - M/B).  Exact over random masses, and the formula is
    checked against Monte Carlo.
"""
import math, sys
import numpy as np
rng = np.random.default_rng(247)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

def cg(shape, var, N):
    return (rng.standard_normal((N,) + shape) + 1j * rng.standard_normal((N,) + shape)) * math.sqrt(var / 2)
def etr(l, J, m, A, B, N=4000):
    X, Y = cg((l, J), A, N), cg((m, l), B, N)
    M = X @ np.conj(np.transpose(X, (0, 2, 1))) - np.conj(np.transpose(Y, (0, 2, 1))) @ Y
    ev = np.linalg.eigvalsh(M)
    v = np.clip(ev, 0, None).sum(axis=1)
    return v.mean(), v.std() / math.sqrt(N)

rows = []; ok1 = True; worst = -1e9
for (l, J) in ((1, 1), (2, 1), (3, 2), (4, 4), (6, 2), (8, 3)):
    for mfac in (1.25, 2, 4):
        m = max(l + 1, int(round(mfac * l)))
        for A in (1.0,):
            for eta in (0.0, 0.3):
                B = (1 - eta) * l * A / (m - l)     # boundary of the hypothesis
                mean, se = etr(l, J, m, A, B)
                rhs = l * J * A * (eta + math.sqrt(J / l) + (B / A) * math.sqrt(J * m) / l)
                ok1 &= mean - 4 * se <= rhs
                worst = max(worst, (mean - rhs) / (l * J * A))
                rows.append(f"l={l} J={J} m={m} eta={eta}: E tr = {mean:.3f} <= {rhs:.3f}")
print("     " + "\n     ".join(rows[::4]))
check("1 Wishart estimate: E tr(XX* - Y*Y)_+ <= lJA(eta + sqrt(J/l) + (B/A) sqrt(Jm)/l) at the hypothesis boundary", ok1,
      f"largest (E tr - bound)/(lJA) = {worst:.3f}")

# 2. controls
l, J, m, A, B = 6, 1, 6, 1.0, 0.01
mean, se = etr(l, J, m, A, B); rhs = l * J * A * (0 + math.sqrt(J / l) + (B / A) * math.sqrt(J * m) / l)
check("2 control: m = l (hypothesis (m-l)B >= lA fails) with small B breaks the bound", mean - 4 * se > rhs, f"{mean:.3f} > {rhs:.3f}")
l, J, m, A, B = 6, 1, 7, 1.0, 0.05
mean, se = etr(l, J, m, A, B); rhs = l * J * A * (0 + math.sqrt(J / l) + (B / A) * math.sqrt(J * m) / l)
check("2 control: (m-l)B far below (1-eta)lA breaks the bound", mean - 4 * se > rhs, f"{mean:.3f} > {rhs:.3f}")

# 3. l = m = 1
ok3 = True; okmc = True
for _ in range(2000):
    J = int(rng.integers(1, 8)); Aj = rng.exponential(1, J) * rng.uniform(0.01, 3); B = rng.uniform(0.05, 10); M = Aj.sum()
    exact = M - B + B * np.prod(1 / (1 + Aj / B))
    ok3 &= exact <= M * M / B + 1e-12 and exact >= -1e-12
for _ in range(5):
    J = int(rng.integers(1, 5)); Aj = rng.uniform(0.2, 2, J); B = rng.uniform(0.5, 4); M = Aj.sum(); N = 400000
    S = sum(rng.exponential(a, N) for a in Aj); T = rng.exponential(B, N)
    v = np.clip(S - T, 0, None); exact = M - B + B * np.prod(1 / (1 + Aj / B))
    okmc &= abs(v.mean() - exact) < 5 * v.std() / math.sqrt(N)
check("3 l = m = 1: E(sum|x_j|^2 - |y|^2)_+ = M - B + B prod(1 + A_j/B)^-1 <= M^2/B, so cost >= hM(1 - M/B)", ok3 and okmc)
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
