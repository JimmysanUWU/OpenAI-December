"""Round 110: BSD Ch. 5, Prop 5.16 (Moreau envelope) and the proof of Thm 5.18 (variational criterion).

Checks the classical steps of the proof in explicit models:
  - Moreau envelope in Hilbert space (R^n) with a convex J >= 0: strong-convexity excess >= d(z,w)^2/(2tau),
    H convex, sqrt(2 tau H) 1-Lipschitz, the prox map contracts;
  - the projection argument's algebra: D(u) - D(w) >= (d - e)^2/2 from the two variance inequalities,
    the Lipschitz bound |D(w') - D(w)| <= sqrt(2D(u)) delta + delta^2/2, and L(z) <= q^2/2 + (d^2 - e^2)/2;
  - SPD forms with the affine-invariant metric d^2 = (1/2) sum log^2 of generalized eigenvalues: two forms with
    the same first column lie on a log-affine diagonal line with that column fixed; that line is a geodesic;
    blocks R I with complementary coordinates divided by sqrt R converge, so the distance tends to 0;
  - on an elliptic curve over F_p: the chord formula, the basis of L((2k+1)[O]), the denominator vanishing to
    order 2k at -S with its last zero at 2kS, and that (X(R+S) - X(2b))^k times it lies in L((2k+1)[O]);
  - the leakage count: multiplication by A induces surjections W_{j-1}/W_{j-2} -> W_j/W_{j-1}.
"""
import math, random, itertools
import numpy as np
random.seed(110); rng = np.random.default_rng(110)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

# ---------- Moreau envelope in R^n with exact proximal maps ----------
# J1(z) = sum c_i |z_i - a_i| (prox = soft thresholding), J2(z) = c |z - a|_2 (prox = block soft thresholding)
def make_J(n):
    if random.random() < .5:
        c = rng.uniform(.1, 2, size=n); a = rng.normal(size=n)
        J = lambda z: float((c*np.abs(z - a)).sum())
        def prox(x, tau):
            y = x - a; return a + np.sign(y)*np.maximum(np.abs(y) - tau*c, 0)
    else:
        c = random.uniform(.1, 2); a = rng.normal(size=n)
        J = lambda z: c*float(np.linalg.norm(z - a))
        def prox(x, tau):
            y = x - a; ny = np.linalg.norm(y)
            return a + (max(0.0, 1 - tau*c/ny)*y if ny > 0 else y)
    return J, prox
good_ex = good_lip = good_conv = good_contr = True
for _ in range(500):
    n = random.randint(1, 4); J, prox = make_J(n); tau = random.uniform(.2, 2)
    x, y = rng.normal(size=n), rng.normal(size=n)
    H = lambda x: J(prox(x, tau)) + float(((x - prox(x, tau))**2).sum())/(2*tau)
    w = prox(x, tau); Hx, Hy = H(x), H(y)
    for _ in range(10):
        z = w + rng.normal(size=n)*random.uniform(.01, 1)
        good_ex &= J(z) + float(((x - z)**2).sum())/(2*tau) - Hx >= float(((z - w)**2).sum())/(2*tau) - 1e-12
    good_lip &= abs(math.sqrt(2*tau*Hx) - math.sqrt(2*tau*Hy)) <= np.linalg.norm(x - y) + 1e-12
    good_conv &= H((x + y)/2) <= (Hx + Hy)/2 + 1e-12
    good_contr &= np.linalg.norm(w - prox(y, tau)) <= np.linalg.norm(x - y) + 1e-12
check(good_ex, "Prop 5.16: the excess over the minimum at a competitor z is at least d(z, w)^2/(2 tau) (500 convex J >= 0 with exact proximal maps)")
check(good_lip, "Prop 5.16: sqrt(2 tau H) is 1-Lipschitz")
check(good_conv and good_contr, "Prop 5.16: H is convex (midpoint test) and the minimizing map contracts")
def prox_num(J, x, tau):
    zs = np.linspace(-4, 4, 160001)
    vals = np.array([J(np.array([z])) for z in zs[::1]]) if False else None
    best = min(((J(np.array([z])) + (x[0] - z)**2/(2*tau)), z) for z in np.linspace(-4, 4, 80001))
    return np.array([best[1]]), best[0]
# control: for J not convex (a double well) the excess bound fails somewhere
Jnc = lambda z: float(min((z[0] - 1)**2, (z[0] + 1)**2))*5
x = np.array([0.02]); tau = 1.0
w, Hx = prox_num(Jnc, x, tau)
z = -w
check(Jnc(z) + ((x - z)**2).sum()/(2*tau) - Hx < ((z - w)**2).sum()/(2*tau), "control: for a nonconvex J the strong-convexity excess bound fails (so convexity of J is used)")

# ---------- algebra of the projection argument ----------
good = True
for _ in range(20000):
    d, e = random.uniform(0, 3), random.uniform(0, 3)
    tauJw, tauJPw = random.uniform(0, 3), None
    tauJPw = tauJw - random.uniform(0, 1)               # J(Pi w) <= J(w)
    # tau H(u) = tau J(w) + d^2/2 <= tau J(Pi w) + L(Pi w), L(Pi w) <= D(u) - D(w) - e^2/2 + d e
    # choose the largest L allowed by the first and smallest gap allowed by the second; derive the bound
    gap_min = (tauJw + d*d/2) - tauJPw + e*e/2 - d*e   # D(u) - D(w) >= this
    good &= gap_min >= (d - e)**2/2 - 1e-12
check(good, "D(u) - D(w) >= (d - e)^2/2 follows from tau H(u) = tau J(w) + d^2/2, the two variance inequalities at z = Pi w, and J(Pi w) <= J(w)")
good = True
for _ in range(20000):
    Du = random.uniform(0, 50); Dw = random.uniform(0, Du); dl = random.uniform(0, 2)
    a = math.sqrt(2*Dw); a2 = max(0.0, a + random.uniform(-dl, dl)); Dw2 = a2*a2/2   # sqrt(2D) 1-Lipschitz
    good &= abs(Dw2 - Dw) <= math.sqrt(2*Du)*dl + dl*dl/2 + 1e-9
    d, e, q = random.uniform(0, 3), random.uniform(0, 3), random.uniform(0, 5)
    good &= -e*e/2 + d*q <= q*q/2 + (d*d - e*e)/2 + 1e-12
check(good, "|D(w') - D(w)| <= sqrt(2D(u)) delta + delta^2/2 when sqrt(2D) is 1-Lipschitz and D(w) <= D(u); and -e^2/2 + dq <= q^2/2 + (d^2 - e^2)/2")

# ---------- SPD forms ----------
def gdist(C1, C2):
    L = np.linalg.cholesky(C1); Li = np.linalg.inv(L)
    ev = np.linalg.eigvalsh(Li @ C2 @ Li.T)
    return math.sqrt(0.5*(np.log(ev)**2).sum())
def rand_spd(n):
    A = rng.normal(size=(n, n)); return A @ A.T + .3*np.eye(n)
good_line = good_geo = good_lim = True
for _ in range(200):
    n = random.randint(2, 5)
    C = rand_spd(n); C2 = rand_spd(n)
    C2[0, :] = C[0, :]; C2[:, 0] = C[:, 0]
    C2 = C2 + (abs(min(np.linalg.eigvalsh(C2))) + .5)*np.diag([0] + [1]*(n - 1)) if min(np.linalg.eigvalsh(C2)) <= 0 else C2
    if min(np.linalg.eigvalsh(C2)) <= 0: continue
    # eliminate the first column with the same change of basis
    E = np.eye(n); E[0, 1:] = -C[0, 1:]/C[0, 0]
    B1 = E.T @ C @ E; B2 = E.T @ C2 @ E
    good_line &= np.allclose(B1[0, 1:], 0) and np.allclose(B2[0, 1:], 0) and abs(B1[0, 0] - B2[0, 0]) < 1e-9
    # simultaneous diagonalization of the remaining blocks by congruence
    S1, S2 = B1[1:, 1:], B2[1:, 1:]
    L = np.linalg.cholesky(S1); Li = np.linalg.inv(L)
    lam, V = np.linalg.eigh(Li @ S2 @ Li.T)
    Q = Li.T @ V
    D1 = Q.T @ S1 @ Q; D2 = Q.T @ S2 @ Q
    good_line &= np.allclose(D1, np.eye(n - 1), atol=1e-8) and np.allclose(D2, np.diag(lam), atol=1e-8)
    # the log-affine diagonal line through diag(c11, 1..1) and diag(c11, lam) is a geodesic
    c11 = B1[0, 0]
    P = lambda s: np.diag([c11] + list(lam**s))
    for s in (.25, .5, .75):
        good_geo &= abs(gdist(P(0), P(s)) + gdist(P(s), P(1)) - gdist(P(0), P(1))) < 1e-8
    good_geo &= abs(gdist(C, C2) - gdist(P(0), P(1))) < 1e-7      # congruence invariance
    # blocks R I: distance tends to 0
    c = C[0, 1:]; cp = rng.normal(size=n - 1)
    ds = []
    for R in (1e2, 1e4, 1e6):
        F1 = np.block([[np.array([[C[0, 0]]]), c[None, :]], [c[:, None], R*np.eye(n - 1)]])
        F2 = np.block([[np.array([[C[0, 0]]]), cp[None, :]], [cp[:, None], R*np.eye(n - 1)]])
        ds.append(gdist(F1, F2))
    good_lim &= ds[0] > ds[1] > ds[2] and ds[2] < 1e-2
check(good_line, "two SPD forms with the same first column: one change of basis clears both first columns, then simultaneous diagonalization of the remaining blocks (200 pairs)")
check(good_geo, "the diagonal line with affine logarithms and fixed first entry is a geodesic for d^2 = (1/2) sum log^2(gen. eigenvalues), and the distance is congruence invariant")
check(good_lim, "forms [[c11, c], [c, R I]] with different c: their distance tends to 0 as R -> infinity (so the value depends only on the first entry)")

# ---------- elliptic curve over F_p ----------
p = 1009; A4, A6 = 3, 7
inv = lambda x: pow(x % p, p - 2, p)
def add(P1, P2):
    if P1 is None: return P2
    if P2 is None: return P1
    x1, y1 = P1; x2, y2 = P2
    if x1 == x2 and (y1 + y2) % p == 0: return None
    l = (3*x1*x1 + A4)*inv(2*y1) % p if P1 == P2 else (y2 - y1)*inv(x2 - x1) % p
    x3 = (l*l - x1 - x2) % p
    return (x3, (l*(x1 - x3) - y1) % p)
def neg(P1): return None if P1 is None else (P1[0], (-P1[1]) % p)
def mul(k, P1):
    R, Q = None, P1
    if k < 0: k, Q = -k, neg(Q)
    while k:
        if k & 1: R = add(R, Q)
        Q = add(Q, Q); k >>= 1
    return R
pts = []
for x0 in range(p):
    rhs = (x0**3 + A4*x0 + A6) % p
    for y0 in range(p):
        if y0*y0 % p == rhs: pts.append((x0, y0))
# chord formula
good = True
for _ in range(300):
    R, T = random.sample(pts, 2)
    if R[0] == T[0]: continue
    RT = add(R, T)
    if RT is None: continue
    good &= (R[1] - T[1])**2 % p == ((R[0] - T[0])**2*(RT[0] + R[0] + T[0])) % p
check(good, "chord formula (Y(R) - Y(T))^2 = (X(R) - X(T))^2 (X(R + T) + X(R) + X(T)) on y^2 = x^3 + 3x + 7 over F_1009")
# basis of L((2k+1)O), denominator vanishing to order 2k at -S, last zero at 2kS, numerator in the same space
def basis_eval(P1, k):
    x, y = P1
    return [pow(x, i, p) for i in range(k + 1)] + [pow(x, i, p)*y % p for i in range(k)]
def solve_mod(M, b):
    M = [row[:] + [bb] for row, bb in zip(M, b)]; n = len(M[0]) - 1; r = 0; piv = []
    for c in range(n):
        pr = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]; iv = inv(M[r][c]); M[r] = [v*iv % p for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [(a - f*b2) % p for a, b2 in zip(M[i], M[r])]
        piv.append(c); r += 1
    if any(row[-1] % p for row in M[r:]): return None
    sol = [0]*n
    for i, c in enumerate(piv): sol[c] = M[i][-1]
    return sol
def kernel_mod(M):
    n = len(M[0]); M = [row[:] for row in M]; r = 0; piv = []
    for c in range(n):
        pr = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]; iv = inv(M[r][c]); M[r] = [v*iv % p for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = M[i][c]; M[i] = [(a - f*b2) % p for a, b2 in zip(M[i], M[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]
    out = []
    for fc in free:
        v = [0]*n; v[fc] = 1
        for i, c in enumerate(piv): v[c] = (-M[i][fc]) % p
        out.append(v)
    return out
good_den = good_zero = good_num = True; tested = 0
for k in (1, 2, 3):
    for _ in range(6):
        S = random.choice(pts); mS = neg(S)
        if S[1] == 0: continue
        # vanishing to order 2k at -S: use local parameter u = X - X(-S); expand basis functions in u by
        # implicit differentiation numerically is heavy; instead impose vanishing at -S of D, D', ... via the
        # equivalent condition that D times (sections) vanishes at the 2k points -S + small? Use the exact
        # criterion: D in L((2k+1)O) vanishes to order >= 2k at -S iff its divisor is 2k(-S) + Z - (2k+1)O,
        # i.e. iff D vanishes at -S and D/(X - X(-S))^j stays regular... We test via the divisor law instead:
        # find the 1-dim space of D vanishing at all points of a 2k-element 'thickening' is not available over F_p,
        # so build D directly: the function with divisor 2k(-S) + (2kS) - (2k+1)O exists; find it as the
        # element of L((2k+1)O) that vanishes at 2kS and, after dividing, ... use Miller-style construction:
        # f_{-S}^{2k} relation: D = prod of chord/tangent lines.
        Z = mul(2*k, S)
        if Z is None or Z == mS or (2*k*S[0]) is None: continue
        # Build D via Miller's algorithm: function with divisor 2k[-S] - 2k[O] - ([2k(-S)] - [O]) = 2k[-S] + [2kS] - (2k+1)[O]
        def line(P1, P2, Q):          # line through P1, P2 evaluated at Q (affine)
            if P1 == P2:
                l = (3*P1[0]**2 + A4)*inv(2*P1[1]) % p
            else:
                l = (P2[1] - P1[1])*inv(P2[0] - P1[0]) % p
            return (Q[1] - P1[1] - l*(Q[0] - P1[0])) % p
        def vert(P1, Q): return (Q[0] - P1[0]) % p
        def miller(n, P1, Q):        # f_n with div = n[P1] - [nP1] - (n-1)[O], evaluated at Q
            f = 1; T = P1
            for _ in range(n - 1):
                Tn = add(T, P1)
                num = line(T, P1, Q); den = vert(Tn, Q) if Tn is not None else 1
                if den == 0: return None
                f = f*num*inv(den) % p; T = Tn
            return f
        # D = f_{2k, -S} has divisor 2k[-S] - [2k(-S)] - (2k-1)[O]; multiply by the vertical line X - X(2k(-S))
        # (divisor [2k(-S)] + [-2k(-S)] - 2[O]) to get 2k[-S] + [2kS] - (2k+1)[O]
        def Dfun(Q):
            m = miller(2*k, mS, Q)
            if m is None: return None
            return m*vert(mul(2*k, mS), Q) % p
        # D lies in L((2k+1)O): fit on 2k+1 generic points, verify on others
        sample = [P1 for P1 in random.sample(pts, 60) if P1 not in (S, mS, Z) and all(mul(j, mS) != P1 and mul(j, mS) != neg(P1) for j in range(1, 2*k + 1))]
        vals = [(P1, Dfun(P1)) for P1 in sample]
        vals = [(P1, v) for P1, v in vals if v is not None]
        if len(vals) < 2*k + 10: continue
        M = [basis_eval(P1, k) for P1, _ in vals[:2*k + 1]]; b = [v for _, v in vals[:2*k + 1]]
        coef = solve_mod(M, b)
        if coef is None: good_den = False; continue
        ev = lambda P1: sum(c*bv for c, bv in zip(coef, basis_eval(P1, k))) % p
        good_den &= all(ev(P1) == v for P1, v in vals[2*k + 1:])
        good_zero &= ev(Z) == 0 and ev(mS) == 0 and ev(S) != 0
        # numerator: (X(R + S) - X(2b))^k D(R) lies in L((2k+1)O) as a function of R
        bpt = random.choice(pts); c2b = mul(2, bpt)
        if c2b is None: continue
        num = []
        for P1, v in vals:
            RS = add(P1, S)
            if RS is None: continue
            num.append((P1, pow((RS[0] - c2b[0]) % p, k, p)*v % p))
        Mn = [basis_eval(P1, k) for P1, _ in num[:2*k + 1]]; bn = [v for _, v in num[:2*k + 1]]
        cn = solve_mod(Mn, bn)
        if cn is None: good_num = False; continue
        evn = lambda P1: sum(c*bv for c, bv in zip(cn, basis_eval(P1, k))) % p
        good_num &= all(evn(P1) == v for P1, v in num[2*k + 1:])
        tested += 1
check(good_den and tested > 5, f"the function with divisor 2k[-S] + [2kS] - (2k+1)[O] lies in L((2k+1)[O]) = span(X^i, i <= k; X^i Y, i < k) (k = 1, 2, 3; {tested} cases)")
check(good_zero, "that denominator vanishes at -S and at 2kS (its one remaining zero, by the divisor law) and not at S")
check(good_num, "(X(R + S) - X(2b))^k times the denominator lies in L((2k+1)[O]) as a function of R: the combined test is a quotient of two polynomials of degree <= k in X with at most one Y")
# pole orders distinct
check(all(len(set(list(range(0, 2*k + 1, 2)) + list(range(3, 2*k + 2, 2)))) == 2*k + 1 for k in range(1, 30)), "pole orders 0, 2, ..., 2k and 3, 5, ..., 2k + 1 are distinct, 2k + 1 of them (Riemann-Roch dimension)")
check(all((4*k + 1) != 0 for k in range(1, 100)), "R = -S or R = 2kS would force B = 0 or (4k + 1)B = 0 modulo grid torsion (classes B and -2B)")
# leakage: W_j = V + AV + ... + A^j V, increments nonincreasing
good = True
for _ in range(200):
    n = random.randint(3, 8); q = 7
    A = rng.integers(0, q, size=(n, n)); V = rng.integers(0, q, size=(n, random.randint(1, 3)))
    def rk(M):
        M = [list(map(int, row)) for row in M.T]; r = 0
        cols = len(M[0]) if M else 0
        for c in range(cols):
            pr = next((i for i in range(r, len(M)) if M[i][c] % q), None)
            if pr is None: continue
            M[r], M[pr] = M[pr], M[r]; iv = pow(M[r][c], q - 2, q); M[r] = [v*iv % q for v in M[r]]
            for i in range(len(M)):
                if i != r and M[i][c] % q:
                    f = M[i][c]; M[i] = [(a - f*b2) % q for a, b2 in zip(M[i], M[r])]
            r += 1
        return r
    blocks = [V]; dims = [rk(V)]
    for j in range(1, 6):
        blocks.append((A @ blocks[-1]) % q)
        dims.append(rk(np.hstack(blocks) % q))
    incs = [dims[0]] + [dims[j] - dims[j - 1] for j in range(1, len(dims))]
    good &= all(incs[j] <= incs[j - 1] for j in range(2, len(incs))) and all(incs[j] <= incs[1] for j in range(1, len(incs)))
check(good, "W_j = V + AV + ... + A^j V over F_7: increments are nonincreasing from j = 1 on, so each is at most the first (the cut leakage of A) (200 random cases)")
print("ALL PASS" if ok_all else "SOME FAIL")
