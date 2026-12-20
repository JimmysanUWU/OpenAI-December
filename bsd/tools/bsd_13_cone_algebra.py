"""Round 125: BSD Ch. 13, the algebra of Sections 13.1, 13.2 and 13.5.

Checks:
  - Example 13.5: a1 c1 (e - Lu)_+/H1(nu) = (e - Lu)_+ (nu a1 + c1)/nu with H(nu) = (1/(nu a) + 1/c)^{-1};
  - (13.2) e < (1/4) min_i (1/(nu_- a_i) + 1/c_i)^{-1} gives e < H_i(nu) for every nu >= nu_- (H_i increasing);
  - (13.4): 1/g - 1/a < nu_-(1/c - 1/(c + delta)) is equivalent to H(nu_-; g, c + delta) > H(nu_-; a, c), and then
    the same holds for all nu >= nu_-;
  - Thm 13.6(5): prod_i n_i (g_i + h_i')(c_i + delta_i)/(a_i c_i) <= 2 when g_i/h_i' and delta_i/c_i <= .3/d
    (sup over n_i >= 2, worst case (1 + .3/d)^{2d} <= e^{0.6} < 2); control: ratios 1 allow values near 4;
  - Def 13.8: any Q = [[A, B], [B^T, C]] with A > A0 dominates a grid width diag(A0 + eps, -M) for M large;
  - Section 13.5: J = h(p + v/h)^2 adds h p^2, v^2/h and p v^T; in coordinates (p, v/h) the widths P = 5hp^2,
    V = 5v^2/h give P + V - 2J = h[[3, -2], [-2, 3]] > 0 and P + V - J > 0; steps of 5 in sigma and theta;
  - Def 13.20 in a toy model (filtered real vector spaces, integral = filtration-preserving, call
    C_u(X) = sup_Y d(Y) + u|Y| = sum (lambda + u)_+): defects are >= 0 and d(g) <= d(gf) <= d(f) + d(g);
    the toy model has strictly positive defects, so the inequalities are not vacuous.
"""
import itertools, math
import numpy as np
rng = np.random.default_rng(125)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)
def H(nu, a, c): return 1/(1/(nu*a) + 1/c)

good = True
for _ in range(500):
    a, c, nu, e, L, u = rng.uniform(.1, 3), rng.uniform(.1, 3), rng.uniform(.2, 5), rng.uniform(0, 1), rng.uniform(0, 3), rng.uniform(0, .5)
    good &= abs(a*c*max(e - L*u, 0)/H(nu, a, c) - max(e - L*u, 0)*(nu*a + c)/nu) < 1e-9
check(good, "Example 13.5: the cone's rank density is (e - Lu)_+ (nu a + c)/nu, linear in each width")

good = True
for _ in range(300):
    d = rng.integers(1, 5); a = rng.uniform(.1, 3, d); c = rng.uniform(.1, 3, d); nm = rng.uniform(.2, 3)
    e = 0.999*0.25*min(1/(1/(nm*a) + 1/c))
    for nu in np.linspace(nm, nm*20, 30): good &= all(e < H(nu, a, c))
check(good, "(13.2) gives e < H_i(nu) for all nu >= nu_- (H_i increasing in nu), with a factor 4 to spare")

good = True
for _ in range(2000):
    g, a, c, de, nm = rng.uniform(.1, 2), 0, rng.uniform(.1, 2), rng.uniform(.01, 2), rng.uniform(.2, 3)
    a = g + rng.uniform(.01, 3)
    cond = 1/g - 1/a < nm*(1/c - 1/(c + de)); comp = H(nm, g, c + de) > H(nm, a, c)
    good &= cond == comp
    if cond:
        good &= all(H(nu, g, c + de) > H(nu, a, c) for nu in np.linspace(nm, 30*nm, 25))
check(good, "(13.4) <=> H(nu_-; g, c + delta) > H(nu_-; a, c), and then for every nu >= nu_-")

def prod_factor(rho, n, dc): return n*(rho + 1)/(rho + n)*(1 + dc)
good = True; worst = 0
for d in (1, 2, 3, 5, 10):
    for _ in range(3000):
        rho = rng.uniform(0, .3/d, d); dc = rng.uniform(0, .3/d, d); n = rng.integers(2, 10**6, d)
        val = np.prod([prod_factor(rho[i], n[i], dc[i]) for i in range(d)]); worst = max(worst, val); good &= val <= 2
    good &= (1 + .3/d)**(2*d) < 2
ctrl = prod_factor(1.0, 10**6, 1.0)
check(good and ctrl > 3.9, f"Thm 13.6(5): product <= 2 when g/h', delta/c <= .3/d (worst sampled {worst:.4f}, bound e^0.6 = {math.exp(.6):.4f}); control with ratios 1: {ctrl:.3f}")

good = True
for _ in range(200):
    k, l = rng.integers(1, 4), rng.integers(1, 4)
    A0 = np.diag(rng.uniform(0, 1, k)); Am = A0 + (lambda R: R@R.T + 0.05*np.eye(k))(rng.normal(size=(k, k))*.3)
    B = rng.normal(size=(k, l))*2; C = rng.normal(size=(l, l)); C = C + C.T
    Q = np.block([[Am, B], [B.T, C]]); eps = 0.5*np.linalg.eigvalsh(Am - A0).min()
    M = 1.0
    while np.linalg.eigvalsh(Q - np.diag(np.r_[np.diag(A0) + eps, -M*np.ones(l)])).min() <= 0: M *= 2
    good &= M < 1e8
check(good, "Def 13.8: Q with marker block A > A0 dominates a grid width diag(A0 + eps, -M) for M large")

h = 0.37; p = rng.normal(size=2); v = rng.normal(size=3)
J = np.block([[h*np.outer(p, p), np.outer(p, v)], [np.outer(v, p), np.outer(v, v)/h]])
w = np.r_[p, v/h]; good = np.allclose(J, h*np.outer(w, w))
Pm = 5*h*np.array([[1, 0], [0, 0]]); Vm = 5*h*np.array([[0, 0], [0, 1]]); Jm = h*np.ones((2, 2))
good &= np.allclose(Pm + Vm - 2*Jm, h*np.array([[3, -2], [-2, 3]])) and np.linalg.eigvalsh(Pm + Vm - 2*Jm).min() > 0 and np.linalg.eigvalsh(Pm + Vm - Jm).min() > 0
good &= [-10, -5, 0] == [s for s in range(-10, 1, 5)] and [10, 15, 20] == list(range(10, 21, 5))
check(good, "Section 13.5: J = h(p + v/h)^2 adds hp^2, v^2/h, pv^T; P + V - 2J = h[[3,-2],[-2,3]] > 0, P + V - J > 0; steps of 5")

# toy model: filtered spaces R^n with weights on the standard basis
def sub_weights(W, wts):
    """weights of the induced filtration on the column span of W"""
    if W.shape[1] == 0: return np.array([])
    W = np.linalg.qr(W)[0][:, :np.linalg.matrix_rank(W, tol=1e-9)]
    levels = sorted(set(wts), reverse=True); out = []; prev = 0
    for lam in levels:
        low = [i for i in range(len(wts)) if wts[i] < lam]
        dimcap = W.shape[1] - (np.linalg.matrix_rank(W[low, :], tol=1e-9) if low else 0)
        out += [lam]*(dimcap - prev); prev = dimcap
    return np.array(out)
def call(ws, u): return float(np.sum(np.maximum(np.asarray(ws) + u, 0)))
def kernel(M):
    if M.shape[0] == 0: return np.eye(M.shape[1])
    _, s, vt = np.linalg.svd(M); rk = int(np.sum(s > 1e-9)); return vt[rk:].T
def rand_map(wu, wv):
    M = rng.normal(size=(len(wv), len(wu)))
    for j in range(len(wv)):
        for i in range(len(wu)):
            if wv[j] < wu[i] or rng.random() < 0.35: M[j, i] = 0
    return M
def defect(M, wu, wv, u):
    K = kernel(M); return call(wv, u) + call(sub_weights(K, wu), u) - call(wu, u)
good = True; cnt = 0; pos = 0
for _ in range(400):
    nu_, nv, nw = rng.integers(1, 5), rng.integers(1, 5), rng.integers(1, 5)
    wu = list(rng.integers(-3, 4, nu_).astype(float)); wv = list(rng.integers(-3, 4, nv).astype(float)); ww = list(rng.integers(-3, 4, nw).astype(float))
    f = rand_map(wu, wv); g = rand_map(wv, ww); u = float(rng.integers(-3, 4)) + 0.5
    df, dg, dgf = defect(f, wu, wv, u), defect(g, wv, ww, u), defect(g@f, wu, ww, u)
    good &= df >= -1e-9 and dg >= -1e-9 and dg <= dgf + 1e-9 and dgf <= df + dg + 1e-9; cnt += 1; pos += dgf > 1e-6
check(good and pos > 50, f"Def 13.20 toy model ({cnt} random triples of filtered maps, {pos} with d(gf) > 0): d >= 0 and d(g) <= d(gf) <= d(f) + d(g)")
print("ALL PASS" if ok_all else "SOME FAIL")
