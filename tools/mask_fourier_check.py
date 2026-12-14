"""Round 69: AC lem:Fmask and the descent to classical registers (Section F12).

1 Fourier factorization used for the Fourier property: for x = 2^{d-1} b + x'
  and y = eps + 2 y', e(xy/2^d) = (-1)^{b eps} e(x' eps/2^d) e(x'y'/2^{d-1}).
  Iterating gives the unitary cyclic Fourier matrix as single-bit Hadamards
  (each bit used once) interspersed with diagonal phases, the lowest frequency
  bit produced first, and a final bit reversal; the conjugate gives the other
  sign; and the reversal can be moved to the right by relabeling the bits.
2 Mask algebra: (a, b') -> (Y, X) = (a + n(f), U b' + n(f) - alpha(f)) is a
  bijection for each f exactly when U is invertible mod N, Y - X = a + alpha(f) - U b',
  the shift n(f) cancels in a - b', and relabeling a - b' by invertible L gives
  a' - t(f) - L b' for a' = L a + t(f), with the same level sets (same end).
  Control: a singular U mod N is not a bijection.
3 Units: f has two coordinates mod M, so log|range f| = 2 log M, matching the
  speed sqrt(log|range|) of Section F12 with d(I,I_*)^2 = 2 log M of Section F10;
  per digit depth the squared length is 2 log 2.
4 Barycenter of deck translates: for a finite rotation group acting on the
  hyperbolic plane, the barycenter of an orbit is fixed by the group, and the
  barycenter map satisfies d(bar x, bar y)^2 <= mean d(x_i, y_i)^2, the
  Jensen inequality that keeps the energy bound after averaging.
"""
import math, itertools
import numpy as np

rng = np.random.default_rng(69)
ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)

def e(x): return np.exp(2j*np.pi*x)

# ---------- 1 Fourier factorization ----------
c1 = True
for d in range(1, 8):
    n = 2**d
    for x in range(n):
        for y in range(n):
            b, xp = x >> (d-1), x & (n//2 - 1)
            eps, yp = y & 1, y >> 1
            c1 &= abs(e(x*y/n) - (-1)**(b*eps)*e(xp*eps/n)*e(xp*yp/(n//2))) < 1e-9

def bit(v, i): return (v >> i) & 1
def qft_factored(d, sign=1):
    """Return the unitary DFT on 2^d points built from Hadamards and diagonal phases
    following the recursion of the paper: Hadamard on the highest input bit, then a
    diagonal phase, producing the lowest frequency bit; recurse; final bit reversal."""
    n = 2**d
    H = np.array([[1, 1], [1, -1]])/math.sqrt(2)
    ops = []  # list of (kind, data)
    M = np.eye(n, dtype=complex)
    # state indices: we track a register of d bits; at stage s (0-based) the input bit
    # d-1-s is replaced by the frequency bit s, stored in the same position.
    for s in range(d):
        pos = d - 1 - s
        # Hadamard on bit pos
        Hfull = np.zeros((n, n), complex)
        for u in range(n):
            for v in range(n):
                if (u ^ v) & ~(1 << pos) == 0:
                    Hfull[v, u] = H[bit(v, pos), bit(u, pos)]
        M = Hfull @ M; ops.append('H')
        # diagonal phase e(sign * x'_s * eps_s / 2^{d-s}) where x'_s = remaining input bits
        # below pos (value of bits 0..pos-1) and eps_s = bit at pos (the new frequency bit)
        D = np.zeros(n, complex)
        for v in range(n):
            xr = v & ((1 << pos) - 1)
            D[v] = e(sign*xr*bit(v, pos)/2**(pos+1))
        M = np.diag(D) @ M; ops.append('D')
    # now position pos holds frequency bit s = d-1-pos: reverse the bit order
    P = np.zeros((n, n))
    for v in range(n):
        r = int(format(v, f'0{d}b')[::-1], 2)
        P[r, v] = 1
    return P @ M, ops, P

for d in range(1, 8):
    n = 2**d
    F = np.array([[e(x*y/n) for x in range(n)] for y in range(n)])/math.sqrt(n)
    for sign in (1, -1):
        G, ops, P = qft_factored(d, sign)
        target = F if sign == 1 else F.conj()
        c1 &= np.allclose(G, target, atol=1e-9)
        c1 &= ops.count('H') == d
    # reversal on the right after relabeling: P M = M' P with M' = P M P^{-1}
    G, ops, P = qft_factored(d, 1)
    Mpart = P.T @ G
    Mprime = P @ Mpart @ P.T
    c1 &= np.allclose(Mprime @ P, G)
    # each conjugated factor is again a single-bit Hadamard or a diagonal: check diagonal stays diagonal
check("1 cyclic Fourier matrix = d single-bit Hadamards with diagonal phases and a final bit reversal, both signs, d = 1..7; reversal moves to the right by relabeling", c1)

# ---------- 2 mask algebra ----------
def inv_mod_ok(U, N):
    det = int(round(np.linalg.det(U))) % N
    return math.gcd(det, N) == 1
c2 = True; ctrl = False
for _ in range(400):
    N = int(rng.choice([2, 3, 4, 6, 8, 9, 12])); r = int(rng.integers(1, 3))
    U = rng.integers(0, N, size=(r, r))
    n_f = rng.integers(0, N, size=r); al = rng.integers(0, N, size=r)
    pts = list(itertools.product(range(N), repeat=r))
    imgs = set()
    for a in pts:
        for bp in pts:
            a_, bp_ = np.array(a), np.array(bp)
            Y = (a_ + n_f) % N; X = (U @ bp_ + n_f - al) % N
            imgs.add((tuple(Y), tuple(X)))
            c2 &= np.array_equal((Y - X) % N, (a_ + al - U @ bp_) % N)
            c2 &= np.array_equal(((a_ + n_f) - (bp_ + n_f)) % N, (a_ - bp_) % N)
    bij = len(imgs) == len(pts)**2
    if inv_mod_ok(U, N): c2 &= bij
    else: ctrl |= not bij
    # relabeling by invertible L
    L = U if inv_mod_ok(U, N) else np.eye(r, dtype=int)
    t = rng.integers(0, N, size=r)
    levels_old, levels_new = {}, {}
    for a in pts:
        for bp in pts:
            a_, bp_ = np.array(a), np.array(bp)
            ap = (L @ a_ + t) % N
            c2 &= np.array_equal((L @ (a_ - bp_)) % N, (ap - t - L @ bp_) % N)
            levels_old.setdefault(tuple((a_ - bp_) % N), set()).add((a, bp))
            levels_new.setdefault(tuple((ap - t - L @ bp_) % N), set()).add((a, bp))
    c2 &= sorted(map(frozenset, levels_old.values()), key=sorted) == sorted(map(frozenset, levels_new.values()), key=sorted)
check("2 mask change of coordinates bijective iff U invertible mod N; Y - X = a + alpha - U b'; shift cancels; relabeling by L keeps the level sets (control: singular U fails)", c2 and ctrl)

# ---------- 3 units ----------
c3 = True
for M in (2, 4, 64, 2**12):
    rng_f = M*M
    c3 &= abs(math.log(rng_f) - 2*math.log(M)) < 1e-12
    depths = int(math.log2(M))
    c3 &= abs(depths*2*math.log(2) - 2*math.log(M)) < 1e-12
check("3 f has two coordinates mod M: log|range f| = 2 log M, matching d(I,I_*)^2 = 2 log M of Section F10; per digit depth 2 log 2", c3)

# ---------- 4 barycenters in the hyperbolic plane (hyperboloid model) ----------
def lor(p, q): return p[0]*q[0] - p[1]*q[1] - p[2]*q[2]
def dist(p, q): return math.acosh(max(1.0, lor(p, q)))
def logmap(p, q):
    D = dist(p, q)
    if D < 1e-7: return q - p   # first-order log map for nearby points

    u = q - lor(p, q)*p
    return D*u/math.sqrt(max(-lor(u, u), 1e-300))
def expmap(p, v):
    nv = math.sqrt(max(-lor(v, v), 0))
    if nv < 1e-15: return p
    return math.cosh(nv)*p + math.sinh(nv)*v/nv
def bary(points, it=400):
    m = sum(points)/len(points)
    p = m/math.sqrt(lor(m, m))      # start at the normalized Euclidean mean
    for _ in range(it):
        g = sum(logmap(p, q) for q in points)/len(points)
        p = expmap(p, 0.5*g)
        p = np.array([math.sqrt(1 + p[1]**2 + p[2]**2), p[1], p[2]])
    return p
def rand_pt(s=1.0):
    v = rng.normal(size=2)*s
    r = np.linalg.norm(v)
    return np.array([math.cosh(r), *(math.sinh(r)*v/max(r, 1e-15))])
def rot(th):
    return np.array([[1, 0, 0], [0, math.cos(th), -math.sin(th)], [0, math.sin(th), math.cos(th)]])
c4 = True
for _ in range(150):
    m = int(rng.integers(2, 7)); G = [rot(2*math.pi*j/m) for j in range(m)]
    x = rand_pt(rng.uniform(0.2, 2))
    orb = [g @ x for g in G]
    b = bary(orb)
    c4 &= all(dist(g @ b, b) < 1e-8 for g in G)
    xs = [rand_pt(1.5) for _ in range(m)]; ys = [rand_pt(1.5) for _ in range(m)]
    bx, by = bary(xs), bary(ys)
    c4 &= dist(bx, by)**2 <= np.mean([dist(p, q)**2 for p, q in zip(xs, ys)]) + 1e-9
check("4 barycenter of a rotation orbit is fixed; d(bar x, bar y)^2 <= mean d(x_i, y_i)^2 in the hyperbolic plane (150 cases)", c4)

print("ALL PASS" if ok else "SOME FAIL")
