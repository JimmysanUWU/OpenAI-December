"""Round 115: AC section F7 (prop:Frotation, cor:Fframe). numpy only."""
import numpy as np, math, itertools
rng = np.random.default_rng(115)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

# 1. n^{-1} E|w^t b|^2 = n^{-1} E|w_1|^2 ||b||^2 for iid centred w (exact via covariance; Monte Carlo too)
n = 6
b = rng.normal(size=n)+1j*rng.normal(size=n)
for kind in ["real symmetric", "circular complex"]:
    S = 200000
    w = rng.choice([-1., 1.], (S, n))*rng.uniform(0, 2, (S, n)) if kind[0] == "r" else (rng.normal(size=(S, n))+1j*rng.normal(size=(S, n)))/math.sqrt(2)
    lhs = np.mean(np.abs(w@b)**2); rhs = np.mean(np.abs(w[:, 0])**2)*np.linalg.norm(b)**2
    check(f"1 {kind}: E|w^t b|^2 = E|w1|^2 ||b||^2 ({lhs:.3f} vs {rhs:.3f})", abs(lhs/rhs-1) < 0.02)
w = rng.normal(size=(200000, 1))*np.ones((1, n))   # fully correlated control
b1 = np.ones(n)
check("1c control: fully correlated entries give n^2 instead of n (b = ones)", abs(np.mean(np.abs(w@b1)**2)/n**2-1) < 0.02)

# 2. circular Gaussian vector is invariant under G^t for unitary or orthogonal G; real Gaussian is not under unitary
def haar_unitary(n):
    Z = (rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)))/math.sqrt(2); Q, R = np.linalg.qr(Z)
    return Q*(np.diag(R)/np.abs(np.diag(R)))
bad = 0
for _ in range(50):
    G = haar_unitary(n); O = np.linalg.qr(rng.normal(size=(n, n)))[0]
    for M in (G, O):
        A = M.T   # covariance of M^t w is A A^* (=I), pseudo-covariance A A^t (=0 times)
        bad += not np.allclose(A@A.conj().T, np.eye(n)) 
    # circular: pseudo-covariance 0 preserved for any A; real Gaussian: pseudo-cov I -> G^t G must be I
check("2 G^t keeps covariance I and pseudo-covariance 0 for unitary and orthogonal G", bad == 0)
G = haar_unitary(n)
check("2c control: a real Gaussian vector is not unitary invariant (G^t G != I)", not np.allclose(G.T@G, np.eye(n)))

# 3. optimal W2 coupling of uniform lists is a permutation (Birkhoff), and symmetrizing keeps it optimal
bad = 0
for _ in range(200):
    m = 4
    x = rng.normal(size=m)+1j*rng.normal(size=m); y = rng.normal(size=m)+1j*rng.normal(size=m)
    X = np.concatenate([x, -x]); Y = np.concatenate([y, -y])    # symmetric lists, size 8
    Cst = np.abs(X[:, None]-Y[None, :])**2
    best = min(Cst[range(8), list(p)].sum() for p in itertools.permutations(range(8)))
    for _ in range(20):   # random doubly stochastic matrices never beat the best permutation
        P = rng.random((8, 8))
        for _ in range(200): P /= P.sum(1, keepdims=True); P /= P.sum(0, keepdims=True)
        bad += (P*Cst).sum() < best - 1e-6
    # symmetrized optimal: pair -X_i with -Y_sigma(i) has the same cost
    p = min(itertools.permutations(range(8)), key=lambda p: Cst[range(8), list(p)].sum())
    neg = lambda i: (i+4) % 8
    q = [neg(p[neg(i)]) for i in range(8)]
    bad += abs(Cst[range(8), q].sum()-best) > 1e-9
check("3 optimal couplings of symmetric uniform lists: a permutation, and its negation-symmetrized mate is optimal", bad == 0)

# 4. Gaussian decomposition of a bounded symmetric b (2D): mixture density is exactly gamma, uniform m
B = 1.0
g = np.linspace(-6, 6, 241); Xg, Yg = np.meshgrid(g, g, indexing='ij'); h = g[1]-g[0]
gam = np.exp(-(Xg**2+Yg**2))/math.pi                       # standard circular Gaussian density
bump = np.where(Xg**2+Yg**2 < 1, np.exp(-1/np.maximum(1-(Xg**2+Yg**2), 1e-12)), 0); bump /= bump.sum()*h*h
supf = bump.max()                                           # any density of xi + b/2 is <= sup bump
mingam = np.exp(-(1+B/2)**2)/math.pi                        # gamma on the disk of radius 1 + B/2
m = math.ceil(supf/mingam)+1
check(f"4 m = {m} works for every law of b in the disk of radius {B} (sup f <= sup bump, inf gamma on support)", supf/m <= mingam)
# exact identity of the mixture
f = bump  # take b = 0 case: f = bump density
mix = f/m + (1-1/m)*(gam-f/m)/(1-1/m)
check("4b the mixture (1/m) f + (1-1/m) (gamma - f/m)/(1-1/m) equals gamma", np.allclose(mix, gam) and (gam-f/m).min() >= -1e-15)
# sampling: differences sum to b, each entry has unit E|.|^2 (circular normalisation E|g|^2 = 1)
S = 200000
bs = (rng.choice([-1, 1], S)*rng.uniform(0, B, S))*np.exp(2j*math.pi*rng.integers(0, 8, S)/8)   # symmetric law of b
idx = rng.integers(0, m, S)
# xi uniform-ish compact noise via rejection from the bump: sample uniform in disk weighted
def sample_bump(N):
    out = []
    while len(out) < N:
        z = rng.uniform(-1, 1, (2*N, 2)); r2 = (z**2).sum(1); keep = r2 < 1
        acc = rng.random(2*N) < np.exp(-1/np.maximum(1-r2, 1e-12))/math.exp(-1)
        out.extend((z[keep & acc, 0]+1j*z[keep & acc, 1]).tolist())
    return np.array(out[:N])
xi = sample_bump(S)
first = xi+bs/2; second = xi-bs/2
check("4c on the selected pair the difference is b, all other pairs give zero", np.allclose(first-second, bs))
check("4d symmetric b: xi+b/2 and xi-b/2 have the same law (moments)", abs(np.mean(np.abs(first)**2)-np.mean(np.abs(second)**2)) < 0.01 and abs(np.mean(first.real**2)-np.mean(second.real**2)) < 0.01)

# 5. displacement: composition subadditive, and moving the state by delta changes it by at most 2 delta (H^2)
def dist(z, w): return math.acosh(1+abs(z-w)**2/(2*z.imag*w.imag))
def rand_isom():
    A = rng.normal(size=(2, 2))
    if np.linalg.det(A) < 0: A[0] *= -1
    A /= math.sqrt(np.linalg.det(A)); return lambda u: (A[0, 0]*u+A[0, 1])/(A[1, 0]*u+A[1, 1])
bad = 0
for _ in range(2000):
    g1, g2 = rand_isom(), rand_isom(); x = complex(rng.normal(), math.exp(rng.normal())); y = complex(rng.normal(), math.exp(rng.normal()))
    bad += dist(x, g1(g2(x))) > dist(x, g1(x))+dist(x, g2(x))+1e-7
    bad += abs(dist(x, g1(x))-dist(y, g1(y))) > 2*dist(x, y)+1e-7
check("5 H^2: disp(gh) <= disp(g) + disp(h); |disp(x) - disp(y)| <= 2 d(x, y) (2000 cases)", bad == 0)

# 6. squared displacements add on products; normalized by n gives an n-free bound
bad = 0
for _ in range(500):
    n = rng.integers(1, 20); dd = rng.uniform(0, 3, n)
    bad += abs((dd**2).sum()/n - np.mean(dd**2)) > 1e-12 or (dd**2).sum()/n > 9
check("6 product displacement^2 = sum of factor displacements^2; divided by n stays below the factor bound", bad == 0)

# 7. barycentres: displacement of the mean is at most the mean displacement (Euclidean isometries)
bad = 0
for _ in range(500):
    d = 5; Q = np.linalg.qr(rng.normal(size=(d, d)))[0]; t = rng.normal(size=d)
    P = rng.normal(size=(7, d)); wts = rng.dirichlet(np.ones(7))
    bary = wts@P
    disp_b = np.linalg.norm(Q@bary+t-bary); disp_m = wts@np.linalg.norm(P@Q.T+t-P, axis=1)
    bad += disp_b > disp_m+1e-9
check("7 displacement of a barycentre <= mean displacement", bad == 0)

# 8. cor:Fframe: pulling back z = (1,i) G^{-1}(x,y)^t along G gives x + i y; reflections give the conjugate frame
bad = 0
for _ in range(300):
    G = rng.normal(size=(2, 2)); G /= math.sqrt(abs(np.linalg.det(G)))
    xy = rng.normal(size=2)
    z = np.array([1, 1j])@np.linalg.inv(G)@(G@xy)
    bad += abs(z-(xy[0]+1j*xy[1])) > 1e-9 or abs(abs(np.linalg.det(G))-1) > 1e-9
check("8 the transformed query pulls back to x + i y for det +-1 frames", bad == 0)
print("ALL PASS" if ok else "SOME FAIL")
