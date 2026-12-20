"""Round 184: Sha §16.1.3-16.1.4 (Defs 16.3-16.6, Example 16.7): the shell integrals.
Checks (numerical integration over the shell 1 < r < p):
 1. Def 16.3: nu = t * int_I dlog s / s = t(1/a - 1/b), mu = t*lambda.
 2. Def 16.4: with band cap lambda <= .58 < log 2 <= log p there is at most one j with p^j r in I.
    Control: a band wider than log p has two shifts for some r.
 3. Def 16.5: the local length of a single tag on the whole station is h*mu (integral of h t dr/r
    over the shell points with p^j r in I).
 4. Example 16.7: for I' = p^d I the node length int t t' min(g_j, g_{j+d}) dr/r^2 summed over pieces
    equals t t' p^-d log p int_I dlog s / s, i.e. t' p^-d log p times the slot slope nu.
 5. The prefix identity: weighting digit i by the product of the preceding bases is a bijection
    prod [0, b_i) -> [0, prod b_i), and the widths (logs) add.
"""
import itertools, math, random
from scipy.integrate import quad
random.seed(184)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1

def shifts(r, p, a, b):
    out = []
    for j in range(-60, 60):
        s = p**j*r
        if a < s < b: out.append(j)
    return out
ok1 = ok2 = ok3 = ok4 = True; ctrl = 0
for _ in range(40):
    p = random.choice([2, 3, 5, 7, 11])
    a = math.exp(random.uniform(-3, 3)); lam = random.uniform(0.54, 0.58); b = a*math.exp(lam)
    t, tp, h = random.uniform(0.1, 2), random.uniform(0.1, 2), random.uniform(0.1, 3)
    nu = t*quad(lambda s: 1/s/s, a, b)[0]
    ok1 &= abs(nu - t*(1/a - 1/b)) < 1e-9*(1 + nu)
    rs = [1 + (p - 1)*(k + .5)/2000 for k in range(2000)]
    ok2 &= all(len(shifts(r, p, a, b)) <= 1 for r in rs)
    wide = a*p*1.3
    ctrl += any(len(shifts(r, p, a, wide)) > 1 for r in rs)
    # pieces of the shell where a shift j is active: r in (a p^-j, b p^-j) cap (1, p)
    loclen = 0.0; node = 0.0; ell = math.log(p); d = random.randint(1, 3)
    for j in range(-60, 60):
        lo, hi = max(1.0, a/p**j), min(float(p), b/p**j)
        if lo >= hi: continue
        loclen += quad(lambda r: h*t/r, lo, hi)[0]
        gj, gjd = ell*p**(-j), ell*p**(-j - d)
        node += quad(lambda r: t*tp*min(gj, gjd)/r**2, lo, hi)[0]
    ok3 &= abs(loclen - h*t*lam) < 1e-8
    ok4 &= abs(node - t*tp*p**(-d)*ell*(1/a - 1/b)) < 1e-8*(1 + node)
check("Def 16.3: nu = t(1/a - 1/b)", ok1)
check("Def 16.4: at most one active shift when lambda <= .58", ok2)
check("control: a band wider than log p has two shifts somewhere", ctrl == 40, f"{ctrl}/40")
check("Def 16.5: local length on the station = h*mu", ok3)
check("Example 16.7: node length = t t' p^-d log p int_I dlog s/s", ok4)
ok5 = True
for _ in range(50):
    bases = [random.randint(2, 6) for _ in range(random.randint(1, 4))]
    vals = set()
    for digits in itertools.product(*[range(b) for b in bases]):
        v = sum(x*math.prod(bases[:i]) for i, x in enumerate(digits)); vals.add(v)
    ok5 &= vals == set(range(math.prod(bases))) and abs(sum(map(math.log, bases)) - math.log(math.prod(bases))) < 1e-12
check("prefix identity is a bijection onto [0, prod b) and widths add", ok5)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
