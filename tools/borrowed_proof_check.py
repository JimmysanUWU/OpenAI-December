"""Round 75: the Zilber-Pink paper's lem:seed-profile (ZP L8075-8200) borrows the
proof of AC Prop H.10 (prop:Hnorm, AC L15129). Two quantitative steps of the
borrowed setting are tested here; the hypothesis-by-hypothesis comparison is in
HUNT round 75.

1 Covectors from the polarization (ZP Section G4): if monodromy translates of
  integral Hodge vectors v_i span the rational fiber and Q is a nondegenerate
  integral form, the covectors Q(v_i, .) span the dual, are integral, and the
  Smith divisors of the full-rank covector shear are those of Q times those of
  the vector shear, so they stay bounded when the seed is fixed.
  Control: a degenerate Q loses rank.
2 Mean change in log radius (ZP L8188-8196): for f on the annulus
  rho0 <= |z| <= a, the circular means satisfy
  |m(a) - m(rho0)|^2 <= log(a/rho0) / (2 pi) * Dirichlet energy.
  With energy o(1/k) and rho0 = e^{-C'k} this gives o(1).
  Control: log(a/rho0) is needed, a bound by the energy alone fails for the
  harmonic function log|z|.
"""
import math
import numpy as np
rng = np.random.default_rng(75)
ok = True
def check(name, c):
    global ok
    ok &= bool(c); print(("PASS " if c else "FAIL ") + name)

def smith_diag(A):
    A = [list(map(int, r)) for r in A]
    n, m = len(A), len(A[0]); d = []
    t = 0
    while t < min(n, m):
        piv = None
        for i in range(t, n):
            for j in range(t, m):
                if A[i][j] and (piv is None or abs(A[i][j]) < abs(A[piv[0]][piv[1]])):
                    piv = (i, j)
        if piv is None: break
        i, j = piv
        A[t], A[i] = A[i], A[t]
        for r in A: r[t], r[j] = r[j], r[t]
        done = False
        while not done:
            done = True
            for i in range(t+1, n):
                q = A[i][t] // A[t][t]
                for j in range(m): A[i][j] -= q*A[t][j]
                if A[i][t]:
                    A[t], A[i] = A[i], A[t]; done = False
            for j in range(t+1, m):
                q = A[t][j] // A[t][t]
                for i in range(n): A[i][j] -= q*A[i][t]
                if A[t][j]:
                    for r in A: r[t], r[j] = r[j], r[t]
                    done = False
            if done:
                for i in range(t+1, n):
                    for j in range(t+1, m):
                        if A[i][j] % A[t][t]:
                            for jj in range(m): A[t][jj] += A[i][jj]
                            done = False; break
                    if not done: break
        d.append(abs(A[t][t])); t += 1
    return d

c1 = True
for _ in range(200):
    n = int(rng.integers(2, 6))
    S = rng.integers(-3, 4, size=(n, n)); Q = S + S.T + 2*n*np.eye(n, dtype=int)   # integral, nondegenerate
    if round(np.linalg.det(Q)) == 0: continue
    V = rng.integers(-3, 4, size=(n, n))                                            # columns: translates
    if round(np.linalg.det(V)) == 0: continue
    C = Q @ V                                                                       # columns: Q(v_i, .)
    dv, dq, dc = smith_diag(V), smith_diag(Q), smith_diag(C)
    c1 &= np.linalg.matrix_rank(C) == n
    c1 &= math.prod(dc) == math.prod(dv)*math.prod(dq)
    c1 &= max(dc) <= math.prod(dv)*math.prod(dq)
Qd = np.array([[1, 1], [1, 1]]); V = np.eye(2, dtype=int)
c1 &= np.linalg.matrix_rank(Qd @ V) == 1
check("1 polarization covectors: full rank, integral, Smith product = product for vectors times product for Q (200 cases); control: degenerate Q drops rank", c1)

def annulus_test(f, rho0, a, nr=4000, nt=256):
    t = np.linspace(math.log(rho0), math.log(a), nr)       # t = log r
    th = np.linspace(0, 2*math.pi, nt, endpoint=False)
    T, TH = np.meshgrid(t, th, indexing='ij')
    F = f(np.exp(T), TH)
    dt = t[1] - t[0]; dth = th[1] - th[0]
    Ft = np.gradient(F, dt, axis=0)
    Fth = (np.roll(F, -1, axis=1) - np.roll(F, 1, axis=1))/(2*dth)
    E = np.trapezoid(np.sum(Ft**2 + Fth**2, axis=1)*dth, t)   # conformal: energy in (t, theta)
    m = F.mean(axis=1)
    return (m[-1] - m[0])**2, math.log(a/rho0)/(2*math.pi)*E

c2 = True; worst = 0
for _ in range(60):
    rho0 = math.exp(-float(rng.uniform(2, 12))); a = float(rng.uniform(0.2, 1.0))
    cs = rng.normal(size=6); ph = rng.uniform(0, 2*math.pi, 3)
    def f(r, th, cs=cs, ph=ph):
        lr = np.log(r)
        return (cs[0]*lr + cs[1]*np.sin(lr) + cs[2]*lr**2/10 + cs[3]*r*np.cos(th + ph[0])
                + cs[4]*np.sin(2*th + ph[1])*np.cos(lr) + cs[5]*np.tanh(lr)*np.cos(th + ph[2]))
    lhs, rhs = annulus_test(f, rho0, a)
    worst = max(worst, lhs/rhs)
    c2 &= lhs <= rhs*(1 + 1e-3)
ratios = []; sharp = True
for L in (10, 40, 160):
    lhs, rhs = annulus_test(lambda r, th: np.log(r), math.exp(-L), 1.0)
    sharp &= abs(lhs/rhs - 1) < 1e-3
    ratios.append(lhs/(rhs*2*math.pi/L))      # |m(a)-m(rho0)|^2 / E
grows = ratios[1] > 3.5*ratios[0] and ratios[2] > 3.5*ratios[1]
check(f"2 mean change in log radius: |m(a)-m(rho0)|^2 <= log(a/rho0) E / 2pi on 60 random functions (largest ratio {worst:.3f}); log|z| is the equality case; control: the ratio to the energy alone grows like log(a/rho0) ({', '.join(f'{x:.1f}' for x in ratios)})", c2 and sharp and grows)
c2b = True
for C in (1, 2, 4):
    vals = [C*k*(1/(k*math.log(k+2))) for k in (10, 100, 10**4, 10**8)]
    c2b &= all(x > y for x, y in zip(vals, vals[1:]))
check("2b log(a/rho0) = O(k) times energy o(1/k) tends to zero (energy 1/(k log k) for C' = 1, 2, 4)", c2b)
print("ALL PASS" if ok else "SOME FAIL")
