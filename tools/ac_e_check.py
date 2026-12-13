# Round 9 adversarial checks on AC §E7-E9 (one-reader parts). Own code, numpy only.
import math, random, itertools
from fractions import Fraction
random.seed(2026)
ok=True
def rep(name,cond,extra=''):
    global ok
    ok&=bool(cond); print(('PASS' if cond else 'FAIL'),name,extra)

# 1. Integer entropy bound H(Z) <= Hbin(q) + q(C + log(1+A/q)), C = log(sum_{j!=0} 1/(1+j^2))
c=sum(2/(1+j*j) for j in range(1,10**6))+2/10**6   # tail ~ 2/M
C=math.log(c)
rep("normaliser = pi coth pi - 1", abs(c-(math.pi/math.tanh(math.pi)-1))<1e-5, f"c={c:.6f} C={C:.4f}")
def H(p): return -sum(x*math.log(x) for x in p if x>0)
worst=-1e9
for trial in range(20000):
    K=random.randint(1,60)
    sup=random.sample(range(-200,201),K)
    w=[random.random()**random.choice([1,3,8]) for _ in sup]
    s=sum(w); p=[x/s for x in w]
    q=sum(pi for j,pi in zip(sup,p) if j!=0)
    A=sum(pi*j*j for j,pi in zip(sup,p))
    if q==0: continue
    hb=-q*math.log(q)-(1-q)*math.log(1-q) if q<1 else 0
    bound=hb+q*(C+math.log(1+A/q))
    worst=max(worst,H(p)-bound)
rep("H(Z) <= Hbin(q)+q(C+log(1+A/q)) on 20000 random laws", worst<=1e-12, f"max excess {worst:.3e}")
# heavy-tailed near-extremal: conditional law prop. to 1/(1+j^2) truncated
for M in [10,100,1000,10000]:
    js=[j for j in range(-M,M+1) if j]; w=[1/(1+j*j) for j in js]; s=sum(w)
    for q in [0.5,0.1,0.01]:
        p=[q*x/s for x in w]; A=sum(pi*j*j for j,pi in zip(js,p))
        hz=H(p+[1-q]); hb=-q*math.log(q)-(1-q)*math.log(1-q)
        if hz>hb+q*(C+math.log(1+A/q))+1e-12: rep("extremal family",False,f"M={M} q={q}")
rep("near-extremal family 1/(1+j^2) truncated satisfies the bound",True)

# 2. per-position entropy exponentially small: q ~ 2^{-i/2}, A bounded -> bound <= C' e^{-c i}
vals=[]
for i in range(0,80,4):
    q=min(0.5,3*2**(-i/2)); A=1.0
    b=-q*math.log(q)-(1-q)*math.log(1-q)+q*(C+math.log(1+A/q))
    vals.append((i,b))
ratios=[vals[k+1][1]/vals[k][1] for k in range(5,len(vals)-1)]
rep("coarse-label entropy bound decays geometrically in i", max(ratios)<0.5, f"ratios <= {max(ratios):.3f}")

# 3. Mean square of G(rounding) per coordinate <= 1 for orthogonal G, any n (uniform in n)
import numpy as np
rs=np.random.default_rng(1)
mx=0; maxent=0
for n in [2,8,64,256]:
    Q,_=np.linalg.qr(rs.normal(size=(n,n)))
    e=rs.uniform(-1,1,size=(200,n))
    ge=e@Q.T
    mx=max(mx,(ge**2).mean(axis=1).max()); maxent=max(maxent,np.abs(ge).max())
rep("rotated rounding error: mean square per coordinate <= 1 for n up to 256", mx<=1+1e-12, f"max mean sq {mx:.3f}, largest single entry {maxent:.2f}")

# 4. Fine labels: P(block change) <= P(disp >= delta) + P(near boundary) = O(2^{-(R+i)/2})
for R in [0,3,6]:
    for i in [0,4,8]:
        rms=2.0**(-2*R-i); side=2.0**(-R); delta=2.0**(-R-(R+i)/2)
        cheb=(rms/delta)**2; prox=2*delta/side
        tot=cheb+prox; tgt=2.0**(-(R+i)/2)
        if not tot<=3*tgt: rep("fine label",False,f"R={R} i={i}")
        # simulate
        N=200000; x=rs.uniform(0,1,N); d=rs.normal(0,rms,N)
        ch=np.floor(x/side)!=np.floor((x+d)/side)
        if ch.mean()>3*tgt+3/math.sqrt(N): rep("fine label sim",False,f"R={R} i={i} {ch.mean()}")
rep("fine-label block change probability O(2^{-(R+i)/2}) (bound and simulation)",True)
rep("R*2^{-R/2} bounded, so O(R) bits per affected copy stays e^{-ci}", max(R*2**(-R/2) for R in range(200))<1.1)

# 5. Barycenter of an orbit = projection to fixed set (Euclidean model, finite group)
for t in range(200):
    n=random.randint(2,6); x=rs.normal(size=n)
    perms=list(itertools.permutations(range(n))) if n<=5 else [tuple(rs.permutation(n)) for _ in range(500)]
    if n>5: perms=list(itertools.permutations(range(n)))
    orb=np.array([x[list(p)] for p in perms]); b=orb.mean(0)
    proj=np.full(n,x.mean())
    if np.abs(b-proj).max()>1e-9: rep("barycenter",False)
rep("Haar barycenter of a permutation orbit = projection onto fixed points",True)

# 6. Smith form of 2^p g: invariant factors divide 2^{2p}; exponents in [-p,p]
def snf_diag(M):
    M=[row[:] for row in M]; n=len(M); d=[]
    for k in range(n):
        while True:
            piv=None
            for i in range(k,n):
                for j in range(k,n):
                    if M[i][j]!=0 and (piv is None or abs(M[i][j])<abs(M[piv[0]][piv[1]])): piv=(i,j)
            if piv is None: return d+[0]*(n-k)
            i,j=piv; M[k],M[i]=M[i],M[k]
            for r in M: r[k],r[j]=r[j],r[k]
            done=True
            for i in range(k+1,n):
                qq=M[i][k]//M[k][k]
                for j in range(k,n): M[i][j]-=qq*M[k][j]
                if M[i][k]: done=False
            for j in range(k+1,n):
                qq=M[k][j]//M[k][k]
                for i in range(k,n): M[i][j]-=qq*M[i][k]
                if M[k][j]: done=False
            if done:
                bad=[(i,j) for i in range(k+1,n) for j in range(k+1,n) if M[i][j]%M[k][k]]
                if bad:
                    i,j=bad[0]
                    for jj in range(k,n): M[k][jj]+=M[i][jj]
                    continue
                d.append(abs(M[k][k])); break
    return d
def rand_unimod(m):
    U=[[int(i==j) for j in range(m)] for i in range(m)]
    for _ in range(3*m):
        i,j=random.sample(range(m),2); c=random.randint(-3,3)
        for r in range(m): U[r][j]+=c*U[r][i]
    return U
def matmul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
bad=0
for t in range(400):
    m=random.randint(2,4); p=random.randint(1,4)
    U=rand_unimod(m); V=rand_unimod(m)
    D=[[Fraction(2)**random.randint(-p,p) if i==j else Fraction(0) for j in range(m)] for i in range(m)]
    g=matmul(matmul(U,D),V)
    M=[[int(x*2**p) for x in row] for row in g]
    d=snf_diag(M)
    for x in d:
        if x==0 or (2**(2*p))%x: bad+=1
rep("invariant factors of 2^p g divide 2^{2p} (400 random dyadic g)", bad==0)

# 7. z=(A+1)+(z-A-1): both summands have modulus in [1,2A+1] for |z|<=A (complex)
worst=0
for t in range(100000):
    A=random.uniform(0,50); r=A*math.sqrt(random.random()); th=random.uniform(0,2*math.pi)
    z=complex(r*math.cos(th),r*math.sin(th)); w=z-A-1
    if not (1-1e-12<=abs(w)<=2*A+1+1e-12): worst+=1
rep("shear split: |z-A-1| in [1,2A+1]", worst==0)

# 8. invariant mean: shift by one generator changes average by <= 2||f||/N
for t in range(200):
    k=random.randint(1,3); N=random.randint(5,40)
    f={}
    def F(e):
        if e not in f: f[e]=random.uniform(-1,1)
        return f[e]
    avg=lambda sh: sum(F(tuple(e[i]+sh[i] for i in range(k))) for e in itertools.product(range(N),repeat=k))/N**k
    j=random.randrange(k); sh=[0]*k; sh[j]=1
    if abs(avg(sh)-avg([0]*k))>2/N+1e-12: rep("mean",False)
rep("averaging over exponents: shift changes the mean by <= 2||f||/N",True)

print("ALL PASS" if ok else "SOME FAIL")
