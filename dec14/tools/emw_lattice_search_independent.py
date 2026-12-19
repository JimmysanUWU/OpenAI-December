#!/usr/bin/env python3
"""Independent reimplementation of the EMW paper's finite search (Section 16,
"The finite search for steps one and two"), written from the text of
Lemma V:two, Definition def:search, eqs (V:bound),(V:eq),(V:multilinear),
Lemma V:parity and the Stern-Brocot cone search, WITHOUT reading the
supplement's C++ code.

Purpose: test completeness of the reduction (pairs -> two lattices -> short
vector + binary form) at a height H where the true list is known from direct
enumeration of powerful numbers (tools/emw_pairs_independent.c, to 1e17).

Short side: all lattice points with q <= floor(L^(1/5)) found by a plain
ellipse scan (not the paper's cones), so only the long side uses Stern-Brocot.
Optional --brute-long R: also scan the long side by ellipse when stop <= R,
as a check of the cone search itself.

Usage: python3 emw_lattice_search_independent.py D LOG2H [--brute-long R]
Prints the sorted list of n found (pairs n, n+d with n b^3 <= H).
"""
import sys, os
CONTROL = os.environ.get('EMW_CONTROL', '')  # negative controls: 'conj' uses J^2 for J-bar^2; 'nosign' drops the sign test
from math import gcd, isqrt


def mul(u, v, B):
    return (u[0] * v[0] - B * u[1] * v[1], u[0] * v[1] + u[1] * v[0])


def conj(u):
    return (u[0], -u[1])


def hnf(gens):
    """Z-basis (2 vectors) of the lattice spanned by integer vectors gens."""
    # column-style: reduce on second coordinate first
    gens = [g for g in gens if g != (0, 0)]
    # find basis via repeated gcd on y-coordinate
    vecs = list(gens)
    # gcd of y coords with combination
    y0 = None
    basis_y = None
    for g in vecs:
        if basis_y is None:
            if g[1] != 0:
                basis_y = g
            continue
    # Use integer row reduction (Euclid) on all vectors
    rows = [list(g) for g in vecs]
    # make one row carry gcd of second coordinates
    piv = None
    while True:
        nz = [r for r in rows if r[1] != 0]
        if len(nz) <= 1:
            break
        nz.sort(key=lambda r: abs(r[1]))
        p = nz[0]
        for r in nz[1:]:
            k = r[1] // p[1]
            r[0] -= k * p[0]
            r[1] -= k * p[1]
    nz = [r for r in rows if r[1] != 0]
    piv = nz[0] if nz else None
    xs = [r[0] for r in rows if r[1] == 0]
    gx = 0
    for v in xs:
        gx = gcd(gx, v)
    assert piv is not None and gx != 0
    if piv[1] < 0:
        piv = [-piv[0], -piv[1]]
    piv[0] %= gx
    return ((gx, 0), (piv[0], piv[1]))


def lat_mul(L1, L2, B):
    return hnf([mul(u, v, B) for u in L1 for v in L2])


def index(L):
    return abs(L[0][0] * L[1][1] - L[0][1] * L[1][0])


def re_uvbar(u, v, B):
    return u[0] * v[0] + B * u[1] * v[1]


def reduce_basis(L, B, e):
    u, v = L
    q = lambda w: (w[0] * w[0] + B * w[1] * w[1])
    while True:
        if q(u) > q(v):
            u, v = v, u
        ip = re_uvbar(u, v, B)
        if ip > 0:
            v = (-v[0], -v[1])
            ip = -ip
        if 2 * (-ip) > q(u):
            # nearest integer k to -ip/q(u)
            k = (2 * (-ip) + q(u)) // (2 * q(u))
            v = (v[0] + k * u[0], v[1] + k * u[1])
            continue
        return u, v


def ellipse_points(L, B, e, M):
    """All nonzero lattice vectors with N/e <= M (both signs), primitive only."""
    u, v = reduce_basis(L, B, e)
    Q = lambda w: (w[0] * w[0] + B * w[1] * w[1])
    qu, qv, quv = Q(u), Q(v), re_uvbar(u, v, B)
    det = qu * qv - quv * quv  # = (B e^2)... in unnormalized units
    Me = M * e
    out = []
    # bound on k: k^2 * det/qu <= Me
    kmax = isqrt(Me * qu // det) + 2
    for k in range(-kmax, kmax + 1):
        # solve qu j^2 + 2 quv j k + qv k^2 <= Me
        # j center = -quv k / qu
        disc = quv * quv * k * k - qu * (qv * k * k - Me)
        if disc < 0:
            continue
        r = isqrt(disc)
        jlo = (-quv * k - r) // qu - 1
        jhi = (-quv * k + r) // qu + 1
        for j in range(jlo, jhi + 1):
            if j == 0 and k == 0:
                continue
            w = (j * u[0] + k * v[0], j * u[1] + k * v[1])
            if Q(w) <= Me and gcd(j, k) == 1:
                out.append(w)
    return out


def search(d, H, brute_long=0):
    found = set()
    stats = dict(forms=0, short=0, nodes=0, sols=0, cone_vs_brute_checks=0)
    bmax = 1
    while (bmax + 1) ** 6 <= H:
        bmax += 1
    for b in range(1, bmax + 1):
        # squarefree
        sq = True
        p = 2
        bb = b
        while p * p <= bb:
            if bb % (p * p) == 0:
                sq = False
                break
            p += 1
        if not sq:
            continue
        if d == 2 and b % 2 == 0:
            continue
        if d == 1 and gcd(d, b) != 1:
            continue
        B = d * b
        Lb = H // b ** 3 + d
        Iid = hnf([(d, 0), (0, 1)]) if d == 2 else ((1, 0), (0, 1))
        # enumerate (a,x,c)
        a = 1
        while 3 * a * a <= 4 * d * b:
            for x in range(0, a // 2 + 1):
                if (d * b + x * x) % a:
                    continue
                c = (d * b + x * x) // a
                if c < a:
                    continue
                if gcd(gcd(a, 2 * x), c) != 1:
                    continue
                stats['forms'] += 1
                J = ((a, 0), (x, 1))
                Jb = ((a, 0), (x, -1))
                J3 = lat_mul(lat_mul(J, J, B), J, B)
                S = lat_mul(Iid, lat_mul(J, J, B) if CONTROL == 'conj' else lat_mul(Jb, Jb, B), B)
                eT, eS = index(J3), index(S)
                assert eT == a ** 3 and eS == d * a * a, (eT, eS, a, d)
                div = d * d * a ** 6
                M5 = 1
                while (M5 + 1) ** 5 <= Lb:
                    M5 += 1
                # two cases: t short (exp 2), other s with r=3 ; s short (exp 3), other t with r=2
                for short_is_t in (True, False):
                    Ls, es = (J3, eT) if short_is_t else (S, eS)
                    Ll, el = (S, eS) if short_is_t else (J3, eT)
                    r = 3 if short_is_t else 2
                    for w0 in ellipse_points(Ls, B, es, M5):
                        m = (w0[0] ** 2 + B * w0[1] ** 2) // es
                        if gcd(m, 2 * b) > 1:
                            continue
                        stats['short'] += 1
                        rem = Lb // m ** (5 - r)
                        stop = 1
                        if rem < 1:
                            continue
                        stop = int(round(rem ** (1.0 / r)))
                        while stop ** r > rem:
                            stop -= 1
                        while (stop + 1) ** r <= rem:
                            stop += 1
                        # multilinear real part: fixed w0 with multiplicity (5-r)... no:
                        # t^2 s^3 ; if short is t: fixed t twice, variable s thrice
                        fixed = mul(w0, w0, B) if short_is_t else mul(mul(w0, w0, B), w0, B)

                        def F(args):
                            z = fixed
                            for y in args:
                                z = mul(z, y, B)
                            if z[0] % div:
                                raise ArithmeticError('real part not divisible by d^2 a^6')
                            return z[0] // div

                        sols = cone_search(Ll, B, el, r, stop, F, stats)
                        if brute_long and stop <= brute_long:
                            bs = set()
                            for w in ellipse_points(Ll, B, el, stop):
                                if abs(F([w] * r)) == 1:
                                    bs.add(w if (w[1] > 0 or (w[1] == 0 and w[0] > 0)) else (-w[0], -w[1]))
                            cs = set(w if (w[1] > 0 or (w[1] == 0 and w[0] > 0)) else (-w[0], -w[1]) for w in sols)
                            stats['cone_vs_brute_checks'] += 1
                            if bs != cs:
                                print("CONE MISMATCH", d, b, a, x, c, short_is_t, w0, bs ^ cs)
                        for w in sols:
                            qt = m if short_is_t else (w[0] ** 2 + B * w[1] ** 2) // el
                            qs = (w[0] ** 2 + B * w[1] ** 2) // el if short_is_t else m
                            nd = qt * qt * qs ** 3
                            n = nd - d
                            if nd > Lb:
                                continue
                            if n <= d:
                                continue
                            if d == 1 and n % 4:
                                continue
                            if d == 2 and n % 2 == 0:
                                continue
                            if n % b ** 3:
                                continue
                            # n = b h^2 check
                            h2 = n // b
                            h = isqrt(h2)
                            if h * h != h2:
                                continue
                            if n * b ** 3 > H:
                                continue
                            stats['sols'] += 1
                            found.add(n)
            a += 1
    return sorted(found), stats


def cone_search(L, B, e, r, stop, F, stats):
    """Stern-Brocot search for primitive w in lattice L with q(w)<=stop and
    F([w]*r)=+-1, over one half-plane (sign freedom)."""
    u, v = reduce_basis(L, B, e)
    Q = lambda w: (w[0] * w[0] + B * w[1] * w[1]) // e
    add = lambda p, q_: (p[0] + q_[0], p[1] + q_[1])
    neg = lambda p: (-p[0], -p[1])
    rays = [u, add(u, v), v, neg(u)]
    sols = []

    def coeffs(p, q_):
        # f_i : i copies of q_, r-i copies of p
        return [F([p] * (r - i) + [q_] * i) for i in range(r + 1)]

    stack = []
    for i in range(3):
        p, q_ = rays[i], rays[i + 1]
        stack.append((p, q_))
    # test first generator of each initial cone (u, u+v, v); -u is -u (sign)
    for w in rays[:3]:
        if Q(w) <= stop and abs(F([w] * r)) == 1:
            sols.append(w)
    while stack:
        p, q_ = stack.pop()
        stats['nodes'] += 1
        s = add(p, q_)
        if Q(s) > stop:
            continue
        f = coeffs(p, q_)
        if CONTROL != 'nosign' and (all(c >= 0 for c in f) or all(c <= 0 for c in f)):
            continue
        if abs(F([s] * r)) == 1:
            sols.append(s)
        stack.append((p, s))
        stack.append((s, q_))
    return sols


if __name__ == '__main__':
    d = int(sys.argv[1])
    H = 2 ** int(sys.argv[2])
    bl = 0
    if '--brute-long' in sys.argv:
        bl = int(sys.argv[sys.argv.index('--brute-long') + 1])
    ns, st = search(d, H, bl)
    print("d", d, "H 2^%s" % sys.argv[2], "count", len(ns), st)
    for n in ns:
        print(n)
