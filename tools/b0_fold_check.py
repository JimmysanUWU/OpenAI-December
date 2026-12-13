# Round 9 trap checks on the B0 folding repair (Lean Fold/IntegralWord.lean, Fold/HermiteBridge.lean,
# Transport/HermiteMatrix.lean), redone in exact integer arithmetic. Own code, standard library only.
import random, itertools
from fractions import Fraction
from math import comb, factorial
random.seed(2026)
ok=True
def rep(name,cond,extra=''):
    global ok
    ok&=bool(cond); print(('PASS' if cond else 'FAIL'),name,extra)
def matmul(A,B):
    n=len(A); return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(n)]
def eye(n): return [[int(i==j) for j in range(n)] for i in range(n)]
def E(n,i,j,t):
    M=eye(n); M[i][j]=t; return M
def inv_unitri(A):
    n=len(A); X=eye(n)
    for j in range(n):
        for i in range(j-1,-1,-1):
            X[i][j]=-sum(A[i][k]*X[k][j] for k in range(i+1,j+1))
    return X

# 1. U_n(Z) with simple roots e_{i,i+1}; root (i,j) has step j-i. Words in simple letters e_{i,i+1}(t) with l | t
#    have entry (i,j) divisible by l^{j-i} (so mod l alone would not do, and mod l^s, s = n-1, always does)
good=True
for n in range(3,7):
    for l in (2,3,5,7):
        for _ in range(40):
            M=eye(n)
            for _ in range(random.randint(1,25)):
                i=random.randrange(n-1); M=matmul(M,E(n,i,i+1,l*random.randint(-4,4)))
            good&=all(M[i][j]%(l**(j-i))==0 for i in range(n) for j in range(i+1,n))
rep("words in l-divisible simple letters have entry (i,j) divisible by l^(j-i) (n = 3..6)",good)
# 2. conversely e_{ij}(l^{j-i} d) is such a word: nested commutators [e_ik(a), e_kj(b)] = e_ij(ab), length 4^(step-1) <= 8^s
def word_for(n,i,j,z,l):
    # returns list of (k, t) simple letters with product e_{ij}(z), requires l^{j-i} | z
    if j==i+1: return [(i,z)]
    k=i+1
    a=z//(l**(j-k)); b=l**(j-k)     # e_ik(a) with l^{k-i}|a, e_kj(b) with l^{j-k} | b
    A=word_for(n,i,k,a,l); B=word_for(n,k,j,b,l)
    Ai=[(p,-t) for (p,t) in reversed(A)]; Bi=[(p,-t) for (p,t) in reversed(B)]
    return A+B+Ai+Bi
good=True; maxlen=0
for n in range(3,7):
    for l in (2,3,5):
        for i in range(n):
            for j in range(i+2,n):
                z=l**(j-i)*random.randint(-9,9)
                w=word_for(n,i,j,z,l); maxlen=max(maxlen,len(w))
                M=eye(n)
                for (p,t) in w: M=matmul(M,E(n,p,p+1,t))
                good&= M==E(n,i,j,z) and all(t%l==0 for (_,t) in w) and len(w)<=4**(j-i-1) and len(w)<=8**(n-1)
rep("e_ij(l^(j-i) d) is a word of l-divisible simple letters of length 4^(step-1), within 8^s",good,f"max length {maxlen}")
# 3. ordered product: x = prod over roots of e_r(x_r) with the matrix entries as parameters (order: by column, last first,
#    and inside a column by row ascending). So x = 1 mod l^s splits into root factors each l^{step}-divisible.
good=True
for n in range(3,7):
    for _ in range(50):
        x=eye(n)
        for i in range(n):
            for j in range(i+1,n): x[i][j]=random.randint(-50,50)
        P=eye(n)
        for j in range(n-1,0,-1):
            for i in range(j):
                P=matmul(P,E(n,i,j,x[i][j]))
        good&= P==x
rep("x = product of e_ij(x_ij) over roots (columns from last to first): matrix entries are the root parameters",good)

# 4. Hermite node-change matrix with Taylor (divided-power) sampling: integer entries, polynomial in the shift,
#    matrix(t) = matrix(0) mod l when l | t, matrix(0) block lower-triangular-by-node with nonzero det mod l whenever m <= l
def polymul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): r[i+j]+=x*y
    return r
def polypow(a,k):
    r=[1]
    for _ in range(k): r=polymul(r,a)
    return r
def taylor_coeff(f,x0,k):  # coefficient of (X-x0)^k in f, exact
    return sum(c*comb(d,k)*x0**(d-k) for d,c in enumerate(f) if d>=k)
def fundamental(m,nu,j):
    jn,jo=j
    f=polypow([-jn,1],jo)
    for k in range(m):
        if k!=jn: f=polymul(f,polypow([-k,1],nu))
    return f
def hmatrix(m,nu,t):
    slots=[(a,b) for a in range(m) for b in range(nu)]
    return [[taylor_coeff(fundamental(m,nu,j),t+i[0],i[1]) for j in slots] for i in slots],slots
def det_mod(M,p):
    M=[[x%p for x in r] for r in M]; n=len(M); d=1
    for c in range(n):
        piv=next((r for r in range(c,n) if M[r][c]),None)
        if piv is None: return 0
        if piv!=c: M[c],M[piv]=M[piv],M[c]; d=-d
        d=d*M[c][c]%p; inv=pow(M[c][c],p-2,p)
        for r in range(c+1,n):
            f=M[r][c]*inv%p
            for k in range(c,n): M[r][k]=(M[r][k]-f*M[c][k])%p
    return d%p
def det_q(M):
    M=[[Fraction(x) for x in r] for r in M]; n=len(M); d=Fraction(1)
    for c in range(n):
        piv=next((r for r in range(c,n) if M[r][c]!=0),None)
        if piv is None: return 0
        if piv!=c: M[c],M[piv]=M[piv],M[c]; d=-d
        d*=M[c][c]
        for r in range(c+1,n):
            f=M[r][c]/M[c][c]
            for k in range(c,n): M[r][k]-=f*M[c][k]
    return d
primes=[2,3,5,7,11,13]
good_cong=good_det=good_off=good_q=True; notes=[]
for m in range(1,5):
    for nu in range(1,4):
        M0,slots=hmatrix(m,nu,0)
        good_q&= det_q(M0)!=0
        for a,i in enumerate(slots):
            for b,j in enumerate(slots):
                if i[0]!=j[0]: good_off&= M0[a][b]==0
        for p in primes:
            if m<=p:
                good_det&= det_mod(M0,p)!=0
            for _ in range(3):
                t=p*random.randint(-6,6); Mt,_=hmatrix(m,nu,t)
                good_cong&= all((Mt[a][b]-M0[a][b])%p==0 for a in range(len(slots)) for b in range(len(slots)))
        # the factorial-free point: nu can exceed l and the det is still a unit mod l
        if nu>2 and m<=2: notes.append((m,nu,det_mod(M0,2)))
rep("Hermite matrix(0) has nonzero determinant over Q (m <= 4, nu <= 3)",good_q)
rep("matrix(0) vanishes off the node-diagonal blocks (fundamental_off)",good_off)
rep("matrix(t) = matrix(0) mod l whenever l | t",good_cong)
rep("det matrix(0) is a unit mod every prime l >= m, with no condition on nu (Taylor coefficients, no factorials)",good_det, f"e.g. (m,nu,det mod 2) {notes}")
# 5. the correction: lift the same-block entries of a left inverse mod l to [0,l); B R = 1 mod l and row sums <= l*card
def inv_mod(M,p):
    n=len(M); A=[[x%p for x in r]+[int(i==j) for j in range(n)] for i,r in enumerate(M)]
    for c in range(n):
        piv=next(r for r in range(c,n) if A[r][c]%p)
        A[c],A[piv]=A[piv],A[c]; iv=pow(A[c][c],p-2,p)
        A[c]=[x*iv%p for x in A[c]]
        for r in range(n):
            if r!=c and A[r][c]:
                f=A[r][c]; A[r]=[(x-f*y)%p for x,y in zip(A[r],A[c])]
    return [r[n:] for r in A]
good=True
for (m,nu,p) in [(2,2,3),(3,2,5),(3,3,7),(4,2,5),(4,3,11)]:
    t=p*random.randint(1,5); R,slots=hmatrix(m,nu,t); n=len(slots)
    A=inv_mod(R,p)
    B=[[A[a][b] if slots[a][0]==slots[b][0] else 0 for b in range(n)] for a in range(n)]
    BR=matmul(B,R)
    good&= all((BR[a][b]-int(a==b))%p==0 for a in range(n) for b in range(n))
    good&= all(sum(abs(x) for x in row)<=p*n for row in B) and det_mod(B,p)!=0
rep("block-lifted left inverse B: B R = 1 mod l, entries in [0,l), row sums <= l*card, so height grows by log(1 + l*card)",good)
print("ALL PASS" if ok else "SOME FAIL")
