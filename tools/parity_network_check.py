"""Round 136: AC section A8 (lem:Alabels parity network): exact GF(2) checks of the
code dimension, the Forney-Trott cut rank = number of straddling copies, and the norm
multiplier. C, 2026-12-14."""
import itertools, math, random
rnd = random.Random(136)
ok_all = True
def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))

def rank_rows(rows):                      # rows as python ints (bitsets)
    basis = {}
    for r in rows:
        while r:
            h = r.bit_length() - 1
            if h in basis: r ^= basis[h]
            else: basis[h] = r; break
    return len(basis)
def kernel_basis(rows, n):                # rows: constraints as bitsets over n variables
    # reduced row echelon
    piv = []; R = []
    for r in rows:
        for (p, b) in zip(piv, R):
            if (r >> p) & 1: r ^= b
        if r:
            p = r.bit_length() - 1
            R = [b ^ r if (b >> p) & 1 else b for b in R]
            piv.append(p); R.append(r)
    free = [i for i in range(n) if i not in piv]
    basis = []
    for f in free:
        v = 1 << f
        for (p, b) in zip(piv, R):
            if (b >> f) & 1: v |= 1 << p
        basis.append(v)
    return basis

def network(S, R):
    s = len(S); dim = s
    copies = list(itertools.product(range(R), repeat=dim))
    cid = {o: i for i, o in enumerate(copies)}
    M = len(copies)
    points = {}
    for o in copies:
        for xi in range(s):
            p = tuple(o[j] + (1 if j == xi else 0) for j in range(dim))
            points.setdefault(p, None)
    checks = list(points)
    # ports: for check p and kind xi, the copy p - e_xi if present, else an external leg
    ext = []; rows = []
    nvar_copy = M
    ext_index = {}
    for p in checks:
        for xi in range(s):
            o = tuple(p[j] - (1 if j == xi else 0) for j in range(dim))
            if o not in cid:
                ext_index[(p, xi)] = len(ext); ext.append((p, xi))
    n = M + len(ext)
    for p in checks:
        r = 0
        for xi in range(s):
            o = tuple(p[j] - (1 if j == xi else 0) for j in range(dim))
            r |= (1 << cid[o]) if o in cid else (1 << (M + ext_index[(p, xi)]))
        rows.append(r)
    return copies, checks, ext, rows, n, M

def proj_plane(p, S):
    return (sum(p[j] * S[j][0] for j in range(len(S))), sum(p[j] * S[j][1] for j in range(len(S))))

ok1 = True; ok2 = True; ok3 = True; tested = 0; maxstr = 0
for S in ([(0, 0), (1, 0), (0, 1)], [(0, 0), (2, 1), (1, 3)], [(0, 0), (1, 0)], [(0, 0), (1, 0), (0, 1), (1, 1)]):
    for R in ((3, 4) if len(S) <= 3 else (2, 3)):
        copies, checks, ext, rows, n, M = network(S, R)
        K = kernel_basis(rows, n)
        extmask = sum(1 << (M + i) for i in range(len(ext)))
        Cdim = rank_rows([v & extmask for v in K])
        # the copy bits are determined by the external legs (no internal multiplicities)
        ok1 &= Cdim == len(K)
        ok2 &= Cdim == M + len(ext) - len(checks)
        for trial in range(25):
            ang = rnd.uniform(0, 2 * math.pi); g = (math.cos(ang), math.sin(ang))
            vals = sorted({round(proj_plane(p, S)[0] * g[0] + proj_plane(p, S)[1] * g[1], 9) for p in checks})
            thr = rnd.uniform(vals[0], vals[-1])
            high = lambda p: proj_plane(p, S)[0] * g[0] + proj_plane(p, S)[1] * g[1] > thr
            hm = sum(1 << (M + i) for i, (p, xi) in enumerate(ext) if high(p))
            lm = extmask & ~hm
            dh = rank_rows([v & hm for v in K]); dl = rank_rows([v & lm for v in K])
            lograk = dh + dl - Cdim
            straddle = 0
            for o in copies:
                sides = set()
                for xi in range(len(S)):
                    p = tuple(o[j] + (1 if j == xi else 0) for j in range(len(S)))
                    sides.add(high(p))
                straddle += len(sides) == 2
            ok3 &= lograk == straddle
            tested += 1; maxstr = max(maxstr, straddle)
check("1 every assignment to the incoming external legs determines all copy bits (dim C = dim of solution space)", ok1)
check("2 dim C = M + #external - #checks: the checks are independent", ok2)
check("3 log2 rank of every cut matrix = dim P_high + dim P_low - dim C = number of straddling copies", ok3,
      "%d random cuts, up to %d straddling copies" % (tested, maxstr))

# 4. norm multiplier bookkeeping: 2^{dim C} = 2^M prod_a 2^{|S_a|-1-b_a}, and the boundary checks are o(M)
ok4 = True; fr = []
for R in (3, 5, 7, 9):
    S = [(0, 0), (1, 0), (0, 1)]
    copies, checks, ext, rows, n, M = network(S, R)
    cs = set(copies); s = len(S)
    Cdim = len(kernel_basis(rows, n))
    ok4 &= Cdim == M + sum(s - 1 for _ in checks) - s * M
    interior = sum(1 for p in checks if all(tuple(p[j] - (1 if j == xi else 0) for j in range(s)) in cs for xi in range(s)))
    fr.append((len(checks) - interior) / M)
ok4 &= all(b < a for a, b in zip(fr, fr[1:]))
check("4 2^{dim C} = 2^M prod over checks 2^{|S_a|-1-b_a}; boundary checks per copy shrink with R", ok4, "boundary/M = " + ", ".join("%.2f" % x for x in fr))

# 5. random signs kill cross terms; random flips average internal bits (small exact case)
import numpy as np
rng = np.random.default_rng(136)
A = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2))
tot = 0.0; cnt = 0
for sgn in itertools.product((0, 1), repeat=2):
    for flp in itertools.product((0, 1), repeat=2):
        # contract two copies of A (as a 2-port shared-bit tensor with amplitudes) through one parity check with sign/flip
        val = 0
        out = np.zeros((2, 2), complex)
        for a in (0, 1):
            for b in (0, 1):
                for i in (0, 1):            # internal bit, both copies' ports, parity forces equality
                    ii = i ^ flp[0]
                    out[a, b] += A[a, ii] * A[i, b] * (-1) ** (sgn[0] * i)
        tot += np.sum(np.abs(out) ** 2); cnt += 1
direct = sum(abs(A[a, i ^ f] * A[i, b]) ** 2 for f in (0, 1) for a in (0, 1) for b in (0, 1) for i in (0, 1)) / 2
nosign = np.mean([np.sum(np.abs(np.array([[sum(A[a, i] * A[i, b] for i in (0, 1)) for b in (0, 1)] for a in (0, 1)])) ** 2)])
check("5 random signs kill cross terms: the sign-and-flip average of |sum over internal bits|^2 is the flip average of the sum of squares (and differs from the unsigned value)", abs(tot / cnt - direct) < 1e-9 and abs(nosign - direct) > 1e-6)

print("ALL PASS" if ok_all else "SOME FAIL")
