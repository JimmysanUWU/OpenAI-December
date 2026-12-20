"""Round 170: Sha §7.3.8 (imported by BSD as [34, Section 7.3.8], 5 times): hinges, squared excess, and Lemma 7.35
(quantiles of score differences along a chain of flags), on the non-distributive lattice of subspaces of F_2^n.

Flags: chains of subspaces with decreasing scores; pair laws by inclusion-exclusion on |X_i n Y_j|; lengths
normalized to total mass one. Only pairwise laws are used along the chain, as in the lemma.
Checks:
 1. hinge H(X,Y;b) = int (x - y - b)_+ dmu = int r(X[t+b] | Y[t]) dt; triangle H(X,Y;b+b') <= H(X,Z;b) + H(Z,Y;b');
    the directed triangle inequality r(A|C) <= r(A|B) + r(B|C) behind it (exhaustive over F_2^3 triples).
 2. S_b(X,Y) = int (|x-y| - b)_+^2 dmu = 2 int_0^inf (H(X,Y;b+s) + H(Y,X;b+s)) ds; sqrt S_{b+b'}(X,Y) <= sqrt S_b(X,Z) + sqrt S_b'(Z,Y).
 3. duality reflects the pair law: the dual flags (annihilators, negated scores) have pair law (-x, -y).
 4. the quantile formula int_0^t q_D = min_b (E[(D - b)_+] + t b), against direct sorting.
 5. Lemma 7.35 on random chains X_0..X_n (n = 2..5 links) in F_2^3 and F_2^4 with random durations: int_0^t Q <= sum a_i int_0^t q_i
    for t on a grid, equality at t = 1, and sum a_i int (q_i - Q)^2 <= sum d(X_{i-1},X_i)^2/a_i - d(X_0,X_n)^2.
    Control: with ascending quantiles in place of descending ones the first inequality fails.
"""
import itertools, random
import numpy as np
random.seed(170); rng = np.random.default_rng(170)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)
def basis(vecs):
    out = []
    for v in vecs:
        for b in out: v = min(v, v ^ b)
        if v: out.append(v)
    return out
def dim(U): return len(basis(list(U)))
def span(U):
    S = {0}
    for v in basis(list(U)): S |= {s ^ v for s in S}
    return frozenset(S)
def plus(U, W): return span(list(U) + list(W))
def r(A, B): return dim(plus(A, B)) - dim(B)
def rand_flag(n):
    vs = [random.getrandbits(n) for _ in range(n + 3)]; ch = []; cur = []
    for v in vs:
        nb = basis(cur + [v])
        if len(nb) > len(cur) and random.random() < 0.8: cur = nb; ch.append(span(cur))
    full = span([1 << i for i in range(n)])
    if not ch or ch[-1] != full: ch.append(full)
    sc = sorted(rng.normal(0, 2, len(ch)), reverse=True)
    return list(zip(ch, sc))
def cut(X, t):
    best = frozenset({0})
    for C, s in X:
        if s > t: best = C
    return best
def pairlaw(X, Y, n):
    out = []
    for i in range(len(X)):
        for j in range(len(Y)):
            def c(a, b): return dim(X[a][0] & Y[b][0]) if a >= 0 and b >= 0 else 0
            m = c(i, j) - c(i - 1, j) - c(i, j - 1) + c(i - 1, j - 1)
            assert m >= 0
            if m: out.append((X[i][1], Y[j][1], m/n))
    return out
def integrate(fn, pts):
    pts = sorted(set(pts)); return sum(fn((a + b)/2)*(b - a) for a, b in zip(pts, pts[1:]))
def H(X, Y, b, n): return sum(m*max(x - y - b, 0) for x, y, m in pairlaw(X, Y, n))
def H_cut(X, Y, b, n):
    pts = [s for _, s in Y] + [s - b for _, s in X] + [-50, 50]
    return integrate(lambda t: r(cut(X, t + b), cut(Y, t)), pts)/n
def S(X, Y, b, n): return sum(m*max(abs(x - y) - b, 0)**2 for x, y, m in pairlaw(X, Y, n))
def d2(X, Y, n): return S(X, Y, 0, n)

ok1 = True
L3 = list({span(c) for c in itertools.product(range(8), repeat=3)})
for A in L3:
    for B in L3:
        for C in L3:
            ok1 &= r(A, C) <= r(A, B) + r(B, C)
for _ in range(400):
    n = random.randint(2, 4); X, Y, Z = rand_flag(n), rand_flag(n), rand_flag(n)
    b, bp = rng.normal(0, 1.5, 2)
    ok1 &= abs(H(X, Y, b, n) - H_cut(X, Y, b, n)) < 1e-9
    ok1 &= H(X, Y, b + bp, n) <= H(X, Z, b, n) + H(Z, Y, bp, n) + 1e-9
report("hinges: H = int r(X[t+b] | Y[t]) dt, hinge triangle inequality, directed triangle (exhaustive over F_2^3)", ok1)

ok2 = True
for _ in range(300):
    n = random.randint(2, 4); X, Y, Z = rand_flag(n), rand_flag(n), rand_flag(n)
    b, bp = rng.uniform(0, 2, 2)
    ss = np.linspace(0, 30, 301)
    integ = 2*np.trapezoid([H(X, Y, b + s, n) + H(Y, X, b + s, n) for s in ss], ss)
    ok2 &= abs(S(X, Y, b, n) - integ) < 1e-2*(1 + S(X, Y, b, n))
    ok2 &= np.sqrt(S(X, Y, b + bp, n)) <= np.sqrt(S(X, Z, b, n)) + np.sqrt(S(Z, Y, bp, n)) + 1e-9
report("S_b = 2 int (H + H) ds; sqrt S triangle inequality with added thresholds", ok2)

ok3 = True
def perp(U, n): return frozenset(x for x in range(2**n) if all(bin(x & u).count("1") % 2 == 0 for u in U))
def dual(X, n):
    # cuts of the dual at score -s_i: annihilator of the cut with scores strictly greater than s_i
    out = []
    ch = [C for C, _ in X]; sc = [s for _, s in X]
    for i in range(len(X) - 1, -1, -1):
        prev = ch[i - 1] if i > 0 else frozenset({0})
        out.append((perp(prev, n), -sc[i]))
    return out
for _ in range(200):
    n = random.randint(2, 4); X, Y = rand_flag(n), rand_flag(n)
    a = sorted((round(x, 9), round(y, 9), round(m, 9)) for x, y, m in pairlaw(X, Y, n))
    b = sorted((round(-x, 9), round(-y, 9), round(m, 9)) for x, y, m in pairlaw(dual(X, n), dual(Y, n), n))
    ok3 &= a == b
report("duality reflects the pair law (x, y) -> (-x, -y)", ok3)

def desc_int(vals, probs, t):
    order = np.argsort(-vals); v, p = vals[order], probs[order]; acc = 0.0; tot = 0.0
    for vi, pi in zip(v, p):
        take = min(pi, t - acc)
        if take <= 0: break
        tot += take*vi; acc += take
    return tot
def asc_int(vals, probs, t): return desc_int(-vals, probs, t)*-1
def min_formula(vals, probs, t):
    cands = list(vals) + [vals.min() - 1, vals.max() + 1]
    return min(float(np.sum(probs*np.maximum(vals - b, 0))) + t*b for b in cands)
ok4 = True
for _ in range(2000):
    k = random.randint(1, 6); vals = rng.normal(0, 2, k); probs = rng.dirichlet(np.ones(k)); t = rng.uniform(0, 1)
    ok4 &= abs(desc_int(vals, probs, t) - min_formula(vals, probs, t)) < 1e-9
report("int_0^t q_D = min_b (E(D - b)_+ + t b)", ok4)

ok5 = True; ctrl = 0; cases = 0; slack_min = 1e9
for _ in range(400):
    n = random.choice([3, 4]); L = random.randint(2, 5)
    chain = [rand_flag(n) for _ in range(L + 1)]
    a = rng.dirichlet(np.ones(L))
    pl0 = pairlaw(chain[0], chain[-1], n)
    Qv = np.array([x - y for x, y, _ in pl0]); Qp = np.array([m for *_, m in pl0])
    links = []
    for i in range(L):
        pl = pairlaw(chain[i], chain[i + 1], n)
        links.append((np.array([(x - y)/a[i] for x, y, _ in pl]), np.array([m for *_, m in pl])))
    for t in np.linspace(0, 1, 21):
        lhs = desc_int(Qv, Qp, t); rhs = sum(a[i]*desc_int(v, p, t) for i, (v, p) in enumerate(links))
        ok5 &= lhs <= rhs + 1e-9
        ctrl += asc_int(Qv, Qp, t) > sum(a[i]*asc_int(v, p, t) for i, (v, p) in enumerate(links)) + 1e-9
    ok5 &= abs(desc_int(Qv, Qp, 1) - sum(a[i]*desc_int(v, p, 1) for i, (v, p) in enumerate(links))) < 1e-9
    # second inequality: sum a_i int (q_i - Q)^2 on a fine grid of the unit interval
    grid = (np.arange(4000) + 0.5)/4000
    def qfun(v, p):
        order = np.argsort(-v); cum = np.cumsum(p[order]); idx = np.searchsorted(cum, grid, side="left")
        return v[order][np.minimum(idx, len(v) - 1)]
    Qg = qfun(Qv, Qp)
    lhs2 = sum(a[i]*np.mean((qfun(v, p) - Qg)**2) for i, (v, p) in enumerate(links))
    rhs2 = sum(d2(chain[i], chain[i + 1], n)/a[i] for i in range(L)) - d2(chain[0], chain[-1], n)
    ok5 &= lhs2 <= rhs2 + 1e-2*(1 + rhs2); slack_min = min(slack_min, rhs2 - lhs2)
    cases += 1
report("Lemma 7.35: int_0^t Q <= sum a_i int_0^t q_i (equality at 1) and the energy inequality (%d chains, min slack %.3f)" % (cases, slack_min), ok5)
report("control: ascending quantiles break the first inequality (%d of %d checks)" % (ctrl, 21*cases), ctrl > 0)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
