# Checks for abc §5 (Polarization of Witt polynomials): BCH sign matrices, sigma_d translation,
# commutator identity, and "positive commutator => Koszul freeness" on small cases. Self-written.
import itertools, random, math
import numpy as np
from fractions import Fraction as F
ok=True
def chk(c,m):
    global ok
    if not c: ok=False; print("FAIL",m)
# GF(2^k)
IRR={2:0b111,3:0b1011,4:0b10011}
def gmul(a,b,k):
    r=0
    while b:
        if b&1: r^=a
        b>>=1; a<<=1
        if a>>k&1: a^=IRR[k]
    return r
def tr(x,k):
    t=0; y=x
    for _ in range(k): t^=y; y=gmul(y,y,k)
    assert t in (0,1); return t
def bch(k,cols):
    Q=1<<k; rows=[]
    for u in range(Q):
        for w in range(Q):
            rows.append([(-1)**tr(gmul(u,x,k)^gmul(w,gmul(x,gmul(x,x,k),k),k),k) for x in cols])
    return np.array(rows,dtype=float)
for k in (2,3,4):
    Q=1<<k
    for f in sorted({2,min(Q,3),Q}):
        cols=random.sample(range(Q),f)
        A=bch(k,cols); n=A.shape[0]
        chk(np.allclose(A.T@A,n*np.eye(f)),f"2nd moment Q{Q} f{f}")
        for c4 in itertools.combinations(range(f),4):
            chk(abs(np.prod(A[:,list(c4)],axis=1).sum())<1e-9,f"4-col Q{Q}")
        for _ in range(200):
            v=np.random.randn(f)
            m4=((A@v)**4).sum(); pred=n*(3*(v@v)**2-2*(v**4).sum())
            chk(abs(m4-pred)<1e-8*max(1,abs(pred)) and m4<=3*n*(v@v)**2+1e-9,f"4th moment Q{Q} f{f}")
# sigma_d translation identity, exact
def sig(d,X):
    n=len(X); s=sum(math.prod(c) for c in itertools.combinations(X,d)) if d>0 else 1
    return F(s, math.comb(n,d))
for trial in range(200):
    n=random.randint(1,6); X=[F(random.randint(-9,9)) for _ in range(n)]; Z=F(random.randint(-9,9))
    for d in range(n+1):
        chk(sig(d,[x+Z for x in X])==sum(math.comb(d,kk)*sig(kk,X)*Z**(d-kk) for kk in range(d+1)),"sigma translation")
# commutator [x*,x] on truncated polys: (q-1-2d)
for q in range(2,8):
    for d in range(q):
        up=(d+1)*(q-1-d) if d<q-1 else 0
        chk(up-d*(q-d)==q-1-2*d,f"commutator q{q} d{d}")
# Koszul: positivity => freeness. q=2, BCH n=16 (Q=4), f columns.
def free_range(A,q,kmax):
    n,f=A.shape
    mons={0:[()]}
    # q=2 only: monomials = subsets
    res=[]
    for kdeg in range(1,kmax+1):
        tgt=list(itertools.combinations(range(n),kdeg)); idx={m:i for i,m in enumerate(tgt)}
        src=list(itertools.combinations(range(n),kdeg-1))
        M=np.zeros((len(tgt),f*len(src)))
        for j in range(f):
            for si,s in enumerate(src):
                ss=set(s)
                for i in range(n):
                    if i not in ss:
                        M[idx[tuple(sorted(ss|{i}))],j*len(src)+si]+=A[i,j]
        rk=np.linalg.matrix_rank(M)
        res.append(len(tgt)-rk)  # dim (S/(E))_k
    return res
def series_pred(n,f,kmax):
    # coefficients of (1-z)^f (1+z)^n
    p=[math.comb(n,i) for i in range(n+1)]
    for _ in range(f):
        p=[p[i]-(p[i-1] if i>0 else 0) for i in range(len(p))]+[-p[-1]]
    return p[:kmax+1]
def min_comm_eig(A,q,kdeg):
    n,f=A.shape; best=1e9
    for S in itertools.combinations(range(n),kdeg):
        d=np.zeros(n); d[list(S)]=1
        Mx=(A.T*(q-1-2*d))@A
        best=min(best,np.linalg.eigvalsh(Mx)[0])
    return best
for f in (2,3,4):
    A=bch(2,list(range(f))); n=16
    kmax=5
    hq=free_range(A,2,kmax); pr=series_pred(n,f,kmax)
    pos=[min_comm_eig(A,2,kk) for kk in range(0,kmax+1)]
    Kpos=max([kk for kk in range(kmax+1) if all(p>1e-9 for p in pos[:kk+1])],default=-1)
    Kfree=max([kk for kk in range(kmax+1) if all(hq[t-1]==pr[t] for t in range(1,kk+1))],default=0)
    print(f"f={f}: commutator positive through degree {Kpos}; Hilbert identity holds through degree {Kfree}; dims {hq} pred {pr[1:]}",flush=True)
    chk(Kfree>=Kpos,f"positivity implies freeness f{f}")
print("ALL PASS" if ok else "SOME FAIL")
