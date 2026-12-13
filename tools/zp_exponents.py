# Adversarial test of the exponent bookkeeping in the rank argument of the
# Effective Zilber-Pink paper (sec:parameters L3530, sec:J1 L11933-11998,
# fine-return L10908-11036, window concentration L10320-10590, sec:J6 L12586,
# active-length step L7412-7522). Choices are drawn in the paper's order:
#   g, xi (representative) -> kappa > g -> xi' with max(g,xi') < kappa(1-xi'), xi' < xi
#   -> eps < xi' -> lambda with 30l < 1-g/kappa, 21l < eps, kappa*l < eps
#   -> alpha = 1-8l, beta* in (1-2l, 1-l) -> (later) d0, n, cover of degree <= k^l.
# Every inequality the paper derives from these choices is then tested.
import random, math
random.seed(20261213)
fails = {}
def chk(name, ok):
    if not ok: fails[name] = fails.get(name, 0) + 1
TR = 200000
for _ in range(TR):
    g = random.choice([0.0, random.uniform(0, 5)])
    xi = random.uniform(1e-4, 2)
    kappa = g + random.uniform(1e-4, 1)
    # xi' : largest admissible region, sample inside it
    hi = xi
    # max(g, xi') < kappa (1 - xi')  <=>  xi' < 1 - g/kappa  and  xi' < kappa/(1+kappa)
    hi = min(hi, 1 - g/kappa, kappa/(1+kappa))
    if hi <= 0: continue
    xip = random.uniform(0, hi) * (1 - 1e-9)
    if xip <= 0: continue
    chk("xi' condition", max(g, xip) < kappa*(1-xip))
    eps = random.uniform(0, xip) * (1 - 1e-9)
    if eps <= 0: continue
    lam_hi = min((1 - g/kappa)/30, eps/21, eps/kappa)
    lam = random.uniform(0, lam_hi) * (1 - 1e-9)
    if lam <= 0: continue
    alpha = 1 - 8*lam
    bstar = random.uniform(1 - 2*lam, 1 - lam)
    if not (1 - 2*lam < bstar < 1 - lam): continue
    # J1-budget: H = h(b) + k^lam <= b k^{1-eps} delta with b <= k^lam  =>  exponent 1+lam-eps <= 1-20 lam
    chk("J1-budget exponent: 1+lam-eps <= 1-20lam", 1 + lam - eps <= 1 - 20*lam)
    # second summand k^lam = u^{kappa lam} absorbed in u^eps
    chk("k^lam <= u^eps: kappa*lam < eps", kappa*lam < eps)
    # sec:J6 total: k^{2 lam} H <= delta k^{1-18 lam} < (delta/2) k^{1-8 lam}  (strict exponent gap)
    chk("J6 total: 1-18lam < 1-8lam", 1 - 18*lam < 1 - 8*lam)
    # H <= delta k^alpha used in window concentration
    chk("H <= delta k^alpha: 1-20lam <= alpha", 1 - 20*lam <= alpha)
    # availability interval: beta* > max(7/10, (1+alpha)/2)
    chk("beta* > 7/10", bstar > 0.7)
    chk("beta* > (1+alpha)/2", bstar > (1 + alpha)/2)
    # window concentration: 1 + alpha - 2 beta_- < 0 for every beta_- in the band (beta_- near beta*)
    bminus = random.uniform(max(0.7, (1+alpha)/2), bstar)
    chk("window: 1+alpha-2beta_- < 0", 1 + alpha - 2*bminus < 0)
    # active length: eta >= 1-beta* >= lambda
    chk("eta >= lambda", 1 - bstar >= lam)
    # active frame bound (L11779-11801): beta* > g/kappa
    chk("beta* > g/kappa", bstar > g/kappa)
    # residue rule (L12377): needs beta* > 1-2lambda (by choice)
    chk("beta* > 1-2lam", bstar > 1 - 2*lam)
    # sec:L step (L7412-7522): c in (0, 1-beta*), delta' in (0, 1-beta*-c) => c+delta'+beta*-1 < 0
    c = random.uniform(0, 1 - bstar); dp = random.uniform(0, 1 - bstar - c)
    chk("L-step exponent < 0", c + dp + bstar - 1 < 0)
    # fine-return chain: k^{xi'-eps} -> infinity beats u^{o(1)} losses
    chk("fine-return saving xi'-eps > 0", xip - eps > 0)

# finite-k sanity for the J6 constant: C^2 k^{2lam} k^{1-20lam} <= (1/2) k^{1-8lam}
# needs k^{10 lam} >= 2 C^2; report the needed log k for lam at the top of its range
for lam in (1/30, 1/300, 1/3000):
    for C in (10, 1e6):
        print(f"J6 constant: lam={lam:.5f} C={C:g}: needs log k >= {math.log(2*C*C)/(10*lam):.1f}")
print("trials", TR, "failures", fails if fails else "none")
print("ALL PASS" if not fails else "FAIL")
