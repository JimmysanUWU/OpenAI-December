"""Round 116: AC section F8 (thm:Fdiamond, prop:Fshear). numpy only."""
import numpy as np, math, itertools
rng = np.random.default_rng(116)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

# 1. saturation chain in the anchor-product model: d^2 <= T * gain when 0 <= gaps <= T; equality iff gaps in {0, T}
bad = 0
for _ in range(2000):
    n = rng.integers(1, 9); L = rng.uniform(.1, 2, n); T = rng.uniform(.2, 3)
    gap = rng.uniform(0, T, n)*(rng.random(n) < .7)
    d2 = (L*gap**2).sum(); gain = (L*gap).sum()
    bad += d2 > T*gain+1e-12
    pure = np.where(rng.random(n) < .5, 0., T); bad += abs((L*pure**2).sum()-T*(L*pure).sum()) > 1e-12
check("1 chord bound d^2 <= T * gain, with equality for pure (0 or T) gaps", bad == 0)
# 1b: if gain <= T^2/T and d^2 >= T^2 with d^2 <= T*gain then T*gain - d^2 = sum L gap (T - gap) = 0
bad = 0
for _ in range(2000):
    n = rng.integers(1, 6); L = rng.uniform(.1, 2, n); T = 1.0; gap = rng.uniform(0, T, n)
    bad += abs((T*(L*gap).sum()-(L*gap**2).sum()) - (L*gap*(T-gap)).sum()) > 1e-12
check("1b slack T*gain - d^2 = sum L gap (T - gap), zero exactly when every gap is 0 or T", bad == 0)

# 2. the diamond in the exact Shannon (subgroup) model on F_2^2: two lines meet in 0, join to everything,
#    valuation identity and strict monotonicity of length (equal length + order => equal)
vecs = list(itertools.product((0, 1), repeat=2))
def span(gens):
    S = {(0, 0)}
    for g in gens:
        S |= {tuple((a+b) % 2 for a, b in zip(s, g)) for s in S}
    return frozenset(S)
subs = {span(c) for r in range(3) for c in itertools.combinations(vecs, r)}
ell = lambda S: math.log(len(S))
bad = 0
for A in subs:
    for B in subs:
        meet = A & B; join = span(list(A | B))
        bad += abs(ell(join)+ell(meet)-ell(A)-ell(B)) > 1e-12
        bad += (A <= B and ell(A) == ell(B) and A != B)
lines = [S for S in subs if len(S) == 2]
check("2 F_2^2: valuation identity on all pairs, and equal length with order forces equality", bad == 0)
check("2b two distinct lines: meet = 0, join = F_2^2, gains 0 / log2 / 2 log2 as in the diamond",
      all(len(A & B) == 1 and len(span(list(A | B))) == 4 for A in lines for B in lines if A != B))

# 3. passing for x+iy and x-iy gives passing for x and y with bounded coefficients; symmetric lists stay symmetric
bad = 0
for _ in range(300):
    x, y = rng.random(2); zp, zm = x+1j*y, x-1j*y
    bad += abs((zp+zm)/2-x) > 1e-12 or abs((zp-zm)/(2j)-y) > 1e-12
    w = rng.normal(size=5)+1j*rng.normal(size=5); W = np.concatenate([w, -w])
    for c in (0.5, -0.5j, 0.5j):
        cW = c*W; bad += not np.allclose(np.sort_complex(cW), np.sort_complex(-cW))
check("3 x = (z+ + z-)/2, y = (z+ - z-)/(2i), and scaled symmetric lists stay symmetric", bad == 0)

# 4. carries: frac(xa + xb) = frac(xa) + frac(xb) - c, c in {0,1} per coordinate (4 values for a complex pair)
vals = set(); bad = 0
for _ in range(5000):
    xa, xb = rng.uniform(-5, 5, 2), rng.uniform(-5, 5, 2)
    fr = lambda t: t-np.floor(t)
    c = fr(xa)+fr(xb)-fr(xa+xb); bad += not np.allclose(c, np.round(c)); vals.add(tuple(np.round(c).astype(int)))
check(f"4 carry vector integer with {len(vals)} possible values (expect 4)", bad == 0 and vals <= {(0, 0), (0, 1), (1, 0), (1, 1)} and len(vals) == 4)

# 5. Fshear constants: |log q| <= 2|q-1| on the disk, frequencies |w| <= 1/(4k)*(1+o(1)), symmetric
bad = 0
for _ in range(2000):
    K = 2**rng.integers(1, 8); k = K**2*rng.integers(1, 50); t = rng.uniform(1e-6, 1)
    rho = t/(4*K**2); q = 1+rho*rng.random()**.5*np.exp(2j*math.pi*rng.random())
    bad += abs(np.log(q)) > 2*abs(q-1)
    mp = np.arange(-K//2, K//2+1)
    w = K*mp*np.log(q)/(k*t)
    bad += np.abs(w).max() > 1/(4*k)*1.0001
    bad += not np.allclose(np.sort_complex(w), np.sort_complex(-w))
    j = rng.integers(0, K); bad += not np.allclose(np.exp(k*w*t*j/K), q**(j*mp))
check("5 on |q-1| <= t/(4K^2): |log q| <= 2|q-1|, frequencies symmetric with |w| <= 1/(4k), and exp(k w t j/K) = q^(j m')", bad == 0)

# 6. harmonic majorant h(q) = 2 log(8K^2|q-1|/t) - log|q| (times K^2/k): positive on the small disk's boundary,
#    slope 1 at 0 and infinity in log|q|, and at most 2 log(16K^2/t) on the unit circle
bad = 0
for _ in range(500):
    K = 2**rng.integers(1, 8); t = rng.uniform(1e-8, 1); rho = t/(4*K**2)
    th = rng.uniform(0, 2*math.pi, 64)
    qb = 1+rho*np.exp(1j*th); hb = 2*np.log(8*K**2*np.abs(qb-1)/t)-np.log(np.abs(qb))
    bad += hb.min() <= 0
    qu = np.exp(1j*th); hu = 2*np.log(8*K**2*np.abs(qu-1)/t)
    bad += hu.max() > 2*math.log(16*K**2/t)+1e-9
    for R in (1e-6, 1e6):
        hR = 2*np.log(8*K**2*np.abs(R-1)/t)-math.log(R)
        bad += abs((2*math.log(8*K**2*abs(R*1e3-1)/t)-math.log(R*1e3)-hR)/math.log(1e3)) - 1 > 1e-2
check("6 majorant: positive on the disk boundary, slope 1 in |log|q|| at 0 and infinity, <= 2 log(16K^2/t) on |q| = 1", bad == 0)

# 7. the final size: (K^2/k) log(16K^2/t) = O(1) when K^2 ~ k^(1-beta) and log(1/t) = O(k^beta); log K / r -> (1-beta)/2
beta = 0.5; vals = []; rat = []
for e in range(4, 40, 4):
    k = 2.0**e; K = 2**round(math.log2(k**((1-beta)/2)))
    logt = -k**beta     # worst allowed, log(1/t) = k^beta
    vals.append(K**2/k*(math.log(16*K**2)-logt)); rat.append(math.log(K)/math.log(k))
check(f"7 (K^2/k) log(16K^2/t) stays bounded (max {max(vals):.2f}) and log K/log k -> {rat[-1]:.3f} ~ (1-beta)/2", max(vals) < 10 and abs(rat[-1]-(1-beta)/2) < 0.03)
# control: with log(1/t) ~ k (beta = 1 edge) the term blows up
k = 2.0**36; K = 2**round(math.log2(k**0.25))
check("7c control: log(1/t) ~ k makes the term unbounded", K**2/k*(math.log(16*K**2)+k) > 1e3)

# 8. the maximum-principle argument with a genuine subharmonic displacement: P_n, g = diag(q^e), D(q) = d(X, g.X)
def D(q, X, e):
    g = np.diag(q**e); Y = g@X@g.conj().T
    Li = np.linalg.inv(np.linalg.cholesky(X)); ev = np.linalg.eigvalsh(Li@Y@Li.conj().T)
    return math.sqrt((np.log(ev)**2).sum())
bad = 0; bad_mv = 0
for trial in range(12):
    n = 3; A = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)); X = A@A.conj().T+.3*np.eye(n)
    e = rng.integers(-3, 4, n).astype(float)
    # subharmonic: mean over circles >= centre value
    for _ in range(5):
        c = complex(*rng.uniform(.4, 2, 2))*np.exp(1j*rng.uniform(0, 6.28)); r = .2*abs(c)
        mv = np.mean([D(c+r*np.exp(1j*a), X, e) for a in np.linspace(0, 2*math.pi, 64, endpoint=False)])
        bad_mv += mv < D(c, X, e)-1e-6
    # growth bound D <= A0 + C|log|q|| with A0 = 2 d(X, I), C = 2||e|| (g g* = diag |q|^{2e})
    ev = np.linalg.eigvalsh(X); A0 = 2*math.sqrt((np.log(ev)**2).sum()); C = 2*np.linalg.norm(e)
    for qq in [0.1, 0.5, 2., 10.]:
        bad += D(qq*np.exp(1j*rng.uniform(0, 6.28)), X, e) > A0+C*abs(math.log(qq))+1e-9
    rho = 0.05
    sup_disk = max(D(1+rho*s**.5*np.exp(1j*a), X, e) for s in np.linspace(0, 1, 6) for a in np.linspace(0, 6.28, 24))
    M = 1.01*C
    for a in np.linspace(0.01, 2*math.pi-0.01, 200):
        q = np.exp(1j*a)
        if abs(q-1) <= rho: continue      # inside the small disk the disk supremum itself applies
        bound = sup_disk+M*2*math.log(2*abs(q-1)/rho)
        bad += D(q, X, e) > bound+1e-9
check("8 P_3 displacement of diag(q^e) is subharmonic (mean value, 60 circles)", bad_mv == 0)
check("8b growth bound holds, and unit-circle values stay below disk sup + M * majorant with M just above the growth constant (12 cases)", bad == 0)
print("ALL PASS" if ok else "SOME FAIL")
