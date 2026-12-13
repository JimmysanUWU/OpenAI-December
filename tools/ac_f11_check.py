# Round 9 adversarial checks on AC §F11 (lem:Fquantum: removing the singularities, interpolation, det B_p). Own code, numpy only.
import cmath, math, random
import numpy as np
random.seed(11)
ok=True
def rep(name,cond,extra=''):
    global ok
    ok&=bool(cond); print(('PASS' if cond else 'FAIL'),name,extra)
e=lambda x: cmath.exp(2j*math.pi*x)
NN=range(-40,41)
def theta(z,tau): return sum(e((n+0.5)**2*tau/2+(n+0.5)*(z+0.5)) for n in NN)
def dtheta(z,tau): return sum(2j*math.pi*(n+0.5)*e((n+0.5)**2*tau/2+(n+0.5)*(z+0.5)) for n in NN)
def T(j,z,tau): return sum(e(n*n*tau/4+n*z) for n in range(-80+j,81,2) if n%2==j%2)
def eta(tau):
    q=e(tau); p=1
    for m in range(1,200): p*=1-q**m
    return e(tau/24)*p
def zf(f,tau): return f[0]+tau*f[1]
def S(f,tau): z=zf(f,tau); return e(f[1]*z/2)*theta(z,tau)/eta(tau)
def R(f,tau): z=zf(f,tau); return np.array([T(0,z,tau),T(1,z,tau)])*e(f[1]*z)/eta(tau)
def br(t,q): return t[0]*q[1]-t[1]*q[0]
def Grow(f,w,sigma,tau):
    fs=(f[0]+sigma*w[0],f[1]+sigma*w[1])
    return e(br(f,(sigma*w[0],sigma*w[1])))*R(fs,tau)/S(f,tau)**2
taus=[complex(random.uniform(-0.4,0.4),random.uniform(0.8,1.4)) for _ in range(4)]

# 1. the row is holomorphic in z_f: G_row = c(w,tau) e(2 sigma w2 z_f + w2 z_w) T(z_f + sigma z_w) / theta(z_f)^2 with c independent of f
good=True
for tau in taus:
    w=(random.randint(1,15)/32,random.randint(1,15)/32); zw=zf(w,tau)
    for sigma in (1,-1):
        cs=[]
        for _ in range(5):
            f=(random.uniform(0,1),random.uniform(0.05,0.95)); z=zf(f,tau)
            model=e(2*sigma*w[1]*z+w[1]*zw)*np.array([T(0,z+sigma*zw,tau),T(1,z+sigma*zw,tau)])/theta(z,tau)**2
            cs.append(Grow(f,w,sigma,tau)/model)
        cs=np.array(cs); good&=np.allclose(cs,cs[0],rtol=1e-7)
rep("each row of G is (const) e(2 sigma w2 z_f + w2 z_w) (T0,T1)(z_f + sigma z_w)/theta(z_f)^2, holomorphic in z_f",good)
# as a function of a free complex z: Gt(z) = theta(z)^2 * rows is entire, det has simple zeros exactly on (1/2)Lambda
def Gt(z,w,tau):
    zw=zf(w,tau)
    return np.array([e(2*s*w[1]*z+w[1]*zw)*np.array([T(0,z+s*zw,tau),T(1,z+s*zw,tau)]) for s in (1,-1)])
good=True
for tau in taus:
    w=(3/32,5/32)
    for node in [0,0.5,tau/2,(1+tau)/2,1+tau,1.5+tau]:
        good&=abs(np.linalg.det(Gt(node,w,tau)))<1e-8
        h=1e-5; dd=(np.linalg.det(Gt(node+h,w,tau))-np.linalg.det(Gt(node-h,w,tau)))/(2*h)
        good&=abs(dd)>1e-4
    for _ in range(20):
        z=complex(random.uniform(-1,1),random.uniform(-1,1))
        # away from the half lattice the determinant is nonzero
        a=(z/1); good&= abs(np.linalg.det(Gt(z,w,tau)))>1e-10 or min(abs(z-(m/2+n*tau/2)) for m in range(-4,5) for n in range(-4,5))<1e-3
rep("theta^2 x block is entire with determinant vanishing simply on (1/2)Lambda",good)

# 2. interpolation F(z) = U(z) sum_t pi cot(pi(z-t))/U'(t), U(z)=theta(2z), nodes of one class of (1/2)Lambda/Lambda mod 1
def U(z,tau): return theta(2*z,tau)
def dU(z,tau): return 2*dtheta(2*z,tau)
good=True; rows=[]
for tau in taus[:3]:
    classes=[0,0.5,tau/2,0.5+tau/2]
    rep_ok=abs(U(1.3+0.2j,tau)-U(0.3+0.2j,tau))<1e-9
    good&=rep_ok
    for ci,t0 in enumerate(classes):
        nodes=[t0+b*tau for b in range(-4,5)]
        def F(z):
            return U(z,tau)*sum(math.pi*cmath.cos(math.pi*(z-t))/cmath.sin(math.pi*(z-t))/dU(t,tau) for t in nodes)
        for cj,s0 in enumerate(classes):
            for a in (0,1,-2,3):
                s=s0+a+1e-8
                val=F(s); target=1 if ci==cj else 0
                good&=abs(val-target)<1e-5
                rows.append(abs(val-target))
            z=complex(random.uniform(0,1),random.uniform(-0.3,0.3))
            good&=abs(F(z+1)-F(z))<1e-8*max(1,abs(F(z)))
rep("F has period 1, is 1 on its class of (1/2)Lambda and 0 on the other three (nodes in the strip, truncated node sum)",good, f"max error {max(rows):.1e}")
# Gaussian decay of 1/|U'(t)| along the class
tau=taus[0]; vals=[abs(1/dU(tau/2+b*tau,tau)) for b in range(0,6)]
rep("1/|U'(t)| decays like a Gaussian in the vertical direction", all(vals[i+1]<vals[i]*1e-2 for i in range(2,5)), " ".join(f"{v:.1e}" for v in vals))

# 3. det B_p(delta) = det G(z_beta+delta,p)/det G(z_beta,p) is independent of p != 0
good=True
for tau in taus:
    zb=zf((0.3,0.2),tau)
    for delta in [0.05,0.02j,0.03+0.01j]:
        vals=[]
        for w in [(1/32,3/32),(5/32,1/32),(7/32,9/32),(1/1024,1/2048)]:
            def detG(z): return np.linalg.det(Gt(z,w,tau))/theta(z,tau)**4
            vals.append(detG(zb+delta)/detG(zb))
        good&=np.allclose(vals,vals[0],rtol=1e-7)
rep("det B_p(delta) does not depend on p (the theta(2 z_w) and exponential factors cancel), including p near 0",good)
# 4. at w = 0 the two rows coincide (so subtracting and dividing by |w| keeps entries bounded)
tau=taus[0]; z=0.3+0.4j
rows0=Gt(z,(0,0),tau); rep("the two rows coincide at w = 0", np.allclose(rows0[0],rows0[1]))
good=True
for eps in [1e-2,1e-4,1e-6]:
    M=Gt(z,(eps,eps/2),tau); diff=(M[1]-M[0])/eps
    good&= np.abs(diff).max()<50
rep("(row2 - row1)/|w| stays bounded as w -> 0",good)
print("ALL PASS" if ok else "SOME FAIL")
