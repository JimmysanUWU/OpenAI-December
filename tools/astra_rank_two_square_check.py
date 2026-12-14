"""Round 82: independent checks of Astra's notes T3G-H-rank-two-astra.md
(f561b51) and T2-square-astra.md (2fe8ebd), without Astra's script.

Checks
 1 Cayley conjugate of tau -> tau+4: C [[1,4],[0,1]] C^-1 = I + 2i N with
   N = [[1,-1],[1,-1]], N^2 = 0; the reading g^T(u,v) is
   (u + 2i(u+v), v - 2i(u+v)); every element I + 4X of Gamma(4) is congruent
   to I modulo 2 after Cayley conjugation (random elements).
 2 Parity proof by enumeration (widths 1..4, both signs, both wires): for each
   old u and each u' in its parity coset exactly four v give u'; (p, h, h')
   are jointly uniform; the residual bit count gives
   4(b-1) log2 / r = 2 a_k^2 - 4 log2 / r with a_k^2 = 2 b log2 / r.
 3 Gamma(4) counts: |SL2(Z/2)| = 6, kernel of SL2(Z/4) -> SL2(Z/2) has 8
   elements, projective index 24, six cusps of width 4, area 8 pi, genus 0;
   traces of I + 4M in SL2(Z) are 2 mod 16, so no elliptic elements.
 4 G9 constant: tr(D [R,R*]) = sum_{i<j} (j-i)|R_ij|^2 for strictly upper
   triangular R; ||D||^2 = d(d^2-1)/12; ||[R,R*]||^2 >= c_d ||R||^4 with
   c_d = 12/(d(d^2-1)) on random R; equality for R_{i,i+1} = sqrt(i(d-i)),
   where [R,R*] = 2D (ranks 2..64).
 5 T2 false version: g_J(x) = x + e/(pi J) cos(pi J x) is increasing with
   Lipschitz constant 1+e, tends to the identity, and its scaled mesh
   increments alternate 1 -+ 2e/pi.
 6 T2 common-fraction inequality: for c_t on [g(x), y] at t = 1/(J delta),
   the CAT(0) bound expands exactly to
   (1-t) L^2 - 2 f D/delta + t D^2 + f^2/delta^2 (Euclidean equality),
   and its main terms cancel at the Euclidean limit (|w|^2 - 2|w|^2 + |w|^2).
 7 T2 reflection coupling: for a radially decreasing kernel and centers h'
   apart, the coupling that keeps common mass and reflects the residual across
   the bisector has mean displacement exactly |h'| (all displacements parallel
   to h'), and residual mass O(|h'|).
"""
import cmath
import math
import random
from fractions import Fraction
from itertools import product

random.seed(82)
OK = True


def report(name, ok):
    global OK
    OK = OK and ok
    print(("PASS " if ok else "FAIL ") + name)


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(2)) for j in range(2)] for i in range(2)]


# ---------- 1 Cayley conjugation ----------
ok1 = True
C = [[1, -1j], [1, 1j]]
detC = C[0][0] * C[1][1] - C[0][1] * C[1][0]
Ci = [[C[1][1] / detC, -C[0][1] / detC], [-C[1][0] / detC, C[0][0] / detC]]
g = mm(mm(C, [[1, 4], [0, 1]]), Ci)
target = [[1 + 2j, -2j], [2j, 1 - 2j]]
ok1 &= all(abs(g[i][j] - target[i][j]) < 1e-12 for i in range(2) for j in range(2))
N = [[1, -1], [1, -1]]
ok1 &= mm(N, N) == [[0, 0], [0, 0]]
for _ in range(500):
    u = complex(random.randint(-9, 9), random.randint(-9, 9))
    v = complex(random.randint(-9, 9), random.randint(-9, 9))
    gT = [[g[j][i] for j in range(2)] for i in range(2)]
    nu = gT[0][0] * u + gT[0][1] * v
    nv = gT[1][0] * u + gT[1][1] * v
    ok1 &= abs(nu - (u + 2j * (u + v))) < 1e-9 and abs(nv - (v - 2j * (u + v))) < 1e-9


def rand_gamma4():
    M = [[1, 0], [0, 1]]
    for _ in range(4):
        c = 4 * random.randint(-2, 2)
        E = [[1, c], [0, 1]] if random.random() < 0.5 else [[1, 0], [c, 1]]
        M = [[sum(M[i][k] * E[k][j] for k in range(2)) for j in range(2)] for i in range(2)]
    return M


for _ in range(300):
    M = rand_gamma4()
    X = mm(mm(C, M), Ci)
    for i in range(2):
        for j in range(2):
            d = X[i][j] - (1 if i == j else 0)
            re, im = round(d.real), round(d.imag)
            ok1 &= abs(d.real - re) < 1e-9 and abs(d.imag - im) < 1e-9 and re % 2 == 0 and im % 2 == 0
report("1 Cayley conjugate of tau+4 is I + 2iN with N^2 = 0; reading (u + 2i(u+v), v - 2i(u+v)); Gamma(4) is I mod 2 after conjugation", ok1)

# ---------- 2 parity enumeration ----------
ok2 = True
for b in range(1, 5):
    Mb = 2 ** b
    G = [(x, y) for x in range(Mb) for y in range(Mb)]  # Gaussian integers mod 2^b

    def add(a, c):
        return ((a[0] + c[0]) % Mb, (a[1] + c[1]) % Mb)

    def times2i(a):
        # 2i (x + iy) = -2y + 2ix
        return ((-2 * a[1]) % Mb, (2 * a[0]) % Mb)

    def neg(a):
        return ((-a[0]) % Mb, (-a[1]) % Mb)

    for eps in (1, -1):
        for wire in (0, 1):
            counts = {}
            joint = {}
            for u in G:
                for v in G:
                    s = times2i(add(u, v))
                    if eps == -1:
                        s = neg(s)
                    if wire == 0:
                        old, new = u, add(u, s)
                    else:
                        old, new = v, add(v, neg(s))
                    counts[(old, new)] = counts.get((old, new), 0) + 1
                    p = (old[0] % 2, old[1] % 2)
                    ok2 &= (new[0] % 2, new[1] % 2) == p
                    h = (old[0] // 2, old[1] // 2)
                    h2 = (new[0] // 2, new[1] // 2)
                    joint[(p, h, h2)] = joint.get((p, h, h2), 0) + 1
            # for each old value: each new in the parity coset reached, exactly 4 * (number of v per u) / ... preimages
            per_old = {}
            for (o, n_), c in counts.items():
                per_old.setdefault(o, []).append(c)
            for o, cs in per_old.items():
                ok2 &= len(cs) == (Mb // 2) ** 2 and all(c == 4 for c in cs)
            # (p, h, h') jointly uniform
            vals = set(joint.values())
            ok2 &= len(joint) == 4 * ((Mb // 2) ** 2) ** 2 and len(vals) == 1
    r = random.uniform(5, 50)
    ak2 = 2 * b * math.log(2) / r
    ok2 &= abs(4 * (b - 1) * math.log(2) / r - (2 * ak2 - 4 * math.log(2) / r)) < 1e-12
report("2 parity enumeration, widths 1..4, both signs, both wires: four preimages per pair, (p,h,h') uniform, distance 2a^2 - 4log2/r", ok2)

# ---------- 3 Gamma(4) counts ----------
ok3 = True


def sl2_mod(n):
    return [(a, b, c, d) for a, b, c, d in product(range(n), repeat=4) if (a * d - b * c) % n == 1]


S2, S4 = sl2_mod(2), sl2_mod(4)
ok3 &= len(S2) == 6
ker = [m for m in S4 if (m[0] % 2, m[1] % 2, m[2] % 2, m[3] % 2) == (1, 0, 0, 1)]
ok3 &= len(ker) == 8
ok3 &= len(S4) == 48 and len(S4) // 2 == 24 and 6 * 8 // 2 == 24
cusps = 24 // 4
area = Fraction(24) * Fraction(1, 3)  # in units of pi
genus = (area / 2 + 2 - cusps) / 2      # 2g - 2 + cusps = area/(2 pi)
ok3 &= cusps == 6 and area == 8 and genus == 0
for _ in range(500):
    M = rand_gamma4()
    tr = M[0][0] + M[1][1]
    ok3 &= (tr - 2) % 16 == 0 and abs(tr) >= 2
report("3 Gamma(4): |SL2(Z/2)| = 6, kernel 8, index 24, six cusps, area 8 pi, genus 0, traces 2 mod 16", ok3)

# ---------- 4 G9 constant ----------
ok4 = True


def comm(R):
    d = len(R)
    Rs = [[R[j][i].conjugate() for j in range(d)] for i in range(d)]
    A = [[sum(R[i][k] * Rs[k][j] for k in range(d)) for j in range(d)] for i in range(d)]
    B = [[sum(Rs[i][k] * R[k][j] for k in range(d)) for j in range(d)] for i in range(d)]
    return [[A[i][j] - B[i][j] for j in range(d)] for i in range(d)]


def hs2(A):
    return sum(abs(x) ** 2 for row in A for x in row)


for d in range(2, 9):
    Dm = [(d + 1) / 2 - (i + 1) for i in range(d)]
    ok4 &= abs(sum(x * x for x in Dm) - d * (d * d - 1) / 12) < 1e-9
    cd = 12 / (d * (d * d - 1))
    for _ in range(40):
        R = [[complex(random.gauss(0, 1), random.gauss(0, 1)) if j > i else 0j for j in range(d)] for i in range(d)]
        K = comm(R)
        trDK = sum(Dm[i] * K[i][i] for i in range(d))
        ok4 &= abs(trDK - sum((j - i) * abs(R[i][j]) ** 2 for i in range(d) for j in range(i + 1, d))) < 1e-8
        ok4 &= trDK.real >= hs2(R) - 1e-9
        ok4 &= hs2(K) >= cd * hs2(R) ** 2 - 1e-9
eq_ratios = []
for d in (2, 3, 5, 8, 16, 32, 64):
    R = [[0j] * d for _ in range(d)]
    for i in range(1, d):
        R[i - 1][i] = complex(math.sqrt(i * (d - i)))
    # [R,R*] diagonal: entries |R_{i,i+1}|^2 - |R_{i-1,i}|^2
    diag = [(i * (d - i) if i < d else 0) - ((i - 1) * (d - i + 1) if i > 1 else 0) for i in range(1, d + 1)]
    ok4 &= all(abs(diag[i] - 2 * ((d + 1) / 2 - (i + 1))) < 1e-9 for i in range(d))
    hsR = sum(i * (d - i) for i in range(1, d))
    hsK = sum(x * x for x in diag)
    eq_ratios.append(hsK / hsR ** 2 / (12 / (d * (d * d - 1))))
    if d <= 8:
        K = comm(R)
        ok4 &= all(abs(K[i][i] - diag[i]) < 1e-9 for i in range(d))
ok4 &= all(abs(x - 1) < 1e-12 for x in eq_ratios)
report("4 G9: tr(D[R,R*]) identity, ||D||^2 = d(d^2-1)/12, c_d = 12/(d(d^2-1)) holds on random R and is attained "
       "by sqrt(i(d-i)) superdiagonals (ratio 1 at d = 2..64)", ok4)

# ---------- 5 alternating example ----------
ok5 = True
for eps in (0.1, 0.5, 0.9):
    for J in (4, 16, 64, 256):
        gJ = lambda x: x + eps / (math.pi * J) * math.cos(math.pi * J * x)
        xs = [i / (50 * J) for i in range(50 * J + 1)]
        der = [(gJ(x + 1e-7) - gJ(x)) / 1e-7 for x in xs]
        ok5 &= min(der) > 1 - eps - 1e-4 and max(der) < 1 + eps + 1e-4
        ok5 &= max(abs(gJ(x) - x) for x in xs) <= eps / (math.pi * J) + 1e-15
        incs = [J * (gJ((n + 1) / J) - gJ(n / J)) for n in range(J)]
        ok5 &= all(abs(incs[n] - (1 - (2 * eps / math.pi) * (-1) ** n)) < 1e-9 for n in range(J))
report("5 T2 false version: Lipschitz 1+e, uniform limit identity, mesh increments alternate 1 -+ 2e/pi", ok5)

# ---------- 6 common-fraction expansion ----------
ok6 = True
for _ in range(2000):
    dim = random.choice((2, 3))
    gx = [random.gauss(0, 1) for _ in range(dim)]
    y = [random.gauss(0, 2) for _ in range(dim)]
    z = [random.gauss(0, 1) for _ in range(dim)]
    J = random.randint(2, 50)
    delta = random.uniform(0.05, 1)
    t = 1 / (J * delta)
    if t >= 1:
        continue
    dist = lambda a, c: math.sqrt(sum((p - q) ** 2 for p, q in zip(a, c)))
    f = dist(gx, y)
    Dj = J * (f - dist(z, y))
    Lz = J * dist(z, gx)
    ct = [(1 - t) * p + t * q for p, q in zip(gx, y)]
    lhs = J * J * dist(z, ct) ** 2
    rhs = (1 - t) * Lz ** 2 - 2 * f * Dj / delta + t * Dj ** 2 + f * f / delta ** 2
    ok6 &= abs(lhs - rhs) < 1e-6 * max(1, abs(rhs))
w = 1.7
ok6 &= abs(w * w - 2 * (delta * w) * w / delta + (delta * w) ** 2 / delta ** 2) < 1e-12
report("6 T2 common-fraction bound expands exactly (Euclidean equality); main terms cancel", ok6)

# ---------- 7 reflection coupling ----------
ok7 = True
kern = lambda x, y: math.exp(-(x * x + y * y) / 2) / (2 * math.pi)
res = []
for hlen in (0.5, 0.2, 0.05, 0.01):
    th = random.uniform(0, 2 * math.pi)
    hx, hy = hlen * math.cos(th), hlen * math.sin(th)
    n = 600
    lim = 7.0
    step = 2 * lim / n
    mean_disp = 0.0
    resid_mass = 0.0
    par_ok = True
    for i in range(n):
        for j in range(n):
            x = -lim + (i + 0.5) * step
            y = -lim + (j + 0.5) * step
            r_ = kern(x, y) - kern(x - hx, y - hy)
            if r_ > 0:
                coef = (hlen * hlen - 2 * (x * hx + y * hy)) / (hlen * hlen)
                par_ok &= coef > 0
                mean_disp += r_ * coef * hlen * step * step
                resid_mass += r_ * step * step
    res.append((hlen, mean_disp, resid_mass))
    ok7 &= par_ok and abs(mean_disp - hlen) < 1e-3 * max(hlen, 1e-3) + 1e-6 and resid_mass < 0.5 * hlen
report("7 T2 reflection coupling: mean displacement = |h'| (%s), residual mass O(|h'|), all displacements along h'"
       % ", ".join("%.3g->%.4g" % (h, m) for h, m, _ in res), ok7)

print("ALL PASS" if OK else "SOME FAIL")
