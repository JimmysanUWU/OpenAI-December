"""Round 148: BSD §§11.8-11.9 (recovering maps of line bundles from graphs; pairings on successive quotients), the
class and degree algebra. Needs sympy.

Checks:
 1. (11.23): 4x^2 + 4y^2 = 2(x+y)^2 + 2(x-y)^2; the surjection in a pencil along x+y has kernel class -2(x+y)^2, the
    injection in a pencil along x-y goes from 2(x+y)^2 to 2(x+y)^2 + 2(x-y)^2; the degree of -2(x+y)^2 per unit
    rank is -2(|x|^2 + 2<x,y> + |y|^2), whose mixed term changes sign with y -> -y.
 2. (11.24): with d(S(w+c)) - d(S(w)) = c M(S(w)) and int R dsigma = M(S(w)), the slot-degree change cancels the
    twist term u R(z) c exactly.
 3. The final comparison of §11.9: with |x|^2 = M/r, base degree r_y d(S) + r d_y, recovery on the left and
    (11.25) integrated on the right, (11.24) reduces exactly to -4 r r_y a <= -4 r r_y pbar, and the swapped pencils
    give the reverse inequality, so a = pbar.
 4. §11.8 composition: the two relation cuts have limiting degrees d(A) + d(C), d(B) + d(A), the sum is bounded by
    d(A) + d(B) + d(C), and supermodularity leaves at least d(A) for the intersection (symbolic bookkeeping), and the
    choice of M in "A common shift": b + w = c + M - t + w >= c + M - n whenever n >= t - w.
"""
import sympy as sp
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1

x, y = sp.symbols("x y")
ok = sp.expand(4*x**2 + 4*y**2 - (2*(x + y)**2 + 2*(x - y)**2)) == 0
# pencil of step P on line L: 0 -> L - P -> L^2 -> L + P -> 0 (classes); surjection from 0 onto 2(x+y)^2 has P = 2(x+y)^2
P1 = 2*(x + y)**2; ker = 0 - P1
ok &= sp.expand(ker + 2*(x + y)**2) == 0
P2 = 2*(x - y)**2; target = P1 + P2
ok &= sp.expand(target - (4*x**2 + 4*y**2)) == 0
nx, ny, ip = sp.symbols("nx ny ip")       # |x|^2, |y|^2, <x,y>
deg = -2*(nx + 2*ip + ny)
ok &= sp.expand(deg.subs(ip, -ip) - (-2*(nx - 2*ip + ny))) == 0
report("(11.23): 4x^2+4y^2 = 2(x+y)^2 + 2(x-y)^2, kernel class -2(x+y)^2, mixed term odd in y", ok)

u, c, M, dS = sp.symbols("u c M dS")
# integral of R over the rank measure is M; represent the twist term after integration
upper = u*(dS + c*M) - u*c*M           # u d(S(w+c)) + int(-u R c) with int R = M
report("(11.24): u d(S(w+c)) - u c int R dsigma = u d(S(w))", sp.simplify(upper - u*dS) == 0)

r, ry, dy, ny2, a, pbar = sp.symbols("r r_y d_y ny2 a pbar", positive=True)
Mx = sp.symbols("M_S", positive=True)
nx2 = Mx/r
lhs = (ry*dS + r*dy) - 2*r*ry*(nx2 + 2*a + ny2)                 # recovery: degree of the kernel line on the product
rhs = ry*dS + (r*dy - 2*ry*(Mx + r*ny2 + 2*r*pbar))             # u d(S) + int (11.25), u -> r_y, total mass r
diff = sp.expand(lhs - rhs)
ok = sp.simplify(diff - (-4*r*ry*a + 4*r*ry*pbar)) == 0
# swap: a -> -a, pbar -> -pbar
diff2 = diff.subs({a: -a, pbar: -pbar}, simultaneous=True)
ok &= sp.simplify(diff2 - (4*r*ry*a - 4*r*ry*pbar)) == 0
report("§11.9: (11.24) reduces to -4 r r_y a <= -4 r r_y pbar; swapped pencils give the reverse, so a = pbar", ok)

dA, dB, dC, n, t, w, b, Mm = sp.symbols("dA dB dC n t w b Mm")
inter_lb = (dA + dC) + (dB + dA) - (dA + dB + dC)
ok = sp.simplify(inter_lb - dA) == 0
bexpr = (c + Mm - t) + w
ok &= sp.simplify(bexpr - (c + Mm - n) - (n - (t - w))) == 0     # >= 0 exactly when n >= t - w
report("§11.8: composition leaves degree >= d(A); b + w - (c + M - n) = n - (t - w)", ok)

print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
