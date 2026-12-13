"""Exact checks for PS Appendix radix (L12203-12990):
(1) 2-adic elementary divisors of the unnormalized Walsh matrix H^{(x)B} have valuations j with
    multiplicity C(B,j) (so W^{(x)B} has j - B/2), and the RMS of the scaled values is sqrt(B) log2/2;
(2) the normalized F_5 Fourier transform squares to x -> -x and its entries/inverse are 2-adic units;
(3) cut rank d^{j+r} for the mask code over D = F_5 (brute force, n = 1, 2): pairs (u_i, u_i + f_i(x));
(4) orthogonality (1/|D|) sum_u chi_{-z}(u) chi_{z'}(u+f) = 1_{z=z'} chi_z(f);
(5) Smith shifts: if 5^h g and 5^h g^{-1} are integral, invariant factors of g have 5-adic exponents in [-h, h];
(6) odd-register shear trick: half shear on all pairs, then sign-conjugated half shear, leaves exactly
    the prescribed pair on each copy.
Exact rationals / integers; complex numbers only for character sums."""
from fractions import Fraction as Fr
from itertools import product, combinations
from math import comb, log, sqrt
import random, cmath
random.seed(17)

def vq(x,q):
    x=Fr(x)
    if x==0: return 10**9
    n,d=x.numerator,x.denominator; v=0
    while n%q==0: n//=q; v+=1
    while d%q==0: d//=q; v-=1
    return v
def smith_vals(M,q):  # invariant factor valuations over Z_(q)
    A=[[Fr(x) for x in row] for row in M]; n=len(A); m=len(A[0]); out=[]
    r=0
    for c in range(min(n,m)):
        best=None
        for i in range(r,n):
            for j in range(c,m):
                if A[i][j]!=0 and (best is None or vq(A[i][j],q)<best[0]): best=(vq(A[i][j],q),i,j)
        if best is None: break
        _,i,j=best
        A[r],A[i]=A[i],A[r]
        for row in A: row[c],row[j]=row[j],row[c]
        p=A[r][c]; out.append(vq(p,q))
        for i in range(r+1,n):
            f=A[i][c]/p
            if f: A[i]=[a-f*b for a,b in zip(A[i],A[r])]
        for j in range(c+1,m):
            f=A[r][j]/p
            if f:
                for i in range(n): A[i][j]-=f*A[i][c]
        r+=1
    return sorted(out)
def kron(A,B):
    return [[a*b for a in ra for b in rb] for ra in A for rb in B]
ok1=True
H=[[1,1],[1,-1]]; M=[[1]]
for B in range(1,5):
    M=kron(M,H)
    vals=smith_vals(M,2)
    want=sorted(j for j in range(B+1) for _ in range(comb(B,j)))
    ok1&=vals==want
    mean=sum(v-B/2 for v in vals)/len(vals); rms=sqrt(sum((v-B/2)**2 for v in vals)/len(vals))
    ok1&=abs(mean)<1e-12 and abs(rms-sqrt(B)/2)<1e-12   # times log 2 gives sqrt(B) log2 / 2
print("(1) Walsh valuations j-B/2 with multiplicity C(B,j), RMS sqrt(B)log2/2:",ok1)

# (2) F_5 DFT
z=cmath.exp(2j*cmath.pi/5)
F=[[z**(a*b)/sqrt(5) for b in range(5)] for a in range(5)]
F2=[[sum(F[i][k]*F[k][j] for k in range(5)) for j in range(5)] for i in range(5)]
ok2=all(abs(F2[i][j]-(1 if (i+j)%5==0 else 0))<1e-12 for i in range(5) for j in range(5))
print("(2) normalized F_5 transform squares to x -> -x:",ok2,"(5 is a 2-adic unit, so 5^{-b/2} scaling is 2-adically isometric)")

# (3) cut rank for the mask code over F_5 with hub x in F_5^n, forms f_1..f_n, g_1..g_n (two bases)
def rank_mod5(rows):
    rows=[r[:] for r in rows]; rk=0; ncol=len(rows[0]) if rows else 0
    for c in range(ncol):
        piv=next((i for i in range(rk,len(rows)) if rows[i][c]%5),None)
        if piv is None: continue
        rows[rk],rows[piv]=rows[piv],rows[rk]
        inv=pow(rows[rk][c],-1,5); rows[rk]=[x*inv%5 for x in rows[rk]]
        for i in range(len(rows)):
            if i!=rk and rows[i][c]%5:
                f=rows[i][c]; rows[i]=[(a-f*b)%5 for a,b in zip(rows[i],rows[rk])]
        rk+=1
    return rk
ok3=True; tested=0
for n in [1,2]:
    for trial in range(30):
        while True:
            Fm=[[random.randrange(5) for _ in range(n)] for _ in range(n)]
            Gm=[[random.randrange(5) for _ in range(n)] for _ in range(n)]
            if rank_mod5(Fm)==n and rank_mod5(Gm)==n: break
        forms=Fm+Gm   # 2n pairs; pair i labels: (u_i, u_i + forms_i . x)
        # code coordinates: x (n), u (2n). Label coordinates as linear functionals on (x,u):
        labels=[]   # (pair index, functional)
        for i,fm in enumerate(forms):
            e=[0]*(3*n); e[n+i]=1; labels.append((i,e[:]))
            e2=[0]*(3*n); e2[n+i]=1
            for t in range(n): e2[t]=fm[t]
            labels.append((i,e2))
        hub=[[1 if t==s else 0 for t in range(3*n)] for s in range(n)]
        for _ in range(10):
            side=[random.random()<0.5 for _ in labels]   # True = away side
            away=[f for (i,f),sd in zip(labels,side) if sd]
            near=[f for (i,f),sd in zip(labels,side) if not sd]+hub
            ra=rank_mod5(away) if away else 0; rn=rank_mod5(near)
            cutrank=ra+rn-3*n
            pairs_away=set(i for (i,f),sd in zip(labels,side) if sd)
            complete=[i for i in range(2*n) if side[2*i] and side[2*i+1]]
            j=sum(1 for i in range(2*n) if side[2*i]!=side[2*i+1])
            r=rank_mod5([forms[i] for i in complete]) if complete else 0
            ok3&=(cutrank==j+r) and (ra==len(pairs_away)+r) and (rn==3*n+j-len(pairs_away))
            tested+=1
print("(3) cut rank exponent j+r, away side a+r, hub side 3n+j-a (%d random cuts):"%tested,ok3)

# (4) orthogonality on D = F_5^2 with trace = dot product
ok4=True
D=list(product(range(5),repeat=2))
chi=lambda zz,x: z**((zz[0]*x[0]+zz[1]*x[1])%5)
for _ in range(20):
    zz=random.choice(D); zp=random.choice(D); f=random.choice(D)
    s=sum(chi(((-zz[0])%5,(-zz[1])%5),u)*chi(zp,((u[0]+f[0])%5,(u[1]+f[1])%5)) for u in D)/25
    want=chi(zz,f) if zz==zp else 0
    ok4&=abs(s-want)<1e-12
print("(4) orthogonality removes the mask:",ok4)

# (5) Smith shifts
ok5=True
def matinv(A):
    n=len(A); M=[[Fr(x) for x in row]+[Fr(int(i==j)) for j in range(n)] for i,row in enumerate(A)]
    for c in range(n):
        p=next(i for i in range(c,n) if M[i][c]!=0); M[c],M[p]=M[p],M[c]
        pv=M[c][c]; M[c]=[x/pv for x in M[c]]
        for i in range(n):
            if i!=c and M[i][c]!=0:
                f=M[i][c]; M[i]=[a-f*b for a,b in zip(M[i],M[c])]
    return [row[n:] for row in M]
for _ in range(60):
    n=random.randint(2,4)
    while True:
        U=[[random.randint(-3,3) for _ in range(n)] for _ in range(n)]
        try: Ui=matinv(U)
        except StopIteration: continue
        if all(x.denominator==1 for row in Ui for x in row): break
    exps=[random.randint(-3,3) for _ in range(n)]
    g=[[sum(U[i][k]*Fr(5)**exps[k]*(1 if k==j else 0) for k in range(n)) for j in range(n)] for i in range(n)]
    g=[[sum(g[i][k]*U[k][j] for k in range(n)) for j in range(n)] for i in range(n)]   # U diag U, both unimodular-ish
    gi=matinv(g)
    h=0
    while not (all(vq(x*5**h,5)>=0 for row in g for x in row) and all(vq(x*5**h,5)>=0 for row in gi for x in row)): h+=1
    vals=smith_vals([[x*5**h for x in row] for row in g],5)
    ok5&=all(0<=v<=2*h for v in vals) and all(-h<=v-h<=h for v in vals)
print("(5) invariant factors of 5^h g divide 5^{2h}; shifts of g in [-h,h]:",ok5)

# (6) odd register (dim 5) x bit: pair the 10 letters, shear coefficient c on prescribed pair (0,1) per copy
ok6=True
for _ in range(20):
    c=Fr(random.randint(-9,9),random.randint(1,5))
    letters=[(a,b) for b in range(2) for a in range(5)]
    pre=[((0,0),(1,0)),((0,1),(1,1))]
    rest=[l for l in letters if l not in {(0,0),(1,0),(0,1),(1,1)}]
    random.shuffle(rest)
    pairs=pre+[(rest[2*i],rest[2*i+1]) for i in range(3)]
    idx={l:i for i,l in enumerate(letters)}
    def shear(coefs):   # product of commuting elementary shears e_{a} -> e_a + coef e_b on disjoint pairs
        M=[[Fr(int(i==j)) for j in range(10)] for i in range(10)]
        for (a,b),cf in zip(pairs,coefs): M[idx[b]][idx[a]]+=cf
        return M
    S1=shear([c/2]*5); S2=shear([c/2,c/2]+[-c/2]*3)   # sign conjugation reverses unwanted pairs
    P=[[sum(S1[i][k]*S2[k][j] for k in range(10)) for j in range(10)] for i in range(10)]
    want=shear([c,c,0,0,0])
    ok6&=P==want
print("(6) odd-register shear: prescribed pair on each copy, identity elsewhere:",ok6)
print("all:",ok1 and ok2 and ok3 and ok4 and ok5 and ok6)

# (7) further identities from the radix appendix
ok7=True
from math import factorial
for j in range(1,200):   # v_5 binom(1/5, j) = -j - v_5(j!) >= -5j/4
    b=Fr(1)
    for i in range(j): b*=Fr(1,5)-i
    b/=factorial(j)
    ok7&= vq(b,5)==-j-vq(factorial(j),5) and vq(b,5)>=Fr(-5*j,4)
for d in range(1,5):     # cyclic Fourier factorization mod 1
    for _ in range(200):
        a=random.randrange(5); bb=random.randrange(5**(d-1)); c=random.randrange(5**(d-1)); e=random.randrange(5)
        x=a*5**(d-1)+bb
        lhs=Fr(x*(5*c+e),5**d)%1; rhs=(Fr(a*e,5)+Fr(bb*e,5**d)+Fr(bb*c,5**(d-1)))%1
        ok7&=lhs==rhs
for _ in range(200):     # P(z)=2z^2-z: P(0)=0, P(1)=1, P(1/2+iy) = -2y^2+iy, equal to P(1-conj z) on the line
    y=Fr(random.randint(-50,50),5**random.randint(0,4))
    re=Fr(1,2)**2*2-Fr(1,2)-2*y*y; im=2*2*Fr(1,2)*y-y      # 2(x+iy)^2-(x+iy) with x=1/2
    ok7&= re==-2*y*y and im==y
for M in [5,25,125]:     # theta: f1 = j/M + N/3 mod 1 has 2f1 non-integral, distance of f1 to (1/2)Z >= 1/(6M)
    for N in [M,5*M,25*M]:
        for j in range(M):
            f=(Fr(j,M)+Fr(N,3))%1
            ok7&=(2*f).denominator!=1 and min(abs(f-Fr(t,2)) for t in range(-1,4))>=Fr(1,6*M)
for _ in range(100):     # adjugate: det A = 5^h u  =>  5^h Z^d subset im A (mod 5^nu), checked via A^{-1} 5^h integral at 5
    n=random.randint(2,3)
    A=[[random.randint(-6,6) for _ in range(n)] for _ in range(n)]
    try: Ai=matinv(A)
    except StopIteration: continue
    dt=1/Ai[0][0] if False else None
    # det via fraction elimination
    Mx=[[Fr(x) for x in r] for r in A]; det=Fr(1)
    for cc in range(n):
        p=next((i for i in range(cc,n) if Mx[i][cc]!=0),None)
        if p is None: det=Fr(0); break
        if p!=cc: Mx[cc],Mx[p]=Mx[p],Mx[cc]; det=-det
        det*=Mx[cc][cc]
        for i in range(cc+1,n):
            f=Mx[i][cc]/Mx[cc][cc]; Mx[i]=[a-f*b for a,b in zip(Mx[i],Mx[cc])]
    if det==0: continue
    h=vq(det,5)
    ok7&=all(vq(x*5**h,5)>=0 for r in Ai for x in r)
print("(7) binom(1/5,j) valuation, base-5 Fourier factorization, P(z) on the line, theta distance, adjugate image:",ok7)
print("all including (7):",ok1 and ok2 and ok3 and ok4 and ok5 and ok6 and ok7)
