"""Round 165: RH Prop 8.39, "Lengths on diagonal widths of positive sum" ((8.26), (8.27) and the factor bounds).

Checks:
 1. (8.26) J = det(X + Y) on two symmetric 2x2 blocks: affine along t (1,1)^T(1,1) in X and in Y; scaling the marks of
    one copy by s scales J by s^2; coefficients of X12^2, Y12^2, X12 Y12 are -1, -1, -2; J splits as the product of
    the two diagonal lengths A + B when X, Y are diagonal.
 2. (8.27) arithmetic: det(X0 + tI + N v v^T) = t^2 - r^2 + 2Nt for v = (1,1), (1,-1) (positive for large N, with positive
    trace); lim det(2tI + 2N v v^T)/N = 8t; four steps of size t/2 give 16 t^2.
 3. consistency of the conclusion: with L(A,B) = A + B the split product at (X0 + tI, Y0 + tI) is 4t^2 = det(X0+Y0+2tI),
    within (8.27).
 4. the paper's remark: L_bad = max(A,0) + max(B,0) is convex, nondecreasing and equals A + B on the positive quadrant,
    yet its product increase 2rt + t^2 exceeds 16 t^2 for small t, so (8.27) excludes it.
 5. factor lower bounds for random convex nondecreasing L >= 0 equal to A + B on the quadrant with L(0, -r) = 0:
    if L(r,-r) > 0 the increase to (r+t, -r+t) is >= t L(r,-r)/r, if L(r,-r) = 0 it is >= 2t; hence a positive initial
    factor makes the product increase at least linearly in t, contradicting (8.27) for small t.
"""
import random
import numpy as np
import sympy as sp
random.seed(165); rng = np.random.default_rng(165)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)

x11, x12, x22, y11, y12, y22, t, s, N, r = sp.symbols('x11 x12 x22 y11 y12 y22 t s N r', real=True)
X = sp.Matrix([[x11, x12], [x12, x22]]); Y = sp.Matrix([[y11, y12], [y12, y22]])
J = (X + Y).det()
v = sp.Matrix([1, 1])
ok = sp.degree(sp.expand((X + t*v*v.T + Y).det()), t) <= 1 and sp.degree(sp.expand((X + Y + t*v*v.T).det()), t) <= 1
# scale the marks of copy 1 (index 0 in both blocks) by s
S = sp.diag(s, 1)
ok &= sp.simplify((S*X*S + S*Y*S).det() - s**2*J) == 0
P = sp.Poly(sp.expand(J), x12, y12)
ok &= P.coeff_monomial(x12**2) == -1 and P.coeff_monomial(y12**2) == -1 and P.coeff_monomial(x12*y12) == -2
A1, B1, A2, B2 = sp.symbols('A1 B1 A2 B2', real=True)
ok &= sp.expand((sp.diag(A1, A2) + sp.diag(B1, B2)).det() - (A1 + B1)*(A2 + B2)) == 0
report("(8.26): det(X+Y) is rank-one affine, degree 2 per copy, coefficients -1, -1, -2, splits on diagonal widths", ok)

ok = True
X0 = sp.diag(r, -r)
for vv in (sp.Matrix([1, 1]), sp.Matrix([1, -1])):
    M = X0 + t*sp.eye(2) + N*vv*vv.T
    ok &= sp.expand(M.det() - (t**2 - r**2 + 2*N*t)) == 0 and sp.simplify(M.trace() - (2*t + 2*N)) == 0
lim = sp.limit((2*t*sp.eye(2) + 2*N*v*v.T).det()/N, N, sp.oo)
ok &= sp.simplify(lim - 8*t) == 0 and sp.simplify(4*lim*t/2 - 16*t**2) == 0
report("(8.27) arithmetic: det = t^2 - r^2 + 2Nt for both v, limit slope 8t, total 16 t^2", ok)

ok = True
for _ in range(200):
    rr = rng.uniform(0.1, 3); tt = rng.uniform(1e-4, 0.5)*rr
    L = lambda A, B: A + B
    inc = L(rr + tt, -rr + tt)*L(-rr + tt, rr + tt) - L(rr, -rr)*L(-rr, rr)
    ok &= 0 <= inc <= 16*tt**2 + 1e-12 and abs(L(rr + tt, -rr + tt)*L(-rr + tt, rr + tt) - 4*tt**2) < 1e-12
report("L = A + B: split product increase 4t^2 = det(X0 + Y0 + 2tI), within (8.27)", ok)

ok = True
Lb = lambda A, B: max(A, 0) + max(B, 0)
for _ in range(200):
    rr = rng.uniform(0.1, 3); tt = rng.uniform(1e-4, 1)*2*rr/15
    inc = Lb(rr + tt, -rr + tt)*Lb(-rr + tt, rr + tt) - Lb(rr, -rr)*Lb(-rr, rr)
    ok &= abs(inc - (2*rr*tt + tt**2)) < 1e-9 and inc > 16*tt**2
report("control: max(A,0) + max(B,0) is excluded by (8.27): increase 2rt + t^2 > 16 t^2 for t < 2r/15", ok)

ok = True; lin = 0; cases = 0
for _ in range(3000):
    k = random.randint(1, 3)
    aff = [(rng.uniform(0, 1), rng.uniform(0, 1), -rng.uniform(0, 2)) for _ in range(k)]
    def L(A, B): return max([0.0, A + B] + [a*A + b*B + c for a, b, c in aff])
    rr = rng.uniform(0.2, 3)
    assert L(0, -rr) == 0
    L0 = L(rr, -rr)
    for tt in (1e-3, 1e-2, 0.1*rr):
        inc = L(rr + tt, -rr + tt) - L0
        need = tt*L0/rr if L0 > 0 else 2*tt
        ok &= inc >= need - 1e-12
        if L0 > 0:
            other_inc = L(-rr + tt, rr + tt) - L(-rr, rr)
            prod_inc = L(rr + tt, -rr + tt)*L(-rr + tt, rr + tt) - L0*L(-rr, rr)
            ok &= prod_inc >= L0*other_inc - 1e-12
            lin += prod_inc > 16*tt**2 and tt == 1e-3
    cases += L0 > 0
report("factor lower bounds for random convex nondecreasing extensions (%d with L(r,-r) > 0; %d violate (8.27) at t = 1e-3)" % (cases, lin), ok and lin > 0)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
