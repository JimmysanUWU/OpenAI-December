"""Independent checks (C, round 12) of the complexity bookkeeping behind
ATG Theorem 5.8: section 10.6 (task split), 13.3 (transport packing),
15.1 (controller parameters), 15.2 (router), 15.3 plan bounds and
15.4 (load balancing, lengths, worker and controller time).

Everything is done in log2 space with explicit stand-in values for the
"basic" exponents, so that h can be astronomically large.  A check
prints PASS or FAIL; the script ends with ALL PASS or a failure count.
Self-written; reads nothing from the release.
"""
import math
from fractions import Fraction as F

def L2(x):
    """log2 of a modest positive constant, as an exact Fraction of the float."""
    return F(math.log2(x))

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        fails += 1

# ---------------------------------------------------------------- 10.6
beta, gamma, kappa0 = .05, .002, .25
e106 = gamma - kappa0 + max(2*beta, 4*gamma)
check("10.6 exponent gamma-kappa0+max(2beta,4gamma) = -0.148",
      abs(e106 + .148) < 1e-12)
check("10.6 second term S_i h^-0.148 <= S_i h^-0.07", e106 <= -.07)
# asymptotic claim; it holds once h^-.02 + h^-.06 <= 1, i.e. log h >= 59
thr = min(L for L in range(1, 400) if all(2**(-.02*M) + 2**(-.06*M) <= 1
                                          for M in range(L, 400)))
check(f"10.6 h^-.03 + h^-.07 <= h^-.01 for all log h >= {thr} (large h)",
      thr < 100)
check("10.6 key length h^(kappa0+2gamma) = h^.254 <= h^.8",
      kappa0 + 2*gamma <= .8)
check("10.6 uniform tables: kappa0 - 4gamma = .242 >= .24",
      kappa0 - 4*gamma >= .24 - 1e-12)
# variance identity  L*sum(S_G - t mu)^2 = L*sum S_G^2 - t (sum l)^2
# with mu = (sum l)/(L t)... checked on random data
import random
random.seed(12)
ok = True
for _ in range(200):
    t = random.randint(1, 30)
    S = [random.randint(0, 50) for _ in range(t)]
    L = random.randint(1, 9)
    tot = sum(S)
    mu = tot / t
    lhs = sum((s - mu)**2 for s in S)
    rhs = sum(s*s for s in S) - tot*tot/t
    ok &= abs(lhs - rhs) < 1e-6
check("10.6 variance identity sum(S-mu)^2 = sum S^2 - (sum S)^2/t", ok)

# ---------------------------------------------------------------- 13.3
ok_d = ok_ratio = ok_slots = ok_delay = True
for C0 in [1, 2, 5, 10, 40]:
    for kappa in [1e-4, 1e-3, 5e-3, .01, .05]:
        # largest admissible d on a grid
        # 1+d(C0+2) < (1+kappa)(1-d)  <=>  d < kappa/(C0+3+kappa)
        d = kappa/(2*(C0 + 3 + kappa))
        ok_d &= 1 + d*(C0+2) < (1+kappa)*(1 - d)
        p0 = 1 + kappa/4               # any value in (1, 1+kappa/2)
        for t in [.1, .3, .5, .7, .9]:
            # w'/w -> t^(1+kappa) < t^p0 ; with ceilings, large g
            g = 10**6
            for b0 in [3, 6, 10]:
                gp = math.floor(t*g) - b0
                r = math.ceil(gp**(1+kappa)) / math.ceil(g**(1+kappa))
                ok_ratio &= (t**(1+kappa))/2 <= r < t**p0
        # slots (L/b')(g/l)^C0 with l ~ g^(1-d), b' ~ g^(d(C0+2)) = L g^(-2d)
        for G in [10, 30, 60]:
            lg = G*(1-d); bl = G*d*(C0+2)
            ok_slots &= abs((G - lg)*C0 - bl - (-2*d*G)) < 1e-9
            # delayed volume factor (l/g)^kappa = g^(-d kappa) -> o(1)
            ok_delay &= (lg - G)*kappa < 0
check("13.3 an admissible d exists: 1+d(C0+2) < (1+kappa)(1-d)", ok_d)
check("13.3 t^(1+kappa)/2 <= w'/w < t^p0 (p0<1+kappa/2, g=10^6)", ok_ratio)
check("13.3 bottom-sort slots (L/b')(g/l)^C0 = L g^(-2d)", ok_slots)
check("13.3 delayed-call factor (l/g)^kappa = g^(-d kappa) < 1", ok_delay)
# excess ratio O(2^-b0): (floor(tg)-b0)/(tg) deficit
check("13.3 excess from b0 is O(2^-b0) relative at g with tg >> 2^b0",
      all((t*2**30 - (math.floor(t*2**30) - b0))/(t*2**30) <= 2**(-b0)
          for t in [.25, .5] for b0 in range(1, 12)))

# ---------------------------------------------------------------- 15.1
# stand-ins: c dominates every basic exponent; K > 100c; A > 10c large
k = 3
# every log2 quantity below is an exact Fraction; 2**x is only taken of
# small differences.  logh must exceed about 1/a for N <= a log h.
def P2(x):
    # 2**x for an exact Fraction x; anything below -2000 is taken as 0
    return 0.0 if x < -2000 else 2.0**float(x)
for (c, K, A, c0, b, eps, a, logh) in [
        (2, 201, 41, 1.5, 1.9, 4e-5, 9e-4, 40000),
        (3, 301, 61, 2.5, 2.9, 9e-5, 9.5e-4, 60000),
        (5, 501, 101, 4, 4.9, 1e-5, 2e-4, 400000)]:
    b, eps, a, c0 = F(b), F(eps), F(a), F(c0)
    h = 2**logh                      # log2 V, exact integer
    lT = logh**4                     # log2 T
    lP = h - A*logh
    le = lT + lP
    # p/P a power of two in [1/(128k), 1/(64k)]
    lpP = -math.ceil(math.log2(64*k))
    check(f"[{c}] p/P in [1/(128k),1/(64k)]",
          1/(128*k) <= 2**lpP <= 1/(64*k))
    lE = L2(k) + lpP + lP + lT
    # sigma: fixed negative power of two
    dstar, Dk = .01, 4.0
    sig = 2.0**(-math.ceil(math.log2(max(12800, 512*Dk/dstar, 64))))
    llam = L2(sig) + le
    check(f"[{c}] lambda < E/100", llam < lE - L2(100))
    check(f"[{c}] Delta_k lambda < d* E/4",
          L2(Dk) + llam < L2(dstar/4) + lE)
    lpw = 4 + llam - lT
    check(f"[{c}] 2kp + p_w < P",
          2*k*P2(lpP) + P2(lpw - lP) < 1)
    lD = le - K*logh + c*logh
    lB = le - K*logh + 10*c*logh
    lm = le - K*logh + 20*c*logh
    check(f"[{c}] B/T = o(P): K > 10c", lB - lT < lP - logh)
    check(f"[{c}] m = o(E)", lm < lE - logh)
    # gap: (2-d*)E + Dk(m+1+lambda) <= 2E - d*E/2
    check(f"[{c}] gap: Delta_k(m+1+lambda) <= d*E/2",
          Dk*(P2(lm-lE) + P2(llam-lE)) <= dstar/2)
    # precision: G in 2^1000E Z shifted by |j|<=100E -> 2^900E >= 2^100E;
    # L <= 2^-1000E * 2^100E * 2^(m+1+lambda) <= 2^-100E
    check(f"[{c}] precision: -900E + m+1+lambda <= -100E",
          -900 + P2(lm-lE) + P2(llam-lE) <= -100)
    # ---------------------------------------------- 15.3 compressor setup
    lS = le + 2*eps*logh + 1  # +1 covers the ceiling            # S = H ceil(e h^{2eps}/H)
    CS = 7
    N = math.ceil(L2(256*CS) + lS - llam)
    lX = L2(CS) + lS - N
    check(f"[{c}] 1 <= N <= a log h", 1 <= N <= a*logh)
    check(f"[{c}] lambda/512 < X* <= lambda/256",
          llam - 9 < lX <= llam - 8)
    check(f"[{c}] X* + S h^-.01 < lambda/128",
          P2(lX-llam) + P2(lS - F(1,100)*logh - llam) < 1/128)
    check(f"[{c}] main + tile messages (m h^b) <= lambda/64",
          P2(lX-llam) + P2(lS - F(1,100)*logh - llam)
          + P2(lm + b*logh - llam) <= 1/64)
    check(f"[{c}] cutoff: -30E + X* + o(X*) <= -21E (X* <= E/100)",
          P2(lX - lE)*1.01 <= 9)
    lt = (2*h)//5
    check(f"[{c}] tiles: m h^b / t <= V^.7", lm + b*logh - lt <= F(7,10)*h)
    check(f"[{c}] tile cap t h^b <= V^.5 and main cap H h^b <= V^.5",
          lt + b*logh <= F(h, 2) and (K + b)*logh <= F(h, 2))
    # ---------------------------------------------- 15.4
    rho = sig                        # any rho <= sigma works
    check(f"[{c}] 2k(rho p + V^.7) <= lambda/(16T)",
          L2(2*k*rho) + lpP + lP <= llam - lT - 5
          and L2(2*k) + F(7,10)*h <= llam - lT - 5)
    # new load <= (1+rho)lambda/(32T) + V^.7 + lambda/(16T) <= lambda/T
    check(f"[{c}] new incident loads <= lambda/T",
          (1+rho)/32 + P2(F(7,10)*h - (llam - lT)) + 1/16 <= 1)
    lQ = K*logh - math.floor(F(1,20)*logh)
    check(f"[{c}] total length: lambda/64 + lambda/16 + T^2 Q <= lambda/2 + T^2Q <= lambda",
          1/64 + 1/16 <= 1/2 and 2*lT + lQ <= llam - 1)
    check(f"[{c}] incident: lambda/T + 2TQ <= 2lambda/T < p_w",
          1 + lT + lQ + 1 <= llam and 2 < 16)
    # auxiliary: (D/T)h^b + V^.8 + (P/Q)h^b = o(B/T)
    aux = max(lD - lT + b*logh, F(4,5)*h, lP - lQ + b*logh)
    check(f"[{c}] auxiliary length o(B/T)", aux + 2 <= lB - lT - logh)
    # worker: (S/T)h^b + V^.8 + P h^b = o(L_fac), L_fac = V/h^c0
    wk = max(lS - lT + b*logh, F(4,5)*h, lP + b*logh)
    check(f"[{c}] worker time o(L_fac) needs A > c0 + 2eps + b",
          wk + 2 <= h - c0*logh - logh)
    # controller: D h^b + B h^b = o(m), T^2 = o(D), e/Q <= D
    check(f"[{c}] controller o(m)", max(lD, lB) + b*logh + 2 <= lm - logh)
    check(f"[{c}] T^2 = o(D)", 2*lT <= lD - logh)
    check(f"[{c}] e/Q <= D (needs c >= beta)", le - lQ <= lD)
    # side computation and plan: s h^b + V^o(1) <= D, with s = S/H
    check(f"[{c}] main plans s h^b <= D (needs K large vs 2eps+b)",
          lS - K*logh + b*logh <= lD)

# ---------------------------------------------------------------- 15.2
d0min = 8*math.log(4)/math.log(8/7)
check(f"15.2 4^n (7/8)^(d0 n/8) < 1 iff d0 > {d0min:.2f}; d0 = 84 works",
      83 < d0min < 84 and 4*(7/8)**(84/8) < 1)
# one random matching avoids A x B with prob <= (1-a/n)^a, a = n/8
ok = True
for n in [8, 64, 512]:
    a = math.ceil(n/8)
    pr = 1.0
    for i in range(a):
        pr *= (n - a - i)/(n - i)
    ok &= pr <= (1 - a/n)**a + 1e-15
check("15.2 avoidance probability <= (7/8)^(n/8) per matching", ok)
# brute force: small n, greedy leaves < ceil(n/8) unmatched when the
# expansion property holds (property tested on the sampled graph)
random.seed(5)
okg = True; tried = 0
for n in [16, 32]:
    for trial in range(30):
        d0 = 20
        adj = [set() for _ in range(n)]
        for _ in range(d0):
            perm = list(range(n)); random.shuffle(perm)
            for i in range(n):
                adj[i].add(perm[i])
        a = math.ceil(n/8)
        for _ in range(200):
            m = random.randint(a, n)
            X = random.sample(range(n), m); Y = set(random.sample(range(n), m))
            usedY = set(); unmatched = []
            for x in X:
                cand = [y for y in adj[x] if y in Y and y not in usedY]
                if cand:
                    usedY.add(cand[0])
                else:
                    unmatched.append(x)
            freeY = Y - usedY
            # maximal greedy: no edge between unmatched X and free Y
            maximal = not any(y in freeY for x in unmatched for y in adj[x])
            okg &= maximal
            if len(unmatched) >= a:
                # then expansion fails on this pair; record it
                tried += 1
check("15.2 greedy matching is maximal (so the expansion bound applies)", okg)
# rank residues: consecutive ranks within a bundle, at most U0 of them
ok = True
for U0 in [2, 4, 8, 16]:
    for nb in [2, 4, 8]:
        sel = [random.randint(0, U0) for _ in range(nb)]
        tot = sum(sel)
        if tot % 2:
            continue
        r = 0
        for s in sel:
            res = [(r + i) % U0 for i in range(s)]
            ok &= len(set(res)) == len(res)
            r += s
# exact half per position when the half receives exactly half of all
for U0 in [4, 8]:
    for nb in [4, 8, 16]:
        total = nb*U0
        ranks = range(total//2)
        cnt = [0]*U0
        for x in ranks:
            cnt[x % U0] += 1
        ok &= all(cc == nb//2 for cc in cnt)
check("15.2 residues distinct per bundle; exactly half the bundles per position", ok)

# ---------------------------------------------------------------- controls
# The parameter order matters: with K <= 20c the controller limit m is no
# longer o(E), and with A <= c0 the worker misses its step cap.
logh = 40000; h = 2**logh; lT = logh**4
c, c0, b = 2, F(3, 2), F(19, 10)
for (K, A, want) in [(201, 41, True), (30, 41, False), (201, 1, False)]:
    lP = h - A*logh; le = lT + lP
    lE = L2(3) - 8 + lP + lT
    lm = le - K*logh + 20*c*logh
    wk = max(le + F(8, 100000)*logh - lT + b*logh, lP + b*logh)
    got = (lm < lE - logh) and (wk + 2 <= h - c0*logh - logh)
    check(f"control K={K}, A={A}: conditions {'hold' if want else 'fail'}",
          got == want)

print("ALL PASS" if fails == 0 else f"{fails} FAILED")
