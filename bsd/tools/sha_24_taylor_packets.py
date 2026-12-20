"""Round 49: Sha paper Section 24.1, Taylor packets on the torsion grid (Def 24.1, Example 24.2, Lemma 24.3 counts).

I_J = {alpha in Z_{>=0}^g : sum_{i<g} alpha_i + alpha_g/e < J - g}. Checks by brute force:
 |I_J| = e * C(J-1, g)  (so m = d^{2g} e C(J-1, g) rows over the d^{2g} grid points);
 N = h^0([d]^* H^J) = d^{2g} e J^g / g!  (Riemann-Roch on an abelian variety, ([d]^*H^J)^g = d^{2g} J^g H^g);
 m/N = prod_{i=1}^g (1 - i/J), so the kernel has dimension N(1 - prod) = O_g(1/J) N  (~ g(g+1)/(2J) N);
 Example 24.2 (g = 2, J = 4): 3e monomials u2^j (j < 2e), u1 u2^j (j < e).
"""
import itertools, math
from fractions import Fraction
ok = True
def count(g, J, e):
    c = 0
    for alpha in itertools.product(range(e * J + 1), repeat=g):
        if sum(alpha[:-1]) + Fraction(alpha[-1], e) < J - g:
            c += 1
    return c
for g in (1, 2, 3):
    for J in range(g + 1, g + 6):
        for e in (1, 2, 3):
            c = count(g, J, e)
            ok &= c == e * math.comb(J - 1, g)
print("|I_J| = e C(J-1, g) for g <= 3, J <= g+5, e <= 3")
for g in (1, 2, 3, 4):
    for J in (g + 1, 10, 100, 1000):
        for d in (1, 2, 4):
            e = 2
            m = d ** (2 * g) * e * math.comb(J - 1, g)
            N = Fraction(d ** (2 * g) * e * J ** g, math.factorial(g))
            prod = math.prod(Fraction(J - i, J) for i in range(1, g + 1))
            ok &= Fraction(m) / N == prod
    J = 10 ** 6
    kern = 1 - math.prod(1 - i / J for i in range(1, g + 1))
    ok &= abs(kern * J - g * (g + 1) / 2) < 1e-3
print("m/N = prod (1 - i/J); kernel fraction ~ g(g+1)/(2J)")
# Example 24.2
for e in (1, 2, 5):
    mons = [(a1, a2) for a1 in range(4) for a2 in range(4 * e) if a1 + Fraction(a2, e) < 2]
    ok &= sorted(mons) == sorted([(0, j) for j in range(2 * e)] + [(1, j) for j in range(e)])
print("Example 24.2: packet is u2^j (j<2e), u1 u2^j (j<e)")
print("PASS" if ok else "FAIL")
