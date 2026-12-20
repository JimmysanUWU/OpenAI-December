"""Round 105: BSD Lemma 14.24 (collision of two actions) and its use of the packing theorem, Sections 14.5-14.6.

Checks, in classical (random variable) models and in Hilbert space:
  - the two call inequalities and monotonicity of the Gaussian call in the variance,
  - the near-additivity estimate (polarization step),
  - the integral identity  int e^s (u - a s - b)_+ ds = a e^{(u-b)/a}  and the resulting bound on (14.26),
    with the exponents in the paper's ranges,
  - the moment bound for the scores (resolved from the PDF: (sqrt(P)+1)/(2P^2)),
  - the conclusion distance (2 + 10/P) P/log N < P^-6/2 with log N = P^100 log 2,
  - 'returning to one word': the interchange bound and the midpoint walk, in R^m with commuting
    coordinate isometries,
  - a Gaussian sanity check that the hypothesis of the packing theorem with H = P is what a family
    with e^{P/2} classes of tiny diameter satisfies, while N independent endpoints need H >= log N.
"""
import math, random
import numpy as np
rng = np.random.default_rng(105); random.seed(105)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

# ---- call inequalities ----
good1 = good2 = True
for _ in range(500):
    U, V, W = rng.normal(size=(3, 4000))*rng.uniform(.2, 2, size=(3, 1))
    s, t = rng.normal(size=2)
    C = lambda A, B, x: np.maximum(A - B - x, 0).mean()
    good1 &= C(U, W, s + t) <= C(U, V, s) + C(V, W, t) + 1e-12
    k = 4
    Us = rng.normal(size=(k, 3000)); Vs = rng.normal(size=(k, 3000))
    good2 &= C(Us.max(0), Vs.max(0), s) <= sum(C(Us[i], Vs[i], s) for i in range(k)) + 1e-12
check(good1, "call: C_{s+t}(U, W) <= C_s(U, V) + C_t(V, W) (500 random triples)")
check(good2, "call: C_s(join U_i, join V_i) <= sum_i C_s(U_i, V_i) (500 random families)")
Z = rng.normal(size=400000)
vals = [np.maximum(sig*Z - .7, 0).mean() for sig in (.1, .5, 1, 2, 4)]
check(all(a < b for a, b in zip(vals, vals[1:])), "the call of a centered Gaussian increases with its variance (convexity)")

# ---- near additivity (polarization) ----
good = True
for _ in range(300):
    m = 6
    X = rng.normal(size=m)                      # sum of minimizers
    # K_b with pairing <K_b, X> >= |X|^2: K_b = X + Y with <Y, X> >= 0
    Y = rng.normal(size=m); Y -= min(0, Y @ X)/(X @ X)*X
    Kb = X + Y
    good &= (Kb - X) @ (Kb - X) <= Kb @ Kb - X @ X + 1e-9
    Sstar, dn = random.uniform(1, 5), random.uniform(0, .3)
    ts = rng.uniform(.1, 2, size=5); c2 = random.uniform(.5, 2)
    b2 = (ts**2).sum()*c2
    # |K_b|^2 <= S* |b|^2 and sum t^2 |K_c|^2 >= (S* - dn^2)|b|^2 give the bound dn^2 |b|^2
    good &= Sstar*b2 - (Sstar - dn**2)*b2 <= dn**2*b2 + 1e-9
check(good, "near additivity: <K_b, X> >= |X|^2 gives d(K_b, X)^2 <= |K_b|^2 - |X|^2 <= (S* - (S* - delta_n^2))|b|^2")

# ---- integral identity and the bound on (14.26) ----
good = True
for _ in range(20):
    u, a, b = random.uniform(-2, 2), random.uniform(.05, 2), random.uniform(-2, 2)
    s0 = (u - b)/a
    xs = np.linspace(s0 - 60, s0, 400001)
    val = np.trapezoid(np.exp(xs)*np.maximum(u - a*xs - b, 0), xs)
    good &= abs(val - a*math.exp((u - b)/a)) < 1e-6*a*math.exp((u - b)/a) + 1e-9
check(good, "int e^s (u - a s - b)_+ ds = a e^{(u-b)/a} (20 random cases); with a = 1, b = 0 this is E e^X = int e^s E(X - s)_+ ds")
# with s1 = (1-g)s - g log N and s2 = g s + g log N, the two Gaussian calls integrate to the stated exponentials
good = True
zh, wh = np.polynomial.hermite_e.hermegauss(80); wh = wh/wh.sum()      # quadrature for a standard normal
for _ in range(10):
    L0, g, eps, lN = random.uniform(.1, 3), random.uniform(.05, .3), random.uniform(.01, .2), random.uniform(.5, 3)
    # first term: for each Gaussian value u, integrate e^s (u - s1(s))_+ over s numerically, then average over u
    def inner(u, a, b):
        s0 = (u - b)/a; xs = np.linspace(s0 - 80, s0, 200001)
        return np.trapezoid(np.exp(xs)*np.maximum(u - a*xs - b, 0), xs)
    I1 = sum(w*inner((1 + eps)*math.sqrt(L0)*z, 1 - g, -g*lN) for z, w in zip(zh[::4], wh[::4]))/wh[::4].sum()
    F1 = (1 - g)*math.exp(g*lN/(1 - g) + (1 + eps)**2*L0/(2*(1 - g)**2))
    I2 = math.exp(lN)*sum(w*inner(eps*math.sqrt(L0)*z, g, g*lN) for z, w in zip(zh[::4], wh[::4]))/wh[::4].sum()
    F2 = g*math.exp(eps**2*L0/(2*g**2))
    good &= abs(I1/F1 - 1) < .02 and abs(I2/F2 - 1) < .02
check(good, "the shift g log N in s2 cancels the factor N, and the two terms integrate to (1-g)exp(g logN/(1-g) + (1+eps)^2 L0/(2(1-g)^2)) and g exp(eps^2 L0/(2g^2)) (numerical integration in s, Gauss-Hermite in Z)")
good = True
for lP in (math.log(1e2), math.log(1e4), 30.0):
    P = math.exp(lP)
    lg, le, lN, lL0 = -6000*lP, -12000*lP, 100*lP + math.log(math.log(2)), 3000*lP
    ex1 = math.exp(lg + lN)/(1 - math.exp(lg)) + math.exp(lL0)/2*((1 + math.exp(le))**2/(1 - math.exp(lg))**2 - 1) if lP < 1 else None
    # in logs: g logN ~ P^-5900, (g + eps) L0 ~ P^-3000, eps^2 L0/g^2 ~ P^-9000
    t1 = lg + lN; t2 = math.log(2) + lg + lL0; t3 = 2*le + lL0 - 2*lg
    good &= max(t1, t2) <= -2999*lP + 2 and t3 <= -9000*lP + 1e-9
    # total <= e^{L0/2 + P}: (1-g)e^{P/2 + L0/2 + tiny} + g e^{tiny} <= e^{P + L0/2} needs only e^{P/2} margin
    good &= P/2 + 1e-6 < P
check(good, "exponents: first exceeds P/2 + L0/2 by O(P^-3000), second is O(P^-9000) (gamma = P^-6000, eps = P^-12000, L0 <= P^3000, log N = P^100 log 2); the e^{P/2} classes leave a margin e^{P/2}")
# moment bound (read from the PDF image of page 857: exponent (sqrt(P)+1)/(2P^2))
check(all(2*math.exp((math.sqrt(P) + 1)/(2*P*P)) < 3 for P in (4, 10, 1e3, 1e6)), "E e^{|U|/P} <= 2 E e^{U/P} = 2e^{sigma^2/(2P^2)} <= 2e^{(sqrt P + 1)/(2P^2)} < 3 (variance of the basic array entries <= sqrt P + 1)")
check(2*math.exp((math.sqrt(100) + 1)**2/(2*100)) > 3, "control: the misreading (sqrt P + 1)^2/(2P) of the extracted text would give > 3 (resolved from the PDF)")
good = all(math.log(2 + 10/math.exp(lP)) + lP - (100*lP + math.log(math.log(2))) < -6*lP - math.log(2) for lP in (math.log(10), math.log(1e3), 100.0))
check(good, "conclusion: (2 + 10/P) P/log N < P^-6/2 with log N = P^100 log 2")

# ---- returning to one word ----
good_int = good_walk = good_pick = True
for trial in range(300):
    m = 6
    D = rng.uniform(.5, 2, size=m)                  # the action h_j: translation by D_j e_j (commuting isometries)
    shift = np.zeros(m)
    for j in range(m): shift[j] = rng.normal()*0.1
    A = rng.normal(size=m)
    D0 = np.linalg.norm(shift)                       # displacement of the full product on K ~ A
    # midpoint walk: V <- midpoint(V, h_j V); track max over subsets of remaining positions
    hv = shift
    V = A.copy(); disps = []
    import itertools
    def mx(V, rem):
        best = 0
        for k in range(len(rem) + 1):
            for I in itertools.combinations(rem, k):
                best = max(best, np.sum((A - (V + hv[list(I)].sum() * 0 + sum((hv[i]*np.eye(m)[i] for i in I), np.zeros(m))))**2))
        return best
    rem = list(range(m))
    cur = mx(V, rem)
    for j in range(m):
        d = np.linalg.norm(hv[j]*np.eye(m)[j])
        V = V + hv[j]*np.eye(m)[j]/2
        rem = rem[1:]
        new = mx(V, rem)
        good_walk &= new <= cur - d*d/4 + 1e-9
        disps.append(d); cur = new
    tot = sum(d*d for d in disps)
    init = max(np.sum(sum((hv[i]*np.eye(m)[i] for i in I), np.zeros(m))**2) for k in range(m + 1) for I in itertools.combinations(range(m), k))
    good_walk &= tot <= 4*init + 1e-9
    # pick: sum d_j^2 <= 36 D0^2 = 36 P^-12 sum c_j^2 forces some d_j <= 6 P^-6 c_j
    c = rng.uniform(.1, 2, size=m); P = 10.0
    d = rng.uniform(0, 1, size=m); d *= math.sqrt(36*P**-12*(c**2).sum()/(d**2).sum())*random.uniform(.5, 1)
    good_pick &= any(d[j] <= 6*P**-6*c[j] for j in range(m))
# interchange: d(s g s X, X) <= d(sX, X) + d(gX, X) + d(X, sX) for isometries g, s
for _ in range(300):
    m = 5
    Q, _ = np.linalg.qr(rng.normal(size=(m, m)))
    sperm = np.eye(m)[rng.permutation(m)]
    X = rng.normal(size=m)
    g = lambda v: Q @ v
    lhs = np.linalg.norm(sperm.T @ g(sperm @ X) - X)
    rhs = 2*np.linalg.norm(sperm @ X - X) + np.linalg.norm(g(X) - X)
    good_int &= lhs <= rhs + 1e-9
check(good_walk, "midpoint walk: each step lowers the maximum over subsets by at least d(V, h_j V)^2/4, so sum d_j^2 <= 4 x initial max (<= 36 D0^2 when the initial max is <= 9D0^2) (300 runs in R^6)")
check(good_pick, "sum_j d_j^2 <= 36 P^-12 sum_j c_j^2 forces d_j <= 6 P^-6 c_j for some j, and 6P^-6 <= P^-4")
check(good_int, "interchange: an isometry s within 2r of the identity on X changes the displacement of g by at most 4r (conjugation, 300 random isometries)")
check(3 == 0.5 + 2 + 0.5, "initial max <= (D0/2 + 2D0 + D0/2)^2 = 9 D0^2")

# ---- Gaussian sanity check: what the hypothesis with H = P allows ----
# K representatives at distance 1 from the root, N endpoints within eps of them
K, N, eps = 8, 400, 1e-3
nsamp = 200000
R = rng.normal(size=(K, nsamp))
lab = rng.integers(0, K, size=N)
def excess(w, X):
    m = (w*X).max(0)
    return math.log(np.mean(np.exp(m - m.max()))) + m.max() - w*w/2
ws = np.linspace(.2, 4, 12)
ex_classes = max(excess(w, R) for w in ws)
check(ex_classes <= math.log(K) + .05, f"Gaussian model: K = {K} classes give sup_w [log E e^(w max) - w^2/2] = {ex_classes:.3f} (Monte Carlo), within 0.05 of log K = {math.log(K):.3f} (the union bound gives <= log K exactly); endpoints within eps add O(eps), so H ~ log K suffices and two endpoints share a class once N > K")
Rind = rng.normal(size=(64, nsamp))
ex_ind = max(excess(w, Rind) for w in ws)
check(ex_ind > .8*math.log(64) - .5, f"control: 64 independent endpoints need H about log N (sup excess {ex_ind:.2f} vs log 64 = {math.log(64):.2f}), so H = P << log N is not available to independent endpoints (no proves-too-much)")
print("ALL PASS" if ok_all else "SOME FAIL")
