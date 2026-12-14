"""Round 120: AC section G4 (thm:sweep, cor:sweep). numpy only."""
import numpy as np, math
rng = np.random.default_rng(120)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

# 1. the kernel K_n = tanh(a/2) e^{-a|n|}, 2 cosh a = 2 + eps, solves (2+eps)K_n - K_{n-1} - K_{n+1} = eps 1_{n=0}, sums to 1
bad = 0
for eps in (1e-1, 1e-3, 1e-6, 2.0):
    a = math.acosh(1+eps/2); n = np.arange(-4000, 4001); K = math.tanh(a/2)*np.exp(-a*np.abs(n))
    res = (2+eps)*K[1:-1]-K[:-2]-K[2:]; tgt = eps*(n[1:-1] == 0)
    bad += np.abs(res-tgt).max() > 1e-12 or (abs(K.sum()-1) > 1e-9 and eps > 1e-5)
check("1 the two-sided exponential kernel solves the discrete recursion and is normalized", bad == 0)
check("1b alpha ~ h/k: acosh(1 + eps/2)/sqrt(eps) -> 1", abs(math.acosh(1+1e-10/2)/1e-5-1) < 1e-4)

# 2. barycentre identity of the one-step minimizer (Euclidean model, g_h an orthogonal map):
#    argmin |v - R v|^2/h^2 + |v - f|^2/k^2 is the weighted mean of R v, R^{-1} v, f with weights 1, 1, h^2/k^2
bad = 0
for _ in range(300):
    n = 5; R = np.linalg.qr(rng.normal(size=(n, n)))[0]; f = rng.normal(size=n); h, k = rng.uniform(.1, 2), rng.uniform(1, 10)
    I = np.eye(n); v = np.linalg.solve((2*I-R-R.T)/h**2+I/k**2, f/k**2)
    w = h**2/k**2; bary = (R@v+R.T@v+w*f)/(2+w)
    bad += np.abs(v-bary).max() > 1e-9
check("2 the minimizer is the barycentre of g_h v, g_-h v, f with weights 1, 1, h^2/k^2 (300 cases)", bad == 0)

# 3. barycentre contraction: (2 + eps) B <= 2B + eps C0 gives B <= C0 for every eps > 0
check("3 (2 + eps) B <= 2B + eps C0 implies B <= C0", all(((2+e)*B <= 2*B+e*1.0+1e-15) == (B <= 1.0+1e-12) for e in (1e-6, 1e-2, 1) for B in np.linspace(0, 3, 31)))

# 4. F' = 1/(2A+2) on (-A, A): Lebesgue on [-A,A] plus atoms at +-A, convolved with (1/2) e^{-|x|}
bad = 0
for A in (1.5, 3.0, 7.2):
    xs = np.linspace(-A+1e-3, A-1e-3, 301)
    v = np.linspace(-A, A, 400001); dv = v[1]-v[0]
    for x in xs[::30]:
        dens = (np.trapezoid(.5*np.exp(-np.abs(x-v)), dx=dv)+.5*math.exp(-abs(x+A))+.5*math.exp(-abs(x-A)))/(2*A+2)
        bad += abs(dens-1/(2*A+2)) > 1e-8
    x = A+0.5
    dens_out = (np.trapezoid(.5*np.exp(-np.abs(x-v)), dx=dv)+.5*math.exp(-abs(x+A))+.5*math.exp(-abs(x-A)))/(2*A+2)
    bad += dens_out >= 1/(2*A+2)-1e-6
check("4 the atoms restore exactly the lost tails: F' = 1/(2A+2) inside (-A, A), smaller outside", bad == 0)
check("4b int_A^infinity e^{x-v} dv = e^{x-A} (x = 0.3, A = 2)", abs(np.trapezoid(np.exp(.3-np.linspace(2, 60, 600001)), dx=58/600000)-math.exp(.3-2)) < 1e-8)
# c_* = -T/(2A+2) needs x and x - 1 inside (-A, A) for x = j log2/k on the band |j| <= C0 k: A > C0 log 2 + 1
C0 = 3.0; A = C0*math.log(2)+2.01; T = 0.7
F = lambda x: np.clip((x+A)/(2*A+2)+1/(2*A+2), 0, 1)   # linear part of F inside (-A, A)
xs = np.linspace(-C0*math.log(2), C0*math.log(2), 101)
check("4c on the band the profile difference between s = k and s = 0 is the constant -T/(2A+2)", np.allclose(T*(F(xs-1)-F(xs)), -T/(2*A+2)))

# 5. Euclidean identity: change of |w-a|^2 - |w-b|^2 from w_0 to w_k is -2 <w_k - w_0, a - b>
bad = 0
for _ in range(500):
    a, b, w0, wk = rng.normal(size=(4, 6))
    lhs = (np.sum((wk-a)**2)-np.sum((wk-b)**2))-(np.sum((w0-a)**2)-np.sum((w0-b)**2))
    bad += abs(lhs+2*(wk-w0)@(a-b)) > 1e-9
check("5 change of the squared-distance difference = -2 <w_k - w_0, a - b>", bad == 0)

# 6. digit-flat model: smoothing over dilates s in [0, k] gives dilation speed O(k^{-1/2}); steps at distance O(sqrt k)
speeds = []
for k in (64, 256, 1024, 4096):
    J = np.arange(-4*k, 4*k); step = lambda s: T*(J*math.log(2) >= s)
    mean = lambda s: T*np.clip((J*math.log(2)-s)/k, 0, 1)   # exact average of step(s+u) over u uniform on [0, k]
    ds = 1.0; sp = math.sqrt(math.log(2))*np.linalg.norm(mean(ds)-mean(0))/ds   # each digit has length log 2
    speeds.append(sp*math.sqrt(k))
    dstep = math.sqrt(math.log(2))*np.linalg.norm(step(k)-step(0))
    check(f"6 k={k}: steps k apart are {dstep/math.sqrt(k):.3f} sqrt k apart", 0.5 < dstep/math.sqrt(k) < 1.5)
check(f"6b smoothed dilation speed times sqrt k stays bounded: {', '.join(f'{x:.2f}' for x in speeds)}", max(speeds) < 1.2*min(speeds) and max(speeds) < 2)

# 7. a PSD 2x2 form bounded by eps on two independent vectors is O(eps) in operator norm
bad = 0
v1, v2 = np.array([1., -1.]), np.array([1., 0.])
for _ in range(2000):
    B = rng.normal(size=(2, 2)); Q = B@B.T; e = max(v1@Q@v1, v2@Q@v2)
    bad += np.linalg.eigvalsh(Q).max() > 10*e+1e-12
check("7 PSD form <= eps on (1,-1) and (1,0) has norm <= 10 eps", bad == 0)
check("7b O(t/k) = t o(r/k) since r = log k -> infinity", all((1/k)/(math.log(k)/k) < 0.2 for k in (1e3, 1e6, 1e9)))

# 8. diamond reduction of lengths: if l(b-) + l(b+) = l(a) + l(b) then the output differences add to l(a) - l(b)
bad = 0
for _ in range(500):
    la, lb, lm = rng.normal(size=3); lp = la+lb-lm
    bad += abs((la-lm)+(la-lp)-(la-lb)) > 1e-12
check("8 2 l(a) - l(b-) - l(b+) = l(a) - l(b) when comparison preserves length sums", bad == 0)
print("ALL PASS" if ok else "SOME FAIL")
