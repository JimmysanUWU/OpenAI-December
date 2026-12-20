"""Test of the analytic input behind [BSD paper, (2.9)] = [RH paper, Lemma 11.13, (11.9)] for FAR-APART intervals:
 W(D,L) = sum_{p^j} w_{p,j} b(p^j) (L - |D - j log p|)_+  should equal  -r_an L^2 + O(1+L)  for every separation D >= L,
i.e. the cross-rectangle prime sum is ~ r|I||J| independently of D (a strong consequence of RH for L(E,s)).
Negative control: random Sato-Tate angles (no L-function) give W/L^2 ~ 0 with fluctuations, not -r.
Usage: python3 -I bsd_ch2_crossterm.py [Xmax]"""
import sys, math, random, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
Xmax = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10**7
curves = {'11a1': ([0,-1,1,-10,-20], 0), '37a1': ([0,0,1,-1,0], 1), '389a1': ([0,1,1,-2,0], 2), '5077a1': ([0,0,1,-7,6], 3)}
Lw = 3.0; Ds = [6, 8, 10, 12, math.log(Xmax) - Lw]
random.seed(1)
ok = True
def W(terms, D):
    return sum(w*(Lw - abs(D - L)) for L, w in terms if abs(D - L) < Lw)
for name, (ainv, r) in curves.items():
    E = pari.ellinit(ainv); N = int(pari.ellglobalred(E)[0])
    terms, fake = [], []
    for p in pari.primes(int(pari.primepi(Xmax))):
        p = int(p); ap = int(pari.ellap(E, p)); lp = math.log(p); t = ap/math.sqrt(p)
        if N % p:
            th = random.choice([1, 1])  # placeholder to keep RNG stream aligned
            # Sato-Tate random angle for the control
            while True:
                a = random.uniform(0, math.pi)
                if random.uniform(0, 1) < math.sin(a)**2: break
            tf = 2*math.cos(a)
            for (tt, out) in ((t, terms), (tf, fake)):
                b0, b1 = 2.0, tt; j = 1; pj = p
                while pj <= Xmax:
                    out.append((j*lp, lp*b1/p**(j/2))); b0, b1 = b1, tt*b1 - b0; j += 1; pj *= p
        else:
            j = 1; pj = p
            while pj <= Xmax:
                terms.append((j*lp, lp*t**j/p**(j/2))); fake.append((j*lp, lp*t**j/p**(j/2))); j += 1; pj *= p
    real = [W(terms, D)/Lw**2 for D in Ds]; ctrl = [W(fake, D)/Lw**2 for D in Ds]
    good = all(abs(v + r) < (1 + Lw)/Lw**2 * 1.5 for v in real)
    ok &= good
    print(f'{name:7s} r={r}  W/L^2 at D={",".join(f"{D:.1f}" for D in Ds)}: ' + ' '.join(f'{v:+.3f}' for v in real) + f'  {"PASS" if good else "FAIL"}')
    print(f'        control (random Sato-Tate angles):           ' + ' '.join(f'{v:+.3f}' for v in ctrl))
print('OVERALL', 'PASS' if ok else 'FAIL')
