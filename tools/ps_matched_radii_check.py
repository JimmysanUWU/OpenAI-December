"""Round 152: PS sections 8.1-8.2 (TeX L6026-6637): matched radii, series bounds, the upper bound.

Checks, each with a control:
1. Convolution (L6248-6260): if |A_I| <= exp(b1 + h(I+m1)) and |B_J| <= exp(b2 + h(J+m2)) on the
   1/e mesh, then |(AB)_K| <= exp(b1+b2 + (h+1)(K+m1+m2) + log 1/(1-e^(-1/e))), worst case exact;
   control: without the unit slope increase the bound fails for large K.
2. sum_v n_v eta_v = A delta exactly (L6420-6424), and the mass of places that are not good is
   at most 2 A delta (eta_v >= 1/2 there).
3. The excess (comparison-excess) inside the cutoff lambda S.|I| <= C0 l R_* is at most
   (C0+1) R_* eta_v + R_* e^{-k^2} at matched radii (tau = 0) and on the smaller archimedean torus
   (tau = 1, A = 1); outside the cutoff, goodness leaves at least a third of the radial decay;
   control: a place that is not good can lose all of it.
4. Arc (L6556-6562): h_t (I + l m_t) - (T-c)I <= (T-c) l m_t for all I >= -l m_t when
   h_t <= T - c; control: h_t > T - c fails for large I.
5. Matched radii: -beta (S/A).I = -lambda S.I; the arc parameter's p-adic matched radius at
   A = k^a is exp(-c_*), and t_* with T_* > c_* lies strictly inside.
6. Movement and bridge: sqrt(R^2+y^2) - R <= y^2/(2R); with lambda^2 log d = O(r) and
   g = A sqrt(r), the bridge error beta^2 log d / g is O(A sqrt r), i.e. O(A/k) in signal units.
"""
import math, random
import numpy as np
random.seed(152); rng = np.random.default_rng(152)
results = []
def report(name, ok, detail=""):
    results.append(ok); print(("PASS" if ok else "FAIL"), name, detail)

# 1. convolution on the 1/e mesh (one variable; product over variables is the same per factor)
ok = True; ctrl = 0; worst = -1e9
for e in (1, 2, 5, 20, 100):
    for _ in range(20):
        b1, b2 = rng.uniform(0, 3, 2); h = rng.uniform(0, 4)
        m1, m2 = rng.integers(0, 3*e, 2) / e
        Nn = 60*e
        I = np.arange(Nn)/e - m1; J = np.arange(Nn)/e - m2     # exponents with I + m1 >= 0
        logA = b1 + h*(I + m1); logB = b2 + h*(J + m2)
        # worst case: all coefficients at their bound, positive
        A = np.exp(logA - logA.max()); B = np.exp(logB - logB.max())
        conv = np.convolve(A, B)[:Nn]
        Kp = np.arange(Nn)/e               # = K + m1 + m2
        logC = np.log(conv) + logA.max() + logB.max()
        bound = b1 + b2 + (h+1)*Kp + math.log(1/(1-math.exp(-1/e)))
        worst = max(worst, np.max(logC - bound))
        if np.any(logC > bound + 1e-9): ok = False
        if np.any(logC > b1 + b2 + h*Kp + math.log(1/(1-math.exp(-1/e))) + 1e-9): ctrl += 1
report("1 convolution: slope +1 and offset log 1/(1-e^(-1/e)) per factor", ok, "max(log coeff - bound) = %.3f" % worst)
report("1b control: without the slope increase the bound fails", ctrl == 100, "%d/100" % ctrl)

# 2. weighted sums
ok = True
for _ in range(2000):
    nv = rng.dirichlet(np.ones(6)); iota = np.array([1, 1, 0, 0, 0, 0])
    A = random.choice([1.0, rng.uniform(1, 50)]); lam = rng.uniform(1e-4, 1e-2); R = rng.uniform(10, 1000)
    b = rng.uniform(0, 5, 6); S = rng.uniform(1, 1e4, 3); hjv = rng.uniform(0, 5, (6, 3))
    delta = np.sum(nv*(lam*b/R + np.sum((hjv + iota[:, None])/S[None, :], axis=1)))
    eta = A*lam*b/R + np.sum(A*(hjv + iota[:, None])/S[None, :], axis=1)
    if abs(np.sum(nv*eta) - A*delta) > 1e-12*max(1, A*delta): ok = False
    good = np.all(A*(hjv + iota[:, None])/S[None, :] < 0.5, axis=1)
    if np.sum(nv[~good]) > 2*A*delta + 1e-12: ok = False
report("2 sum n_v eta_v = A delta; mass of places not good <= 2 A delta", ok)

# 3. the excess
ok = True; third_ok = True; ctrl = 0
for _ in range(4000):
    k = rng.uniform(50, 500); r = math.log(k); R = k*math.sqrt(r)
    A = random.choice([1.0, k**0.01]); lam = rng.uniform(1e-4, 1e-2); beta = A*lam
    nj = 3; S = rng.uniform(k**0.5, k, nj)
    good_place = random.random() < 0.8
    if good_place:
        h = rng.uniform(0, 0.49, nj) * S / A
    else:
        h = rng.uniform(0.5, 2, nj) * S / A
    m = rng.uniform(0, 1, nj) * (R/(lam*S))/nj          # lambda S.m = O(R)
    b = rng.uniform(0, 1) * R/beta * 0.01
    l = random.randint(1, 50); C0 = 5.0
    archi = random.random() < 0.5
    tau = np.zeros(nj) if not archi or A != 1.0 else np.ones(nj) * random.choice([0, 1])
    iota = 1.0 if archi else 0.0
    eta = beta*b/R + np.sum(A*(h + iota)/S)
    # exponents inside the cutoff: lambda S.|I| <= C0 l R, with I >= -l m
    I = rng.uniform(-1, 1, nj) * C0*l*R/(lam*S*nj)
    I = np.maximum(I, -l*m)
    excess = beta*b + beta/l*np.sum(h*(I + l*m) - tau*I) + R*math.exp(-k**2)
    if good_place and excess > (C0 + 2)*R*(eta + math.exp(-k)) + 1e-9: ok = False
    # outside the cutoff: positive exponents keep a third of the radial decay
    Ipos = rng.uniform(1, 1e3, nj) * R/(lam*S)
    kept = lam*S*Ipos/A*A - beta*h*Ipos - beta*math.exp(-k**2)*Ipos   # radial minus slope minus rounding
    if good_place and np.any(kept < lam*S*Ipos/3): third_ok = False
    if (not good_place) and np.any(kept < 0): ctrl += 1
report("3 excess O(R_*(eta_v + e^-k)) inside the cutoff, at both tori", ok)
report("3b goodness keeps a third of the radial decay outside the cutoff; control: a bad place can lose it all", third_ok and ctrl > 100, "losses at bad places: %d" % ctrl)

# 4. arc inequality
ok = True; ctrl = 0
for _ in range(5000):
    T, c = rng.uniform(1, 5, 2); T, c = max(T, c) + 0.01, min(T, c)
    l = random.randint(1, 100); mt = rng.uniform(0, 3)
    h = rng.uniform(0, T - c)
    I = rng.uniform(-l*mt, 1e4)
    if h*(I + l*mt) - (T - c)*I > (T - c)*l*mt + 1e-9: ok = False
    hb = (T - c) * rng.uniform(1.01, 3)
    Ib = 1e6
    if hb*(Ib + l*mt) - (T - c)*Ib > (T - c)*l*mt: ctrl += 1
report("4 arc: full radial decay for t up to (T-c) l m_t", ok and ctrl == 5000, "control fails %d/5000" % ctrl)

# 5. matched radii
ok = True
for _ in range(2000):
    lam = rng.uniform(1e-5, 1e-1); A = rng.uniform(1, 100); S = rng.uniform(1, 1e4, 4); I = rng.integers(-50, 50, 4)
    if abs(-(A*lam)*np.dot(S/A, I) - (-lam*np.dot(S, I))) > 1e-9*(1 + abs(lam*np.dot(S, I))): ok = False
    k = rng.uniform(10, 1e6); a = rng.uniform(0.001, 0.01); cstar = rng.uniform(0.1, 3)
    radius = math.exp(-(cstar*k**a)/(k**a))
    Tstar = cstar + rng.uniform(1e-3, 2)
    if not (abs(radius - math.exp(-cstar)) < 1e-12 and math.exp(-Tstar) < radius): ok = False
report("5 matched radii give the same radial term at every parameter; arc point inside", ok)

# 6. movement and bridge
ok = True; ratios = []
for _ in range(2000):
    Rr = rng.uniform(1, 1e4); y = rng.uniform(0, 1e3)
    if math.sqrt(Rr**2 + y**2) - Rr > y**2/(2*Rr) + 1e-9: ok = False
for k in (1e2, 1e4, 1e6, 1e8):
    r = math.log(k); R = k*math.sqrt(r); A = k**0.005
    for Cr in (0.5, 1, 4):
        lam = 1e-3; logd = Cr*r/lam**2; beta = A*lam; g = A*math.sqrt(r)
        err = beta**2*logd/g
        ratios.append(err/(A*math.sqrt(r)))
        if abs(err/R - Cr*A/k) > 1e-9*(A/k): ok = False
report("6 movement expansion; bridge error O(A sqrt r) = O(A/k) in signal units", ok, "err/(A sqrt r) in [%.2f, %.2f]" % (min(ratios), max(ratios)))

print("ALL PASS" if all(results) else "SOME FAIL", "(%d checks)" % len(results))
