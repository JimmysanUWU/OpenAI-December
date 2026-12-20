"""BSD Lemma 7.13 via (7.12), Section 7.6.7.
(a) eigenvalues of T = h* x^2 + (y + e x/sqrt s)^2 relative to diag(h, v) are a'/h and h*/(v a')
    up to relative O(1/v), a' = h* + e^2/s; small one independent of h.
(b) with X = diag(h*, v), Y = diag(1, v): rho^2(T,Y) - rho^2(X,Y) - rho^2(T,X) -> 2 log h* log(a'/h*)
    as v -> infinity.
(c) e^{-2} log(1 + e^2/(s h*)) = e^{-r/lambda}/s + O(e^2/S^2) with h* = e^{r/lambda}.
(d) the 'mixed difference' step = Reshetnyak quadruple inequality
    |d(Z,T)^2 - d(Z,X)^2 - d(Y,T)^2 + d(Y,X)^2| <= 2 d(Z,Y) d(X,T), valid in CAT(0) spaces:
    tested on SPD(3) with the affine-invariant metric (CAT(0)); control: l_inf metric on R^2 fails.
(e) absorbing: lam/2 rho^2(Z,Y) - lam rho(Z,Y) rho(T,X) >= -lam/2 rho^2(T,X)."""
import numpy as np
rng=np.random.default_rng(3)
def isq(A):
    w,V=np.linalg.eigh(A); return V@np.diag(w**-0.5)@V.T
def d2(A,B):
    S=isq(A); return float(np.sum(np.log(np.linalg.eigvalsh(S@B@S))**2))
ok=True
for hs in [1.5,3.0,7.0]:
  for s in [0.5,2.0]:
    e=0.3; ap=hs+e*e/s
    T=np.array([[ap,e/np.sqrt(s)],[e/np.sqrt(s),1.0]])
    for v in [1e3,1e5]:
      for h in [1.0,hs]:
        G=np.diag([h,v]); w=np.sort(np.linalg.eigvals(np.linalg.inv(G)@T).real)
        ok&=abs(w[1]/(ap/h)-1)<5/v and abs(w[0]/(hs/(v*ap))-1)<5/v
    v=1e7; X=np.diag([hs,v]); Y=np.diag([1.0,v])
    lhs=d2(Y,T)-d2(Y,X)-d2(X,T); rhs=2*np.log(hs)*np.log(ap/hs)
    ok&=abs(lhs-rhs)<1e-4
# (c)
for r,lam in [(1,1.0),(2,0.7),(3,2.0)]:
    hs=np.exp(r/lam)
    for s in [0.1,1,10]:
      for e in [1e-2,1e-3]:
        val=np.log1p(e*e/(s*hs))/e**2; lead=np.exp(-r/lam)/s
        ok&=abs(val-lead)<=1.0*e*e/s**2
# (d) SPD(3)
def spd():
    G=rng.normal(size=(3,3)); return G@G.T+0.2*np.eye(3)
worst=-1e9
for _ in range(3000):
    Z,T,X,Y=spd(),spd(),spd(),spd()
    q=abs(d2(Z,T)-d2(Z,X)-d2(Y,T)+d2(Y,X)); b=2*np.sqrt(d2(Z,Y)*d2(X,T))
    worst=max(worst,q-b)
ok&=worst<1e-8
viol=0
for _ in range(3000):
    Z,T,X,Y=(rng.normal(size=2) for _ in range(4))
    di=lambda a,b: np.max(np.abs(a-b))
    q=abs(di(Z,T)**2-di(Z,X)**2-di(Y,T)**2+di(Y,X)**2); b=2*di(Z,Y)*di(X,T)
    viol+=q>b+1e-12
ok&=viol>0
# (e)
for _ in range(1000):
    a,b,lam=abs(rng.normal(size=3))
    ok&=lam/2*a*a-lam*a*b>=-lam/2*b*b-1e-12
print(f"Reshetnyak on SPD(3): max(lhs-rhs)={worst:.2e} (<=0); l_inf control violations {viol}/3000")
print("PASS" if ok else "FAIL")
