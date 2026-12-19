"""Beal paper: Lemma 3.3 (monotonicity, scaling, Jensen) and the constants Phi_D, Phi_X of Section 4.2,
recomputed from the definitions in ASHI Equations (2.2)-(2.4) (C_p^0, C_P, D_P) by direct numerical integration."""
import random, math
from math import log, sqrt
import mpmath as mp
ok=True
def chk(n,c):
    global ok; print(("PASS " if c else "FAIL ")+n); ok&=bool(c)

def Z_Q(Q,y):
    lo,hi=Q**(1/3), 2*(Q+3*y+1)
    for _ in range(200):
        m=(lo+hi)/2
        if m**3-3*y*m-Q>0: hi=m
        else: lo=m
    return (lo+hi)/2
def RD(a,b,c): return 0.5*log(Z_Q(2*(b+c),a**(2/3)))
def xs(a,b,c):
    s=b+c; d=sqrt(max(s*s-a*a,0)); return s+d, s-d
def RXs(a,b,c):
    q=2*(sqrt(b)+sqrt(c)); return 0.25*sum(log(Z_Q(q,x**(1/3))) for x in xs(a,b,c))
def RX(b,c): return 0.5*log(Z_Q(2*(sqrt(b)+sqrt(c)),(b+c)**(1/3)))

random.seed(1)
bad_mono=bad_scale=bad_jensen=bad_id=0
for _ in range(20000):
    b=random.random(); c=random.random(); a=random.random()*(b+c)
    if a<1e-6: continue
    # identity x+^{1/3}+x-^{1/3} = Z_{2s}(a^{2/3})
    xp,xm=xs(a,b,c)
    if abs(xp**(1/3)+xm**(1/3)-Z_Q(2*(b+c),a**(2/3)))>1e-9: bad_id+=1
    h=0.1+3*random.random()
    if abs(RD(h*a,h*b,h*c)-RD(a,b,c)-log(h)/6)>1e-9 or abs(RXs(h*a,h*b,h*c)-RXs(a,b,c)-log(h)/12)>1e-9: bad_scale+=1
    j1=0.5*log(Z_Q(2*(sqrt(b)+sqrt(c)),0.5*math.exp(2*RD(a,b,c))))
    if not (RXs(a,b,c)<=j1+1e-12 and j1<=RX(b,c)+1e-12): bad_jensen+=1
    e=1e-4*random.random()
    for f in (RD,RXs):
        for (da,db,dc) in ((e,0,0),(0,e,0),(0,0,e)):
            if a+da<=b+db+c+dc and f(a+da,b+db,c+dc) < f(a,b,c)-1e-12: bad_mono+=1
chk("identity x+^(1/3)+x-^(1/3)=Z_2s(a^(2/3)) (20000 samples)", bad_id==0)
chk("scaling laws 1/6 and 1/12", bad_scale==0)
chk("Jensen chain R_X* <= ... <= R_X", bad_jensen==0)
chk("monotone in each variable", bad_mono==0)
# negative control: R_X* is NOT monotone if q is held fixed at the original value? check a control that fails
viol=0
for _ in range(5000):
    b=random.random(); c=random.random(); a=random.random()*(b+c)
    s=b+c; q=2*(sqrt(b)+sqrt(c))
    xp,xm=xs(a,b,c); val=0.25*sum(log(Z_Q(q,x**(1/3))) for x in (xp,xm))
    # replace the concave sum by the max: should violate Jensen direction sometimes
    if 0.5*log(Z_Q(q,xp**(1/3)))>0.5*log(Z_Q(q,(s)**(1/3)))+1e-12: viol+=1
chk("negative control: largest single term can exceed R_X (Jensen needs the average)", viol>0)

# ---- Section 4.2 constants ----
mp.mp.dps=30
G=mp.euler+mp.log(2*mp.pi)
def F(t): return mp.mpf(0) if t==0 else t*mp.log(t)
# profiles in z: list of (lo, hi, order)
prof={'D':[(1,2,2),(2,5,1)],'X':[(1,4,2)]}
def a_of(P,z):
    for lo,hi,o in P:
        if lo<=z<hi: return o
    return 0
def Cp0(P,p):
    # (log p) sum_{k>=1} int a(z) a(z/p^k) dz/z^2, exact by subdividing at breakpoints
    tot=mp.mpf(0)
    for k in range(1,8):
        bps=sorted(set([b for lo,hi,o in P for b in (lo,hi)]+[b*p**k for lo,hi,o in P for b in (lo,hi)]))
        for i in range(len(bps)-1):
            lo,hi=bps[i],bps[i+1]; mid=(lo+hi)/2
            v=a_of(P,mid)*a_of(P,mid/p**k)
            if v: tot+=v*(mp.mpf(1)/lo-mp.mpf(1)/hi)
    return tot*mp.log(p)
def CP(P):
    # in t=1/z
    ivs=[(mp.mpf(1)/hi,mp.mpf(1)/lo,o) for lo,hi,o in P]
    tot=mp.mpf(0)
    for l,h,o in ivs:
        tot+=mp.mpf(o)**2/2*(F(h)-F(l)-F(h-l)-(h-l)*G)
    for i in range(len(ivs)):
        for j in range(i+1,len(ivs)):
            (l,h,o),(l2,h2,o2)=ivs[i],ivs[j]
            I=mp.quad(lambda s: mp.quad(lambda s2: 1/abs(s-s2),[l2,h2]) ,[l,h])
            tot-= mp.mpf(o)*o2/2*I
    return tot
def Dplus(P):
    ivs=[(mp.mpf(1)/hi,mp.mpf(1)/lo,o) for lo,hi,o in P]
    tot=mp.mpf(0)
    for l,h,o in ivs:
        for l2,h2,o2 in ivs:
            I=mp.quad(lambda s: mp.quad(lambda s2: 1/(s+s2),[l2,h2]),[l,h])
            tot+=mp.mpf(o)*o2/4*I
    return tot
def R(P): return sum(o*(mp.mpf(1)/lo-mp.mpf(1)/hi) for lo,hi,o in P)
for name in ('D','X'):
    P=prof[name]
    Rv=R(P)
    cps={p:Cp0(P,p) for p in (2,3,5,7)}
    Phi=(CP(P)+Dplus(P)+sum(cps.values()))/(2*Rv)
    if name=='D':
        chk("R_D = 13/10", abs(Rv-mp.mpf(13)/10)<1e-25)
        chk("sum C_p^0 on D = 13/20 log2 + 4/15 log3", abs(sum(cps.values())-(mp.mpf(13)/20*mp.log(2)+mp.mpf(4)/15*mp.log(3)))<1e-20 and cps[5]==0)
        closed=(132*mp.log(2)-137*mp.log(3)+90*mp.log(5)+21*mp.log(7)-69*G)/156
        chk("156 Phi_D closed form", abs(Phi-closed)<1e-15)
        chk("Phi_D < -0.256040", Phi < -0.256040)
        print("   Phi_D =", mp.nstr(Phi,12))
    else:
        chk("R_X = 3/2", abs(Rv-mp.mpf(3)/2)<1e-25)
        chk("sum C_p^0 on X = log2 + 1/3 log3", abs(sum(cps.values())-(mp.log(2)+mp.log(3)/3))<1e-20 and cps[5]==0)
        closed=(69*mp.log(2)-7*mp.log(3)-15*mp.log(5)-9*G)/18
        chk("18 Phi_X closed form", abs(Phi-closed)<1e-15)
        chk("Phi_X < -0.31891", Phi < -0.31891)
        print("   Phi_X =", mp.nstr(Phi,12))
# their rational enclosures
chk("Gamma enclosure 2.41509272 < Gamma < 2.41509275", 2.41509272 < G < 2.41509275)
chk("log enclosures", all(lb < mp.log(x) < lb+1e-8 for x,lb in ((2,.69314718),(3,1.09861228),(5,1.60943791),(7,1.94591014))))
print("ALL PASS" if ok else "SOME FAIL")
