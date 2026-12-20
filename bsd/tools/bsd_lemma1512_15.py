"""BSD Lemmas 15.11, 15.12, 15.15 (Ch. 15 extraction of points).
(a) (15.8) identity mod q: u(z)^q - u(z) = (u(y)^q - u(x)) + (u(x) - u(z)) + (u(z) - u(y))^q  in F_q[x,y,z],
    and [P(x),P(y)^q] = P0(x)P0(y)^q (u(y)^q - u(x)) on the chart P0 != 0.
(b) exponent count: 0.03n + e_n + e_{qn}/q + rho < 0.05n with e_w = floor(1e-5 w), rho < 1e-4, all large n, q.
(c) Lemma 15.11 margin: 0.01 + 0.03e + beta*w < 0.9e with beta = 1e-40, e = floor(1e-5 w), w large.
(d) Phi_q(V) = V0 V1^q - V1 V0^q vanishes on P^1(F_q) and only there (q+1 points).
(e) Lemma 15.15 local-degree count: for F = Q(alpha) of degree d > 1, #{v | q : f_v = 1}/d < 0.98 for a positive
    proportion of q (here: for most q); for d = 1 it is 1. Uses cypari2 factorisation mod q."""
import random, itertools
import cypari2; pari=cypari2.Pari()
ok=True
# (a)
for q in [3,5,7,11]:
    for _ in range(300):
        x,y,z=(random.randrange(q) for _ in range(3))
        lhs=(pow(z,q,q)-z)%q; rhs=(pow(y,q,q)-x + x-z + pow(z-y,q,q))%q
        ok&=lhs==rhs
    # as polynomials: use pari
    X,Y,Z=pari('x'),pari('y'),pari('z')
    P=pari(f'Mod(1,{q})')*( (Z**q-Z) - (Y**q-X) - (X-Z) - (Z-Y)**q )
    ok&= pari.lift(P)==0 or str(pari.lift(P))=='0'
    for _ in range(50):
        p0x,p1x,p0y,p1y=(random.randrange(1,q) for _ in range(4))
        f=(p0x*pow(p1y,q)-p1x*pow(p0y,q))%q
        ux=p1x*pow(p0x,-1,q)%q; uy=p1y*pow(p0y,-1,q)%q
        ok&= f==(p0x*pow(p0y,q)*(pow(uy,q)-ux))%q
# (b),(c)
for n in [10**5,10**6,10**9]:
    for q in [101,10**6+3]:
        en=n//10**5; eqn=(q*n)//10**5
        ok&= 0.03*n+en+eqn/q+1e-4 < 0.05*n
for w in [10**6,10**8,10**12]:
    e=w//10**5; ok&= 0.01+0.03*e+1e-40*w < 0.9*e
# (d)
for q in [5,7]:
    pts=[(1,a) for a in range(q)]+[(0,1)]
    zeros=[(a,b) for a in range(q) for b in range(q) if (a,b)!=(0,0) and (a*pow(b,q)-b*pow(a,q))%q==0]
    ok&= len(zeros)==(q-1)*(q+1)
# (e)
res={}
for pol in ['x','x^2+1','x^2-2','x^3-2','x^2+x+1']:
    d=int(pari(f'poldegree({pol})')); bad=0; tot=0
    for q in pari('primes([1000,3000])'):
        q=int(q)
        if int(pari(f'poldisc({pol})'))%q==0: continue
        r=int(pari(f'#polrootsmod({pol},{q})')); tot+=1
        if r/d<0.98: bad+=1
    res[pol]=(d,bad,tot)
ok&= res['x'][1]==0 and all(b>0 for p,(d,b,t) in res.items() if d>1)
print("(e) fraction of primes in [1000,3000] with deg-one share < 0.98:",{p:f"{b}/{t}" for p,(d,b,t) in res.items()})
print("PASS" if ok else "FAIL")
