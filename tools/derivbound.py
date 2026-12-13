"""Exact test of Line.DerivativeBound (EffectiveABC Lean route), independent code.
Setting: sigma Witt variables, s levels, field F_p, f in F_p[X_{i,j}] of weight <= T p^(s-1)
(wt X_{i,j} = p^j).  invDeriv_m f = coeff of Delta^m in f(X (+) Delta) (Witt addition).
Valuation v: Gauss norm in shifted coordinates Y_{i,j} = X_{i,j} - phi_{i,j}(base), log radius rho_{i,j}
(rho_{i,0}=0, so v is trivial on base polynomials).  t = max(0, max rho_{ij}/p^j).
Claim: exists m with weight(m) <= P=p^(s-1) and v(invDeriv_m f) >= -P*t."""
import sys, random, itertools
from fractions import Fraction
from collections import defaultdict

def padd(a,b,c=1):
    r=dict(a)
    for e,x in b.items():
        r[e]=r.get(e,0)+c*x
        if r[e]==0: del r[e]
    return r
def pmul(a,b,mod=None,keep=None):
    r=defaultdict(int)
    for ea,ca in a.items():
        for eb,cb in b.items():
            e=tuple(x+y for x,y in zip(ea,eb))
            if keep and not keep(e): continue
            r[e]+=ca*cb
    if mod: return {e:c%mod for e,c in r.items() if c%mod}
    return {e:c for e,c in r.items() if c}
def ppow(a,n,nv,mod=None,keep=None):
    r={(0,)*nv:1}; b=a
    while n:
        if n&1: r=pmul(r,b,mod,keep)
        n>>=1
        if n: b=pmul(b,b,mod,keep)
    return r

def witt_add(p,s):
    """S_n(X_0..X_{s-1}, D_0..D_{s-1}) over Z, n<s; variable order X0..X_{s-1},D0..D_{s-1}."""
    nv=2*s
    def var(k):
        e=[0]*nv; e[k]=1; return {tuple(e):1}
    S=[]
    for n in range(s):
        # sum_{i<=n} p^i S_i^{p^{n-i}} = sum_i p^i (X_i^{p^{n-i}} + D_i^{p^{n-i}})
        rhs={}
        for i in range(n+1):
            rhs=padd(rhs,ppow(var(i),p**(n-i),nv),p**i)
            rhs=padd(rhs,ppow(var(s+i),p**(n-i),nv),p**i)
        for i in range(n):
            rhs=padd(rhs,ppow(S[i],p**(n-i),nv),-(p**i))
        Sn={}
        for e,c in rhs.items():
            assert c % p**n==0
            Sn[e]=c//p**n
        S.append(Sn)
    return S

def run(p,s,sig,T,trials,rng,shift=True,adv=True):
    S=witt_add(p,s)
    P=p**(s-1)
    # global variable layout: X_{i,j} at i*s+j, D_{i,j} at N + i*s+j
    N=sig*s; nv=2*N
    wtv=[p**(k%s) for k in range(N)]
    def dweight(e): return sum(e[N+k]*wtv[k] for k in range(N))
    keep=lambda e: dweight(e)<=P
    # embed S for each Witt variable i
    Sv={}
    for i in range(sig):
        for n in range(s):
            emb={}
            for e,c in S[n].items():
                g=[0]*nv
                for j in range(s): g[i*s+j]=e[j]; g[N+i*s+j]=e[s+j]
                emb[tuple(g)]=c%p
            Sv[(i,n)]={e:c for e,c in emb.items() if c}
    powcache={}
    def Spow(i,n,a):
        if (i,n,a) not in powcache: powcache[(i,n,a)]=ppow(Sv[(i,n)],a,nv,p,keep)
        return powcache[(i,n,a)]
    def translate(f):
        out={}
        for e,c in f.items():
            term={(0,)*nv:c}
            for k in range(N):
                if e[k]: term=pmul(term,Spow(k//s,k%s,e[k]),p,keep)
            out=padd(out,term)
            out={x:y%p for x,y in out.items() if y%p}
        return out
    fails=0; worst=None
    mons=[]
    for e in itertools.product(*[range(T*P//wtv[k]+1) for k in range(N)]):
        if sum(e[k]*wtv[k] for k in range(N))<=T*P: mons.append(e)
    for tr in range(trials):
        # valuation: rho and shifts phi_{i,j}= a*X_{i,0}^{p^j}
        rho=[0 if k%s==0 else rng.choice([-3,-2,-1,0,1,2])*(p**(k%s))//rng.choice([1,1,2]) for k in range(N)]
        phi={k:(rng.randrange(p) if shift and k%s else 0) for k in range(N)}
        t=max([Fraction(0)]+[Fraction(rho[k],wtv[k]) for k in range(N)])
        # build f: optionally adversarial = product of shifted coordinates Y_k^{e} times random
        f={(0,)*nv:1}
        if adv:
            budget=T*P
            while True:
                k=rng.randrange(N)
                if k%s==0 or wtv[k]>budget: 
                    if all(wtv[q]>budget for q in range(N) if q%s): break
                    continue
                Y={tuple(1 if q==k else 0 for q in range(nv)):1}
                if phi[k]:
                    b=[0]*nv; b[(k//s)*s]=wtv[k]; Y[tuple(b)]=(-phi[k])%p
                f=pmul(f,Y,p); budget-=wtv[k]
                if rng.random()<0.25: break
            g={}
            pool=[m for m in mons if sum(m[k]*wtv[k] for k in range(N))<=budget]
            for e in rng.sample(pool,min(3,len(pool))):
                g[e+(0,)*N]=rng.randrange(1,p)
            f=pmul(f,g,p)
        else:
            for e in rng.sample(mons,min(5,len(mons))): f[e+(0,)*N]=rng.randrange(1,p)
            f.pop((0,)*nv,None) if len(f)>1 else None
        if not f: continue
        tf=translate(f)
        byD=defaultdict(dict)
        for e,c in tf.items():
            byD[e[N:]][e[:N]]=c
        best=None
        for dm,poly in byD.items():
            # v(poly) in coordinates Y_k = X_k - phi_k X_{base}^{wt}: substitute X_k = Y_k + phi_k*base^wt
            sub={}
            for e,c in poly.items():
                term={(0,)*N:c}
                for k in range(N):
                    if e[k]==0: continue
                    if phi[k]:
                        b=[0]*N; b[(k//s)*s]=wtv[k]
                        y=[0]*N; y[k]=1
                        lin={tuple(y):1, tuple(b):phi[k]}
                        term=pmul(term,ppow(lin,e[k],N,p),p)
                    else:
                        x=[0]*N; x[k]=e[k]
                        term=pmul(term,{tuple(x):1},p)
                sub=padd(sub,term); sub={x:y%p for x,y in sub.items() if y%p}
            if not sub: continue
            v=max(sum(rho[k]*e[k] for k in range(N) if k%s) for e in sub)
            best=v if best is None else max(best,v)
        ok = best is not None and best >= -P*t
        if not ok: fails+=1
        slack = None if best is None else best + P*t
        worst = slack if worst is None or (slack is not None and slack<worst) else worst
    return fails,worst

if __name__=='__main__':
    rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 7)
    cases=[(5,2,1,2,40),(7,2,1,3,40),(11,2,1,5,30),(5,2,2,2,25),(7,2,2,3,15),(3,3,1,1,25),(5,3,1,2,12)]
    for (p,s,sig,T,n) in cases:
        f,w=run(p,s,sig,T,n,rng)
        print(f'p={p} s={s} sigma={sig} T={T}: {n} trials, failures {f}, min slack {w}',flush=True)
