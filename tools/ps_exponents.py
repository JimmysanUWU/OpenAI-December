# Random check of the exponent bookkeeping in p-adic Schanuel (PS) §8 and the
# scale tables (TeX L3626-3634, L6060-6068, L9975-9983, L13118-13216).
import random, math
random.seed(1)
fails = 0
for trial in range(200000):
    g = random.uniform(1e-6, 1.0)            # gamma
    al = 1 - g/4; c = g/8
    # approx:k derivation
    if not ((1-g/4)*al > 1-g): fails+=1; print("height", g)
    if not ((1-g/4)*(1+c) < 1): fails+=1; print("prec", g)
    ap = random.uniform(0, min(1-al, c)/100)  # a_+
    am = random.uniform(0, ap)                # a_-
    a = random.uniform(am, ap)
    s = random.uniform(1-3*ap, 1-2*ap)
    Ce = random.uniform(0, ap)                # C' eps < a_+
    # ordering of depths: deep k > ramp k^s > guard k^a H_k (H_k subpower) > arc c* k^a
    if not (s < 1 and s > a): fails+=1; print("depth order")
    # a - s <= 4a_+ - 1
    if not (a - s <= 4*ap - 1 + 1e-15): fails+=1; print("a-s")
    # Common 1 ramp: Ce + (a-s) + max(alpha, alpha+6a_+)  <= alpha+10a_+ +Ce -1
    e1 = Ce + (a - s) + al + 6*ap
    if not (e1 <= al + 10*ap + Ce - 1 + 1e-15): fails+=1; print("C1 ramp", e1)
    if not (al + 10*ap + Ce - 1 < 0): fails+=1; print("C1 decays")
    if not (al + 10*ap + Ce < al + 11*ap): fails+=1; print("C1 strict")
    # Common 1 term D1 k^a k^{-1}, 1/rho <= k^alpha
    if not (Ce + al + a - 1 < 0): fails+=1; print("C1 k^-1")
    # Common 2 ramp: (a-s)+6a_+ <= 10a_+-1 <0
    if not ((a - s) + 6*ap <= 10*ap - 1 + 1e-15 and 10*ap - 1 < 0): fails+=1; print("C2")
    # Arc at infinity: 6a_+ - s <= 9a_+ - 1 ; t-slope a_-/2 - a <= -a_-/2
    if not (6*ap - s <= 9*ap - 1 + 1e-15): fails+=1; print("arc ramp")
    if not (am/2 - a <= -am/2 + 1e-15): fails+=1; print("arc t")
# guard term: e0 (log k)^C / H_k with H_k=(1+e0)^2 exp(sqrt(log k)), any e0>=1
for C in (1, 5, 20):
    for e0exp in (0.0, 0.5, 0.99):
        vals = []
        for lk in (1e3, 1e5, 1e7, 1e9):   # log k
            le0 = lk**e0exp                 # log e0 = (log k)^{e0exp}: subpower
            lg = le0 + C*math.log(lk) - 2*(le0 if le0>50 else math.log1p(math.exp(le0))) - math.sqrt(lk)
            vals.append(lg)
        assert all(vals[i+1] < vals[i] for i in range(3)) and vals[-1] < -10, (C, e0exp, vals)
# product offset: N pairs on mesh <= exp(sum(K+m+m')) * prod 1/(1-e^{-1/e_j})
for trial in range(20000):
    e = random.randint(1, 6); m = random.randint(0, 10)/e; mp = random.randint(0, 10)/e
    K = random.randint(-int((m+mp)*e), 40)/e
    N = sum(1 for i in range(-int(round(m*e)), int(round((K+mp)*e))+1))
    bound = math.exp(K+m+mp)/(1-math.exp(-1/e))
    if not N <= bound*(1+1e-12): fails+=1; print("conv", e, m, mp, K, N, bound)
print("fails", fails)
print("ALL PASS" if fails == 0 else "FAIL")
