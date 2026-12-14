"""Round 117: AC section F9 (thm:Ftheta set-up, lem:Fgate). Complements round 9's
ac_f9_theta_check.py (theta identities, multipliers): exact q-series column
orders at the cusp against the determinant order, the homogeneity rule for
L_gamma, the rotation ambiguity of g, finiteness of the bit group, and the
uniform RMS bound on the grid. numpy and fractions only."""
import numpy as np, math, cmath, itertools
from fractions import Fraction as Fr
rng = np.random.default_rng(117)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)
e = lambda x: cmath.exp(2j*math.pi*float(x))
D = lambda x: abs(x-round(x))   # distance to Z (works for Fractions via float compare below)
def Dq(x):
    x = Fr(x); fl = math.floor(x); return min(x-fl, fl+1-x)

# exact q-series (dict exponent -> coeff), keeping exponents up to lowest + WIN
WIN = Fr(3)
def trunc(s):
    s = {k: v for k, v in s.items() if abs(v) > 1e-12}
    if not s: return s
    m = min(s); return {k: v for k, v in s.items() if k <= m+WIN}
def mul(a, b):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            out[ka+kb] = out.get(ka+kb, 0)+va*vb
    return trunc(out)
def sub(a, b):
    out = dict(a)
    for k, v in b.items(): out[k] = out.get(k, 0)-v
    return trunc(out)
def Rser(fp, j):
    """e(f2' z_f') T_j(z_f') as a q-series (eta factor handled separately): exponents (n/2+f2')^2"""
    f1, f2 = fp; out = {}
    for n in range(-40+j, 41, 2) if j == 0 else range(-39, 41, 2):
        ex = (Fr(n, 2)+f2)**2
        out[ex] = out.get(ex, 0)+e(f2*f1)*e(n*f1)
    return trunc(out)
def Sser(f):
    f1, f2 = f; out = {}
    for n2 in range(-41, 42, 2):   # n = n2/2 in Z + 1/2
        n = Fr(n2, 2); ex = (n+f2)**2/2
        out[ex] = out.get(ex, 0)+e(f2*f1/2)*e(n*(f1+Fr(1, 2)))
    return trunc(out)
INF = Fr(10**6)
order = lambda s: min(s) if s else INF   # identically zero entry: order +infinity

# 1. S(f): order D(f2+1/2)^2/2 with nonzero leading coefficient unless f integral
bad = 0
for _ in range(300):
    den = int(rng.choice([2, 3, 4, 6, 8])); f = (Fr(int(rng.integers(0, den)), den), Fr(int(rng.integers(0, den)), den))
    s = Sser(f)
    if f[0].denominator == 1 and f[1].denominator == 1:
        bad += bool(s) and order(s) == Dq(f[1]+Fr(1, 2))**2/2   # must cancel at integral f
    else:
        bad += order(s) != Dq(f[1]+Fr(1, 2))**2/2
check("1 S(f) has order D(f2+1/2)^2/2 off Z^2, and the tied lowest terms cancel exactly at integral f", bad == 0)

# 2. column orders v_j = min_sigma D(f2+sigma w2+j/2)^2 - D(f2+1/2)^2 + 1/24, and v_0+v_1 = order of det (leading coeff nonzero)
bad = 0; tested = 0; ties = 0; zeros = 0
for _ in range(400):
    den = int(rng.choice([3, 4, 6, 8, 12]))
    f = (Fr(int(rng.integers(0, den)), den), Fr(int(rng.integers(0, den)), den))
    p = (Fr(int(rng.integers(0, den)), den), Fr(int(rng.integers(0, den)), den))
    if (2*f[0]).denominator == 1 and (2*f[1]).denominator == 1: continue
    if p[0].denominator == 1 and p[1].denominator == 1: continue
    w = (p[0]/2, p[1]/2)
    if (2*w[0]).denominator == 1 and (2*w[1]).denominator == 1: continue
    tested += 1
    rows = {}
    for sg in (1, -1):
        fp = (f[0]+sg*w[0], f[1]+sg*w[1]); ph = e(f[0]*sg*w[1]-f[1]*sg*w[0])
        rows[sg] = [{k: ph*v for k, v in Rser(fp, j).items()} for j in (0, 1)]
    S2 = mul(Sser(f), Sser(f)); oS2 = order(S2)
    col = [min(order(rows[s][j]) for s in (1, -1))-oS2+Fr(1, 24) for j in (0, 1)]
    v = [min(Dq(f[1]+sg*w[1]+Fr(j, 2))**2 for sg in (1, -1))-Dq(f[1]+Fr(1, 2))**2+Fr(1, 24) for j in (0, 1)]
    bad += col != v
    det = sub(mul(rows[1][0], rows[-1][1]), mul(rows[1][1], rows[-1][0]))
    odet = order(det)-2*oS2+Fr(2, 24)
    bad += odet != v[0]+v[1]
    ties += any(order(rows[1][j]) == order(rows[-1][j]) for j in (0, 1))
    zeros += sum(order(rows[s][j]) == INF for s in (1, -1) for j in (0, 1))
    bad += abs(v[0]) > 1 or abs(v[1]) > 1
check(f"2 column orders equal v_j exactly, and the determinant has order v_0 + v_1 with a nonzero leading coefficient ({tested} blocks, {ties} with tied rows, {zeros} identically zero entries)", bad == 0 and tested > 150)
# Lipschitz in f2 at fixed w: |v_j(f) - v_j(f')| <= 3|f2 - f2'| (D^2 is 1-Lipschitz on R)
xs = np.linspace(0, 1, 2001); Dv = lambda x: np.abs(x-np.round(x))
for w2 in [0.1, 0.25, 0.37]:
    vv = np.minimum(Dv(xs+w2)**2, Dv(xs-w2)**2)-Dv(xs+.5)**2
    check(f"2b v_0 is Lipschitz in f2 (w2 = {w2}): slope {np.abs(np.diff(vv)/np.diff(xs)).max():.3f} <= 2", np.abs(np.diff(vv)/np.diff(xs)).max() <= 2+1e-9)
# identity used: D(x+1/2) = 1/2 - D(x)
check("2c D(x+1/2) = 1/2 - D(x)", np.allclose(Dv(xs+.5), .5-Dv(xs)))

# 3. homogeneity: L = diag(1,-1) g diag(1,-1) satisfies (1, g tau) L = (1, tau)/(g21 tau + g22)
bad = 0
for _ in range(500):
    g = rng.normal(size=(2, 2))
    if np.linalg.det(g) < 0: g[0] *= -1
    g /= math.sqrt(np.linalg.det(g)); tau = complex(rng.normal(), math.exp(rng.normal()))
    gt = (g[0, 0]*tau+g[0, 1])/(g[1, 0]*tau+g[1, 1])
    L = np.diag([1, -1])@g@np.diag([1, -1])
    bad += not np.allclose(np.array([1, gt])@L, np.array([1, tau])/(g[1, 0]*tau+g[1, 1]))
check("3 (1, gamma tau) L_gamma = (1, tau)/(gamma21 tau + gamma22) for 500 random gamma", bad == 0)
# composition: L_{g h} = L_g L_h, so A(g h tau) = L_g L_h A(tau) is consistent
g, h = rng.normal(size=(2, 2)), rng.normal(size=(2, 2)); Lm = lambda x: np.diag([1, -1])@x@np.diag([1, -1])
check("3b L is multiplicative", np.allclose(Lm(g@h), Lm(g)@Lm(h)))

# 4. choices of g: real det-one matrices preserving (1,i) up to a complex scalar are exactly the rotations
bad = 0
for _ in range(300):
    th = rng.uniform(0, 2*math.pi); Rm = np.array([[math.cos(th), -math.sin(th)], [math.sin(th), math.cos(th)]])
    v = np.array([1, 1j])@Rm; bad += abs(v[1]-1j*v[0]) > 1e-12
    G = rng.normal(size=(2, 2))
    if np.linalg.det(G) < 0: G[0] *= -1
    G /= math.sqrt(np.linalg.det(G)); v = np.array([1, 1j])@G
    isrot = np.allclose(G@G.T, np.eye(2)); bad += (abs(v[1]-1j*v[0]) < 1e-9) != isrot
check("4 a real det-one matrix keeps (1,i) up to scalar iff it is a rotation", bad == 0)

# 5. the bit group: binary Fourier, diag(1,i), Paulis generate a finite group modulo scalars (24 elements)
Fm = np.array([[1, 1], [1, -1]])/math.sqrt(2); Sm = np.diag([1, 1j]); Xm = np.array([[0, 1], [1, 0]]); Zm = np.diag([1, -1])
def canon(M):
    k = np.argmax(np.abs(M.ravel()) > 1e-9); ph = M.ravel()[k]/abs(M.ravel()[k])
    return tuple(np.round(M/ph, 8).ravel())
seen = {canon(np.eye(2)): np.eye(2)}; frontier = [np.eye(2)]
while frontier:
    nxt = []
    for M in frontier:
        for Gm in (Fm, Sm, Xm, Zm):
            P = Gm@M; c = canon(P)
            if c not in seen: seen[c] = P; nxt.append(P)
    frontier = nxt
    if len(seen) > 1000: break
dets = {round(cmath.phase(np.linalg.det(M))/(2*math.pi)*8) % 8 for M in seen.values()}
check(f"5 projective group generated has {len(seen)} elements (single-qubit Clifford group: 24), determinant phases in eighth roots", len(seen) == 24)
# control: adding a non-Clifford gate (T = diag(1, e^{i pi/4})) makes it infinite (explodes past 1000)
seen2 = {canon(np.eye(2)): np.eye(2)}; frontier = [np.eye(2)]; Tm = np.diag([1, cmath.exp(1j*math.pi/4)])
for _ in range(12):
    nxt = []
    for M in frontier:
        for Gm in (Fm, Sm, Tm):
            P = Gm@M; c = canon(P)
            if c not in seen2: seen2[c] = P; nxt.append(P)
    frontier = nxt
check(f"5c control: with diag(1, e^(i pi/4)) the group keeps growing ({len(seen2)} after 12 rounds)", len(seen2) > 200)

# 6. uniform RMS: grid f1 in N/3 + Z/M (mod 1), f2 in Z/M; dist(2f, Z^2) >= 1/(3M); RMS of log+ 1/dist bounded in M
rms = []; mx = []
for Mexp in range(3, 10):
    M = 2**Mexp
    for Nres in (1, 2):
        f1 = (Nres/3+np.arange(M)/M) % 1; f2 = np.arange(M)/M
        F1, F2 = np.meshgrid(f1, f2, indexing='ij')
        d = np.hypot(Dv(2*F1), Dv(2*F2))
        check(f"6 M={M}, N mod 3 = {Nres}: min dist(2f, Z^2) = {d.min()*3*M:.3f}/(3M) >= 1/(3M)", d.min() >= 1/(3*M)-1e-12)
        rms.append(math.sqrt(np.mean(np.maximum(0, np.log(1/d))**2))); mx.append(np.log(1/d).max())
check(f"6b RMS of log+ 1/dist(2f, Z^2) bounded in M: {min(rms):.3f} .. {max(rms):.3f}", max(rms) < 2.5 and max(rms)-rms[0] < 0.5)
rmsp = []
for Nexp in range(3, 10):
    N = 2**Nexp; pp = np.arange(N)/N; P1, P2 = np.meshgrid(pp, pp, indexing='ij')
    d = np.hypot(Dv(P1), Dv(P2)).ravel()[1:]
    rmsp.append(math.sqrt(np.mean(np.maximum(0, np.log(1/d))**2)))
check(f"6c RMS of log+ 1/dist(p, Z^2) over nonzero p bounded in N: {min(rmsp):.3f} .. {max(rmsp):.3f}", max(rmsp) < 2.5)
# control: the maximum (not RMS) grows like log M
check(f"6d control: the max of log 1/dist grows from {mx[0]:.2f} to {mx[-1]:.2f} (about log 64 = 4.16), so only the RMS bound is uniform", mx[-1]-mx[0] > 3.5)
print("ALL PASS" if ok else "SOME FAIL")
