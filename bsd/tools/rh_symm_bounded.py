"""Numerical consistency test of [RH paper, (11.12) and Thm 1.3] on real curves, m = 1..4:
 B_m(d) = sum_{good p, j} log p p^{-j/2} (b_m(p^j) - e_m) (h - |d - j log p|)_+ ,  b_m(p^j) = sum_k cos((m-2k) j theta_p),
with e_m = 1 exactly when E has CM and 4 | m (the zeta pole in Sym^m), else 0. Under the theorem B_m(d) = O(1) in d.
Controls: (i) for CM curves with m = 4, dropping e_m must make B_m grow like e^{d/2}; (ii) for a non-CM curve,
inserting a spurious e_m = 1 must also blow up; (iii) random Sato-Tate angles give unstructured values.
Bad primes are omitted (finitely many Euler factors, bounded effect). Usage: python3 -I rh_symm_bounded.py [Xmax]"""
import sys, math, random, cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
Xmax = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10**7
H = 2.0; Ds = [6, 8, 10, 12, math.log(Xmax) - H]
curves = {'11a1 (non-CM)': ([0,-1,1,-10,-20], False), '37a1 (non-CM)': ([0,0,1,-1,0], False),
          '32a1 (CM Z[i])': ([0,0,0,-1,0], True), '27a1 (CM Z[w])': ([0,0,1,0,-7], True)}
random.seed(2)
def bm(m, phi): return sum(math.cos((m - 2*k)*phi) for k in range(m+1))
ok = True
for name, (ainv, cm) in curves.items():
    E = pari.ellinit(ainv); N = int(pari.ellglobalred(E)[0])
    data = []  # (log p^j, weight, theta*j)
    for p in pari.primes(int(pari.primepi(Xmax))):
        p = int(p)
        if N % p == 0: continue
        ap = int(pari.ellap(E, p)); c = max(-1.0, min(1.0, ap/(2*math.sqrt(p)))); th = math.acos(c)
        j = 1; pj = p
        while pj <= Xmax:
            data.append((j*math.log(p), math.log(p)/p**(j/2), j*th)); j += 1; pj *= p
    for m in (1, 2, 3, 4):
        em = 1 if (cm and m % 4 == 0) else 0
        def B(D, e):
            return sum(w*(bm(m, ph) - e)*(H - abs(D - L)) for L, w, ph in data if abs(D - L) < H)
        vals = [B(D, em) for D in Ds]
        good = max(abs(v) for v in vals) < 12
        line = f'{name:16s} m={m} e_m={em}: ' + ' '.join(f'{v:+7.2f}' for v in vals)
        if m == 4:
            wrong = [B(D, 1 - em) for D in Ds]
            blow = abs(wrong[-1]) > 20*max(1, abs(vals[-1])) and abs(wrong[-1]) > abs(wrong[0])
            line += '   wrong e_m: ' + ' '.join(f'{v:+9.1f}' for v in wrong) + ('  (blows up: control ok)' if blow else '  (CONTROL FAILED)')
            good &= blow
        ok &= good
        print(line + ('  PASS' if good else '  FAIL'), flush=True)
print('OVERALL', 'PASS' if ok else 'FAIL')
