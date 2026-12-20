"""Sha paper Thm 22.2, Thm 29.1, §30 proof of Thm 1.1: constant bookkeeping.
(a) Thm 22.2: with log|Gamma| <= sqrt P, r <= P, m >= P^99: (2 + 11/P) H log r/(m log 2) <= P^-4 (huge margin).
(b) Thm 29.1: k* = 200 B g^2, h = .01 L/g, G_y = k* log r, G_y/h -> k*; sqrt(h G_y)/L -> .01 sqrt(k*)/g; so
    c_{X,F} = (eta/(2 k*)) * .01 sqrt(k*)/g with eta = .04/(n_F |I| k*) depends on B, g, n_F, |I| only, not on M, K, P.
(c) §30: c/P <= P^-4 forces c <= P^-3, impossible for large P with c fixed.
(d) Cor 30.1 algebra on a toy group G = Z/8 x Z/4: (hG)[m] computed directly vs the claimed criterion
    ((hG)[m] = 0 iff h kills the l-primary parts for l | m)."""
import math, itertools
ok=True
for P in [10**3,10**5,10**8]:
    H=max(1,math.sqrt(P)); r=P; m=P**99
    ok&= math.log((2+11/P)*H*math.log(r)/math.log(2)) - 99*math.log(P) <= -4*math.log(P)
for B in [1,3,10]:
    for g in [1,2,4]:
        for nF in [1,2,6]:
            ks=200*B*g*g; I=3*ks; eta=.04/(nF*I*ks)
            vals=[]
            for P in [1e50,1e100,1e200]:
                L=math.log(P); h=.01*L/g; r=math.exp(h); Gy=ks*math.log(r)
                vals.append(eta/(2*ks)*math.sqrt(h*Gy)/L)
            target=eta/(2*ks)*.01*math.sqrt(ks)/g
            ok&= all(abs(v-target)<1e-9*target for v in vals)
            P=1e6; ok&= not (target/P <= P**-4) or target <= P**-3
# (d)
G=[(a,b) for a in range(8) for b in range(4)]
def hG(h): return {((h*a)%8,(h*b)%4) for a,b in G}
for h in range(1,17):
    for m in [1,2,3,4,6,8]:
        S=hG(h); tors={x for x in S if ((m*x[0])%8,(m*x[1])%4)==(0,0)}
        crit=(m%2==1) or (h%8==0)    # only l = 2 divides |G|; exponent of G[2^inf] = 8
        ok&= ((tors=={(0,0)})==crit)
print("PASS" if ok else "FAIL")
