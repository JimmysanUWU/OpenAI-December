# Round 9 adversarial checks on AC §F5-F6 (phase-test lower bound, exit estimate, knot entropy). Own code, numpy only.
import math, random
import numpy as np
rs=np.random.default_rng(11); random.seed(11)
ok=True
def rep(name,cond,extra=''):
    global ok
    ok&=bool(cond); print(('PASS' if cond else 'FAIL'),name,extra)

# 1. frequency list 2 pi i m/k, -K/2<m<K/2 twice, endpoints once: symmetric, bounded, every residue mod K exactly twice,
#    and exp(k w j/K) = exp(2 pi i m j /K)
good=True
for K in [8,64,512]:
    k=K  # K ~ k
    ms=[m for m in range(-K//2+1,K//2) for _ in (0,1)]+[-K//2,K//2]
    res=[m%K for m in ms]; cnt=np.bincount(res,minlength=K)
    good&= (cnt==2).all() and sorted(ms)==sorted(-m for m in ms) and len(ms)==2*K
    good&= max(abs(2*math.pi*m/k) for m in ms)<=math.pi*K/k+1e-12
    j=random.randrange(K); m=random.choice(ms)
    good&= abs(np.exp(k*(2j*math.pi*m/k)*(j/K))-np.exp(2j*math.pi*m*j/K))<1e-9
rep("ghost frequency list: symmetric, bounded by pi K/k, each residue mod K twice, gives the characters of Z/K",good)
# Fourier transform turns multiplication by exp(2 pi i m j/K) into translation by j
K=16; F=np.exp(-2j*np.pi*np.outer(range(K),range(K))/K)/math.sqrt(K)
good=True
for j in range(K):
    Dg=np.diag(np.exp(2j*np.pi*np.arange(K)*j/K)); S=np.roll(np.eye(K),j,axis=0)
    good&=np.allclose(F.conj().T@Dg@F, S) or np.allclose(F@Dg@F.conj().T,S)
rep("Fourier conjugation turns the phase exp(2 pi i m j/K) into translation by j on Z/K",good)

# 2. subadditivity chain: for independent J0, T0 on Z/K: H(J0)+H(T0)=H(J0,T0) <= H(J0+T0)+H(T0)
def H(p): p=p[p>0]; return -(p*np.log(p)).sum()
good=True
for t in range(2000):
    K=random.randint(2,30); a=rs.dirichlet(np.ones(K)*random.choice([0.1,1,10])); b=rs.dirichlet(np.ones(K)*random.choice([0.1,1,10]))
    s=np.array([sum(a[i]*b[(x-i)%K] for i in range(K)) for x in range(K)])
    good&= H(a)+H(b)<=H(s)+H(b)+1e-12
rep("H(J0) <= H(J0+T0) for independent J0, T0 on Z/K (2000 random laws)",good)

# 3. CAT(0)/Euclidean midpoint: d(m,p)^2 = (d(a,p)^2+d(b,p)^2)/2 - d(a,b)^2/4 ; with both <= S+o and midpoint >= S-o, d(a,b)^2 = o
good=True
for t in range(1000):
    n=random.randint(1,8); a,b,p=rs.normal(size=(3,n)); m=(a+b)/2
    good&= abs(np.sum((m-p)**2)-(np.sum((a-p)**2)+np.sum((b-p)**2))/2+np.sum((a-b)**2)/4)<1e-9
rep("midpoint identity (CAT(0) inequality is equality in Euclidean space)",good)

# 4. exit estimate ingredients: annulus formula and survival
good=True
for k in [10,100,1000]:
    for C in [0.5,1,2]:
        for d0 in [0.5,0.8]:
            pr=math.log(2)/(math.log(2*d0)+C*k)
            good&= pr*k>=0.5*math.log(2)/(C+1)   # >= c/k with c uniform
            for A in [1,3,10]:
                surv=(1-pr)**math.ceil(A*k)
                good&= surv<=math.exp(-0.5*math.log(2)/(C+1)*A)+1e-15
rep("annulus formula gives hit probability >= c/k per 3d0-step, survival through Ak steps <= e^{-cA}",good)
# Azuma threshold: P(max > t) <= 2 exp(-t^2/(2 n s^2)) with n=Ak, s=3d0, t=(C1 A sqrt k - 3d0)/sqrt2
d0=0.8; C1=20
vals=[]
for k in [10,100,10000]:
    for A in [1,2,5,10]:
        n=math.ceil(A*k); t=(C1*A*math.sqrt(k)-3*d0)/math.sqrt(2)
        vals.append(-math.log(4*2*math.exp(-t*t/(2*n*(3*d0)**2)))/A)
rep("maximal Azuma bound at threshold (C1 A sqrt k - 3d0)/sqrt2 decays like e^{-cA} uniformly in k", min(vals)>1, f"min rate {min(vals):.2f}")
# simulation at small k: Brownian motion in the plane with holes of radius e^{-Ck} about Z^2
def sim(k,C=0.5,paths=1500,dt=0.002):
    rho=math.exp(-C*k); x=rs.uniform(0,1,(paths,2)); x0=x.copy(); alive=np.ones(paths,bool); D=np.zeros(paths)
    for it in range(400000):
        idx=np.where(alive)[0]
        if len(idx)==0: break
        x[idx]+=rs.normal(0,math.sqrt(dt),(len(idx),2))
        D[idx]=np.maximum(D[idx],np.linalg.norm(x[idx]-x0[idx],axis=1))
        hit=np.linalg.norm(x[idx]-np.round(x[idx]),axis=1)<rho
        alive[idx[hit]]=False
    return D/math.sqrt(k), alive.sum()
rows=[]
for k in [2,4,6]:
    Ds,left=sim(k)
    rows.append((k,left,[(Ds>A).mean() for A in [1,2,3,4]]))
print("   sim P(D*/sqrt k > A), A=1..4:",[(k,left,[round(p,3) for p in ps]) for k,left,ps in rows])
good=all(left==0 for _,left,_ in rows) and all(ps[3]<=ps[1]**1.5+0.01 for _,_,ps in rows)
spread=max(r[2][1] for r in rows)-min(r[2][1] for r in rows)
rep("simulated exit (small k sanity check only): every path stops and D*/sqrt k has fast-decaying tails", good and spread<0.15, f"spread at A=2: {spread:.3f}")

# 5. knot entropy: log sum_{j in Z^2} e^{-|j|^2/k} + E|j|^2/k <= log k + O(1) when E|j|^2 = O(k)
good=True; worst=-1e9
for k in [1,10,100,1000,10000]:
    M=int(10*math.sqrt(k))+5; r=np.arange(-M,M+1); s1=np.exp(-r**2/k).sum(); Z=s1*s1
    for c2 in [0.1,1,10]:
        val=math.log(Z)+c2   # E|j|^2 = c2 k
        worst=max(worst,val-math.log(k))
    good&= abs(Z/(math.pi*k)-1)<0.5 or k<10
rep("sum_{Z^2} e^{-|j|^2/k} ~ pi k, so the knot entropy is <= log k + O(1)",good, f"max (bound - log k) = {worst:.2f} for E|j|^2 <= 10k")

# 6. truncation |z - z_R| <= 2*2^{-R} for z = x + i y with x,y truncated at depth R; R = ceil(4k) gives e^{-ak}, a = 4 log 2
good=True
for t in range(10000):
    R=random.randint(1,30); x=random.random(); y=random.random()
    xr=math.floor(x*2**R)/2**R; yr=math.floor(y*2**R)/2**R
    good&= abs(complex(x-xr,y-yr))<=2*2**-R
rep("|z - z_R| <= 2 * 2^{-R}; at R = ceil(4k) this is <= 2 e^{-(4 log 2) k}",good)
print("ALL PASS" if ok else "SOME FAIL")
