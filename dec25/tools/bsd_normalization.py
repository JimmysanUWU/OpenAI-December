#!/usr/bin/env python3
"""Numeric test of the normalizations in the two Lean statements of full BSD
(NumberFieldBSD.lean and StrongBSD.lean), written from their definitions.

Not a test of BSD itself: for these curves the formula is known or standard.
It tests that sqrt|D|^-d, "twice Lebesgue" at complex places, the period over
the whole real locus, the x-height pairing and the undivided height over K fit
together.  Standard library only."""
from math import sqrt, pi, exp, log, isclose
from fractions import Fraction as F
import cmath

def primes(n):
    s = bytearray([1])*(n+1); s[0:2] = b'\0\0'
    for i in range(2, int(n**.5)+1):
        if s[i]: s[i*i::i] = bytes(len(s[i*i::i]))
    return [i for i in range(n+1) if s[i]]

def b_inv(a):
    a1,a2,a3,a4,a6 = a
    return a1*a1+4*a2, 2*a4+a1*a3, a3*a3+4*a6

def ap(a, p):
    a1,a2,a3,a4,a6 = a
    if p == 2:
        n = sum((y*y+a1*x*y+a3*y-(x**3+a2*x*x+a4*x+a6)) % 2 == 0 for x in (0,1) for y in (0,1))
        return 2-n
    b2,b4,b6 = b_inv(a); s = 0
    for x in range(p):
        d = (4*x**3+b2*x*x+2*b4*x+b6) % p
        s += 0 if d == 0 else (1 if pow(d,(p-1)//2,p) == 1 else -1)
    return -s

def an_list(a, N, n):
    A = [0]*(n+1); A[1] = 1
    spf = list(range(n+1)); ps = primes(n)
    for p in ps:
        for m in range(p*p, n+1, p):
            if spf[m] == m: spf[m] = p
    pw = {}
    for p in ps:
        t = ap(a,p); q = p; u, v = 1, t
        while q <= n:
            pw[q] = v; u, v = v, t*v-(0 if N % p == 0 else p)*u; q *= p
    for m in range(2, n+1):
        p = spf[m]; q = 1; k = m
        while k % p == 0: k //= p; q *= p
        A[m] = pw[q]*A[k]
    return A

def E1(x):
    if x < 1.5:
        s, t = -0.57721566490153286-log(x), 1.0
        for k in range(1, 60): t *= -x/k; s -= t/k
        return s
    f = 0.0
    for k in range(80, 0, -1): f = k/(1+k/(x+f))
    return exp(-x)/(x+f)

def agm(a, b):
    for _ in range(40): a, b = (a+b)/2, sqrt(a*b)
    return a

def periods(a):
    """(period over all of E(R), covolume of the period lattice)."""
    b2,b4,b6 = b_inv(a)
    f = lambda x: 4*x**3+b2*x*x+2*b4*x+b6
    r = [1+0j, -.4+.9j, -.6-.8j]
    r = [z*10 for z in r]
    for _ in range(500):
        for i in range(3):
            d = 4
            for j in range(3):
                if j != i: d *= r[i]-r[j]
            r[i] -= f(r[i])/d
    re = sorted(z.real for z in r if abs(z.imag) < 1e-9)
    if len(re) == 3:
        e3,e2,e1 = re
        w1 = pi/agm(sqrt(e1-e3), sqrt(e1-e2)); w2 = pi/agm(sqrt(e1-e3), sqrt(e2-e3))
        return 2*w1, w1*w2
    e = re[0]; A = 3*e+b2/4; B = sqrt(3*e*e+b2/2*e+b4/2)
    w1 = 2*pi/agm(2*sqrt(B), sqrt(2*B+A)); im = pi/agm(2*sqrt(B), sqrt(2*B-A))
    return w1, w1*im

def lean_omega_integral(a, n=400000):
    """StrongBSD.omegaIntegral by quadrature: int_x sum_y 1/|2y+a1x+a3| = int 2/sqrt(f)."""
    b2,b4,b6 = b_inv(a); f = lambda x: 4*x**3+b2*x*x+2*b4*x+b6
    xs = [-50+i*1e-3 for i in range(100001)]; roots = []
    for u, v in zip(xs, xs[1:]):
        if f(u)*f(v) < 0:
            for _ in range(80):
                m = (u+v)/2
                if f(u)*f(m) <= 0: v = m
                else: u = m
            roots.append((u+v)/2)
    tot = 0.0; e = roots[-1]; h = (pi/2)/n
    q = lambda x, z: 4*(x*x+x*z+z*z)+b2*(x+z)+2*b4      # f(x)=(x-z)q
    for i in range(n):                                    # x = e+tan^2
        t = (i+.5)*h; x = e+(sin(t)/cos(t))**2
        tot += h*2*2/(cos(t)**2)/sqrt(q(x, e))
    if len(roots) == 3:
        z, w, _ = roots
        for i in range(n):                                # x on the oval
            t = (i+.5)*h; x = z+(w-z)*sin(t)**2
            tot += h*2*2*(w-z)*sin(t)*cos(t)/sqrt((x-z)*q(x, z))
    return tot
from math import sin, cos

def dbl(a, P):
    a1,a2,a3,a4,a6 = a; x,y = P
    l = (3*x*x+2*a2*x+a4-a1*y)/(2*y+a1*x+a3)
    X = l*l+a1*l-a2-2*x
    return X, l*(x-X)-y-a1*X-a3

def xheight_limit(a, P, k=9):
    for _ in range(k): P = dbl(a, P)
    n, d = abs(P[0].numerator), P[0].denominator
    m = max(n, d); s = max(m.bit_length()-60, 0)
    return (log(m >> s)+s*log(2))/4**k

def L1(A, N, chi=lambda n: 1):
    return 2*sum(A[n]*chi(n)/n*exp(-2*pi*n/sqrt(N)) for n in range(1, len(A)))

chi4 = lambda n: 0 if n % 2 == 0 else (1 if n % 4 == 1 else -1)
chi5 = lambda n: (0, 1, -1, -1, 1)[n % 5]
ok = True
def report(name, lhs, rhs, tol=1e-6):
    global ok; g = isclose(lhs, rhs, rel_tol=tol); ok &= g
    print(f"{name:66s} L-side {lhs:.9f}  formula {rhs:.9f}  ratio {lhs/rhs:.7f} {'PASS' if g else 'FAIL'}")

E11 = (0,-1,1,-10,-20); E37 = (0,0,1,-1,0)
A11 = an_list(E11, 11, 700); A37 = an_list(E37, 37, 900)
W11, V11 = periods(E11); W37, V37 = periods(E37)
report("quadrature of Lean omegaIntegral, 11a1 (one real component)", lean_omega_integral(E11), W11)
report("quadrature of Lean omegaIntegral, 37a1 (two real components)", lean_omega_integral(E37), W37)
l11 = L1(A11, 11)
report("11a1/Q: L(1) = Om*5/5^2", l11, W11*5/25)
R = xheight_limit(E37, (F(0), F(0)))
l37 = 2*sum(A37[n]/n*E1(2*pi*n/sqrt(37)) for n in range(1, len(A37)))
report("37a1/Q: L'(1) = Om*R, R = lim h(x(2^j P))/4^j", l37, W37*R, 1e-5)
# number fields: L(E/K,s) = L(E,s) L(E x chi,s)
report("11a1/Q(i): 4^(-1/2) * 2 covol * c=5 / 5^2", l11*L1(A11, 176, chi4), .5*2*V11*5/25)
report("11a1/Q(sqrt5): 5^(-1/2) * Om^2 * 5*5 / 5^2", l11*L1(A11, 275, chi5), W11**2/sqrt(5))
report("37a1/Q(i): 4^(-1/2) * 2 covol * (2R), height summed over K", l37*L1(A37, 37*16, chi4), .5*2*V37*2*R, 1e-5)
print("control: Lebesgue instead of twice Lebesgue would give ratio 2; h/[K:Q] would give ratio 2 on the last line")
print("ALL PASS" if ok else "FAILURE")
