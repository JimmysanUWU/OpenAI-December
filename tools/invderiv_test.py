# Sanity test of Line.DerivativeBound shape for s=2, one Witt variable, f = X1^T (slot-1 variable).
# invDeriv_m f = coefficient of D^m in f(X (+)_Witt D). Gauss valuation |X1| = e^-M, base vars trivial.
# Claim: some m of weight <= p (D0 weight 1, D1 weight p) has v(invDeriv_m f) >= -p*t (t=M=1).
from math import comb
from collections import defaultdict
def mul(a,b,mod=None):
    r=defaultdict(int)
    for ea,ca in a.items():
        for eb,cb in b.items():
            e=tuple(x+y for x,y in zip(ea,eb)); r[e]+=ca*cb
    return {e:(c%mod if mod else c) for e,c in r.items() if (c%mod if mod else c)}
def test(p,T,M=1,t=1):
    # vars (X0,X1,D0,D1); carry = (X0^p + D0^p - (X0+D0)^p)/p  (exact over Z)
    S1={(0,1,0,0):1,(0,0,0,1):1}
    for i in range(1,p):
        S1[(p-i,0,i,0)] = (-comb(p,i)//p) % p
    f={(0,0,0,0):1}
    for _ in range(T): f=mul(f,S1,p)
    byD=defaultdict(list)
    for (x0,x1,d0,d1),c in f.items():
        if d0+p*d1<=p: byD[(d0,d1)].append(-M*x1)
    best=max(max(v) for v in byD.values())
    return best, best>=-p*t
for p,T in [(5,3),(7,4),(11,6),(13,12),(3,7),(5,13),(7,20)]:
    print('p',p,'T',T,'best v',*test(p,T))
