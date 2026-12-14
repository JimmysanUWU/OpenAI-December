"""Round 159: the closure property of the actual space V in the division step of my
B0 line proof (nodes/B0-line-proof.md section 8), tested in Witt length s = 2 over F_p.

V is the space of weight-B forms f(X0, X1, Y0, Y1) (weights 1, p, 1, p) with, in every
marked direction c, Low_xWt(t1) on pull_c f and, for 0 < e < p, Low_xBase(t2_e) on
powX_e(pull_c f), exactly as in the released Count/Statement.lean (pull = Witt-linear change
of coordinates, powX_e = substitute the Witt power x^e for the first vector).
Closure: if L g is in V then Y0 g is in V, where L = X0 - a Y0 and a is the target's base
ratio. The claim reduces to: for every direction, the orders of Y0 g are at least those of
L g. Checks:
1. Witt arithmetic of length 2 over F_p (sum, constant multiple, e-th power) agrees with
   ghost components computed over Z.
2. For random admissible (c, a) and random homogeneous g, every order of Y0 g is >= the
   matching order of L g (both kinds, every e < p). Also pull_c L has both orders 0.
3. Control: a target whose ratio is a marked ratio (beta = 0) makes pull_c L of order >= 1,
   and then Y0 g can have smaller order than L g, so closure fails. Admissibility is used.
"""
import random, itertools

def padd(a, b, p):
    r = dict(a)
    for k, v in b.items(): r[k] = (r.get(k, 0) + v) % p
    return {k: v for k, v in r.items() if v}
def pmul(a, b, p):
    r = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(x + y for x, y in zip(k1, k2)); r[k] = (r.get(k, 0) + v1 * v2) % p
    return {k: v for k, v in r.items() if v}
def ppow(a, n, p):
    r = {(0, 0, 0, 0): 1}
    for _ in range(n): r = pmul(r, a, p)
    return r
def const(c, p): return {(0, 0, 0, 0): c % p} if c % p else {}
def var(i):
    e = [0, 0, 0, 0]; e[i] = 1; return {tuple(e): 1}
def scal(c, a, p): return {k: v * c % p for k, v in a.items() if v * c % p}

def wsum(u, v, p):
    """Witt sum of length-2 vectors with polynomial entries over F_p."""
    carry = {}
    for k in range(1, p):
        coef = (__import__('math').comb(p, k) // p) % p
        carry = padd(carry, scal(coef, pmul(ppow(u[0], k, p), ppow(v[0], p - k, p), p), p), p)
    return (padd(u[0], v[0], p), padd(padd(u[1], v[1], p), scal(-1, carry, p), p))
def wcmul(c, u, p):
    """constant Witt vector c = (c0, c1) in W_2(F_p) times u."""
    return (scal(c[0], u[0], p), padd(scal(pow(c[0], p, p), u[1], p), scal(c[1], ppow(u[0], p, p), p), p))
def wpow(u, e, p):
    return (ppow(u[0], e, p), scal(e, pmul(ppow(u[0], p * (e - 1), p), u[1], p), p))

def subst(f, X, Y, p):
    """f(X0,X1,Y0,Y1) with X = (X0', X1'), Y = (Y0', Y1') polynomials."""
    out = {}; cache = {}
    def pw(q, n, key):
        if (key, n) not in cache: cache[(key, n)] = ppow(q, n, p)
        return cache[(key, n)]
    for k, v in f.items():
        t = const(v, p)
        for idx, q in enumerate((X[0], X[1], Y[0], Y[1])):
            if k[idx]: t = pmul(t, pw(q, k[idx], idx), p)
        out = padd(out, t, p)
    return out

def pull(f, c, p):
    x = (var(0), var(1)); y = (var(2), var(3))
    X = wsum(wcmul(c[0][0], x, p), wcmul(c[0][1], y, p), p)
    Y = wsum(wcmul(c[1][0], x, p), wcmul(c[1][1], y, p), p)
    return subst(f, X, Y, p)
def powX(f, e, p):
    return subst(f, wpow((var(0), var(1)), e, p), (var(2), var(3)), p)
def ord_xwt(f, p): return min((k[0] + p * k[1] for k in f), default=float('inf'))
def ord_xbase(f, p): return min((k[0] for k in f), default=float('inf'))

def check1(rng):
    # ghost check over Z: lift to integers, compare ghost components mod p^2
    bad = 0
    for p in (2, 3, 5):
        for _ in range(200):
            u = (rng.randrange(p * p), rng.randrange(p * p)); v = (rng.randrange(p * p), rng.randrange(p * p))
            c = (rng.randrange(p), rng.randrange(p)); e = rng.randrange(1, p + 2)
            gh = lambda w: (w[0], w[0] ** p + p * w[1])
            ev = lambda q, pt: sum(cf * pt[0] ** k[0] * pt[1] ** k[1] * pt[2] ** k[2] * pt[3] ** k[3] for k, cf in q.items())
            pt = (u[0], u[1], v[0], v[1])
            x = (var(0), var(1)); y = (var(2), var(3))
            S = wsum(x, y, p); Sg = gh((ev(S[0], pt), ev(S[1], pt)))
            if (Sg[0] - (u[0] + v[0])) % p or (Sg[1] - (gh(u)[1] + gh(v)[1])) % (p * p): bad += 1
            M = wcmul(c, x, p); Mg = gh((ev(M[0], pt), ev(M[1], pt)))
            if (Mg[1] - gh(c)[1] * gh(u)[1]) % (p * p): bad += 1
            Pw = wpow(x, e, p); Pg = gh((ev(Pw[0], pt), ev(Pw[1], pt)))
            if (Pg[1] - gh(u)[1] ** e) % (p * p): bad += 1
    return bad == 0, bad

def rand_form(B, p, rng, terms=8):
    mons = [k for k in itertools.product(range(B + 1), range(B // p + 1), range(B + 1), range(B // p + 1))
            if k[0] + p * k[1] + k[2] + p * k[3] == B]
    f = {}
    for k in rng.sample(mons, min(terms, len(mons))): f[k] = rng.randrange(1, p)
    return f

def rand_dir(p, rng):
    while True:
        c = [[(rng.randrange(p), rng.randrange(p)) for _ in range(2)] for _ in range(2)]
        if (c[0][0][0] * c[1][1][0] - c[0][1][0] * c[1][0][0]) % p: return c

def check2(rng):
    bad = 0; n = 0; nontriv = 0
    for p in (3, 5):
        for B in (4, 6, 7):
            for trial in range(40):
                cs = [rand_dir(p, rng) for _ in range(3)]
                if trial % 2:  # one direction with c01 = 0, so powers of X0 have positive x-order
                    while True:
                        c = rand_dir(p, rng); c[0][1] = (0, rng.randrange(p))
                        if (c[0][0][0] * c[1][1][0]) % p: break
                    cs[0] = c
                while True:
                    a = rng.randrange(p)
                    if all((c[0][1][0] - a * c[1][1][0]) % p for c in cs): break
                    cs[1:] = [rand_dir(p, rng) for _ in range(2)]
                L = padd(var(0), scal(-a, var(2), p), p)
                k = rng.randrange(0, B)
                g = pmul(ppow(var(0), k, p), rand_form(B - 1 - k, p, rng), p) if k < B - 1 else ppow(var(0), B - 1, p)
                if not g: continue
                Lg, Yg = pmul(L, g, p), pmul(var(2), g, p)
                for c in cs:
                    pL = pull(L, c, p)
                    if ord_xwt(pL, p) != 0: bad += 1
                    a1, b1 = pull(Lg, c, p), pull(Yg, c, p)
                    n += 1
                    if ord_xwt(a1, p) > 0: nontriv += 1
                    if ord_xwt(a1, p) != ord_xwt(pull(g, c, p), p): bad += 1   # order is additive, pull L has order 0
                    if ord_xwt(b1, p) < ord_xwt(a1, p): bad += 1
                    for e in range(1, p):
                        if ord_xbase(powX(pL, e, p), p) != 0: bad += 1
                        if ord_xbase(powX(b1, e, p), p) < ord_xbase(powX(a1, e, p), p): bad += 1
    return bad == 0 and nontriv > 0, (bad, n, 'with positive order', nontriv)

def check3(rng):
    fails = 0; n = 0
    for p in (3, 5):
        for B in (4, 6):
            for _ in range(30):
                c = rand_dir(p, rng)
                if c[1][1][0] % p == 0: continue
                a = c[0][1][0] * pow(c[1][1][0], -1, p) % p   # beta = 0: a marked ratio
                L = padd(var(0), scal(-a, var(2), p), p)
                g = rand_form(B - 1, p, rng)
                if not g: continue
                Lg, Yg = pmul(L, g, p), pmul(var(2), g, p)
                a1, b1 = pull(Lg, c, p), pull(Yg, c, p)
                n += 1
                if ord_xwt(b1, p) < ord_xwt(a1, p): fails += 1
    return fails > 0, (fails, n)

if __name__ == "__main__":
    rng = random.Random(159)
    res = []
    for name, f in [("1 length-2 Witt sum, constant multiple and power agree with ghosts", check1),
                    ("2 admissible targets: orders of Y0 g >= orders of L g, pull L of order 0", check2),
                    ("3 control: marked ratio (beta = 0) breaks closure", check3)]:
        ok, info = f(rng); res.append(ok)
        print(("PASS " if ok else "FAIL ") + name + "  " + str(info), flush=True)
    print("ALL PASS" if all(res) else "SOME FAIL")
