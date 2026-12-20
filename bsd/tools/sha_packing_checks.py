"""Sha paper §4 packing theorem (Thm 4.2/4.4, Example 4.3), also used by BSD Thm 14.26.
(a) Example 4.3 numbers: in the pair law of two distinct line flags the scores are opposite, so with
    R = (1-x)D_0, F_i = x D_i: d(R,F_i) = 1, d(F_i,F_i') = 2x; the Hölder step
    E e^{xJ - (1-x)D0} <= (E e^J)^x (E e^{-D0})^{1-x} on random joint laws; cosh w <= e^{w^2/2}.
(b) join tail subadditivity: |A[t] + B[t]| <= |A[t]| + |B[t]| gives E e^{A v B} <= E e^A + E e^B (checked in a
    real subspace lattice: random flags in R^n, normalised dimension).
(c) classical Gaussian case: log E e^{sqrt(B) max_i <G, v_i - u>} - B/2 -> log N as B grows for distinct unit
    displacements, so classical families need H >= log N and the theorem is trivial for them; the bound has content
    only for non-classical (subspace) families, as the paper says."""
import numpy as np, math
rng=np.random.default_rng(4); ok=True
# (a)
for x in [0.0,0.3,0.7,1.0]:
    vals=[(1,-1),(-1,1)]          # (D0, Di) in their pair law
    dR=math.sqrt(np.mean([((1-x)*a - x*b)**2 for a,b in vals]))
    vals2=[(1,-1),(-1,1)]         # (Di, Di')
    dF=math.sqrt(np.mean([(x*a - x*b)**2 for a,b in vals2]))
    ok&= abs(dR-1)<1e-12 and abs(dF-2*x)<1e-12
for _ in range(300):
    X=rng.normal(size=1000)*rng.uniform(0.2,2); Y=0.5*X+rng.normal(size=1000); x=rng.uniform(0.01,0.99)
    lhs=np.mean(np.exp(x*X-(1-x)*Y)); rhs=np.mean(np.exp(X))**x*np.mean(np.exp(-Y))**(1-x)
    ok&= lhs<=rhs*(1+1e-12)
ok&= all(math.cosh(w)<=math.exp(w*w/2) for w in np.linspace(-6,6,1001))
# (b) subspace flags in R^n: a flag = nested subspaces V_t (upper cuts), score tail |V_t| = dim/n
n=12
def randflag():
    Q,_=np.linalg.qr(rng.normal(size=(n,n))); ks=sorted(rng.choice(range(n+1),size=3,replace=False))
    ts=sorted(rng.normal(size=3))[::-1]   # decreasing thresholds for increasing cuts
    return [(t,Q[:,:k]) for t,k in zip(ts,ks)]
def tail(fl,t):  # largest cut with threshold >= t
    best=np.zeros((n,0))
    for th,V in fl:
        if th>=t and V.shape[1]>best.shape[1]: best=V
    return best
def rank(M): return 0 if M.shape[1]==0 else np.linalg.matrix_rank(M,tol=1e-9)
for _ in range(200):
    A,B=randflag(),randflag()
    for t in np.linspace(-3,3,13):
        a=tail(A,t); b=tail(B,t)
        ok&= rank(np.hstack([a,b]))<=rank(a)+rank(b)
# (c)
for N in [2,5,20]:
    d=8; V=rng.normal(size=(N,d)); V/=np.linalg.norm(V,axis=1,keepdims=True)
    G=rng.normal(size=(200000,d)); Bs=[1.0,9.0,36.0,100.0]; est=[]
    for Bv in Bs:
        t=math.sqrt(Bv)
        # Cameron-Martin: E e^{tM} = e^{t^2/2} sum_i P(i = argmax_k <G + t v_i, v_k>)
        S=0.0
        for i in range(N):
            S+=np.mean(np.argmax((G+t*V[i])@V.T,axis=1)==i)
        est.append(math.log(S))
    ok&= est[-1] > math.log(N)-0.05 and est[-1] <= math.log(N)+1e-9 and est[0] < est[-1]
    print(f"N={N}: log E e^(J-R) - B/2 at B=1,9,36,100: {[round(e,3) for e in est]}  (log N = {math.log(N):.3f})")
print("PASS" if ok else "FAIL")
