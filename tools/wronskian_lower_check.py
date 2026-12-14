"""Round 20 (C): section 1 of nodes/B0-witt-polynomial-step.md with real Witt
tangents.  Self-written.

R = F_p[X_{i,0}, X_{i,1}] (r Witt variables, s = 2), level j = 0, k = 1.
delta = D_{0,0} (a level-j tangent), upper tangents D' = D_{i,1}.  For f of
weight <= L*p, list the values word(l) f (words in the D_{i,1}) by decreasing
length, choose greedily a basis over the constants of delta (a column is kept
when the Wronskian stays nonzero), and check:
  - A_i = W(x_1..x_i) and B_{i,n} (last row delta^n) are killed by every D_{i',1};
  - A_i != 0 and wt(A_i) <= i*L*p;
  - the chosen count m <= N = #multisets of length <= L.
Control: partial Wronskians in increasing word length are not lowers.
"""
import itertools, random, os

src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "frobenius_extraction_check.py")).read().split("def nn(x)")[0]
src = src.replace("fails = 0\ndef check", "def _unused_check")
exec(src)   # reuse the Ring class of the round 18 script (same folder)

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1

def det(R, M):
    m = len(M)
    memo = {}
    def rec(row, cols):
        if row == m: return {tuple([0]*R.N): 1}
        key = (row, cols)
        if key in memo: return memo[key]
        out = {}; sign = 1
        free = [c for c in range(m) if not (cols >> c) & 1]
        for idx, c in enumerate(free):
            if M[row][c]:
                term = R.mul(M[row][c], rec(row + 1, cols | (1 << c)))
                out = R.add(out, term, 1 if idx % 2 == 0 else -1)
        memo[key] = out
        return out
    return rec(0, 0)

def wronskian(R, xs, last=None):
    rows = []
    i = len(xs)
    for e in range(i):
        ee = e if (last is None or e < i - 1) else last
        rows.append([R.Dpow(0, 0, x, ee) for x in xs])
    return det(R, rows)

def words(r, L):
    out = []
    for n in range(L, -1, -1):
        out += list(itertools.combinations_with_replacement(range(r), n))
    return out

rng = random.Random(20)
for (p, r, L) in [(3, 1, 1), (3, 1, 2), (5, 1, 2), (5, 1, 3), (7, 1, 3), (3, 2, 1), (5, 2, 1), (5, 2, 2)]:
    R = Ring(p, r, 2)
    N = len(words(r, L))
    oklow = oknz = okwt = okm = True; ctrl = 0; ntr = 0; maxm = 0
    for trial in range(6 if r == 1 else 3):
        # random f of weight <= L*p
        f = {}
        for _ in range(4):
            k = [0]*R.N
            budget = L*p
            for i in range(r):
                k[R.idx(i, 1)] = rng.randint(0, budget//p) if budget >= p else 0
                budget -= p*k[R.idx(i, 1)]
                k[R.idx(i, 0)] = rng.randint(0, budget)
                budget -= k[R.idx(i, 0)]
            f[tuple(k)] = rng.randint(1, p - 1)
        vals = []
        for w in words(r, L):
            g = f
            for i in w: g = R.D(i, 1, g)
            if g: vals.append(g)
        def pick(order):
            chosen = []
            for g in order:
                if wronskian(R, chosen + [g]): chosen.append(g)
            return chosen
        xs = pick(vals)
        if not xs: continue
        ntr += 1; maxm = max(maxm, len(xs))
        okm &= len(xs) <= N
        for i in range(1, len(xs) + 1):
            A = wronskian(R, xs[:i])
            oknz &= bool(A)
            okwt &= R.wt(A) <= i*L*p
            oklow &= all(not R.D(i2, 1, A) for i2 in range(r))
            for n in range(i - 1, i + p + 1):
                Bn = wronskian(R, xs[:i], last=n)
                oklow &= all(not R.D(i2, 1, Bn) for i2 in range(r))
        rev = pick(list(reversed(vals)))
        # control: partial Wronskians in increasing-length order (A_1 = f itself, etc.)
        ctrl += any(R.D(i2, 1, wronskian(R, rev[:i])) for i in range(1, len(rev)) for i2 in range(r))
    check(f"p={p}, r={r}, L={L}: A_i and B_(i,n) are killed by every upper tangent ({ntr} f, up to m={maxm} columns)", oklow and ntr > 0)
    check(f"p={p}, r={r}, L={L}: A_i != 0, wt(A_i) <= i*L*p, m <= N = {N}", oknz and okwt and okm)
    check(f"p={p}, r={r}, L={L}: control: increasing-length order breaks the lower property ({ctrl} of {ntr})", ctrl > 0 or maxm < 2)
print("ALL PASS" if fails == 0 else f"{fails} FAILED")
