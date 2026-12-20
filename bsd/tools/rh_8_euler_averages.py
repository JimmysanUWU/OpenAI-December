"""Round 164: RH paper Ch. 8 (Def 8.9 brackets, (8.3), Prop 8.35's (8.13)-(8.14), §8.7 frames (8.18)-(8.19),
Prop 8.37's monotonicity and filtration-path steps), exact polynomial calculus with sympy.

Brackets: e(x, y) differentiates in the direction -(x^* y + y^* x) of the width (Def 8.9).
Checks:
 1. (8.3) e(x,y)e(z,t) + e(x,z)e(y,t) + e(x,t)e(y,z) = 0 on polynomials affine along rank-one directions
    (det and nonnegative combinations of principal minors of a symbolic 4x4 Hermitian width; random forms).
    Control: on a polynomial that is not affine along rank-one directions (tr(W^2)) the identity fails.
 2. (8.13): chi = det(A + B) at diagonal widths with A + B = I: e(x_j, x_l) e(y_j, y_l) chi = -2.
 3. (8.14): the average chi = (det(A + B) + det(A + conj B))/2 has e(i x_j, x_l) e(i y_j, y_l) chi = 0, keeps (8.13), is
    invariant under conjugating B alone and equals det(A + B) at real symmetric widths. Control: det(A + B) alone
    gives -2 instead of 0, so the average over the two realizations is what the proof needs.
 4. the monotonicity used in §8.7: a polynomial affine along rank-one directions and nonnegative on the PSD cone
    is monotone, P(W) <= P(W + D) for D >= 0 (nonnegative combinations of principal minors, random PD data).
 5. Prop 8.37 test paths: from the default width I/2 to any positive definite w by steps +-(rational) v v^T with all
    intermediate widths positive definite (diagonalize up to a common upper width, then down); for small w
    (0 < w < I/2) every step goes down and w is the last width.
"""
import itertools, random
import numpy as np
import sympy as sp
random.seed(164); rng = np.random.default_rng(164)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)

n = 4
ts = sp.symbols('t0:4', real=True)
def width_poly(P, W0, dirs):
    """P(W0 + sum t_k D_k) as a sympy polynomial in t"""
    W = sp.Matrix(W0) + sum((t*sp.Matrix(D) for t, D in zip(ts, dirs)), sp.zeros(n, n))
    return sp.expand(P(W))
def edir(x, y):
    x = sp.Matrix(x); y = sp.Matrix(y)
    return -(x.conjugate()*y.T + y.conjugate()*x.T).T
def mixed(P, W0, pairs):
    dirs = [edir(x, y) for x, y in pairs]
    poly = width_poly(P, W0, dirs)
    expr = poly
    for t in ts[:len(pairs)]: expr = sp.diff(expr, t)
    return sp.nsimplify(sp.expand(expr.subs({t: 0 for t in ts})))
def det(W): return W.det(method="berkowitz")
def minors_combo(c):
    def P(W):
        tot = 0
        for S, cs in c:
            tot += cs*W.extract(list(S), list(S)).det(method="berkowitz") if S else cs
        return tot
    return P
def rvec():
    return [sp.Rational(random.randint(-2, 2)) + sp.I*random.randint(-1, 1) for _ in range(n)]
def rherm():
    M = [[0]*n for _ in range(n)]
    for i in range(n):
        M[i][i] = sp.Rational(random.randint(-2, 3))
        for j in range(i + 1, n):
            z = random.randint(-2, 2) + sp.I*random.randint(-1, 1)
            M[i][j] = z; M[j][i] = sp.conjugate(z)
    return M
ok1 = True; ctrl = 0
for trial in range(12):
    W0 = rherm(); x, y, z, t = rvec(), rvec(), rvec(), rvec()
    subsets = [S for k in range(0, n + 1) for S in itertools.combinations(range(n), k)]
    c = [(S, random.randint(0, 3)) for S in random.sample(subsets, 5)]
    for P in (det, minors_combo(c)):
        val = mixed(P, W0, [(x, y), (z, t)]) + mixed(P, W0, [(x, z), (y, t)]) + mixed(P, W0, [(x, t), (y, z)])
        ok1 &= sp.simplify(val) == 0
    tr2 = lambda W: (W*W).trace()
    val = mixed(tr2, W0, [(x, y), (z, t)]) + mixed(tr2, W0, [(x, z), (y, t)]) + mixed(tr2, W0, [(x, t), (y, z)])
    ctrl += sp.simplify(val) != 0
report("(8.3) polarization identity for det and principal-minor combinations (24 cases)", ok1)
report("control: tr(W^2) (not affine along rank-one directions) breaks (8.3) (%d of 12)" % ctrl, ctrl > 0)

# 2-3: chi on 2m marks: x-block (marks of type M) and y-block, widths A (on x) and B (on y) of size m
m = 3
a = sp.symbols('a0:%d' % (2*m*m), real=True); b = sp.symbols('b0:%d' % (2*m*m), real=True)
def herm_from(sym):
    M = sp.zeros(m, m); k = 0
    for i in range(m):
        M[i, i] = sym[k]; k += 1
    for i in range(m):
        for j in range(i + 1, m):
            M[i, j] = sym[k] + sp.I*sym[k + 1]; M[j, i] = sym[k] - sp.I*sym[k + 1]; k += 2
    return M
A = herm_from(a); B = herm_from(b)
def mixed_AB(chi, dA, dB, A0, B0):
    s1, s2 = sp.symbols('s1 s2', real=True)
    e = chi(A0 + s1*dA, B0 + s2*dB)
    return sp.simplify(sp.diff(sp.expand(e), s1, s2).subs({s1: 0, s2: 0}))
det_chi = lambda A_, B_: (A_ + B_).det(method="berkowitz")
avg_chi = lambda A_, B_: sp.expand(((A_ + B_).det(method="berkowitz") + (A_ + B_.conjugate()).det(method="berkowitz"))/2)
ok2 = True; ok3 = True; c3 = True
for _ in range(6):
    d = [sp.Rational(random.randint(1, 9), 10) for _ in range(m)]
    A0 = sp.diag(*d); B0 = sp.eye(m) - A0            # diagonal widths, A + B = I
    j, l = random.sample(range(m), 2)
    ej = [1 if i == j else 0 for i in range(m)]; el = [1 if i == l else 0 for i in range(m)]
    def dirm(x, y):
        x = sp.Matrix(x); y = sp.Matrix(y); return -(x.conjugate()*y.T + y.conjugate()*x.T).T
    Dre = dirm(ej, el); Dim = dirm([sp.I*v for v in ej], el)
    ok2 &= mixed_AB(det_chi, Dre, Dre, A0, B0) == -2
    ok3 &= mixed_AB(avg_chi, Dre, Dre, A0, B0) == -2 and mixed_AB(avg_chi, Dim, Dim, A0, B0) == 0
    c3 &= mixed_AB(det_chi, Dim, Dim, A0, B0) == -2
report("(8.13): e(x_j,x_l)e(y_j,y_l) det(A+B) = -2 at diagonal widths with A+B = I", ok2)
report("(8.14): the conjugation average gives 0 in the imaginary directions and keeps -2 in the real ones", ok3)
report("control: det(A+B) alone gives -2 in the imaginary directions too", c3)
inv = sp.simplify(avg_chi(A, B) - avg_chi(A, B.conjugate())) == 0
Ar = A.subs({a[k]: 0 for k in range(m, 2*m*m) if (k - m) % 2 == 1}); Br = B.subs({b[k]: 0 for k in range(m, 2*m*m) if (k - m) % 2 == 1})
realok = sp.simplify(avg_chi(Ar, Br) - (Ar + Br).det(method="berkowitz")) == 0
report("chi invariant under conjugating B alone; equals det(A+B) at real symmetric widths", inv and realok)

ok4 = True
for _ in range(400):
    k = 4
    subsets = [S for r in range(0, k + 1) for S in itertools.combinations(range(k), r)]
    c = [(S, rng.uniform(0, 2)) for S in random.sample(subsets, 6)]
    def P(W): return sum(cs*(np.linalg.det(W[np.ix_(S, S)]) if S else 1.0) for S, cs in c)
    G = rng.normal(size=(k, k)); W = G @ G.T + 0.1*np.eye(k)
    H = rng.normal(size=(k, 2)); D = H @ H.T
    ok4 &= P(W) <= P(W + D) + 1e-9
report("monotonicity: P(W) <= P(W + D) for D >= 0 (nonnegative principal-minor combinations)", ok4)

ok5 = True
for _ in range(300):
    k = random.randint(2, 4)
    G = rng.normal(size=(k, k)); w = G @ G.T + 0.05*np.eye(k)
    small = random.random() < 0.5
    if small:
        lam_max = np.linalg.eigvalsh(w).max(); w = w*(0.45/lam_max)      # 0 < w < I/2
    start = 0.5*np.eye(k)
    # up: to a common upper width U = c I with c >= max eigenvalue of w and 1/2; then down
    path = [start]
    if not small:
        c = max(0.5, np.linalg.eigvalsh(w).max()) + 0.5
        for i in range(k):                                  # add squares (c - 1/2) e_i e_i^T
            v = np.zeros(k); v[i] = 1; path.append(path[-1] + (c - 0.5)*np.outer(v, v))
        top = path[-1]
    else:
        top = start
    lam, V = np.linalg.eigh(top - w)                      # top - w >= 0: go down by its eigen-squares
    for li, vi in zip(lam, V.T):
        if li > 1e-12: path.append(path[-1] - li*np.outer(vi, vi))
    ok5 &= all(np.linalg.eigvalsh(Wt).min() > 0 for Wt in path) and np.allclose(path[-1], w)
    if small:
        ok5 &= all(np.linalg.eigvalsh(path[i] - path[i + 1]).min() >= -1e-12 for i in range(len(path) - 1))
report("filtration paths from I/2 to w through positive definite widths; small w reached going down only", ok5)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
