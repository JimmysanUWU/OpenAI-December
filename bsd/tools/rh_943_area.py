"""Check of the area argument in [RH paper, Prop 9.46, (9.43)]: for thicknesses a_i > 0 and increasing rates
eta_1 < ... < eta_n, with S_i = sum_{j>i} a_j, H_i = sum_{j<=i} eta_j a_j and l_i(t) = H_i - eta_i (t - S_i):
 (1) the broken line (segment i on [S_i, S_i+a_i]) is continuous, decreasing and convex;
 (2) each extended segment's triangle lies under the broken line (so inside Omega);
 (3) l_i(0) <= sum_j eta_j a_j (all triangles fit in duration D);
 (4) sum_i int_0^{a_i} l_i - area(Omega) = sum_{i<j} eta_i a_i a_j  (the claimed defect, exactly);
 (5) Figure 6 numbers: a=(1,1), eta=(1,3): area 3, clipped triangles 3/2 and 5/2, excess 1.
Negative control: with rates in DECREASING order, (1)/(2) must fail. Usage: python3 -I rh_943_area.py"""
import random
random.seed(3)
def setup(a, eta):
    n = len(a); S = [sum(a[i+1:]) for i in range(n)]; H = [sum(eta[j]*a[j] for j in range(i+1)) for i in range(n)]
    l = [lambda t, i=i: H[i] - eta[i]*(t - S[i]) for i in range(n)]
    def omega(t):
        for i in range(n):
            if S[i] <= t <= S[i] + a[i]: return l[i](t)
        return 0.0
    return S, H, l, omega
def integ(f, x0, x1, n=4000): return sum(f(x0 + (k+0.5)*(x1-x0)/n) for k in range(n))*(x1-x0)/n
def checks(a, eta):
    n = len(a); S, H, l, om = setup(a, eta); tot = sum(a); res = {}
    res[1] = all(abs(l[i](S[i]+a[i]) - l[i-1](S[i-1])) < 1e-9 for i in range(1, n)) if n > 1 else True
    grid = [k*tot/600 for k in range(601)]
    vals = [om(t) for t in grid]
    res[1] &= all(vals[k+1] <= vals[k] + 1e-9 for k in range(600))
    res[1] &= all(vals[k-1] + vals[k+1] - 2*vals[k] >= -1e-7 for k in range(1, 600))
    res[2] = all(max(l[i](t), 0) <= om(t) + 1e-9 for i in range(n) for t in grid if l[i](t) > 0)
    res[3] = all(l[i](0) <= sum(e*x for e, x in zip(eta, a)) + 1e-9 for i in range(n))
    area = sum(integ(l[i], S[i], S[i]+a[i]) for i in range(n))
    tri = sum(integ(l[i], 0, a[i]) for i in range(n))
    res[4] = abs((tri - area) - sum(eta[i]*a[i]*a[j] for i in range(n) for j in range(i+1, n))) < 1e-6
    return res, area, [integ(l[i], 0, a[i]) for i in range(n)]
ok = True
r, area, tris = checks([1, 1], [1, 3])
ok &= all(r.values()) and abs(area - 3) < 1e-6 and abs(tris[0] - 1.5) < 1e-6 and abs(tris[1] - 2.5) < 1e-6
print('Figure 6:', r, 'area', round(area, 6), 'triangles', [round(x, 6) for x in tris])
for _ in range(500):
    n = random.randint(1, 6); a = [random.uniform(0.1, 3) for _ in range(n)]
    eta = sorted(random.uniform(0.1, 10) for _ in range(n))
    r, _, _ = checks(a, eta); ok &= all(r.values())
print('random increasing-rate rows (500):', 'PASS' if ok else 'FAIL')
bad = 0
for _ in range(200):
    n = random.randint(2, 6); a = [random.uniform(0.1, 3) for _ in range(n)]
    eta = sorted((random.uniform(0.1, 10) for _ in range(n)), reverse=True)
    r, _, _ = checks(a, eta); bad += not (r[1] and r[2])
print('negative control (decreasing rates break convexity/containment):', 'PASS' if bad > 150 else 'FAIL', f'({bad}/200 broken)')
print('OVERALL', 'PASS' if ok and bad > 150 else 'FAIL')
