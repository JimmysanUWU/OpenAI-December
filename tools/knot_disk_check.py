"""Round 114: AC section F6 (lem:Fexit, prop:Fknots). Complements round 9's
ac_f56_check.py: annulus probability by simulation, the c/k constant, walk
maxima uniform in k, the off-centre knot moment, Gibbs and the lattice sum,
symmetric Gaussian-integer rounding of frequencies, truncation, refinement and
the harmonic/subharmonic centre bounds. numpy only."""
import numpy as np, math
rng = np.random.default_rng(114)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

# 1. annulus formula: P(hit |x|=eps before |x|=2d0 | start rho) = log(2d0/rho)/log(2d0/eps) >= log2/log(2d0/eps)
d0, eps, rho = 1.0, 0.05, 1.0
n, dt = 4000, 2e-4
x = np.zeros((n, 2)); x[:, 0] = rho
alive = np.ones(n, bool); hit = np.zeros(n, bool)
for _ in range(60000):
    if not alive.any(): break
    x[alive] += rng.normal(0, math.sqrt(dt), (alive.sum(), 2))
    r = np.hypot(x[:, 0], x[:, 1])
    h = alive & (r <= eps); o = alive & (r >= 2*d0)
    hit |= h; alive &= ~(h | o)
pth = math.log(2*d0/rho)/math.log(2*d0/eps); pmc = hit.mean()
check(f"1 annulus: simulated {pmc:.3f} vs formula {pth:.3f} (4000 paths; time steps bias it slightly down)", abs(pmc-pth) < 0.04 and not alive.any())
check("1b formula >= log2/log(2 d0/eps) for every start within d0",
      all(math.log(2*d0/r)/math.log(2*d0/eps) >= math.log(2)/math.log(2*d0/eps)-1e-15 for r in np.linspace(eps, d0, 50)))

# 2. c/k: log2/(log(2 d0)+C k) >= c/k with c = log2/(|log 2 d0|+C), all k>=1; survival (1-c/k)^ceil(Ak) <= e^{-cA}
d0 = math.sqrt(2)/2; C = 2
c = math.log(2)/(abs(math.log(2*d0))+C)
check("2 stopping probability per 3 d0 step >= c/k (unit square lattice, holes e^{-2k})",
      all(math.log(2)/(math.log(2*d0)+C*k) >= c/k-1e-15 for k in range(1, 5000)))
check("2b survival (1-c/k)^ceil(Ak) <= e^{-cA}",
      all((1-c/k)**math.ceil(A*k) <= math.exp(-c*A)+1e-15 for k in [1, 3, 10, 100, 1000] for A in [1, 2, 5, 10]))

# 3. maximal Hoeffding-Azuma, both coordinates, uniform in k: increments uniform on circle radius 3 d0
def tail(k, A, C1, paths=3000):
    N = math.ceil(A*k); th = rng.uniform(0, 2*math.pi, (paths, N))
    S = np.cumsum(3*d0*np.stack([np.cos(th), np.sin(th)], -1), axis=1)
    return (np.hypot(S[..., 0], S[..., 1]).max(1) + 3*d0 > C1*A*math.sqrt(k)).mean()
C1 = 6*d0*2   # generous constant
bound = lambda k, A: 4*math.exp(-((C1*A*math.sqrt(k)-3*d0)/math.sqrt(2))**2/(2*math.ceil(A*k)*(3*d0)**2))
rows = [(k, A, tail(k, A, C1), bound(k, A)) for k in [25, 100, 400] for A in [1, 2, 3]]
check("3 simulated P(max walk > C1 A sqrt k) below the maximal Azuma bound, k = 25..400, A = 1..3",
      all(t <= b+0.02 for _, _, t, b in rows))
check("3b the Azuma exponent is k-free: C1^2 A/(36 d0^2)-type, decreasing in A",
      all(abs(math.log(bound(k, 3)/4) - math.log(bound(4*k, 3)/4)) < 0.15*abs(math.log(bound(k, 3)/4)) for k in [100, 400]))

# 4. lattice Gaussian sum: log sum_{Z^2} e^{-|j|^2/k} - log(pi k) -> 0 (Poisson summation)
for k in [10, 100, 1000, 10**4]:
    m = int(12*math.sqrt(k))+5; j = np.arange(-m, m+1)
    s1 = np.exp(-j**2/k).sum()
    check(f"4 k={k}: log sum - log(pi k) = {2*math.log(s1)-math.log(math.pi*k):.2e}", abs(2*math.log(s1)-math.log(math.pi*k)) < 1e-6)

# 5. Gibbs: H(P) <= log Z + E_P|j|^2/k, for laws centred far off zero (start sqrt(k) z_R = O(sqrt k))
def H(p):
    p = p[p > 0]; return -(p*np.log(p)).sum()
viol = 0
for _ in range(300):
    k = int(rng.choice([16, 64, 256])); m = int(6*math.sqrt(k)); g = np.arange(-m, m+1)
    J1, J2 = np.meshgrid(g, g, indexing='ij'); R2 = J1**2+J2**2
    cen = rng.uniform(-2, 2, 2)*math.sqrt(k); sig = rng.uniform(.3, 2)*math.sqrt(k)
    P = np.exp(-((J1-cen[0])**2+(J2-cen[1])**2)/(2*sig**2)); P /= P.sum()
    Z = np.exp(-R2/k).sum()
    viol += H(P.ravel()) > math.log(Z)+(P*R2).sum()/k+1e-9
    viol += (P*R2).sum()/k > 4*4+2*4+1   # second moment O(k) even off centre
check("5 Gibbs bound holds and E|j|^2/k stays O(1) for off-centre knot laws (300 cases)", viol == 0)

# 6. symmetric rounding of complex frequencies to Gaussian integers
def sround(w):
    f = lambda t: np.sign(t)*np.floor(np.abs(t)+0.5)    # odd rounding, ties away from 0
    return f(w.real)+1j*f(w.imag)
bad = 0
for _ in range(500):
    w = (rng.normal(size=20)+1j*rng.normal(size=20))*rng.uniform(.1, 5)
    w = np.concatenate([w, -w, np.array([0.5+0.5j, -0.5-0.5j])])
    q = sround(w); res = w-q
    bad += not np.allclose(np.sort_complex(q), np.sort_complex(-q))
    bad += np.abs(res).max() > math.sqrt(2)/2+1e-12
    bad += np.mean(np.abs(q)**2) > 2*np.mean(np.abs(w)**2)+1+1e-12
    vals, cnt = np.unique(np.round(q, 6), return_counts=True); p = cnt/cnt.sum()
    Hq = H(p); n2 = np.abs(vals)**2
    Zg = sum(math.exp(-(a*a+b*b)) for a in range(-30, 31) for b in range(-30, 31))
    bad += Hq > math.log(Zg)+(p*n2).sum()+1e-9
check("6 rounding keeps symmetry, residual <= 1/sqrt2, second moment <= 2 m2 + 1, entropy <= log Z_G + E|n|^2", bad == 0)

# 7. truncation at depth R = ceil(4k): |z - z_R| <= sqrt2 2^{-R} <= 2 2^{-R} <= e^{-2k}
viol = 0
for k in [1, 2, 5, 10, 30]:
    R = math.ceil(4*k)
    for _ in range(200):
        x, y = rng.random(2); zR = math.floor(x*2**R)/2**R + 1j*math.floor(y*2**R)/2**R
        viol += abs((x+1j*y)-zR) > 2*2.0**-R
    viol += 2*2.0**-R > math.exp(-2*k)
check("7 truncation error <= 2 2^{-R} <= e^{-2k} at R = ceil(4k)", viol == 0)

# 8. refinement on a reading: heating extra entropy E by T adds length T E and squared distance T^2 E;
#    the centre (mean) has length = mean length, squared distance <= mean squared distance (Jensen)
viol = 0
for _ in range(500):
    T = rng.uniform(.1, 3); E = rng.exponential(5, 40); w = rng.dirichlet(np.ones(40))
    lengths = T*E; d2 = T**2*E
    # model: each boundary reading = point in R^40 with coordinate i heated by T on length E_i (sqrt-length coords)
    pts = np.diag(T*np.sqrt(E))
    cen = (w[:, None]*pts).sum(0)
    viol += (cen**2).sum() > (w*d2).sum()+1e-9
    viol += abs((w*lengths).sum() - T*(w*E).sum()) > 1e-9
check("8 centre bounds: length is the mean T E, squared distance at most the mean T^2 E", viol == 0)
print("ALL PASS" if ok else "SOME FAIL")
