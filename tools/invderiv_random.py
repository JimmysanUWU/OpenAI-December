# Random test of Line.DerivativeBound for s=2, one Witt variable, field F_p, T < p.
# Valuation: Gauss in (X0, Y) with Y = X1 - a*X0^p (|Y| = e^-1, X0 trivial); base trivial, t = 0
# so the claim is: some invDeriv_m f of weight <= p has a monomial free of Y after substitution.
import random
from math import comb
from collections import defaultdict
def mul(a,b,p):
    r=defaultdict(int)
    for ea,ca in a.items():
        for eb,cb in b.items():
            r[tuple(x+y for x,y in zip(ea,eb))]+=ca*cb
    return {e:c%p for e,c in r.items() if c%p}
def add(a,b,p):
    r=defaultdict(int)
    for d in (a,b):
        for e,c in d.items(): r[e]+=c
    return {e:c%p for e,c in r.items() if c%p}
def pw(a,n,p,one):
    r=dict(one)
    for _ in range(n): r=mul(r,a,p)
    return r
def run(p,T,trials,rng):
    one={(0,0,0,0):1}
    S0={(1,0,0,0):1,(0,0,1,0):1}
    S1={(0,1,0,0):1,(0,0,0,1):1}
    for i in range(1,p): S1[(p-i,0,i,0)]=(-comb(p,i)//p)%p
    P0=[pw(S0,i,p,one) for i in range(T*p+1)]
    P1=[pw(S1,j,p,one) for j in range(T+1)]
    fails=0
    for _ in range(trials):
        a=rng.randrange(p)
        f={}
        mons=[(i,j) for j in range(T+1) for i in range(T*p-j*p+1)]
        for (i,j) in rng.sample(mons,min(6,len(mons))): f[(i,j)]=rng.randrange(1,p)
        tr={}
        for (i,j),c in f.items(): tr=add(tr,{e:c*v%p for e,v in mul(P0[i],P1[j],p).items()},p)
        byD=defaultdict(dict)
        for (x0,x1,d0,d1),c in tr.items():
            if d0+p*d1<=p: byD[(d0,d1)][(x0,x1)]=c
        ok=False
        # substitute X1 = Y + a X0^p : poly in (X0,Y); check some monomial with Y-degree 0, i.e. evaluate at Y=0
        for g in byD.values():
            h=defaultdict(int)
            for (x0,x1),c in g.items(): h[x0+p*x1]+=c*pow(a,x1,p)
            if any(v%p for v in h.values()): ok=True;break
        fails+= not ok
    return fails
rng=random.Random(1)
for p,T in [(5,2),(7,3),(11,4),(13,6)]:
    print(p,T,'fails',run(p,T,40,rng),'of 40')
