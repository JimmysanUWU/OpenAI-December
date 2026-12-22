"""Round 225: RH §§3.4.18-3.4.24 (dividing a height budget; entropy loss; recovering a lower bound for height):
the arithmetic in §3.4.24's probe estimate and the potential of Def 3.78.
Checks:
 1. §3.4.24's place count: for a Galois field K of degree d and any sigma in Gal(K/Q), summing n_v log p over primes p
    in (X, Y) and over the places v | p with Frobenius sigma^{-1} (n_v = local degree / d) gives (Y - X)/d + o(Y), the
    factor |C| of the class cancelling as the text says. K = splitting field of x^3 - 2 (Gal = S_3, d = 6), all three
    classes (identity, a transposition, a 3-cycle), primes in (10^6, 3*10^6); also K = Q(i) (d = 2).
 2. Control: without retaining a single Frobenius element (summing over the whole class) the transposition sum is
    3/6 of the interval, not 1/6, so the normalization depends on keeping one element.
 3. theta phi(xi) = p - p^p has valuation exactly log p (1 - p^{p-1} is a p-adic unit), as used for the projected
    valuation n log p.
 4. The tail bound sqrt(M) int_{MT}^inf T dr/r^2 = M^{-1/2}, the envelope int_{a'}^{b'} r dr/r^2 = log(b'/a'), and the
    convexity step s (C(0) - C(-b'/s)) <= b' C'_+(0) for a convex C.
 5. Def 3.78's sensor term alpha (w + beta) + e^{-beta}/a: its minimum over beta > 0 is alpha (w + 1 + log(1/(a alpha)))
    at beta = log(1/(a alpha)), positive since alpha <= 1/a - 1/b < 1/a.
"""
import math, random
from sympy import primerange
random.seed(225)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
X, Y = 10**6, 3 * 10**6
sums = {"id": 0.0, "transposition": 0.0, "3-cycle": 0.0}; whole_class_transp = 0.0
for p in primerange(X, Y):
    if p % 3 == 2:
        # Frobenius class: transpositions (|C| = 3, f = 2): 3 places, n_v = 2/6, one place has Frobenius = the given sigma
        sums["transposition"] += (1/3) * math.log(p); whole_class_transp += 3 * (1/3) * math.log(p)
    else:
        cube = pow(2, (p - 1)//3, p) == 1
        if cube:   # split completely: 6 places, n_v = 1/6, all Frobenius = id
            sums["id"] += 6 * (1/6) * math.log(p)
        else:      # 3-cycles (|C| = 2, f = 3): 2 places, n_v = 3/6, Frobenius sigma at one and sigma^-1 at the other
            sums["3-cycle"] += (1/2) * math.log(p)
ratios = {k: v / (Y - X) for k, v in sums.items()}
ok1 = all(abs(r - 1/6) < 0.006 for r in ratios.values())
qi = {"id": 0.0, "conj": 0.0}
for p in primerange(X, Y):
    if p % 4 == 1: qi["id"] += 2 * (1/2) * math.log(p)
    else: qi["conj"] += 1 * math.log(p)
ok1 &= all(abs(v/(Y - X) - 1/2) < 0.006 for v in qi.values())
check("1. place-weighted log p over retained Frobenius gives (Y - X)/d for every class (S_3 and Q(i))", ok1,
      "(" + ", ".join(f"{k} {r:.4f}" for k, r in ratios.items()) + f"; Q(i) {qi['id']/(Y-X):.4f}, {qi['conj']/(Y-X):.4f})")
check("control: summing over the whole transposition class gives 3/6, not 1/6", abs(whole_class_transp/(Y - X) - 0.5) < 0.01, f"({whole_class_transp/(Y-X):.4f})")
ok3 = all(math.gcd((1 - p**(p - 1)) % p**6, p) == 1 for p in (2, 3, 5, 7))
check("3. 1 - p^{p-1} is a p-adic unit, so v(p - p^p) = log p", ok3)
ok4 = True
for _ in range(100):
    M = random.uniform(1.5, 100); T = random.uniform(1, 1e4)
    ok4 &= abs(math.sqrt(M) * T / (M*T) - M**-0.5) < 1e-12
    a, b = sorted(random.uniform(0.1, 10) for _ in range(2))
    n = 20000; h = (b - a)/n; env = sum(1/(a + (i + .5)*h) for i in range(n)) * h
    ok4 &= abs(env - math.log(b/a)) < 1e-6
    c2, c1 = random.uniform(0, 3), random.uniform(-2, 2)
    C = lambda u: c2*u*u + c1*u + 1.0; Cp = c1
    bp = random.uniform(0.1, 3); s = random.uniform(0.5, 50)
    ok4 &= s*(C(0) - C(-bp/s)) <= bp*Cp + 1e-12
check("4. tail bound M^{-1/2}, envelope log(b'/a'), and the convexity step for the lowered tent", ok4)
ok5 = True
for _ in range(200):
    a = random.uniform(0.5, 6); b = a * math.exp(random.uniform(0.01, 0.6)); alpha = random.uniform(0.01, 1)*(1/a - 1/b)
    w = random.uniform(0, 5); beta0 = math.log(1/(a*alpha))
    f = lambda beta: alpha*(w + beta) + math.exp(-beta)/a
    ok5 &= beta0 > 0 and abs(f(beta0) - alpha*(w + 1 + math.log(1/(a*alpha)))) < 1e-12
    ok5 &= all(f(beta0) <= f(beta0 + d) + 1e-15 for d in (-0.5*beta0, 0.3, 2.0))
check("5. the optimal beta in the sensor term is log(1/(a alpha)) > 0, with minimum alpha (w + 1 + log(1/(a alpha)))", ok5)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
