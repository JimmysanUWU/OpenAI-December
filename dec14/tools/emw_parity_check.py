"""EMW Lemma V:parity: for d=2 and odd squarefree b, I*Jbar^2 = {u in Jbar^2 : N(u)/a^2 even}, index two."""
import sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from emw_lattice_search_independent import hnf, lat_mul, index
from math import gcd
bad=0; tot=0
for b in range(1,400,2):
    if any(b%(p*p)==0 for p in range(3,int(b**.5)+2)): continue
    B=2*b; I=hnf([(2,0),(0,1)])
    a=1
    while 3*a*a<=8*b:
        for x in range(a//2+1):
            if (B+x*x)%a: continue
            c=(B+x*x)//a
            if c<a or gcd(gcd(a,2*x),c)!=1: continue
            Jb=((a,0),(x,-1)); J2=lat_mul(Jb,Jb,B); S=lat_mul(I,J2,B)
            N=lambda u:u[0]**2+B*u[1]**2
            tot+=1
            ok = index(S)==2*index(J2) and all((N(u)//(a*a))%2==0 and N(u)%(a*a)==0 for u in S) and any((N(u)//(a*a))%2 for u in J2+ ( (J2[0][0]+J2[1][0],J2[0][1]+J2[1][1]),))
            if not ok: bad+=1
        a+=1
print("Lemma V:parity forms",tot,"bad",bad)
