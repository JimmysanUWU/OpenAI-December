"""Round 141: AC section A2 (def:Ablocked, lem:Apreorder direct sums, lem:Acomparison batching and
Stone-Weierstrass, lem:Aplane midpoint insertion and shrinking). Round 29 covered the projection to Q.
C, 2026-12-14."""
import math, itertools
import numpy as np
rng = np.random.default_rng(141)
ok_all = True
def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))

# 1. coarsening seeds (sizes <= b) into groups by accumulating to >= d and joining the remainder: sizes in [d, 3d]
#    (accumulated groups < d + b <= 2d, a joined remainder adds < d); count patterns prod(g+1) <= (3d+1)^{n/d}
ok1 = True; rates = []
for trial in range(3000):
    b = int(rng.integers(1, 6)); d = int(rng.integers(b, 4 * b + 3)); n = int(rng.integers(3 * d, 400))
    seeds = []; left = n
    while left > 0:
        s = int(rng.integers(1, b + 1)); s = min(s, left); seeds.append(s); left -= s
    groups = []; cur = 0
    for s in seeds:
        cur += s
        if cur >= d: groups.append(cur); cur = 0
    if cur: groups[-1] += cur
    ok1 &= all(d <= g <= 3 * d for g in groups) and sum(groups) == n
    lp = sum(math.log(g + 1) for g in groups); ok1 &= lp <= n / d * math.log(3 * d + 1) + 1e-9
    rates.append(lp / n)
check("1 groups have sizes in [d,3d] and count patterns are <= (3d+1)^{n/d} (3000 seed partitions)", ok1)
okr = all(math.log(3 * d + 1) / d < 0.05 for d in (200, 500)) and math.log(3 * 5 + 1) / 5 > 0.5
check("1b log(3d+1)/d -> 0, so the pattern count costs any rate once d is large", okr)

# 2. patterns partition the 2^n words exactly (small brute force), and the low-j budget r^j <= e^{theta n log r}
ok2 = True
for n, groups in ((6, [2, 4]), (7, [3, 4]), (9, [3, 3, 3])):
    cnt = {}
    for w in itertools.product((0, 1), repeat=n):
        pos = 0; pat = []
        for g in groups: pat.append(sum(w[pos:pos + g])); pos += g
        cnt[tuple(pat)] = cnt.get(tuple(pat), 0) + 1
    ok2 &= sum(cnt.values()) == 2**n and len(cnt) == math.prod(g + 1 for g in groups)
    ok2 &= all(c == math.prod(math.comb(g, k) for g, k in zip(groups, pat)) for pat, c in cnt.items())
check("2 count patterns partition all 2^n words, with multinomial sizes", ok2)

# 3. Y = 0 forces X = 0: a nonzero algebraic integer small at every archimedean place does not exist (Q(sqrt2)),
#    and x^n in 2^{cn} O_K for all c is impossible for x != 0 (2-adic valuation)
small = [(a, bb) for a in range(-40, 41) for bb in range(-30, 31) if (a, bb) != (0, 0)
         and abs(a + bb * math.sqrt(2)) < 0.9 and abs(a - bb * math.sqrt(2)) < 0.9]
v2 = lambda N: (N & -N).bit_length() - 1
ok3 = not small and all(v2(x**n) < c * n for x in (1, 3, 5, 6, 12) for n in (5, 20) for c in (3, 4))
check("3 no nonzero integer of Q(sqrt2) is < 0.9 at both places; v_2(x^n) < cn once c > v_2(x)", ok3)

# 4. Strassen batching: units of j seeds of equal size, remainder bounded by sum_{s<=b} s (j-1); rate log l_j / j
ok4 = True
for trial in range(500):
    b = int(rng.integers(1, 6)); j = int(rng.integers(2, 50)); sizes = rng.integers(1, b + 1, size=int(rng.integers(10, 3000)))
    rem = sum(int(s) * (int(np.sum(sizes == s)) % j) for s in range(1, b + 1))
    ok4 &= rem <= sum(s * (j - 1) for s in range(1, b + 1))
lj = lambda j: 1 + int(j ** 0.5)                                     # any l_j with log l_j = o(j)
js = [j for j in range(1, 10**5) if math.log(lj(j)) / j < 0.01 / 3]
check("4 batching leaves a bounded remainder; some j has log l_j / j < eps/3 for subexponential l_j", ok4 and len(js) > 0, "first j %d" % js[0])

# 5. maxima from direct sums of powers: (1/N) log(a^N + b^N) -> max(log a, log b), error <= log 2 / N
ok5 = True
for trial in range(2000):
    la, lb = rng.normal(size=2) * 5; N = int(rng.integers(1, 2000))
    v = np.logaddexp(N * la, N * lb) / N; ok5 &= -1e-12 <= v - max(la, lb) <= math.log(2) / N + 1e-12
check("5 scaled logs of direct sums of large powers approximate the maximum within log 2 / N", ok5)

# 6. midpoint insertion: (1+sigma)^e > 8s; 1/(8s) < r_i f(T_i)/(r f(T)) < 1/(4s); some r_i phi(T_i) > r phi(T);
#    after replacing u+v half wires by ceil((u+v)/2) wires ab, sum_i r_i f'(T_i) < r f(T)
ok6 = True; ok6b = True
for trial in range(3000):
    s = int(rng.integers(2, 7)); sigma = rng.uniform(0.01, 1); e = math.floor(math.log(8 * s) / math.log(1 + sigma)) + 1
    f = np.exp(rng.normal(size=s) * 0.5); f[0] = f[1] = math.sqrt(rng.uniform(1, 2))   # tests 0, 1: half wires az, bz, each sqrt(w) with w = phi0(ab) in [1, 2]
    phi = f * np.exp(rng.normal(size=s) * 0.01)
    k = int(rng.integers(0, s)); phi[k] = f[k] * ((1 + sigma) if rng.uniform() < 0.5 else 1 / (1 + sigma))
    fT = float(np.prod(f ** e)); pT = float(np.prod(phi ** e))
    variants = []
    for i in range(s):
        for ex in (0, 2 * e):
            expo = np.full(s, e); expo[i] = ex; variants.append(expo)
    fr0 = [fT / (6 * s) / float(np.prod(f ** ex)) for ex in variants]                  # target ratio 1/(6s)
    r = math.ceil(100 / min(fr0)); ri = [round(r * x) for x in fr0]
    ok6 &= all(1 / (8 * s) < q * float(np.prod(f ** ex)) / (r * fT) < 1 / (4 * s) for q, ex in zip(ri, variants))
    ok6 &= any(q * float(np.prod(phi ** ex)) > r * pT for q, ex in zip(ri, variants))
    w = f[0] ** 2
    def fmod(ex):
        u, v = ex[0], ex[1]; rest = float(np.prod(f[2:] ** ex[2:]))
        return rest * w ** math.ceil((u + v) / 2)
    ok6b &= abs(fmod(np.full(s, e)) - fT) < 1e-9 * fT                 # f(T) unchanged since u + v = 2e
    ok6b &= all(fmod(ex) <= 2 * float(np.prod(f ** ex)) * (1 + 1e-12) for ex in variants)
    ok6b &= sum(q * fmod(ex) for q, ex in zip(ri, variants)) < r * fT
check("6 multiplicity bounds hold and some variant beats T at every point with one bad test (3000 cases)", ok6)
check("6b after the wire replacement f(T) is exact, each f(T_i) grows by <= 2, and the right side drops below r f(T)", ok6b)

# 7. midpoints in a CAT(0) space (hyperbolic plane): d(m1, m2) <= (d(a1,a2) + d(b1,b2))/2, so midpoints extend to completions
def hyp(p):
    r = math.hypot(*p); th = math.atan2(p[1], p[0]); return np.array([math.cosh(r), math.sinh(r) * math.cos(th), math.sinh(r) * math.sin(th)])
mink = lambda u, v: u[0] * v[0] - u[1] * v[1] - u[2] * v[2]
dh = lambda u, v: math.acosh(max(1.0, mink(u, v)))
def mid(u, v):
    d = dh(u, v)
    return u.copy() if d < 1e-14 else (u + v) / (2 * math.cosh(d / 2))
ok7 = True
for trial in range(3000):
    a1, a2, b1, b2 = (hyp(rng.normal(size=2) * 2) for _ in range(4))
    ok7 &= dh(mid(a1, b1), mid(a2, b2)) <= (dh(a1, a2) + dh(b1, b2)) / 2 + 1e-9
check("7 midpoint map is 1/2-Lipschitz in each endpoint pair in H^2 (3000 cases)", ok7)

# 8. shrinking: for g convex with g(0) = 0 (coincident configuration has value 0), g(t)/t is nondecreasing in t
ok8 = True
for trial in range(500):
    c = rng.uniform(0, 3, size=4); ts = np.linspace(1e-3, 2, 400)
    g = c[0] * ts + c[1] * ts**2 + c[2] * np.maximum(ts - c[3], 0) + 0.3 * np.abs(ts - 0.5 * c[3]) - 0.3 * 0.5 * c[3]
    q = g / ts; ok8 &= np.all(np.diff(q) >= -1e-9)
check("8 convexity from the coincident configuration makes p(t x)/t monotone, so the shrink limit exists", ok8)

print("ALL PASS" if ok_all else "SOME FAIL")
