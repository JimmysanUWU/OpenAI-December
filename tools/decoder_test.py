# abc §6 small checks: UT3 commutator gives central translation; W0 count; packet ratio bounds; decoder weight budget.
import random, math
from fractions import Fraction as F
ok=True
def chk(c,m):
    global ok
    if not c: ok=False; print("FAIL",m)
def mm(A,B):
    n=len(A); return [[sum(A[i][k]*B[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
def E(i,j,x,n=3):
    M=[[int(a==b) for b in range(n)] for a in range(n)]; M[i][j]+=x; return M
for _ in range(500):
    x,y=random.randint(-50,50),random.randint(-50,50)
    P=mm(mm(mm(E(0,1,x),E(1,2,y)),E(0,1,-x)),E(1,2,-y))
    chk(P==E(0,2,x*y),"commutator = iota(xy)")
for s in range(1,30):
    chk(sum(w*(s+1-w) for w in range(1,s+1))==math.comb(s+2,3),f"W0 s{s}")
    L0=4*s*s
    chk(s*s+s*F(1,2)<=L0,"Carnot room (s^2+sa)<=L0")
# packet ratio: monomial counts with weights c_j between R^W/(W!prod c) and (R+sum c)^W/(W! prod c)
# brute-force small check of the cube argument
for trial in range(200):
    W=random.randint(1,4); c=[random.randint(1,4) for _ in range(W)]; R=random.randint(0,25)
    def count(R):
        cnt=0
        def rec(i,rem):
            nonlocal cnt
            if i==W: cnt+=1; return
            for e in range(rem//c[i]+1): rec(i+1,rem-e*c[i])
        rec(0,R); return cnt
    N=count(R); den=math.factorial(W)*math.prod(c)
    chk(F(R**W,den)<=N<=F((R+sum(c))**W,den),f"count bounds W{W} c{c} R{R} N{N}")
# decoder budget: with gamma<=c/(2C*), a+beta L0<rho gamma, T in [gamma n q, 2 gamma n q]:
for trial in range(2000):
    s=random.randint(2,6); L0=4*s*s; Cs=F(random.randint(5,10**4)); c=F(1,10**4)
    gamma=c/(2*Cs)*F(random.randint(1,100),100); rho=F(random.randint(1,100),101)
    beta=rho*gamma/(2*L0)*F(random.randint(1,99),100); a=min(F(1,3),(rho*gamma-beta*L0)*F(random.randint(1,99),100))
    n=random.randint(1,10**6); q=random.randint(2,10**3); T=gamma*n*q*F(random.randint(100,200),100)
    chk(Cs*T<=c*n*q,"C*TP<=cnqP")
    for J in [0, int(beta*n)]:
        chk(((n-J)*a+J*L0)*q < rho*T,"decoder weight budget")
print("ALL PASS" if ok else "SOME FAIL")
