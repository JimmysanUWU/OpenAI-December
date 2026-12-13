# Round 9 adversarial checks on AC §F9 theta matrix (lem:Fgate): every stated identity tested numerically. Own code, numpy only.
import cmath, math, random
import numpy as np
random.seed(5)
ok=True
def rep(name,cond,extra=''):
    global ok
    ok&=bool(cond); print(('PASS' if cond else 'FAIL'),name,extra)
e=lambda x: cmath.exp(2j*math.pi*x)
NN=range(-40,41)
def theta(z,tau): return sum(e((n+0.5)**2*tau/2+(n+0.5)*(z+0.5)) for n in NN)
def T(j,z,tau): return sum(e(n*n*tau/4+n*z) for n in range(-80+j,81,2) if n%2==j%2)
def eta(tau):
    q=e(tau); p=1
    for m in range(1,400): p*=1-q**m
    return e(tau/24)*p
def theta1(z,tau):   # DLMF 20.2.1, nome q=e^{i pi tau}
    q=cmath.exp(1j*math.pi*tau)
    return 2*sum((-1)**n*q**((n+0.5)**2)*cmath.sin((2*n+1)*z) for n in range(0,60))
def theta3(z,tau): q=cmath.exp(1j*math.pi*tau); return 1+2*sum(q**(n*n)*cmath.cos(2*n*z) for n in range(1,60))
def theta2(z,tau): q=cmath.exp(1j*math.pi*tau); return 2*sum(q**((n+0.5)**2)*cmath.cos((2*n+1)*z) for n in range(0,60))
def zf(f,tau): return f[0]+tau*f[1]
def S(f,tau): z=zf(f,tau); return e(f[1]*z/2)*theta(z,tau)/eta(tau)
def R(f,tau): z=zf(f,tau); return np.array([T(0,z,tau),T(1,z,tau)])*e(f[1]*z)/eta(tau)
def br(t,q): return t[0]*q[1]-t[1]*q[0]
def rtau(): return complex(random.uniform(-0.5,0.5),random.uniform(0.6,1.6))
def close(a,b,tol=1e-8): return abs(a-b)<=tol*max(1,abs(a),abs(b))
taus=[rtau() for _ in range(12)]

rep("theta(z) = -theta_1(pi z | tau) (DLMF nome e^{i pi tau})", all(close(theta(z,t),-theta1(math.pi*z,t)) for t in taus for z in [0.13+0.2j,-0.4+0.05j,0.77]))
rep("T_0, T_1 = theta_3, theta_2 (2 pi z | 2 tau)", all(close(T(0,z,t),theta3(2*math.pi*z,2*t)) and close(T(1,z,t),theta2(2*math.pi*z,2*t)) for t in taus for z in [0.1+0.1j,0.37-0.2j]))
good=True
for t in taus:
    for _ in range(5):
        z=complex(random.uniform(-1,1),random.uniform(-0.5,0.5)); u=complex(random.uniform(-1,1),random.uniform(-0.5,0.5))
        d=T(0,z+u,t)*T(1,z-u,t)-T(1,z+u,t)*T(0,z-u,t)
        good&=close(d,theta(2*z,t)*theta(2*u,t),1e-7)
rep("addition identity det[T0,T1](z+u; z-u) = theta(2z) theta(2u)",good)
# zeros of theta exactly on the lattice (simple): theta(m + n tau) = 0, derivative nonzero
good=True
for t in taus[:4]:
    for (m,n) in [(0,0),(1,0),(0,1),(2,-1)]:
        z0=m+n*t; good&=abs(theta(z0,t))<1e-9
        h=1e-6; good&=abs((theta(z0+h,t)-theta(z0-h,t))/(2*h))>1e-3
rep("theta vanishes (simply) on Z + tau Z",good)
# Jacobi product form of S with B2
B2=lambda x: x*x-x+1/6
good=True
for t in taus:
    for _ in range(4):
        f=(random.uniform(-1,2),random.uniform(0.05,0.95)); X=e(zf(f,t)); q=e(t)
        p=(1-X)
        for m in range(1,300): p*=(1-q**m*X)*(1-q**m/X)
        rhs=-1j*e(0.5*B2(f[1])*t+0.5*f[0]*(f[1]-1))*p
        good&=close(S(f,t),rhs,1e-7)
rep("S(f) = -i e(B2(f2) tau/2 + f1(f2-1)/2)(1-X) prod(1-q^m X)(1-q^m/X)",good)
# order of S in q_tau is B2(f2)/2 for 0<f2<1: |S| ~ |q|^{B2/2} as Im tau -> infinity
good=True
for f2 in [0.1,0.3,0.5,0.8]:
    f=(0.2,f2); t1=complex(0.1,4); t2=complex(0.1,6)
    slope=(math.log(abs(S(f,t2)))-math.log(abs(S(f,t1))))/(-2*math.pi*2)
    good&=abs(slope-B2(f2)/2)<1e-3
rep("order of S(f) in q_tau is B2({f2})/2",good)
# S(f+t)^2 = e([t,f]) S(f)^2 for integral t
good=True
for tau in taus:
    for _ in range(4):
        f=(random.uniform(0,1),random.uniform(0.05,0.95)); t=(random.randint(-2,2),random.randint(-2,2))
        good&=close(S((f[0]+t[0],f[1]+t[1]),tau)**2, e(br(t,f))*S(f,tau)**2,1e-7)
rep("S(f+t)^2 = e([t,f]) S(f)^2 for integral t",good)
# R(f+h) = e([h,f]) R(f) P_h, P_h: column j from parity j+2h2, phase e(j h1 + h1 h2)
def Ph(h):
    P=np.zeros((2,2),complex)
    for j in (0,1):
        src=(j+int(round(2*h[1])))%2
        P[src,j]=e(j*h[0]+h[0]*h[1])
    return P
def Ph_alt(h):
    P=np.zeros((2,2),complex)
    for j in (0,1):
        src=(j+int(round(2*h[1])))%2
        P[src,j]=e(src*h[0]+h[0]*h[1])
    return P
good=True; good_alt=True
for tau in taus[:6]:
    for _ in range(6):
        f=(random.uniform(0,1),random.uniform(0,1)); h=(random.randint(-3,3)/2,random.randint(-3,3)/2)
        lhs=R((f[0]+h[0],f[1]+h[1]),tau); rhs=e(br(h,f))*(R(f,tau)@Ph(h)); rhs2=e(br(h,f))*(R(f,tau)@Ph_alt(h))
        good&=np.allclose(lhs,rhs,rtol=1e-7,atol=1e-9); good_alt&=np.allclose(lhs,rhs2,rtol=1e-7,atol=1e-9)
rep("R(f+h) = e([h,f]) R(f) P_h for h in (1/2)Z^2 (phase read as e(j h1 + h1 h2) with j the output column)",good, f"(other reading of the phase: {'also holds' if good_alt else 'fails'})")
rep("P_h = P_{-h} and P_h = 1 for integral h", all(np.allclose(Ph(h),Ph((-h[0],-h[1]))) for h in [(0.5,0.5),(0.5,0),(0,0.5),(1.5,-0.5)]) and all(np.allclose(Ph((a,b)),np.eye(2)) for a in range(-2,3) for b in range(-2,3)))
# block row and its translation law: G(f+t,p)_sigma = e([t, sigma p]) G(f,p)_sigma, with 2w = p mod Z^2
def G(f,w,sigma,tau):
    fs=(f[0]+sigma*w[0],f[1]+sigma*w[1])
    return e(br(f,(sigma*w[0],sigma*w[1])))*R(fs,tau)/S(f,tau)**2
good=True
for tau in taus[:6]:
    for _ in range(5):
        w=(random.randint(1,7)/16,random.randint(1,7)/16); p=(2*w[0],2*w[1])
        f=(random.uniform(0,1),random.uniform(0.05,0.95)); t=(random.randint(-2,2),random.randint(-2,2))
        for sigma in (1,-1):
            lhs=G((f[0]+t[0],f[1]+t[1]),w,sigma,tau); rhs=e(br(t,(sigma*p[0],sigma*p[1])))*G(f,w,sigma,tau)
            good&=np.allclose(lhs,rhs,rtol=1e-7,atol=1e-12)
rep("G(f+t,p)_sigma = e([t,sigma p]) G(f,p)_sigma",good)
# block invertibility: det of the 2x2 block = theta(2 z_f) theta(2 z_w) times nonzero factors, nonzero for 2f,2w not integral
good=True
for tau in taus[:6]:
    w=(0.3,0.15); f=(0.21,0.4)
    Mb=np.array([G(f,w,1,tau),G(f,w,-1,tau)])
    good&=abs(np.linalg.det(Mb))>1e-12
rep("block G_tau(f,p) is invertible when 2f, 2w are not integral",good)
# eta identities
good=all(close(eta(t+1),e(1/24)*eta(t)) for t in taus)
good&=all(close(eta(-1/t),cmath.sqrt(-1j*t)*eta(t),1e-7) for t in taus)
good&=all(close((theta(1e-6,t)-theta(-1e-6,t))/2e-6,-2*math.pi*eta(t)**3,1e-5) for t in taus)
rep("eta(tau+1) = e(1/24) eta, eta(-1/tau) = sqrt(-i tau) eta, theta'(0) = -2 pi eta^3",good)
# modular multipliers: tau -> tau+1 with f -> (f1-f2, f2): S gets e(1/12), R gets e(-1/24) diag(1,i)
good=True; good2=True
for tau in taus[:6]:
    f=(random.uniform(0,1),random.uniform(0.05,0.95)); fp=(f[0]-f[1],f[1])
    good&=close(S(fp,tau+1),e(1/12)*S(f,tau),1e-7)
    good2&=np.allclose(R(fp,tau+1),R(f,tau)@(e(-1/24)*np.diag([1,1j])),rtol=1e-7)
rep("tau -> tau+1, f -> (f1-f2,f2): S multiplied by e(1/12)",good)
rep("tau -> tau+1: R right-multiplied by e(-1/24) diag(1,i)",good2)
# inversion: tau -> -1/tau with f -> (f2,-f1): S multiplied by -i, R right-multiplied by the binary Fourier matrix
F2=np.array([[1,1],[1,-1]])/math.sqrt(2)
good=True; good2=True
for tau in taus[:6]:
    f=(random.uniform(0.05,0.95),random.uniform(0.05,0.95)); fp=(f[1],-f[0])
    good&=close(S(fp,-1/tau),-1j*S(f,tau),1e-6)
    good2&=np.allclose(R(fp,-1/tau),R(f,tau)@F2,rtol=1e-6)
rep("tau -> -1/tau, f -> (f2,-f1): S multiplied by -i",good)
rep("tau -> -1/tau: R right-multiplied by the binary Fourier matrix",good2)
print("ALL PASS" if ok else "SOME FAIL")
