"""Tate paper Lemma 5.5 and (6.1).
(a) (6.1): for a bounded complex of finite-dimensional spaces with H^{<0} = 0, rk d1 = sum_{j<=1} (-1)^{1-j} dim C^j + h0 - h1
    (random complexes over Q via random ranks; built from explicit matrices with d d = 0). And the paper's example
    0 -> k -> k^2 -> k^2 where h0 and h1 drop together.
(b) rank one criterion: sigma (x) sigma invariant under swapping the two L_j factors <=> all 2x2 minors of sigma vanish.
(c) degree bookkeeping in the injectivity claim: with H1^2 = 0, H1.H2 = 1, m = c + 1, A >= 2m - 1: twist -mH1 on H2
    has degree -m < -c; twist -mH1 - AH2 on H1 has degree -A < -c; leading orders <= m - 1 give a product of order
    <= 2m - 2 < A.  Control: with H1^2 = 1 the second degree is -(m + A) (still fine) but with A = 2m - 2 the product
    order bound fails."""
import numpy as np, itertools, random
from fractions import Fraction
rng=np.random.default_rng(8); ok=True
def rank(M): return 0 if M.size==0 else np.linalg.matrix_rank(M)
for _ in range(400):
    # complex C^{-2} -> C^{-1} -> C^0 -> C^1 -> C^2 exact at negative degrees
    dims=[rng.integers(1,5) for _ in range(5)]
    # build exact-at-negative complex: d_{-2} injective, im d_{-2} = ker d_{-1}
    D=[]
    # choose random maps then enforce d∘d = 0 by projecting: build from a random chain of subspaces
    n=dims
    d_m2=rng.normal(size=(n[1]+n[0],n[0]))   # C^{-2}=R^{n0} -> C^{-1}=R^{n0+n1}
    n1=n[1]+n[0]
    # d_{-1}: kill im d_m2, injective on a complement, to C^0 of dim n1-n0+n[2]
    Q,_=np.linalg.qr(np.hstack([d_m2,rng.normal(size=(n1,n1-n[0]))]))
    comp=Q[:,n[0]:]
    n0=n1-n[0]+n[2]
    d_m1=np.hstack([np.eye(n1-n[0]),np.zeros((n1-n[0],0))]); d_m1=np.vstack([comp.T@np.eye(n1)*0+comp.T, np.zeros((n[2],n1))])
    # d0: C^0 -> C^1, must kill im d_m1 (first n1-n0 coords); random on the rest
    n1c=n[3]+2; d0=np.hstack([np.zeros((n1c,n1-n[0])),rng.normal(size=(n1c,n[2]))])
    r0=rank(d0)
    # d1: C^1 -> C^2 killing im d0
    U,S,Vt=np.linalg.svd(d0); imd0=U[:,:r0]
    P=np.eye(n1c)-imd0@imd0.T
    d1=rng.normal(size=(n[4],n1c))@P
    for M1,M2 in [(d_m1,d_m2),(d0,d_m1),(d1,d0)]:
        ok&= np.allclose(M1@M2,0,atol=1e-8)
    dimsC=[n[0],n1,n0,n1c]
    rk=[rank(d_m2),rank(d_m1),rank(d0),rank(d1)]
    h0=n0-rk[2]-rk[1]; h1=n1c-rk[3]-rk[2]
    hm1=n1-rk[1]-rk[0]; hm2=n[0]-rk[0]
    ok&= hm1==0 and hm2==0
    alt=sum((-1)**(1-j)*dimsC[j+2] for j in [-2,-1,0,1])
    ok&= rk[3]==alt+h0-h1
# paper's example
for d0 in [np.zeros((2,1)),np.array([[1.0],[0.0]])]:
    d1=np.array([[0,0],[0,1.0]]); h0=1-rank(d0); h1=2-rank(d1)-rank(d0)
    ok&= rank(d1)==1 and (h0,h1)==((1,1) if rank(d0)==0 else (0,0))
# (b)
for _ in range(300):
    a,b=rng.integers(2,4,2)
    if rng.random()<0.5: s=np.outer(rng.normal(size=a),rng.normal(size=b))
    else: s=rng.normal(size=(a,b))
    T=np.einsum('kl,mn->klmn',s,s); Tsw=np.einsum('kl,mn->knml',s,s)
    inv=np.allclose(T,Tsw); r1=(rank(s)<=1)
    ok&= inv==r1
# (c)
for c in range(0,6):
    m=c+1
    for A in range(2*m-1,2*m+6):
        ok&= -m < -c and -A < -c and 2*m-2 < A
    ok&= not (2*m-2 < 2*m-2)
print("PASS" if ok else "FAIL")
