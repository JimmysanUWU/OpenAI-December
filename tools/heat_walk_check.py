"""Round 101: AC sec C10 (variational heat flow, heat inequality, regularity tails, disk walk, homogeneous fields). numpy only."""
import numpy as np
rng = np.random.default_rng(101)
ok = True
def rep(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info)

# Convex energies on R^n (a flat CAT(0) space): J1 = 1/2 x^T A x, J2 = sum |x_k| (+ quadratic)
n = 6; Bm = rng.normal(size=(n, n)); A = Bm.T @ Bm / n
J1 = lambda x: 0.5 * x @ A @ x
prox1 = lambda x0, t: np.linalg.solve(np.eye(n) + t*A, x0)
J2 = lambda x: np.sum(np.abs(x)) + 0.1 * x @ x
prox2 = lambda x0, t: np.sign(x0) * np.maximum(np.abs(x0) - t, 0) / (1 + 0.2*t)
# 1. resolvent inequality D(x,y)^2 + D(x,x0)^2 + 2 tau J(x) <= D(x0,y)^2 + 2 tau J(y)
bad = 0
for J, prox in [(J1, prox1), (J2, prox2)]:
    for _ in range(500):
        x0, y = rng.normal(size=n)*2, rng.normal(size=n)*2; t = rng.uniform(.01, 2); x = prox(x0, t)
        bad += np.sum((x-y)**2) + np.sum((x-x0)**2) + 2*t*J(x) > np.sum((x0-y)**2) + 2*t*J(y) + 1e-9
rep("1 resolvent (EVI) inequality for quadratic and l1 energies", bad == 0, f"violations {bad}")
# 2. two step sizes: d(x_i^tau, x_j^sigma)^2 <= 2 J(F0) (|i tau - j sigma| + sqrt(max(tau,sigma)(i tau + j sigma)))
bad = 0; worst = 0
for J, prox in [(J1, prox1), (J2, prox2)]:
    for _ in range(40):
        F0 = rng.normal(size=n)*3; tau, sig = rng.uniform(.01, .3, 2)
        X = [F0]; Y = [F0]
        for _ in range(40): X.append(prox(X[-1], tau)); Y.append(prox(Y[-1], sig))
        for i in range(41):
            for j in range(41):
                lhs = np.sum((X[i]-Y[j])**2); rhs = 2*J(F0)*(abs(i*tau - j*sig) + np.sqrt(max(tau, sig)*(i*tau + j*sig)))
                bad += lhs > rhs + 1e-12; worst = max(worst, lhs/(rhs + 1e-300))
rep("2 two-step-size bound", bad == 0, f"max ratio {worst:.3f}")
# 2b squared displacement over total time u is at most 2 u J(F0)
bad = 0
for J, prox in [(J1, prox1), (J2, prox2)]:
    for _ in range(100):
        F0 = rng.normal(size=n)*3; tau = rng.uniform(.01, .5); x = F0
        for k in range(1, 30):
            x = prox(x, tau); bad += np.sum((x-F0)**2) > 2*k*tau*J(F0) + 1e-9
rep("2b displacement bound 2 u J(F0)", bad == 0)
# 2c the clock martingale: increments -tau w.p. sig/(tau+sig), +sig w.p. tau/(tau+sig) have mean 0
tau, sig = 0.13, 0.41
rep("2c clock increments have mean zero", abs(-tau*sig/(tau+sig) + sig*tau/(tau+sig)) < 1e-15)

# 3. heat inequality in the scalar case: (d_t - Lap)(F-G)^2 = -2|grad(F-G)|^2 <= 0 on a periodic grid (spectral)
N = 64; k = np.fft.fftfreq(N, 1/N); KX, KY = np.meshgrid(k, k); K2 = KX**2 + KY**2
U = rng.normal(size=(N, N)); Uh = np.fft.fft2(U) * (K2 < (N/4)**2)   # band limit so u^2 has no aliasing
u = np.real(np.fft.ifft2(Uh)); ut = np.real(np.fft.ifft2(-K2*Uh))         # u_t = Lap u
lap_u2 = np.real(np.fft.ifft2(-K2*np.fft.fft2(u**2)))
gx = np.real(np.fft.ifft2(1j*KX*Uh)); gy = np.real(np.fft.ifft2(1j*KY*Uh))
rep("3 (d_t - Lap) u^2 = -2|grad u|^2 for a heat solution", np.max(np.abs(2*u*ut - lap_u2 + 2*(gx**2 + gy**2))) < 1e-8)

# 4. Radial bound Lap cosh(a r) <= C a^2 cosh(a r), a >= 1, Euclidean and hyperbolic planes
r = np.linspace(1e-6, 30, 300001); worst = 0
for a in (1, 2, 5, 20):
    eu = (a*a*np.cosh(a*r) + a*np.sinh(a*r)/r) / (a*a*np.cosh(a*r))
    hy = (a*a*np.cosh(a*r) + a*np.sinh(a*r)/np.tanh(r)) / (a*a*np.cosh(a*r))
    worst = max(worst, eu.max(), hy.max())
rep("4a Lap cosh(ar) <= C a^2 cosh(ar) with C <= 3 for a >= 1", worst <= 3, f"max C {worst:.3f}")
# 4b tail Pr(max_{u<=t} r > R) <= 2 exp(C a^2 t - a R), Euclidean BM with generator Lap (dX = sqrt2 dB)
M, t, steps = 20000, 0.5, 500; X = np.zeros((M, 2)); mx = np.zeros(M)
for _ in range(steps):
    X += np.sqrt(2*t/steps) * rng.normal(size=(M, 2)); mx = np.maximum(mx, np.hypot(X[:, 0], X[:, 1]))
okt = True
for R in (2.0, 3.0, 4.0):
    emp = np.mean(mx > R); bound = min(2*np.exp(2*a*a*t - a*R) for a in np.linspace(1, 10, 200))
    okt &= emp <= bound
rep("4b Gaussian tail bound holds (Monte Carlo)", okt)

# 5. Disk exit times for generator Lap: mean rho^2/4, second moment 3 rho^4/32; max deviation of the clock O(rho)
def exit_times(rho, M=20000, dt_frac=5e-5):
    X = np.zeros((M, 2)); T = np.zeros(M); alive = np.ones(M, bool); dt = dt_frac*rho*rho
    while alive.any():
        X[alive] += np.sqrt(2*dt) * rng.normal(size=(alive.sum(), 2)); T[alive] += dt
        alive &= np.hypot(X[:, 0], X[:, 1]) < rho
    return T
tt = exit_times(1.0)
rep("5a mean exit time rho^2/4 (time-step overshoot biases it slightly up)", abs(tt.mean() - 0.25) < 0.006, f"{tt.mean():.4f}")
rep("5b second moment 3 rho^4/32 = 0.09375", abs(np.mean(tt**2) - 3/32) < 0.006, f"{np.mean(tt**2):.4f}")
Ttot = 1.0; zs = []; tt = tt * 0.25 / tt.mean()     # remove the simulation's overshoot bias (Euclidean mean is exactly rho^2/4)
for rho in (0.2, 0.1, 0.05):
    nn = int(Ttot / rho**2); samp = rng.choice(tt, size=(300, nn)) * rho**2
    Z = np.max(np.abs(np.cumsum(samp, axis=1) - rho**2/4*np.arange(1, nn+1)), axis=1)
    zs.append(np.sqrt(np.mean(Z**2)) / rho)
rep("5c ||Z||_2 / rho stays bounded as rho -> 0 (n rho^2 = 1)", max(zs) < 1.0 and np.ptp(zs) < 0.3, " ".join(f"{z:.3f}" for z in zs))

# 6. Repeated circle averages: multiplier J0(rho k)^n -> exp(-n rho^2 k^2/4) (time n rho^2/4)
def J0(x): th = np.linspace(0, np.pi, 4001); return np.trapezoid(np.cos(np.multiply.outer(x, np.sin(th))), th, axis=-1)/np.pi
errs = []
for rho in (0.2, 0.1, 0.05):
    nn = int(1.0/rho**2); kk = np.array([1.0, 2.0, 3.0])
    errs.append(np.max(np.abs(J0(rho*kk)**nn - np.exp(-nn*rho**2*kk**2/4))))
rep("6 iterated circle averages approach heat at time n rho^2/4 (error O(rho^2))", errs[-1] < errs[0]/10, " ".join(f"{e:.1e}" for e in errs))
ctrl = np.max(np.abs(J0(0.05*np.array([1., 2., 3.]))**400 - np.exp(-400*0.05**2*np.array([1., 4., 9.])/8)))
rep("6b control: time n rho^2/8 (disk average clock) does not match", ctrl > 0.1, f"{ctrl:.3f}")

# 7. Holder exponent through z -> z^d: some lift satisfies |z1 - zeta^k z2| <= |z1^d - z2^d|^(1/d)
bad = 0
for _ in range(5000):
    d = rng.integers(2, 7); z1, z2 = (rng.normal(size=2) @ [1, 1j]), (rng.normal(size=2) @ [1, 1j])
    zeta = np.exp(2j*np.pi/d); m = min(abs(z1 - zeta**k * z2) for k in range(d))
    bad += m > abs(z1**d - z2**d)**(1/d) + 1e-12
rep("7 lift within the d-th root of the coordinate distance", bad == 0)

# 8. Homogeneous corollary arithmetic: D <= 2 sqrt(2tE) + sqrt(p) D gives D <= 2 sqrt(2tE)/(1 - sqrt p);
#    stay probability by Dynkin + Markov: P(tau > t) <= R^2/(4t) < 1/2 for t > R^2/2
R = 1.7; t = R*R/2*1.01
rep("8 exit bound E tau <= R^2/4 makes P(stay to t) < 1/2 for t > R^2/2", R*R/(4*t) < 0.5)
print("ALL PASS" if ok else "SOME FAIL")
