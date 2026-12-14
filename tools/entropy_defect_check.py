"""Round 104: AC sec D3-D4 (entropy, parallel splitting, defects, calculus of defects, shear test). numpy only."""
import numpy as np
from itertools import permutations
rng = np.random.default_rng(104)
ok = True
def rep(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info)
def dH(z, w): return np.arccosh(1 + abs(z - w)**2 / (2*z.imag*w.imag))

def dAxis(z, s):                                               # stable d(z, i e^s): A = (|z|^2 e^-s + e^s)/(2 Im z)
    lA = np.logaddexp(2*np.log(abs(z)) - s, s) - np.log(2*z.imag)
    return lA + np.log1p(np.sqrt(max(0.0, -np.expm1(-2*lA))))
# Model target: H^2 x R. The flat F = (imaginary axis) x R; c0 = (i, 0).
def dX(p, q): return np.sqrt(dH(p[0], q[0])**2 + (p[1] - q[1])**2)
def dRay(p, v, t): return np.sqrt(dAxis(p[0], t*v[0])**2 + (p[1] - t*v[1])**2)   # d(p, r_v(t))
def flat(v, t): return (1j*np.exp(t*v[0]), t*v[1])          # ray of velocity v in F from c0

# 1. Parallel splitting (D2): line = R factor with speed sqrt(L); shift a+s moves the R coordinate by s sqrt(L)
L = 1.7; bad = 0
for _ in range(500):
    a = (complex(rng.normal(), np.exp(rng.normal())), rng.normal()); b = (complex(rng.normal(), np.exp(rng.normal())), rng.normal())
    s = rng.normal(); ell = lambda p: np.sqrt(L)*p[1]
    lhs = dX((a[0], a[1] + s*np.sqrt(L)), b)**2; rhs = dX(a, b)**2 + 2*s*(ell(a) - ell(b)) + L*s*s
    bad += abs(lhs - rhs) > 1e-9*(1 + abs(rhs))
rep("1 parallel splitting d(a+s,b)^2 = d(a,b)^2 + 2s(l(a)-l(b)) + L s^2", bad == 0)

# 2. v -> (d(x, r_v(t))^2 - t^2|v|^2)/(2t) is convex for each t; the limit is subadditive and positively homogeneous
bad = 0
for _ in range(300):
    x = (complex(rng.normal(), np.exp(rng.normal())), rng.normal()); v, w = rng.normal(size=(2, 2)); th = rng.uniform()
    t = rng.uniform(0.5, 20)
    F = lambda u: (dRay(x, u, t)**2 - t*t*(u @ u)) / (2*t)
    bad += F(th*v + (1-th)*w) > th*F(v) + (1-th)*F(w) + 1e-8
rep("2a correction term makes the ray function convex in the velocity", bad == 0, f"violations {bad}")
def h(x, v):                                                   # closed-form limit on H^2 x R
    a, b = v; z = x[0]
    beta = -np.log(z.imag) if a > 0 else np.log(abs(z)**2 / z.imag)
    return abs(a)*beta - b*x[1]
bad = 0; worst = 0.0
for _ in range(300):
    x = (complex(rng.normal(), np.exp(rng.normal())), rng.normal()); v, w = rng.normal(size=(2, 2)); c = rng.uniform(0.1, 5)
    bad += h(x, v + w) > h(x, v) + h(x, w) + 1e-9 or abs(h(x, c*v) - c*h(x, v)) > 1e-9
    u = v; T = 1e4                # finite-t value approaches the closed form
    worst = max(worst, abs((dRay(x, u, T)**2 - T*T*(u @ u))/(2*T) - h(x, u)))
rep("2b limit subadditive and positively homogeneous; finite t=1e4 matches closed form", bad == 0 and worst < 1e-2, f"violations {bad}, max gap {worst:.1e}")

# 3. Ray comparison: d(p,g(s))^2 <= d(p,g(0))^2 + s^2 L + 2s(h_p - h_g(0)) along a ray of speed sqrt(L) in H^2
bad = 0
for _ in range(500):
    Lr = rng.uniform(.2, 3); p = complex(rng.normal(), np.exp(rng.normal()))
    g = lambda t: 1j*np.exp(t*np.sqrt(Lr))                     # geodesic ray up the imaginary axis, speed sqrt(L)
    hb = lambda q, T=1e5: (dAxis(q, T*np.sqrt(Lr))**2 - T*T*Lr) / (2*T)
    s = rng.uniform(0, 3)
    bad += dH(p, g(s))**2 > dH(p, g(0))**2 + s*s*Lr + 2*s*(hb(p) - hb(g(0))) + 1e-6
rep("3 ray comparison inequality (H^2)", bad == 0, f"violations {bad}")

# 4. Shear-test bookkeeping: d(p,g(0))^2 = s^2 L, h_p = h_end + e, h_g(0) = h_end + s L  =>  bound 2 s e
for s, Lv, e in [(0.7, 1.3, 0.2), (2.0, 0.5, 1.1)]:
    rhs = s*s*Lv + s*s*Lv + 2*s*((0.0 + e) - (0.0 + s*Lv))
    rep(f"4 shear test right side equals 2 s e (s={s})", abs(rhs - 2*s*e) < 1e-12)

# 5. Anchor order in the classical model: c_k = uniform law on the subgroup 2^k Z_16 (entropy (4-k) log 2)
def Hs(p): p = p[p > 1e-300]; return -np.sum(p*np.log(p))
def unif_sub(k): q = np.zeros(16); q[::2**k] = 1/(16 >> k); return q
okk = True; ctrl = False
for ks in range(5):
    for kt in range(5):
        x, y = unif_sub(kt), unif_sub(ks)
        diff = np.array([sum(x[i]*y[(j + i) % 16] for i in range(16)) for j in range(16)])   # law of Y - X
        D = Hs(diff) - Hs(y)
        t, s_ = 4 - kt, 4 - ks   # entropy levels of x, y; with temperature = -level (Shannon h = -t H at t < 0) this is D(c_a,c_b) = L max(a-b,0), L = log 2
        okk &= abs(D - np.log(2)*max(t - s_, 0)) < 1e-12
        ctrl |= abs(D - np.log(2)*abs(t - s_)) > 1e-6  # the symmetric formula fails
rep("5 anchor defects D(c_t,c_s) = L max(t-s,0) (subgroup laws on Z_16); |t-s| control fails", okk and ctrl)

# 6. Classical model of the entropy axioms: h = Shannon entropy of independent laws on cyclic groups
def H(p): p = p[p > 1e-300]; return -np.sum(p*np.log(p))
def law_of(dist_list, fn, n_out):
    """law of fn(labels) for independent labels with given laws (small groups, exact)."""
    out = np.zeros(n_out); sizes = [len(d) for d in dist_list]
    for idx in np.ndindex(*sizes):
        pr = np.prod([d[i] for d, i in zip(dist_list, idx)]); out[fn(*idx)] += pr
    return out
def rand_law(n): return rng.dirichlet(np.ones(n)*rng.uniform(0.2, 2))
bad_nonneg = bad_diff = bad_comp = bad_row = bad_col = 0
for _ in range(300):
    nx, ny, nz = 8, 4, 2                                         # Z8 -> Z4 -> Z2 by reduction (homomorphisms)
    fm = lambda a: a % ny; gm = lambda b: b % nz
    x, y, z = rand_law(nx), rand_law(ny), rand_law(nz)
    e = lambda src, tgt, n_t, hom: H(law_of([src, tgt], lambda a, b: (b - hom(a)) % n_t, n_t)) - H(tgt)
    ef, eg, egf = e(x, y, ny, fm), e(y, z, nz, gm), e(x, z, nz, lambda a: gm(fm(a)))
    bad_nonneg += min(ef, eg, egf) < -1e-12
    bad_comp += egf > ef + eg + 1e-12
    # like groups: D(y,x) - D(x,y) = l(y) - l(x) with l = -H
    x2, y2 = rand_law(4), rand_law(4)
    Dyx = e(x2, y2, 4, lambda a: a); Dxy = e(y2, x2, 4, lambda a: a)
    bad_diff += abs((Dyx - Dxy) - (H(x2) - H(y2))) > 1e-12
    # row map from a product X1 x X2 -> Z: defect <= sum of component defects
    a1, a2, zz = rand_law(4), rand_law(4), rand_law(4)
    erow = H(law_of([a1, a2, zz], lambda i, j, k: (k - i - 2*j) % 4, 4)) - H(zz)
    bad_row += erow > e(a1, zz, 4, lambda i: i) + e(a2, zz, 4, lambda j: 2*j % 4) + 1e-12
    # column map X -> Y1 x Y2: defect on the product target <= sum
    xs, b1, b2 = rand_law(4), rand_law(4), rand_law(2)
    ecol = H(law_of([xs, b1, b2], lambda i, j, k: ((j - i) % 4)*2 + (k - i) % 2, 8)) - H(b1) - H(b2)
    bad_col += ecol > e(xs, b1, 4, lambda i: i) + e(xs, b2, 2, lambda i: i % 2) + 1e-12
rep("6a defects are nonnegative on products", bad_nonneg == 0)
rep("6b D(y,x) - D(x,y) = l(y) - l(x)", bad_diff == 0)
rep("6c composition subadditive", bad_comp == 0)
rep("6d row map: defect <= sum of components", bad_row == 0)
rep("6e column map: defect <= sum of components", bad_col == 0)
# 6f control: without the product hypothesis (correlated X, Y) the defect can be negative
J = np.zeros((4, 4)); J[np.arange(4), np.arange(4)] = 0.25           # Y = X exactly
neg = H(np.array([1.0])) - H(J.sum(0))                                # H(Y - X) = 0 < H(Y)
rep("6f control: correlated state has negative 'defect'", neg < 0)

# 7. Centralizer of A_n in S_n is trivial (n = 5, 6), used in the first control rule
def compose(p, q): return tuple(p[i] for i in q)
okc = True
for n in (5, 6):
    c3 = tuple([1, 2, 0] + list(range(3, n))); cyc = tuple(list(range(1, n)) + [0]) if n % 2 == 1 else tuple([0] + list(range(2, n)) + [1])
    cent = [p for p in permutations(range(n)) if compose(p, c3) == compose(c3, p) and compose(p, cyc) == compose(cyc, p)]
    okc &= cent == [tuple(range(n))]
cent1 = [p for p in permutations(range(5)) if compose(p, (1, 2, 0, 3, 4)) == compose((1, 2, 0, 3, 4), p)]
rep("7 control: one 3-cycle alone has nontrivial centralizer", len(cent1) > 1, f"size {len(cent1)}")
rep("7 centralizer of the alternating group's generators is trivial (n=5,6)", okc)
print("ALL PASS" if ok else "SOME FAIL")
