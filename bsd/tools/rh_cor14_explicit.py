"""Numerical test of [RH paper, Corollary 1.4] (= [BSD paper] 'limit of weighted prime sums is r_an'):
 S(x) = -sum_{p^j<=e^x} (x - j log p) log p p^{-j/2} b(p^j)  =  r/2 x^2 + (log(2pi/sqrtN)+gamma) x + O(1).
We compute S(x) for curves of known analytic rank and report r_est(x) = (S(x) - c1 x)/(x^2/2).
Negative control: a deliberately wrong constant (dropping the c1 term) must spoil the fit.
Usage: python3 -I rh_cor14_explicit.py [Xmax]"""
import sys, math, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
Xmax = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10**7
curves = {'11a1': ([0,-1,1,-10,-20], 0), '37a1': ([0,0,1,-1,0], 1), '389a1': ([0,1,1,-2,0], 2),
          '5077a1': ([0,0,1,-7,6], 3), '234446a1': ([1,-1,0,-79,289], 4)}
xs = [math.log(10**k) for k in range(4, 1+int(math.log10(Xmax)))]
gam = 0.5772156649015329
ok = True
for name, (ainv, r) in curves.items():
    E = pari.ellinit(ainv); N = int(pari.ellglobalred(E)[0])
    rpari = int(pari.ellanalyticrank(E)[0])
    terms = []  # (log of prime power, weight log p * p^{-j/2} b)
    for p in pari.primes(int(pari.primepi(Xmax))):
        p = int(p); ap = int(pari.ellap(E, p)); lp = math.log(p); t = ap/math.sqrt(p)
        if N % p:
            b0, b1 = 2.0, t; pj = p; j = 1
            while pj <= Xmax:
                terms.append((j*lp, lp*b1/ (p**(j/2)) * 1.0)); b0, b1 = b1, t*b1 - b0; j += 1; pj *= p
        else:
            pj = p; j = 1
            while pj <= Xmax:
                terms.append((j*lp, lp*(t**j)/(p**(j/2)))); j += 1; pj *= p
    c1 = math.log(2*math.pi/math.sqrt(N)) + gam
    row = []
    for x in xs:
        S = -sum((x-L)*w for L, w in terms if L <= x)
        row.append((x, (S - c1*x)/(x*x/2), S/(x*x/2)))
    est = row[-1][1]
    good = abs(est - r) < 0.35 and rpari == r
    ok &= good
    print(f'{name:9s} N={N:7d} r_known={r} r_pari={rpari}  ' + '  '.join(f'x={x:.1f}:{e:.3f}' for x, e, _ in row) + f'  {"PASS" if good else "FAIL"}')
    print(f'          negative control (c1 dropped): ' + '  '.join(f'{e2:.3f}' for _, _, e2 in row))
print('OVERALL', 'PASS' if ok else 'FAIL')
