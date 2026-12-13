# ZP sec:J3 (TeX L12057-12250) arithmetic checks.
from math import comb
bad=0
# hockey stick and monotonicity in r0
for n in range(1,40):
    for r0 in range(0,12):
        if sum(comb(j-1+r0,r0) for j in range(1,n+1))!=comb(n+r0,r0+1): bad+=1
        if comb(n+r0,r0+1)>comb(n+r0+1,r0+2): bad+=1
print('hockey stick / monotone failures',bad)
bad=0
for A in range(1,30):
    for h in range(1,8):
        for d0 in range(1,60):
            if comb(A*d0+h-1,h)*1.0 > A**h*comb(d0+h,h): bad+=1
print('ratio <= A^h failures',bad)
# contradiction: n - comb(n+h-1,h)/comb(d0+h,h) > 4C d0/lam at n = A d0, with A = 2*ceil(4C/lam);
# the paper's sufficient condition (A - 4C/lam) d0 > A^h gives d0 directly; check it really works there.
import math
from fractions import Fraction
for (C,lam,h) in [(3,0.01,2),(10,0.02,4),(50,1/31,6)]:
    A=2*math.ceil(4*C/lam)
    d0=math.floor(A**h/(A-4*C/lam))+1
    n=A*d0
    lhs=n-Fraction(comb(n+h-1,h),comb(d0+h,h))  # exact
    print('C',C,'lam',round(lam,4),'h',h,'A',A,'d0',d0,'holds',lhs>Fraction(4*C*d0)/Fraction(lam).limit_denominator(10**6))
