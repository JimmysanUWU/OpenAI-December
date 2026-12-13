# abc §3 wit:count constants. Self-written.
import itertools, math, random
from fractions import Fraction as F
ok=True
def chk(c,m):
    global ok
    if not c: ok=False; print("FAIL",m)
def Eu(alpha,dp):  # E prod u_i^alpha_i, uniform on simplex with dp barycentric coords
    return F(math.factorial(dp-1)*math.prod(math.factorial(a) for a in alpha), math.factorial(dp-1+sum(alpha)))
for trial in range(60):
    dp=random.randint(2,6)
    b=[F(random.randint(-20,20),random.randint(1,9)) for _ in range(dp-1)]; b.append(-sum(b))
    tot=F(0)
    for alpha in itertools.product(range(5),repeat=dp):
        if sum(alpha)!=4: continue
        tot+=F(math.factorial(4),math.prod(math.factorial(a) for a in alpha))*math.prod(bi**ai for bi,ai in zip(b,alpha))*Eu(alpha,dp)
    p2=sum(x*x for x in b); p4=sum(x**4 for x in b)
    chk(tot==(3*p2*p2+6*p4)/(dp*(dp+1)*(dp+2)*(dp+3)),f"4th moment formula dp{dp}")
# bound: fourth root of E(Z-nu)^4 <= 2/h_m, with a=(1,1/2,..,1/m,0..0) length 2m+1, nu in [0.4999,0.5]
for m in list(range(1,200))+[10**3,10**4]:
    dp=2*m+1; h=sum(1.0/j for j in range(1,m+1)); nu=0.5
    a=[1.0/j for j in range(1,m+1)]+[0.0]*(m+1); mean=h/dp; b=[x-mean for x in a]
    p2=sum(x*x for x in b); p4=sum(x**4 for x in b); L=dp*nu/h
    E4=L**4*(3*p2*p2+6*p4)/(dp*(dp+1)*(dp+2)*(dp+3))
    chk(E4**0.25<=2/h,f"2/h_m bound m{m}")
    chk(p2<=sum(x*x for x in a)<=2,"p2<=2")
# volume ratio and grid bound for s>=some size, T0=s^6, eps<1/100
for s in [10,20,50,100,1000,10**4]:
    m=s-1; h=sum(1.0/j for j in range(1,m+1))
    for eps in [0.0099,0.001]:
        nu=0.5-eps/10; L=(2*m+1)*nu/h; T0=s**6
        Lp=L+m*(m+1)/T0
        chk(2*m*math.log1p((Lp-L)/L)<=2*m*m*(m+1)*h/(T0*(2*m+1)*nu)*(1+1e-12),f"log bound s{s}")
        chk(2*m*m*(m+1)*h/(T0*(2*m+1)*nu)<=3/s**3,f"3/s^3 s{s}")
        chk((Lp/L)**(2*m)<=2,"volume ratio")
        chk(2**0.25*(2/h+m*(m+2)/T0)<=4/h,f"grid norm s{s}")
# s >= 2^{ceil(1e6/eps)} => u=Delta/eps<=1e-5 and fraction <1/100
for eps in [0.0099,0.005,0.001,1e-4]:
    logs=math.ceil(1e6/eps)*math.log(2)       # h_m >= log s
    u=(4/logs)/eps
    chk(u<=1e-5,"u bound"); chk((u+4*u*u+2*u**3)/0.003<0.01,"fraction<1/100")
    # Markov: P(|Z-nu|>eps/100) <= (Delta/(eps/100))^4, both coords
    chk(2*(u*100)**4<0.5,"half the positive parts")
# degree room: 2nu+2*eps/100 + 2*0.08 eps <= 1
for eps in [0.0099,0.001]:
    nu=0.5-eps/10; chk(2*(nu+eps/100)+0.16*eps<=1,"base room"); chk(0.5*0.08**2>=0.003,"dim lower bound")
    # (b) j-range: 1/2+eps/4-Z_Y <= 0.35 eps + y
    chk(0.5+eps/4-nu<=0.35*eps+1e-15,"j range")
# Hoelder inequality chain: E[x(eps+x+y)+2x^2/eps (eps+y)] <= eps D+4D^2+2D^3/eps on random distributions with ||x||_4,||y||_4<=D
for trial in range(300):
    eps=random.uniform(1e-4,1e-2); n=random.randint(2,30)
    xs=[abs(random.gauss(0,1)) for _ in range(n)]; ys=[abs(random.gauss(0,1)) for _ in range(n)]
    D=max((sum(v**4 for v in xs)/n)**0.25,(sum(v**4 for v in ys)/n)**0.25)
    lhs=sum(x*(eps+x+y)+2*x*x/eps*(eps+y) for x,y in zip(xs,ys))/n
    chk(lhs<=eps*D+4*D*D+2*D**3/eps+1e-12,"Hoelder")
print("ALL PASS" if ok else "SOME FAIL")
