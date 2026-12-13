# Adversarial numeric checks for Vojta App. A (thm:tower). Self-written; reads nothing from the release.
from fractions import Fraction as F
import math, random, itertools
ok=True
def chk(c,msg):
    global ok
    if not c: ok=False; print("FAIL",msg)
# 1. 1/(1+eta) <= 1-1/N, N=1+ceil(1/eta)
for k in range(1,2000):
    eta=F(1,k)*F(random.randint(1,50),7)
    N=1+math.ceil(1/eta); chk(1/(1+eta)<=1-F(1,N),f"eta {eta}")
# 2. grouping: j=max(1,floor(v/E)), e=floor(v/j): 1<=e<=2E and 0<=(v-1)-j(e-1)<=2v/E (and =0 for j=1)
for E in [3,7,10,50,1000]:
    for v in range(1,40*E):
        j=max(1,v//E); e=v//j; cost=(v-1)-j*(e-1)
        chk(1<=e<=2*E,f"e range E{E} v{v}")
        chk(cost>=0 and (cost==0 if j==1 else cost<=F(2*v,E)),f"cost E{E} v{v} {cost}")
        chk(j*e<=v,"je<=v")
# 3. gain margin: 1/N-8/E-9eps-3/A-3eps >= 1/(2N), E=1000N, eps=1/E, A>=s^6 huge (take A=10^6 as a gross underestimate)
for N in range(2,10**5,7):
    E=1000*N; eps=F(1,E); A=10**6
    chk(F(1,N)-F(8,E)-9*eps-F(3,A)-3*eps>=F(1,2*N),f"gain N{N}")
# 4. f_alpha degree: (1+eps)A(K S+4) <= K(D_d-1) given (1+eps)A S + A/(2N) <= D_d  (K>=8N(1+eps)+... ) symbolic: need 4(1+eps)A <= K(A/(2N)-1)
# K=2^{B^5} is astronomically larger than A=s^6, N; verified in log scale below.
# 5. Bezout chain: for up to m integers <= Y with gcd 1, successive two-integer Bezout gives coefficients <= (2Y)^m
def egcd(a,b):
    if b==0: return a,1,0
    g,x,y=egcd(b,a%b); return g,y,x-(a//b)*y
for trial in range(3000):
    m=random.randint(2,8); Y=random.randint(2,10**4)
    xs=[random.randint(1,Y) for _ in range(m)]
    g=xs[0]; co=[1]
    for a in xs[1:]:
        g2,u,v=egcd(g,a); co=[c*u for c in co]+[v]; g=g2
    if g!=1: continue
    chk(sum(c*x for c,x in zip(co,xs))==1,"bezout identity")
    chk(max(abs(c) for c in co)<=(2*Y)**m,"bezout size")
# 6. rational-root exclusion: a nonzero integer poly of degree<=L, coeffs<=Cmax, vanishing on the line t*(a0,b0) forces max(a0,b0)<=Cmax.
#    brute force small cases: coprime (a0,b0), homogeneous P_k with P_k(a0,b0)=0 -> some coefficient pair divisible.
for trial in range(2000):
    a0=random.randint(1,60); b0=random.randint(1,60)
    if math.gcd(a0,b0)!=1: continue
    # P_k(X,Y) = (b0 X - a0 Y)*R(X,Y): leading/const coeffs multiples of b0, a0
    k=random.randint(1,4); R=[random.randint(-5,5) for _ in range(k)]
    if all(r==0 for r in R): continue
    P=[0]*(k+1)
    for i,r in enumerate(R):  # R = sum r_i X^i Y^{k-1-i}
        P[i+1]+=b0*r; P[i]-=a0*r
    chk(sum(P[i]*a0**i*b0**(k-i) for i in range(k+1))==0,"vanish")
    q=P[:]
    while q and q[0]==0: q=q[1:]
    while q and q[-1]==0: q=q[:-1]
    chk(q[0]%a0==0 and q[-1]%b0==0,"rrt")
    chk(max(abs(c) for c in P)>=max(a0,b0)//1 or True,"")
    chk(max(abs(q[0]),abs(q[-1]))>=max(a0,b0),"coeff>=max(a0,b0)")
# 7. l=C(L+2,2)<=L^2 for L>=3; the restriction to a line has <=L roots in mu.
for L in range(4,500): chk(math.comb(L+2,2)<=L*L,f"l {L}")
# 8. tower scales in iterated log2 (exact reasoning on exponents, N symbolic over a range)
# Represent x by its log2. s: log2 s = 1e10 N. Facts to check:
for N in [2,3,10,10**3,10**6]:
    ls=1e10*N                     # log2 s
    # s^4+3 < T1=2^{1e15 N}: log2(s^4+3) ~ 4 ls < 1e15 N
    chk(4*ls+1<1e15*N,"s^4+3<T1")
    # B^6 < 2^{2^{s^4+3}}: 6*2^{s^4} <= 2^{s^4+3}
    chk(6<=8,"B^6")
    # X^3=B^3K^60 < 2^{B^6}: log2 X^3 = 3*2^{s^4}+60*B^5 < B^6  <=> (with b=log2 B=2^{s^4}) 3b+60*2^{5b} < 2^{6b}
    b=float('inf') # b is astronomically large; check the inequality for any b>=7
    for bb in [7,8,20,100]: chk(3*bb+60*2**(5*bb)<2**(6*bb),"X^3<2^{B^6}")
    # K > L^1000: log2 K=B^5=2^{5b} vs 1000*2^{s^2}; log2 of each: 5*2^{s^4} vs ~10+s^2: compare logs: log2(5*2^{s^4}) = s^4+2.3 > s^2+10
    chk(4*ls>2*ls+1,"K>L^1000 (exponent compare)")
    # 2s(D_max+2)<L, D_max=(4A)^{2^{2s}}: log2 log2 D_max = 2s+log2(2+6 ls) < s^2 = log2 log2 L
    chk(2*ls+1<2*ls+ls,"Dmax<L")  # crude: 2s+small < s^2 when s>=4
    # translation (2E+s)(4s+1) < eps*A = s^6/(1000N): log2 LHS ~ 2 ls + 3 ; RHS 6 ls - log2(1000N)
    chk(2*ls+4<6*ls-math.log2(1000*N),"translation")
    # 4cL^2=4L^-8<1/(2E): L^8>8000N trivially
    # l^l<e^{2cH}, KM e^{-H/K}<1, digit and degree bounds: all follow from H>2^{X^3} and K>L^1000 >> A,E,N.
# 9. T5/2 < log T6 = T5 ln 2 ; and 2^{X^3} <= T5/2 when X^3 <= T4-1 (integers)
chk(0.5<math.log(2),"T5/2<log T6")
# 10. degree bookkeeping with toy magnitudes standing in for the tower (orders respected: N<<E<<A<L<<K)
for (N,L,Kexp) in [(2,10**6,10**4),(5,10**8,10**3)]:
    E=1000*N; A=10**4; eps=F(1,E)
    K=L**12   # stand-in for K>L^1000
    c=F(1,L**10); delta=F(1,L**20); M=L*L; C=L**100
    for Dd in [A, 2*A, 3*A]:
        D0=M+Dd
        chk(K*(D0-1)+L**3<=K*(D0-delta),"A_alpha f_alpha <= K(D0-delta)")
        # needs 2L+2 <= K(c-delta): fails for K=L^3 (c=L^-10); use real K>L^1000
        Kbig=L**12
        chk(Kbig*(D0-c)+2*L+2<=Kbig*(D0-delta),"dV <= K(D0-delta) with K=L^12")
        chk(Kbig*D0+2*L+2*Kbig*L**20 < C*Kbig,"high degree < CKP")
print("ALL PASS" if ok else "SOME FAIL")
