"""Round 189: Sha Thm 14.1 (activation cost): the separating scores, the window bookkeeping,
Example 14.2 and the group sizes.
Checks:
 1. Bin separation: with scores x: 2cz, y: 2c'z - c'^2, probe: 2cz - c^2 and momentum addition
    z_probe = z_x + z_y, the slot scores minus the probe score equal (z_y - c)^2 - (z_y - c')^2,
    which is > 0 when z_y is closer to c' than to c and vanishes identically when c = c' (symbolic
    and on random bin layouts).
 2. Example 14.2 and its general rule: refining U input parts and V output parts of (0,1) into UV
    positions gives the printed pairs for (U,V) = (3,2), each input index V times, each output U times.
 3. Shrinking: 1 - (1 - s)^(p+1) <= (p+1)s; with s = 1/e10 + 2E/t the multiplier width
    c a (1-s)(t + xi) lies in (0, c a t] for |xi| <= E < t (and fails without the 2E/t correction,
    control).
 4. The convex piecewise affine X-scores: on the interior of each grid box its affine piece is the
    maximum and strictly dominates every other piece (random separable functions, k = 1..3 axes).
 5. Group sizes: M/L = (m/l)(V/U)^k with m/l = (1+t)^(g+2), U/V = 1+t, k = g+1 gives 1+t rows
    per column, which is what the Wishart condition (M-L)B >= LA with B/A = 1/t needs.
"""
import math, random, itertools
import sympy as sp
random.seed(189)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1

c, cp, zx, zy = sp.symbols('c cp zx zy', real=True)
expr = 2*c*zx + (2*cp*zy - cp**2) - (2*c*(zx + zy) - c**2)
check("slot scores minus probe score = (z_y - c)^2 - (z_y - c')^2", sp.expand(expr - ((zy - c)**2 - (zy - cp)**2)) == 0)
ok1 = True
for _ in range(2000):
    centers = sorted(random.uniform(1, 2) for _ in range(6))
    i, j = random.randrange(6), random.randrange(6)
    # window of the multiplier: points closer to centers[j] than to any other center
    lo = (centers[j - 1] + centers[j])/2 if j else centers[j] - 0.1
    hi = (centers[j] + centers[j + 1])/2 if j < 5 else centers[j] + 0.1
    z = random.uniform(lo, hi)
    d = (z - centers[i])**2 - (z - centers[j])**2
    ok1 &= (d > 0) if i != j else abs(d) < 1e-15
check("difference > 0 across bins, = 0 within a bin (2000 random layouts)", ok1)

# 2. Example 14.2
def refine(U, V):
    return [(k*U//(U*V) + 1, k*V//(U*V) + 1) for k in range(U*V)]
check("Example 14.2: (3,2) gives (1,1),(1,1),(2,1),(2,2),(3,2),(3,2)",
      refine(3, 2) == [(1, 1), (1, 1), (2, 1), (2, 2), (3, 2), (3, 2)], str(refine(3, 2)))
ok2 = True
for U in range(1, 9):
    for V in range(1, 9):
        R = refine(U, V)
        ok2 &= all(sum(1 for a, b in R if a == i) == V for i in range(1, U + 1))
        ok2 &= all(sum(1 for a, b in R if b == j) == U for j in range(1, V + 1))
        # each position's input and output subintervals overlap (contain the position's cell)
        ok2 &= all((a - 1)/U <= (k + .5)/(U*V) <= a/U and (b - 1)/V <= (k + .5)/(U*V) <= b/V for k, (a, b) in enumerate(R))
check("each input index occurs V times, each output U times, and the pairs overlap (U, V <= 8)", ok2)

# 3. shrinking
e10 = 1e4
ok3 = True; ctrl3 = 0
for _ in range(5000):
    p = random.randint(1, 200); s = random.uniform(0, 0.01)
    ok3 &= 1 - (1 - s)**(p + 1) <= (p + 1)*s + 1e-15
    t = random.uniform(1e-4, 2); E = random.uniform(0, 0.9*t); xi = random.uniform(-E, E); a = random.uniform(0.1, 3); cc = random.uniform(1, 2)
    sig = 1/e10 + 2*max(abs(xi), E)/t
    if sig >= 1: continue
    w = cc*a*(1 - sig)*(t + xi)
    ok3 &= 0 < w <= cc*a*t + 1e-12
    sig0 = 1/e10
    ctrl3 += cc*a*(1 - sig0)*(t + E) > cc*a*t
check("Bernoulli bound and 0 < multiplier width <= c a t with the 2E/t correction", ok3)
check("control: without the correction the multiplier can be too wide", ctrl3 > 0, f"{ctrl3}/5000")

# 4. separable convex piecewise affine scores
ok4 = True
for _ in range(300):
    k = random.randint(1, 3); U = random.randint(2, 5)
    slopes = [sorted(random.sample(range(1, 40), U)) for _ in range(k)]
    # breaks at i/U; continuous convex f_k with these slopes; pieces: a_i x + b_i
    pieces = []
    for ax in range(k):
        ps = []; b = 0.0
        for i, sl in enumerate(slopes[ax]):
            if i: b = ps[-1][1] + (ps[-1][0] - sl)*(i/U)     # continuity at x = i/U
            ps.append((sl, b))
        pieces.append(ps)
    for _ in range(20):
        idx = [random.randrange(U) for _ in range(k)]
        pt = [(idx[a] + random.uniform(0.05, 0.95))/U for a in range(k)]
        val = lambda J: sum(pieces[a][J[a]][0]*pt[a] + pieces[a][J[a]][1] for a in range(k))
        own = val(idx)
        others = [val(J) for J in itertools.product(range(U), repeat=k) if list(J) != idx]
        ok4 &= all(own > o for o in others)
check("on each box interior its affine piece strictly dominates all others", ok4)

# 5. group sizes
ok5 = True
for _ in range(200):
    g = random.randint(1, 6); t = random.uniform(1/50, 2); k = g + 1
    ratio_ml = (1 + t)**(g + 2); UV = 1 + t
    ok5 &= abs(ratio_ml*(1/UV)**k - (1 + t)) < 1e-9*(1 + t)
    A = 1.0; B = A/t; L = 1000; M = L*(1 + t)
    ok5 &= (M - L)*B >= L*A - 1e-9
check("M/L = 1 + t and (M - L)B >= LA with B/A = 1/t", ok5)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
