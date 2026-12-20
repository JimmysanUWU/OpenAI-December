"""Round 109: ATG Thm 12.1 (distance changes forced by probes), the second place where the missing (k + 1)-flat
enters the induction step of Thm 5.8. Checks every inequality of the proof at general k, with the paper's
parameters t = 2^-W, T0 = t^2, eta = T0/(100k), H0 = ceil(32k/T0), N = 18(1/t - 1) + 1, 1 < p0 < 1 + kappa/2.
The extracted text of the mean-data-distance bound read 'eta + N(T0 + 2k eta)' with a stray square-root sign;
the PDF (printed page 56) reads eta + N(T0 + sqrt(2k) eta), which is what Cauchy-Schwarz gives. Checked here.
"""
import math, random
import numpy as np
random.seed(109); rng = np.random.default_rng(109)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

# Euclidean probe observation: ||M a + u|| - M = <u, a> + O(1/M), error at most |u|^2/(2M)
good = True
for _ in range(2000):
    d = random.randint(1, 6); M = 10**random.uniform(1, 6)
    a = rng.normal(size=d); a /= np.linalg.norm(a)
    u = rng.normal(size=d); u *= random.uniform(0, 1)/np.linalg.norm(u)
    err = np.linalg.norm(M*a + u) - M - u @ a
    good &= abs(err) <= (u @ u)/(2*M) + 1e-9*M
check(good, "||M alpha + u|| - M = <u, alpha> + O(1/M), with error at most |u|^2/(2M) (2000 cases, dims 1-6)")

# length of a displacement from its 2k signed positive components, each within eta of v_i
good = True
for _ in range(2000):
    k = random.randint(1, 6); eta = random.uniform(0, .1)
    z = rng.normal(size=k)*random.uniform(0, 2)
    comps = np.concatenate([np.maximum(z, 0), np.maximum(-z, 0)])        # positive parts along +e_j, -e_j
    v = np.maximum(comps + rng.uniform(-eta, eta, size=2*k), 0)          # v_i within eta of the component
    good &= np.linalg.norm(z) <= np.linalg.norm(v) + math.sqrt(2*k)*eta + 1e-12
    good &= abs(np.linalg.norm(z)**2 - (comps**2).sum()) < 1e-9
check(good, "squared length = sum of squared positive components on the 2k signed axes; length <= |v| + sqrt(2k) eta")

# mean data distance <= eta + N (T0 + sqrt(2k) eta) by Cauchy-Schwarz when sum of v^2 < nN T0^2
good = True
for _ in range(300):
    k = random.randint(1, 5); n, N = random.randint(5, 40), random.randint(3, 30)
    T0 = random.uniform(.01, .2); eta = T0/(100*k)
    tiles = rng.uniform(0, 1, size=(n, N, 2*k))
    tiles *= math.sqrt(random.uniform(.2, 1)*n*N*T0**2/(tiles**2).sum())   # enforce sum v^2 < nN T0^2
    lengths = np.linalg.norm(tiles, axis=2) + math.sqrt(2*k)*eta
    mean_dd = eta + lengths.sum(1).mean()
    good &= mean_dd <= eta + N*(T0 + math.sqrt(2*k)*eta) + 1e-9
check(good, "Cauchy-Schwarz: mean data distance <= eta + N(T0 + sqrt(2k) eta) when sum v_i^2 < nN T0^2 (300 random arrays); the PDF has N, not sqrt(N)")
good = True
for W in (20, 40, 80):
    t = 2.0**-W; T0 = t*t; N = 18*(1/t - 1) + 1
    for k in (1, 2, 5, 50):
        eta = T0/(100*k)
        good &= eta + N*(T0 + math.sqrt(2*k)*eta) < 1
check(good, "with N = 18(1/t - 1) + 1, T0 = t^2, eta = T0/(100k): eta + N(T0 + sqrt(2k) eta) ~ 18t < 1 (W = 20, 40, 80; k up to 50)")

# the two small-s cases
good = True
for W in (20, 40):
    t = 2.0**-W
    for k in (1, 3, 10):
        T0 = t*t
        # s < t^8: f <= W^-4 (1 + 2k/T0^2) < j(s) = W^-2 t^-8
        good &= math.log(W**-4.0) + math.log1p(2*k/T0**2) < math.log(W**-2.0) - 8*math.log(t)
        # s >= t^8 and s sum (v/T0)^2 < nN: s f <= s W^-4 + W^-4 <= 2W^-4 < s j(s) = W^-2
        good &= 2*W**-4.0 < W**-2.0
check(good, "excess cases: for s < t^8, W^-4(1 + 2k/T0^2) < W^-2 t^-8; for s >= t^8, s f <= 2W^-4 < W^-2 = s j(s)")

# marking and chains
good = True
for _ in range(500):
    k = random.randint(1, 6); T0 = random.uniform(.001, .1); nN = random.randint(100, 10**6)
    # unmarked tiles: each of 2k pairs has s(v/T0)^2 < 1/(4k) -> total < nN/2; marked tile <= 2k/T0^2
    need = (nN - nN/2)/(2*k/T0**2)
    good &= abs(need - T0**2*nN/(4*k)) < 1e-9*nN
    H0 = math.ceil(32*k/T0); eta = T0/(100*k)
    good &= H0*(T0/(4*math.sqrt(k)) - eta) > 1 + eta
check(good, "at least T0^2 nN/(4k) tiles marked; a chain of H0 = ceil(32k/T0) marked tiles with no component halved projects >= H0(T0/(4 sqrt k) - eta) > 1 + eta")
# divergence of u -> (u - M)_+^2 dominates the squared change in (u - M)_+
good = True
for _ in range(5000):
    M = random.uniform(-2, 2); x, y = random.uniform(-5, 5), random.uniform(-5, 5)
    phi = lambda u: max(u - M, 0)**2; dphi = lambda u: 2*max(u - M, 0)
    D = phi(y) - phi(x) - dphi(x)*(y - x)
    good &= D >= (max(y - M, 0) - max(x - M, 0))**2 - 1e-12
check(good, "Bregman divergence of u -> (u - M)_+^2 is at least the squared change in (u - M)_+ (5000 pairs)")
good = True; thresholds = []
def holds(W, k, p0):
    lt = -W*math.log(2); lN = math.log(18) - lt          # N ~ 18/t
    lhs = -4*math.log(W) - math.log(32*k) - lN; rhs = math.log(2) + p0*lt
    core = math.log(1 + 2*k) + lN + p0*lt <= 0
    return lhs > rhs and core
for k in (1, 3, 10):
    for p0 in (1.01, 1.2):
        Wstar = next(W for W in range(1, 10**6) if all(holds(W2, k, p0) for W2 in range(W, W + 50)))
        thresholds.append((k, p0, Wstar))
        good &= all(holds(W, k, p0) for W in range(Wstar, 20*Wstar, max(1, Wstar//50)))
check(good, "per chain the forced decrease W^-4/(32 k n N) exceeds twice the probe's padding t^p0/n, and the core padding (1 + 2k) N t^p0 <= 1, for all W beyond a threshold (W* = " + ", ".join(f"{w} at k={k}, p0={p}" for k, p, w in thresholds) + "): this is the paper's 'W sufficiently large'")
# control: with p0 = 1 the comparison fails (padding t/n vs W^-4 t/(576 k n))
W = 40; t = 2.0**-W; N = 18*(1/t - 1) + 1
check(math.log(W**-4.0/(32*N)) < math.log(2) + math.log(t), "control: p0 = 1 would make the padding win, so p0 > 1 is needed")
# coefficient chain: (s/2)(W^-4/(nN T0^2))(v/2)^2 = s W^-4 v^2/(8 nN T0^2) >= W^-4/(32 k nN) when s v^2/T0^2 >= 1/(4k)
good = True
for _ in range(500):
    s = random.uniform(.01, 1); k = random.randint(1, 6); T0 = random.uniform(.001, .1)
    v = random.uniform(T0/(2*math.sqrt(k*s)), 1)
    good &= (s/2)*(v/2)**2/T0**2/1 >= 1/(32*k) - 1e-12 and abs((s/2)*(v/2)**2/T0**2 - s*v*v/(8*T0**2)) < 1e-9
check(good, "contribution of one halved coordinate: (s/2) W^-4 (v/2)^2/(nN T0^2) = s W^-4 v^2/(8nN T0^2) >= W^-4/(32 k nN)")
print("ALL PASS" if ok_all else "SOME FAIL")
