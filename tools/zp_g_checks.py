"""Exact checks of the finite algebra in ZP section G (generation of transverse flags).
1. Symmetric Kummer block (thm:tangent): with E = H (x) Sym^r and N_E = N_H(x)1 + 1(x)N_S,
   coker N_E has dimension dim H, v -> [v (x) e_0] is onto it, and [v(x)e_j] = [(-N_H)^j v (x) e_0],
   whenever r >= rk H. Control: r too small loses dimension.
2. Detection (lem:detection): for A = iota a pi (so A^2 = 0), [A,[A,D]] = -2 A C A with C = pi D iota.
3. lem:principal: a = 2(i'-j)-(d'-m) copies of G_m and b = (d'-m)-(i'-j) copies of (P1xP1)-Delta
   move (m,j) to (d',i').
4. Hodge symmetry count (lem:cusp calibration): sum_{p>p0} dim(F^p cap W_m) = sum_{a<=m} (a/2-p0) dim Gr_a.
5. Self-intersection sign (thm:seed checkpoint): the h^p coefficient of (1+h)^(M-p)(1+e h)^(-1)
   has sign (-1)^p and size about e^p for large e.
Exact rational arithmetic, no dependencies."""
import random
from fractions import Fraction as Fr

def rank(M):
    M=[row[:] for row in M]; r=0; rows=len(M); cols=len(M[0]) if M else 0
    for c in range(cols):
        p=next((i for i in range(r,rows) if M[i][c]!=0),None)
        if p is None: continue
        M[r],M[p]=M[p],M[r]
        for i in range(rows):
            if i!=r and M[i][c]!=0:
                f=M[i][c]/M[r][c]; M[i]=[a-f*b for a,b in zip(M[i],M[r])]
        r+=1
    return r

def mm(A,B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def kron(A,B):
    return [[A[i//len(B)][j//len(B[0])]*B[i%len(B)][j%len(B[0])] for j in range(len(A[0])*len(B[0]))] for i in range(len(A)*len(B))]
def eye(n): return [[Fr(int(i==j)) for j in range(n)] for i in range(n)]
def add(A,B): return [[a+b for a,b in zip(r,s)] for r,s in zip(A,B)]
def inv(A):
    n=len(A); M=[A[i][:]+eye(n)[i] for i in range(n)]
    for c in range(n):
        p=next(i for i in range(c,n) if M[i][c]!=0); M[c],M[p]=M[p],M[c]
        pv=M[c][c]; M[c]=[x/pv for x in M[c]]
        for i in range(n):
            if i!=c and M[i][c]!=0:
                f=M[i][c]; M[i]=[a-f*b for a,b in zip(M[i],M[c])]
    return [row[n:] for row in M]

def random_nilpotent(n,rng):
    # random Jordan type, conjugated by a random integer matrix of determinant +-1-ish (invertible)
    sizes=[]; left=n
    while left: s=rng.randint(1,left); sizes.append(s); left-=s
    J=[[Fr(0)]*n for _ in range(n)]; pos=0
    for s in sizes:
        for t in range(s-1): J[pos+t+1][pos+t]=Fr(1)
        pos+=s
    while True:
        P=[[Fr(rng.randint(-3,3)) for _ in range(n)] for _ in range(n)]
        if rank(P)==n: break
    return mm(mm(P,J),inv(P)), max(sizes)

def kummer(n,r,rng):
    NH,a=random_nilpotent(n,rng)
    NS=[[Fr(int(i==j+1)) for j in range(r+1)] for i in range(r+1)]   # e_j -> e_{j+1}, e_r -> 0
    NE=add(kron(NH,eye(r+1)),kron(eye(n),NS))
    dimE=n*(r+1); rk=rank(NE); cok=dimE-rk
    e0=[[Fr(int(i==0))] for i in range(r+1)]
    inc=kron(eye(n),e0)                                                   # v -> v (x) e_0
    onto = rank([NE[i]+inc[i] for i in range(dimE)])==dimE
    rel=True
    for j in range(r+1):
        ej=[[Fr(int(i==j))] for i in range(r+1)]
        Pw=eye(n)
        for _ in range(j): Pw=mm(Pw,[[-x for x in row] for row in NH])
        diff=add(kron(eye(n),ej),[[-x for x in row] for row in kron(Pw,e0)])  # columns v(x)e_j - (-N)^j v (x) e_0
        rel &= rank([NE[i]+diff[i] for i in range(dimE)])==rk
    return cok, onto, rel, a

def detection(rng,nH=3,nZ=3):
    n=nH+nZ
    a=[[Fr(rng.randint(-5,5)) for _ in range(nZ)] for _ in range(nH)]
    A=[[Fr(0)]*n for _ in range(n)]
    for i in range(nH):
        for j in range(nZ): A[i][nH+j]=a[i][j]            # E = H (+) Z, A: Z -> H
    D=[[Fr(rng.randint(-5,5)) for _ in range(n)] for _ in range(n)]
    AD=add(mm(A,D),[[-x for x in row] for row in mm(D,A)])
    lhs=add(mm(A,AD),[[-x for x in row] for row in mm(AD,A)])
    C=[[D[nH+i][j] for j in range(nH)] for i in range(nZ)]  # pi D iota : H -> Z
    ACA=[[Fr(0)]*n for _ in range(n)]
    blk=mm(mm(a,C),a)
    for i in range(nH):
        for j in range(nZ): ACA[i][nH+j]=-2*blk[i][j]
    return lhs==ACA and mm(A,A)==[[0]*n for _ in range(n)]

def principal(rng):
    m,j=rng.randint(1,9),rng.randint(0,9)
    i2=j+rng.randint(5,20)                     # i'
    d2=m+rng.randint(i2-j,2*(i2-j))            # d' with both counts >= 0
    a=2*(i2-j)-(d2-m); b=(d2-m)-(i2-j)
    return a>=0 and b>=0 and m+a+2*b==d2 and j+a+b==i2

def hodge_count(rng):
    p0=-1; ok=True
    h={}
    for wt in range(0,6):
        for p in range(0,wt+1):
            q=wt-p
            if (q,p) in h: h[(p,q)]=h[(q,p)]
            else: h[(p,q)]=rng.randint(0,3)
    for m in range(0,6):
        lhs=sum(h[(pp,aa-pp)] for aa in range(0,m+1) for p in range(p0+1,aa+1) for pp in range(p,aa+1))
        rhs=sum((Fr(aa,2)-p0)*sum(h[(pp,aa-pp)] for pp in range(0,aa+1)) for aa in range(0,m+1))
        ok&= lhs==rhs
    return ok

def selfint(p,M,e):
    # coefficient of h^p in (1+h)^(M-p) * sum_k (-e h)^k
    from math import comb
    return sum(comb(M-p,p-k)*(-e)**k for k in range(0,p+1))

if __name__=="__main__":
    rng=random.Random(20261213)
    bad=0; tot=0
    for n in range(1,6):
        for _ in range(3):
            r=n; cok,onto,rel,a=kummer(n,r,rng); tot+=1
            bad+= not (cok==n and onto and rel)
    print(f"1. symmetric Kummer block, r = dim H, {tot} cases: coker dim = dim H, onto from e_0, relation holds: {bad==0}")
    # control: r+1 smaller than the largest Jordan block
    rng2=random.Random(7); fails=0; ctl=0
    while ctl<5:
        cok,onto,rel,a=kummer(5,1,rng2)
        if a>2: ctl+=1; fails+= (cok<5)
    print(f"   control r = 1 with a Jordan block of size > 2, {ctl} cases: coker dimension drops below dim H in all: {fails==ctl}")
    print("2. [A,[A,D]] = -2ACA and A^2 = 0, 20 random cases:", all(detection(rng) for _ in range(20)))
    print("3. lem:principal copy counts, 200 random cases:", all(principal(rng) for _ in range(200)))
    print("4. Hodge symmetry count, 50 random symmetric Hodge diamonds:", all(hodge_count(rng) for _ in range(50)))
    ok=all((selfint(p,M,e)>0)==(p%2==0) and selfint(p,M,e)!=0 for p in range(1,6) for M in range(p,p+6) for e in [50,200,1000])
    print("5. self-intersection h^p coefficient has sign (-1)^p for e in {50,200,1000}, p <= 5:", ok)
