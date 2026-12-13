"""Exact test of PS Lemma digit:finite (L10590-10765): run the construction of the
proof for small parameters and check the polylog identity (digit:identity),
integrality of c_ij = E_* p_ij, the denominator claim E_n, coefficient size and the
degree recursion; plus the remark digit:necessity (l^r | U) by brute force on P_1."""
from fractions import Fraction as Fr
from math import comb, log
import sys

def primes_upto(n): return [q for q in range(2,n+1) if all(q%d for d in range(2,int(q**.5)+1))]
def vq(n,q):
    v=0
    while n%q==0: n//=q; v+=1
    return v
def taylor(P,b0,r):  # P dict j->coef, Taylor coeffs at b0 through order r-1
    return [sum(c*comb(j,h)*b0**(j-h) for j,c in P.items() if j>=h) for h in range(r)]
def digits(v,b0):     # signed base-b0 digit polynomial with value v at b0 (balanced digits)
    D={}; j=0; s=1 if v>=0 else -1; v=abs(v)
    while v:
        d=v%b0; D[j]=s*d; v//=b0; j+=1
    return D
def addp(A,B,s=1):
    C=dict(A)
    for j,c in B.items(): C[j]=C.get(j,0)+s*c
    return {j:c for j,c in C.items() if c}
def mulp(A,B):
    C={}
    for i,a in A.items():
        for j,b in B.items(): C[i+j]=C.get(i+j,0)+a*b
    return {j:c for j,c in C.items() if c}

def run(b0,rmax,r,K0,a0):
    S=sorted(set(q for q in primes_upto(max(b0,rmax+1)) if b0%q==0 or q<=rmax+1))
    U0=1
    for l in primes_upto(K0): U0*=l**rmax
    A0=U0*a0
    P={}
    ok=True
    for n in range(1,K0+1):
        G={}
        for d in range(2,n+1):
            if n%d==0:
                for j,c in P[n//d].items(): G[j*d]=G.get(j*d,0)+Fr(c)/d**r
        tg=[(A0 if (n==1 and h==0) else 0)-x for h,x in enumerate(taylor(G,b0,r))]
        En=1
        for q in S: En*=q**(r*vq(n,q))
        cl=[x*En for x in tg]
        if not all(Fr(x).denominator==1 for x in cl): ok=False; print("denominator claim fails",n,cl); return False
        cl=[int(x) for x in cl]
        Q=digits(cl[0],b0)
        for h in range(1,r):
            disc=cl[h]-taylor(Q,b0,r)[h]
            Q=addp(Q,mulp({0:1} if h==0 else mulp_pow(b0,h),digits(disc,b0)))
        assert taylor(Q,b0,r)==cl
        P[n]={j:Fr(c,En) for j,c in Q.items()}
    Estar=1
    for q in S: Estar*=q**(rmax*int(log(K0)/log(q)+1e-12))
    U=Estar*U0
    c={(i,j):Estar*v for i in P for j,v in P[i].items()}
    ok&=all(v.denominator==1 for v in c.values())
    # identity: coefficient of T^n of sum c_ij Li_r(T^i B^j) has jet U a0 [n=1] mod (B-b0)^r
    for n in range(1,K0+1):
        H={}
        for (i,j),v in c.items():
            if n%i==0:
                d=n//i; H[j*d]=H.get(j*d,0)+v/Fr(d)**r
        want=[U*a0 if (n==1 and h==0) else 0 for h in range(r)]
        ok&=taylor(H,b0,r)==want
    cmax=max(abs(v) for v in c.values()); deg=max(max(P[i]) if P[i] else 0 for i in P)
    L0=1+len(digits(abs(A0)+1,b0))
    return ok,cmax,deg,L0,U

def mulp_pow(b0,h):
    R={0:1}
    for _ in range(h): R=mulp(R,{0:-b0,1:1})
    return R

allok=True
for (b0,rmax,r,K0,a0) in [(2,1,1,8,1),(2,2,2,8,1),(2,2,2,12,5),(3,2,2,10,-7),(2,3,3,8,3),(5,2,2,9,11),(2,3,2,12,1)]:
    ok,cmax,deg,L0,U=run(b0,rmax,r,K0,a0)
    allok&=ok
    print("b0=%d rmax=%d r=%d K0=%d a0=%d: identity+integrality %s, max|c|=%d, max deg=%d, K0*L0=%d"%(b0,rmax,r,K0,a0,ok,cmax,deg,K0*L0))
print("all:",allok)

# remark digit:necessity: if integral P_1 has (B-b0)^r | P_1-U and P_1(b0^l) = -l^r P_l(b0)
# then l^r | U. Check the congruence P_1(b0^l) = U mod l^r for random integral P_1 = U + (B-b0)^r Q.
import random; random.seed(3)
ok2=True
for _ in range(500):
    b0=random.randint(2,9); r=random.randint(1,3); l=random.choice([2,3,5,7,11]); U=random.randint(-10**6,10**6)
    Q={j:random.randint(-5,5) for j in range(4)}
    P1=addp({0:U},mulp(mulp_pow(b0,r),Q))
    val=sum(cc*(b0**l)**j for j,cc in P1.items())
    ok2&=(val-U)%(l**r)==0
print("necessity congruence P_1(b0^l) = U mod l^r:",ok2)
