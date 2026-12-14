"""Round 131: AC section H8 (lem:annular-comparison (H12)-(H13), rem:annular-order).
C, 2026-12-14. numpy only."""
import math
import numpy as np
rng = np.random.default_rng(131)
ok_all = True
def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))

# Annulus Dirichlet solver by Fourier modes: value at radius rc, angle 0
def annulus_value(f_in, f_out, rho, R, rc, N):
    th = 2 * np.pi * np.arange(N) / N
    a = np.fft.fft(f_in) / N; b = np.fft.fft(f_out) / N
    val = 0.0
    # mode 0: A + B log r
    B0 = (a[0] - b[0]) / (math.log(rho) - math.log(R)); A0 = a[0] - B0 * math.log(rho)
    val += (A0 + B0 * math.log(rc)).real
    for n in range(1, N // 2):
        for sgn, ai, bi in ((1, a[n], b[n]), (-1, a[N - n], b[N - n])):
            # u = A r^n + B r^-n ; u(rho)=ai, u(R)=bi
            den = 1 - (rho / R) ** (2 * n)                 # stable closed forms
            phi = (rho / rc) ** n * (1 - (rc / R) ** (2 * n)) / den
            psi = (rc / R) ** n * (1 - (rho / rc) ** (2 * n)) / den
            val += (ai * phi + bi * psi).real            # angle 0
    return val

c, cp = 0.1, 0.3
# 1. h(c) = log(c'/c)/(S + log c') is the inner exit probability and ~ 1/S
ok1 = True
for S in (5.0, 10.0, 20.0, 40.0):
    rho = math.exp(-S); N = 64
    hval = annulus_value(np.ones(N), np.zeros(N), rho, cp, c, N)
    hform = math.log(cp / c) / (S + math.log(cp))
    ok1 &= abs(hval - hform) < 1e-9 and 0.5 < hform * S / math.log(cp / c) < 2
check("1 h(c) from the Dirichlet problem equals log(c'/c)/(S+log c') and h*S ~ log(c'/c)", ok1)

# 2. conditional inner exit law from c is dominated by a fixed multiple of the uniform law, uniformly in S
worst = 0.0; per = {}
for S in (3.0, 5.0, 10.0, 30.0, 60.0):
    rho = math.exp(-S); N = 128; h = math.log(cp / c) / (S + math.log(cp))
    dens = []
    for jj in range(0, N, 8):                      # indicator of a small arc on the inner circle
        f = np.zeros(N); f[jj:jj + 8] = 1.0
        p = annulus_value(f, np.zeros(N), rho, cp, c, N)
        dens.append(p / (h * 8 / N))
    worst = max(worst, max(dens)); per[S] = (max(dens), min(dens))
check("2a Harnack domination: (exit prob of an arc)/(h * arc fraction) <= 4 for all S = 3..60", worst <= 4.0, "max %.4f at S=3" % worst)
check("2b the density tends to 1 as S grows (within 1 percent from S = 10 on)", all(abs(per[S][0] - 1) < 0.01 and abs(per[S][1] - 1) < 0.01 for S in (10.0, 30.0, 60.0)),
      "S=10: [%.4f, %.4f]" % (per[10.0][1], per[10.0][0]))

# 3. submean inequality for subharmonic functions; control: superharmonic fails
ok3 = True; ctrl = False
for trial in range(30):
    S = rng.uniform(3, 12); rho = math.exp(-S); N = 256
    a = complex(*rng.uniform(-0.25, 0.25, 2))
    th = 2 * np.pi * np.arange(N) / N
    v = lambda z: np.log(np.abs(z - a)) + 0.3 * np.log(np.abs(z - a / 2 + 0.05))
    vin, vout = v(rho * np.exp(1j * th)), v(cp * np.exp(1j * th))
    pv = annulus_value(vin, vout, rho, cp, c, N)
    if abs(abs(a) - c) > 0.02 and abs(abs(a / 2 - 0.05) - c) > 0.02:
        ok3 &= float(v(np.array([c + 0j]))[0]) <= pv + 1e-6
        ctrl |= float(-v(np.array([c + 0j]))[0]) > -pv + 1e-6
check("3a v(c) <= h E_in v + (1-h) E_out v for log|t-a| type subharmonic v", ok3)
check("3b control: the superharmonic -v violates it", ctrl)

# 4. segment formula sup_v min(h v, xi - (1-h) v) = h xi, mesh filling the line
ok4 = True
for h in (0.01, 0.2, 0.7):
    for xi in (-3.0, 0.0, 1.5, 7.0):
        mesh = np.arange(-20, 20, 0.001)
        val = np.max(np.minimum(h * mesh, xi - (1 - h) * mesh))
        ok4 &= abs(val - h * xi) < 2e-3
check("4 sup_v min(hv, xi-(1-h)v) = h xi (mesh 0.001)", ok4)

# 5. 2 int_0^inf (x-u)_+ du = x_+^2 and the integrated two-direction chain
u = np.linspace(0, 50, 200001)
ok5 = all(abs(2 * np.trapezoid(np.maximum(x - u, 0), u) - max(x, 0) ** 2) < 1e-6 for x in (-2, 0, 0.3, 4.2))
check("5a 2 int (x-u)_+ du = x_+^2", ok5)
ok5b = True
for trial in range(200):
    h = rng.uniform(0.02, 0.5); b = rng.uniform(0, 0.3)
    Xin = rng.normal(size=400) * rng.uniform(0.5, 3) + rng.uniform(-1, 1)
    # X_c dominated in increasing convex order by h*|X_in| after the shift: build it as h*(conditional means) +- (1-h) b
    groups = Xin.reshape(100, 4).mean(axis=1)
    Xc = h * groups + (1 - h) * b * rng.uniform(-1, 1, size=100)
    ss = np.linspace(0, 10, 201)
    lhs = [np.mean(np.maximum(np.abs(Xc) - (h * s + (1 - h) * b), 0)) for s in ss]
    rhs = [h * np.mean(np.maximum(np.abs(Xin) - s, 0)) for s in ss]
    hyp = all(l <= r + 1e-12 for l, r in zip(lhs, rhs))
    if not hyp: continue
    Y = np.maximum(np.abs(Xc) - (1 - h) * b, 0)
    ok5b &= np.mean(Y ** 2) <= h * h * np.mean(Xin ** 2) + 1e-12
    ok5b &= math.sqrt(np.mean(Xc ** 2)) <= h * math.sqrt(np.mean(Xin ** 2)) + (1 - h) * b + 1e-12
check("5b (H12) on all s gives E[(|X_c|-(1-h)b)_+^2] <= h^2 E_in d^2 and ||X_c|| <= h d_in + (1-h) b", ok5b)

# 6. tangent comparison: d(g1(h), g2(h)) >= h d_tan in H^2 (CAT(0)); fails on the sphere
def hyp_dist(z, w):    # upper half plane
    return math.acosh(1 + abs(z - w) ** 2 / (2 * z.imag * w.imag))
def hyp_geod(v, t):    # geodesic from i with unit-speed direction angle v, time t (via Mobius of the imaginary axis)
    p = 1j * math.exp(t)
    cth, sth = math.cos(v / 2), math.sin(v / 2)
    return (cth * p + sth) / (-sth * p + cth)
ok6 = True; ok6c = False
for trial in range(300):
    v1, v2 = rng.uniform(0, 2 * np.pi, 2); L1, L2 = rng.uniform(0.2, 3, 2); h = rng.uniform(0.01, 1)
    tan = math.sqrt(L1 ** 2 + L2 ** 2 - 2 * L1 * L2 * math.cos(v1 - v2))
    d = hyp_dist(hyp_geod(v1, h * L1), hyp_geod(v2, h * L2))
    ok6 &= d >= h * tan - 1e-9
    # sphere: chord angle
    a1, a2 = h * L1, h * L2
    cosd = math.cos(a1) * math.cos(a2) + math.sin(a1) * math.sin(a2) * math.cos(v1 - v2)
    ds = math.acos(max(-1, min(1, cosd)))
    ok6c |= ds < h * tan - 1e-6
check("6a convexity in H^2: d(gamma1(h), gamma2(h)) >= h * tangent distance", ok6)
check("6b control: on the round sphere the inequality fails (positive curvature)", ok6c)

# 7. final bookkeeping: b/h = O(eta S/k) = O(eta) when S <= C k
ok7 = True
for k in (10, 100, 1000):
    for eta in (1.0, 0.25, 1 / 64):
        for Sfrac in (0.1, 1.0, 3.0):
            S = Sfrac * k; b = 5 * eta / k; h = math.log(cp / c) / (S + math.log(cp))
            ok7 &= b / h <= 5 * eta * (3.0 + 1) / math.log(cp / c) + 1e-12
check("7 b/h <= C' eta uniformly in k when S <= 3k (C = 5)", ok7)

# 8. increasing convex order from the call functions (remark)
ok8 = True
for trial in range(200):
    h = rng.uniform(0.05, 0.5); b = rng.uniform(0, 0.2)
    Xin = rng.normal(size=400) * rng.uniform(0.5, 2)
    groups = Xin.reshape(100, 4).mean(axis=1)
    Xc = h * groups + (1 - h) * b * rng.uniform(-1, 1, size=100)
    Z = np.maximum(np.abs(Xc) - (1 - h) * b, 0) / h
    for Phi in (lambda x: x ** 3, lambda x: np.exp(x / 3), lambda x: np.maximum(x - 1, 0) ** 2):
        ok8 &= np.mean(Phi(Z)) <= np.mean(Phi(np.abs(Xin))) + 1e-9
check("8 E Phi((|X_c|-(1-h)b)_+/h) <= E Phi(|X_in|) for x^3, e^{x/3}, (x-1)_+^2", ok8)

print("ALL PASS" if ok_all else "SOME FAIL")
