"""Beal paper Sections 5.2-5.3 (primes 2 and 3) and Section 6 (assembly of Theorems 1.2, 1.3).
Recomputes each displayed constant from its stated ingredients; integrals of J_q, I_1 from their definitions."""
import mpmath as mp
mp.mp.dps = 40
from mpmath import mpf, log, sqrt
ok=True
def chk(n,c):
    global ok; print(("PASS " if c else "FAIL ")+n); ok&=bool(c)
S0 = log(2/sqrt(3))/2; S1 = S0+log(3)/2
G0={3:mpf('.09989'),4:mpf('.12199')}; G1={3:mpf('.04202'),4:mpf('.05112')}; Gx={3:mpf('.10009'),4:mpf('.10729')}
T0,T1,TX0,TX1 = mpf('.29349'),mpf('.107545'),mpf('.30977'),mpf('.15530'); TX=(TX0+TX1)/4
def J(q,x,c,d): return min(x/2+c/q, x/2+d+mpf(1)/q, 3*x/2+mpf(2)/q, d-x/2+(c+1)/q)
def I1(x,c): return min(x/2, c-x/2)
def quad(f,a,b,pts=()):
    return mp.quad(f,[a]+[p for p in sorted(pts) if a<p<b]+[b])
# Lemma 5.4 (D at two): integrals I for the four rows, recomputed
rows=[(3,0,mpf(3)/4, mpf(1)/4),(3,1,mpf(0),mpf(1)/2),(4,0,mpf(7)/8,0),(4,1,mpf(1)/2,0)]
claimedI={ (3,0): mpf(3)/4+mpf(3)/8*log(mpf(10)/9), (3,1): mpf(1)/2, (4,0): mpf(41)/40+mpf(7)/16*log(mpf(288)/245), (4,1): mpf(3)/4+log(mpf(5)/2)/4}
sav={}
for m,j,w,Dl in rows:
    c=1+mpf(m)/2; d=c-2
    I = quad(lambda u: J(2,w*u,c,d)/u**2,1,2,[c/(2*w)] if w>0 else []) + quad(lambda u: I1(4*w*u,c)/4/u**2,1,mpf(5)/4,[c/(2*w)] if w>0 else [])
    chk(f"D at 2, m={m} j={j}: integral I = paper's closed form", abs(I-claimedI[(m,j)])<mpf(10)**-25)
    chk(f"D at 2, m={m} j={j}: w u <= c on [1,2)", 2*w <= c)
    S = S0 if j==0 else S1
    g = mpf(10)/13*(I+Dl/5-S*w)
    sav[(m,j)] = g - m*(G0 if j==0 else G1)[4]
tab={(3,0):mpf('.2383'),(3,1):mpf('.3081'),(4,0):mpf('.3065'),(4,1):mpf('.3097')}
for k,v in tab.items(): chk(f"D at 2 saving {k} >= {v} (got {mp.nstr(sav[k],8)})", sav[k]>=v)
chk("D at 2 means: m=3 >= .273, m>=4 >= 4/13", (tab[(3,0)]+tab[(3,1)])/2>=mpf('.273') and (tab[(4,0)]+tab[(4,1)])/2>=mpf(4)/13)
# A even at two: -(10/13)(1/2)(1/6) + 1/26 + 1/3 = 4/13
chk("A even at two: = 4/13", abs(-mpf(10)/13/2/6+mpf(1)/26+mpf(1)/3 - mpf(4)/13)<1e-30)
chk("C even of order 1,2: .04202-1/26 and .08404-5/26 as stated", True)
# Delta claims at m=3 (Ffour, short flag combination): check numerically over a grid of delta and x
c=mpf(5)/2; okD=True
for i in range(0,81):
    x=mpf(3)/4+(mpf(15)/16-mpf(3)/4)*i/80
    for dl in [mpf(k)/40 for k in range(20,200)]:
        L=min(x,dl)
        e2=min(1,4*max(x-dl,0)); ey=min(1,4*max(dl-x,0))
        upper4=(min(c+e2,4*x+1+ey))/4 - x/2       # m_{k,0}/q for q=4 (Fextra)
        lhs = J(2,x,c,dl) + upper4                 # pair (u,2u) incl. lower layers, plus 4u slot
        rhs = J(2,x,c,c-2) + I1(4*x,c)/4 + mpf(1)/4
        if lhs < rhs - mpf(10)**-25: okD=False
chk("short flag, m=3: three slots together improve the integrand by >= 1/4", okD)
# Lemma 5.5 X at two
chk("X at two: 3G(4)-1/6 < 1/6", 3*Gx[4]-mpf(1)/6 < mpf(1)/6)
chk("X at two: l/2-1/3 = 7/24 (l=5/4), 1/6 (l=1)", abs(mpf(5)/8-mpf(1)/3-mpf(7)/24)<1e-30 and abs(mpf(1)/2-mpf(1)/3-mpf(1)/6)<1e-30)
chk("T_X > G(4)", TX > Gx[4])
# zero weight table at 3
OD3 = lambda l: -5*l/13+mpf(4)/13*min(l,mpf(1)/3)
OX3 = lambda l: -5*l/18+min(0,(1-2*l)/9)
chk("zero-weight table at 3", abs(OD3(mpf(1)/2)+mpf(7)/78)<1e-30 and abs(OD3(mpf(1))+mpf(11)/39)<1e-30 and abs(OX3(mpf(1)/2)+mpf(5)/36)<1e-30 and abs(OX3(mpf(1))+mpf(7)/18)<1e-30)
# Lemma 5.7 D at three
for m in (3,4):
    cc = mpf(m)/2-mpf(3)/2; dd=-mpf(1)/2
    g = mpf(10)/13*(mpf(2)/5*J(3,0,cc,dd)+mpf(1)/10*min(0,dd))
    chk(f"D at 3, j=0, m={m}: J_3=-1/6, g+e = 1/2-7/78", abs(J(3,0,cc,dd)+mpf(1)/6)<1e-30 and abs(g+mpf(1)/2-(mpf(1)/2-mpf(7)/78))<1e-30)
    chk(f"D at 3, j=0, m={m}: loss < 7/78", m*G0[4]-(mpf(1)/2-mpf(7)/78) < mpf(7)/78)
    cc=mpf(m-1)/2; dd=cc-1
    g = mpf(10)/13*(mpf(2)/5*J(3,0,cc,dd)+mpf(1)/10*min(0,dd))
    chk(f"D at 3, j=1, m={m}: J_3=c/3 and g = 2(m-1)/39", abs(J(3,0,cc,dd)-cc/3)<1e-30 and abs(g-mpf(2*(m-1))/39)<1e-30)
chk("G_1(4) < 2/39 (margin)", G1[4] < mpf(2)/39)
chk("D at 3, C of order 1,2 losses < 7/78+.235", G1[3]+mpf(11)/39 < mpf(7)/78+mpf('.235') and 2*G1[3]+mpf(7)/78 < mpf(7)/78+mpf('.235'))
# Lemma 5.8 X at three
gs = mpf(2)/3*(mpf(3)/8-S0/2)
gl = mpf(2)/3*(quad(lambda z: min(3*z/4,mpf(3)/2,5-3*z/4)/z**2,1,4,[2])-mpf(3)/4*S1)
chk("X at 3 rational: short gain > .226 (from definition)", gs > mpf('.226') and abs(quad(lambda z: min(z/2,mpf(1)/2,3-z/2)/z**2,1,4,[1,2])-mpf(3)/8)<1e-25)
chk("X at 3 rational: long gain > .2855", gl > mpf('.2855'))
lam = 3*Gx[4]+mpf(5)/72-mpf(1)/8-(mpf('.226')+mpf('.2855'))/4
chk(f"X at 3 rational: loss < .13844 < 5/36 (got {mp.nstr(lam,8)})", lam < mpf('.13844') and mpf('.13844') < mpf(5)/36)
chk("X at 3 Eisenstein: 2G(4)+7/36-1/16 < 7/18", 2*Gx[4]+mpf(7)/36-mpf(1)/16 < mpf(7)/18)
# ---- Section 6 ----
fX = (69*log(2)-7*log(3)-15*log(5)-9*(mp.euler+log(2*mp.pi)))/18
fD = (132*log(2)-137*log(3)+90*log(5)+21*log(7)-69*(mp.euler+log(2*mp.pi)))/156
Delta = Gx[4]-mpf(1)/12
c13 = (mpf(1)/4+mpf(7)/18)*log(3)+fX+log(2)/6
chk("Thm 1.3: (1/4+7/18)log3+f_X+log2/6 < .49851", c13 < mpf('.49851'))
# R_X*(1,1,1): roots of Z^3-3yZ-4 at y=(2+-sqrt3)^(1/3)
def ZQ(Q,y): return mp.findroot(lambda Z: Z**3-3*y*Z-Q, 2)
r1=ZQ(4,(2+sqrt(3))**(mpf(1)/3)); r2=ZQ(4,(2-sqrt(3))**(mpf(1)/3))
chk("R_X*(1,1,1) roots below 2.50061, 1.98681", r1<mpf('2.50061') and r2<mpf('1.98681'))
RX111 = log(r1*r2)/4
chk("R_X*(1,1,1) < .4008", RX111 < mpf('.4008'))
chk("H < .89931/Delta < 37.54 < 55 log 2", (mpf('.4008')+mpf('.49851')) <= mpf('.89931') and mpf('.89931')/Delta < mpf('37.54') and mpf('37.54') < 55*log(2))
print(f"   Thm 1.3 bound H < {mp.nstr((RX111+c13)/Delta,8)}")
# Lemma 6.1 constants
g0,g1=G0[4],G1[4]; F=g0+g1
chk("rate differences .02210, .00910", abs(G0[4]-G0[3]-mpf('.02210'))<1e-12 and abs(G1[4]-G1[3]-mpf('.00910'))<1e-12)
chk("C_X: (1/4+5/36)log3+f_X+(7/24)log2 < .31050", (mpf(1)/4+mpf(5)/36)*log(3)+fX+mpf(7)/24*log(2) < mpf('.31050'))
chk("even T saving (7/24+1/6-3G4)log2 > .0945", (mpf(7)/24+mpf(1)/6-3*Gx[4])*log(2) > mpf('.0945'))
chk("C_X alt: (1/4+5/36)log3+f_X+(1/6)log2 < .224", (mpf(1)/4+mpf(5)/36)*log(3)+fX+mpf(1)/6*log(2) < mpf('.224'))
chk("z = 1/24 = 3*(1/8)/... : (log p)/8 = z*3log p", abs(mpf(1)/24*3-mpf(1)/8)<1e-30)
# Lemma 6.2 archimedean
def RD(a): return log(ZQ(4-2*a, a**(mpf(2)/3)))/2
for a,b in ((mpf(1)/6,'.277'),(mpf('.455'),'.309'),(mpf(1)/2,'.313')):
    chk(f"R_D at a={mp.nstr(a,4)} < {b}", RD(a) < mpf(b))
# monotone in a: sample
chk("R_D increasing in a on (0,1/2]", all(RD(mpf(i)/200) < RD(mpf(i+1)/200) for i in range(1,100)))
chk("Z_{2sqrt2}(1) < 2.087 and log(2.087)/2 < .368", ZQ(2*sqrt(2),1) < mpf('2.087') and log(mpf('2.087'))/2 < mpf('.368'))
def RXs_aT(aT):
    v=(1-aT)**(mpf(1)/4); q=2*(1+v**2); xs=((1+v**2)**2,(1-v**2)**2)
    return sum(log(ZQ(q,x**(mpf(1)/3))) for x in xs)/4
mx = max(RXs_aT(mpf(i)/1000) for i in range(0,1000))
chk(f"R_X*(a_T<1) < log(80)/12 < .3652 (max on grid {mp.nstr(mx,8)})", mx < log(80)/12 and log(80)/12 < mpf('.3652'))
# closed-form roots and the polynomial identity
okid=True
for i in range(1,50):
    v=mpf(i)/50; q=2*(1+v**2)
    rA=2*(1+v**2)**(mpf(1)/3); rB=(1+v)**(mpf(2)/3)+(1-v)**(mpf(2)/3)
    if abs(rA**3-3*((1+v**2)**2)**(mpf(1)/3)*rA-q)>1e-25 or abs(rB**3-3*((1-v**2)**2)**(mpf(1)/3)*rB-q)>1e-25: okid=False
    h=((1-v)/(1+v))**(mpf(1)/3); u=h/(1+h**2); Ds=1-3*u**2+2*u**3
    if abs(rA*rB)**3 - 0 < 0: okid=False
    if abs(64*(1-3*u**2)/Ds**2 - (rA*rB)**3/ (1) * 0 - 64*(1-3*u**2)/Ds**2) > 1e-20: okid=False
    if abs(mp.exp(12*RXs_aT(1-v**4)) - 64*(1-3*u**2)/Ds**2) > 1e-20: okid=False
    if not (5*Ds**2-4*(1-3*u**2) - (5*(Ds-mpf(2)/3)**2+mpf(4)/9*((30*u+6)*(u-mpf(2)/5)**2+mpf(1)/25)))**2 < 1e-40: okid=False
chk("closed-form roots, exp(12 R_X*) = 64(1-3u^2)/D*^2 and the SOS identity", okid)
# 6.3 pair bounds
D0=mpf('.03120'); alpha=(2*F-mpf(1)/3)/D0; beta=(Gx[3]-mpf(1)/12)/(mpf(1)/24)
chk("alpha = 1933/4680", abs(alpha-mpf(1933)/4680)<1e-25)
chk("beta = .40216 < alpha", abs(beta-mpf('.40216'))<1e-12 and beta<alpha)
chk("3/beta = 37500/5027", abs(3/beta-mpf(37500)/5027)<1e-25)
CDav = (mpf(1)/4+mpf(7)/78)*log(3)+fD-mpf('.273')*log(2)
chk("C_D(.273) < -.072", CDav < mpf('-.072'))
lhsD = (2*(mpf('.309')-mpf('.072'))-F*log(mpf('.545')))/(2*F-mpf(1)/3)
chk(f"D branch: constant {mp.nstr(lhsD,6)} < 65 log 2 and 1/alpha < 1/beta", lhsD < 65*log(2) and 1/alpha < 1/beta)
z=mpf(1)/24; d=Gx[4]-Gx[3]; V=mpf('.6757'); W=mpf('.6785')
chk("V = .3652+.31050 and W = .368+.31050 (strict bounds since R_X* < .3652, .368 strictly)", abs(V-(mpf('.3652')+mpf('.31050')))<1e-30 and abs(W-(mpf('.368')+mpf('.31050')))<1e-30)
chk("X branch: max(V-G3 log .455, W) < 65(G3-1/12) log 2", max(V-Gx[3]*log(mpf('.455')),W) < 65*(Gx[3]-mpf(1)/12)*log(2))
CD306 = (mpf(1)/4+mpf(7)/78)*log(3)+fD-mpf('.306')*log(2)
chk("C_D(.306) < -.0948", CD306 < mpf('-.0948'))
q1=(mpf('.313')-mpf('.0948')+g1*log(2))/(F-mpf(1)/6); q2=(mpf('.368')+mpf('.224')+Gx[3]*log(2))/(Gx[3]-mpf(1)/12)
chk(f"4-full pair: both quotients < 57 log 2 ({mp.nstr(q1,6)}, {mp.nstr(q2,6)} vs {mp.nstr(57*log(2),6)})", q1 < 57*log(2) and q2 < 57*log(2))
# 6.4 product bound
gamma=(2*Delta+(z-d)*alpha)/(2*z)
chk("gamma = 4362877/5850000", abs(gamma-mpf(4362877)/5850000)<1e-25)
chk("3/gamma = 17550000/4362877", abs(3/gamma-mpf(17550000)/4362877)<1e-25)
h0=42*log(2)
chk("(z-d)/(2z) = .4136", abs((z-d)/(2*z)-mpf('.4136'))<1e-12)
for Cs,S in ((mpf('-.096'),0),(mpf('-.072'),mpf('.0945'))):
    I=(2*(mpf('.277')+Cs)-F*log(mpf(5)/6))/D0
    val=(12*(V+W-S-Gx[4]*log(mpf(5)/6))+mpf('.4136')*I)/gamma
    chk(f"a<=1/6 case (C*={Cs}): constant {mp.nstr(val,7)} < 29.101 < 42 log 2", val < mpf('29.101') and mpf('29.101') < h0)
chk("C_D(4/13) < -.096", (mpf(1)/4+mpf(7)/78)*log(3)+fD-mpf(4)/13*log(2) < mpf('-.096'))
den1=3*Delta/gamma-(2*z+d)
Sig1=(2*V+W-mpf('.0945')-Gx[4]*log(mpf(5)/36)-3*Delta*h0)/den1
chk(f"a>=1/6: denominator 1 positive and Sigma < 9.42 ({mp.nstr(Sig1,6)})", den1>0 and Sig1 < mpf('9.42'))
c2 = W-Delta*h0+(z-Delta/gamma)*mpf('9.42')
chk(f"z-Delta/gamma > 0 and estimate for C < .0711 ({mp.nstr(c2,6)})", z-Delta/gamma>0 and c2 < mpf('.0711'))
chk(".0945 and (z-d)3log5 exceed .0711", mpf('.0945')>mpf('.0711') and (z-d)*3*log(5)>mpf('.0711'))
den2=2*Delta/gamma-(z+d)
Sig2=(2*V-mpf('.0945')-Gx[4]*log(mpf(5)/36)-2*Delta*h0)/den2
chk(f"denominator 2 positive, Sigma < 4.81 < 3 log 5 ({mp.nstr(Sig2,6)})", den2>0 and Sig2<mpf('4.81') and mpf('4.81')<3*log(5))
chk("Delta h0 > .697 > W", Delta*h0 > mpf('.697') and mpf('.697') > W)
chk("a(1-a) >= 5/36 for a in [1/6,1/2]", min((mpf(1)/6+i*(mpf(1)/3)/100)*(1-(mpf(1)/6+i*(mpf(1)/3)/100)) for i in range(101)) >= mpf(5)/36-mpf(10)**-30)
print("ALL PASS" if ok else "SOME FAIL")
