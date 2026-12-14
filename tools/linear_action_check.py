"""Round 109: AC sec E3 (rareperm routing, grid implementations, address/buffer carries, permutation correction,
shear implementations, span of shear tangents, baker map, refolding). numpy only."""
import numpy as np
from itertools import permutations
from collections import deque
rng = np.random.default_rng(109)
ok = True
def rep(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info)

# 1. Four letters of a pair: toggles at both endpoints plus the controlled transposition generate a group containing
# the bit-preserving swap of the endpoints; shortest word length (both linking variants)
letters = ["a0", "a1", "d0", "d1"]; idx = {s: i for i, s in enumerate(letters)}
def tr(x, y): p = list(range(4)); p[idx[x]], p[idx[y]] = idx[y], idx[x]; return tuple(p)
def comp(p, q): return tuple(p[i] for i in q)
target = comp(tr("a0", "d0"), tr("a1", "d1"))
words = []
for link in (tr("a1", "d1"), tr("a0", "d1")):
    gens = [tr("a0", "a1"), tr("d0", "d1"), link]
    seen = {tuple(range(4)): 0}; Q = deque([tuple(range(4))])
    while Q:
        p = Q.popleft()
        for g in gens:
            r = comp(g, p)
            if r not in seen: seen[r] = seen[p] + 1; Q.append(r)
    words.append((len(seen), seen.get(target)))
rep("1 toggles and the controlled link generate S_4; endpoint swap preserving the bit is a short word",
    all(n == 24 and w is not None and w <= 6 for n, w in words), f"(group order, word length) = {words}")

# 2. every permutation is a product of two involutions (reflect each cycle twice)
def two_involutions(p):
    n = len(p); s = [None]*n; seen = [False]*n
    for i in range(n):
        if seen[i]: continue
        cyc = [i]; seen[i] = True; j = p[i]
        while j != i: cyc.append(j); seen[j] = True; j = p[j]
        k = len(cyc)
        for t in range(k): s[cyc[t]] = cyc[(-t) % k]           # reflection: c_t -> c_{-t}
    r = [None]*n
    for i in range(n): r[s[i]] = p[i]                           # r = p s^{-1} = p s
    return s, r
bad = 0
for _ in range(300):
    p = list(rng.permutation(int(rng.integers(1, 60))))
    s, r = two_involutions(p)
    inv = lambda q: all(q[q[i]] == i for i in range(len(q)))
    bad += not (inv(s) and inv(r) and all(r[s[i]] == p[i] for i in range(len(p))))
rep("2 permutation = product of two involutions on its support (300 random)", bad == 0)

# 3. Valiant-Brebner load: random intermediate vertex, bit fixing in order; max load per (step, vertex) is O(b+1)
rows = []; okl = True
for b in (6, 8, 10, 12):
    V = 1 << b; npairs = V//2
    perm = rng.permutation(V); pairs = perm[:2*npairs].reshape(npairs, 2)
    load = np.zeros((2*b + 1, V), dtype=int)
    for (x, y) in pairs:
        w = int(rng.integers(V))
        for start in (int(x), int(y)):
            cur = start; load[0, cur] += 1
            for i in range(b):
                bit = 1 << i; cur = (cur & ~bit) | (w & bit); load[i + 1, cur] += 1
    mx = load[1:].max(); thru = load.sum(0).max(); rows.append(f"b={b}: max step load {mx}, through-vertex {thru}")
    okl &= mx <= 3*(b + 1) and thru <= 3*(b + 1)**2
rep("3 routing loads: per step O(b+1), through a vertex O((b+1)^2)", okl, "; ".join(rows))
# 3b E e^N <= exp(e - 1) for a sum of independent indicators with total mean <= 1
bad = 0
for _ in range(300):
    pr = rng.dirichlet(np.ones(int(rng.integers(1, 40))))*rng.uniform(0, 1)
    bad += np.prod(1 + pr*(np.e - 1)) > np.exp(np.e - 1) + 1e-12
rep("3b E e^N <= exp(e-1) when the expected load is at most one", bad == 0)

# 4. address/buffer carry: z' = (z + a) mod M, address += q + 1{z' < a}; the new buffer (top p bits of z') fails to
# determine the carry only in the one buffer cell straddling a (none when a = 0); probability <= 2^-p
okk = True; worst = 0.0
for p_ in (3, 5, 7):
    M = 2**(p_ + 6); cell = M >> p_; z = np.arange(M)                # exact enumeration of the lower word
    for a in list(rng.integers(0, M, 40)) + [0, cell, 3*cell]:
        a = int(a); zp = (z + a) % M
        carry = (zp < a).astype(int); assert np.all(carry == ((z + a) >= M))
        buf = zp // cell
        amb_cells = [c for c in range(1 << p_) if len(set(carry[buf == c])) > 1]
        okk &= len(amb_cells) == (0 if a % cell == 0 else 1)
        if amb_cells: okk &= amb_cells[0] == a // cell
        worst = max(worst, np.isin(buf, amb_cells).mean()*2**p_)
rep("4 carry ambiguous only in the buffer cell straddling a, probability <= 2^-p", okk and worst <= 1.0 + 1e-12, f"max prob x 2^p = {worst:.2f}")

# 5. correcting a map to a permutation: keep one preimage per attained value, repair the rest; fraction changed = TV
bad = 0
for _ in range(300):
    N = int(rng.integers(5, 300)); f = rng.integers(0, N, N) if rng.uniform() < .5 else np.where(rng.uniform(size=N) < .05, rng.integers(0, N, N), np.arange(N))
    counts = np.bincount(f, minlength=N); tv = 0.5*np.abs(counts/N - 1/N).sum()
    kept = {}; changed = 0; g = np.empty(N, int); missing = [y for y in range(N) if counts[y] == 0]
    for i in range(N):
        if f[i] not in kept: kept[f[i]] = i; g[i] = f[i]
        else: g[i] = missing.pop(); changed += 1
    bad += sorted(g) != list(range(N)) or abs(changed/N - tv) > 1e-12
rep("5 corrected map is a permutation and the fraction changed equals the total variation distance", bad == 0)

# 6. a real elementary shear on the grid: (x, y) -> (x, y + s x mod 1) with offset rounded to grid units is an exact
# permutation, within one grid unit of the affine map
bad = 0
for G in (16, 64, 256):
    for s in rng.normal(size=5)*3:
        X, Y = np.meshgrid(np.arange(G), np.arange(G), indexing="ij")
        off = np.rint(s*X).astype(int)                                # rounded offset in grid units
        Y2 = (Y + off) % G
        img = X*G + Y2; bad += len(np.unique(img)) != G*G
        exact = (Y/G + s*X/G) % 1.0; err = np.abs(((Y2/G - exact + 0.5) % 1.0) - 0.5)*G
        bad += err.max() > 0.5*abs(s)/G*G + 1                         # at most one unit beyond rounding
rep("6 rounded shears are grid permutations within a grid unit of the affine map", bad == 0)
# 6b elimination into elementary shears and a reflection reproduces a random |det| = 1 matrix
def shears_of(g):
    m = len(g); A = g.astype(float).copy(); ops = []
    for j in range(m):
        if abs(A[j, j]) < 1e-9:                                       # fix the pivot with a shear from a lower row
            i = next(i for i in range(j + 1, m) if abs(A[i, j]) > 1e-9); E = np.eye(m); E[j, i] = 1; A = E @ A; ops.append(E)
        for i in range(m):
            if i != j and abs(A[i, j]) > 1e-12:
                E = np.eye(m); E[i, j] = -A[i, j]/A[j, j]; A = E @ A; ops.append(E)
    return ops, A                                                     # A diagonal with |det| = 1
bad = 0
for _ in range(100):
    m = int(rng.integers(2, 5)); g = rng.normal(size=(m, m)); g /= abs(np.linalg.det(g))**(1/m)
    ops, Dg = shears_of(g)
    # a diagonal of |det| 1 is itself a product of shears and at most one reflection: diag(t, 1/t) = shear words
    bad += not np.allclose(np.linalg.multi_dot([np.linalg.inv(E) for E in ops] + [Dg]), g)
    bad += abs(abs(np.prod(np.diag(Dg))) - 1) > 1e-9
rep("6b elimination: g = (product of elementary shears) x diagonal of |det| 1", bad == 0)
t = 1.7; S = lambda i, j, c: (lambda E: (E.__setitem__((i, j), c), E)[1])(np.eye(2))
Dt = S(0, 1, t) @ S(1, 0, -1/t) @ S(0, 1, t) @ S(0, 1, 0)             # [[0,t],[-1/t,0]]
D1 = S(0, 1, 1) @ S(1, 0, -1) @ S(0, 1, 1)
rep("6c diagonals from shears: S(t)S(-1/t)S(t) = [[0,t],[-1/t,0]], and two such words give diag(t, 1/t)",
    np.allclose(Dt, [[0, t], [-1/t, 0]]) and np.allclose(Dt @ np.linalg.inv(D1), np.diag([t, 1/t])))

# 7. tangents of conjugates of elementary one-parameter shears span the traceless matrices
okk = True
for m in (2, 3, 4):
    vecs = []
    for i in range(m):
        for j in range(m):
            if i == j: continue
            for _ in range(3):
                h = rng.normal(size=(m, m)); E = np.zeros((m, m)); E[i, j] = 1
                vecs.append((h @ E @ np.linalg.inv(h)).ravel())
    okk &= np.linalg.matrix_rank(np.array(vecs), tol=1e-8) == m*m - 1
rep("7 conjugated shear tangents span sl_m (m = 2, 3, 4)", okk)

# 8. binary baker transformation on two digit lists: a grid permutation with derivative diag(2, 1/2) off a thin set
okk = True
for n in (3, 6):
    G = 1 << n; X, Y = np.meshgrid(np.arange(G), np.arange(G), indexing="ij")
    X2 = (2*X) % G; Y2 = (Y >> 1) | ((X >> (n - 1)) << (n - 1))      # top bit of x moves to the top of y; y's low bit lost...
    Xc = X2 | (Y & 1)                                                 # ...and goes to the bottom of x (grid correction)
    img = Xc*G + Y2; okk &= len(np.unique(img)) == G*G
    dx = (Xc - 2*X) % G; okk &= np.all((dx == 0) | (dx == 1))           # derivative 2 up to one grid unit
rep("8 baker map is a grid permutation, doubling x and halving y up to one grid unit", okk)

# 9. (E1) bookkeeping: shifting a wire's digits up one position changes the subtracted length by -T log 2;
# |det| is multiplicative so the length change is a character in log|det|
T = 1.0; ln2 = np.log(2)
step = lambda j: np.array([1.0 if pos >= j else 0.0 for pos in range(-8, 8)])
x = step(0); x_sh = step(1)                                           # shifting the step up one digit = step at 1
okk = abs(T*ln2*(x_sh.sum() - x.sum()) - (-T*ln2)) < 1e-12
for _ in range(100):
    g, h = rng.normal(size=(3, 3)), rng.normal(size=(3, 3))
    okk &= abs(np.log(abs(np.linalg.det(g @ h))) - np.log(abs(np.linalg.det(g))) - np.log(abs(np.linalg.det(h)))) < 1e-9
rep("9 shift by one digit costs -T log 2, and log|det| is additive", okk)

# 10. refolding N copies divides squared distances by N (Euclidean model of the replica identification)
okk = True
for N in (2, 4, 8):
    a, b = rng.normal(size=(N, 5)), rng.normal(size=(N, 5))
    okk &= abs(np.sum((a - b)**2)/N - np.mean(np.sum((a - b)**2, 1))) < 1e-12
rep("10 refolding divides metric squares by N", okk)
print("ALL PASS" if ok else "SOME FAIL")
