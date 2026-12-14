"""Round 156: checks for abc sections 2-3 (finite obstruction interface and
simultaneous vanishing in Witt coordinates), main.tex L703-1434.

1. Witt polynomials over Z (p = 2, 3; s <= 3) from the ghost recursion: integrality,
   slot j of a sum homogeneous of weight p^j, slot j of a product bihomogeneous of
   weight p^j in each factor, the length-two addition formula.
2. Mod p: the pure-slot rule V^i[a] V^j[b] = V^(i+j)[a^(p^j) b^(p^i)], pX = V(X^p),
   (base zero ideal)^s = 0, and the energy bound j p^j for every monomial of slot j of a
   sum or product. Control: over Z (before reduction) the product slots exceed the
   energy bound, so the lemma needs characteristic p.
3. Translation of a power (wit:stability), s = 2, p = 3, 5: for p not dividing e, every
   coefficient of weight r in Delta of F(G^e + Delta) has G_0-order >= b - (e+s-1) r.
   Control: for p dividing e the bound fails, which is why the proof treats p | e
   separately.
4. Zero estimate pieces: D = d_x - x^(p-1) d_Y satisfies D^p = d_Y mod p; brute-force count of bases of points of index >= delta P
   (s = 2, p = 5, 7) is within floor(A_1/delta_1) from the recursion.
5. Counting conditions: the simplex fourth-moment formula (exact Dirichlet moments),
   E Z = nu, the bound 2/h_m, the cell constants (L'/L)^(2m) <= 2 and the grid bound
   <= 4/h_m for T_0 >= s^6, and a lattice Monte Carlo at s = 3, T_0 = 729, p = 2.
6. Ledger: Hoelder bound for the excluded positions, dim V >= 0.003 eps^2 M_+ D_0^2,
   the fraction (u + 4u^2 + 2u^3)/0.003 < 1/100 at s = 2^ceil(10^6/eps), and the final
   exponents for p not dividing e and for p dividing e.
"""
import math, random, itertools
from fractions import Fraction as Fr

# ---------------- sparse polynomials: dict exponent-tuple -> int ----------------
def padd(a, b, mod=None):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + v
    return clean(r, mod)

def clean(r, mod=None):
    if mod: r = {k: v % mod for k, v in r.items()}
    return {k: v for k, v in r.items() if v != 0}

def pscale(a, c, mod=None):
    return clean({k: v * c for k, v in a.items()}, mod)

def pmul(a, b, mod=None, trunc=None):
    r = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(x + y for x, y in zip(k1, k2))
            if trunc and not trunc(k): continue
            r[k] = r.get(k, 0) + v1 * v2
    return clean(r, mod)

def ppow(a, n, nv, mod=None, trunc=None):
    r = {tuple([0] * nv): 1}
    base = a
    while n:
        if n & 1: r = pmul(r, base, mod, trunc)
        n >>= 1
        if n: base = pmul(base, base, mod, trunc)
    return r

def var(i, nv):
    e = [0] * nv; e[i] = 1
    return {tuple(e): 1}

def const(c, nv):
    return {tuple([0] * nv): c} if c else {}

def witt_polys(p, s):
    """Addition and multiplication polynomials over Z in X_0..X_{s-1}, Y_0..Y_{s-1}."""
    nv = 2 * s
    X = [var(i, nv) for i in range(s)]
    Y = [var(s + i, nv) for i in range(s)]
    def ghost(V, j):
        g = {}
        for i in range(j + 1):
            g = padd(g, pscale(ppow(V[i], p ** (j - i), nv), p ** i))
        return g
    out = {}
    for op in ("add", "mul"):
        F = []
        for j in range(s):
            C = padd(ghost(X, j), ghost(Y, j)) if op == "add" else pmul(ghost(X, j), ghost(Y, j))
            for i in range(j):
                C = padd(C, pscale(ppow(F[i], p ** (j - i), nv), -p ** i))
            assert all(v % p ** j == 0 for v in C.values()), "non-integral"
            F.append({k: v // p ** j for k, v in C.items()})
        out[op] = F
    return out

def weights(k, p, s):
    wx = sum(k[i] * p ** i for i in range(s)); wy = sum(k[s + i] * p ** i for i in range(s))
    return wx, wy

def energy(k, p, s):
    return sum(k[i] * i * p ** i for i in range(s)) + sum(k[s + i] * i * p ** i for i in range(s))

def check1():
    bad = 0; info = []
    for p, s in [(2, 2), (2, 3), (3, 2), (3, 3), (5, 2)]:
        W = witt_polys(p, s)
        for j in range(s):
            for k in W["add"][j]:
                wx, wy = weights(k, p, s)
                if wx + wy != p ** j: bad += 1
            for k in W["mul"][j]:
                wx, wy = weights(k, p, s)
                if wx != p ** j or wy != p ** j: bad += 1
        # length-two formula for slot 1 of the sum
        nv = 2 * s
        want = padd(var(1, nv), var(s + 1, nv))
        for a in range(1, p):
            e = [0] * nv; e[0] = p - a; e[s] = a
            want = padd(want, {tuple(e): -math.comb(p, a) // p})
        if clean(padd(W["add"][1], pscale(want, -1))): bad += 1
        info.append((p, s, sum(len(f) for f in W["mul"])))
    return bad == 0, (bad, info)

def witt_apply(Wop, A, B, s, nvv, mod):
    """Witt operation on vectors A, B whose slots are polys in nvv variables (mod p)."""
    out = []
    for j in range(s):
        r = {}
        for k, c in Wop[j].items():
            term = const(c % mod, nvv)
            if not term: continue
            for i in range(s):
                if k[i]: term = pmul(term, ppow(A[i], k[i], nvv, mod), mod)
                if k[s + i]: term = pmul(term, ppow(B[i], k[s + i], nvv, mod), mod)
            r = padd(r, term, mod)
        out.append(r)
    return out

def check2():
    bad = 0; ctrl = 0; info = []
    for p, s in [(2, 2), (2, 3), (3, 2), (3, 3)]:
        W = witt_polys(p, s)
        # energy mod p
        for op in ("add", "mul"):
            for j in range(s):
                over = [k for k, v in W[op][j].items() if v % p and energy(k, p, s) > j * p ** j]
                if over: bad += 1
                overZ = [k for k in W[op][j] if energy(k, p, s) > j * p ** j]
                if op == "mul" and overZ: ctrl += 1
        # pure slot rule: V^i[a] V^j[b] with a, b variables
        nvv = 2
        a, b = var(0, nvv), var(1, nvv)
        for i in range(s):
            for jj in range(s):
                A = [const(0, nvv)] * s; A = list(A); A[i] = a
                B = [const(0, nvv)] * s; B = list(B); B[jj] = b
                prod = witt_apply(W["mul"], A, B, s, nvv, p)
                want = [{} for _ in range(s)]
                if i + jj < s: want[i + jj] = {(p ** jj, p ** i): 1}
                if any(clean(padd(prod[h], pscale(want[h], -1, p), p), p) for h in range(s)): bad += 1
        # pX = V(X^p) mod p: add X to itself p times
        nvv = s
        Xv = [var(i, nvv) for i in range(s)]
        acc = Xv
        for _ in range(p - 1): acc = witt_apply(W["add"], acc, Xv, s, nvv, p)
        want = [{}] + [ppow(Xv[i], p, nvv, p) for i in range(s - 1)]
        if any(clean(padd(acc[h], pscale(want[h], -1, p), p), p) for h in range(s)): bad += 1
        # base-zero ideal: product of s vectors with zero base vanishes
        nvv = s * (s - 1)
        vecs = []
        c = 0
        for t in range(s):
            v = [const(0, nvv)]
            for i in range(1, s): v.append(var(c, nvv)); c += 1
            vecs.append(v)
        pr = vecs[0]
        for t in range(1, s): pr = witt_apply(W["mul"], pr, vecs[t], s, nvv, p)
        if any(pr[h] for h in range(s)): bad += 1
        info.append((p, s))
    return bad == 0 and ctrl > 0, (bad, ctrl, info)

def g0_order(poly):
    return min(k[0] for k in poly) if poly else math.inf

def check3():
    bad = 0; tight = 0; cases = 0; ctrl = 0; s = 2
    rng = random.Random(1563)
    for p in (3, 5):
        W = witt_polys(p, s)
        nvv = 4  # G0, G1, D0, D1
        G = [var(0, nvv), var(1, nvv)]
        D = [var(2, nvv), var(3, nvv)]
        for e in list(range(1, 5)) + [p, 2 * p]:
            ctrl_case = (e % p == 0)
            Ge = [const(1, nvv), const(0, nvv)]
            for _ in range(e): Ge = witt_apply(W["mul"], Ge, G, s, nvv, p)
            X = witt_apply(W["add"], Ge, D, s, nvv, p)
            for _ in range(12):
                # F(X) = random polynomial in the two slots X_0, X_1
                F = {}
                for _ in range(rng.randint(1, 4)):
                    F[(rng.randint(0, 2 * p), rng.randint(0, 2))] = rng.randint(1, p - 1)
                def evalF(slots):
                    r = {}
                    for (a0, a1), c in F.items():
                        t = pmul(ppow(slots[0], a0, nvv, p), ppow(slots[1], a1, nvv, p), p)
                        r = padd(r, pscale(t, c, p), p)
                    return r
                F0 = evalF(Ge)
                if not F0: continue
                b = g0_order(F0)
                FD = evalF(X)
                # group by Delta monomial (exponents of D0, D1), weight r = d0 + p d1
                groups = {}
                for k, v in FD.items():
                    groups.setdefault((k[2], k[3]), {})[k] = v
                for (d0, d1), co in groups.items():
                    r = d0 + p * d1
                    o = g0_order(co)
                    if ctrl_case:
                        if o < b - (e + s - 1) * r: ctrl += 1
                        continue
                    cases += 1
                    if o < b - (e + s - 1) * r: bad += 1
                    if r > 0 and o == b - (e + s - 1) * r: tight += 1
    return bad == 0 and cases > 300 and ctrl > 0, (cases, bad, tight, ctrl)

def index_at(F, z, p, s, W, maxw):
    """index of F (dict over slot exponents of one Witt vector, length 2) at z in F_p^2."""
    nvv = 2  # D0, D1
    zt = [const(z[0] % p, nvv), const(z[1] % p, nvv)]
    trunc = lambda k: k[0] + p * k[1] <= maxw
    X = witt_apply(W["add"], zt, [var(0, nvv), var(1, nvv)], s, nvv, p)
    r = {}
    for (a0, a1), c in F.items():
        t = pmul(ppow(X[0], a0, nvv, p, trunc), ppow(X[1], a1, nvv, p, trunc), p, trunc)
        r = padd(r, pscale(t, c, p), p)
    return min((k[0] + p * k[1] for k in r), default=math.inf)

def check4():
    bad = 0; info = []
    # D^p = d_Y on F_p[x, Y]
    for p in (3, 5, 7):
        rng = random.Random(p)
        for _ in range(20):
            f = {}
            for _ in range(5): f[(rng.randint(0, 3 * p), rng.randint(0, 4))] = rng.randint(1, p - 1)
            def Dop(g):
                r = {}
                for (a, b), c in g.items():
                    if a: r[(a - 1, b)] = (r.get((a - 1, b), 0) + a * c) % p
                    if b: r[(a + p - 1, b - 1)] = (r.get((a + p - 1, b - 1), 0) - b * c) % p
                return clean(r, p)
            g = f
            for _ in range(p): g = Dop(g)
            dY = clean({(a, b - 1): (b * c) % p for (a, b), c in f.items() if b}, p)
            if clean(padd(g, pscale(dY, -1, p), p), p): bad += 1
    # brute-force bases of high-index points, s = 2
    s = 2
    for p in (5, 7):
        W = witt_polys(p, s)
        rng = random.Random(10 * p)
        for A, dl in [(1.0, 0.4), (2.0, 0.4), (2.0, 0.6)]:
            # recursion: A_1 = ceil(4/delta)(1+floor A) A, delta_1 = 1; bound floor(A_1/delta_1)
            A1 = math.ceil(4 / dl) * (1 + math.floor(A)) * A
            bound = math.floor(A1)
            P = p
            worst = 0
            fams = []
            for _ in range(15):
                F = {}
                # structured: powers of (X0 - c) and X1 and random monomials, weighted degree <= A P
                cs = rng.sample(range(p), rng.randint(1, 3))
                m = max(1, int(A * P // max(1, len(cs))))
                prod = {(0, 0): 1}
                for c in cs:
                    lin = clean({(1, 0): 1, (0, 0): -c}, p)
                    prod = pmul(prod, ppow(lin, m, 2, p), p)
                fams.append(prod)
                if A * P >= p:
                    fams.append({(0, int(A * P) // p): 1})
                rnd = {}
                for _ in range(3):
                    a1 = rng.randint(0, int(A))
                    a0 = rng.randint(0, max(0, int(A * P) - a1 * p))
                    rnd[(a0, a1)] = rng.randint(1, p - 1)
                fams.append(rnd)
            for F in fams:
                deg = max(a0 + p * a1 for (a0, a1) in F)
                if deg > A * P: continue
                need = math.ceil(dl * P)
                bases = set()
                for z0 in range(p):
                    for z1 in range(p):
                        if index_at(F, (z0, z1), p, s, W, need) >= need: bases.add(z0)
                worst = max(worst, len(bases))
                if len(bases) > bound: bad += 1
            info.append((p, A, dl, worst, bound))
    return bad == 0, (bad, info)

def rank_mod(M, p):
    M = [r[:] for r in M]; rk = 0; n = len(M[0])
    for c in range(n):
        piv = next((r for r in range(rk, len(M)) if M[r][c] % p), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], -1, p)
        for r in range(len(M)):
            if r != rk and M[r][c] % p:
                f = M[r][c] * inv % p
                M[r] = [(x - f * y) % p for x, y in zip(M[r], M[rk])]
        rk += 1
    return rk

def check5():
    bad = 0; info = []
    eps = Fr(1, 200)
    nu = Fr(1, 2) - eps / 10
    for m in (1, 2, 3, 5, 8, 13, 21, 30):
        hm = sum(Fr(1, j) for j in range(1, m + 1))
        dp = 2 * m + 1
        L = dp * nu / hm
        a = [Fr(1, j) for j in range(1, m + 1)] + [Fr(0)] * (m + 1)
        bb = [x - hm / dp for x in a]
        # E Z = L h_m / d'
        if L * hm / dp != nu: bad += 1
        # fourth moment exactly from Dirichlet moments E u^alpha = (d'-1)! prod alpha_i! / (d'-1+|alpha|)!
        # E (sum b_i u_i)^4 = sum over multisets
        S = Fr(0)
        for combo in itertools.combinations_with_replacement(range(dp), 4):
            cnt = {}
            for i in combo: cnt[i] = cnt.get(i, 0) + 1
            mult = math.factorial(4)
            for v in cnt.values(): mult //= math.factorial(v)
            mom = Fr(math.factorial(dp - 1) * math.prod(math.factorial(v) for v in cnt.values()), math.factorial(dp - 1 + 4))
            S += mult * mom * math.prod(bb[i] ** v for i, v in cnt.items())
        formula = (3 * sum(x * x for x in bb) ** 2 + 6 * sum(x ** 4 for x in bb)) / (dp * (dp + 1) * (dp + 2) * (dp + 3))
        if S != formula: bad += 1
        if sum(x * x for x in bb) > 2: bad += 1
        fr = float(L ** 4 * formula) ** 0.25
        if fr > 2 / float(hm): bad += 1
        info.append((m, round(fr * float(hm), 3)))
    # cell constants for T_0 = s^6
    for s in list(range(2, 60)) + [100, 1000, 10 ** 4]:
        m = s - 1; T0 = s ** 6
        hm = sum(1 / j for j in range(1, m + 1))
        nuf = 0.5 - 0.0005
        L = (2 * m + 1) * nuf / hm; Lp = L + m * (m + 1) / T0
        if 2 * m * math.log(Lp / L) > 3 / s ** 3: bad += 1
        if (Lp / L) ** (2 * m) > 2: bad += 1
        if 2 ** 0.25 * (2 / hm + m * (m + 2) / T0) > 4 / hm: bad += 1
    # lattice Monte Carlo: s = 3 (m = 2), p = 2, T_0 = 729, D_0 = T_0 P
    rng = random.Random(156)
    p, s, T0 = 2, 3, 729
    m = s - 1; P = p ** (s - 1); D0 = T0 * P
    hm = 1.5; nuf = float(nu); L = (2 * m + 1) * nuf / hm
    cap = L * D0
    steps = [j * p ** j for j in range(1, m + 1)]
    maxI = [int(cap // st) for st in steps]
    acc = []; tries = 0
    while len(acc) < 60000 and tries < 3_000_000:
        tries += 1
        IX = [rng.randint(0, mi) for mi in maxI]; IY = [rng.randint(0, mi) for mi in maxI]
        en = sum(st * i for st, i in zip(steps, IX)) + sum(st * i for st, i in zip(steps, IY))
        if en > cap: continue
        ZX = sum(p ** j * IX[j - 1] for j in range(1, m + 1)) / D0
        acc.append(ZX)
    m4 = (sum((z - nuf) ** 4 for z in acc) / len(acc)) ** 0.25
    # continuous value for comparison
    a = [1 / j for j in range(1, m + 1)] + [0.0] * (m + 1)
    dp = 2 * m + 1; bb = [x - hm / dp for x in a]
    cont = (L ** 4 * (3 * sum(x * x for x in bb) ** 2 + 6 * sum(x ** 4 for x in bb)) / (dp * (dp + 1) * (dp + 2) * (dp + 3))) ** 0.25
    if m4 > 4 / hm: bad += 1
    if abs(m4 - cont) > 0.02: bad += 1
    info.append(("lattice s=3", round(m4, 4), "continuous", round(cont, 4)))
    return bad == 0, (bad, info)

def check6():
    bad = 0
    rng = random.Random(1566)
    # Hoelder ledger: for random nonnegative x, y with ||x||_4, ||y||_4 <= Delta
    for _ in range(2000):
        n = 50
        Dl = rng.uniform(1e-4, 0.05); eps = rng.uniform(1e-3, 0.01)
        xs = [abs(rng.gauss(0, 1)) for _ in range(n)]; ys = [abs(rng.gauss(0, 1)) for _ in range(n)]
        nx = (sum(v ** 4 for v in xs) / n) ** 0.25; ny = (sum(v ** 4 for v in ys) / n) ** 0.25
        xs = [v * Dl / nx for v in xs]; ys = [v * Dl / ny for v in ys]
        lhs = sum(x * (eps + x + y) + 2 * x * x / eps * (eps + y) for x, y in zip(xs, ys)) / n
        rhs = eps * Dl + 4 * Dl ** 2 + 2 * Dl ** 3 / eps
        if lhs > rhs * (1 + 1e-9): bad += 1
    # dim V: half the positive parts, base powers through 0.08 eps D0 each, total degree fits
    for eps in (0.001, 0.005, 0.0099):
        nu = 0.5 - eps / 10
        if not (2 * (nu + eps / 100) + 0.16 * eps <= 1): bad += 1
        if not (0.5 * 0.08 ** 2 >= 0.003): bad += 1
        # Markov from fourth moment once Delta <= 1e-5 eps: share outside eps/100 window, both variables
        if 2 * (1e-5 * eps / (eps / 100)) ** 4 > 0.5: bad += 1
        # fraction at s = 2^ceil(1e6/eps), using h_m >= log s
        logs = math.ceil(1e6 / eps) * math.log(2)
        u = 4 / logs / eps
        if u > 1e-5: bad += 1
        if (u + 4 * u * u + 2 * u ** 3) / 0.003 >= 0.01: bad += 1
    # final exponents
    for eps in (0.001, 0.005, 0.0099):
        for s in (2, 3, 10, 100, 10 ** 4):
            tau = rho = eps / (400 * s)
            if 0.5 - eps / 4 - tau < 0.5 - eps: bad += 1
            for e in range(1, 200):
                if (e + s - 1) * (tau + rho) > eps * e + 1e-15: bad += 1
            # p | e case: p > 2s/eps and e >= p
            p = math.floor(2 * s / eps) + 1
            for e in (p, 2 * p, 7 * p):
                if e * (eps - rho) < s - 1: bad += 1
                order = e * (0.5 - eps - rho) - (s - 1)
                if order < (e - 1) / 2 - 2 * eps * e - 1e-9: bad += 1
    return bad == 0, bad

if __name__ == "__main__":
    results = []
    for name, f in [("1 Witt polynomials: integrality, homogeneity, length-two formula", check1),
                    ("2 pure slots, pX = V(X^p), nilpotent base-zero ideal, energy mod p (over-Z control)", check2),
                    ("3 translation of a power, loss (e+s-1)r", check3),
                    ("4 D^p = d_Y, high-index bases within the recursion bound", check4),
                    ("5 counting conditions: fourth moments, cells, lattice Monte Carlo", check5),
                    ("6 ledger, dimension bound, fraction, final exponents", check6)]:
        ok, info = f()
        results.append(ok)
        print(("PASS " if ok else "FAIL ") + name + "  " + str(info))
    print("ALL PASS" if all(results) else "SOME FAIL")
