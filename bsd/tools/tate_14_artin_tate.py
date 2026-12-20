"""Round 183: Tate Cor 14.1, the Artin-Tate formula as printed at the end of §14, on Y = E1 x E2
over F_p (point counts give the Frobenius traces a, b).
For nonisogenous E1, E2 (a != b): rho = 2 (the two fibers, intersection matrix [[0,1],[1,0]],
determinant -1 = (-1)^(rho-1) as the index theorem says), chi(O_Y) = 0, dim Pic^0 = 2,
no torsion in NS. The formula gives
   #Br(Y) = q^(chi - 1 + dim Pic0) * prod_{i,j}(1 - alpha_i beta_j / q) * #tors^2 / |det|
          = q * prod (1 - alpha_i beta_j/q).
Checks: this is an integer perfect square, equal to (a-b)^2 (exactly, from complex roots).
Controls: exponent 0 gives (a-b)^2/q (an integer only when p | a - b); exponent 2 gives q(a-b)^2
(not a square, q prime). Self-products E x E with End = Z[pi]: rho = 4, the H^1 x H^1 part
contributes (4q - a^2)/q and |det| = |disc Z[pi]| = 4q - a^2, so #Br = 1.
"""
import cmath, math
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
def trace(p, A, B):
    cnt = 1 + sum(1 for x in range(p) for y in range(p) if (y*y - x**3 - A*x - B) % p == 0)
    return p + 1 - cnt
def roots(a, q):
    d = cmath.sqrt(a*a - 4*q); return [(a + d)/2, (a - d)/2]
ok = True; okc0 = 0; okc2 = 0; ncase = 0; okself = True
for p in (5, 7, 11, 13, 17, 19, 23):
    curves = {}
    for A in range(p):
        for B in range(p):
            if (4*A**3 + 27*B*B) % p: curves.setdefault(trace(p, A, B), (A, B))
    tr = sorted(curves)
    for i, a in enumerate(tr):
        for b in tr[i + 1:]:
            al, be = roots(a, p), roots(b, p)
            prod = 1
            for x in al:
                for y in be: prod *= (1 - x*y/p)
            br = p**1*prod
            val = br.real
            ok &= abs(br.imag) < 1e-7 and abs(val - (a - b)**2) < 1e-6 and int(round(val)) == math.isqrt(int(round(val)))**2
            c0 = (a - b)**2/p; okc0 += (abs(c0 - round(c0)) > 1e-9) or ((a - b) % p == 0)   # integer exactly when p | a-b
            c2 = p*(a - b)**2; okc2 += math.isqrt(c2)**2 != c2
            ncase += 1
        # self product with End = Z[pi] (the minimal order containing Frobenius)
        al = roots(a, p)
        if a*a != 4*p:
            part = (1 - al[0]**2/p)*(1 - al[1]**2/p)
            br = p*part/(4*p - a*a)
            okself &= abs(br - 1) < 1e-9
check(f"#Br(E1 x E2) = q prod(1 - a_i b_j/q) = (a-b)^2, a perfect square ({ncase} pairs, p <= 23)", ok)
check("control: exponent 0 gives a non-integer unless p | a-b", okc0 == ncase, f"{okc0}/{ncase}")
check("control: exponent 2 gives a non-square", okc2 == ncase, f"{okc2}/{ncase}")
check("self-product E x E with End = Z[pi]: #Br = 1", okself)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
