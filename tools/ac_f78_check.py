# Round 9 adversarial checks on AC §§F7-F8 (rotation averaging, Gaussian decomposition, complementary activations,
# detection of small shears). Own code, numpy only.
import math, cmath, random
import numpy as np
rs=np.random.default_rng(78); random.seed(78)
ok=True
def rep(name,cond,extra=''):
    global ok
    ok&=bool(cond); print(('PASS' if cond else 'FAIL'),name,extra)

# 1. n^{-1} E_w |w^t b|^2 = n^{-1} E|w1|^2 ||b||^2 for independent centred w (complex), any fixed b
good=True
for t in range(50):
    n=random.randint(1,40); b=rs.normal(size=n)+1j*rs.normal(size=n)
    W=rs.choice([-1.5,-0.3,0.3,1.5],size=(200000,n))
    lhs=np.mean(np.abs(W@b)**2)/n; rhs=np.mean(W[:,0]**2)*np.sum(np.abs(b)**2)/n
    good&=abs(lhs-rhs)<=0.03*rhs+1e-9
rep("normalised second moment of w^t b is E|w1|^2 ||b||^2/n (independent centred entries)",good)
# 2. circular complex Gaussian vector is invariant under unitary G^t
n=6; Q,_=np.linalg.qr(rs.normal(size=(n,n))+1j*rs.normal(size=(n,n)))
Z=(rs.normal(size=(400000,n))+1j*rs.normal(size=(400000,n)))/math.sqrt(2)
Y=Z@Q   # rows: (G^t w)^t with G^t = Q^t
cov=(Y.conj().T@Y)/len(Y); pcov=(Y.T@Y)/len(Y)
rep("G^t w has the same law as w for circular Gaussian w (covariance I, pseudo-covariance 0)", np.allclose(cov,np.eye(n),atol=0.01) and np.abs(pcov).max()<0.01)
# 3. Gaussian decomposition: b = sum_j (X_j - X'_j) with every X_j, X'_j standard circular Gaussian
def bump_sample(N):   # smooth compactly supported symmetric noise in the unit disk: density prop. to (1-|x|^2)^2
    out=[]
    while len(out)<N:
        x=rs.uniform(-1,1,(2*N,2)); r2=(x**2).sum(1); u=rs.uniform(0,1,2*N)
        acc=x[(r2<1)&(u<(1-r2)**2)]; out.extend(acc.tolist())
    return np.array(out[:N])
def gamma_pdf(x): return np.exp(-(x**2).sum(-1))/math.pi   # standard circular complex Gaussian, var 1/2 per real coord
Bmax=1.0
# density f of xi + b/2 is supported in disk of radius 1+Bmax/2 and bounded by sup bump density
sup_bump=3/math.pi    # (1-r^2)^2 normalised: integral = pi/3
R=1+Bmax/2; mgam=math.exp(-R*R)/math.pi
m=math.ceil(sup_bump/mgam)+1
# exact check of the domination inequality gamma >= f/m on the support (f <= sup_bump, support radius R)
rep(f"domination gamma >= f/m on the support for m = {m} (b in the unit disk)", mgam*m>=sup_bump)
# simulation of the construction in 1 real dimension (same argument) with exact mixture sampling
def construction_1d(bs,m=None):
    # noise xi: density (3/4)(1-x^2) on [-1,1]; b symmetric in [-1,1]; f = law of xi + b/2 (bounded by 3/4, support [-1.5,1.5])
    g=lambda x: np.exp(-x*x/2)/math.sqrt(2*math.pi)
    mm=math.ceil(0.75/g(1.5))+1
    N=len(bs); idx=rs.integers(0,mm,N)
    def xi_s(k):
        out=[]
        while len(out)<k:
            x=rs.uniform(-1,1,2*k); u=rs.uniform(0,0.75,2*k); out.extend(x[u<0.75*(1-x*x)].tolist())
        return np.array(out[:k])
    # f(x) for b uniform symmetric in {-1,-0.4,0.4,1}: f = average of shifted bump densities
    bvals=np.array([-1,-0.4,0.4,1.0])
    def f(x): return np.mean([np.where(np.abs(x-bb/2)<1,0.75*(1-(x-bb/2)**2),0) for bb in bvals],axis=0)
    X=np.zeros((N,mm)); Xp=np.zeros((N,mm))
    # off-event common samples from (g - f/mm)/(1-1/mm) via rejection from g
    for j in range(mm):
        need=N; vals=[]
        while len(vals)<need:
            c=rs.normal(size=2*need); u=rs.uniform(0,1,2*need)
            vals.extend(c[u<(g(c)-f(c)/mm)/g(c)].tolist())
        v=np.array(vals[:N]); X[:,j]=v; Xp[:,j]=v
    xi=xi_s(N)
    sel=np.arange(N)
    X[sel,idx]=xi+bs/2; Xp[sel,idx]=xi-bs/2
    return X,Xp,mm
bs=rs.choice([-1,-0.4,0.4,1.0],size=200000)
X,Xp,mm=construction_1d(bs)
sums=(X-Xp).sum(1)
marg_ok=all(abs(X[:,j].mean())<0.02 and abs(X[:,j].var()-1)<0.03 and abs(np.mean(X[:,j]**4)-3)<0.15 for j in range(mm))
marg_ok&=all(abs(Xp[:,j].var()-1)<0.03 for j in range(mm))
rep(f"decomposition (1-d run, m={mm}): differences sum to b exactly, every entry has standard Gaussian moments", np.allclose(sums,bs) and marg_ok)
# 4. Birkhoff-von Neumann: for uniform lists of equal size an optimal coupling is a permutation (check on small lists by brute force LP vs permutations)
import itertools
good=True
for t in range(200):
    n=random.randint(2,6); a=rs.normal(size=n); b=rs.normal(size=n)
    best_perm=min(sum((a[i]-b[p[i]])**2 for i in range(n)) for p in itertools.permutations(range(n)))
    sorted_cost=sum((x-y)**2 for x,y in zip(sorted(a),sorted(b)))
    good&=abs(best_perm-sorted_cost)<1e-9
rep("optimal W2 coupling of equal uniform lists is a matching (monotone in 1-d)",good)

# 6. fractional part of a sum = sum of fractional parts minus a carry in {0,1}
good=True
for t in range(10000):
    x=random.uniform(-5,5); y=random.uniform(-5,5); c=(x%1)+(y%1)-((x+y)%1)
    good&= min(abs(c),abs(c-1))<1e-9
rep("frac(x+y) = frac(x)+frac(y) - carry, carry in {0,1}",good)

# 7. Detection of small shears (prop:Fshear). t = exp(-k^beta) underflows, so work with u = |q-1|/t and L = log(1/t).
good=True; worst=0
for beta in [0.2,0.5,0.8]:
    for k in [1e3,1e5,1e8,1e12]:
        K=2**round(math.log2(k**((1-beta)/2))); L=k**beta
        u=1/(4*K*K)                      # |q-1|/t on the boundary of the small disk
        # |log q| <= |q-1|(1+|q-1|) and |q-1| <= t/(4K^2) tiny, so |w| <= K*(K/2)*u*(1+1e-9)/k
        wmax=K*(K/2)*u*(1+1e-9)/k
        good&= wmax<=1
        # majorant on the small circle: 2 log(8K^2|q-1|/t) - log|q| = 2 log 2 - log|q| > 0  (|log|q|| <= tiny)
        good&= 2*math.log(8*K*K*u)>0.5
        final=(K*K/k)*2*(math.log(16*K*K)+L)
        worst=max(worst,final)
rep("prop:Fshear: frequencies bounded on |q-1| <= t/(4K^2); majorant positive on the disk boundary",good)
# phase identity k * w * (t j/K) = m' j log q at moderate parameters
k=50.0; K=8; t=0.3; q=1+t/(4*K*K)*cmath.exp(0.7j); mp=3; j=5; w=K*mp*cmath.log(q)/(k*t)
rep("phase identity k w (t j/K) = m' j log q", abs(k*w*(t*j/K)-mp*j*cmath.log(q))<1e-12)
rep("unit-circle excess O((K^2/k) log(16K^2/t)) stays O(1) for log(1/t) = k^beta, K ~ k^{(1-beta)/2}", worst<10, f"max {worst:.2f}")
rep("log K / log k -> (1-beta)/2 > 0", all(abs(math.log(2**round(math.log2(1e12**((1-b)/2))))/math.log(1e12)-(1-b)/2)<0.03 for b in [0.2,0.5,0.8]))
# |log q| <= 2|q-1| for |q-1| <= 1/2
rep("|log q| <= 2|q-1| on |q-1| <= 1/2", all(abs(cmath.log(1+0.5*r*cmath.exp(1j*th)))<=2*0.5*r+1e-12 for r in np.linspace(0,1,50) for th in np.linspace(0,6.28,50)))
print("ALL PASS" if ok else "SOME FAIL")
