"""Round 56: Nov 24 curvature.tex, the CAT(0) step and rectangle/cube filling
that ATG Section 5 imports for squares (Nov L172-241).

 1. Sector map H(u,v)=[a(u+v),b(u+v)]_{v/(u+v)}: in a strictly convex l_p plane
    (Busemann convex, unique geodesics) H is linear and its pullback is the
    l_p norm, so Busemann convexity alone does NOT give Euclidean sectors;
    norm rigidity (lem:norm, rounds 47-48) is genuinely needed.  In the
    hyperbolic plane separation is not linear (ratio strictly increasing),
    so the hypothesis d(a(r),b(r))=cr is a real restriction.
 2. Tangent-limit step of lem:catzero: sqrt(T^2A^2+B^2-2TABu)+(same,v)-2TA
    -> -B(u+v); with u+v>0 the triangle inequality fails for large T.
 3. eq:cur-mid, eq:cur-cn, eq:cur-quad hold in the hyperbolic plane (CAT(0)),
    fail on the sphere (control); the cur-quad derivation from cur-mid.
 4. Rectangle filling algebra: CN upper bound and cur-mid lower bound for
    d(E_s,C) both equal the model; cur-quad on A,E_s,F_s,D forces
    d(E_s,F_s)>=b; convex function vanishing at 0,s,1 vanishes on [0,1]
    (control: vanishing at two points does not suffice).
 5. Cube filling: in a Euclidean box every pair of parallel edges at each
    stage has a Euclidean rectangle as endpoint configuration.
"""
import numpy as np, itertools
rng = np.random.default_rng(56)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# 1. l_p sector
def lp(v, p): return np.sum(np.abs(v)**p, axis=-1)**(1/p)
good = True
for p in (1.5, 3.0, 4.0):
    a = lambda r: np.array([r, 0.0]); b = lambda r: np.array([0.0, r])
    # geodesics in strictly convex normed space are straight segments
    H = lambda u, v: (u/(u+v))*a(u+v) + (v/(u+v))*b(u+v) if u+v > 0 else np.zeros(2)
    for _ in range(50):
        p1 = rng.random(2); p2 = rng.random(2); lam = rng.random()
        q = (1-lam)*p1 + lam*p2
        w = (1-lam)*H(*p1) + lam*H(*p2)
        good &= np.allclose(w, H(*q))
        good &= abs(lp(H(*p1)-H(*p2), p) - lp(p1-p2, p)) < 1e-12
    # parallelogram law fails for this pullback norm
    x = np.array([1.0, 0]); y = np.array([0, 1.0])
    pl = lp(x+y, p)**2 + lp(x-y, p)**2 - 2*(lp(x, p)**2 + lp(y, p)**2)
    good &= abs(pl) > 1e-3
check("1a l_p sector: H affine, pullback = l_p norm, non-Euclidean (Busemann alone insufficient)", good)

# hyperbolic plane, hyperboloid model
def hdist(x, y):
    B = x[0]*y[0] - x[1]*y[1] - x[2]*y[2]
    return np.arccosh(max(B, 1.0))
def hpt(r, th): return np.array([np.cosh(r), np.sinh(r)*np.cos(th), np.sinh(r)*np.sin(th)])
def hgeo(x, y, s):
    d = hdist(x, y)
    if d < 1e-14: return x.copy()
    return (np.sinh((1-s)*d)*x + np.sinh(s*d)*y)/np.sinh(d)
rs = np.linspace(0.05, 3, 60)
ratios = np.array([hdist(hpt(r, 0), hpt(r, 1.0))/r for r in rs])
check("1b hyperbolic rays: separation/r strictly increasing (linear-separation hypothesis is real)", np.all(np.diff(ratios) > 0))

# 2. tangent-limit
good = True
for _ in range(200):
    A, B = rng.random(2)*3 + 0.1; u, v = rng.uniform(-1, 1, 2)
    T = 1e6
    lhs = np.sqrt(T*T*A*A + B*B - 2*T*A*B*u) + np.sqrt(T*T*A*A + B*B - 2*T*A*B*v) - 2*T*A
    good &= abs(lhs + B*(u+v)) < 1e-4
    if u + v > 1e-3:
        good &= lhs < 0          # triangle inequality 2TA <= ... would fail
check("2 tangent limit -> -B(u+v); u+v>0 violates the triangle inequality", good)

# 3. CAT(0) inequalities in H^2, failure on sphere
def sdist(x, y): return np.arccos(np.clip(x@y, -1, 1))
def sgeo(x, y, s):
    d = sdist(x, y); return (np.sin((1-s)*d)*x + np.sin(s*d)*y)/np.sin(d)
def rpt_h(): return hpt(rng.random()*3, rng.random()*2*np.pi)
def rpt_s():
    v = rng.normal(size=3); v /= np.linalg.norm(v); return v
good = True; minquad = np.inf
for _ in range(3000):
    x, y, z = rpt_h(), rpt_h(), rpt_h()
    m = hgeo(x, y, .5)
    good &= hdist(z, x)**2 + hdist(z, y)**2 >= 2*hdist(z, m)**2 + .5*hdist(x, y)**2 - 1e-9
    s = rng.random(); e = hgeo(x, y, s)
    good &= hdist(z, e)**2 <= (1-s)*hdist(z, x)**2 + s*hdist(z, y)**2 - s*(1-s)*hdist(x, y)**2 + 1e-9
    A, Bq, C, D = rpt_h(), rpt_h(), rpt_h(), rpt_h()
    sl = hdist(A, Bq)**2 + hdist(Bq, C)**2 + hdist(C, D)**2 + hdist(D, A)**2
    dg = hdist(A, C)**2 + hdist(Bq, D)**2
    minquad = min(minquad, sl - dg)
check("3a cur-mid and cur-cn hold in the hyperbolic plane (3000)", good)
check("3b cur-quad holds in the hyperbolic plane (3000)", minquad >= -1e-9)
bad = 0
for _ in range(3000):
    x, y, z = rpt_s(), rpt_s(), rpt_s()
    if sdist(x, y) > 3.0: continue
    m = sgeo(x, y, .5)
    if sdist(z, x)**2 + sdist(z, y)**2 < 2*sdist(z, m)**2 + .5*sdist(x, y)**2 - 1e-9: bad += 1
check("3c control: cur-mid fails on the sphere (%d violations)" % bad, bad > 0)
# derivation: cur-mid twice + d(B,D)^2 <= 2d(B,m)^2+2d(m,D)^2 gives cur-quad
good = True
for _ in range(1000):
    A, Bq, C, D = rpt_h(), rpt_h(), rpt_h(), rpt_h(); m = hgeo(A, C, .5)
    s1 = hdist(Bq, A)**2 + hdist(Bq, C)**2 - 2*hdist(Bq, m)**2 - .5*hdist(A, C)**2
    s2 = hdist(D, A)**2 + hdist(D, C)**2 - 2*hdist(D, m)**2 - .5*hdist(A, C)**2
    s3 = 2*hdist(Bq, m)**2 + 2*hdist(m, D)**2 - hdist(Bq, D)**2
    sl = hdist(A, Bq)**2 + hdist(Bq, C)**2 + hdist(C, D)**2 + hdist(D, A)**2
    dg = hdist(A, C)**2 + hdist(Bq, D)**2
    good &= min(s1, s2, s3) >= -1e-9 and abs((sl - dg) - (s1 + s2 + s3)) < 1e-8
check("3d cur-quad = cur-mid(B) + cur-mid(D) + midpoint split, exactly (1000)", good)

# 4. rectangle filling algebra
good = True
for _ in range(500):
    a, b = rng.random(2)*4 + .1; s = rng.random()
    AC2 = a*a + b*b
    upper = (1-s)*AC2 + s*b*b - s*(1-s)*a*a
    Em2 = (s*a - a/2)**2 + b*b/4
    lower = 2*Em2 + AC2/2 - (s*a)**2
    model = ((1-s)*a)**2 + b*b
    good &= abs(upper - model) < 1e-9 and abs(lower - model) < 1e-9
    # cur-quad on A,E_s,F_s,D: diagonals^2 = s^2a^2+b^2 each, sides sa,x,sa,b
    x2min = 2*(s*s*a*a + b*b) - (2*s*s*a*a + b*b)
    good &= abs(x2min - b*b) < 1e-9
check("4a CN upper bound = cur-mid lower bound = model; cur-quad forces d(E_s,F_s) >= b", good)
# convex f with zeros at 0,s,1 is identically 0; with zeros at 0,1 only it need not be
good = True
for _ in range(300):
    s = rng.uniform(.05, .95); ts = np.linspace(0, 1, 401)
    # random convex piecewise-linear through (0,0),(s,0),(1,0) is forced to 0:
    # check by LP-free argument: any convex g>=its chords; sample candidates
    k = rng.integers(2, 6); A_ = rng.normal(size=k); B_ = rng.normal(size=k)
    g = lambda t: np.max(np.outer(t, A_) + B_, axis=1)
    vals = g(np.array([0, s, 1.0]))
    if np.allclose(vals, 0, atol=1e-12): good &= np.allclose(g(ts), 0, atol=1e-9)
    # explicit: f(t)<0 somewhere in (0,s) would force f(s)<0
    t0 = rng.uniform(0, s); lam = (1-s)/(1-t0)
    good &= abs(lam*t0 + (1-lam)*1 - s) < 1e-12
check("4b three zeros 0<s<1 force a convex function to vanish (interpolation identity)", good)
f2 = lambda t: t*(t-1)
check("4c control: convex t(t-1) vanishes at 0,1 but not between", f2(.5) < 0)

# 5. cube filling: parallel segments at each stage have rectangle endpoints
good = True
for d in (2, 3, 4):
    L = rng.random(d) + .5
    corners = [np.array(c)*L for c in itertools.product((0, 1), repeat=d)]
    for k in range(d):
        segs = [(c, c + np.eye(d)[k]*L[k]) for c in corners if c[k] == 0]
        for (p1, q1), (p2, q2) in itertools.combinations(segs, 2):
            # endpoints p1,q1,q2,p2 form a Euclidean rectangle
            sides = [np.linalg.norm(q1-p1), np.linalg.norm(q2-q1), np.linalg.norm(p2-q2), np.linalg.norm(p1-p2)]
            diag = [np.linalg.norm(q2-p1), np.linalg.norm(p2-q1)]
            good &= abs(sides[0]-sides[2]) < 1e-12 and abs(sides[1]-sides[3]) < 1e-12
            good &= abs(diag[0]**2 - sides[0]**2 - sides[1]**2) < 1e-9 and abs(diag[0]-diag[1]) < 1e-12
check("5 cube filling: parallel edges always span Euclidean rectangles (d=2,3,4)", good)
print("ALL PASS" if ok else "SOME FAIL")
