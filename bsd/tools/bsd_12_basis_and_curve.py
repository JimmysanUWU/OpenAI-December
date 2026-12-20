"""Round 151: BSD §§12.9, 12.11-12.12 (Lemma 12.12 nearest clear cuts, division of marks, Lemma 12.17 diagonal
condition and semistability, Lemma 12.18 changing the curve): the width inequalities and lattice facts.
Needs sympy.

Checks:
 1. Lemma 12.12 in F_2^4 lattices with degree d(Y) = -sum c_j |Y:F_j| (clear = degree 0): L_n = min_Y
    [rho(X,Y) - n d(Y)] equals |X| - n max_Y (d(Y) - |Y|/n + 2|X n Y|/n), increases with n, and reaches the
    distance from X to the nearest clear cut, which is attained.
 2. Lemma 12.17: (1 + 1/eps)(x - y)^2 + eps y^2 - (x^2 - y^2) = eps^-1 (x - y - eps y)^2 (symbolic).
 3. Lemma 12.18 widths (as quadratic forms in old marks z, test marks u, v; x a linear form in z):
    D0 + x^2 - u^2/2 = (2x - u)^2/2 with D0 = (x - u)^2; W_t = U + c(v^2 - u^2) + t D0 dominates the block width
    U - t x^2 + (t/2 - c)u^2 + c v^2; with c = t/4, U = t(x^2 + I), W_t >= (t/4) I_all; and for 0 < eps < t,
    W_t - (U - eps x^2 + c(v^2 - u^2) + eps u^2/2) = (t - eps)(x - u)^2 + eps (2x - u)^2/2 (symbolic and as PSD
    matrices for random x).
"""
import itertools, random
import numpy as np
import sympy as sp
random.seed(151); rng = np.random.default_rng(151)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1

def span(vs):
    S = {0}
    for v in vs: S |= {s ^ v for s in S}
    return frozenset(S)
def dim(S): return len(S).bit_length() - 1
plus = lambda A, B: span(list(A) + list(B))
subs = set()
for k in range(5):
    for vs in itertools.combinations(range(1, 16), k): subs.add(span(vs))
subs = list(subs)
loss = lambda U, Y: dim(U) - dim(U & Y)
rho = lambda X, Y: dim(plus(X, Y)) - dim(X & Y)

ok = True; cnt = 0
for trial in range(150):
    Fs = random.sample(subs, random.randint(1, 3)); c = [random.uniform(0.2, 3) for _ in Fs]
    d = lambda Y: -sum(cj*loss(Y, F) for cj, F in zip(c, Fs))
    clear = [Y for Y in subs if abs(d(Y)) < 1e-12]
    for X in random.sample(subs, 4):
        L = min(rho(X, Y) for Y in clear)
        Ls = []
        for n in (1, 2, 4, 8, 16, 64, 256):
            Ln = min(rho(X, Y) - n*d(Y) for Y in subs)
            alt = dim(X) - n*max(d(Y) - dim(Y)/n + 2*dim(X & Y)/n for Y in subs)
            ok &= abs(Ln - alt) < 1e-9 and Ln <= L + 1e-12
            Ls.append(Ln)
        ok &= all(Ls[i] <= Ls[i + 1] + 1e-12 for i in range(len(Ls) - 1)) and abs(Ls[-1] - L) < 1e-9
        cnt += 1
report("Lemma 12.12: L_n formula, L_n increasing, limit = distance to the nearest clear cut (%d cases)" % cnt, ok)

x, y, eps, u, v, t, c = sp.symbols("x y epsilon u v t c")
ok = sp.expand((1 + 1/eps)*(x - y)**2 + eps*y**2 - (x**2 - y**2) - (x - y - eps*y)**2/eps) == 0
report("Lemma 12.17: dominating difference is eps^-1 (x - y - eps y)^2", ok)

D0 = (x - u)**2
ok = sp.expand(D0 + x**2 - u**2/2 - (2*x - u)**2/2) == 0
Ufree = sp.symbols("U")
Wt = Ufree + c*(v**2 - u**2) + t*D0
lower = Ufree - t*x**2 + (t/2 - c)*u**2 + c*v**2
ok &= sp.expand(Wt - lower - t*(2*x - u)**2/2) == 0
dom = Ufree - eps*x**2 + c*(v**2 - u**2) + eps*u**2/2
ok &= sp.expand(Wt - dom - ((t - eps)*(x - u)**2 + eps*(2*x - u)**2/2)) == 0
# matrices: variables (z_1..z_m, u, v); x = a.z
okm = True
for trial in range(300):
    m = rng.integers(1, 5); a = rng.standard_normal(m); tt = rng.uniform(0.01, 5); n = m + 2
    xv = np.concatenate([a, [0, 0]]); uv = np.zeros(n); uv[m] = 1; vv = np.zeros(n); vv[m + 1] = 1
    sq = lambda w: np.outer(w, w)
    I_old = np.diag(np.concatenate([np.ones(m), [0, 0]]))
    U = tt*(sq(xv) + I_old); cc = tt/4
    W = U + cc*(sq(vv) - sq(uv)) + tt*sq(xv - uv)
    okm &= np.linalg.eigvalsh(W - (tt/4)*np.eye(n)).min() > -1e-9
    e = rng.uniform(0, tt)
    okm &= np.linalg.eigvalsh(W - (U - e*sq(xv) + cc*(sq(vv) - sq(uv)) + e*sq(uv)/2)).min() > -1e-9
report("Lemma 12.18 widths: (2x-u)^2/2 identity, block lower bound, W_t >= (t/4)I_all for c = t/4, "
       "U = t(x^2 + I), and the dominating block width for 0 < eps < t", ok and okm)

print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
