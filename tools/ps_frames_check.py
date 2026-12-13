"""Exact test of Lemma lem:frames-coeff (PS section 9, cyclic differences and denominators).
For N = q^nu (one prime above q in Q(zeta_N), totally ramified), alpha_b = frac(P(b)/N) for an integer
polynomial P of degree d (so the (d+1)-st cyclic difference is integral), and either sign, compute
H(v) = prod_b (1 - zeta^-b v)^(+-alpha_b) = sum c_h v^h exactly in Q(zeta_N) and check
v_q(c_h) >= -(5d+2) nu h / N, with v_q(x) = v_q(Norm x)/phi(N).
Also report the worst observed ratio (-v_q(c_h)) / (nu h / N), to see how much room the constant 5d+2 leaves,
and the naive per-root bound for comparison."""
import random, itertools
from fractions import Fraction as Fr

def cyclotomic(N):
    # Phi_N via division of x^N-1 by Phi_d for d|N, d<N (integer coefficient lists, low degree first)
    cache={}
    def phi(n):
        if n in cache: return cache[n]
        num=[-1]+[0]*(n-1)+[1]
        for d in range(1,n):
            if n%d==0:
                num=polydiv(num,phi(d))
        cache[n]=num; return num
    return phi(N)
def polydiv(a,b):
    a=a[:]; out=[0]*(len(a)-len(b)+1)
    for i in range(len(a)-len(b),-1,-1):
        c=Fr(a[i+len(b)-1],b[-1]); out[i]=c
        for j in range(len(b)): a[i+j]-=c*b[j]
    assert all(x==0 for x in a[:len(b)-1])
    return [int(x) if Fr(x).denominator==1 else x for x in out]

class K:
    def __init__(s,N):
        s.N=N; s.P=cyclotomic(N); s.n=len(s.P)-1
        # zeta^k reduced
        s.pw=[]
        for k in range(N):
            v=[Fr(0)]*(N); v[k]=Fr(1); s.pw.append(s.red(v))
    def red(s,v):
        v=[Fr(x) for x in v]
        for i in range(len(v)-1,s.n-1,-1):
            c=v[i]
            if c:
                for j in range(s.n+1): v[i-s.n+j]-=c*s.P[j]
        return v[:s.n]+[Fr(0)]*max(0,s.n-len(v))
    def mul(s,a,b):
        r=[Fr(0)]*(2*s.n)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b):
                    if y: r[i+j]+=x*y
        return s.red(r)
    def norm(s,a):
        # determinant of multiplication-by-a matrix
        cols=[]
        for k in range(s.n):
            e=[Fr(0)]*s.n; e[k]=Fr(1); cols.append(s.mul(a,e))
        M=[[cols[j][i] for j in range(s.n)] for i in range(s.n)]
        n=s.n; d=Fr(1)
        for c in range(n):
            p=next((i for i in range(c,n) if M[i][c]!=0),None)
            if p is None: return Fr(0)
            if p!=c: M[c],M[p]=M[p],M[c]; d=-d
            d*=M[c][c]
            for i in range(c+1,n):
                f=M[i][c]/M[c][c]
                if f: M[i]=[x-f*y for x,y in zip(M[i],M[c])]
        return d

def vq(x,q):
    if x==0: return None
    a,b=x.numerator,x.denominator; k=0
    while a%q==0: a//=q; k+=1
    while b%q==0: b//=q; k-=1
    return k

def binom(a,i):
    r=Fr(1)
    for j in range(i): r=r*(a-j)/(j+1)
    return r

def series(Kf,alphas,sign,H):
    N=Kf.N; zero=[Fr(0)]*Kf.n
    S=[zero[:] for _ in range(H+1)]; S[0]=Kf.pw[0][:]
    for b in range(N):
        a=sign*alphas[b]
        # factor coefficients: binom(a,i) (-zeta^-b)^i
        f=[]
        for i in range(H+1):
            c=binom(a,i)*(-1)**i
            z=Kf.pw[(-b*i)%N]
            f.append([c*x for x in z])
        T=[zero[:] for _ in range(H+1)]
        for i in range(H+1):
            if any(S[i]):
                for j in range(H+1-i):
                    if any(f[j]):
                        T[i+j]=[x+y for x,y in zip(T[i+j],Kf.mul(S[i],f[j]))]
        S=T
    return S

def run():
    rng=random.Random(3); worst={}; ok=True; cases=0
    for (q,nu) in [(2,1),(2,2),(2,3),(3,1),(3,2),(5,1)]:
        N=q**nu; Kf=K(N); phiN=Kf.n
        for d in range(0,3):
            for _ in range(3 if N<=8 else 2):
                coef=[rng.randint(0,N-1) for _ in range(d+1)]
                if d>0 and coef[-1]%N==0: coef[-1]=1
                alphas=[Fr(sum(c*b**k for k,c in enumerate(coef))%N,N) for b in range(N)]
                for sign in (1,-1):
                    H=3*N if N<=8 else 2*N
                    S=series(Kf,alphas,sign,H); cases+=1
                    for h in range(1,H+1):
                        nm=Kf.norm(S[h])
                        if nm==0: continue
                        v=Fr(vq(nm,q),phiN)
                        bound=-Fr((5*d+2)*nu*h,N)
                        if v<bound: ok=False; print("FAIL",q,nu,d,coef,sign,h,v,bound)
                        r=(-v)/Fr(nu*h,N)
                        worst[(N,d)]=max(worst.get((N,d),Fr(-99)),r)
    return ok,cases,worst

if __name__=="__main__":
    ok,cases,worst=run()
    print("lem:frames-coeff bound v_q(c_h) >= -(5d+2) nu h/N holds in all",cases,"series (N = 2,4,8,3,9,5; d = 0,1,2; both signs):",ok)
    print("largest observed -v_q(c_h)/(nu h/N) by (N,d) (the lemma allows 5d+2):")
    for k in sorted(worst): print("  ",k,float(worst[k]))

def control():
    """Control: exponents with no polynomial structure (random alpha_b) for N = 8, q = 2. The per-degree loss
    should then exceed the d = 0..2 bounds at some h, showing the test is sensitive to the hypothesis."""
    rng=random.Random(9); Kf=K(8); worst=Fr(0)
    for _ in range(4):
        alphas=[Fr(rng.randint(0,7),8) for _ in range(8)]
        S=series(Kf,alphas,1,24)
        for h in range(1,25):
            nm=Kf.norm(S[h])
            if nm: worst=max(worst,(-Fr(vq(nm,2),4))/Fr(3*h,8))
    return worst

if __name__=="__main__":
    print("control with unstructured exponents, N = 8: largest -v_2(c_h)/(3h/8) =",float(control()))
