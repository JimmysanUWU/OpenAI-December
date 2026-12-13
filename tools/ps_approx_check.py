"""Exact checks for PS section 6 (algebraic approximation and Kummer translations).
1. Scale exponents: for gamma in (0,1), (1-gamma/4)^2 > 1-gamma and (1-gamma/4)(1+gamma/8) < 1,
   and the selection exponents 3*eps < 1-2*eps at eps = 1/8.
2. Change of marking: T_{-chi v} S_chi = S_chi T_{-v} on polynomials mod L^m, and (MP)(0) = chi^{-D} P(v).
3. Adjugate: B Z^h contains det(B) Z^h for random integer h x h matrices (so pi H contains det(B) Z_L^h).
4. Martingale average: for random finite filtrations with conditional success probabilities p_i >= p0,
   || (1/M) sum D_i - 1 ||_2 <= (M p0)^(-1/2), with D_i = 1_{A_i}/p_i, computed exactly.
5. Mass bookkeeping in the conjugate count: 5/16 > 1/4 margin and c0 = 1/(4 d0)."""
import itertools, random
from fractions import Fraction as Fr

def check_exponents():
    for g in [Fr(i,1000) for i in range(1,1000)]:
        if not ((1-g/4)**2 > 1-g and (1-g/4)*(1+g/8) < 1): return False
    e=Fr(1,8); return 3*e < 1-2*e

def polymul(a,b,mod):
    r={}
    for i,x in a.items():
        for j,y in b.items(): r[i+j]=(r.get(i+j,0)+x*y)%mod
    return r
def compose_affine(P,s,t,mod):
    """P(s*Z+t) as dict, s,t mod."""
    r={}; base={0:1}
    lin={0:t%mod,1:s%mod}
    for k in range(max(P,default=-1)+1):
        if k in P:
            for i,x in base.items(): r[i]=(r.get(i,0)+P[k]*x)%mod
        base=polymul(base,lin,mod)
    return {k:v for k,v in r.items() if v}
def check_marking(rng):
    L=3
    for _ in range(300):
        m=rng.randint(1,4); mod=L**m; D=rng.randint(0,6)
        P={k:rng.randrange(mod) for k in range(rng.randint(0,5)+1)}
        chi=rng.choice([c for c in range(1,mod) if c%L]); v=rng.randrange(mod)
        inv=pow(chi,-1,mod); sc=pow(inv,D,mod)
        S=lambda Q:{k:(sc*x)%mod for k,x in compose_affine(Q,inv,0,mod).items()}
        T=lambda Q,w:compose_affine(Q,1,-w,mod)
        lhs=T(S(P),(-chi*v)%mod); rhs=S(T(P,(-v)%mod))
        lhs={k:x for k,x in lhs.items() if x}; rhs={k:x for k,x in rhs.items() if x}
        if lhs!=rhs: return False
        val=sum(x*pow(v,k,mod) for k,x in P.items())%mod
        if lhs.get(0,0)!=(sc*val)%mod: return False
    return True

def det_int(M):
    from fractions import Fraction
    A=[[Fraction(x) for x in r] for r in M]; n=len(A); d=Fraction(1)
    for c in range(n):
        p=next((i for i in range(c,n) if A[i][c]!=0),None)
        if p is None: return 0
        if p!=c: A[c],A[p]=A[p],A[c]; d=-d
        d*=A[c][c]
        for i in range(c+1,n):
            f=A[i][c]/A[c][c]; A[i]=[x-f*y for x,y in zip(A[i],A[c])]
    return int(d)
def check_adjugate(rng):
    for _ in range(200):
        h=rng.randint(1,4); B=[[rng.randint(-5,5) for _ in range(h)] for _ in range(h)]
        d=det_int(B)
        if d==0: continue
        for j in range(h):
            # solve B x = d e_j: x = adj(B) e_j, must be integral
            x=[]
            for i in range(h):
                minor=[[B[r][c] for c in range(h) if c!=i] for r in range(h) if r!=j]
                x.append((-1)**(i+j)*(det_int(minor) if minor else 1))
            if [sum(B[r][c]*x[c] for c in range(h)) for r in range(h)]!=[d if r==j else 0 for r in range(h)]: return False
    return True

def check_martingale(rng):
    for _ in range(60):
        M=rng.randint(1,4); b=3; p0=Fr(1,rng.randint(2,4))
        # outcome space: sequences in {0..b-1}^M, each step uniform; A_i = random set of step-i values depending on history,
        # with conditional probability >= p0
        leaves=list(itertools.product(range(b),repeat=M))
        A={}
        for i in range(M):
            for hist in itertools.product(range(b),repeat=i):
                k=rng.randint(1,b)
                while Fr(k,b)<p0: k+=1
                A[hist]=set(rng.sample(range(b),k))
        tot=Fr(0)
        for lf in leaves:
            s=Fr(0)
            for i in range(M):
                S=A[lf[:i]]
                s+= (Fr(b,len(S)) if lf[i] in S else 0)
            tot+=(s/M-1)**2
        if tot/len(leaves) > 1/(M*p0): return False
    return True

if __name__=="__main__":
    rng=random.Random(11)
    print("1. scale and selection exponents, 999 values of gamma:", check_exponents())
    print("2. change of marking identity and (MP)(0) = chi^-D P(v), 300 cases mod 3^m:", check_marking(rng))
    print("3. B Z^h contains det(B) Z^h, 200 random matrices:", check_adjugate(rng))
    print("4. martingale average L2 bound (M p0)^(-1/2), 60 exact filtrations:", check_martingale(rng))
    print("5. conjugate count margin 1/2 - 3/16 = 5/16 > 1/4:", Fr(1,2)-Fr(3,16)>Fr(1,4))
