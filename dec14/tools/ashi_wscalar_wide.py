"""Wide-support extension of ashi_wscalar_test.py (same quadratic form Q).
Original docstring: Proves-too-much test of ASHI Theorem 2.1 through its own corollary (Equation (3.6), 'W-scalar'):
for every nonnegative compactly supported step profile a,
    Q(a) := A_real(a) + B(a) R(a) - sum_p C_p^0(a)  >= 0,
where A_real = C_P + D_P with constant totally real mark (eps=+1, eta=-1).
ASHI derives this from Theorem 2.1 applied to two coordinate lines, so a profile with Q < 0 refutes Theorem 2.1.
In reciprocal frequency s = 1/z, with f(s) = a(1/s):
  R = int f ds,  B = int f ds/s,  sum_p C_p^0 = sum_n Lambda(n) int f(s) f(n s) ds,
  C_P = -(Gamma0/2) int f^2 + (1/2) sum_I a_I^2 [F(h)-F(l)-F(h-l)] - (1/2) sum_{I!=J} a_I a_J int int ds ds'/|s-s'|,
  D_P = -(1/4) int int f(s) f(s')/(s+s') ds ds'   (eta = -1),   F(t) = t log t.
We build Q as an exact quadratic form on cell values and minimize over the nonnegative orthant."""
import numpy as np, math, sys
from scipy.optimize import minimize
G0 = 0.5772156649015329 + math.log(2*math.pi)
def F(t): return 0.0 if t <= 0 else t*math.log(t)
def mangoldt(N):
    L = np.zeros(N+1)
    sieve = np.ones(N+1, bool); sieve[:2] = False
    for p in range(2, N+1):
        if sieve[p]:
            sieve[p*p::p] = False
            q = p
            while q <= N:
                L[q] = math.log(p); q *= p
    return L
def Qmatrix(edges):
    """edges: increasing s-values s_0 < ... < s_K in (0,1]; cell k = [s_k, s_{k+1}]"""
    K = len(edges)-1; l = edges[:-1]; h = edges[1:]
    Q = np.zeros((K,K))
    # C_P
    for j in range(K):
        Q[j,j] += -G0/2*(h[j]-l[j]) + 0.5*(F(h[j])-F(l[j])-F(h[j]-l[j]))
        for k in range(j+1,K):
            # cells j<k disjoint or touching, l[k] >= h[j]
            I = F(h[k]-l[j]) - F(l[k]-l[j]) - F(h[k]-h[j]) + F(l[k]-h[j])
            Q[j,k] += -0.5*I/2*2/2; Q[k,j] += -0.5*I/2*2/2
    # D_P with eta=-1
    for j in range(K):
        for k in range(K):
            Q[j,k] += -0.25*(F(h[j]+h[k]) - F(h[j]+l[k]) - F(l[j]+h[k]) + F(l[j]+l[k]))
    # B R  (symmetrized)
    Rv = h-l; Bv = np.log(h/l)
    Q += 0.5*(np.outer(Bv,Rv)+np.outer(Rv,Bv))
    # prime sum: sum_n Lambda(n) |cell_j ∩ cell_k / n|, symmetrized
    smin = edges[0]; N = int(math.floor(1/smin))+1
    Lam = mangoldt(N)
    P = np.zeros((K,K))
    for n in range(2, N+1):
        if Lam[n] == 0: continue
        # cell_k / n = [l_k/n, h_k/n]
        for k in range(K):
            a, b = l[k]/n, h[k]/n
            if b <= smin: continue
            # overlap with each cell j
            js = np.searchsorted(h, a, side='right'); 
            for j in range(js, K):
                if l[j] >= b: break
                ov = min(b,h[j]) - max(a,l[j])
                if ov > 0: P[j,k] += Lam[n]*ov
    Q -= 0.5*(P+P.T)
    return Q

# Wider supports than ashi_wscalar_test.py (which stopped at T=120): T up to 10^4,
# log-spaced cells plus cells refined near reciprocals of small prime powers
# (where the prime sum jumps), minimized over the nonnegative orthant.
import itertools
res = []
for T, K in [(300, 48), (1000, 64), (3000, 64), (10000, 72)]:
    base = list(np.geomspace(1/T, 1, K+1))
    extra = []
    for n in [2, 3, 4, 5, 7, 8, 9]:
        for eps in (0.97, 1.03):
            v = eps/n
            if 1/T < v < 1: extra.append(v)
    edges = np.array(sorted(set(base + extra)))
    Qm = Qmatrix(edges)
    Kc = len(edges)-1
    wts = edges[1:]-edges[:-1]
    best = 1e9
    rng = np.random.default_rng(T)
    for trial in range(40):
        x0 = rng.random(Kc) * (rng.random(Kc) < 0.5)
        if x0.sum() == 0: x0[0] = 1
        fun = lambda x: x@Qm@x / (x@(wts*x) + 1e-300)
        r = minimize(fun, x0, method='L-BFGS-B', bounds=[(0,None)]*Kc)
        best = min(best, r.fun)
    ev = np.linalg.eigvalsh(Qm)[0]
    res.append(best)
    print(f"T={T:>6} cells={Kc}: min over nonneg f of Q/int f^2 = {best:.6e}; min eigenvalue = {ev:.4e}", flush=True)
print("wide copositivity:", "PASS (no nonnegative profile with Q<0 found)" if min(res) > -1e-9 else "FAIL: nonnegative profile with Q<0")
