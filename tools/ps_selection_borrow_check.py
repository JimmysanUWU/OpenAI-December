"""Round 151: PS section 8.5 (sec:limits, TeX L7294-7885), simultaneous selection and realization.

Checks, each with a control:
1. Quotient readings (L7660-7690): for X a finite abelian L-group, K <= X, Q = X/K with a
   cyclic decomposition and lifts by least nonnegative representatives, the X-law difference
   and the product-law difference of any pair differ by -sum eps_i d_i x_i with eps in {0,1}^m,
   so each statistic determines the other up to 2^m values; exhaustive on small groups.
   Control: lifting with representatives in [-d, 2d) needs more than 2^m corrections.
2. Generator counts: every subgroup and quotient of a finite abelian L-group needs at most as
   many generators as the group (d(H), d(X/H) <= d(X)), exhaustive on small groups; so m is
   bounded by the wire count, as the paper says.
3. Lemma lem:limits-phase in a finite model: deterministic 'typewriter' success sets of
   measure c; at a fixed angle a string with many ones has every prefix realized at late
   indices. Control: bits with Pr(X_Bj = 1) = 1 - 1/J for every j but no index with all J
   levels at once, so 'success at every level' cannot be asked, only infinitely many.
4. The weak-* null-set step: where f_{B,D} = 0 for all B >= N, the limit integrates to 0.
5. Markov twice: the probability that the exceptional fraction of private angles exceeds tau
   is at most (sum of failure bounds)/tau^2 (simulation), and in the realization step
   sum RMS^2/zeta^2 < 1/4 leaves a good set of measure > 3/4, which meets the row-success
   set of measure >= 1 - tau_k in positive measure.
Pure Python plus numpy.
"""
import itertools, math, random
import numpy as np
random.seed(151); rng = np.random.default_rng(151)
results = []
def report(name, ok, detail=""):
    results.append(ok); print(("PASS" if ok else "FAIL"), name, detail)

def group(mods):
    return list(itertools.product(*[range(n) for n in mods]))
def add(a, b, mods): return tuple((x+y) % n for x, y, n in zip(a, b, mods))
def neg(a, mods): return tuple((-x) % n for x, n in zip(a, mods))
def sub(a, b, mods): return add(a, neg(b, mods), mods)
def mul(c, a, mods): return tuple((c*x) % n for x, n in zip(a, mods))
def span(gens, mods):
    S = {tuple(0 for _ in mods)}; frontier = list(S)
    while frontier:
        new = []
        for s in frontier:
            for g in gens:
                t = add(s, g, mods)
                if t not in S: S.add(t); new.append(t)
        frontier = new
    return S
def order(a, mods):
    z = tuple(0 for _ in mods); k = 1; s = a
    while s != z: s = add(s, a, mods); k += 1
    return k

def quotient_decomp(X, K, mods):
    """Cosets of K; find q_1..q_m (as elements of X) with orders d_i in Q such that
    prod Z/d_i -> Q is a bijection, with m minimal."""
    Kset = set(K)
    rep = {}
    for x in X:
        key = min(add(x, k, mods) for k in K)
        rep[x] = key
    cos = sorted(set(rep.values()))
    def qord(x):
        k = 1; s = x
        while rep[s] != rep[tuple(0 for _ in mods)]: s = add(s, x, mods); k += 1
        return k
    for m in range(0, 4):
        for gens in itertools.combinations(cos, m):
            ds = [qord(g) for g in gens]
            if math.prod(ds) != len(cos): continue
            img = set()
            for cs in itertools.product(*[range(d) for d in ds]):
                s = tuple(0 for _ in mods)
                for c, g in zip(cs, gens): s = add(s, mul(c, g, mods), mods)
                img.add(rep[s])
            if len(img) == len(cos): return list(gens), ds, rep
    return None

def borrow_test(mods, K, lift_mode="least"):
    X = group(mods)
    dec = quotient_decomp(X, K, mods)
    gens, ds, rep = dec
    m = len(gens)
    # coordinates of each coset
    coord = {}
    for cs in itertools.product(*[range(d) for d in ds]):
        s = tuple(0 for _ in mods)
        for c, g in zip(cs, gens): s = add(s, mul(c, g, mods), mods)
        coord[rep[s]] = cs
    def phi(x):
        cs = coord[rep[x]]
        if lift_mode == "least":
            cl = cs
        else:  # shifted representatives in [-d, 2d), chosen by a fixed hash of x
            cl = tuple(c + d*((hash(x) + i) % 3 - 1) for i, (c, d) in enumerate(zip(cs, ds)))
        s = tuple(0 for _ in mods)
        for c, g in zip(cl, gens): s = add(s, mul(c % (10**6), g, mods), mods) if c >= 0 else add(s, neg(mul(-c, g, mods), mods), mods)
        k = sub(x, s, mods)
        return cs, k, cl
    corrections = set(); fibre = {}
    for x in X:
        for y in X:
            cx, kx, lx = phi(x); cy, ky, ly = phi(y)
            prod_diff = (tuple((a-b) % d for a, b, d in zip(cx, cy, ds)), sub(kx, ky, mods))
            cz, kz, lz = phi(sub(x, y, mods))
            corr = sub(kz, prod_diff[1], mods)
            corrections.add(corr)
            fibre.setdefault(sub(x, y, mods), set()).add(prod_diff)
    allowed = set()
    for eps in itertools.product((0, 1), repeat=m):
        s = tuple(0 for _ in mods)
        for e, d, g in zip(eps, ds, gens):
            if e: s = sub(s, mul(d, g, mods), mods)
        allowed.add(s)
    return m, corrections, allowed, max(len(v) for v in fibre.values())

ok = True; ctrl = 0; cases = 0; nonsplit = 0
for mods in [(4,), (8,), (4, 2), (8, 2), (4, 4), (9,), (9, 3), (8, 4), (2, 2, 2), (4, 2, 2)]:
    X = group(mods)
    seen = set()
    for _ in range(12):
        g = [random.choice(X) for _ in range(random.randint(1, 2))]
        K = sorted(span(g, mods))
        if tuple(K) in seen or len(K) in (1, len(X)): continue
        seen.add(tuple(K)); cases += 1
        m, corr, allowed, fib = borrow_test(mods, K)
        if not (corr <= allowed and len(allowed) <= 2**m and fib <= 2**m): ok = False
        if len(allowed) > 1:          # non-split: some d_i x_i is nonzero in K
            nonsplit += 1
            m2, corr2, allowed2, fib2 = borrow_test(mods, K, "shifted")
            if not (corr2 <= allowed2): ctrl += 1
report("1 quotient readings: one borrow per cyclic coordinate, statistics agree up to 2^m", ok, "%d (group, kernel) cases" % cases)
report("1b control: lifts outside [0,d) can need corrections outside the 2^m set", ctrl > 0, "in %d of %d non-split cases" % (ctrl, nonsplit))

# 2. generator counts of subgroups and quotients
def d_of(H, mods, L):
    # minimal number of generators of a finite abelian L-group H: log_L |H / L H|
    LH = {mul(L, h, mods) for h in H}
    LH = span(list(LH), mods) if LH else {tuple(0 for _ in mods)}
    return round(math.log(len(H) / len(LH), L))
ok = True; n = 0
for mods, L in [((4, 2), 2), ((8, 4), 2), ((4, 2, 2), 2), ((9, 3), 3), ((8, 2, 2), 2), ((27, 3), 3)]:
    X = group(mods); dX = d_of(X, mods, L)
    for _ in range(40):
        H = sorted(span([random.choice(X) for _ in range(random.randint(1, 3))], mods))
        n += 1
        if d_of(H, mods, L) > dX: ok = False
        # quotient: d(X/H) = log_L |X / (H + L X)|
        HLX = span(H + [mul(L, x, mods) for x in X], mods)
        if round(math.log(len(X)/len(HLX), L)) > dX: ok = False
report("2 subgroups and quotients of an abelian L-group need no more generators", ok, "%d subgroups" % n)

# 3. lem:limits-phase, finite model
c = 0.3; J = 12
alpha = [math.sqrt(p) % 1 for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)]
def bits(theta, B): return [int(((theta - B*alpha[j]) % 1) < c) for j in range(J)]
ok = True; ones_min = J
for _ in range(20):
    theta = random.random()
    late = range(10**5, 2*10**5)
    table = [tuple(bits(theta, B)) for B in late]
    prefixes = set()
    for t in table:
        for l in range(J+1): prefixes.add(t[:l])
    s = ()
    for l in range(J):   # extend greedily preferring a one, staying realized at late indices
        s = s + (1,) if s + (1,) in prefixes else s + (0,)
    ones_min = min(ones_min, sum(s))
    if not all(s[:l] in prefixes for l in range(J+1)): ok = False
# control: every level succeeds with probability 1 - 1/J, never all at once
allone = any(all(j % J != B % J for j in range(J)) for B in range(10**4))
freq = [np.mean([j % J != B % J for B in range(10**4)]) for j in range(J)]
report("3 fixed angle: a string with many ones has every prefix realized at late indices", ok and ones_min >= J//2,
       "fewest ones over 20 angles: %d of %d" % (ones_min, J))
report("3b control: each level succeeds with probability %.3f but no index succeeds at all levels" % min(freq), not allone)

# 4. weak-* null-set step (finite Theta, Cesaro limits stand in for the weak-* limit)
ok = True
for _ in range(200):
    T = 50; Bmax = 400; N = random.randint(50, 300)
    f = rng.uniform(0, 1, size=(Bmax, T)) * (rng.uniform(size=(Bmax, T)) < 0.5)
    E = rng.uniform(size=T) < 0.3
    f[N:, E] = 0.0
    lim = f[N:].mean(axis=0)
    if np.any(lim[E] != 0) or not np.all(lim >= 0): ok = False
report("4 where the kernels vanish eventually, the limit vanishes", ok)

# 5. Markov twice and the realization measure count
ok = True; worst = 0
for _ in range(300):
    T = random.randint(1, 20); tau = random.uniform(0.05, 0.5); A = 2000
    b = rng.uniform(0, tau**2/T, size=T)
    trials = 400; exceed = 0
    for _t in range(trials):
        # each test fails on a random set of angles whose expected measure is b_t/tau (first Markov)
        fail = np.zeros(A, bool)
        for bt in b:
            p = min(1.0, bt/tau * rng.uniform(0, 2))
            fail |= rng.uniform(size=A) < p
        if fail.mean() > tau: exceed += 1
    est = exceed/trials; bound = b.sum()/tau**2
    worst = max(worst, est - bound)
    if est > bound + 0.05: ok = False
for _ in range(2000):
    k = random.randint(1, 10); zeta = rng.uniform(0.1, 1)
    rms = rng.uniform(size=k); rms *= math.sqrt(0.24)*zeta/np.sqrt(np.sum(rms**2))
    errs = np.abs(rng.normal(size=(k, 4000))) * (rms[:, None] / np.sqrt(np.mean(rng.normal(size=(1, 4000))**2)))
    good = np.all(errs <= zeta, axis=0).mean()
    tau_k = random.uniform(0, 0.25)
    if not (good > 0.75 - 0.02 and good + (1 - tau_k) - 1 > 0): ok = False
report("5 Markov twice; good phases > 3/4 meet row successes in positive measure", ok, "worst excess of frequency over bound %.3f" % worst)

print("ALL PASS" if all(results) else "SOME FAIL", "(%d checks)" % len(results))
