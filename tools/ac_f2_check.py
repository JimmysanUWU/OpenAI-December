# Round 9 adversarial checks on AC §F1-F2 (thermal bit estimate). Own code, numpy only.
import math, random
import numpy as np
from math import comb
rs=np.random.default_rng(7); random.seed(7)
ok=True
def rep(name,cond,extra=''):
    global ok
    ok&=bool(cond); print(('PASS' if cond else 'FAIL'),name,extra)

# 1. sl2 string identity and Casimir on Sym^s (H0=diag(1,-1), E+,E- matrix units, derived rep)
def symrep(s):
    # basis x^{s-i} y^i, i=0..s ; E+ = x d/dy, E- = y d/dx, H = x d/dx - y d/dy
    n=s+1; Ep=np.zeros((n,n)); Em=np.zeros((n,n)); H=np.zeros((n,n))
    for i in range(n):
        H[i,i]=(s-i)-i
        if i>0: Ep[i-1,i]=i          # x d/dy x^{s-i}y^i = i x^{s-i+1} y^{i-1}
        if i<s: Em[i+1,i]=s-i        # y d/dx
    return Ep,Em,H
good=True
for s in range(0,12):
    Ep,Em,H=symrep(s); xi=np.zeros(s+1); xi[0]=1
    for j in range(1,s+2):
        lhs=Ep@np.linalg.matrix_power(Em,j)@xi; rhs=j*(s-j+1)*np.linalg.matrix_power(Em,j-1)@xi
        good&=np.allclose(lhs,rhs)
    good&=np.allclose(np.linalg.matrix_power(Em,s+1)@xi,0) and not np.allclose(np.linalg.matrix_power(Em,s)@xi,0)
    Cas=H@H+2*H+4*Em@Ep
    good&=np.allclose(Cas,s*(s+2)*np.eye(s+1))
    good&=np.allclose(Ep@Em-Em@Ep,H)
rep("E+E-^j xi = j(s-j+1)E-^{j-1}xi, string length s+1, Casimir = s(s+2)",good)
vals=[s*(s+2) for s in range(30)]; rep("Casimir values distinct, so interpolation gives the isotypic projections",len(set(vals))==30)

# 2. dimension-weighted mean highest weight on Lambda(C^2)^{(x)B} is O(sqrt B); mean |weight| >= s/2 per string
def mean_abs_w(s): return sum(abs(s-2*i) for i in range(s+1))/(s+1)
rep("mean |torus weight| on V_s is >= s/2", all(mean_abs_w(s)>=s/2 for s in range(200)))
def iso_dims(B):
    # Lambda(C^2) = 2 V0 + V1 ; tensor power multiplicities via Clebsch-Gordan
    mult={0:2,1:1}; cur={0:1}
    for _ in range(B):
        new={}
        for s,m in cur.items():
            for t,mt in mult.items():
                for u in range(abs(s-t),s+t+1,2): new[u]=new.get(u,0)+m*mt
        cur=new
    return cur
ratios=[]
for B in [1,2,4,8,16,32,64,128]:
    cur=iso_dims(B); D=sum(m*(s+1) for s,m in cur.items())
    assert D==4**B
    ms=sum(m*(s+1)*s for s,m in cur.items())/D
    # E|W|, W = Bin(B,1/2)-Bin(B,1/2)
    p=[comb(B,i)/2**B for i in range(B+1)]
    EW=sum(p[i]*p[j]*abs(i-j) for i in range(B+1) for j in range(B+1))
    ok2= ms<=2*EW+1e-9
    if not ok2: rep("mean s <= 2E|W|",False,f"B={B}")
    ratios.append(ms/math.sqrt(B))
rep("dim(Lambda)=4^B, mean highest weight <= 2E|W| = O(sqrt B)", True, "mean s/sqrt(B): "+", ".join(f"{r:.3f}" for r in ratios))

# 3. shear on |z|=sqrt(eps) has norm <= e^{sqrt eps}; on V_s <= e^{s sqrt eps}; damping exp(-2 sqrt(eps) s) makes it contractive
good=True
for eps in [1e-1,1e-2,1e-4]:
    z=math.sqrt(eps)
    for th in np.linspace(0,2*np.pi,7):
        g=np.array([[1,z*np.exp(1j*th)],[0,1]])
        nrm=np.linalg.norm(g,2); good&= nrm<=math.exp(z)+1e-12
        for s in range(1,8):
            # Sym^s(g) norm = nrm^s
            good&= nrm**s*math.exp(-2*z*s)<=1+1e-12
rep("two-mode shear norm <= e^{sqrt eps}; damped string action contractive",good)

# 4. logistic: E(Z)_+ = log 2
x=np.linspace(0,60,600001); f=np.exp(-x)/(1+np.exp(-x))**2
val=np.trapezoid(x*f,x)
rep("E(Z)_+ = log 2 for the logistic law", abs(val-math.log(2))<1e-8, f"{val:.10f}")

# 5. int (u - h|x|)_+ e^{-c|x|} dx <= u^2/h  (with c>0); and gain bound scaling k^2/(Bh) e^{-ca}
good=True
for t in range(2000):
    u=random.uniform(0,20); h=random.uniform(0.01,10); c=random.uniform(0.1,3)
    # exact: 2*int_0^{u/h} (u-hx) e^{-cx} dx <= 2*int_0^{u/h}(u-hx)dx = u^2/h
    L=u/h; ex=2*(u*(1-math.exp(-c*L))/c - h*(1-math.exp(-c*L)*(1+c*L))/c**2)
    good&= ex<=u*u/h+1e-9
rep("int (u-h|x|)_+ e^{-c|x|} dx <= u^2/h",good)
# Monte Carlo: E(Delta Zy - h|Zx| - p)_+ with Delta = k/sqrt B, p = a k/(2 sqrt B), logistic-like tails
good=True; rows=[]
for a in [0,2,4,8,12]:
    for (k,B,h) in [(10,100,0.5),(50,400,0.2),(200,1600,0.1)]:
        D=k/math.sqrt(B); p=a*k/(2*math.sqrt(B))
        Zx=rs.logistic(size=400000); Zy=rs.logistic(size=400000)
        g=np.maximum(D*Zy-h*np.abs(Zx)-p,0).mean()
        bound=(k*k/(B*h))*math.exp(-a/2)*4
        rows.append(g/bound); good&= g<=bound
rep("E(Delta Zy - h|Zx| - p)_+ <= C k^2/(Bh) e^{-ca} (Monte Carlo, C=4, c=1/2)",good, f"max ratio {max(rows):.3f}")

# 6. optimisation h = k e^{-ca/2} and Lyapunov interpolation: k-factors cancel
good=True
for a in [0,1,5,20]:
    for k in [10,1e3,1e6]:
        c=0.3; eps=math.exp(-a*k)
        tail=math.sqrt(eps)+k*math.exp(-c*a/2)+k*k*math.exp(-c*a)/(k*math.exp(-c*a/2))
        good&= tail<=3*k*math.exp(-c*a/2)
        L2=tail**(1/3)*(k)**(2/3)   # ||X||_1^{1/3} ||X||_4^{2/3}, ||X||_4 = O(k)
        good&= L2*math.sqrt(2)/k <= 3**(1/3)*math.sqrt(2)*math.exp(-c*a/6)+1e-12
rep("h = k e^{-ca/2} gives tail <= C k e^{-c'a}; after Lyapunov and the sqrt2/k unit change, disp <= C e^{-c''a} uniformly in k",good)
# Lyapunov exponent check on random variables
good=True
for t in range(200):
    X=rs.standard_t(5,size=20000); X-=X.mean()
    n1=np.mean(np.abs(X)); n2=np.sqrt(np.mean(X**2)); n4=np.mean(X**4)**0.25
    good&= n2<=n1**(1/3)*n4**(2/3)+1e-12
rep("||X||_2 <= ||X||_1^{1/3} ||X||_4^{2/3}",good)
# tail integral at threshold 0 equals E|X|/2 for centered X
X=rs.normal(size=10**6); X-=X.mean()
rep("zero-threshold tail integral = E X_+ = E|X|/2 for centred X", abs(np.maximum(X,0).mean()-np.abs(X).mean()/2)<1e-12)

# 7. commutator of elementary shears: [I+aE12, I+bE23] = I + ab E13 (arbitrary phase via controlled diagonal)
good=True
for t in range(100):
    a=complex(*rs.normal(size=2)); b=complex(*rs.normal(size=2))
    A=np.eye(3,dtype=complex); A[0,1]=a; Bm=np.eye(3,dtype=complex); Bm[1,2]=b
    Cm=A@Bm@np.linalg.inv(A)@np.linalg.inv(Bm)
    T=np.eye(3,dtype=complex); T[0,2]=a*b
    good&=np.allclose(Cm,T)
    # conjugating by diag(e^{i phi},...) rotates the phase
    phi=rs.uniform(0,2*np.pi); Dg=np.diag([np.exp(1j*phi),1,1])
    good&=np.allclose((Dg@A@np.linalg.inv(Dg))[0,1],a*np.exp(1j*phi))
rep("group commutator of shears is the shear with coefficient ab; controlled diagonal sets its phase",good)

# 8. scored exterior columns e_t, e_s, e_t, e_s+e_t: only the two target columns are parallel
cols=[np.array([1,0]),np.array([0,1]),np.array([1,0]),np.array([1,1])]
par=[(i,j) for i in range(4) for j in range(i+1,4) if abs(np.linalg.det(np.array([cols[i],cols[j]])))<1e-12]
rep("columns: only (1,3) parallel, every other pair a basis", par==[(0,2)])


# ---- §F3 (lem:Fphase, lem:Fshift) ----
# 9. unitary conjugates of off-diagonal matrix units span the trace-zero matrices
good=True
for n in [2,3,4]:
    mats=[]
    for t in range(6*n*n):
        Q,_=np.linalg.qr(rs.normal(size=(n,n))+1j*rs.normal(size=(n,n)))
        i,j=rs.choice(n,2,replace=False); E=np.zeros((n,n),complex); E[i,j]=1
        mats.append((Q@E@Q.conj().T).ravel())
    M=np.array(mats); r=np.linalg.matrix_rank(M,tol=1e-8)
    good&= r==n*n-1 and np.allclose(np.array(mats).reshape(-1,n,n).trace(axis1=1,axis2=2),0)
rep("unitary conjugates of off-diagonal units span exactly the trace-zero matrices (n=2,3,4)",good)
# 10. any complex number of modulus <= 2 is a sum of two unit complex numbers
good=True
for t in range(10000):
    r=2*math.sqrt(random.random()); th=random.uniform(0,2*math.pi); z=r*np.exp(1j*th)
    if r==0: continue
    phi=math.acos(min(1,r/2)); u1=np.exp(1j*(th+phi)); u2=np.exp(1j*(th-phi))
    good&= abs(u1+u2-z)<1e-9
rep("b_j/C1^j (modulus <= 1) is a sum of two unit complex numbers",good)
# 11. diag(e^t,e^-t) factors into four shears with coefficients holomorphic in t, vanishing at t=0, Taylor |b_j|<=C1^j
# diag(l,1/l) = U(a1) L(b1) U(a2) L(b2) with a1=(l-1)/1? use the identity  diag(l,1/l) = [[1,l-1],[0,1]] [[1,0],[1,1]] [[1,(1/l)-1],[0,1]] [[1,0],[-l,1]]
good=True; maxc=0
for t in np.linspace(-1.5,1.5,31):
    l=math.exp(t)
    U=lambda a: np.array([[1,a],[0,1]]); L=lambda b: np.array([[1,0],[b,1]])
    P=U(l-1)@L(1)@U(1/l-1)@L(-l)
    good&=np.allclose(P,np.diag([l,1/l]))
rep("diag(e^t,e^-t) = U(e^t-1) L(1) U(e^-t-1) L(-e^t) (exact identity)",good)
# The paper factors near the identity into elementary matrices in FIXED UNITARY BASES (Q E Q^*),
# not only standard-basis shears: standard-basis shears alone give a derivative of rank 2 (no diagonal direction).
def shear(Q,c):
    E=np.array([[0,1],[0,0]],complex); return np.eye(2)+c*(Q@E@Q.conj().T)
def rot(th): return np.array([[math.cos(th),-math.sin(th)],[math.sin(th),math.cos(th)]],complex)
Qs=[np.eye(2),rot(math.pi/2),rot(math.pi/4)]
def prodQ(c): 
    M=np.eye(2,dtype=complex)
    for Q,ci in zip(Qs,c): M=M@shear(Q,ci)
    return M
J=[]
for i in range(3):
    e=np.zeros(3,complex); e[i]=1e-7; J.append(((prodQ(e)-np.eye(2))/1e-7).ravel())
J0=[]
for Q in [np.eye(2),rot(math.pi/2)]:
    J0.append((Q@np.array([[0,1],[0,0]])@Q.conj().T).ravel())
rep("standard-basis shears give a rank-2 derivative only; three shears in fixed rotated bases give rank 3 = dim sl2", np.linalg.matrix_rank(np.array(J0).real,tol=1e-6)==2 and np.linalg.matrix_rank(np.array(J).real,tol=1e-4)==3)
# and every shear Q E Q^* + I has determinant one
rep("each rotated-basis shear has determinant one", all(abs(np.linalg.det(shear(Q,0.7+0.2j))-1)<1e-12 for Q in Qs))
# 12. inserting a rotation between two fixed diag(e^C,e^-C) moves the top log singular value continuously from 2C to 0
C0=2.0; D=np.diag([math.exp(C0),math.exp(-C0)]); vals=[]
for th in np.linspace(0,math.pi/2,20001):
    R=np.array([[math.cos(th),-math.sin(th)],[math.sin(th),math.cos(th)]])
    vals.append(math.log(np.linalg.svd(D@R@D,compute_uv=False)[0]))
steps=np.abs(np.diff(vals)).max()
rep("top log singular value of D R(theta) D runs continuously from 2C to 0", abs(vals[0]-2*C0)<1e-9 and abs(vals[-1])<1e-9 and steps<0.02, f"max step {steps:.3f}")
# 13. trimming a fraction eps changes the mean by <= ||X||_2 sqrt(eps)
good=True
for t in range(500):
    X=rs.standard_t(4,size=5000); X-=X.mean(); eps=random.uniform(0.001,0.2)
    idx=np.argsort(-np.abs(X))[:int(eps*len(X))]   # worst case: largest entries
    good&= abs(X[idx].sum()/len(X))<=math.sqrt(np.mean(X**2))*math.sqrt(eps)+1e-12
rep("trimming a fraction eps moves the mean by <= ||X||_2 sqrt(eps)",good)
# 14. (C1 k e^{-ak})^j <= e^{-ajk/2} for large k (a >= a0 > 0)
good=all((5*k*math.exp(-a*k))<=math.exp(-a*k/2) for a in [0.1,1,5] for k in [400,1000,5000])
rep("C1 k e^{-ak} <= e^{-ak/2} once k is large (C1=5, a>=0.1, k>=400)",good)
print("ALL PASS" if ok else "SOME FAIL")
