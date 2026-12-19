"""Proves-too-much test of ASHI Theorem 2.1 through its own corollary (Equation (3.6), 'W-scalar'):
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
def check_cross_formula():
    # numerical check of the cross-integral closed form for one pair (independent of the paper)
    from scipy import integrate
    l1,h1,l2,h2 = 0.2,0.35,0.5,0.9
    num,_ = integrate.dblquad(lambda y,x: 1/abs(x-y), l1,h1, lambda x:l2, lambda x:h2)
    cf = F(h2-l1)-F(l2-l1)-F(h2-h1)+F(l2-h1)
    return abs(num-cf) < 1e-8
print("cross-integral closed form:", "PASS" if check_cross_formula() else "FAIL")
# single interval [1,T): closed form margin
def single(T):
    q = 1/T
    Lam_sum = 0.0
    for p in primes_upto(int(T)):
        p = int(p); pj = p
        while pj < T:
            Lam_sum += math.log(p)*(1/pj - q); pj *= p
    lhs = Lam_sum - (1-q)*math.log(T)
    rhs = -0.5*F(q) - 0.5*F(1-q) - 0.5*G0*(1-q) - 0.25*(F(2)-2*F(1+q)+F(2*q))
    return rhs - lhs
def primes_upto(n):
    if n < 2: return []
    s = np.ones(n+1,bool); s[:2]=False
    for i in range(2,int(n**0.5)+1):
        if s[i]: s[i*i::i]=False
    return list(np.nonzero(s)[0])
# scan single intervals
worst = (1e9, None)
for T in list(np.linspace(1.01, 50, 2000)) + list(np.geomspace(50, 2e5, 400)):
    m = single(T)
    if m < worst[0]: worst = (m, T)
print(f"single interval [1,T): min margin {worst[0]:.6f} at T={worst[1]:.4f}  ->", "PASS (Q>=0)" if worst[0] >= 0 else "FAIL (Q<0: refutes Thm 2.1)")
# matrix test agrees with single-interval closed form
T = 7.3; edges = np.geomspace(1/T, 1, 41)
Qm = Qmatrix(edges); x = np.ones(len(edges)-1)
print("matrix form vs closed form at T=7.3:", "PASS" if abs(x@Qm@x - single(T)) < 1e-9 else f"FAIL {x@Qm@x} vs {single(T)}")
# copositivity search: minimize x^T Q x on the simplex for several supports
results = []
for T in [2, 3, 5, 8, 13, 30, 60, 120]:
    for K in [24, 48]:
        edges = np.geomspace(1/T, 1, K+1)
        Qm = Qmatrix(edges)
        best = 1e9
        rng = np.random.default_rng(K*1000+int(T))
        for trial in range(30):
            x0 = rng.random(K); x0 /= x0.sum()
            wts = edges[1:]-edges[:-1]
            fun = lambda x: x@Qm@x / (x@(wts*x) + 1e-300)   # Q relative to int f^2
            res = minimize(fun, x0, method='L-BFGS-B', bounds=[(0,None)]*K)
            best = min(best, res.fun)
        ev = np.linalg.eigvalsh(Qm)
        results.append((T,K,best,ev[0]))
        print(f"T={T:>4} K={K}: min over nonneg f of Q/int f^2 = {best:.6e}; min eigenvalue (all signs) = {ev[0]:.4e}")
mn = min(r[2] for r in results)
print("copositivity on tested supports:", "PASS (no nonnegative profile with Q<0 found)" if mn > -1e-9 else "FAIL: nonnegative profile with Q<0 found")
