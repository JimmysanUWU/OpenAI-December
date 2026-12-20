"""BSD Def 3.36 / Thm 3.38: the normalized Newton matrix (p-ordering of rows) is
lower triangular with unit diagonal and integral entries over Z_p, hence invertible
over Z_p; the plain binomial matrix often is not. Control: a non-minimal choice of
the next row breaks integrality or unit pivots."""
import random
from fractions import Fraction
def vp(x,p):
    if x==0: return 10**9
    x=abs(x); v=0
    while x%p==0: x//=p; v+=1
    return v
def newton(rows,p,greedy=True):
    rem=list(rows); order=[]; ds=[]
    while rem:
        def val(i):
            q=1
            for k in order: q*=(i-k)
            return vp(q,p)
        vals=[(val(i),i) for i in rem]
        d,i = min(vals) if greedy else max(vals)
        if not greedy: d=min(v for v,_ in vals)
        order.append(i); ds.append(d); rem.remove(i)
    n=len(order); M=[[None]*n for _ in range(n)]
    for l in range(n):
        for j in range(n):
            q=1
            for k in order[:j]: q*=(order[l]-k)
            M[l][j]=Fraction(q,p**ds[j])
    return order,M
def ok(M,p):
    n=len(M)
    for l in range(n):
        for j in range(n):
            e=M[l][j]
            if e.denominator%p==0: return False
            if j>l and e!=0: return False
        if vp(M[l][l].numerator,p)!=0: return False
    return True
def det(A):
    A=[[Fraction(x) for x in r] for r in A]; n=len(A); d=Fraction(1)
    for c in range(n):
        piv=next((r for r in range(c,n) if A[r][c]!=0),None)
        if piv is None: return 0
        if piv!=c: A[c],A[piv]=A[piv],A[c]; d=-d
        d*=A[c][c]
        for r in range(c+1,n):
            f=A[r][c]/A[c][c]
            A[r]=[a-f*b for a,b in zip(A[r],A[c])]
    return int(d)
random.seed(1); good=bad=0; ctl_break=0; binom_sing=0
from math import comb
for t in range(400):
    p=random.choice([2,3,5]); n=random.randint(2,7)
    rows=random.sample(range(-30,31),n)
    _,M=newton(rows,p); good+=ok(M,p); bad+= not ok(M,p)
    _,C=newton(rows,p,greedy=False); ctl_break+= not ok(C,p)
    # binomial matrix (comb(i,j)) with rows sorted, det mod p
    rs=sorted(rows); B=[[comb(i-rs[0],j) for j in range(n)] for i in rs]
    if det(B)%p==0: binom_sing+=1
# Example 3.37
_,M=newton([0,2],2)
ex=[[int(x) for x in r] for r in M]
print("Example 3.37 Newton matrix:",ex)
print(f"newton ok {good}/400, fail {bad}; control (max-valuation choice) breaks {ctl_break}/400; binomial singular mod p {binom_sing}/400")
print("PASS" if bad==0 and ex==[[1,0],[1,1]] and ctl_break>0 else "FAIL")
