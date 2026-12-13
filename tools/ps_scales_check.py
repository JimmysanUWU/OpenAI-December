"""Checks of the exponent bookkeeping in PS Appendix scales (L12991-13705), with
a_+ = gamma/1600, a_- = a_+/2, alpha = 1 - gamma/4, c = gamma/8, 0 < gamma < 1/2,
a in [a_-, a_+], s in [1-3a_+, 1-2a_+]. Exact rationals on a grid."""
from fractions import Fraction as F
from math import comb, factorial
ok=True; worst={}
def rec(name,cond):
    global ok
    ok&=cond
    worst[name]=worst.get(name,True) and cond
for gi in range(1,500):
    g=F(gi,1000)                       # gamma in (0, 1/2)
    al=1-g/4; c=g/8; ap=g/1600; am=ap/2
    rec("100a+ < min(1-alpha,c)", 100*ap<min(1-al,c))
    rec("(1-g/4)*alpha > 1-g", (1-g/4)*al>1-g)
    rec("(1-g/4)(1+c) < 1", (1-g/4)*(1+c)<1)
    rec("alpha+11a+ < 1", al+11*ap<1)
    rec("s_+ = 1-a+ above s range", 1-ap>1-2*ap)
    for a in [am,(am+ap)/2,ap]:
        for s in [1-3*ap,1-F(5,2)*ap,1-2*ap]:
            rec("s > max(alpha+10a+, 6a+)", s>max(al+10*ap,6*ap))
            rec("a-s <= 4a+-1", a-s<=4*ap-1)
            rec("Common1 exponent: a-s+alpha+6a+ <= alpha+10a+-1", a-s+al+6*ap<=al+10*ap-1)
            rec("arc ramp: 6a+-s <= 9a+-1", 6*ap-s<=9*ap-1)
            rec("digit tail: 4a+ + s >= 1+a+", 4*ap+s>=1+ap)
            rec("clock: sigma=a-/4 < a", am/4<a)
            rec("arc slope: a-/2 - a <= -a-/2", am/2-a<=-am/2)
            rec("ramp |u|^-1 = exp(k^s) is exp(o(k)): s<1", s<1)
            rec("Taylor pole lambda_p D/R = k^(a-9) -> 0", a-9<0)
            rec("cusp k^(a-1) log k -> 0", a-1<0)
            rec("clock denominator a-/4 < a+", am/4<ap)
            rec("digit multiplier 4a+ < 5a+ (log M = o(k^{5a+}))", 4*ap<5*ap)
print("exponent inequalities on gamma grid:",ok)
for k,v in worst.items():
    if not v: print("  FAIL",k)
# d = floor(R^{n/(n+1)}): d/R and R^{h-1}/C(d+h,h) <= h! R^{h-1}/d^h = O(R^{-1/(n+1)})
ok2=True
for n in range(1,7):
    for R in [10**3,10**5,10**7]:
        d=int(round(R**(n/(n+1))))
        while d**(n+1)>R**n: d-=1
        while (d+1)**(n+1)<=R**n: d+=1
        base=R**(-1/(n+1))
        ok2&= d/R <= 2*base
        for h in range(1,n+1):
            lhs=R**(h-1)/comb(d+h,h); mid=factorial(h)*R**(h-1)/d**h
            ok2&= lhs<=mid*(1+1e-12) and mid<=factorial(h)*2**h*base
print("d/R and binomial bounds for n<=6:",ok2)
# leak terms with lambda*D_Tay = R_* k^-9: k^-20 R^2/(lambda D R) = k^-11, lambda k^4 D/R = k^-5
ok3=True
for k in [10.0,1e3,1e6]:
    R=k*(2.0)**0.5; lD=R*k**-9
    ok3&=abs(k**-20*R*R/(lD*R)/k**-11-1)<1e-9 and abs(k**4*lD/R/k**-5-1)<1e-9
print("leak terms k^-11 and k^-5:",ok3)
# guard: e0 (log k)^C / H_k -> 0 with H_k = (1+e0)^2 exp(sqrt(log k)), for e0 = k^{o(1)} examples
import math
ok4=True
for C in [1,3,6]:
    vals=[]
    for L in [1e4,1e8,1e12,1e16]:   # L = log k
        le0=L**0.4                   # log e0 = (log k)^0.4 = o(log k), so e0 = k^{o(1)}
        logv=le0+C*math.log(L)-2*(le0+math.log1p(math.exp(-le0)))-math.sqrt(L)
        vals.append(logv)
    ok4&=vals[-1]<vals[0] and vals[-1]<-10
print("guard term e0 (log k)^C / H_k -> 0:",ok4)
print("all:",ok and ok2 and ok3 and ok4)
