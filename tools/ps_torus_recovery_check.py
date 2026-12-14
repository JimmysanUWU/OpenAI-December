"""Round 149: PS section 8.3 (sec:recovery, TeX L6638-7008), coefficients from torus values.

Checks, each with a control that must fail:
1. Truncation (proof of lem:recovery-max): the part of F^l beyond degree l^2 has
   norm at most S^l r^(-l^2), so its log is -c l^2 + O(l); exact for F = 1/(1-z/R).
2. Archimedean extraction: discrete Fourier inversion on the (l^2+1)-st roots of unity
   recovers every coefficient of a degree-l^2 polynomial with multipliers of modulus <= 1;
   control: l^2 roots alias.
3. p-adic extraction: on N = deg+1 nodes with distinct residues the Lagrange basis has
   p-integral coefficients, so min_i v(f(a_i)) = min_J v(f_J) (the sup on the unit torus is
   attained on any such grid); the same after rotating the nodes by a fixed unit; control:
   two nodes with one residue.
4. Generic phase (iterated limit, two variables): along residue-distinct unit sequences,
   all but at most deg_x outer indices, and then all but at most deg_y inner ones, attain the
   Gauss norm; at a node on the zero set of the reduction the value is strictly smaller.
   Power maps keep distinct residues on a class of size >= N/gcd(m,p-1).
5. Puiseux sheets: prod over zeta in mu_e1 x mu_e2 of f(zeta z) is a polynomial in
   Z_j = z_j^e_j, so the sheet average of log|f| descends; the Poisson lower bound for circles
   of ratio exp(1/e) is (e^(1/e)-1)/(e^(1/e)+1) -> 0, which is why the descent is needed.
6. Poisson comparison on two base tori (ratio e, gamma=(e-1)/(e+1)), b = 1, 2:
   gamma^b E_T0(L - W) <= L - W(z) + lam*sum m_j for every z on T1 when
   W + lam*sum m_j log|Z_j| is separately subharmonic and L >= W on T0; control: dropping
   the pole correction fails.
7. Multinomial count: log((l!/prod n_i!)^D)/(D l) -> log q for balanced counts.
Pure Python plus numpy.
"""
import math, random, itertools
import numpy as np

random.seed(149); rng = np.random.default_rng(149)
results = []
def report(name, ok, detail=""):
    results.append(ok); print(("PASS" if ok else "FAIL"), name, detail)

# 1. truncation tail
ok = True; worst = -1e9
for R in (1.5, 2.0, 3.0):
    for l in range(1, 9):
        N = l*l
        # exact tail of (1-z/R)^(-l): sum_{n>N} C(n+l-1,l-1) R^-n, summed far out
        tail = 0.0
        for n in range(N+1, N+4000):
            t = math.comb(n+l-1, l-1) * R**(-n)
            tail += t
            if t < 1e-300: break
        for r in (1+(R-1)/4, 1+(R-1)/2, 1+3*(R-1)/4):
            S = 1/(1 - r/R)
            bound = l*math.log(S) - N*math.log(r)
            if not math.log(tail) <= bound + 1e-9: ok = False
            worst = max(worst, math.log(tail) - bound)
report("1 truncation tail <= S^l r^(-l^2)", ok, "max(log tail - bound) = %.3f" % worst)
# random coefficients with |c_n| <= R^-n, numerical power
ok = True
for trial in range(20):
    R = 2.0; deg = 400
    c = (rng.uniform(-1,1,deg)+1j*rng.uniform(-1,1,deg))/math.sqrt(2) * R**(-np.arange(deg))
    for l in (2,3,4):
        P = np.array([1.0+0j])
        for _ in range(l): P = np.convolve(P, c)[:deg]
        N = l*l; r = 1.5
        S = np.sum(np.abs(c)*r**np.arange(deg))
        tail = np.sum(np.abs(P[N+1:]))
        if not math.log(tail) <= l*math.log(S) - N*math.log(r) + 1e-9: ok = False
report("1b random series, same bound", ok)

# 2. Fourier extraction
ok = True; ctrl_fail = 0
for l in range(1, 7):
    N = l*l
    f = rng.normal(size=N+1) + 1j*rng.normal(size=N+1)
    w = np.exp(2j*np.pi*np.arange(N+1)/(N+1))
    vals = np.polyval(f[::-1], w)
    rec = np.array([np.mean(vals * w**(-J)) for J in range(N+1)])
    mult = 1/(N+1)
    if not (np.allclose(rec, f) and mult <= 1): ok = False
    if N >= 1:
        w2 = np.exp(2j*np.pi*np.arange(N)/N)
        vals2 = np.polyval(f[::-1], w2)
        rec2 = np.array([np.mean(vals2 * w2**(-J)) for J in range(N+1)])
        if not np.allclose(rec2, f): ctrl_fail += 1
report("2 DFT on l^2+1 roots recovers all coefficients", ok and ctrl_fail == 6, "control with l^2 roots aliases in %d/6" % ctrl_fail)

# 3. p-adic extraction on residue-distinct nodes
def vp(x, p):
    if x == 0: return 10**9
    v = 0
    while x % p == 0: x //= p; v += 1
    return v
def polyval(f, x): 
    s = 0
    for c in reversed(f): s = s*x + c
    return s
p = 101
ok = True; ok_rot = True; ctrl = 0; integral_ok = True
for trial in range(300):
    deg = random.randint(1, 30)
    f = [random.randint(-10**6, 10**6) * p**random.choice([0,0,1,2,3]) for _ in range(deg+1)]
    if all(c == 0 for c in f): continue
    vmin = min(vp(c, p) for c in f)
    res = random.sample(range(1, p), deg+1)
    nodes = [a + p*random.randint(-10**4, 10**4) for a in res]
    if min(vp(polyval(f, a), p) for a in nodes) != vmin: ok = False
    # rotation by a fixed unit (incl. one congruent to 1, like a p-power root of unity)
    for u in (random.randint(2, p-1) + p*random.randint(0, 99), 1 + p*random.randint(1, 99)):
        rot = [u*a for a in nodes]
        if min(vp(polyval(f, a), p) for a in rot) != vmin: ok_rot = False
    # Lagrange basis integrality: denominators prod (a_i - a_j) are units
    if trial < 40:
        for i in range(len(nodes)):
            den = 1
            for j in range(len(nodes)):
                if j != i: den *= nodes[i] - nodes[j]
            if den % p == 0: integral_ok = False
    # control: replace one node by another with the same residue
    if deg >= 2:
        bad = nodes[:]; bad[1] = bad[0] + p*random.randint(1, 50)
        # vanish at the deg distinct residues (every node but bad[1]); bad[1] shares bad[0]'s residue
        hh = [1]
        for a in [bad[0]] + bad[2:deg+1]:
            hh = [ (hh[k-1] if k>0 else 0) - a*(hh[k] if k<len(hh) else 0) for k in range(len(hh)+1)]
        gauss = min(vp(c, p) for c in hh)
        grid = min(vp(polyval(hh, a), p) for a in bad)
        if grid > gauss: ctrl += 1
report("3 p-adic: min over residue-distinct grid = Gauss valuation; Lagrange denominators units", ok and integral_ok, "")
report("3b rotation by fixed units keeps the value", ok_rot, "")
report("3c control: two nodes sharing a residue lose the equality", ctrl >= 250, "lost in %d cases" % ctrl)

# 4. generic phase, two variables, iterated limit
ok = True; ctrl_strict = 0; pow_ok = True
for trial in range(60):
    dx, dy = random.randint(1, 6), random.randint(1, 6)
    F = {(i, j): random.randint(-30, 30) * p**random.choice([0, 0, 1]) for i in range(dx+1) for j in range(dy+1)}
    if all(v == 0 for v in F.values()): continue
    gv = min(vp(v, p) for v in F.values())
    seq = random.sample(range(1, p), 60)                 # residue-distinct sequence
    def val(x, y): return vp(sum(c * x**i * y**j for (i, j), c in F.items()), p)
    bad_outer = 0
    for x in seq:
        inner_bad = sum(1 for y in seq if val(x, y) != gv)
        if inner_bad > dy: bad_outer += 1
        if any(val(x, y) < gv for y in seq): ok = False   # never above the sup
    if bad_outer > dx: ok = False
    # control: a residue on the zero set of the reduction gives a strictly smaller norm
    Fb = {k: (v // p**gv) % p for k, v in F.items()}
    for x in range(1, p):
        polyy = [sum(Fb.get((i, j), 0) * pow(x, i, p) for i in range(dx+1)) % p for j in range(dy+1)]
        roots = [y for y in range(1, p) if polyval(polyy, y) % p == 0 and any(polyy)]
        if roots:
            if val(x, roots[0]) > gv: ctrl_strict += 1
            break
for m in (2, 3, 4, 5, 10, 20, 25, 50):
    nodes = list(range(1, p))
    classes = {}
    for a in nodes: classes.setdefault(pow(a, m, p), []).append(a)
    fib = max(len(v) for v in classes.values())
    # greedy partition into fib classes, each with distinct m-th power residues
    parts = [[] for _ in range(fib)]
    for img, pre in classes.items():
        for t, a in enumerate(pre): parts[t].append(a)
    if not (fib == math.gcd(m, p-1) <= m and max(len(q) for q in parts) >= len(nodes)/m): pow_ok = False
report("4 iterated generic limit attains the Gauss norm (<= deg_x bad outer, <= deg_y bad inner)", ok, "")
report("4b control: residue on the reduction's zero set is strictly smaller", ctrl_strict >= 20, "%d cases" % ctrl_strict)
report("4c power maps: fibres gcd(m,p-1) <= m, a residue-distinct class of size >= N/m", pow_ok)

# 5. Puiseux sheets descend
ok = True
for e1, e2 in ((2, 3), (3, 4), (5, 2), (4, 4)):
    dx, dy = 3, 2
    C = rng.normal(size=(dx+1, dy+1)) + 1j*rng.normal(size=(dx+1, dy+1))
    # product over zeta of f(zeta z): compute coefficients by sampling on a grid and 2D FFT
    Mx, My = e1*e2*dx + 1, e1*e2*dy + 1   # above the degree of the product of D = e1 e2 factors
    X = np.exp(2j*np.pi*np.arange(Mx)/Mx); Y = np.exp(2j*np.pi*np.arange(My)/My)
    vals = np.ones((Mx, My), dtype=complex)
    for a in range(e1):
        for b in range(e2):
            za = X*np.exp(2j*np.pi*a/e1); zb = Y*np.exp(2j*np.pi*b/e2)
            ZA, ZB = np.meshgrid(za, zb, indexing='ij')
            vals *= np.polynomial.polynomial.polyval2d(ZA, ZB, C)
    coef = np.fft.fft2(vals)/(Mx*My)  # coefficient of x^i y^j (sum of vals * x^-i y^-j)
    for i in range(Mx):
        for j in range(My):
            if (i % e1 or j % e2) and abs(coef[i, j]) > 1e-8*np.max(np.abs(coef)): ok = False
gam = [(math.exp(1/e)-1)/(math.exp(1/e)+1) for e in (1, 10, 100, 1000)]
ok2 = abs(gam[0] - (math.e-1)/(math.e+1)) < 1e-15 and all(abs(g*2*e - 1) < 0.01 for g, e in zip(gam[1:], (10, 100, 1000)))
th = np.linspace(0, 2*np.pi, 200001); rr = math.exp(-1)
kern = (1-rr**2)/(1-2*rr*np.cos(th)+rr**2)
ok3 = abs(kern.min() - (math.e-1)/(math.e+1)) < 1e-9
report("5 sheet product is a polynomial in z^e; Poisson bound (e-1)/(e+1); ratio exp(1/e) gives ~1/(2e) -> 0", ok and ok2 and ok3,
       "gamma at e_j=1000: %.2e" % gam[-1])

# 6. Poisson comparison on two tori
def check_poisson(b, trials, with_corr=True):
    fails = 0; worst = 1e9
    gamma = (math.e-1)/(math.e+1)
    K = 128 if b == 2 else 4096
    th = 2*np.pi*(np.arange(K)+0.5)/K
    for _ in range(trials):
        S = rng.uniform(0, 2, size=b)
        m = rng.integers(0, 4, size=b).astype(float)
        lam = rng.uniform(0.2, 3.0)
        # Wt = log|g| + small harmonic, separately subharmonic; W = Wt - lam*sum m_j log|Z_j|
        deg = 3
        if b == 1:
            g = rng.normal(size=deg+1)+1j*rng.normal(size=deg+1)
            def Wt(Z): return np.log(np.abs(np.polyval(g, Z[0]))+1e-300)
        else:
            G = rng.normal(size=(deg+1, deg+1))+1j*rng.normal(size=(deg+1, deg+1))
            def Wt(Z): return np.log(np.abs(np.polynomial.polynomial.polyval2d(Z[0], Z[1], G))+1e-300)
        def grid(rho):
            if b == 1: return [np.exp(-S[0]-rho)*np.exp(1j*th)]
            A, B = np.meshgrid(th, th, indexing='ij')
            return [np.exp(-S[0]-rho)*np.exp(1j*A), np.exp(-S[1]-rho)*np.exp(1j*B)]
        def W(Z, rho): return Wt(Z) - lam*sum(m[j]*(-S[j]-rho) for j in range(b))
        W0 = W(grid(0), 0); W1 = W(grid(1), 1)
        L = np.max(W0) + rng.uniform(0, 0.5)
        lhs = gamma**b * np.mean(L - W0)
        corr = lam*np.sum(m) if with_corr else 0.0
        slack = (L - np.max(W1) + corr) - lhs
        worst = min(worst, slack)
        if slack < -1e-6: fails += 1
    return fails, worst
f1, w1 = check_poisson(1, 300); f2, w2 = check_poisson(2, 60)
c1, _ = check_poisson(1, 300, with_corr=False); c2, _ = check_poisson(2, 60, with_corr=False)
report("6 gamma^b E_T0(L-W) <= L - W(z) + lam sum m_j on T1 (b=1,2)", f1 == 0 and f2 == 0,
       "min slack %.3f / %.3f; control without pole term fails %d/300 and %d/60" % (w1, w2, c1, c2))
report("6b control without the pole correction fails", c1 > 0 and c2 > 0)

# 7. multinomial count
ok = True; prev = None
for q in (2, 3, 5):
    for l in (q*10, q*100, q*1000, q*10000):
        n = l//q
        val = (math.lgamma(l+1) - q*math.lgamma(n+1))/l
        gap = math.log(q) - val
        bound = (q-1)/2*math.log(l)/l + 2*math.log(q)/l  # Stirling-size gap
        if not (0 < gap <= bound): ok = False
report("7 balanced multinomial: log count/(D l) -> log q, gap O(log l / l), any D", ok)

print("ALL PASS" if all(results) else "SOME FAIL", "(%d checks)" % len(results))
