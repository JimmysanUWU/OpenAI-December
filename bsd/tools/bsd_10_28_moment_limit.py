"""Round 174: BSD §§10.26 and 10.28, the algebra that turns (10.89) into the moment comparison (10.81) of Prop 10.78.

Notation of §10.26: B(g) = g11 g22 - beta g12^2, <g,T>_beta = g11 T11 + g22 T22 + 2 beta g12 T12, B = D_N + T with
D_N = +-diag(N, -N), R = -det B, s = g - v B^{-1}.
Checks (exact, sympy):
 1. R = N^2 + N(T11 - T22) - det T for the first sign (and with T11, T22 interchanged for the other);
    s = g + v adj(B)/R; B(adj B) = det B + (1 - beta) B12^2 = -R + (1 - beta) B12^2.
 2. R B(s) = R B(g) + v <g, B>_beta - v^2 + (1 - beta) v^2 B12^2 / R.
 3. the first moment: in mu = E[R g + v adj(B)] the coefficient of N in the (1,1) entry is (T11 - T22) g11 - v.
 4. averaging R B(s) - N^2 B(g) over the two signs (the second sign written with the axes interchanged, as the paper
    does) cancels every term linear in N and leaves v <g,T>_beta - det(T) B(g) - v^2 + (1 - beta) v^2 T12^2 (1/R_+ + 1/R_-)/2,
    whose last term tends to zero as N grows; with E R = N^2 = r this is (10.81) from (10.89).
    Writing the second sign as -D_N in the same coordinates gives the same average. Control: one sign alone keeps a
    term linear in N.
 5. completing the square (10.83): theta_B(t) + P(t, n y) = theta_B(t + n B^{-1} y) - theta_{n^2 B^{-1}}(y) with
    theta_M(t) = t^T M t and P(t, y) = 2 t^T y.
 6. (10.84): tr(A B^{-1}) = eta/N + O(N^-2) and tr(B' B^{-1}) = -eta/N + O(N^-2) for A = diag(1, 1-eta), B' = diag(1, 1+eta),
    uniformly over bounded labels T (numeric, N up to 10^6).
"""
import random
import numpy as np
import sympy as sp
random.seed(174); rng = np.random.default_rng(174)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)

N, v, beta = sp.symbols('N v beta', real=True)
g11, g12, g22, T11, T12, T22 = sp.symbols('g11 g12 g22 T11 T12 T22', real=True)
g = sp.Matrix([[g11, g12], [g12, g22]]); T = sp.Matrix([[T11, T12], [T12, T22]])
Bq = lambda M: M[0, 0]*M[1, 1] - beta*M[0, 1]**2
ip = lambda M, P: M[0, 0]*P[0, 0] + M[1, 1]*P[1, 1] + 2*beta*M[0, 1]*P[0, 1]
def data(sign, swap=True):
    D = sp.diag(N, -N) if sign > 0 else sp.diag(-N, N)
    if sign < 0 and swap:
        # interchange the axes throughout: work with the swapped labels so that D_N = diag(N, -N) again
        Pm = sp.Matrix([[0, 1], [1, 0]])
        return sp.diag(N, -N), Pm*g*Pm, Pm*T*Pm
    return D, g, T
ok1 = True; ok2 = True
for sign in (1, -1):
    D, gg, TT = data(sign)
    B = D + TT; R = -B.det()
    if sign > 0: ok1 &= sp.expand(R - (N**2 + N*(T11 - T22) - T.det())) == 0
    s = gg - v*B.inv()
    ok1 &= sp.simplify(s - (gg + v*B.adjugate()/R)) == sp.zeros(2, 2)
    ok1 &= sp.expand(Bq(B.adjugate()) - (B.det() + (1 - beta)*B[0, 1]**2)) == 0
    ok2 &= sp.simplify(R*Bq(s) - (R*Bq(gg) + v*ip(gg, B) - v**2 + (1 - beta)*v**2*B[0, 1]**2/R)) == 0
report("R = N^2 + N(T11 - T22) - det T; s = g + v adj(B)/R; B(adj B) = -R + (1 - beta) B12^2", ok1)
report("R B(s) = R B(g) + v<g,B>_beta - v^2 + (1 - beta) v^2 B12^2/R (both signs)", ok2)

D, gg, TT = data(1); B = D + TT; R = -B.det()
mu11 = sp.expand(R*gg[0, 0] + v*B.adjugate()[0, 0])
ok3 = sp.expand(sp.Poly(mu11, N).coeff_monomial(N) - ((T11 - T22)*g11 - v)) == 0
report("first moment: the coefficient of N in mu_11 is (T11 - T22) g11 - v", ok3)

def avg_expr(swap):
    tot = 0
    for sign in (1, -1):
        D, gg, TT = data(sign, swap)
        B = D + TT; R = -B.det()
        tot += (R*Bq(gg) + v*ip(gg, B) - v**2 + (1 - beta)*v**2*B[0, 1]**2/R) - N**2*Bq(gg)
    return tot/2
E = avg_expr(True)
Rp = N**2 + N*(T11 - T22) - T.det(); Rm = N**2 + N*(T22 - T11) - T.det()
target = v*ip(g, T) - T.det()*Bq(g) - v**2 + (1 - beta)*v**2*T12**2*(1/Rp + 1/Rm)/2
ok4 = sp.simplify(E - target) == 0
lim = sp.limit(sp.simplify((1/Rp + 1/Rm)/2), N, sp.oo)
ok4 &= lim == 0
same = sp.simplify(avg_expr(False) - avg_expr(True)) == 0
D, gg, TT = data(1); B = D + TT; R = -B.det()
one = sp.expand(sp.numer(sp.together((R*Bq(gg) + v*ip(gg, B) - v**2) - N**2*Bq(gg))))
ctrl = sp.Poly(one, N).coeff_monomial(N) != 0
report("averaging over the two signs cancels the N-linear terms and leaves (10.81)'s integrand plus a vanishing term", ok4)
report("writing the second sign as -D_N in the same coordinates gives the same average (B and <,>_beta are swap-invariant)", same)
report("control: one sign alone keeps a term linear in N", ctrl)

t1, t2, y1, y2, n = sp.symbols('t1 t2 y1 y2 n', real=True)
tv = sp.Matrix([t1, t2]); yv = sp.Matrix([y1, y2])
Bs = sp.Matrix([[sp.Symbol('b11'), sp.Symbol('b12')], [sp.Symbol('b12'), sp.Symbol('b22')]])
theta = lambda M, x: (x.T*M*x)[0]
lhs = theta(Bs, tv) + 2*(tv.T*(n*yv))[0]
rhs = theta(Bs, tv + n*Bs.inv()*yv) - theta(n**2*Bs.inv(), yv)
ok5 = sp.simplify(lhs - rhs) == 0
report("completing the square: theta_B(t) + P(t, ny) = theta_B(t + n B^-1 y) - theta_{n^2 B^-1}(y)", ok5)

ok6 = True; eta = 0.01; worst = 0
for _ in range(200):
    Tn = rng.uniform(-5, 5, (2, 2)); Tn = (Tn + Tn.T)/2
    for Nn in (1e2, 1e3, 1e4, 1e6):
        Binv = np.linalg.inv(np.diag([Nn, -Nn]) + Tn)
        a = np.trace(np.diag([1, 1 - eta]) @ Binv) - eta/Nn
        b = np.trace(np.diag([1, 1 + eta]) @ Binv) + eta/Nn
        worst = max(worst, abs(a)*Nn**2, abs(b)*Nn**2)
ok6 = worst < 50
report("(10.84): tr(A B^-1) = eta/N + O(N^-2), tr(B' B^-1) = -eta/N + O(N^-2) (max |error| N^2 = %.1f)" % worst, ok6)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
