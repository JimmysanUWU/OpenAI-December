"""Checks of the Euclidean wire bookkeeping in [Tate paper, proof of Lemma 2.12 and Lemma 2.21]:
 (a) with v=(1,0), h=(0,eps), eps^2 = 4/m + 4/m^2:  Delta_v(h) = |v+h|+|v-h|-2 = 4/m exactly, so
     H(exchange) = C0 + m*Delta_v(h) = C0 + 4;
 (b) one block-operator interval of length u: excess (u/2) Delta_v(2h/u) log w equals 2 sqrt(u^2/4+eps^2) - u and
     is o(1) when log w = o(m) (tested with log w = sqrt(m));
 (c) error term: (1/3) Delta_v(3h) log a stays bounded when log a = K m, so it is beaten by (1/3) log(ab/R)
     once the rank fraction R/(ab) is below 2^{-36K-1} (as m grows);
 (d) Lemma 2.21's tree: two unit sides plus one side of height eps has length 2+eps, so the final contradiction
     C0 + 4 <= C0 + 2 + eps + o(1) fails for large m.
Negative control: with eps fixed (not shrinking) Delta_v(h)*m would grow without bound, so (a) needs the
stated choice of eps. Usage: python3 -I tate_lemma212_geometry.py"""
import math
ok = True
def Dv(z): return math.hypot(1, z) + math.hypot(1, z) - 2
for m in (10, 100, 10**4, 10**6):
    eps = math.sqrt(4/m + 4/m**2)
    ok &= abs(m*Dv(eps) - 4) < 1e-6
    for u in (1/8, 1/4, 1/2):
        lhs = u/2*Dv(2*eps/u); rhs = 2*math.sqrt(u*u/4 + eps*eps) - u
        ok &= abs(lhs - rhs) < 1e-12
        if m >= 10**4: ok &= lhs*math.sqrt(m) < 8.1/(u*math.sqrt(m))*1.01   # ~ (2 eps^2/u) log w -> 0 like 1/sqrt(m)
    K = 3
    bounded = Dv(3*eps)*K*m/3
    ok &= bounded < 12*K + 1    # (1/3)*9 eps^2 * K m -> 12K, bounded independently of m
    frac = 2**(-36*K - 1)
    ok &= bounded - math.log2(1/frac)/3 < 0
    ok &= 4 > 2 + eps + 1e-9
ctrl = all(m*Dv(0.1) > 4 for m in (10**4,))
print('Lemma 2.12 / 2.21 geometry (a)-(d):', 'PASS' if ok else 'FAIL')
print('negative control (fixed eps blows up):', 'PASS' if ctrl else 'FAIL')
