"""Round 155: checks for PS section 12 (proof of the simultaneous realization
theorem, main.tex L11114-12017): Taylor lifts, ordinary ranks, the cap.

1. Finite Taylor formula: sum_{|b|<=d} tau^{-|b|} (-z)^b d^b P(l)/b! = P(l - z/tau),
   exact, multivariate. Precision: a multiplier known only below order R+|b| leaves the
   product with a derivative of order j-|b| fixed through degree R+j-1. Control: an
   error at order R+|b|-1 changes it.
2. Recovery above R: with P_ge of order >= i-R and degree d < i, terms of the multiplier
   from order R on only enter at order >= i, and dividing j_i(A P_ge) by A returns P_ge.
   Control: degree d >= i loses terms.
3. Ordinary ranks: jets of X-monomials (|nu| < R) and t-powers (< R) at a generic center in
   (X, t, xi) meet only in constants, r_i = dim J_i(X) + i - 1 and the sum is
   D_X + D_t - R. Control: on the graph t = X_1 the rank drops. Columns G(t)^R t^j have
   rank zero when G(t_*) = 0.
4. Simultaneous-frame criterion: with right inverses of norm N on every rho_i, the
   triangular frame built as in the text has inverse norm at most (c N)^g for g grades.
   Control: as S_0 approaches a flag step, N and the frame inverse blow up together.
5. Projection stability: changing a block triangular frame by eps moves the flag
   projections by at most C kappa^2 eps; deleting an off-diagonal block of size delta
   moves them by O(kappa^2 delta). Control: an ill-conditioned frame amplifies.
6. Division by A on jets in the logarithmic coordinate of the ramp costs exp(k^s) times
   a constant independent of the order. Control: in the ordinary coordinate u the cost
   grows like exp((N+1)k^s) with the order N.
7. Heights and embeddings: the mean over embeddings of |log|sigma x|| is at most 2h(x)
   (irreducible quadratics and cubics), and conditioning on a fixed embedding of a ground
   field F multiplies exception frequencies by at most [F:Q] (Q(sqrt2, cbrt3) example).
"""
import math, random, itertools
from fractions import Fraction as Fr
import numpy as np

# ---------- multivariate polynomials as dicts {exponent tuple: coeff} ----------
def padd(a, b, s=1):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + s * v
        if r[k] == 0: del r[k]
    return r

def pmulm(a, b):
    r = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            r[k] = r.get(k, 0) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}

def pderiv(a, beta):
    r = {}
    for k, v in a.items():
        if all(k[i] >= beta[i] for i in range(len(k))):
            c = v
            for i in range(len(k)):
                for t in range(beta[i]): c *= (k[i] - t)
            kk = tuple(k[i] - beta[i] for i in range(len(k)))
            r[kk] = r.get(kk, 0) + c
    return {k: v for k, v in r.items() if v != 0}

def peval_shift(a, shift):
    """P(l + shift) as a polynomial in l, shift a tuple of constants."""
    n = len(shift); r = {}
    for k, v in a.items():
        term = {tuple([0] * n): v}
        for i in range(n):
            # (l_i + s_i)^{k_i}
            lin = {}
            for e in range(k[i] + 1):
                ex = [0] * n; ex[i] = e
                lin[tuple(ex)] = math.comb(k[i], e) * Fr(shift[i]) ** (k[i] - e)
            term = pmulm(term, lin)
        r = padd(r, term)
    return r

def rand_poly(rng, n, d):
    P = {}
    for k in itertools.product(range(d + 1), repeat=n):
        if sum(k) <= d and rng.random() < 0.6:
            P[k] = Fr(rng.randint(-9, 9))
    return {k: v for k, v in P.items() if v != 0}

def check1(rng):
    bad = 0; n_ok = 0
    for _ in range(150):
        n = rng.randint(1, 3); d = rng.randint(1, 4)
        P = rand_poly(rng, n, d)
        if not P: continue
        tau = Fr(rng.randint(2, 9), rng.randint(1, 5))
        z = tuple(Fr(rng.randint(-7, 7), rng.randint(1, 4)) for _ in range(n))
        lhs = {}
        for beta in itertools.product(range(d + 1), repeat=n):
            if sum(beta) > d: continue
            c = Fr(1)
            for i in range(n): c *= (-z[i]) ** beta[i] / math.factorial(beta[i])
            c *= tau ** (-sum(beta))
            lhs = padd(lhs, {k: c * v for k, v in pderiv(P, beta).items()})
        rhs = peval_shift(P, tuple(-zi / tau for zi in z))
        if padd(lhs, rhs, -1): bad += 1
        n_ok += 1
    # precision, one variable in centered coordinate x: multiplier m known below order R+b
    ctrl = 0; prec_bad = 0; tests = 0
    for _ in range(300):
        R = rng.randint(1, 4); j = rng.randint(1, 4); b = rng.randint(0, j)
        D = R + j + 3
        m = [Fr(rng.randint(-5, 5)) for _ in range(D)]
        der = [Fr(0)] * D
        der[j - b] = Fr(rng.randint(1, 5))   # derivative of a centered degree-j monomial: order j-b
        def prod(mm):
            r = [Fr(0)] * D
            for a in range(D):
                for c in range(D - a): r[a + c] += mm[a] * der[c]
            return r[:R + j]
        base = prod(m)
        m2 = m[:R + b] + [Fr(rng.randint(-5, 5)) for _ in range(D - R - b)]
        if prod(m2) != base: prec_bad += 1
        m3 = list(m); m3[R + b - 1] += 1
        if prod(m3) != base: ctrl += 1
        tests += 1
    return bad == 0 and prec_bad == 0 and ctrl == tests, (n_ok, bad, prec_bad, ctrl, tests)

def trunc_mul(a, b, N, n):
    r = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            if sum(k) < N: r[k] = r.get(k, 0) + v1 * v2
    return {k: v for k, v in r.items() if v != 0}

def trunc_inv(a, N, n):
    """inverse of a unit series a (constant term nonzero) truncated at total degree N."""
    z = tuple([0] * n)
    c0 = a[z]
    rest = {k: -v / c0 for k, v in a.items() if k != z}
    inv = {z: Fr(1)}; powr = {z: Fr(1)}
    for _ in range(N):
        powr = trunc_mul(powr, rest, N, n)
        inv = padd(inv, powr)
    return {k: v / c0 for k, v in inv.items()}

def check2(rng):
    bad = 0; ctrl = 0; tests = 0
    for _ in range(120):
        n = rng.randint(1, 2); R = rng.randint(1, 3); d = rng.randint(0, 3)
        i = rng.randint(R + 1, R + d + 1) if d >= 0 else R + 1
        if d >= i: continue
        z = tuple([0] * n)
        A = {z: Fr(rng.randint(1, 5))}
        for k in itertools.product(range(R), repeat=n):
            if 0 < sum(k) < R: A[k] = Fr(rng.randint(-3, 3))
        A = {k: v for k, v in A.items() if v != 0}
        # actual multiplier: A plus unprescribed terms of order >= R
        mult = dict(A)
        for k in itertools.product(range(i + 1), repeat=n):
            if R <= sum(k) < i + 1: mult[k] = mult.get(k, 0) + Fr(rng.randint(-4, 4))
        P = {}
        for k in itertools.product(range(d + 1), repeat=n):
            if i - R <= sum(k) <= d and rng.random() < 0.7: P[k] = Fr(rng.randint(-6, 6))
        P = {k: v for k, v in P.items() if v != 0}
        if not P: continue
        tests += 1
        if trunc_mul(mult, P, i, n) != trunc_mul(A, P, i, n): bad += 1
        back = trunc_mul(trunc_inv(A, i, n), trunc_mul(A, P, i, n), i, n)
        if padd(back, P, -1): bad += 1
    # control: degree d >= i, truncation loses the top terms
    for _ in range(60):
        R, i = 2, 3; d = rng.randint(i, i + 2)
        P = {(d,): Fr(1), (i - R,): Fr(2)}
        A = {(0,): Fr(3), (1,): Fr(1)}
        back = trunc_mul(trunc_inv(A, i, 1), trunc_mul(A, P, i, 1), i, 1)
        if padd(back, P, -1): ctrl += 1
    return bad == 0 and tests > 40 and ctrl == 60, (tests, bad, ctrl)

def rank_frac(rows):
    M = [list(r) for r in rows]; rk = 0
    if not M: return 0
    cols = len(M[0])
    for c in range(cols):
        piv = next((r for r in range(rk, len(M)) if M[r][c] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        for r in range(len(M)):
            if r != rk and M[r][c] != 0:
                f = M[r][c] / M[rk][c]
                M[r] = [x - f * y for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk

def jet_row(expo, center, order, nvar):
    """Taylor coefficients at center of the monomial prod x^expo, up to total order < order."""
    row = []
    for mu in itertools.product(range(order), repeat=nvar):
        if sum(mu) >= order: continue
        c = Fr(1)
        for k in range(nvar):
            if mu[k] > expo[k]: c = Fr(0); break
            c *= math.comb(expo[k], mu[k]) * center[k] ** (expo[k] - mu[k])
        row.append(c)
    return row

def check3(rng):
    bad = 0; info = []
    for nX in (1, 2, 3):
        for R in (2, 3, 4):
            nvar = nX + 2  # X, t, one clock xi
            center = [Fr(rng.randint(2, 9), rng.randint(1, 3)) for _ in range(nvar)]
            Xmon = [nu for nu in itertools.product(range(R), repeat=nX) if sum(nu) < R]
            tot = 0
            for i in range(1, R + 1):
                rows = [jet_row(tuple(nu) + (0, 0), center, i, nvar) for nu in Xmon]
                rows += [jet_row(tuple([0] * nX) + (j, 0), center, i, nvar) for j in range(R)]
                ri = rank_frac(rows)
                want = math.comb(nX + i - 1, nX) + i - 1
                if ri != want: bad += 1
                tot += ri
            DX = sum(math.comb(nX + i - 1, nX) for i in range(1, R + 1))
            Dt = R * (R + 1) // 2
            if tot != DX + Dt - R: bad += 1
            # control: on the graph t = X_1 (restrict before forming jets) the rank drops
            totg = 0
            for i in range(1, R + 1):
                rows = [jet_row(tuple(nu), center[:nX], i, nX) for nu in Xmon]
                rows += [jet_row(tuple([j] + [0] * (nX - 1)), center[:nX], i, nX) for j in range(R)]
                totg += rank_frac(rows)
            info.append((nX, R, tot, totg))
            if not totg < tot: bad += 1
    # G(t)^R t^j: G(t) = t - t_*, all jets below order R vanish at t_*
    for R in (2, 3, 4):
        ts = Fr(rng.randint(2, 9), 3)
        G = [-ts, Fr(1)]
        GR = [Fr(1)]
        for _ in range(R):
            GR = [sum(GR[a] * G[c - a] for a in range(len(GR)) if 0 <= c - a < 2) for c in range(len(GR) + 1)]
        for j in range(R):
            poly = [Fr(0)] * j + GR
            # Taylor coefficients at ts below order R
            for o in range(R):
                val = sum(poly[e] * math.comb(e, o) * ts ** (e - o) for e in range(o, len(poly)))
                if val != 0: bad += 1
    return bad == 0, (bad, info)

def frame_from_criterion(S0, grades):
    """grades: list of index lists (grade 0 first); F^i = span of grades i..end.
    Build the triangular frame of the text and return (matrix, N = max right-inverse norm)."""
    n = S0.shape[0]; g = len(grades)
    cols = []; Ns = []
    def proj_rows(idx_from):
        idx = [x for gi in grades[:idx_from] for x in gi]
        return idx
    for i in range(g):
        # rho_{i+1}: S0 -> H0 / F^{i+1} = coordinates in grades 0..i
        idx = proj_rows(i + 1)
        rho = S0[idx, :]
        sv = np.linalg.svd(rho, compute_uv=False)
        nz = sv[sv > 1e-12 * max(1, sv.max())]
        if len(nz): Ns.append(1 / nz.min())
    # K_i = S0 cap F^i; v in K_i minus K_{i+1}
    blocks = []
    prevK = S0
    Ks = []
    for i in range(g + 1):
        idx = proj_rows(i)  # coordinates that must vanish for F^i
        if not idx:
            K = S0.copy()
        else:
            A = S0[idx, :]
            u, s, vh = np.linalg.svd(A)
            rk = int((s > 1e-10 * max(1, s.max() if len(s) else 1)).sum())
            null = vh[rk:].conj().T
            K = S0 @ null if null.size else np.zeros((n, 0))
            if K.shape[1]:
                q, _ = np.linalg.qr(K); K = q
        Ks.append(K)
    for i in range(g):
        Ki, Kn = Ks[i], Ks[i + 1]
        if Ki.shape[1] == 0:
            V = np.zeros((n, 0)); rk = 0
        else:
            # orthogonal complement of Kn inside Ki
            if Kn.shape[1]:
                Pn = Kn @ np.linalg.pinv(Kn)
                W = Ki - Pn @ Ki
            else:
                W = Ki
            u, s, vh = np.linalg.svd(W)
            rk = int((s > 1e-9).sum())
            V = u[:, :rk]
        cols.append(V)
        # grade-i projections of these, complement inside grade i
        gi = grades[i]
        proj = V[gi, :]
        if rk:
            q, _ = np.linalg.qr(proj, mode='complete')
            comp = q[:, rk:]
        else:
            comp = np.eye(len(gi))
        E = np.zeros((n, comp.shape[1])); E[gi, :] = comp
        cols.append(E)
    Fm = np.hstack(cols)
    return Fm, max(Ns) if Ns else 1.0

def check4(rng):
    nr = np.random.default_rng(155)
    bad = 0; ratios = []; ctrl = []
    for _ in range(300):
        g = rng.randint(2, 4)
        sizes = [rng.randint(1, 3) for _ in range(g)]
        n = sum(sizes); grades = []; s = 0
        for sz in sizes: grades.append(list(range(s, s + sz))); s += sz
        dimS = rng.randint(1, n - 1)
        S0 = nr.standard_normal((n, dimS))
        S0, _ = np.linalg.qr(S0)
        Fm, N = frame_from_criterion(S0, grades)
        if Fm.shape[1] != n: bad += 1; continue
        inv = np.linalg.norm(np.linalg.inv(Fm), 2)
        ratios.append(math.log(inv) / math.log(max(2.0, 2 * N)) )
        if inv > (2 * N) ** g * (1 + 1e-9): bad += 1
        if np.linalg.norm(Fm, 2) > math.sqrt(n) + 1e-9: bad += 1
    # control: S0 = span(e_0 + eps e_last, ...) approaches the last flag step
    for eps in [1e-1, 1e-2, 1e-3, 1e-4]:
        grades = [[0], [1], [2]]
        S0 = np.array([[eps], [0.0], [1.0]]); S0 /= np.linalg.norm(S0)
        Fm, N = frame_from_criterion(S0, grades)
        ctrl.append((round(math.log10(N), 1), round(math.log10(np.linalg.norm(np.linalg.inv(Fm), 2)), 1)))
    grow = all(ctrl[k + 1][0] > ctrl[k][0] and ctrl[k + 1][1] > ctrl[k][1] for k in range(len(ctrl) - 1))
    return bad == 0 and grow, (bad, round(max(ratios), 2), ctrl)

def flag_projs(Fm, steps):
    Ps = []
    for k in steps:
        Q, _ = np.linalg.qr(Fm[:, :k]); Ps.append(Q @ Q.T)
    return Ps

def check5(rng):
    nr = np.random.default_rng(1550)
    bad = 0; worst = 0.0
    for _ in range(400):
        n = rng.randint(3, 7); k = rng.randint(1, n - 1)
        L = np.triu(nr.standard_normal((n, n))) + 3 * np.eye(n)
        kap = np.linalg.cond(L)
        eps = 10.0 ** -rng.randint(4, 9)
        E = nr.standard_normal((n, n)); E /= np.linalg.norm(E, 2)
        L2 = L + eps * E * np.linalg.norm(L, 2)
        steps = list(range(1, n))
        d = max(np.linalg.norm(a - b, 2) for a, b in zip(flag_projs(L, steps), flag_projs(L2, steps)))
        worst = max(worst, d / (kap ** 2 * eps))
        if d > 4 * kap ** 2 * eps: bad += 1
        # deleting the off-diagonal block of a block triangular frame with small block delta
        delta = 10.0 ** -rng.randint(3, 8)
        B = np.eye(n); B[:k, k:] = delta * nr.standard_normal((k, n - k))
        Bd = np.eye(n)
        dd = max(np.linalg.norm(a - b, 2) for a, b in zip(flag_projs(B @ L, steps), flag_projs(Bd @ L, steps)))
        if dd > 4 * np.linalg.cond(B @ L) ** 2 * delta * math.sqrt(k * (n - k)) * 3: bad += 1
    # control: ill-conditioned frame amplifies a tiny change
    # (two nearly parallel vectors span the second step; a 1e-9 change tilts that span by 1e-2)
    L = np.array([[1.0, 1.0, 0.0], [0.0, 1e-7, 0.0], [0.0, 0.0, 1.0]])
    L2 = L.copy(); L2[2, 1] += 1e-9
    amp = np.linalg.norm(flag_projs(L, [2])[0] - flag_projs(L2, [2])[0], 2) / 1e-9
    return bad == 0 and amp > 1e3, (bad, round(worst, 3), round(amp, 1))

def check6():
    bad = 0; info = []
    for ks in (5.0, 10.0, 20.0):
        L0 = -ks  # log u at the center, |u| = exp(-k^s)
        logs = []
        for N in (4, 8, 16):
            # jets of 1/u in L: e^{-L0} e^{-(L-L0)}; multiplication operator on jets of order < N
            c = [math.exp(-L0) * (-1) ** m / math.factorial(m) for m in range(N)]
            Mx = np.zeros((N, N))
            for a in range(N):
                for b in range(N - a): Mx[a + b, a] = c[b]
            nrm = np.linalg.norm(Mx, 2)
            logs.append(math.log(nrm) - ks)
            if nrm > math.e * math.exp(ks) * (1 + 1e-9): bad += 1
            # control: ordinary coordinate u, jets of 1/u at u0: coefficients (-1)^m u0^{-m-1}
            u0 = math.exp(-ks)
            cu = [(-1) ** m * u0 ** (-m - 1) for m in range(N)]
            # log norm of the top coefficient alone
            lgu = math.log(abs(cu[-1]))
            if not lgu > (N - 0.5) * ks: bad += 1
        info.append((ks, [round(x, 3) for x in logs]))
    return bad == 0, info

def check7(rng):
    bad = 0; n = 0; worst = -9
    for _ in range(3000):
        d = rng.choice([2, 3])
        ip = [rng.randint(-40, 40) for _ in range(d + 1)]
        if ip[-1] == 0 or ip[0] == 0: continue
        g = 0
        for c in ip: g = math.gcd(g, c)
        if g != 1: continue
        rts = np.roots(ip[::-1])
        if d == 3 and any(abs(r.imag) < 1e-12 and abs(np.polyval(ip[::-1], round(r.real))) == 0 for r in rts): continue
        # crude irreducibility: no rational root found by the rational root test
        def rr():
            for s in range(1, abs(ip[0]) + 1):
                if ip[0] % s: continue
                for t in range(1, abs(ip[-1]) + 1):
                    if ip[-1] % t: continue
                    for sg in (1, -1):
                        x = Fr(sg * s, t)
                        if sum(Fr(c) * x ** e for e, c in enumerate(ip)) == 0: return True
            return False
        if rr(): continue
        n += 1
        M = abs(ip[-1]) * np.prod([max(1, abs(r)) for r in rts])
        h = math.log(M) / d
        mean_abs = np.mean([abs(math.log(abs(r))) for r in rts])
        worst = max(worst, mean_abs - 2 * h)
        if mean_abs > 2 * h + 1e-9: bad += 1
    # conditioning: x = a sqrt2 + b cbrt3 + c, F = Q(sqrt2): 6 embeddings, fibres of size 3
    w = np.exp(2j * np.pi / 3)
    cond_bad = 0
    for _ in range(2000):
        a, b, c = rng.randint(-5, 5), rng.randint(-5, 5), rng.randint(-5, 5)
        T = rng.uniform(0.1, 2.0)
        emb = [(s, k) for s in (1, -1) for k in range(3)]
        vals = {e: abs(math.log(abs(a * e[0] * math.sqrt(2) + b * w ** e[1] * 3 ** (1 / 3) + c) + 1e-300)) for e in emb}
        p_all = sum(1 for e in emb if vals[e] > T) / 6
        for s in (1, -1):
            p_cond = sum(1 for k in range(3) if vals[(s, k)] > T) / 3
            if p_cond > 2 * p_all + 1e-12: cond_bad += 1
    return bad == 0 and cond_bad == 0 and n > 1000, (n, bad, round(worst, 3), cond_bad)

if __name__ == "__main__":
    rng = random.Random(155)
    results = []
    for name, f in [("1 finite Taylor formula and code precision", lambda: check1(rng)),
                    ("2 recovery above R by division by A", lambda: check2(rng)),
                    ("3 ordinary ranks, X and t jets meet in constants (graph control)", lambda: check3(rng)),
                    ("4 simultaneous-frame criterion (degenerating S_0 control)", lambda: check4(rng)),
                    ("5 projection stability under frame changes (ill-conditioned control)", lambda: check5(rng)),
                    ("6 division by A in log coordinates (ordinary-coordinate control)", check6),
                    ("7 expected |log| <= 2h and conditioning on a ground field", lambda: check7(rng))]:
        ok, info = f()
        results.append(ok)
        print(("PASS " if ok else "FAIL ") + name + "  " + str(info))
    print("ALL PASS" if all(results) else "SOME FAIL")
