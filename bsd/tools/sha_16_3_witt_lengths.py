"""Round 172: Sha §16.3 (imported by BSD as [34, Section 16.3], 5 times): valuation lengths of station and digit
quotients, node lengths ikm, and the digit bound, in a discrete model of the Witt ring.

Model: A = Z_p[[T]] with Theta_u = T^u (u a positive integer valuation), a station factor x = p - T^g, a digit factor p
(g = infinity).  A finitely generated torsion quotient is truncated by (p^d, T^H) with d, H large enough not to matter,
and its valuation length (Def 16.14) is log_p of its order, since A/(p, T^u) has length u.  Orders are computed exactly
as indices of integer lattices in Z^H (Hermite normal form).
Checks:
 1. A/(x, T^H) has length H (one station factor), and A/(p^i, T^H) has length iH.
 2. node lengths: A/(x^i, x'^k) has length i k m with m = min(g, g') for two stations, and A/(p^i, x^k) has length i k g.
    Control: for equal shifts (g = g', the same factor) the quotient is not of finite length in this sense.
 3. the digit bound: the station quotient of thickness a on a bar of depth c, A/(x^a, T^c), is killed by p^d for
    d >= a + c/g (the paper's bound); the least such d is computed and reported.
 4. (Theta_m) is contained in (x, x') and A/(x, x') = A/(p, T^m).
"""
import math, random
random.seed(172)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)

def polmul(a, b, H):
    out = [0]*H
    for i, ai in enumerate(a):
        if ai == 0 or i >= H: continue
        for j, bj in enumerate(b):
            if i + j >= H: break
            out[i + j] += ai*bj
    return out
def polpow(a, e, H):
    out = [1] + [0]*(H - 1)
    for _ in range(e): out = polmul(out, a, H)
    return out
def hnf_index(gens, H):
    """index of the Z-span of gens (vectors in Z^H) in Z^H, assuming full rank; triangularize by column gcds"""
    rows = [list(g) for g in gens if any(g)]
    idx = 1
    for col in range(H):
        piv = [r for r in rows if r[col] != 0]
        rest = [r for r in rows if r[col] == 0]
        if not piv: return None
        while len(piv) > 1:
            piv.sort(key=lambda r: abs(r[col]))
            a = piv[0]
            newp = [a]
            for r in piv[1:]:
                q = r[col]//a[col]
                r2 = [ri - q*ai for ri, ai in zip(r, a)]
                if r2[col] != 0: newp.append(r2)
                elif any(r2): rest.append(r2)
            piv = newp
        idx *= abs(piv[0][col]); rows = rest
    return idx
def gens_of(ideal_polys, p, d, H):
    g = []
    for a in range(H):
        e = [0]*H; e[a] = p**d; g.append(e)
    for P in ideal_polys:
        for a in range(H):
            sh = [0]*a + P[:H - a]; g.append(sh)
    return g
def length(ideal_polys, p, d, H):
    idx = hnf_index(gens_of(ideal_polys, p, d, H), H)
    return round(math.log(idx, p)) if idx else None
def station(p, g, H):
    x = [0]*H; x[0] = p
    if g < H: x[g] -= 1
    return x
def const(c, H): return [c] + [0]*(H - 1)

ok1 = True
for _ in range(20):
    p = random.choice([2, 3, 5]); g = random.randint(1, 4); H = random.randint(3, 9)
    x = station(p, g, H)
    ok1 &= length([x], p, H + 2, H) == H
    i = random.randint(1, 3)
    ok1 &= length([const(p**i, H)], p, i + 3, H) == i*H
report("A/(x, T^H) has length H; A/(p^i, T^H) has length iH", ok1)

ok2 = True; rows = []
for _ in range(25):
    p = random.choice([2, 3]); g, g2 = random.sample(range(1, 5), 2); i, k = random.randint(1, 3), random.randint(1, 3)
    m = min(g, g2); H = i*k*m + max(g, g2)*(i + k) + 4; d = i + k + 2
    x, x2 = station(p, g, H), station(p, g2, H)
    L = length([polpow(x, i, H), polpow(x2, k, H)], p, d, H)
    ok2 &= L == i*k*m; rows.append((g, g2, i, k, L))
    Ld = length([const(p**i, H), polpow(x, k, H)], p, d + i, H)
    ok2 &= Ld == i*k*g
# control: equal shifts give the same factor; the quotient A/(x^i, x^k) = A/(x^min) has length growing with H
p, g = 3, 2; x = station(p, g, 30)
Ls = [length([polpow(station(p, g, H), 2, H), polpow(station(p, g, H), 3, H)], p, 8, H) for H in (10, 20)]
report("node lengths A/(x^i, x'^k) = i k min(g, g') and A/(p^i, x^k) = i k g (25 cases, e.g. %s)" % (rows[:3],), ok2)
report("control: equal shifts give a length that grows with the truncation (%s)" % Ls, Ls[0] != Ls[1])

ok3 = True; spare = []; exact_guess = []
for _ in range(40):
    p = random.choice([2, 3, 5]); g = random.randint(1, 4); a = random.randint(1, 4); c = random.randint(1, 12)
    H = c
    x = station(p, g, H)
    xa = polpow(x, a, H)
    def killed(d):
        # p^d in (x^a, T^c) inside Z[T]/T^c: index of (x^a, T^c) + p^d equals index of (x^a, T^c) + p^(d+50)
        return length([xa], p, d, H) == length([xa], p, d + 30, H)
    dmin = next(d for d in range(0, 80) if killed(d))
    ok3 &= dmin <= a + math.ceil(c/g) and dmin <= math.ceil(a + c/g)
    spare.append(a + c/g - dmin)
    exact_guess.append(dmin == a - 1 + math.ceil(c/g))
report("digit bound d >= nt + nh rho/g kills the station quotient (least d below the bound by >= %.2f)" % min(spare), ok3)
print("INFO least d equals a - 1 + ceil(c/g) in %d of %d cases (the naive binomial count; it is sometimes smaller)" % (sum(exact_guess), len(exact_guess)))

ok4 = True
for _ in range(20):
    p = random.choice([2, 3]); g, g2 = random.sample(range(1, 5), 2); m = min(g, g2); H = 12
    x, x2 = station(p, g, H), station(p, g2, H)
    Tm = [0]*H; Tm[m] = 1
    base = length([x, x2], p, 6, H)
    ok4 &= length([x, x2, Tm], p, 6, H) == base == m          # T^m already in (x, x')
    ok4 &= length([const(p, H), Tm], p, 6, H) == m
report("(Theta_m) lies in (x, x') and A/(x, x') has the length m of A/(p, T^m)", ok4)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
