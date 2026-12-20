"""Round 143: BSD §§9.11-9.12 (visible cuts, Example 9.33, Prop 9.35 vertical stability): lattice steps, by brute
force over all subspaces of F_2^4 (67 subspaces), plus the margin choice for the v, h anchors.

Checks:
 1. Example 9.33: for K <= T, the preimage of the graph of the identity on T/K is {(a,b) in T+T : a-b in K}; it
    contains K+K, has dimension |T| + |K|, and modulo K+K it is the diagonal of (T/K)+(T/K).
 2. Prop 9.35's loss identity: for D <= V and any A, |V:A| = |D:A| + |(V/D):((A+D)/D)| where |V:A| = |V| - |V n A|
    (it rests on the modular law V n (A+D) = (V n A) + D). Control: without D <= V the identity fails.
 3. The objective f(V) = sum_j c_j |V n F_j| - sum_k w_k |V:A_k| (c, w >= 0) is supermodular, and the two
    near-optimizer steps hold exactly: if A maximizes f overall and B maximizes f below D, then A n B maximizes f
    below D; if B' maximizes f above D, then A + B' maximizes f above D.
 4. The anchor block [[X, B, B],[B*, bI, 0],[B*, 0, bI]] is positive definite iff X - 2BB*/b > 0, so one b works
    uniformly on a compact set of (X, B) with X > 0 (Schur).
"""
import itertools, random
import numpy as np
random.seed(143); rng = np.random.default_rng(143)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1

def span(vs):
    S = {0}
    for v in vs:
        S |= {s ^ v for s in S}
    return frozenset(S)
def dim(S): return len(S).bit_length() - 1
def plus(A, B): return span(list(A) + list(B))
n = 4
subs = set()
for k in range(n + 1):
    for vs in itertools.combinations(range(1, 2**n), k):
        subs.add(span(vs))
subs = sorted(subs, key=lambda S: (dim(S), sorted(S)))
assert len(subs) == 67

# 1. Example 9.33 (pairs encoded as 8-bit vectors a | b<<4)
ok = True
for T in subs:
    for K in subs:
        if not K <= T: continue
        pre = frozenset(a | (b << 4) for a in T for b in T if (a ^ b) in K)
        KK = frozenset(a | (b << 4) for a in K for b in K)
        ok &= KK <= pre and dim(pre) == dim(T) + dim(K)
        # modulo K+K: classes of pre are exactly the diagonal classes (a+K, a+K)
        cls = {(frozenset(a ^ k for k in K), frozenset(b ^ k for k in K)) for v in pre for a, b in [(v & 15, v >> 4)]}
        ok &= all(x == y for x, y in cls) and len(cls) == len(T) // len(K)
report("Example 9.33: preimage of the identity graph has dim |T|+|K| and is the diagonal mod K+K (all K <= T in F_2^4)", ok)

# 2. loss identity
loss = lambda V, A: dim(V) - dim(V & A)
ok = True; ctrl = 0; cnt = 0
for V in subs:
    for D in subs:
        for A in random.sample(subs, 12):
            rhs = loss(D, A) + (dim(V) - dim(D)) - (dim(V & plus(A, D)) - dim(D))   # |D:A| + |(V/D):((A+D)/D)|
            if D <= V:
                cnt += 1
                ok &= loss(V, A) == rhs and (V & plus(A, D)) == plus(V & A, D)
            elif loss(V, A) != rhs:
                ctrl += 1
report("loss identity |V:A| = |D:A| + |(V/D):((A+D)/D)| for D <= V (%d triples); control without D <= V fails in %d"
       % (cnt, ctrl), ok and ctrl > 0)

# 3. supermodular objective and near-optimizer steps
ok_sm = True; ok_steps = True; trials = 0
for t in range(60):
    Fs = random.sample(subs, 3); As = random.sample(subs, 2)
    c = [random.randint(0, 5) for _ in Fs]; w = [random.randint(0, 5) for _ in As]
    shift = random.randint(-4, 4)
    f = lambda V: sum(cj * dim(V & F) for cj, F in zip(c, Fs)) - sum(wk * loss(V, A) for wk, A in zip(w, As)) + shift*dim(V)
    for _ in range(200):
        X, Y = random.sample(subs, 2)
        ok_sm &= f(X & Y) + f(plus(X, Y)) >= f(X) + f(Y)
    for D in random.sample(subs, 8):
        top = max(f(V) for V in subs)
        Aopt = [V for V in subs if f(V) == top]
        below = [V for V in subs if V <= D]; mb = max(f(V) for V in below)
        above = [V for V in subs if D <= V]; ma = max(f(V) for V in above)
        for A in Aopt:
            for B in [V for V in below if f(V) == mb]:
                ok_steps &= f(A & B) == mb
            for B in [V for V in above if f(V) == ma]:
                ok_steps &= f(plus(A, B)) == ma
        trials += 1
report("objective supermodular (12000 pairs); meet/join of optimizers stays optimal below/above D (%d cases)" % trials,
       ok_sm and ok_steps)

# 4. margin for the v, h anchors
ok = True
for t in range(500):
    m, d = rng.integers(1, 5), rng.integers(1, 4)
    A = rng.standard_normal((m, m)); X = A @ A.T + 0.2*np.eye(m); B = rng.standard_normal((m, d))
    b = rng.uniform(0.1, 50)
    M = np.block([[X, B, B], [B.T, b*np.eye(d), np.zeros((d, d))], [B.T, np.zeros((d, d)), b*np.eye(d)]])
    pdM = np.linalg.eigvalsh(M).min() > 1e-12
    pdS = np.linalg.eigvalsh(X - 2*B @ B.T/b).min() > 1e-12
    ok &= pdM == pdS
report("anchor block positive iff X - 2BB*/b > 0 (500 random cases), so a common large b exists on compact sets", ok)

print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
