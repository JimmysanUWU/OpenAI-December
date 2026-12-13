"""Exact checks for PS Proposition clocks:coding (L10835-11000), single-prime step:
(1) det (H_q(t^{d_j q^r}))_{r,j} has order E_q = sum_r d_r q^r with leading coeff (-1)^m;
(2) Cramer solutions c_j lie in Z_q[[t]] (to degree N);
(3) identity (clocks:oneprime): t^{d1 q}/q = sum_j c_j (Lambda_{d_j} - H_q(t^{d_j})) mod t^{k0+1}
    whenever q^m > k0;
(4) residual step: T = (q^A t^{-A d1 q} T)(t^{d1 q}/q)^A clears q for a random T with
    denominator exponent A supported in degrees >= e q, e = A d1 + 1;
(5) corrected logarithm L_d - Lambda_d vanishes to order R+1 along xi = 1 - t^d (checked on the
    one-variable restriction xi = 1 - t^d + s by expanding in s).
Exact rationals; series truncated at degree N."""
from fractions import Fraction as Fr
from itertools import permutations
import random
random.seed(5)

def vq(x,q):
    if x==0: return 10**9
    x=Fr(x); n,d=x.numerator,x.denominator; v=0
    while n%q==0: n//=q; v+=1
    while d%q==0: d//=q; v-=1
    return v
def smul(a,b,N):
    r=[Fr(0)]*N
    for i,x in enumerate(a[:N]):
        if x:
            for j,y in enumerate(b[:N-i]):
                if y: r[i+j]+=x*y
    return r
def sinv_div(a,b,N):  # a/b, b(0) != 0
    r=[Fr(0)]*N
    for i in range(N):
        s=a[i]-sum(r[j]*b[i-j] for j in range(max(0,i-len(b)+1),i))
        r[i]=s/b[0]
    return r
def Hq(q,step,N):   # H_q(t^step) = -sum_{q not | l} t^{step l}/l
    s=[Fr(0)]*N
    l=1
    while step*l<N:
        if l%q: s[step*l]=Fr(-1,l)
        l+=1
    return s
def Lam(d,N):
    s=[Fr(0)]*N; l=1
    while d*l<N: s[d*l]=Fr(-1,l); l+=1
    return s
def det(M,N):
    m=len(M); tot=[Fr(0)]*N
    for perm in permutations(range(m)):
        sgn=1
        for i in range(m):
            for j in range(i+1,m):
                if perm[i]>perm[j]: sgn=-sgn
        prod=[Fr(1)]+[Fr(0)]*(N-1)
        for r in range(m): prod=smul(prod,M[r][perm[r]],N)
        tot=[x+sgn*y for x,y in zip(tot,prod)]
    return tot

ok=True
for (q,ds,k0) in [(5,(3,2),24),(7,(2,1),48),(3,(3,2,1),26),(11,(4,3),120),(3,(5,4,3),26)]:
    m=len(ds); Eq=sum(ds[r]*q**(r+1) for r in range(m)); N=Eq+k0+40
    M=[[Hq(q,ds[j]*q**(r+1),N) for j in range(m)] for r in range(m)]
    D=det(M,N)
    ordD=next(i for i,x in enumerate(D) if x)
    ok&=(ordD==Eq and D[Eq]==(-1)**m)
    rhs=[[Fr(0)]*N for _ in range(m)]; rhs[0][ds[0]*q]=Fr(1)
    cs=[]
    for j in range(m):
        Mj=[row[:] for row in M]
        for r in range(m): Mj[r][j]=rhs[r]
        Dj=det(Mj,N)
        ok&=all(x==0 for x in Dj[:Eq])
        c=sinv_div(Dj[Eq:],D[Eq:],N-Eq)
        ok&=all(vq(x,q)>=0 for x in c)
        cs.append(c)
    # check full system
    for r in range(m):
        s=[Fr(0)]*(N-Eq)
        for j in range(m): s=[a+b for a,b in zip(s,smul(cs[j],M[r][j],N-Eq))]
        ok&=s[:N-Eq]==rhs[r][:N-Eq]
    # identity (clocks:oneprime) mod t^{k0+1}
    K=k0+1
    s=[Fr(0)]*K
    for j in range(m):
        diff=[a-b for a,b in zip(Lam(ds[j],K),Hq(q,ds[j],K))]
        s=[a+b for a,b in zip(s,smul(cs[j][:K],diff,K))]
    want=[Fr(0)]*K
    if ds[0]*q<K: want[ds[0]*q]=Fr(1,q)
    ok&=(q**m>k0) and s==want
    # residual step with A=2: random T with denominator q^A in degrees >= e q
    A=2; e=A*ds[0]+1
    if e*q<=k0:
        T=[Fr(0)]*K
        for i in range(e*q,K): T[i]=Fr(random.randint(-9,9),q**A)
        first=[Fr(0)]*K
        for i in range(A*ds[0]*q,K): first[i-A*ds[0]*q]=T[i]*q**A
        ok&=all(x==0 for x in first[:q]) and all(vq(x,q)>=0 for x in first)
        # (t^{d1 q}/q)^A via the identity equals the Lambda expression mod t^K, so product reproduces T
        base=[Fr(0)]*K; base[ds[0]*q]=Fr(1,q)
        pw=[Fr(1)]+[Fr(0)]*(K-1)
        for _ in range(A): pw=smul(pw,s,K)
        ok&=smul(first,pw,K)==T
    print("q=%d d=%s k0=%d: E_q=%d ok=%s"%(q,ds,k0,Eq,ok))

# (5) corrected logarithm: f(s) = L_d(t, 1-t^d+s) - log(1-t^d) as a series in s at fixed t;
# with w = (1-t^d)/xi = 1/(1+u), u = s/(1-t^d): L - Lambda = log(1+u) + sum_{l<=R} (-1)^{l-1}(w-1)^l/l.
# Check that the s-expansion vanishes through order R for several numeric t, d, R.
def logser(u_coeffs,N):  # log(1+U), U series with U(0)=0
    res=[Fr(0)]*N; p=[Fr(1)]+[Fr(0)]*(N-1)
    for l in range(1,N):
        p=smul(p,u_coeffs,N); res=[a+Fr((-1)**(l-1),l)*b for a,b in zip(res,p)]
    return res
ok5=True
for R in [1,2,3,5]:
    for tv,d in [(Fr(1,3),1),(Fr(2,7),2),(Fr(-1,5),3)]:
        N=R+4; a=1-tv**d
        U=[Fr(0),1/a]+[Fr(0)]*(N-2)          # u = s/a
        inv=[Fr((-1)**i)*U[1]**i for i in range(N)]  # 1/(1+u)
        wm1=[x-(1 if i==0 else 0) for i,x in enumerate(inv)]
        corr=[Fr(0)]*N; p=[Fr(1)]+[Fr(0)]*(N-1)
        for l in range(1,R+1):
            p=smul(p,wm1,N); corr=[x+Fr((-1)**(l-1),l)*y for x,y in zip(corr,p)]
        tot=[c+lg for c,lg in zip(corr,logser(U,N))]  # L - Lambda = log(1+u) + corr, since log xi = log a + log(1+u)
        ok5&=all(x==0 for x in tot[:R+1]) and tot[R+1]!=0
print("corrected logarithm vanishes to order exactly R+1:",ok5)
print("all:",ok and ok5)
