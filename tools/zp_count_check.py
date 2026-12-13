# Check lem:count bookkeeping in ZP (TeX L1190-1230) on small cases:
# (1) coefficient bound 2^q exp(q h) <= A = 2^(Q+2QH) for q<=Q, h<=H;
# (2) number of monomials of multidegree e in each of k+1 blocks of N+1 vars <= L;
# (3) Mahler measure bound on coefficients for random integer polynomials.
import itertools, math, random
import numpy as np
ok=True
for Q in range(1,7):
    for H in range(1,7):
        A=2**(Q+2*Q*H)
        for q in range(1,Q+1):
            if 2**q*math.exp(q*H) > A: ok=False
print('A bound', ok)
ok=True
for N in range(1,6):
    for M in range(1,6):
        L=math.comb(N+M,N)**(N+1)
        for k in range(0,N+1):
            for e in range(1,M+1):
                if math.comb(N+e,N)**(k+1) > L: ok=False
print('L bound', ok)
random.seed(3); bad=0
for t in range(3000):
    q=random.randint(1,8)
    c=[random.randint(-50,50) for _ in range(q+1)]
    if c[0]==0: c[0]=1
    r=np.roots(c)
    mahler=abs(c[0])*np.prod([max(1,abs(z)) for z in r])
    if max(abs(x) for x in c) > 2**q*mahler*(1+1e-9): bad+=1
print('coefficient <= 2^q Mahler failures', bad)
