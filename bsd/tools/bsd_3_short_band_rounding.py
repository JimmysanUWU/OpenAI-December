"""Round 200: BSD's restatement of the Sha slot bounds (Def 3.30, (3.12)) and the short-band rounding
step on BSD p. 106 (read from the page image: the change in x is at most sqrt(delta)).
Checks:
 1. d/dx[(1 - e^{-x^2}) log(2/x^2)] = 2x e^{-x^2} log(2/x^2) - 2(1 - e^{-x^2})/x (symbolic), and it stays
    bounded as x -> 0 (it tends to 0) and on (0, sqrt(.58)].
 2. nu = t(1/a - 1/b) = t(1 - e^{-lambda})/a for b = a e^lambda.
 3. sqrt(lambda + delta) - sqrt(lambda) <= sqrt(delta) for all lambda, delta >= 0; the weaker
    "<= delta" (the extracted text's reading) fails for small delta (control).
 4. Twist rounding: h = round(n z/log 2) gives |h log 2/n - z| <= log 2/(2n).
 5. The bound function g(lambda) = (1 - e^{-lambda}) log(2/lambda) is continuous at 0 with limit 0, so
    rounding a band's log length up by delta <= 2/B0 changes the upper bound by O(sqrt(delta)).
"""
import math, random
import sympy as sp
random.seed(200)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
x = sp.symbols('x', positive=True)
F = (1 - sp.exp(-x**2))*sp.log(2/x**2)
claimed = 2*x*sp.exp(-x**2)*sp.log(2/x**2) - 2*(1 - sp.exp(-x**2))/x
check("derivative formula", sp.simplify(sp.diff(F, x) - claimed) == 0)
check("derivative -> 0 as x -> 0", sp.limit(claimed, x, 0, '+') == 0)
mx = max(abs(float(claimed.subs(x, v))) for v in [k*math.sqrt(.58)/2000 for k in range(1, 2001)])
check("derivative bounded on (0, sqrt(.58)]", mx < 5, f"max |F'| = {mx:.3f}")
ok2 = True
for _ in range(1000):
    a = math.exp(random.uniform(-3, 3)); lam = random.uniform(1e-6, .58); t = random.uniform(.1, 5)
    ok2 &= abs(t*(1/a - 1/(a*math.exp(lam))) - t*(1 - math.exp(-lam))/a) < 1e-12*(1 + t/a)
check("nu = t(1 - e^-lambda)/a", ok2)
ok3 = True; ctrl3 = 0
for _ in range(5000):
    lam = random.uniform(0, .58); d = 10**random.uniform(-8, -0.3)
    diff = math.sqrt(lam + d) - math.sqrt(lam)
    ok3 &= diff <= math.sqrt(d) + 1e-15
    ctrl3 += diff > d
check("sqrt(lambda + delta) - sqrt(lambda) <= sqrt(delta)", ok3)
check("control: the bound 'delta' instead of 'sqrt(delta)' fails often", ctrl3 > 500, f"{ctrl3}/5000")
ok4 = True
for _ in range(5000):
    n = random.randint(10, 10**6); z = random.uniform(-5, 5)
    h = round(n*z/math.log(2))
    ok4 &= abs(h*math.log(2)/n - z) <= math.log(2)/(2*n) + 1e-15
check("twist by 2^h is within log 2/(2n) of z", ok4)
g = lambda l: (1 - math.exp(-l))*math.log(2/l)
ok5 = all(abs(g(l + d) - g(l)) <= 6*math.sqrt(d) for l in [10**(-k) for k in range(1, 9)] for d in [10**(-k) for k in range(3, 10)])
check("g(lambda) moves by O(sqrt(delta)) for short bands", ok5 and g(1e-12) < 1e-9)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
