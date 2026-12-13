# Brute-force check of the two counting facts in the deduction of ZP prop:orbit:
# (1) |Ann of L in (Z/2^m)^n| = 2^{m c + sum_i min(l_i, m)}, L spanned by rows of an integer matrix,
#     c = n - rank, 2^{l_i} the 2-parts of the nonzero elementary divisors;
# (2) |G| <= 2^{n j} |2^j G| for any subgroup G of (Z/2^m)^n.
import itertools, random
random.seed(5)
def v2(x):
    x=abs(x); k=0
    while x%2==0: x//=2; k+=1
    return k
def two_adic_divisors(M,n):
    # Gaussian elimination over Z_(2): pivot on min valuation entry
    A=[row[:] for row in M]; divs=[]
    from fractions import Fraction
    A=[[Fraction(x) for x in r] for r in A]
    rows=list(range(len(A))); cols=list(range(n))
    while True:
        best=None
        for i in rows:
            for j in cols:
                if A[i][j]!=0:
                    val=v2(A[i][j].numerator)-v2(A[i][j].denominator)
                    if best is None or val<best[0]: best=(val,i,j)
        if best is None: break
        val,i,j=best; divs.append(val); p=A[i][j]
        for r in rows:
            if r!=i and A[r][j]!=0:
                f=A[r][j]/p; A[r]=[a-f*b for a,b in zip(A[r],A[i])]
        for c in cols:
            if c!=j and A[i][c]!=0:
                f=A[i][c]/p
                for r in rows: A[r][c]-=f*A[r][j]
        rows.remove(i); cols.remove(j)
    return divs
bad=0; tests=0
for trial in range(300):
    n=random.choice([2,3]); m=random.choice([2,3,4]); k=random.randint(1,3)
    M=[[random.choice([0,1,2,3,4,6,8,12,16,-2,-4,5]) for _ in range(n)] for _ in range(k)]
    divs=two_adic_divisors(M,n); c=n-len(divs)
    N=2**m
    ann=[x for x in itertools.product(range(N),repeat=n) if all(sum(a*b for a,b in zip(r,x))%N==0 for r in M)]
    pred=2**(m*c+sum(min(l,m) for l in divs))
    tests+=1
    if len(ann)!=pred: bad+=1; print('SNF mismatch',M,m,len(ann),pred)
    for j in range(0,m+1):
        img={tuple((2**j*a)%N for a in x) for x in ann}
        if len(ann) > 2**(n*j)*len(img): bad+=1; print('j bound fails',M,m,j)
print('tests',tests,'failures',bad)
