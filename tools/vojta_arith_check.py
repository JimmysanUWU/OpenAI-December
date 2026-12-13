"""Round 9 checks for Vojta Appendix C (From sections to heights).

1. Digit inputs: lengths l <= 1 + k h_Y/h, ||z|| <= 2 e^{h/k} <= e^{2 B0 h/k}
   when h >= k log 2, and g_kappa(z) recovers each coordinate (random points).
2. Product formula: choosing alpha_v to omit a largest coordinate in each
   block at each place, sum_v log|q_{alpha_v}(z)|_v = -h exactly.
3. Exact bookkeeping of Taylor matrices, probe bounds, the product-formula
   chain to -gamma h/2, and the degrees in the separation step.
Run: python3 -I vojta_arith_check.py
"""
import math, random, itertools
from fractions import Fraction

FAIL = []
def rep(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: FAIL.append(name)

def factor(n):
    n = abs(n); f = {}; d = 2
    while d*d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def vp(n, p):
    e = 0
    while n % p == 0: n //= p; e += 1
    return e

random.seed(18)
ok1 = ok2 = True; cnt = 0
for _ in range(300):
    a, b = random.randint(2, 3), random.randint(2, 3)
    while True:
        Y = [random.choice([-1, 1])*random.randint(1, 10**random.randint(2, 7)) for _ in range(a)]
        Z = [random.choice([-1, 1])*random.randint(1, 10**random.randint(2, 7)) for _ in range(b)]
        gY = math.gcd(*Y); gZ = math.gcd(*Z)
        Y = [y//gY for y in Y]; Z = [z//gZ for z in Z]
        hY = math.log(max(map(abs, Y))); hZ = math.log(max(map(abs, Z))); h = hY + hZ
        k = random.randint(2, 8)
        if h >= k*math.log(2): break
    beta = math.ceil(math.exp(h/k))
    def digits(x):
        s = 1 if x >= 0 else -1; x = abs(x); d = []
        while x: d.append(x % beta); x //= beta
        return s, d
    lY = max(len(digits(y)[1]) for y in Y); lZ = max(len(digits(z)[1]) for z in Z)
    ok1 &= lY <= 1 + k*hY/h + 1e-9 and lZ <= 1 + k*hZ/h + 1e-9
    z = [beta]
    for x, l in [(y, lY) for y in Y] + [(zz, lZ) for zz in Z]:
        s, d = digits(x); d = d + [0]*(l - len(d)); z += [s*t for t in d]
        ok1 &= sum(s*d[j]*beta**j for j in range(l)) == x
    B0 = random.uniform(1.5, 20)
    ok1 &= max(map(abs, z)) <= 2*math.exp(h/k) <= math.exp(2*B0*h/k)
    # product formula over the finitely many relevant places
    coords = Y + Z
    primes = set()
    for c in coords: primes |= set(factor(c))
    tot = 0.0
    # archimedean: omit largest |Y|, |Z|
    M = 1
    for c in coords: M *= c
    tot += math.log(abs(M)) - math.log(max(map(abs, Y))) - math.log(max(map(abs, Z)))
    for p in primes:
        # |c|_p = p^{-v_p(c)}; omit the coordinate of largest |.|_p = least valuation
        vY = min(vp(y, p) for y in Y); vZ = min(vp(zz, p) for zz in Z)
        tot += -(sum(vp(c, p) for c in coords) - vY - vZ)*math.log(p)
    ok2 &= abs(tot + h) < 1e-6*max(1, h); cnt += 1
rep("digit inputs: length bounds, ||z|| <= 2e^(h/k) <= e^(2 B0 h/k), g_kappa recovers coordinates (300 points)", ok1)
rep(f"product formula with per-place omitted maxima: sum_v log|q_alpha_v|_v = -h ({cnt} points)", ok2)

ok = True; nchk = 0
for _ in range(4000):
    a, b = random.randint(2, 5), random.randint(2, 5)
    ell = random.randint(2, 30); gamma = Fraction(random.randint(1, 99), 100)
    delta = gamma/4 * Fraction(random.randint(1, 99), 100)
    cY = a*ell + 1 + delta; cZ = b*ell - 1 + delta; B0 = cY + cZ + 1
    rho = Fraction(1, random.randint(2, 60))
    if not ((ell+rho)*(a-1) <= cY and (ell+rho)*(b-1) <= cZ): continue
    lY, lZ = random.randint(1, 12), random.randint(1, 12)
    dq = (a-1)*lY + (b-1)*lZ; mk = cY*lY + cZ*lZ
    ok &= (ell+rho)*dq <= mk
    T = rho.denominator*random.randint(1, 6); J0 = rho*T
    degR = (ell*T + J0)*dq
    ok &= degR == (ell+rho)*T*dq and degR <= mk*T
    LT = math.floor(mk*T) - degR + J0
    ok &= LT >= J0
    f = 1 + a*lY + b*lZ
    if f <= 12 and LT < 400:
        r = a*b*math.comb(int(LT)+f, f); d = math.comb(int(J0)+f, f)
        A0 = a*b*(1 + mk/rho)**f
        ok &= Fraction(r, d) <= a*b*Fraction(LT, J0)**f <= A0
    ok &= J0*dq + LT <= T*(mk - ell*dq + rho)
    ok &= mk - ell*dq == (ell+1+delta)*lY + (ell-1+delta)*lZ
    # heights with deficit hY - hZ <= -gamma h, and eta <= gamma h / 4
    h = Fraction(random.randint(100, 10**6), 7)
    hY = h*Fraction(random.randint(0, 1000), 1000)*(1-gamma)/2; hZ = h - hY
    ok &= hY - hZ <= -gamma*h
    eta = gamma*h/4 * Fraction(random.randint(0, 100), 100)
    arch = (ell+1+delta)*hY + (ell-1+delta)*hZ + eta
    ok &= arch + ell*((a-1)*hY + (b-1)*hZ) == cY*hY + cZ*hZ + eta
    ok &= cY*hY + cZ*hZ + eta <= B0*h
    chain = -ell*h + arch
    ok &= chain == hY - hZ + delta*h + eta
    ok &= chain <= -gamma*h/2 and -gamma*h/2 == -(gamma/(2*B0))*(B0*h)
    # separation step
    s = random.randint(2, 6); P = random.choice([3, 5, 7])**(s-1); D = T*P
    C0 = (s-1)*(cY + cZ); Cs = C0 + 4
    if T >= f:
        ok &= C0*D + f*(P-1) <= (C0+1)*D
    ok &= (ell+3*rho)*T - 2*J0 == (ell+rho)*T
    ok &= rho*D + (C0+1+2*rho)*D == (C0+1+3*rho)*D <= Cs*D
    ok &= J0 + (LT - J0) == LT
    nchk += 1
rep(f"Appendix C bookkeeping: L_T >= J_0, r/d <= A_0, w-degree, chain to -gamma h/2 = -zeta H, G degree <= C_* D ({nchk} parameter sets)", ok)

print("ALL PASS" if not FAIL else f"{len(FAIL)} FAIL: {FAIL}")
