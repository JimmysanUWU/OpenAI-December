"""Round 129: AC section H6 (choosing the same loop, lem:Hanalyticgrowth (H8)).
Exact rational checks; numpy only for norms. C, 2026-12-14."""
from fractions import Fraction as Fr
import math, itertools, random
import numpy as np

ok_all = True
def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))

# ---- 2x2 frame with a pole at e: F = [[1, 1/(z-e)],[0,1]] ----
def inv_taylor(e, a, h):            # coefficients of 1/(z-e) in powers of (z-a)
    w = e - a
    return [-(1 / w) ** (j + 1) for j in range(h)]
def frame_taylor(e, a, h, sign):    # F (sign=+1) or F^{-1} (sign=-1) as list of 2x2
    c = inv_taylor(e, a, h)
    out = []
    for j in range(h):
        out.append([[Fr(1) if j == 0 else Fr(0), sign * c[j]], [Fr(0), Fr(1) if j == 0 else Fr(0)]])
    return out
def mul(Mt, V, h):                  # matrix series times vector series, truncated at h
    out = [[Fr(0), Fr(0)] for _ in range(h)]
    for i, M in enumerate(Mt[:h]):
        for j, v in enumerate(V):
            if i + j < h:
                out[i + j][0] += M[0][0] * v[0] + M[0][1] * v[1]
                out[i + j][1] += M[1][0] * v[0] + M[1][1] * v[1]
    return out
def shift(V, a, b, h):              # poly in (z-a) -> powers of (z-b), truncated at h
    d = a - b; n = len(V)           # (z-a)^j = ((z-b) - d)^j
    out = [[Fr(0), Fr(0)] for _ in range(h)]
    for j, v in enumerate(V):
        for m in range(min(j, h - 1) + 1):
            c = math.comb(j, m) * (-d) ** (j - m)
            out[m][0] += c * v[0]; out[m][1] += c * v[1]
    return out
def Tpq(e, p, q, D, C1):
    cols = []
    for j in range(D):
        for comp in range(2):
            P = [[Fr(0), Fr(0)] for _ in range(D)]; P[j][comp] = Fr(1)
            G = mul(frame_taylor(e, p, D, -1), P, D)          # [F^{-1}P]_{p,D}
            Gq = shift(G, p, q, C1 * D)                       # exact re-expansion
            Phi = mul(frame_taylor(e, q, C1 * D, +1), Gq, C1 * D)  # [Phi]_{q,C1 D}
            out = shift(Phi, q, p, D)                         # back to (z-p), keep D
            cols.append([x for v in out for x in v])
    return [list(r) for r in zip(*cols)]

# 1. no denominator p-q: T_pp = I exactly, even next to the puncture
e = Fr(1, 64)
allid = True
for D in (3, 6, 9):
    for p in (Fr(0), Fr(1, 2)):
        T = Tpq(e, p, p, D, 3)
        allid &= all(T[i][j] == (1 if i == j else 0) for i in range(2 * D) for j in range(2 * D))
check("1a T_pp = I exactly (D=3,6,9, p at distance 1/64 and 31/64 from the pole)", allid)
D = 6; T0 = np.array(Tpq(e, Fr(0), Fr(1, 2**30), D, 3), dtype=float)
dev = np.abs(T0 - np.eye(2 * D)).max()
check("1b continuity at coincidence: |T_{p,p+2^-30} - I| small", dev < 1e-3, "max dev %.2e" % dev)
# entries are polynomials in q for fixed p: finite differences of high order vanish
D = 3; C1 = 2; ef = Fr(100); qs = [Fr(k, 7) for k in range(0, 4 * C1 * D + 6)]
vals = [(ef - q) ** (C1 * D) * Tpq(ef, Fr(0), q, D, C1)[0][2 * D - 1] for q in qs]
deg = None
for order in range(len(vals)):
    if all(v == 0 for v in vals): deg = order - 1; break
    vals = [b - a for a, b in zip(vals, vals[1:])]
check("1c (e-q)^(C1 D) T_pq entry is a polynomial in q: the only poles are at the frame's pole, none at q=p",
      deg is not None, "degree %s" % deg)

# 2. (H8) growth: log||T|| <= C (1+s) D, linear in s (sharp)
rows = []
for sig in (2, 4, 6, 8, 10):
    s = sig * math.log(2); e = Fr(1, 2**sig)
    for D in (4, 8, 12):
        for (p, q, lab) in ((Fr(0), Fr(1), "moving->fixed"), (Fr(1), Fr(0), "fixed->moving")):
            T = np.array(Tpq(e, p, q, D, 2), dtype=float)
            L = math.log(np.linalg.norm(T, 2))
            rows.append((sig, s, D, lab, L, L / ((1 + s) * D)))
ratios = [r[5] for r in rows]
check("2a log||T_pq|| / ((1+s) D) bounded over s=2..10 bits, D=4..12, both directions",
      max(ratios) < 3.0, "max ratio %.3f (C1=2)" % max(ratios))
fm = [r for r in rows if r[3] == "fixed->moving" and r[2] == 12]
slope = (fm[-1][4] - fm[0][4]) / (fm[-1][1] - fm[0][1])
check("2b sharp in s: at D=12 fixed->moving, d log||T|| / ds ~ C1 D - 1", 0.7 * (2 * 12) < slope < 1.1 * (2 * 12),
      "slope %.2f vs C1 D = 24" % slope)
mf = [r for r in rows if r[3] == "moving->fixed" and r[2] == 12]
slope2 = (mf[-1][4] - mf[0][4]) / (mf[-1][1] - mf[0][1])
check("2c moving->fixed grows like D s (F^{-1} jet of order D at the moving vertex)", 0.7 * 12 < slope2 < 1.2 * 12,
      "slope %.2f vs D = 12" % slope2)

# 3. Cauchy on a disk of radius c|t| around the moving vertex
okc = True
for sig in (3, 7, 12):
    eps = 2.0 ** -sig; s = sig * math.log(2)
    for cfac in (0.25, 0.5):
        M = 1 / ((1 - cfac) * eps)
        for j in range(0, 40):
            aj = (j + 1) * s                           # log |coefficient| of 1/(z-eps) at 0
            bound = math.log(M) + j * (s + math.log(1 / cfac))
            okc &= aj <= bound + 1e-9
            okc &= bound <= (1 + math.log(1 / cfac)) * (1 + s) * j + 2 * (1 + s)
check("3 Cauchy: log|a_j| <= log M + j log(1/(c eps)) <= C(1+s) j + O(1)(1+s)", okc)

# 4. inertia: intermediate fiber changes cancel, endpoint change conjugates
rng = np.random.default_rng(7)
d = 4; m = 5
G = [rng.normal(size=(d, d)) for _ in range(m + 1)]; G[m] = G[0]
A = [rng.normal(size=(d, d)) for _ in range(m)]
def loop(G):
    U = np.eye(d)
    for i in range(m):
        U = U @ np.linalg.inv(G[i]) @ A[i] @ G[i + 1]
    return U
U = loop(G)
P = np.eye(d)[[2, 0, 3, 1]]
H = [G[0] @ P] + [G[i] @ rng.normal(size=(d, d)) for i in range(1, m)] + [G[0] @ P]
U2 = loop(H)
check("4a U(tau t) = P^{-1} U(t) P: middle relabelings cancel", np.allclose(U2, P.T @ U @ P))
H[m] = G[0]
check("4b control: changing only one end does not conjugate", not np.allclose(loop(H), P.T @ U @ P))

# 5. relabeling by permutations preserves Q and both experiment distances
x = rng.normal(size=6); g = np.eye(6)[rng.permutation(6)]; Ug = rng.normal(size=(6, 6))
sg = np.eye(6)[rng.permutation(6)]
Q = lambda v: float(v @ v)
c1 = abs(Q(sg @ x) - Q(x)) < 1e-12
c2 = abs(np.linalg.norm(sg @ Ug @ sg.T @ sg @ x - sg @ x) - np.linalg.norm(Ug @ x - x)) < 1e-12
gc = sg @ g @ sg.T
c3 = np.allclose(gc @ gc.T, np.eye(6))
check("5a permutation relabeling: Q, displacement and gate-permutation property kept", c1 and c2 and c3)
sh = np.eye(6); sh[0, 1] = 1
check("5b control: a unimodular shear relabeling changes Q", abs(Q(sh @ x) - Q(x)) > 1e-6)

# 6. Puiseux: y^2 = t(1+t) splits over z^2 = t with rational coefficients
N = 20
b = [Fr(1)]
for k in range(1, N):                       # (1+u)^(1/2) series
    b.append(b[-1] * (Fr(1, 2) - (k - 1)) / k)
y = [Fr(0)] * (2 * N)                        # y(z) = z (1+z^2)^(1/2)
for k in range(N):
    if 2 * k + 1 < 2 * N: y[2 * k + 1] = b[k]
y2 = [sum(y[i] * y[n - i] for i in range(n + 1)) for n in range(2 * N)]
target = [Fr(0)] * (2 * N); target[2] = Fr(1); target[4] = Fr(1)
check("6a y = z sqrt(1+z^2) solves y^2 = t(1+t), t = z^2, to order 40 over Q", y2 == target)
# y^3 = 2t over z^3 = t: leading coefficient c with c^3 = 2, no rational solution
cube_rat = any(Fr(a, bb) ** 3 == 2 for a in range(1, 40) for bb in range(1, 40))
check("6b control: y^3 = 2t needs the constant field Q(2^(1/3)) (no rational c with c^3=2)", not cube_rat)

# 7. inverse by reversed elementary steps: same norms; generic inverse would not be
Es = []
for i in range(6):
    E = np.eye(5); a, bb = rng.choice(5, 2, replace=False); E[a, bb] = rng.normal() * 30; Es.append(E)
Uf = np.linalg.multi_dot(Es); Ui = np.linalg.multi_dot([2 * np.eye(5) - E for E in reversed(Es)])
check("7a reverse loop with inverse shears inverts U", np.allclose(Uf @ Ui, np.eye(5), atol=1e-6))
nf = sum(math.log(np.linalg.norm(E, 2)) for E in Es); ni = sum(math.log(np.linalg.norm(2 * np.eye(5) - E, 2)) for E in Es)
check("7b log||U^{-1}|| <= sum of the same factor norms as U", math.log(np.linalg.norm(Ui, 2)) <= ni + 1e-9 and abs(nf - ni) < 1e-9)
K = 8; B = np.eye(K) + np.diag(np.full(K - 1, -3.0), 1)   # det 1, ||B|| ~ 4, ||B^{-1}|| ~ 3^(K-1)
check("7c control: a det-one matrix can have ||B^{-1}|| ~ ||B||^(dim-1)",
      math.log(np.linalg.norm(np.linalg.inv(B), 2)) > 2 * math.log(np.linalg.norm(B, 2)))

# 8. support point + open conditions (portmanteau direction)
mu_n = lambda n, a, b: 1.0 if a < 1 / n < b else 0.0
eps = 0.01
openlim = min(mu_n(n, -eps, eps) for n in range(200, 400))
check("8a open nbhd of the support point keeps mass along the sequence (liminf mu_n(O) >= mu(O))", openlim >= 1.0)
closed = max(1.0 if 1 / n == 0 else 0.0 for n in range(200, 400))
check("8b control: a closed condition ({0}) can lose all mass, so the conditions must be open", closed == 0.0)

print("ALL PASS" if ok_all else "SOME FAIL")
