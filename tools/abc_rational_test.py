# abc §4: factorization (rational:factors), digit degrees (rational:degrees), and the saving ledger. Self-written.
import random, math
ok=True
def chk(c,m):
    global ok
    if not c: ok=False; print("FAIL",m)
def factor(n):
    f={};d=2
    while d*d<=n:
        while n%d==0: f[d]=f.get(d,0)+1; n//=d
        d+=1
    if n>1: f[n]=f.get(n,0)+1
    return f
for trial in range(3000):
    eta=random.choice([0.5,0.3,0.1]); eps=eta/1000; E=math.ceil(3/eps)
    # use small E for exercising: test the construction with E small too
    for E in (E, random.randint(1,6)):
        a=random.randint(1,10**6); b=random.randint(1,10**6)
        if math.gcd(a,b)!=1: continue
        A=[a,b,a+b]; H=math.log(a+b)
        R=sum(math.log(p) for x in A for p in factor(x))
        Gs=[]
        for x in A:
            G=[1]*(E+1)
            for p,v in factor(x).items():
                q,r=divmod(v,E); G[E]*=p**q
                if r: G[r]*=p
            chk(math.prod(G[e]**e for e in range(1,E+1))==x,"product identity")
            Gs.append(G)
        excess=sum(math.log(G[e]) for G in Gs for e in range(1,E+1))-R
        chk(excess<=sum(math.log(x) for x in A)/E+1e-9,"excess<=sum log A/E")
        # digits: base b=ceil(exp(H/k)), n=1+floor(log G/log b) in [1,k+1]; k_l <= k log A_l/H + U0
        k=random.randint(1,40); base=math.ceil(math.exp(H/k)); U0=E*(E+1)//2
        for G,x in zip(Gs,A):
            ns=[]
            for e in range(1,E+1):
                n=1; t=G[e]
                while t>=base: t//=base; n+=1
                chk(1<=n<=k+1,"digit count"); ns.append(n)
            kl=sum((e+1)*n for e,n in enumerate(ns))
            chk(kl<=k*math.log(x)/H+U0+1e-9,"k_l bound")
# saving ledger: (H+logA)/2+3eps H - [(logA+logB+logC-R)/2-10 eps H] <= (R-H)/2+13 eps H + log2/2 <= -eta H/4
for trial in range(20000):
    eta=random.uniform(1e-3,0.99); eps=eta/1000
    H=random.uniform(1000/eta,1e6/eta)   # H_min forces eps*H>=1
    lB=random.uniform(H-math.log(2),H); lA=random.uniform(0,lB)
    R=random.uniform(0,(1-eta)*H)
    lhs=(H+lA)/2+3*eps*H-((lA+lB+H-R)/2-10*eps*H)
    chk(lhs<=(R-H)/2+13*eps*H+math.log(2)/2+1e-6,"ledger step")
    chk((R-H)/2+13*eps*H+math.log(2)/2<=-(eta/4)*H,"zeta=eta/4")
print("ALL PASS" if ok else "SOME FAIL")
