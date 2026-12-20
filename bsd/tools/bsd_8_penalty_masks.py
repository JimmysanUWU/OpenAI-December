"""Round 157: BSD §8.7 (Def 8.40 pressure over cuts with targets, (8.22), the one-cell error estimate) in exact
lattice models.

Checks:
 1. (8.22) by brute force over ALL 2825 subspaces of F_2^6 = Y (x) Q (Y = F_2^3 with a weighted flag, Q = F_2^2
    semistable of slope lam): max over X <= Y (x) Q of d(X) + t|X| - sum b_i |X : C_i (x) Q| equals
    |Q| W(Y, t + lam), i.e. the optimum is attained on cylinders and the pressure convolves.
 2. The one-cell lower bound: |J| d(X) + (1 - |J|) d(X n C) + d(J)|X : C| >= d(X) - h|X : C| - (1 + B*)h^2 under
    (8.23) and -d(C) <= 1, d(X n C) >= d(X) + d(C), |X : C| <= B* (random data at the extremes of (8.23)).
 3. From L1 to pointwise: two B*-Lipschitz functions with int_I |f - g| <= C h differ at w by at most
    (C + 2B*) sqrt(h) after averaging over [w, w + sqrt h] (random piecewise-linear examples).
 4. One portion of length b, zero target: on a neutral object (d = 0) the pressure max_X (w - b)|X|/n is (w - b)_+.
 Control for 3: a spike that is not Lipschitz (height 1, width h^2) breaks the pointwise bound.
"""
import itertools, random
import numpy as np
random.seed(157); rng = np.random.default_rng(157)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1

def all_subspaces(n):
    """all subspaces of F_2^n as frozensets of int vectors, via reduced row echelon forms"""
    out = []
    for k in range(n + 1):
        for piv in itertools.combinations(range(n), k):
            free = [(i, c) for i in range(k) for c in range(piv[i] + 1, n) if c not in piv]
            for bits in itertools.product((0, 1), repeat=len(free)):
                rows = [1 << (n - 1 - piv[i]) for i in range(k)]
                for (i, c), bt in zip(free, bits):
                    if bt: rows[i] |= 1 << (n - 1 - c)
                S = {0}
                for r in rows: S |= {s ^ r for s in S}
                out.append(frozenset(S))
    return out
def dim(S): return len(S).bit_length() - 1
S6 = all_subspaces(6); S3 = all_subspaces(3)
assert len(S6) == 2825 and len(S3) == 16
# Y (x) Q: coordinates y in F_2^3, q in F_2^2; vector index = (y, q) -> bit layout y*4 + q? use tensor of bases:
def tensor(A3):
    """cylinder A (x) Q in F_2^6 for A <= F_2^3: span of a (x) e_q"""
    vecs = []
    for a in A3:
        if a == 0: continue
        for qb in (1, 2):           # e_1, e_2 in F_2^2
            v = 0
            for i in range(3):
                if a >> i & 1:
                    v |= qb << (2*i)
            vecs.append(v)
    S = {0}
    for v in vecs: S |= {s ^ v for s in S}
    return frozenset(S)
ok = True; cases = 0
for trial in range(60):
    # weighted flag F1 < F2 < F3 = Y with weights w1 > w2 > w3
    perm = list(range(3)); random.shuffle(perm)
    basis = [1 << perm[0], 1 << perm[1], 1 << perm[2]]
    if random.random() < 0.5: basis[1] ^= basis[0]
    F1 = frozenset({0, basis[0]}); F2 = frozenset({0, basis[0], basis[1], basis[0] ^ basis[1]})
    F3 = S3[-1] if dim(S3[-1]) == 3 else max(S3, key=dim)
    w = sorted(rng.normal(0, 2, 3), reverse=True)
    C = random.choice(S3); b = rng.uniform(0, 3); lam = rng.normal(0, 1); t = rng.normal(0, 2)
    flagY = [(F1, w[0] - w[1]), (F2, w[1] - w[2])]
    def objY(X):
        return sum(a*dim(X & Fj) for Fj, a in flagY) + (w[2] + t + lam)*dim(X) - b*(dim(X) - dim(X & C))
    WY = max(objY(X) for X in S3)
    flagT = [(tensor(Fj), a) for Fj, a in flagY]; CT = tensor(C)
    def objT(X):
        return sum(a*dim(X & Fj) for Fj, a in flagT) + (w[2] + lam + t)*dim(X) - b*(dim(X) - dim(X & CT))
    WT = max(objT(X) for X in S6)
    ok &= abs(WT - 2*WY) < 1e-9; cases += 1
report("(8.22) by brute force over all 2825 subspaces of Y (x) Q: pressure = |Q| W(Y, t + lam) (%d cases)" % cases, ok)

ok = True
for _ in range(20000):
    h = rng.uniform(1e-3, 0.3); Bs = rng.uniform(0.5, 5)
    J = 1 - rng.uniform(0, h*h); dJ = -h + rng.uniform(-h*h, h*h)
    dX = -rng.uniform(0, 5); dC = -rng.uniform(0, 1); dXC = dX + dC + rng.uniform(0, 1)
    XC = rng.uniform(0, Bs)
    lhs = J*dX + (1 - J)*dXC + dJ*XC
    ok &= lhs >= dX - h*XC - (1 + Bs)*h*h - 1e-12
report("one-cell bound: |J|d(X) + (1-|J|)d(X n C) + d(J)|X:C| >= d(X) - h|X:C| - (1 + B*)h^2", ok)

ok = True
for _ in range(500):
    Bs = rng.uniform(0.5, 3); h = 10**rng.uniform(-4, -1)
    xs = np.linspace(0, 1, 4001); dx = xs[1] - xs[0]
    f = np.cumsum(rng.uniform(-Bs, Bs, len(xs)))*dx
    bump = np.zeros_like(xs); c = rng.uniform(0.2, 0.8); wdt = rng.uniform(0.001, 0.2)
    bump = np.maximum(0, wdt - np.abs(xs - c))*Bs*rng.uniform(0, 1)
    g = f + bump
    L1 = np.sum(np.abs(f - g))*dx; Cc = L1/h
    w0 = 0.1; sel = (xs >= w0) & (xs <= w0 + np.sqrt(h))
    ok &= abs(f[np.searchsorted(xs, w0)] - g[np.searchsorted(xs, w0)]) <= (Cc + 2*2*Bs)*np.sqrt(h) + 1e-9
report("L1 error C h of B*-Lipschitz maxima gives a pointwise error O(sqrt h)", ok)

ok = True
for n in range(1, 5):
    Sn = all_subspaces(n)
    for _ in range(50):
        wv = rng.uniform(0, 5); bv = rng.uniform(0, 5)
        val = max((wv - bv)*dim(X)/n for X in Sn)
        ok &= abs(val - max(wv - bv, 0)) < 1e-12
report("one portion, zero target, neutral object: pressure = (w - b)_+", ok)

# control: non-Lipschitz spike
h = 1e-4; xs = np.linspace(0, 1, 200001); dx = xs[1] - xs[0]
f = np.zeros_like(xs); g = np.where(np.abs(xs - 0.1) < h*h, 1.0, 0.0)
L1 = np.sum(np.abs(f - g))*dx; Cc = L1/h
i0 = np.searchsorted(xs, 0.1)
report("control: a spike that is not Lipschitz breaks the pointwise bound", abs(g[i0]) > (Cc + 4)*np.sqrt(h))
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
