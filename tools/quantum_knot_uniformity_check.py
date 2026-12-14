"""Round 71: uniformity and limit order in AC lem:Fquantum (Section F11), the
grid of Section F9 and the time window of thm:Ftheta (Section F14).

1 Exit moments: Brownian motion in the plane minus disks of radius e^{-2k} about
  the translated lattice z_{n+beta}, run by walk on spheres until it hits a disk.
  The proof of lem:Fquantum needs E|zeta - z_0|^4 = O(k^2) uniformly; we check
  that E|zeta - z_0|^4 / k^2 stays bounded for k = 1..12 and three lattice shapes,
  and that P(|zeta - z_0| > A sqrt k) decays in A at the same rate for every k.
  Control: disks of radius e^{-k^2} (not e^{-Ck}) make the ratio grow with k.
2 The grid avoids the half-lattice: with b = (N/3, 0) and M a power of two, the
  f-mesh (1/3 + Z/M) x (Z/M) (or 2/3 + Z/M, as N mod 3 varies; symmetric, round 83) never meets (1/2)Z^2, its distance to it is at
  least 1/(3M), and the root mean square of log(1/dist(z_f, (1/2)Lambda)) over
  the grid stays bounded as M grows although the maximum grows like log M.
  So the log singular value bound of lem:Fgate can be uniform in M only as an
  RMS statement, which is how the paper states it. Control: M = 3 * 2^j hits.
3 Gamma(3) fixes b = (N/3, 0) modulo N.
4 Time window of thm:Ftheta: with J(G) = O(1/k), d(F,G) = o(sqrt r), r = log k,
  the EVI bounds give d(F_t,F) = o(sqrt r) and J(F_t) = o(r/t) exactly when
  t = o(kr); at t = kr the distance term sqrt(2 t J(G)) is of order sqrt r.
"""
import math
import numpy as np

rng = np.random.default_rng(71)
ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)

# ---------- 1 exit moments by walk on spheres ----------
def exit_displacements(tau, beta, logeps, z0, npaths, maxit=400000):
    eps = math.exp(logeps)
    z = np.full(npaths, z0, dtype=complex)
    active = np.ones(npaths, bool)
    it = 0
    while active.any() and it < maxit:
        it += 1
        za = z[active]
        v = za.imag/tau.imag; u = za.real - v*tau.real
        best = np.full(za.shape, np.inf)
        for du in (-1, 0, 1):
            for dv in (-1, 0, 1):
                n1 = np.round(u - beta[0]) + du; n2 = np.round(v - beta[1]) + dv
                c = (n1 + beta[0]) + tau*(n2 + beta[1])
                best = np.minimum(best, np.abs(za - c))
        r = best - eps
        done = r < 1e-3*eps + 1e-300
        step = np.where(done, 0.0, r)
        ang = rng.uniform(0, 2*np.pi, size=za.shape)
        za = za + step*np.exp(1j*ang)
        z[active] = za
        idx = np.flatnonzero(active)
        active[idx[done]] = False
    return np.abs(z - z0), active.sum()

c1 = True; rows = []
taus = (1j, 0.3 + 1.2j, -0.4 + 0.9j)
beta = (0.31, 0.17)
for tau in taus:
    for k in (1, 2, 4, 8, 12):
        z0 = complex(rng.uniform(0, 1), 0) + tau*rng.uniform(0, 1)
        d, left = exit_displacements(tau, beta, -2.0*k, z0, 3000)
        m4 = np.mean(d**4)/k**2
        tails = [np.mean(d > A*math.sqrt(k)) for A in (2, 4)]
        rows.append((round(tau.real, 1), k, round(float(m4), 2), [round(float(t), 4) for t in tails]))
        c1 &= left == 0 and tails[1] <= 0.01
for tau in taus:
    vals = [r[2] for r in rows if r[0] == round(tau.real, 1)]
    c1 &= max(vals[1:]) <= 3*vals[1] + 1   # bounded in k (no growth like k or k^2)
    c1 &= vals[-1] <= 2.5*vals[2]
# control: radius e^{-k^2}
ctrl = []
for k in (1, 2, 3, 4):
    d, left = exit_displacements(1j, beta, -float(k*k), 0.5 + 0.5j, 3000)
    ctrl.append(float(np.mean(d**4))/k**2)
ctrl_ok = ctrl[-1] > 3*ctrl[1]
check(f"1 E|zeta-z0|^4/k^2 bounded for k = 1..12 on three lattices (max {max(r[2] for r in rows)}); P(|zeta-z0| > 4 sqrt k) <= 0.01 for every k; control radius e^(-k^2) grows {[round(c, 1) for c in ctrl]}", c1 and ctrl_ok)
print("   (Re tau, k, E|zeta-z0|^4/k^2, [P(>2 sqrt k), P(>4 sqrt k)]):", rows)

# ---------- 2 grid avoids the half-lattice ----------
def dist_half(x):
    return np.abs(x*2 - np.round(x*2))/2
c2 = True; rms_list = []; max_list = []
for j in range(3, 13):
    M = 2**j
    f1 = (1/3 + np.arange(M)/M) % 1.0
    f2 = np.arange(M)/M
    F1, F2 = np.meshgrid(f1, f2)
    # exact arithmetic for the avoidance claim: 6M f1 = 2M + 6 i mod 6M is never a multiple of 3M
    i = np.arange(M)
    num = (2*M + 6*i) % (6*M)
    c2 &= np.all(num % (3*M) != 0) and np.min(np.minimum(num % (3*M), 3*M - num % (3*M))) >= 2
    tau = 0.3 + 1.2j
    zf = F1 + tau*F2
    # distance of z_f to (1/2)Lambda, over nearby half-lattice points
    best = np.full(zf.shape, np.inf)
    v = zf.imag/tau.imag; u = zf.real - v*tau.real
    for du in (-1, 0, 1):
        for dv in (-1, 0, 1):
            a = np.round(2*u)/2 + du/2; b = np.round(2*v)/2 + dv/2
            best = np.minimum(best, np.abs(zf - (a + tau*b)))
    L = np.log(np.maximum(1.0, 1/best))
    rms_list.append(math.sqrt(float(np.mean(L**2)))); max_list.append(float(L.max()))
c2 &= max(rms_list) <= 1.2*rms_list[-1] + 1e-9 and abs(rms_list[-1] - rms_list[-3]) < 0.05
c2 &= max_list[-1] - max_list[0] > 0.9*math.log(2**9)
bad = 0
for j in range(2, 8):
    M = 3*2**j
    f1 = (1/3 + np.arange(M)/M) % 1.0
    bad += np.sum(np.isclose(dist_half(f1), 0, atol=1e-12))
c2 &= bad > 0
check(f"2 mesh (1/3 + Z/M) x Z/M avoids (1/2)Z^2 with margin >= 1/(3M); RMS of log(1/dist) bounded {[round(x, 3) for x in rms_list[::3]]} while max grows {[round(x, 2) for x in max_list[::3]]}; control M = 3*2^j hits", c2)

# ---------- 3 Gamma(3) fixes b ----------
c3 = True
for _ in range(2000):
    N = 2**int(rng.integers(2, 12))
    u, v = (int(x) for x in rng.integers(-5, 6, size=2))
    g11, g21 = 1 + 3*u, 3*v   # first column of an element of Gamma(3); only it acts on b
    b = np.array([N/3, 0.0])
    gb = np.array([g11*b[0], g21*b[0]])
    diff = (gb - b) % N
    c3 &= np.allclose(np.minimum(diff, N - diff), 0, atol=1e-9)
check("3 Gamma(3) fixes b = (N/3, 0) modulo N (first column 1 mod 3, 0 mod 3)", c3)

# ---------- 4 time window ----------
c4 = True
for k in (1e3, 1e6, 1e12, 1e24, 1e48):
    r = math.log(k)
    delta = r**0.45        # o(sqrt r)
    for alpha in (0.2, 0.6, 0.9):
        t = k*r**alpha
        dist_term = 2*delta + math.sqrt(2*t*(1/k))
        energy = 1/k + delta**2/(2*t)
        c4 &= dist_term/math.sqrt(r) < 2*r**-0.05 + math.sqrt(2)*r**((alpha - 1)/2) + 1e-12
        c4 &= energy/(r/t) <= r**(alpha - 1) + r**-0.1
vals_ok = [math.sqrt(2*(k*math.log(k))/k)/math.sqrt(math.log(k)) for k in (1e6, 1e48)]
c4 &= all(abs(v - math.sqrt(2)) < 1e-12 for v in vals_ok)
check("4 EVI window: distance o(sqrt r) and J(F_t) = o(r/t) for t = k r^alpha, alpha < 1; at t = kr the distance term stays sqrt 2 times sqrt r", c4)

print("ALL PASS" if ok else "SOME FAIL")
