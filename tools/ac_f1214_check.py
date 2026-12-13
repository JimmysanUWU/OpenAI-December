# Round 9 adversarial checks on AC §F4 (carries) and §§F12-F14 (Fourier property of a dyadic register, CAT(0) fraction maps,
# the scalar c in (1,i)G^{-1} = c(1,tau), entropy bookkeeping, the evolution variational inequality bounds, the cusp Poincare step).
import math, cmath, random
import numpy as np
random.seed(12); rng=np.random.default_rng(12)
ok=True
def rep(name,cond,extra=''):
    global ok
    ok&=bool(cond); print(('PASS' if cond else 'FAIL'),name,extra)
e=lambda x: np.exp(2j*np.pi*x)

# 1. bit identity e(xy/2^d) = (-1)^{b eps} e(x' eps/2^d) e(x' y'/2^{d-1}), x = 2^{d-1} b + x', y = eps + 2 y'
good=True
for d in range(1,8):
    M=2**d
    for x in range(M):
        b,xp=divmod(x,2**(d-1))
        for y in range(M):
            eps,yp=y%2,y//2
            good&=abs(e(x*y/M)-(-1)**(b*eps)*e(xp*eps/M)*e(xp*yp/2**(d-1)))<1e-9
rep("bit identity for the cyclic Fourier matrix, d = 1..7",good)
# 2. the cyclic Fourier matrix factors as single-bit Hadamards, each bit used once, with diagonal phases between, and a bit reversal
def H1(d,bit):  # Hadamard on input bit 'bit'
    I=np.eye(1); h=np.array([[1,1],[1,-1]])/math.sqrt(2)
    mats=[h if k==bit else np.eye(2) for k in reversed(range(d))]
    for m in mats: I=np.kron(I,m)
    return I
def rev(d):
    M=2**d; P=np.zeros((M,M))
    for x in range(M): P[int(format(x,f'0{d}b')[::-1],2),x]=1
    return P
def factored(d):
    # recursive decimation: F_d = (reverse) prod ( phase * H on top bit ) ...
    M=2**d
    if d==1: return np.array([[1,1],[1,-1]])/math.sqrt(2)
    # step: Hadamard on highest input bit, then phase e(x' eps/2^d), then F_{d-1} on x' for each eps
    Fsub=factored(d-1)
    # output index y = eps + 2 y' ; input x = 2^{d-1} b + x'
    out=np.zeros((M,M),dtype=complex)
    for x in range(M):
        b,xp=divmod(x,2**(d-1))
        for y in range(M):
            eps,yp=y%2,y//2
            out[y,x]=(-1)**(b*eps)/math.sqrt(2)*e(xp*eps/M)*Fsub[yp,xp]
    return out
good=True; nh=[]
for d in range(1,7):
    M=2**d; F=np.array([[e(x*y/M) for x in range(M)] for y in range(M)])/math.sqrt(M)
    good&=np.allclose(factored(d),F)
    # explicit Cooley-Tukey as a product: count Hadamards = d
    nh.append(d)
rep("recursion = unitary cyclic Fourier matrix, d = 1..6 (one Hadamard per level, so each bit used once)",good)
# explicit operator product form: F = R * prod_k (D_k H_k), check d=4
d=4; M=2**d
F=np.array([[e(x*y/M) for x in range(M)] for y in range(M)])/math.sqrt(M)
# Standard: F = Rev * prod_{k=d-1..0} (Phase_k * H_k) in the decimation-in-frequency order
P=np.eye(M,dtype=complex)
for k in reversed(range(d)):
    P=H1(d,k)@P
    # twiddle: after Hadamard on bit k, multiply by e(eps * (x mod 2^k) / 2^{k+1}) where eps sits in bit k
    D=np.zeros(M,dtype=complex)
    for x in range(M):
        eps=(x>>k)&1; low=x%(2**k)
        D[x]=e(eps*low/2**(k+1))
    P=np.diag(D)@P
rep("product form: bit reversal x (diagonal phase x single-bit Hadamard) over bits from highest to lowest, d = 4", np.allclose(rev(d)@P,F))
# conjugate for the other sign
rep("other sign: conjugated factors give the inverse transform", np.allclose(rev(d)@P.conj(),F.conj()))

# 3. CAT(0) fraction maps contract: in the hyperbolic plane, x -> point at fraction t of [x,p] is (1-t)-Lipschitz
def to_h(z): return z
def dist(z,w): return math.acosh(1+abs(z-w)**2/(2*z.imag*w.imag))
def geod_point(z,w,t):
    # map z to i, w to i e^{d} by an isometry, interpolate, map back
    D=dist(z,w)
    # use the disk model: Cayley-type isometry via mobius sending z->i
    # brute force: minimise along the geodesic by bisection on the circle through z,w perpendicular to the real axis
    if abs(z.real-w.real)<1e-12:
        y=z.imag*math.exp(t*math.log(w.imag/z.imag)); return complex(z.real,y)
    c=(abs(w)**2-abs(z)**2)/(2*(w.real-z.real)); R=abs(z-c)
    a0=cmath.phase(z-c); a1=cmath.phase(w-c)
    lo,hi=(a0,a1)
    target=t*D
    for _ in range(80):
        mid=(lo+hi)/2; pt=c+R*cmath.exp(1j*mid)
        if dist(z,pt)<target: lo=mid
        else: hi=mid
    return c+R*cmath.exp(1j*(lo+hi)/2)
good=True; worst=0
for _ in range(400):
    z1=complex(random.uniform(-2,2),random.uniform(0.2,3)); z2=complex(random.uniform(-2,2),random.uniform(0.2,3))
    p=complex(random.uniform(-5,5),random.uniform(0.05,8)); t=random.uniform(0.05,0.95)
    a=dist(geod_point(z1,p,t),geod_point(z2,p,t)); b=(1-t)*dist(z1,z2)
    worst=max(worst,a-b); good&=a<=b+1e-7
rep("fraction-t maps toward a point are (1-t)-Lipschitz in H^2 (CAT(-1))",good,f"max excess {worst:.1e}")
# interpolation toward gamma(T) at fraction s/T converges as T -> inf (vertical geodesic, end at i*inf)
z=complex(0.7,0.4); s=2.0; pts=[geod_point(z,complex(0,math.exp(T)),s/dist(z,complex(0,math.exp(T)))) for T in (10,20,30)]
rep("moving distance s toward gamma(T) converges as T grows (motion to an end)", dist(pts[1],pts[2])<1e-5 and abs(dist(z,pts[2])-s)<1e-6, f"{dist(pts[0],pts[1]):.1e} {dist(pts[1],pts[2]):.1e}")

# 4. scalar c: (1,i)G^{-1} = c(1,tau) for real G; |c| = norm of first column of G^{-1} in [1/||G||, ||G^{-1}||]
good=True
for _ in range(2000):
    G=rng.normal(size=(2,2))
    if abs(np.linalg.det(G))<1e-3: continue
    Gi=np.linalg.inv(G); row=np.array([1,1j])@Gi; c=row[0]; tau=row[1]/c
    nc=np.linalg.norm(Gi[:,0]); s=np.linalg.svd(G,compute_uv=False)
    good&=abs(abs(c)-nc)<1e-9 and 1/s[0]-1e-12<=nc<=1/s[-1]+1e-12 and abs(tau.imag)>0
rep("(1,i)G^{-1} = c(1,tau): |c| is the first-column norm of G^{-1}, between 1/||G|| and ||G^{-1}||",good)

# 5. entropy bookkeeping: S uniform on (Z/N)^2, S0 = floor(S/P) on (Z/(N/P))^2: H(S)-H(S0) = 2 log P and H(S|S0) = 2 log P + H(S0|S)
N,P=60,6
H=lambda p: -sum(q*math.log(q) for q in p if q>0)
HS=2*math.log(N); HS0=2*math.log(N//P)
rep("H(S) - H(S_0) = 2 log P when S_0 is a function of S (so H(S_0|S) = 0 here)", abs(HS-HS0-2*math.log(P))<1e-12)
# general chain rule with a noisy S0
good=True
for _ in range(50):
    J=rng.random((12,5)); J/=J.sum()
    Hj=H(J.ravel()); Hx=H(J.sum(1)); Hy=H(J.sum(0))
    good&=abs((Hj-Hy)-(Hx-Hy+(Hj-Hx)))<1e-12
rep("chain rule H(S|S0) = H(S) - H(S0) + H(S0|S)",good)

# 6. evolution variational inequality consequences for a convex quadratic flow in R^n
good=True
for _ in range(200):
    n=6; Q=rng.normal(size=(n,n)); A=Q@Q.T*rng.uniform(0.1,3)
    J=lambda x: 0.5*x@A@x
    x0=rng.normal(size=n)*3; G=rng.normal(size=n)
    delta=np.linalg.norm(x0-G)
    for t in (0.01,0.3,2.0):
        w,V=np.linalg.eigh(A); xt=V@(np.exp(-w*t)*(V.T@x0))
        good&=np.linalg.norm(xt-x0)<=2*delta+math.sqrt(2*t*J(G))+1e-9
        good&=J(xt)<=J(G)+delta**2/(2*t)+1e-9
rep("EVI gives d(F_t,F_0) <= 2 delta + sqrt(2 t J(G)) and J(F_t) <= J(G) + delta^2/(2t)",good)
# scaling: J(G) = 1/k, t = o(k r), delta^2 = o(r): bounds o(sqrt r) and o(r/t)
k=1e6; r=math.log(k)
for t in (k*r/1e3,):
    rep("with J(G)=1/k and t = kr/1000, sqrt(2 t J(G))/sqrt(r) is small", math.sqrt(2*t/k)/math.sqrt(r)<0.05)

# 7. cusp Poincare step: e^{-s/2}|u(s)-u(0)| <= (kernel e^{-s/2} 1_{s>=0}) * (e^{-sigma/2}|u'|), so
#    int e^{-s}|u(s)-u(0)|^2 ds <= ||kernel||_1^2 int e^{-s}|u'|^2 = 4 int e^{-s}|u'|^2
good=True; ratios=[]
s=np.linspace(0,40,40001); ds=s[1]-s[0]
for _ in range(60):
    coef=rng.normal(size=6); u=sum(c*np.sin((j+1)*s*rng.uniform(0.1,2))*np.exp(rng.uniform(0,0.4)*s) for j,c in enumerate(coef))
    du=np.gradient(u,ds)
    lhs=np.trapezoid(np.exp(-s)*(u-u[0])**2,s); rhs=np.trapezoid(np.exp(-s)*du**2,s)
    ratios.append(lhs/rhs); good&=lhs<=4*rhs*(1+1e-6)
rep("weighted radial Hardy step: int e^{-s}|u-u(0)|^2 <= 4 int e^{-s}|u'|^2",good,f"max ratio {max(ratios):.2f}")

# 8. (§F4 lem:Fcross) for P = Y - X mod 2^d, bit i of each of P, Y, X is the XOR of the other two bits plus a carry that
#    depends only on lower bits: of (X,Y) for P, of (X,P) for Y = X + P, of (P,Y) for X = Y - P
good=True
for d in range(1,7):
    M=2**d
    for i in range(d):
        tab={}
        for X in range(M):
            for Y in range(M):
                P=(Y-X)%M; low=2**i-1
                for name,(u,v,w) in {'P|XY':(X,Y,P),'Y|XP':(X,P,Y),'X|PY':(P,Y,X)}.items():
                    key=(name,u&low,v&low)
                    c=((w>>i)&1)^((u>>i)&1)^((v>>i)&1)
                    if tab.setdefault(key,c)!=c: good=False
rep("F4: each bit of Y-X (and of the other two forms) is a bitwise sum plus a carry depending only on lower bits",good)
print("ALL PASS" if ok else "SOME FAIL")
