"""Round 68: AC prop:Fcheap (Section F10, transport energy after cusp correction).

Checks the metric steps of the proof in CAT(0) model spaces: the hyperbolic
plane H^2, products of H^2 (whose flats model the diagonal apartment) and the
symmetric space P_3 of positive definite matrices.

1 Busemann step: for a geodesic ray r from I_* of speed a and t = L/T,
  d(I,r(L))^2 - a^2 L^2 <= (1-t) d(I,I_*)^2 + t (d(I,r(T))^2 - a^2 T^2),
  and (d(I,r(T))^2 - a^2 T^2)/(2T) -> a*beta(I) (scaled Busemann b_*), giving
  (d(I,r(L))^2 - d(I_*,r(L))^2)/(2L) <= b_*(I) - b_*(I_*) + d(I,I_*)^2/(2L).
2 Four-point bound d(x,p)^2 + d(y,q)^2 - d(x,q)^2 - d(y,p)^2 <= 2 d(x,y) d(p,q).
3 Busemann difference: for two rays from one point of a flat with velocities
  v, v', |(b-b')(x) - (b-b')(y)| <= |v - v'| d(x,y), via the four-point bound
  divided by 2T.
4 Product formula: in a product, the scaled Busemann function of a ray with
  zero speed in one factor does not change along that factor; and the digit
  bookkeeping: per-digit length sqrt(2 log 2) squares to 2 log M in total, the
  geometric sum is independent of M, and L = k log M makes d^2/(2L) = 1/k.
5 Sine-square cutoff (C3) J(f_t)+J(g_t)-J(f)-J(g) <= int d^2 |theta'|^2 for
  curves in R^m (exact computation) and in H^2 (discretised), with J = 1/2 int |u'|^2;
  control: a constant offset gives exactly half the right side, so the
  constant cannot be halved.
"""
import math
import numpy as np

rng = np.random.default_rng(68)
ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)

# ---------- hyperbolic plane (upper half plane) ----------
def dH(z, w):
    return 2*np.arcsinh(abs(z - w)/(2*math.sqrt(z.imag*w.imag)))
def rand_H():
    return complex(rng.normal(), math.exp(rng.normal()))
def to_hyp(z):
    w = (z - 1j)/(z + 1j); r2 = abs(w)**2
    return np.array([(1 + r2)/(1 - r2), 2*w.real/(1 - r2), 2*w.imag/(1 - r2)])
def from_hyp(p):
    w = complex(p[1], p[2])/(1 + p[0])
    return 1j*(1 + w)/(1 - w)
def geo_H(z, w, t):
    # point at fraction t on the geodesic from z to w, in the hyperboloid model
    D = dH(z, w)
    if D < 1e-14: return z
    p, q = to_hyp(z), to_hyp(w)
    return from_hyp((math.sinh((1 - t)*D)*p + math.sinh(t*D)*q)/math.sinh(D))

# geodesic interpolation sanity
g_ok = True
for _ in range(200):
    z, w = rand_H(), rand_H(); t = rng.uniform()
    m = geo_H(z, w, t)
    D = dH(z, w)
    g_ok &= abs(dH(z, m) - t*D) < 1e-7*max(1, D) and abs(dH(m, w) - (1-t)*D) < 1e-7*max(1, D)

# ---------- 1 Busemann step ----------
c1 = True
for _ in range(400):
    # ray in H^2: from I_* = i, vertical, speed a: r(s) = i e^{a s}; Busemann beta(z) = -log Im z
    a = rng.uniform(0.05, 1.0)
    I = rand_H(); Is = 1j
    d0 = dH(I, Is)
    beta = -math.log(I.imag)
    for L in (0.5, 2.0, 10.0):
        r = lambda s: 1j*math.exp(a*s)
        lhs = (dH(I, r(L))**2 - dH(Is, r(L))**2)/(2*L)
        rhs = a*beta + d0**2/(2*L)
        c1 &= lhs <= rhs + 1e-9
        for T in (L*2, L*10, L*100):
            t = L/T
            if a*T > 300: continue
            c1 &= dH(I, r(L))**2 - a*a*L*L <= (1-t)*d0**2 + t*(dH(I, r(T))**2 - a*a*T*T) + 1e-8
    T = 250/a
    lim = (dH(I, 1j*math.exp(a*T))**2 - (a*T)**2)/(2*T)
    c1 &= abs(lim - a*beta) < 5e-2*max(1, abs(a*beta)) + (d0**2)/(2*T)*1.01
check(f"1 Busemann step: CN inequality along the ray, limit a*beta, (F10) per-width bound in H^2 (geodesics exact: {g_ok})", c1 and g_ok)

# ---------- P_3 ----------
def sqrtm_inv(A):
    w, V = np.linalg.eigh(A); return (V/np.sqrt(w)) @ V.T
def dP(A, B):
    S = sqrtm_inv(A); w = np.linalg.eigvalsh(S @ B @ S)
    return math.sqrt(np.sum(np.log(w)**2))
def rand_P(n=3, s=1.0):
    X = rng.normal(size=(n, n))*s; X = (X + X.T)/2
    w, V = np.linalg.eigh(X); return (V*np.exp(w)) @ V.T

# ---------- 2 four-point bound ----------
c2 = True; worst = -1e9
for _ in range(3000):
    x, y, p, q = (rand_P(3, rng.uniform(0.2, 1.5)) for _ in range(4))
    lhs = dP(x, p)**2 + dP(y, q)**2 - dP(x, q)**2 - dP(y, p)**2
    rhs = 2*dP(x, y)*dP(p, q)
    worst = max(worst, lhs - rhs); c2 &= lhs <= rhs + 1e-9
for _ in range(3000):
    x, y, p, q = (rand_H() for _ in range(4))
    c2 &= dH(x, p)**2 + dH(y, q)**2 - dH(x, q)**2 - dH(y, p)**2 <= 2*dH(x, y)*dH(p, q) + 1e-9
check(f"2 four-point bound in P_3 and H^2 (6000 quadruples, worst lhs-rhs {worst:.3f})", c2)

# ---------- 3 Busemann difference for two rays in a flat of P_3 ----------
c3 = True
for _ in range(300):
    v = rng.normal(size=3); v -= v.mean(); v *= rng.uniform(0.1, 0.5)/np.linalg.norm(v)
    dv = rng.normal(size=3); dv -= dv.mean(); dv *= rng.uniform(1e-3, 0.1)/np.linalg.norm(dv)
    vp = v + dv
    x, y = rand_P(3, 0.5), rand_P(3, 0.5)
    dxy = dP(x, y)
    for T in (5.0, 15.0, 30.0):
        p, q = np.diag(np.exp(T*v)), np.diag(np.exp(T*vp))
        dpq = dP(p, q)
        c3 &= abs(dpq - T*np.linalg.norm(dv)) < 1e-6*T   # rays from one point of a flat
        alt = (dP(x, p)**2 - dP(x, q)**2) - (dP(y, p)**2 - dP(y, q)**2)
        c3 &= abs(alt)/(2*T) <= np.linalg.norm(dv)*dxy + 1e-7
check("3 |(b-b')(x)-(b-b')(y)| <= |v-v'| d(x,y): four-point sum over 2T for diagonal rays in P_3, T up to 30", c3)

# ---------- 4 product formula and digit bookkeeping ----------
c4 = True
for _ in range(500):
    a1 = rng.uniform(0.1, 1); x1 = rand_H(); x2, x2b = rand_H(), rand_H()
    T = 200/a1
    def dprod(u, w): return math.hypot(dH(u[0], w[0]), dH(u[1], w[1]))
    r = (1j*math.exp(a1*T), 1j)       # zero speed in the second factor
    s1 = (dprod((x1, x2), r)**2 - (a1*T)**2)/(2*T)
    s2 = (dprod((x1, x2b), r)**2 - (a1*T)**2)/(2*T)
    c4 &= abs(s1 - s2) < (dH(x2, 1j)**2 + dH(x2b, 1j)**2)/(2*T) + 1e-6
    c4 &= abs(s1 - a1*(-math.log(x1.imag))) < 0.05 + dH(x2, 1j)**2/T
for M in (2, 16, 2**10, 2**20):
    digits = int(math.log2(M))
    c4 &= abs(digits*2*math.log(2) - 2*math.log(M)) < 1e-9
    k = 7.0
    tot = sum(2.0**-j for j in range(1, digits+1))*math.sqrt(2*math.log(2))/k
    c4 &= tot <= math.sqrt(2*math.log(2))/k
    L = k*math.log(M); c4 &= abs(2*math.log(M)/(2*L) - 1/k) < 1e-12
check("4 product formula (zero-speed factor leaves b' unchanged); digits sum to 2 log M; geometric sum independent of M; L = k log M gives 1/k", c4)

# ---------- 5 sine-square cutoff ----------
def energy_R(u, h):
    return 0.5*np.sum(np.sum(np.diff(u, axis=0)**2, axis=1))/h
c5 = True; ctrl = False
n = 4001; s = np.linspace(0, 1, n); h = s[1] - s[0]
for _ in range(100):
    m = 3
    f = np.cumsum(rng.normal(size=(n, m))*0.05, axis=0) + rng.normal(size=m)
    g = np.cumsum(rng.normal(size=(n, m))*0.05, axis=0) + rng.normal(size=m)*2
    th = (math.pi/2)*np.clip((s - 0.3)/0.4, 0, 1)
    for tt, name in ((np.sin(th)**2, "sin"),):
        ft = f + tt[:, None]*(g - f); gt = g + tt[:, None]*(f - g)
        lhs = energy_R(ft, h) + energy_R(gt, h) - energy_R(f, h) - energy_R(g, h)
        dd = np.sum((g - f)**2, axis=1)
        rhs = np.sum(0.5*(dd[1:] + dd[:-1])*(np.diff(th)/h)**2)*h
        c5 &= lhs <= rhs*(1 + 1e-3) + 1e-9
# control: for a constant offset g = f + w the left side is exactly half the right side,
# so the bound is sharp up to the factor 2 and a right side scaled by 0.45 fails
f = np.cumsum(rng.normal(size=(n, 3))*0.05, axis=0); g = f + np.array([1.0, -2.0, 0.5])
th = (math.pi/2)*np.clip((s - 0.3)/0.4, 0, 1); tt = np.sin(th)**2
ft = f + tt[:, None]*(g - f); gt = g + tt[:, None]*(f - g)
lhs = energy_R(ft, h) + energy_R(gt, h) - energy_R(f, h) - energy_R(g, h)
dd = np.sum((g - f)**2, axis=1); rhs = np.sum(0.5*(dd[1:] + dd[:-1])*(np.diff(th)/h)**2)*h
ctrl = abs(lhs/rhs - 0.5) < 1e-3 and lhs > 0.45*rhs
# H^2 curves
cH = True
n = 801; s = np.linspace(0, 1, n); h = s[1] - s[0]
def energy_H(path): return 0.5*sum(dH(path[i], path[i+1])**2 for i in range(len(path)-1))/h
for _ in range(25):
    f0, f1, g0, g1 = rand_H(), rand_H(), rand_H(), rand_H()
    f = [geo_H(f0, f1, x) for x in s]; g = [geo_H(g0, g1, x) for x in s]
    th = (math.pi/2)*np.clip((s - 0.25)/0.5, 0, 1); tt = np.sin(th)**2
    ft = [geo_H(f[i], g[i], tt[i]) if 0 < tt[i] < 1 else (f[i] if tt[i] == 0 else g[i]) for i in range(n)]
    gt = [geo_H(g[i], f[i], tt[i]) if 0 < tt[i] < 1 else (g[i] if tt[i] == 0 else f[i]) for i in range(n)]
    lhs = energy_H(ft) + energy_H(gt) - energy_H(f) - energy_H(g)
    dd = np.array([dH(f[i], g[i])**2 for i in range(n)])
    rhs = np.sum(0.5*(dd[1:] + dd[:-1])*(np.diff(th)/h)**2)*h
    cH &= lhs <= rhs*1.01 + 1e-6
check("5 sine-square cutoff (C3) for curves in R^3 (100 cases) and H^2 (25 cases); constant offset gives exactly half, so a right side scaled by 0.45 fails", c5 and cH and ctrl)

print("ALL PASS" if ok else "SOME FAIL")
