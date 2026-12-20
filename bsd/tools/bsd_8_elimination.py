"""Round 155: BSD §§8.5-8.6 (Lemma 8.38 comparison at one vertex, Prop 8.39 integration of a section, (8.18)),
the lattice and volume rules that can be tested.

Checks:
 1. Capacity H(X, u) = max_{Y <= X} (d(Y) + u|Y|) on subspace lattices of F_2^4 with a supermodular degree d <= 0:
    it is supermodular in the domain, so for A <= B and any C, H(B n C) - H(A n C) <= H(B) - H(A) (the step used
    to change one profile at a time in Lemma 8.38); and as a function of u it vanishes for u <= 0, is convex,
    nondecreasing and |X|-Lipschitz (Prop 8.39).
 2. (8.18) in a split model: H(B (x) Y, t) = int H(Y, t + lam) d lam_B for atomic slope laws (tensor = convolution).
 3. Prop 8.39's volume rules on the determinant law F (on the PSD cone, widths k_i = r D_ii): the slope of V in
    k_i is exactly V_{-i} (secant bound with equality), V = 0 when some k_j = 0 (vanishing), V <= prod (k_i)_+
    (product bound), multiplicativity on block-diagonal (disjoint) systems and permutation invariance.
"""
import itertools, random
import numpy as np
random.seed(155); rng = np.random.default_rng(155)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1
def span(vs):
    S = {0}
    for v in vs: S |= {s ^ v for s in S}
    return frozenset(S)
def dim(S): return len(S).bit_length() - 1
subs = set()
for k in range(5):
    for vs in itertools.combinations(range(1, 16), k): subs.add(span(vs))
subs = list(subs)
loss = lambda U, Y: dim(U) - dim(U & Y)

ok_sm = True; ok_u = True; cnt = 0
for trial in range(40):
    Fs = random.sample(subs, 3); c = [random.uniform(0, 3) for _ in Fs]
    d = lambda Y: -sum(cj*loss(Y, F) for cj, F in zip(c, Fs))
    sub_of = {X: [Y for Y in subs if Y <= X] for X in random.sample(subs, 20)}
    def H(X, u):
        ys = sub_of.get(X) or [Y for Y in subs if Y <= X]
        return max(d(Y) + u*dim(Y) for Y in ys)
    for _ in range(40):
        A, B, C = random.sample(subs, 3); A = A & B
        for u in (0.5, 1.7, 3.0):
            ok_sm &= H(B & C, u) - H(A & C, u) <= H(B, u) - H(A, u) + 1e-9; cnt += 1
    for X in random.sample(subs, 10):
        us = np.linspace(-3, 4, 29); hs = np.array([H(X, u) for u in us])
        ok_u &= np.all(np.abs(hs[us <= 0]) < 1e-12)
        dif = np.diff(hs)
        ok_u &= np.all(dif >= -1e-12) and np.all(np.diff(dif) >= -1e-9) and np.all(dif <= dim(X)*(us[1] - us[0]) + 1e-9)
report("capacity: H(B n C) - H(A n C) <= H(B) - H(A) for A <= B (%d cases); in u: zero for u <= 0, convex, "
       "nondecreasing, |X|-Lipschitz" % cnt, ok_sm and ok_u)

ok = True
for _ in range(2000):
    lb = rng.normal(0, 2, rng.integers(1, 5)); mb = rng.uniform(0.1, 1, len(lb))
    ly = rng.normal(0, 2, rng.integers(1, 5)); my = rng.uniform(0.1, 1, len(ly))
    t = rng.normal(0, 3)
    Hy = lambda s: np.sum(my*np.maximum(ly + s, 0))
    lhs = sum(mb[i]*my[j]*max(lb[i] + ly[j] + t, 0) for i in range(len(lb)) for j in range(len(ly)))
    rhs = sum(mb[i]*Hy(t + lb[i]) for i in range(len(lb)))
    ok &= abs(lhs - rhs) < 1e-9
report("(8.18): H(B (x) Y, t) = int H(Y, t + lam) d lam_B for convolved atomic slope laws", ok)

def cdet(M): return 1.0 if M.shape[0] == 0 else np.linalg.det(M)
def F(M, r):
    N = M.shape[0]; f = np.zeros(1 << N, dtype=complex)
    for S in range(1 << N):
        idx = [i for i in range(N) if S >> i & 1]; f[S] = cdet(M[np.ix_(idx, idx)])
    pc = np.array([bin(S).count('1') for S in range(1 << N)])
    fh = np.zeros((N + 1, 1 << N), dtype=complex); fh[pc, np.arange(1 << N)] = f
    g = fh.reshape((N + 1,) + (2,)*N)
    for ax in range(1, N + 1): g = np.cumsum(g, axis=ax)
    fh = g.reshape(N + 1, 1 << N); p = np.zeros_like(fh); p[0] = 1
    for _ in range(r):
        q = np.zeros_like(fh)
        for a in range(N + 1): q[a:] += p[a]*fh[:N + 1 - a]
        p = q
    return float(np.real(np.sum(((-1.0)**(N - pc))*p[N])))
def randpsd(n):
    A = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); return A@A.conj().T/n + 0.1*np.eye(n)
drop = lambda D, i: np.delete(np.delete(D, i, 0), i, 1)
ok = True
for r in (1, 2, 3):
    for _ in range(80):
        n = rng.integers(1, 5); D = randpsd(n); i = rng.integers(0, n)
        h = 0.37
        Dp = D.copy(); Dp[i, i] += h/r
        ok &= abs((F(Dp, r) - F(D, r))/h - F(drop(D, i), r)) < 1e-8*(1 + abs(F(D, r)))
        Z = D.copy(); Z[i, :] = 0; Z[:, i] = 0
        ok &= abs(F(Z, r)) < 1e-10
        ok &= F(D, r) <= np.prod([r*D[j, j].real for j in range(n)]) + 1e-9
        perm = rng.permutation(n)
        ok &= abs(F(D[np.ix_(perm, perm)], r) - F(D, r)) < 1e-8*(1 + abs(F(D, r)))
        m = rng.integers(1, 3); E = randpsd(m)
        Bd = np.zeros((n + m, n + m), complex); Bd[:n, :n] = D; Bd[n:, n:] = E
        ok &= abs(F(Bd, r) - F(D, r)*F(E, r)) < 1e-8*(1 + abs(F(Bd, r)))
report("Prop 8.39 on F: slope in k_i equals V_{-i}, vanishing at k_i = 0, V <= prod k_i, permutation, multiplicativity",
       ok)

print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
