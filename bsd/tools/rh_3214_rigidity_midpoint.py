#!/usr/bin/env python3
"""Round 63 (second half): RH §3.2.1.4 rigidity of a normed-plane patch and the midpoint step.

 R1. the gradient inequality ||tf+ug||_*^2 + ||tf-ug||_*^2 <= 2(t^2+u^2) holds (with equality) for the
     Euclidean norm and FAILS for l^p, p != 2, for suitable smooth unit x, y: so the crossing estimate
     really forces the parallelogram law;
 R2. the right derivative used in the contradiction: d/de [t||x-ez|| + u||+-y-ez||] at 0 = -(tf+-ug)(z);
 R3. cosine step: 2R <= sqrt(R^2+1-2Rca) + sqrt(R^2+1-2Rcb) for all large R forces ca+cb <= 0;
 R4. the quadrilateral inequality d(A,C)^2+d(B,D)^2+4d(m,n)^2 <= sum of squared sides: equality in R^2
     (Euler), inequality in H^2 (CAT(-1) subset CAT(0)), and a failure in the l^inf plane (control);
 R5. the midpoint inequality in H^2 and failure in l^inf (control).
"""
import math, random
random.seed(631)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

def lp(v, p): return (abs(v[0]) ** p + abs(v[1]) ** p) ** (1 / p)
def grad_lp(v, p):  # gradient of l^p norm at v (smooth if no zero coordinate)
    n = lp(v, p)
    return [math.copysign(abs(v[i]) ** (p - 1), v[i]) / n ** (p - 1) for i in range(2)]
def dual(f, p): q = p / (p - 1); return lp(f, q)

# R1
for p in [2.0, 1.5, 3.0, 4.0, 1.2]:
    worst = -1e9
    for _ in range(4000):
        a, b = random.uniform(0, 2 * math.pi), random.uniform(0, 2 * math.pi)
        x = [math.cos(a), math.sin(a)]; y = [math.cos(b), math.sin(b)]
        x = [c / lp(x, p) for c in x]; y = [c / lp(y, p) for c in y]
        if min(abs(c) for c in x + y) < 1e-3: continue
        f, g = grad_lp(x, p), grad_lp(y, p)
        t, u = random.uniform(0.1, 2), random.uniform(0.1, 2)
        S = t * t + u * u
        lhs = dual([t * f[0] + u * g[0], t * f[1] + u * g[1]], p) ** 2 + \
              dual([t * f[0] - u * g[0], t * f[1] - u * g[1]], p) ** 2
        worst = max(worst, lhs - 2 * S)
    if p == 2.0:
        check("R1: Euclidean norm: gradient inequality holds with equality (max excess %.2e)" % worst,
              abs(worst) < 1e-9)
    else:
        check("R1: l^%.1f: gradient inequality violated (max excess %.3f > 0), so such a patch is excluded"
              % (p, worst), worst > 1e-3)

# R2 derivative
good = True
for _ in range(500):
    p = random.choice([2.0, 3.0, 1.5])
    a, b, cang = [random.uniform(0, 2 * math.pi) for _ in range(3)]
    x = [math.cos(a), math.sin(a)]; y = [math.cos(b), math.sin(b)]; z = [math.cos(cang), math.sin(cang)]
    x = [c / lp(x, p) for c in x]; y = [c / lp(y, p) for c in y]; z = [c / lp(z, p) for c in z]
    if min(abs(c) for c in x + y) < 1e-2: continue
    t, u = random.uniform(0.1, 2), random.uniform(0.1, 2)
    f, g = grad_lp(x, p), grad_lp(y, p)
    for sgn in [1, -1]:
        F = lambda e: t * lp([x[0] - e * z[0], x[1] - e * z[1]], p) + \
                      u * lp([sgn * y[0] - e * z[0], sgn * y[1] - e * z[1]], p)
        e = 1e-6
        num = (F(e) - F(0)) / e
        pred = -(t * (f[0] * z[0] + f[1] * z[1]) + sgn * u * (g[0] * z[0] + g[1] * z[1]))
        if abs(num - pred) > 1e-4: good = False
check("R2: right derivative of t||x-ez|| + u||+-y-ez|| at 0 is -(tf +- ug)(z) (gradient at -y is -g)", good)

# R3
good = True
for _ in range(2000):
    ca, cb = random.uniform(-1, 1), random.uniform(-1, 1)
    holds = all(2 * R <= math.sqrt(R * R + 1 - 2 * R * ca) + math.sqrt(R * R + 1 - 2 * R * cb) + 1e-12
                for R in [1e3, 1e4, 1e5, 1e6])
    if holds and ca + cb > 1e-4: good = False
    if (not holds) and ca + cb < -1e-4: good = False
check("R3: the triangle inequality at all large radii is equivalent to ca + cb <= 0", good)

# H^2 hyperboloid model
def hpt():
    r = random.uniform(0, 2.5); th = random.uniform(0, 2 * math.pi)
    return (math.cosh(r), math.sinh(r) * math.cos(th), math.sinh(r) * math.sin(th))
def mink(a, b): return -a[0] * b[0] + a[1] * b[1] + a[2] * b[2]
def hd(a, b): return math.acosh(max(1.0, -mink(a, b)))
def hmid(a, b):
    s = [a[i] + b[i] for i in range(3)]; n = math.sqrt(-mink(s, s)); return tuple(c / n for c in s)

def e2d(a, b): return math.dist(a, b)
def e2mid(a, b): return ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
def linf(a, b): return max(abs(a[0] - b[0]), abs(a[1] - b[1]))

def quad(dist, mid, pts):
    A, B, C, Dd = pts
    m, n = mid(A, C), mid(B, Dd)
    lhs = dist(A, C) ** 2 + dist(B, Dd) ** 2 + 4 * dist(m, n) ** 2
    rhs = dist(A, B) ** 2 + dist(B, C) ** 2 + dist(C, Dd) ** 2 + dist(Dd, A) ** 2
    return rhs - lhs

ws = min(quad(hd, hmid, [hpt() for _ in range(4)]) for _ in range(5000))
check("R4: quadrilateral inequality in H^2 (min slack %.2e >= 0)" % ws, ws > -1e-9)
we = max(abs(quad(e2d, e2mid, [(random.uniform(-3, 3), random.uniform(-3, 3)) for _ in range(4)]))
         for _ in range(5000))
check("R4: equality in R^2 (Euler's quadrilateral theorem, max |slack| %.2e)" % we, we < 1e-9)
wl = min(quad(linf, e2mid, [(random.uniform(-3, 3), random.uniform(-3, 3)) for _ in range(4)])
         for _ in range(5000))
check("R4 control: fails in the l^inf plane (min slack %.3f < 0)" % wl, wl < -1e-3)

def midineq(dist, mid, a, b, z):
    m = mid(a, b)
    return 0.5 * (dist(a, z) ** 2 + dist(b, z) ** 2) - 0.25 * dist(a, b) ** 2 - dist(m, z) ** 2
wm = min(midineq(hd, hmid, hpt(), hpt(), hpt()) for _ in range(5000))
check("R5: CAT(0) midpoint inequality in H^2 (min slack %.2e)" % wm, wm > -1e-9)
wl = min(midineq(linf, e2mid, *[(random.uniform(-3, 3), random.uniform(-3, 3)) for _ in range(3)])
         for _ in range(5000))
check("R5 control: fails in l^inf (min slack %.3f)" % wl, wl < -1e-3)
print("ALL PASS" if ok else "SOME FAIL")
