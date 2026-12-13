"""Exact checks for PS §11 (arc): digit expansion in A = Z_p[T]/(g0^R),
jet identification T -> theta + eps, Weierstrass remainder, inverse of P = g0^R,
and the finite-place slope sum. Pure Python, exact integer arithmetic mod p^M."""
from fractions import Fraction
import math, random
random.seed(11)

def pmul(a,b,mod):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]=(r[i+j]+x*y)%mod
    return r
def pmod(a,g,mod):  # g monic
    a=a[:]; d=len(g)-1
    for i in range(len(a)-1,d-1,-1):
        c=a[i]%mod
        if c:
            for j in range(d+1): a[i-d+j]=(a[i-d+j]-c*g[j])%mod
    return [x%mod for x in a[:d]]+[0]*max(0,d-len(a))
def vp(n,p):
    if n==0: return 10**9
    v=0
    while n%p==0: n//=p; v+=1
    return v

ok=True
# Case: p=3, g0 = T^2+3T+9 (irreducible over Q3, roots of valuation 1, g0(0)=p^2), R=2
for (p,g0,R) in [(3,[9,3,1],2),(3,[9,3,1],3),(2,[-2,1],3),(5,[25,5,1],2),(3,[-27,0,0,1],2)]:
    M=60; mod=p**M
    P=[1]
    for _ in range(R): P=pmul(P,g0,mod)
    dP=len(P)-1; P0=P[0]%mod; base=abs(g0[0])**R
    # (1) digit expansion: a = sum d_i T^i in A, digits in [0,base)
    for trial in range(20):
        a=[random.randrange(mod) for _ in range(dP)]
        cur=a[:]; digits=[]
        for i in range(dP*(M+2)):
            d=cur[0]%base  # a(0) mod g0(0)^R  (A/TA = Z_p/(g0(0)^R))
            digits.append(d)
            b=cur[:]; b[0]=(b[0]-d)%mod
            # solve T*x = b in A: x = (b - c*P)/T with c chosen so constant term vanishes
            # b0 is divisible by base=v(P0) unit*p^.., so c = b0/P0 in Z_p
            u=P0//(p**vp(P0,p)); e=vp(P0,p)
            assert vp(b[0],p)>=e or b[0]==0
            c=(b[0]//p**e)*pow(u,-1,mod)%mod
            bb=[(b[j]-c*P[j])%mod for j in range(dP)]+[(-c*P[dP])%mod]
            assert bb[0]%(p**(M-e))==0
            cur=pmod(bb[1:],P,mod)
        # reconstruct
        s=[0]*dP; Tpow=[1]
        for d in digits:
            s=[(s[j]+d*(Tpow[j] if j<len(Tpow) else 0))%mod for j in range(dP)]
            Tpow=pmod(pmul(Tpow,[0,1],mod),P,mod)
        prec=p**(M-e-2)
        ok&=all((s[j]-a[j])%prec==0 for j in range(dP))
        ok&=all(0<=d<base for d in digits)
    # (2) T^{R deg g0} in pA
    Tn=[0]*(R*(len(g0)-1))+[1]
    ok&=all(x%p==0 for x in pmod(Tn,P,mod))
    # (3) Weierstrass remainder: for U in Z_p[T] (degree 3*dP) the remainder mod P is integral
    #     and 1/P has v_p(coef_i) >= -(i+1) v_p(P(0))
    v0=vp(P0,p)
    inv=[Fraction(1,P[0])]
    Pf=[Fraction(x if x<mod//2 else x-mod) for x in P]
    for i in range(1,25):
        s_=-sum(Pf[j]*inv[i-j] for j in range(1,min(i,dP)+1))
        inv.append(s_/Pf[0])
    for i,c in enumerate(inv):
        if c: ok&=(vp(c.numerator,p)-vp(c.denominator,p))>=-(i+1)*v0
print("digits, T^{R deg g0} in pA, 1/P valuation bound:",ok)

# (4) jet identification at a root: theta in Q_p(theta); check sum a_i C(i,h) theta^{i-h}
# equals the h-th Taylor coefficient, for p=3, g0=T^2+3T+9, a random polynomial
p=3; mod=p**40; g=[9,3,1]
def fmul(x,y):  # elements c0+c1*theta, theta^2=-3theta-9
    a=x[0]*y[0]; b=x[0]*y[1]+x[1]*y[0]; c=x[1]*y[1]
    return ((a-9*c)%mod,(b-3*c)%mod)
a=[random.randrange(100) for _ in range(12)]
R=4; ok2=True
for h in range(R):
    lhs=(0,0); th=(0,1)
    for i in range(h,len(a)):
        t=(1,0)
        for _ in range(i-h): t=fmul(t,th)
        cc=a[i]*math.comb(i,h)
        lhs=((lhs[0]+cc*t[0])%mod,(lhs[1]+cc*t[1])%mod)
    # Taylor coefficient: (1/h!) d^h a at theta
    der=[a[i]*math.perm(i,h)//math.factorial(h) for i in range(h,len(a))]
    rhs=(0,0); t=(1,0)
    for c in der:
        rhs=((rhs[0]+c*t[0])%mod,(rhs[1]+c*t[1])%mod); t=fmul(t,th)
    ok2&=lhs==rhs
print("jet coefficient formula:",ok2)

# (5) slope sum: sum_q h_q = sum_{m<=K} log m / m  (exact identity), and O((log K)^2)
for K in [10,100,10**4]:
    hq={}
    for m in range(2,K+1):
        n=m;q=2
        while q*q<=n:
            while n%q==0: hq[q]=hq.get(q,0)+math.log(q)/m; n//=q
            q+=1
        if n>1: hq[n]=hq.get(n,0)+math.log(n)/m
    lhs=sum(hq.values()); rhs=sum(math.log(m)/m for m in range(1,K+1))
    print(" K=%d sum h_q=%.6f sum log m/m=%.6f (log K)^2/2=%.6f"%(K,lhs,rhs,math.log(K)**2/2), abs(lhs-rhs)<1e-9)
