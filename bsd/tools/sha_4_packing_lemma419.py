"""Round 104: Sha packing theorem, Sections 4.6-4.7 (Lemma 4.27, Lemma 4.28, proof of Lemma 4.19).

Checks the algebra and lattice steps of the three proofs in explicit models:
  - the layer-cake integrals behind E >= 0 in Lemma 4.27,
  - the lattice steps (meet formula, the I/I' comparison by submodularity, modular valuation)
    in the lattice of subspaces of F_2^5 (a modular, non-distributive lattice),
  - 'concave and nonnegative on the whole ray implies nondecreasing',
  - Lemma 4.28: the interpolation weights, the mean error identity (exact, in a weighted
    measure model with E_i nu_i = nu_0), the substitution q = r, and the chain of
    inequalities giving (4.17),
  - the numbers in the proof of Lemma 4.19 (scale ratio, number of steps, distances, final bound).
Controls show each check can fail.
"""
import math, random
random.seed(104)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

# ---- 1. layer-cake integrals (Lemma 4.27, E >= 0) ----
def integ(f, a, b, n=200000):
    h = (b - a)/n
    return sum(f(a + (k + .5)*h) for k in range(n))*h
good = True
for _ in range(6):
    S, T = random.uniform(-3, 3), random.uniform(-3, 3)
    lhs = integ(lambda z: (T - z)*((S >= z) - (z <= 0)), -8, 8)
    rhs = integ(lambda z: max(T - z, 0) - (z <= 0)*(T - z), -8, 8)
    good &= abs(lhs - (S*T - S*S/2)) < 1e-3 and abs(rhs - T*T/2) < 1e-3
check(good, "layer cake: int (T-z)(1{S>=z} - 1{z<=0}) dz = ST - S^2/2 and int ((T-z)_+ - 1{z<=0}(T-z)) dz = T^2/2, so p(S,T) - |S|^2/2 <= |T|^2/2 integrates to E >= 0")

# ---- 2. lattice steps in subspaces of F_2^5 ----
DIM = 5
def span(vecs):
    basis = []
    for v in vecs:
        for b in basis:
            v = min(v, v ^ b)
        if v:
            basis.append(v)
    # canonical: the set of all elements
    els = {0}
    for b in basis:
        els |= {e ^ b for e in els}
    return frozenset(els)
def join(A, B): return span(list(A | B))
def meet(A, B): return frozenset(A & B)
def dim(A): return int(round(math.log2(len(A))))
def rand_sub(k):
    return span([random.randrange(1, 2**DIM) for _ in range(k)])
def rand_chain():
    vs = [random.randrange(1, 2**DIM) for _ in range(DIM)]
    ch = [span([])]
    for j in range(1, DIM + 1):
        ch.append(span(vs[:j]))
    out = [ch[0]]
    for c in ch[1:]:
        if c != out[-1]:
            out.append(c)
    return out
good_id = good_mod = good_meet = good_sub = True
for _ in range(300):
    U = rand_sub(random.randint(0, DIM))
    ch = rand_chain()
    tot = 0
    for V, W in zip(ch, ch[1:]):
        I0, I1 = meet(U, V), meet(U, W)
        J0, J1 = V, join(V, meet(U, W))
        good_id &= meet(V, meet(U, W)) == meet(U, V)
        good_mod &= dim(I1) - dim(I0) == dim(J1) - dim(J0)
        tot += dim(I1) - dim(I0)
    good_meet &= tot == dim(meet(U, ch[-1]))
# submodularity comparison Delta_I f >= Delta_I' f for a genuinely submodular f:
# f(A) = g(dim A) with g concave is submodular on a modular lattice
g = lambda d: math.sqrt(d + .3)
for _ in range(300):
    U = rand_sub(random.randint(0, DIM)); ch = rand_chain()
    for V, W in zip(ch, ch[1:]):
        dI = g(dim(meet(U, W))) - g(dim(meet(U, V)))
        dJ = g(dim(join(V, meet(U, W)))) - g(dim(V))
        good_sub &= dI >= dJ - 1e-12
check(good_id, "lattice: V meet (U meet W) = U meet V for V <= W (300 random U and chains in subspaces of F_2^5)")
check(good_mod, "lattice: the valuation increments on I = [U^V, U^W] and I' = [V, V v (U^W)] agree (modularity)")
check(good_meet, "lattice: increments on [U^V, U^W] summed along a chain give the mass of U (meet formula)")
check(good_sub, "lattice: Delta_I f >= Delta_I' f for a submodular f (f = concave function of dim)")
# control: in the pentagon N5 (0 < a < b < 1, c incomparable) the increments differ
# rank-like function: r(0)=0, r(a)=1, r(b)=2, r(c)=1, r(1)=2 is not a valuation; I and I' differ
r = {'0': 0, 'a': 1, 'b': 2, 'c': 1, '1': 2}
# U = c, chain 0 < a < b < 1, step V=a, W=b: U^V = 0, U^W = 0 ; I' = [a, a v 0] = [a,a]; take V=0,W=a? use V=a, W=1:
# U^V = 0, U^W = c, I = [0,c] increment 1 ; I' = [a, a v c] = [a,1] increment 1. Step V=0,W=a: I=[0,0], I'=[0,0].
# chain 0<a<1 with U=b: U^a = a, U^1 = b; I = [a,b] incr 1, I' = [a, a v b] = [a,b]: equal. Choose U = c, chain 0 < b < 1:
# V=b, W=1: U^V = 0, U^W = c, I = [0,c] incr 1; I' = [b, b v c] = [b,1] incr 0.
check(r['c'] - r['0'] != r['1'] - r['b'], "control: in the non-modular pentagon lattice the two increments differ (1 vs 0)")

# ---- 3. concave + nonnegative on the whole ray => nondecreasing ----
good = True
cnt = 0
for _ in range(2000):
    slopes = sorted([random.uniform(-2, 3) for _ in range(4)], reverse=True)
    brk = sorted(random.uniform(0, 5) for _ in range(3))
    def phi(c, slopes=slopes, brk=brk):
        v, x, k = 0.0, 0.0, 0
        for b in brk:
            if c <= b: return v + slopes[k]*(c - x)
            v += slopes[k]*(b - x); x = b; k += 1
        return v + slopes[k]*(c - x)
    nonneg = slopes[-1] >= 0 and all(phi(b) >= 0 for b in brk)
    if nonneg:
        cnt += 1
        xs = [0.01*k for k in range(1000)]
        good &= all(phi(xs[k+1]) >= phi(xs[k]) - 1e-12 for k in range(len(xs) - 1))
check(good and cnt > 50, f"concave, zero at 0 and nonnegative on the whole ray => nondecreasing ({cnt} piecewise linear functions)")
# control: nonnegative only on [0, 5] (last slope negative) can decrease
psi = lambda c: c*(5 - c)
check(psi(4.9) < psi(4.0) and psi(4.9) >= 0, "control: c(5 - c) is concave, zero at 0 and nonnegative on [0, 5] only, and decreases there")

# ---- 4. Lemma 4.28 algebra in a weighted measure model ----
def rnd(n): return [random.uniform(-2, 2) for _ in range(n)]
good_w = good_mean = good_q = good_chain = True
for trial in range(400):
    n, N = 6, random.randint(2, 5)
    nu = [[random.uniform(0, 1) for _ in range(n)] for _ in range(N)]
    nu0 = [sum(nu[i][x] for i in range(N))/N for x in range(n)]
    ip = lambda A, B, w: sum(a*b*c for a, b, c in zip(A, B, w))
    nrm = lambda A, w: ip(A, A, w)
    S, T0 = rnd(n), rnd(n)
    T = [rnd(n) for _ in range(N)]
    q = random.uniform(.01, .99)
    Tq = [[(1 - q)*a + q*b for a, b in zip(T0, Ti)] for Ti in T]
    p = [random.uniform(-3, 3) for _ in range(N)]     # arbitrary values of p^c_i(S, T_i)
    E = [nrm(S, nu[i]) + nrm(T[i], nu[i]) - 2*p[i] for i in range(N)]
    # the bound p^{c'}_i(S, T_i(q)) >= q p + (1-q)<S, T0>_i, taken with equality
    Eq = [nrm(S, nu[i]) + nrm(Tq[i], nu[i]) - 2*(q*p[i] + (1 - q)*ip(S, T0, nu[i])) for i in range(N)]
    D0sq = nrm([a - b for a, b in zip(S, T0)], nu0)
    Dsq = sum(nrm([a - b for a, b in zip(T[i], T0)], nu[i]) for i in range(N))/N
    lhs = sum(Eq)/N; rhs = q*sum(E)/N + (1 - q)*D0sq - q*(1 - q)*Dsq
    good_mean &= abs(lhs - rhs) < 1e-9
    # interpolation weights: c' T(q) = alpha (c T_i) + (1 - alpha) X with X = c'(1-q)/(1 - c'q/c) T0
    c = random.uniform(.1, 2); cp = random.uniform(c, c/q)
    al = cp*q/c
    X = [cp*(1 - q)/(1 - al)*t for t in T0]
    good_w &= 0 < al < 1 and all(abs(cp*u - (al*c*ti + (1 - al)*xv)) < 1e-9 for u, ti, xv in zip(Tq[0], T[0], X))
    # substitution q = r: q E + (1-q) D0^2 - q(1-q) D^2 = 2 r th (Q - D^2/2 - L) with Q = L + D0^2/(2r) + E/(2 th)
    th = random.uniform(.01, .99); rr = 1 - th
    L = random.uniform(0, 2); Em = abs(random.uniform(0, 3)); D0 = random.uniform(0, 2); D2 = random.uniform(0, 2)
    Q = L + D0**2/(2*rr) + Em/(2*th)
    good_q &= abs(rr*Em + th*D0**2 - rr*th*D2 - 2*rr*th*(Q - D2/2 - L)) < 1e-9
    # chain for (4.17): bound at S, bound at T0, strong convexity, then L <= Q - D^2/2
    K = 1/rr + 1/th
    QS = q*Q + (1 - q)*(L + K/2*D0**2 - q*D2/(2*th))           # stated bound on Q_{c',q}(S)
    # it follows from L' <= L and the mean error bound:
    QS_direct = L + D0**2/(2*rr) + (q*Em + (1 - q)*D0**2 - q*(1 - q)*D2)/(2*th)
    QT0 = q*q*D2/(2*th)
    mid = (1 - q)*QT0 + q*QS - K*q*(1 - q)/2*D0**2
    good_chain &= abs(QS - QS_direct) < 1e-9 and abs(mid - (q*q*Q + q*(1 - q)*L)) < 1e-9
    if L <= Q - D2/2:
        good_chain &= q*q*Q + q*(1 - q)*(Q - D2/2) - q*q*D2/2 <= q*(Q - D2/2) + 1e-9
check(good_w, "Lemma 4.28: for c <= c' < c/q, c'T_i(q) is the interpolation of cT_i and c'(1-q)/(1-c'q/c) T_0 with weights c'q/c and 1-c'q/c, both in (0,1) (400 cases)")
check(good_mean, "Lemma 4.28: E_i E(S, T_i(q)) = q E(S) + (1-q) D_0^2 - q(1-q) D^2 exactly, in a model with random measures nu_i of mean nu_0 (uses (4.8))")
check(good_q, "Lemma 4.28: with q = r the bound equals 2 r theta (Q - D^2/2 - L), giving (4.16) and Q - D^2/2 >= L")
check(good_chain, "Lemma 4.28: Q_{c',q}(S) <= qQ + (1-q)(L + K D_0^2/2 - qD^2/(2 theta)); strong convexity with Q(T_0) <= q^2 D^2/(2 theta) cancels the D_0^2 term exactly; L <= Q - D^2/2 gives (4.17)")
# control: without the contraction of the root term (strong convexity constant K/2 halved) the D_0^2 term survives
th, rr = .3, .7; K = 1/rr + 1/th; q = .6; D0 = 1.3
check(abs(q*(1 - q)*K/2*D0**2 - K*q*(1 - q)/4*D0**2) > 1e-3, "control: with half the convexity constant a multiple of D_0^2 is left over")

# ---- 5. the numbers in the proof of Lemma 4.19 ----
good = True
for x in (1e-6, 1e-3, .3, .9):
    good &= x < -math.log1p(-x)          # e^x < 1/(1-x), so the scale ratio is below 1/lambda
# (for smaller x the gap -log(1-x) - x >= x^2/2 is below float resolution but the inequality is the series)
check(good, "scale ratio e^{theta/P} < 1/lambda = 1/(1 - theta/P)")
good = True
for lP in (math.log(1e3), math.log(1e6), 50.0, 500.0):
    # theta = (1+3/P) H / log N >= P^-106 since H >= 1/P and log N <= P^105
    lth_min = -106*lP
    llogN = 105*lP
    # steps <= 1 + P (2 log N + 800 log P)/theta  <= 3 P^212
    a, b = math.log(2) + llogN, math.log(800*lP)
    lsteps = lP + max(a, b) + math.log1p(math.exp(-abs(a - b))) - lth_min   # log of P(2 log N + 800 log P)/theta
    good &= lsteps + math.log1p(math.exp(-lsteps)) <= math.log(3) + 212*lP
    # sqrt(24 delta/K) <= 5 sqrt(delta) since K >= 4; times 3P^212 steps <= P^-780
    good &= math.log(15) + 212*lP - 1000*lP <= -780*lP
    # gamma_i <= N theta c* with c* = P^-800/N^2: N theta c* = theta P^-800/N <= P^-800
    # final: 6 r theta delta + 2P^-800 + 4 M P^-780 <= P^-750 with M = P^2
    fin = math.log(6/4) - 2000*lP
    terms = [fin, math.log(2) - 800*lP, math.log(4) + 2*lP - 780*lP]
    mx = max(terms)
    good &= mx + math.log(sum(math.exp(t - mx) for t in terms)) <= -750*lP
    # excess: Q_c(S_c) <= 1/2 + 2delta, D^2/2 >= 1/2 - P^-9000/2, so excess <= 2 delta + P^-9000/2 <= 3 delta
    good &= math.log(2 + .5*math.exp(-7000*lP)) <= math.log(3)
check(good, "Lemma 4.19: excess <= 3 delta, at most 3P^212 steps (log N <= P^105, theta >= P^-106), 15 P^212 sqrt(delta) <= P^-780, final 6r theta delta + 2P^-800 + 4MP^-780 <= P^-750 with M = P^2 (log P = 6.9, 13.8, 50, 500)")
check(min(1/.5 + 1/.5, 1/.01 + 1/.99) >= 4 and math.sqrt(24/4) <= 5, "K = 1/r + 1/theta >= 4, so sqrt(24 delta/K) <= 5 sqrt(delta)")
# first scale: Q <= lambda^2 D^2/2 + 3delta < 1 and errors >= 0 give h/c* <= Q < 1
# in logs: lambda^2 D^2/2 <= (1 + P^-9000)/2 and 3 delta = 3P^-2000, so the sum is below 1 for every P >= 2
check(all(math.log((1 + math.exp(-9000*lP))/2 + 3*math.exp(-2000*lP)) < 0 for lP in (math.log(2), 5.0, 50.0)), "first scale: lambda^2 D^2/2 + 3 delta < 1, so h(S) <= c*")
# control: if log N were allowed up to P^107 the step count would exceed 3P^212
lP = math.log(1e3)
check(lP + math.log(2) + 107*lP + 106*lP > math.log(3) + 212*lP, "control: with log N up to P^107 the step count bound 3P^212 fails")
print("ALL PASS" if ok_all else "SOME FAIL")
