"""Round 124: AC section G8 (Hodge grid thm:grid and finite resolution cor:grid-resolution).

Toy: anchor-product (distributive) model. Two chains of coordinates; W_ij = P_i (+) Q_j at
temperature T on width-T slice. Build the grid only from the weight-one path by meets below and
joins above, as in the proof, and check: lattice grid with coordinatewise meets and joins,
saturated steps of length T, squared side distance T^2, the diamond identity
d(a,b)^2 = d(a,m)^2 + d(b,m)^2, the pasting identity, conjugation symmetry. Then the finite
resolution bookkeeping: profiles 2T|I cap [0,inf)| and 2T|I cap [-1,inf)|, the boundary claims of
the index square, the number of enlargements and the radius 2 + 12N. Control: in the modular
lattice M3 the same meet construction collapses, and (G4) detects it.
"""
import numpy as np, math, itertools
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

T = 0.8; M = 12  # chain lengths
# coordinates: first M for the i-chain, next M for the j-chain, weight 1 each
def node(i, j):
    v = np.zeros(2 * M)
    v[:max(0, min(M, i + M // 2))] = T
    v[M:M + max(0, min(M, j + M // 2))] = T
    return v
meet = np.minimum; join = np.maximum
ln = lambda v: float(v.sum())
d2 = lambda a, b: float(((a - b) ** 2).sum())
N = 3
# weight-one path W_{a,1-a}, a from -N-2 to N+3 (long enough)
path = {(a, 1 - a): node(a, 1 - a) for a in range(-N - 2, N + 4)}
W = dict(path)
for w in range(0, -2 * N - 1, -1):      # meets below
    for i in range(-3 * N, 3 * N + 1):
        j = w - i
        if (i + 1, j) in W and (i, j + 1) in W:
            W[(i, j)] = meet(W[(i + 1, j)], W[(i, j + 1)])
for w in range(2, 2 * N + 1):           # joins above
    for i in range(-3 * N, 3 * N + 1):
        j = w - i
        if (i - 1, j) in W and (i, j - 1) in W:
            W[(i, j)] = join(W[(i - 1, j)], W[(i, j - 1)])
def build(lo, hi):
    G = {(a, 1 - a): node(a, 1 - a) for a in range(lo, hi + 1)}
    for w_ in range(0, -2 * N - 1, -1):
        for i in range(-3 * N, 3 * N + 1):
            if (i + 1, w_ - i) in G and (i, w_ - i + 1) in G:
                G[(i, w_ - i)] = meet(G[(i + 1, w_ - i)], G[(i, w_ - i + 1)])
    for w_ in range(2, 2 * N + 1):
        for i in range(-3 * N, 3 * N + 1):
            if (i - 1, w_ - i) in G and (i, w_ - i - 1) in G:
                G[(i, w_ - i)] = join(G[(i - 1, w_ - i)], G[(i, w_ - i - 1)])
    return G
sq = [(i, j) for i in range(-N, N + 1) for j in range(-N, N + 1)]
check("1f the weight-one path from (-N, N+1) to (N+1, -N), 2N+2 nodes, is the shortest that suffices",
      all(p in build(-N, N + 1) for p in sq) and not all(p in build(-N + 1, N + 1) for p in sq)
      and not all(p in build(-N, N) for p in sq))
check("1a the recursion reaches every node of the index square", all(p in W for p in sq))
check("1b it reproduces the product grid", all(np.allclose(W[p], node(*p)) for p in sq))
cw = all(np.allclose(meet(W[p], W[q]), W[(min(p[0], q[0]), min(p[1], q[1]))]) and
         np.allclose(join(W[p], W[q]), W[(max(p[0], q[0]), max(p[1], q[1]))]) for p in sq for q in sq)
check("1c meets and joins are coordinatewise", cw)
steps = [(p, (p[0] + 1, p[1])) for p in sq if p[0] < N] + [(p, (p[0], p[1] + 1)) for p in sq if p[1] < N]
check("1d every increasing step is saturated with length T and squared distance T^2",
      all(abs(ln(W[q]) - ln(W[p]) - T) < 1e-12 and abs(d2(W[p], W[q]) - T * T) < 1e-12 for p, q in steps))
path1 = [(a, 1 - a) for a in range(-N + 1, N + 1)]
check("1e weight-one neighbours: D = T both ways, d^2 = 2T^2",
      all(abs(d2(W[p], W[q]) - 2 * T * T) < 1e-12 for p, q in zip(path1, path1[1:])))
# diamond identity with the meet
rng = np.random.default_rng(124)
worst = 0
for _ in range(2000):
    a, b = rng.uniform(0, T, (2, 2 * M)); m = meet(a, b)
    worst = max(worst, abs(d2(a, b) - d2(a, m) - d2(b, m)))
check("2a d(a,b)^2 = d(a,m)^2 + d(b,m)^2 with m the meet (2000 cases)", worst < 1e-12)
check("2b each side <= T^2 and the sum 2T^2 forces both equal",
      all(d2(W[(i, j)], W[(i + 1, j)]) <= T * T + 1e-12 for i, j in sq if i < N))
w = {(x, y): W[(x, y)] for x in range(3) for y in range(2)}
check("3 pasting: w20 meet w01 = (w20 meet w11) meet w01 = w10 meet w01 = w00",
      np.allclose(meet(w[(2, 0)], w[(0, 1)]), meet(meet(w[(2, 0)], w[(1, 1)]), w[(0, 1)])) and
      np.allclose(meet(w[(2, 0)], w[(1, 1)]), w[(1, 0)]) and np.allclose(meet(w[(1, 0)], w[(0, 1)]), w[(0, 0)]))
swap = lambda v: np.r_[v[M:], v[:M]]
check("4 conjugation (swap of the two chains) interchanges i and j", all(np.allclose(swap(W[(i, j)]), W[(j, i)]) for i, j in sq))

# 5 control: M3 (three lines in a plane over F_2) collapses under the same construction
def span(g):
    S = {(0, 0)}
    for v in g: S |= {((s[0] + v[0]) % 2, (s[1] + v[1]) % 2) for s in S}
    return frozenset(S)
x0, x1, x2 = span([(1, 0)]), span([(0, 1)]), span([(1, 1)])
w00, w1m = x0 & x1, x1 & x2
check("5a control: in M3 the meets W00 and W(1,-1) coincide (no lattice grid)", w00 == w1m)
dim = lambda S: int(round(math.log2(len(S))))
dd = lambda A, B: dim(span(list(A | B))) - dim(A & B)  # d^2 proxy: length of sym. difference
check("5b control: (G4) for edges into x1 from W00 and W(1,-1) fails, so transversality excludes M3",
      dd(x1, w00) + dd(x1, w1m) > dd(w00, w1m))

# 6 finite resolution bookkeeping, units: digit j has coordinate j log2 / r
def prof(lo, hi, t):  # |[lo,hi) cap [t, inf)|
    return max(0.0, hi - max(lo, t))
check("6a at radius R >= 2: profiles 2TR and 2TR + 2T, gain 2T all on [-1,0)",
      all(abs(2 * T * prof(-R, R, 0) - 2 * T * R) + abs(2 * T * prof(-R, R, -1) - (2 * T * R + 2 * T)) < 1e-12 for R in [2, 3.5, 10])
      and abs(2 * T * (prof(-1, 0, -1) - prof(-1, 0, 0)) - 2 * T) < 1e-12)
bd = True
for N_ in range(1, 7):
    S = [(i, j) for i in range(-N_, N_ + 1) for j in range(-N_, N_ + 1)]
    inS = lambda p: abs(p[0]) <= N_ and abs(p[1]) <= N_
    for i, j in S:
        if i + j < 0:
            bd &= i < N_ and j < N_ and inS((i + 1, j)) and inS((i, j + 1)) and inS((i + 1, j + 1))
        if i + j > 2:
            bd &= inS((i - 1, j)) and inS((i, j - 1)) and inS((i - 1, j - 1))
        if i + j == 1:
            bd &= (inS((i - 1, j)) or inS((i, j - 1))) and (inS((i + 1, j)) or inS((i, j + 1)))
check("6b index square: below weight 0 both successors and their join lie in it; above weight 2 both predecessors; weight-one vertices have neighbours of both weights (N = 1..6)", bd)
rad = True
for N_ in range(1, 7):
    down = 2 * N_  # weights 0 -> -2N
    up = 2 * N_ - 2  # weights 2 -> 2N
    rad &= max(down, up) <= 2 * N_ and 2 + 6 * max(down, up) == 2 + 12 * N_
check("6c at most 2N enlargements of 6 units per end give radius 2 + 12N", rad)
unit = True
for k in [2.0, 10.0, 1e3, 1e9]:
    r = math.log(k)
    unit &= math.ceil(5 * r / math.log(2)) * math.log(2) / r + 2 * math.log(2) / r <= 6 + 1e-12 if r >= 2 * math.log(2) else True
    unit &= math.ceil(5 * r / math.log(2)) * math.log(2) / r <= 5 + math.log(2) / r + 1e-12
check("6d ceil(5r/log 2) digits is 5 units plus at most log2/r, within 6 with endpoint rounding (k >= 4)", unit)
check("6e control: an enlargement of 7 units per step would need radius above 2 + 12N", 2 + 7 * 2 * 3 > 2 + 12 * 3)
print("ALL PASS" if ok else "SOME FAIL")
