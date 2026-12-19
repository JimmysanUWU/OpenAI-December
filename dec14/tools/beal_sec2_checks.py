"""Checks of the finite and congruence claims in Beal paper Section 2 (Lemmas 2.2-2.5).
Each check prints PASS/FAIL. Negative controls are included where a check could pass vacuously."""
import sympy as sp
from math import log, sqrt, exp
ok = True
def chk(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# Lemma 2.2: k <= 38 from 7^k <= e^75.08, and M^2 < e^75.08 from H < 37.54
chk("75.08 < 39 log 7", 75.08 < 39*log(7))
chk("38 log 7 <= 75.08 (so 38 is not excluded by this bound)", 38*log(7) <= 75.08)
chk("2*37.54 = 75.08", abs(2*37.54-75.08) < 1e-12)
chk("if Q/3^j=1: 2*3^1.5 < 16", 2*3**1.5 < 16)

# Lemma 2.3 algebra: zeta-coefficient of (u+v zeta)^3, S formula, z^3 formula
u,v,a,d = sp.symbols('u v a d')
z = sp.symbols('z')
# work in Z[zeta] as polynomials mod zeta^2+zeta+1
def red(e):
    return sp.rem(sp.expand(e), z**2+z+1, z)
al = u+v*z
cube = red(al**3)
chk("zeta-coeff of alpha^3 = 3uv(u-v)", sp.expand(sp.Poly(cube, z).coeff_monomial(z) - 3*u*v*(u-v)) == 0)
rho = z - z**2
alb = u+v*z**2  # conjugate: zeta -> zeta^2
beta = red(rho*al**3); betab = red(-rho*alb**3)  # conj(rho) = -rho
S = red(-(beta+betab))
chk("S = 9uv(u-v)", sp.expand(S - 9*u*v*(u-v)) == 0)
Nal = red(al*alb)
chk("N(alpha) = u^2-uv+v^2", sp.expand(Nal-(u**2-u*v+v**2))==0)
chk("z^3 = S*beta*betab = (3N)^3 uv(u-v)", sp.expand(red(S*beta*betab) - 27*Nal**3*u*v*(u-v)) == 0)

# Lemma 2.4 sizes
chk("2*sqrt3*2^(55/7) < 804", 2*sqrt(3)*2**(55/7) < 804)
chk("2^(55/7) < 232", 2**(55/7) < 232)
chk("7^6 > 804 (p | S impossible)", 7**6 > 804)
chk("2^11 > 804 (p>=11: |T|=1 when j=0)", 2**11 > 804)
chk("3^10 > 804 (p>=11: j=1 impossible)", 3**10 > 804)
chk("p=7, j=0: 7th powers < 804 are 1,128", [t for t in range(1,804) if round(t**(1/7))**7==t]==[1,128])
chk("p=7, j=1: 3^6=729 < 804, 3^6*2^7 > 804", 729 < 804 and 729*128 > 804)
chk("p>=11: |t|<2^(55/11)=32", 2**(55/11) <= 32 + 1e-9)
chk("p=11: t = 1 mod 66 and |t|<32 => t=1", [t for t in range(-31,32) if (t-1)%66==0]==[1])
# B identity for |T|=1: B = w^p + wbar^p with w+wbar=1, w wbar = v; check B = 1-pv mod pv^2 numerically
for p in [7,11,13,17,19,23]:
    for vv in range(7,60,3):
        # power sums s_n = w^n + wbar^n with e1=1, e2=vv: s_n = s_{n-1} - vv s_{n-2}
        s0,s1 = 2,1
        for n in range(2,p+1):
            s0,s1 = s1, s1 - vv*s0
        B = s1
        if (B - (1-p*vv)) % (p*vv*vv) != 0:
            chk(f"B=1-pv mod pv^2 at p={p},v={vv}", False)
chk("B = 1 - p v mod p v^2 for p in 7..23, v=7..58 step 3", True)
# Expansion of the geometric sum for p=7
rr = sp.sqrt(-3)
alpha = (a + rr*d)/2; alphab = (a - rr*d)/2
vexpr = (a**2+3*d**2)/4
for j, gamma, target in [(0, -alphab, a**6 - 7*vexpr*(a**2-vexpr)**2), (1, alphab, a**6-5*a**4*vexpr+6*a**2*vexpr**2-vexpr**3)]:
    B = sum(alpha**(6-i)*gamma**i for i in range(7))
    chk(f"p=7 geometric sum formula j={j}", sp.simplify(sp.expand(B - target)) == 0)
# T values: j=0 T=-a, j=1 T=3d
chk("j=0: T=-rho^0(alpha-gamma) = -a", sp.simplify(-(alpha - (-alphab)) + a) == 0)
chk("j=1: T=-rho(alpha-gamma)=3d", sp.simplify(-rr*(alpha-alphab) - 3*d) == 0)
# exponent 7 congruences
chk("|t|<2^(48/7)<116", 2**(48/7) < 116)
chk("t = 1 mod 126, |t|<116 => t in {1}", [t for t in range(-115,116) if (t-1)%126==0]==[1])
chk("t = 1 mod 252, |t|<232 => t in {1}", [t for t in range(-231,232) if (t-1)%252==0]==[1])
chk("sqrt3 2^55/729 < 108^7", sqrt(3)*2**55/729 < 108**7)
cands = [t for t in range(-107,108) if t%126==43]
chk("t = 43 mod 126, |t|<108 => {-83,43}", sorted(cands)==[-83,43])
# CRT: t=1 mod 7, t=7 mod 9, t odd -> 43 mod 126
chk("CRT gives 43 mod 126", [t for t in range(126) if t%7==1 and t%9==7 and t%2==1]==[43])
# mod 13 table, d = 243
tab = {}
inv4 = pow(4,-1,13)
for a2 in sorted(set((x*x)%13 for x in range(13))):
    dd = (243*243) % 13
    vv = ((a2 + 3*dd)*inv4) % 13
    B = (a2**3 - 5*a2**2*vv + 6*a2*vv*vv - vv**3) % 13
    tab[a2] = B
chk("mod 13 table matches paper", tab == {0:1,1:12,3:1,4:12,9:8,10:3,12:9})
chk("(-83)^7 = 5 mod 13, 43^7 = 4 mod 13, neither in table",
    pow(-83,7,13)==5 and pow(43,7,13)==4 and 5 not in tab.values() and 4 not in tab.values())
# mod 7 claim: (-3)^3 d^6 = 1 mod 7 for d=243
chk("(-3)^3 * 243^6 = 1 mod 7", ((-27)*pow(243,6,7)) % 7 == 1)
# |T|=128: B = 3 mod 8 when a = 128, d/2 odd
bad = [ (dh) for dh in range(1,200,2) if ((128**6 - 7*((128**2+3*(2*dh)**2)//4)*(128**2-(128**2+3*(2*dh)**2)//4)**2) % 8) != 3 ]
chk("|T|=128: B = 3 mod 8 for all odd d/2", bad == [])
# negative control: the mod 13 table would flag a residue that does occur
chk("negative control: 12 is in the table", 12 in tab.values())
print("ALL PASS" if ok else "SOME FAIL")
