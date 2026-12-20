"""Round 188: Sha Prop 15.21 (optimization over nested cuts), the leakage part of the score
B(X) = -e^24 h(X) - e^21 sum_f |(X + fX)/X| on subspace lattices over F_2 (all subspaces of F_2^4,
and random ones in F_2^6).
Checks:
 1. X -> -|(X + fX)/X| is supermodular (leakage submodular), vanishes at 0 and at the whole space,
    and is <= 0 (so B <= 0 with equality on the whole object, h aside).
 2. Additive on external direct sums: leak_{f1+f2}(X1 + X2) = leak_{f1}(X1) + leak_{f2}(X2).
 3. Splitting: for f acting blockwise on a word A + B, leak(pr_A X) + leak(X cap B) <= leak(X),
    so the split score is at least the original. Control: f mixing the blocks breaks it.
 4. Invariance under a shear g that intertwines f (g f = f g): leak(gX) = leak(X); a shear that does
    not intertwine changes it (control).
The height term h and the score D are not modelled.
"""
import itertools, random
random.seed(188)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1

def span(vecs):
    S = {0}
    for v in vecs: S |= {s ^ v for s in S}
    return frozenset(S)
def dim(S): return len(S).bit_length() - 1
def all_subspaces(n):
    seen = set()
    for d in range(n + 1):
        for basis in itertools.combinations(range(1, 2**n), d):
            S = span(basis)
            if dim(S) == d: seen.add(S)
    return list(seen)
def apply(M, v, n):   # M: list of n column bitmasks
    r = 0
    for i in range(n):
        if (v >> i) & 1: r ^= M[i]
    return r
def image(M, S, n): return frozenset(apply(M, v, n) for v in S)
def leak(M, S, n): return dim(span(list(S) + list(image(M, S, n)))) - dim(S)
def rand_map(n): return [random.randrange(2**n) for _ in range(n)]

n = 4; subs = all_subspaces(n)
ok1 = True
for _ in range(15):
    fs = [rand_map(n) for _ in range(random.randint(1, 3))]
    L = {S: sum(leak(f, S, n) for f in fs) for S in subs}
    for X in subs:
        ok1 &= L[X] >= 0
        for Y in subs:
            J = span(list(X) + list(Y)); M_ = X & Y
            ok1 &= L[J] + L[M_] <= L[X] + L[Y]
    ok1 &= L[frozenset({0})] == 0 and L[frozenset(range(2**n))] == 0
check(f"leakage submodular, >= 0, zero at 0 and whole (all {len(subs)} subspaces of F_2^4, 15 lists)", ok1)

# 2. direct sums: F_2^2 + F_2^2
ok2 = True
for _ in range(200):
    f1, f2 = rand_map(2), rand_map(2)
    f = [f2[0], f2[1], f1[0] << 2, f1[1] << 2]     # block diagonal: low 2 bits = second block
    X1 = span(random.sample(range(1, 4), random.randint(0, 2))); X2 = span(random.sample(range(1, 4), random.randint(0, 2)))
    X = span([x << 2 for x in X1] + list(X2))
    ok2 &= leak(f, X, 4) == leak(f1, X1, 2) + leak(f2, X2, 2)
check("additive on direct sums", ok2)

# 3. splitting along A (high bits) + B (low bits)
ok3 = True; bad = 0; N3 = 0
for k in (2, 3):
    n6 = 2*k; mA = ((1 << k) - 1) << k
    for _ in range(300):
        fA, fB = rand_map(k), rand_map(k)
        f = [fB[i] for i in range(k)] + [fA[i] << k for i in range(k)]
        g = rand_map(n6)                         # a map mixing the blocks (control)
        X = span(random.sample(range(1, 2**n6), random.randint(0, n6)))
        pa = frozenset(v & mA for v in X); kb = frozenset(v for v in X if v & mA == 0)
        ok3 &= leak(f, pa, n6) + leak(f, kb, n6) <= leak(f, X, n6)
        bad += leak(g, pa, n6) + leak(g, kb, n6) > leak(g, X, n6); N3 += 1
check("splitting into projection and kernel never increases leakage (blockwise f)", ok3)
check("control: a block-mixing map can increase it", bad > 0, f"{bad}/{N3}")

# 4. shears
ok4 = True; ctrl4 = 0
for _ in range(300):
    # f = diag(a, a) on A + A (two copies of the same tape), shear g = [[1, 1], [0, 1]] intertwines it
    a = rand_map(2)
    f = [a[0], a[1], a[0] << 2, a[1] << 2]
    g = [1, 2, (1 << 2) | 1, (2 << 2) | 2]       # the low copy gets the high copy added
    X = span(random.sample(range(1, 16), random.randint(0, 4)))
    gX = image(g, X, 4)
    ok4 &= leak(f, gX, 4) == leak(f, X, 4)
    b = rand_map(2)
    f2 = [a[0], a[1], b[0] << 2, b[1] << 2]      # different endomorphisms on the two copies
    ctrl4 += leak(f2, gX, 4) != leak(f2, X, 4)
check("shear by the identity between copies of the same tape preserves the score", ok4)
check("control: if the endomorphism lists differ, the shear changes it", ctrl4 > 0, f"{ctrl4}/300")

print("ALL PASS" if fails == 0 else f"{fails} FAIL")
