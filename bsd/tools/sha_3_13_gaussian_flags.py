"""Round 179: Sha Def 3.20 / Lemma 3.22 / Example 3.23 (Gaussian family, reading flags)
and Def 13.3 (ray certificate) plus the W2 steps of its proof (p.350 and the score tests).

Model: a reading flag F[t] of a balanced reading t has pairing <F[x],F[y]> = I(x;y) and
squared distance H(x|y)+H(y|x) (natural logs), as Lemma 3.22 and Example 3.23 use.
Checks:
 1. Lemma 3.22 for independent balanced readings u,v,w (exact entropies by enumeration).
 2. Gram of the reading flags on one recoded apartment = (log 2) x Euclidean Gram of block indicators.
 3. Example 3.23: Gram of z,b,t=z+b,(z,b) is not PSD (no common Gaussian realization);
    control: drop t and it is PSD. Same over Z/4 with log 4.
 4. Def 13.3's constant: c = sqrt(log 2) (read from the PDF image) matches Def 3.20's norm;
    control c = log 2 gives the wrong norm for an indicator.
 5. Gaussian realization X_v = c<v,G>: score std c|v|, flag distance c|v-v'|, permutation test 0.
 6. Proof steps: W2^2(mixture, nu) <= average W2^2(mu_k, nu); (x-y)^2 <= 2 f^2 |x-y| on [-f^2,f^2];
    quantile coupling E|X-Y| = int |F-G|.
"""
import itertools, math, random
import numpy as np

random.seed(179); np.random.seed(179)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1

def H(labels):
    from collections import Counter
    n = len(labels); c = Counter(labels)
    return -sum(k/n*math.log(k/n) for k in c.values())
def I(x, y):
    return H(x) + H(y) - H(list(zip(x, y)))
def d2(x, y):
    hxy = H(list(zip(x, y)))
    return 2*hxy - H(x) - H(y)

L = math.log(2)
# 1. Lemma 3.22: blocks of sizes ku, kv, kw on 7 input bits, recoded by a random bijection
for trial in range(20):
    ku, kv, kw = random.randint(1,3), random.randint(1,2), random.randint(1,2)
    n = ku + kv + kw
    words = list(itertools.product([0,1], repeat=n))
    perm = words[:]; random.shuffle(perm)                  # random recoding of inputs
    rec = dict(zip(words, perm))
    u = [rec[w][:ku] for w in words]; v = [rec[w][ku:ku+kv] for w in words]
    w_ = [rec[w][ku+kv:] for w in words]
    uv = list(zip(u, v)); uw = list(zip(u, w_))
    ok = (abs(H(u) - ku*L) < 1e-12 and abs(I(uv, uw) - H(u)) < 1e-12
          and abs(d2(uv, uw) - (H(v) + H(w_))) < 1e-12
          and abs(H(uv) - (H(u) + H(v))) < 1e-12)   # norm of F[u,v] = F[u]+F[v] with orthogonal parts
    if not ok: break
check("Lemma 3.22 formulas on 20 random recodings", ok)

# 2. Gram of readings of unions of blocks = log2 * Euclidean Gram of indicators
n = 6
words = list(itertools.product([0,1], repeat=n))
subsets = [S for r in range(1, n+1) for S in itertools.combinations(range(n), r)]
samp = random.sample(subsets, 12)
reads = [[tuple(w[i] for i in S) for w in words] for S in samp]
G = np.array([[I(a, b) for b in reads] for a in reads])
E = np.array([[L*len(set(S) & set(T)) for T in samp] for S in samp])
check("MI Gram = log2 x indicator Gram (12 coordinate readings)", np.abs(G - E).max() < 1e-12)

# 3. Example 3.23
words = list(itertools.product([0,1], repeat=2))
z = [w[0] for w in words]; b = [w[1] for w in words]; t = [(w[0]+w[1]) % 2 for w in words]
zb = list(zip(z, b)); zt = list(zip(z, t))
check("Ex 3.23 same partition H(zb)=H(zt)=H(zb,zt)", abs(H(zb) - H(list(zip(zb, zt)))) < 1e-12)
check("Ex 3.23 <F[t],F[zb]> - <F[t],F[z]> = log 2", abs(I(t, zb) - I(t, z) - L) < 1e-12)
check("Ex 3.23 d(F[zb],F[z])^2 = log 2, d(F[b],F[t])^2 = 2log2",
      abs(d2(zb, z) - L) < 1e-12 and abs(d2(b, t) - 2*L) < 1e-12)
fam = [z, b, t, zb]
Gm = np.array([[I(x, y) for y in fam] for x in fam])
mn = np.linalg.eigvalsh(Gm).min()
check("Ex 3.23 Gram of z,b,t,(z,b) is NOT PSD (no common realization)", mn < -1e-9, f"min eig {mn:.4f}")
fam2 = [z, b, zb]
mn2 = np.linalg.eigvalsh(np.array([[I(x, y) for y in fam2] for x in fam2])).min()
check("control: without t the Gram is PSD", mn2 > -1e-12, f"min eig {mn2:.2e}")
words = list(itertools.product(range(4), repeat=2))
z = [w[0] for w in words]; b = [w[1] for w in words]; t = [(w[0]+w[1]) % 4 for w in words]
zb = list(zip(z, b))
check("Ex 3.23 over Z/4: log 2 replaced by log 4",
      abs(I(t, zb) - I(t, z) - math.log(4)) < 1e-12 and abs(d2(b, t) - 2*math.log(4)) < 1e-12)
mn4 = np.linalg.eigvalsh(np.array([[I(x, y) for y in [z, b, t, zb]] for x in [z, b, t, zb]])).min()
check("Z/4 Gram not PSD either", mn4 < -1e-9)

# 4. the constant in Def 13.3
for k in range(1, 6):
    v = np.ones(k)   # positive indicator of k positions: reading of k bits, H = k log 2
    ok_sqrt = abs((math.sqrt(L)*np.linalg.norm(v))**2 - k*L) < 1e-12
    ok_log = abs((L*np.linalg.norm(v))**2 - k*L) < 1e-12
    if not ok_sqrt or ok_log: break
check("c = sqrt(log2) gives ||F||^2 = H for indicators (Def 3.20); c = log 2 does not", ok_sqrt and not ok_log)

# 5. Gaussian realization
c = math.sqrt(L); m = 8; N = 400000
Gs = np.random.randn(N, m)
worst = 0
for _ in range(20):
    v = np.random.randint(-3, 4, m).astype(float); w = np.random.randint(-3, 4, m).astype(float)
    Xv, Xw = c*Gs@v, c*Gs@w
    worst = max(worst, abs(Xv.std() - c*np.linalg.norm(v))/max(1, c*np.linalg.norm(v)),
                abs(math.sqrt(np.mean((Xv-Xw)**2)) - c*np.linalg.norm(v-w))/max(1, c*np.linalg.norm(v-w)))
    p = np.random.permutation(m)
    perm_err = np.abs(c*Gs[:, p]@v[p] - Xv).max()
    if perm_err > 1e-9: break
check("Gaussian realization: std c|v|, distance c|v-v'| (MC rel err)", worst < 0.01, f"{worst:.4f}")
check("permutation test exactly 0", perm_err < 1e-9)

# 6a. W2^2 of a mixture with a fixed Gaussian target vs average of W2^2 (quantile formula)
from scipy.stats import norm
qs = (np.arange(200000) + 0.5)/200000
def w2sq(sample, sigma):
    xs = np.sort(sample); q = np.quantile(xs, qs); return np.mean((q - sigma*norm.ppf(qs))**2)
bad = 0; rev = 0
for _ in range(30):
    sig = random.uniform(0.5, 2)
    comps = [np.random.randn(5000)*random.uniform(0.3, 3) + random.uniform(-2, 2) for _ in range(4)]
    wts = np.random.dirichlet(np.ones(4))
    idx = np.random.choice(4, 20000, p=wts)
    mix = np.array([comps[i][random.randrange(5000)] for i in idx])
    lhs = w2sq(mix, sig); rhs = sum(wts[i]*w2sq(comps[i], sig) for i in range(4))
    bad += lhs > rhs*1.02 + 1e-3
    rev += lhs < rhs*0.98
check("W2^2(mixture, N) <= avg W2^2 (30 cases)", bad == 0, f"strict in {rev}/30 (reverse fails)")

# 6b. clipping inequality and quantile coupling
f = 3.0
xs = np.random.uniform(-f*f, f*f, 10000); ys = np.random.uniform(-f*f, f*f, 10000)
check("(x-y)^2 <= 2f^2|x-y| on [-f^2,f^2]", np.all((xs-ys)**2 <= 2*f*f*np.abs(xs-ys) + 1e-9))
a = np.sort(np.random.randn(4000)*1.3 + .2); bb = np.sort(np.random.standard_t(5, 4000))
grid = np.linspace(-15, 15, 300001)
Fa = np.searchsorted(a, grid, 'right')/4000; Fb = np.searchsorted(bb, grid, 'right')/4000
lhs = np.mean(np.abs(a - bb)); rhs = np.trapezoid(np.abs(Fa - Fb), grid)
check("quantile coupling E|X-Y| = int|F-G|", abs(lhs - rhs) < 1e-3, f"{lhs:.5f} vs {rhs:.5f}")

print("ALL PASS" if fails == 0 else f"{fails} FAIL")
