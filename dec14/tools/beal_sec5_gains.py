"""Beal paper Section 5.1: isolated gains, weight table (5.4), increments (Lemma 5.1), zero-weight
bounds (Lemma 5.2) and the mean-gain inequalities of Lemma 5.3.
Gains are recomputed from the definition (Fisolated): g = (int I_{a(z)}(w z) dR(z) - S w)/R,
by exact piecewise integration, not from the paper's closed forms."""
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps = 40
ok=True
def chk(n,c):
    global ok; print(("PASS " if c else "FAIL ")+n); ok&=bool(c)
S0 = mp.log(2/mp.sqrt(3))/2; S1 = S0 + mp.log(3)/2
chk("S0<.071921, S1<.621227, log10/2<1.15129256", S0<.071921 and S1<.621227 and mp.log(10)/2<1.15129256)
I1 = lambda x,c,d: min(x/2, c-x/2)
I2 = lambda x,c,d: min(x, d, 2*c-x)
def integ(f, lo, hi, w, c, d):
    # integrate f(w z) dz/z^2 over [lo,hi] exactly: f piecewise linear; find breakpoints
    pts = sorted(set([mp.mpf(lo), mp.mpf(hi)] + [b for b in (2*c/w, c/w, d/w, (2*c-d)/w) if lo < b < hi]))
    tot = mp.mpf(0)
    for i in range(len(pts)-1):
        a, b = pts[i], pts[i+1]
        tot += mp.quad(lambda z: f(w*z, c, d)/z**2, [a, b])
    return tot
def gain(cover, c, d, w, S):
    c, d, w = mp.mpf(c), mp.mpf(d), mp.mpf(w)
    if cover == 'D':
        tot = integ(I2, 1, 2, w, c, d) + integ(I1, 2, 5, w, c, d); R = mp.mpf(13)/10
    else:
        tot = integ(I2, 1, 4, w, c, d); R = mp.mpf(3)/2
    return (tot - S*w)/R
# closed forms (5.2),(5.3)
def gD(c,d,w,S):
    z1 = min(2, d/w); z2 = c/w
    return (w*(mp.log(z1*z2) - mp.log(10)/2 - S) + 2*w - w*z1/2 - c/5)/(mp.mpf(13)/10)
def gX(c,d,w,S):
    z1 = d/w; z2 = min(4, (2*c-d)/w)
    return (w*(mp.log(z1*z2/4) - S) + w + (2*c-d)/z2 - c/2)/(mp.mpf(3)/2)
table = [ # cover,k,c,d,w0,w1,logj0,logj1,g0,g1
 ('D',3,Fr(3,2),Fr(1,2),Fr(47,100),Fr(36,100),1.2223630,1.7556204,.299692,.126089),
 ('D',4,2,1,Fr(77,100),Fr(58,100),1.2158767,1.7826015,.487962,.204498),
 ('D',None,1,1,Fr(50,100),Fr(34,100),1.3862943,1.7719568,.293492,.107545),
 ('X',3,3,2,Fr(136,100),Fr(104,100),.0781777,.6147057,.819006,.382145),
 ('X',4,4,3,Fr(187,100),Fr(142,100),.0698789,.6204420,1.157454,.559256),
 ('X',None,1,1,Fr(48,100),Fr(37,100),.0816439,.6022101,.309777,.155309)]
gains = {}
for cov,k,c,d,w0,w1,l0,l1,g0,g1 in table:
    for j,(w,lg,gb,S) in enumerate(((w0,l0,g0,S0),(w1,l1,g1,S1))):
        cm,dm,wm = mp.mpf(c.numerator if isinstance(c,Fr) else c)/(c.denominator if isinstance(c,Fr) else 1), mp.mpf(d.numerator if isinstance(d,Fr) else d)/(d.denominator if isinstance(d,Fr) else 1), mp.mpf(w.numerator)/w.denominator
        g_def = gain(cov, cm, dm, wm, S)
        g_cf = gD(cm,dm,wm,S) if cov=='D' else gX(cm,dm,wm,S)
        if cov=='D':
            z1=min(2,dm/wm); z2=cm/wm; assume = (1<=z1<=2<=z2<=5) and wm<=cm/2
            lgt = mp.log(z1*z2)
        else:
            z1=dm/wm; z2=min(4,(2*cm-dm)/wm); assume = (1<=z1<=z2) and wm<=cm/2
            lgt = mp.log(z1*z2/4)
        tag=f"{cov} k={k} j={j} c={c} d={d} w={w}"
        chk(tag+": breakpoint assumptions", assume)
        chk(tag+f": closed form = definition ({mp.nstr(g_def,10)})", abs(g_def-g_cf)<mp.mpf(10)**-25)
        chk(tag+f": log column {lg} is a strict lower bound ({mp.nstr(lgt,10)})", lgt > lg)
        chk(tag+f": gain column {gb} is a strict lower bound", g_def > gb)
        gains[(cov,k,j)] = g_def
G0={3:.09989,4:.12199}; G1={3:.04202,4:.05112}; G={3:.10009,4:.10729}
for k in (3,4):
    chk(f"D k={k}: short gain > k G0(k)", gains[('D',k,0)] > k*G0[k])
    chk(f"D k={k}: long gain > k G1(k)", gains[('D',k,1)] > k*G1[k])
    chk(f"X k={k}: mean of quarters > k G(k)", (gains[('X',k,0)]+gains[('X',k,1)])/4 > k*G[k])
chk("X k=3 paper's inequality with table values", (.819006+.382145)/4 > 3*G[3])
chk("X k=4 paper's inequality with table values", (1.157454+.559256)/4 > 4*G[4])
chk("D sums: G0(3)+G1(3)=.14191<1/6, G0(4)+G1(4)=.17311>1/6", abs(G0[3]+G1[3]-.14191)<1e-12 and G0[3]+G1[3]<1/6 and abs(G0[4]+G1[4]-.17311)<1e-12 and G0[4]+G1[4]>1/6)
chk("G(3) > 1/12", G[3] > 1/12)
T0,T1,TX0,TX1 = .29349,.107545,.30977,.15530
chk("T_j <= unit-row gains", gains[('D',None,0)]>=T0 and gains[('D',None,1)]>=T1 and gains[('X',None,0)]>=TX0 and gains[('X',None,1)]>=TX1)
chk("T_X = .1162675", abs((TX0+TX1)/4-.1162675)<1e-12)
chk("T_j/2 > G_j(4) and T_X > G(4)", T0/2>G0[4] and T1/2>G1[4] and (TX0+TX1)/4>G[4])
# superadditivity of the isolated gain (Lemma 5.1 core): g(c+s,d+s,w+s w_j) >= g(c,d,w) + s*g(1,1,w_j)
import random
random.seed(3); bad=0
for _ in range(400):
    cov=random.choice('DX'); j=random.choice((0,1)); S=(S0,S1)[j]
    wj = mp.mpf({('D',0):.50,('D',1):.34,('X',0):.48,('X',1):.37}[(cov,j)])
    c=mp.mpf(random.uniform(.5,5)); d=c-mp.mpf(random.uniform(0,1.5)); w=mp.mpf(random.uniform(.05,1))*c/2
    s=mp.mpf(random.uniform(0,3))
    lhs=gain(cov,c+s,d+s,w+s*wj,S); rhs=gain(cov,c,d,w,S)+s*gain(cov,1,1,wj,S)
    if lhs < rhs - mp.mpf(10)**-20: bad+=1
chk("isolated gain superadditive along the increment (400 random cases)", bad==0)
# Lemma 5.2 zero weight, first row p>3: D: -(1/2)*l/(13/10) = -5l/13 ; X: -(3/4)l/(3/2) = -l/2
for l in (0, .25, .5, 1, 2):
    chk(f"zero weight p>3, l={l}", abs(gain('D',0,-l,1e-30,0) - (-5*l/13))<1e-12 and abs(gain('X',0,-l,1e-30,0) - (-l/2))<1e-12)
# m=1,2 in C on D: lambda <= m G1(3) + 5/13 (1-m/2) < .235
chk("D, C of order 1,2: loss < .235", max(m*G1[3]+5/13*(1-m/2) for m in (1,2)) < .235)
print("ALL PASS" if ok else "SOME FAIL")
