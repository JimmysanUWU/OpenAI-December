"""Checks for PS section 7 (measuring solution spaces at a finite place).
1. Direct sum rule: with width w = h + c, w*log(sum_i (p_i D)^(h/w) e^(v_i/w)) - h log D tends to
   sum p_i v_i - c sum p_i log p_i as h -> infinity (c = lambda (t-b)/2).
2. Two bases at p: the log volume of the rows of [I | p^e g] (log of the largest p-adic maximal minor,
   via Smith form over Z_(p)) equals sum_i log max(1, |p^e|_p s_i) for the elementary divisors s_i of g,
   so the increment is (1/D) sum (theta log s_i - s)_+ exactly.  Also the archimedean row norm
   (theta/2)log(1+e^(-2s/theta)s^2) is within (theta/2)log 2 of (theta log s - s)_+.
3. Finite time Busemann bounds (lengths-finite) in Euclidean space for a ray r(t) = c0 + t v:
   0 <= (d(x,r(t))^2 - t^2|v|^2)/(2t) - h_x <= d(x,c0)^2/(2t).
4. Bridge arithmetic: log cosh x <= x^2/2, and log2(D) * g * (theta log 2/g)^2/2 = theta^2 log 2 log D/(2g).
5. Shift formula d(x+s,y)^2 = d(x,y)^2 + 2s(l(x)-l(y)) + s^2 L in a Euclidean model of the parallel set."""
import random, math
from fractions import Fraction as Fr

def check_direct_sum(rng):
    worst=0
    for _ in range(200):
        n=rng.randint(1,5); raw=[rng.random()+0.01 for _ in range(n)]; S=sum(raw); p=[x/S for x in raw]
        v=[rng.uniform(-3,3) for _ in range(n)]; c=rng.uniform(0,2); D=1e6; h=1e7; w=h+c
        # log-sum-exp in a stable way
        terms=[(h/w)*math.log(pi*D)+vi/w for pi,vi in zip(p,v)]; m=max(terms)
        val=w*(m+math.log(sum(math.exp(t-m) for t in terms)))-h*math.log(D)
        pred=sum(pi*vi for pi,vi in zip(p,v))-c*sum(pi*math.log(pi) for pi in p)
        worst=max(worst,abs(val-pred))
    return worst<1e-3, worst

def vp(x,p):
    if x==0: return math.inf
    x=Fr(x); a,b=x.numerator,x.denominator; k=0
    while a%p==0: a//=p; k+=1
    while b%p==0: b//=p; k-=1
    return k
def smith_vals(M,p):
    """valuations of elementary divisors over Z_(p) of a rational matrix (rows x cols), full row rank assumed"""
    A=[[Fr(x) for x in r] for r in M]; R=len(A); C=len(A[0]); out=[]
    rows=list(range(R)); cols=list(range(C))
    for _ in range(R):
        best=None
        for i in rows:
            for j in cols:
                if A[i][j]!=0:
                    val=vp(A[i][j],p)
                    if best is None or val<best[0]: best=(val,i,j)
        if best is None: break
        val,i,j=best; out.append(val)
        piv=A[i][j]
        for i2 in rows:
            if i2!=i and A[i2][j]!=0:
                f=A[i2][j]/piv; A[i2]=[x-f*y for x,y in zip(A[i2],A[i])]
        for j2 in cols:
            if j2!=j and A[i][j2]!=0:
                f=A[i][j2]/piv
                for i2 in rows: A[i2][j2]-=f*A[i2][j]
        rows.remove(i); cols.remove(j)
    return out
def check_two_bases(rng):
    for _ in range(150):
        p=rng.choice([2,3,5]); D=rng.randint(1,4); e=rng.randint(-3,3)
        g=[[rng.randint(-30,30)*p**rng.randint(0,2) for _ in range(D)] for _ in range(D)]
        sv=smith_vals(g,p)
        if len(sv)<D: continue
        # |s_i|_p = p^{-v_i}; log max(1, p^{-e} p^{-v_i}) in units of log p: max(0, -e - v_i)
        pred=sum(max(0,-e-v) for v in sv)
        big=[[ (1 if j==i else 0) for j in range(D)]+[Fr(p)**e*x for x in g[i]] for i in range(D)]
        got=-sum(smith_vals(big,p))   # log of largest maximal minor in units of log p
        if got!=pred: return False
    # archimedean error bound
    for _ in range(2000):
        th=rng.uniform(0.01,3); s=rng.uniform(-10,10); sig=math.exp(rng.uniform(-10,10))
        a=(th/2)*math.log1p(math.exp(-2*s/th)*sig*sig) if -2*s/th+2*math.log(sig)<700 else th*math.log(sig)-s
        b=max(th*math.log(sig)-s,0)
        if not (-1e-9<=a-b<=th/2*math.log(2)+1e-9): return False
    return True

def check_busemann(rng):
    for _ in range(3000):
        dim=rng.randint(1,4)
        v=[rng.uniform(-2,2) for _ in range(dim)]; L=sum(a*a for a in v)
        x=[rng.uniform(-5,5) for _ in range(dim)]; t=rng.uniform(0.1,50)
        d2=sum((xi-t*vi)**2 for xi,vi in zip(x,v)); h=-sum(xi*vi for xi,vi in zip(x,v))
        q=(d2-t*t*L)/(2*t)-h; up=sum(xi*xi for xi in x)/(2*t)
        if not (-1e-9<=q<=up+1e-9): return False
    return True

def check_bridge(rng):
    for _ in range(2000):
        x=rng.uniform(-20,20)
        if math.log(math.cosh(x))>x*x/2+1e-12: return False
    for _ in range(200):
        th=rng.uniform(0,2); g=rng.uniform(0.01,5); logD=rng.uniform(0,100)
        lhs=(logD/math.log(2))*g*(th*math.log(2)/g)**2/2; rhs=th*th*math.log(2)*logD/(2*g)
        if abs(lhs-rhs)>1e-9*(1+rhs): return False
    return True

def check_shift(rng):
    for _ in range(2000):
        dim=rng.randint(1,4); u=[rng.gauss(0,1) for _ in range(dim)]; nu=math.sqrt(sum(a*a for a in u)); e=[a/nu for a in u]
        L=rng.uniform(0,3); x=[rng.uniform(-5,5) for _ in range(dim)]; y=[rng.uniform(-5,5) for _ in range(dim)]; s=rng.uniform(-5,5)
        ell=lambda z: math.sqrt(L)*sum(a*b for a,b in zip(z,e))
        xs=[a+s*math.sqrt(L)*b for a,b in zip(x,e)]
        d2=lambda a,b: sum((p-q)**2 for p,q in zip(a,b))
        if abs(d2(xs,y)-(d2(x,y)+2*s*(ell(x)-ell(y))+s*s*L))>1e-8: return False
    return True

if __name__=="__main__":
    rng=random.Random(7)
    print("1. direct sum rule with entropy correction, 200 random cases (max error):", check_direct_sum(rng))
    print("2. two bases at p via Smith form over Z_(p), 150 cases, and archimedean error <= (theta/2)log 2:", check_two_bases(rng))
    print("3. finite time Busemann bounds, 3000 Euclidean cases:", check_busemann(rng))
    print("4. bridge arithmetic (log cosh bound and the theta^2 term):", check_bridge(rng))
    print("5. shift formula along the anchor, 2000 cases:", check_shift(rng))
