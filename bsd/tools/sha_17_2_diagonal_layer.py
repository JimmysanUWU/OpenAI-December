"""Round 173: Sha §17.2, Lemma 17.11 (one diagonal layer; imported by BSD through [34, Sections 17.1-17.4]).

Checks:
 1. step (1): for polynomials a (length two) and c (length n), the remainder of a*c modulo the monic node polynomial
    prod_{i=1..n} (r - z^i) has coefficients in Z[z], and at z = 0 it is a*c truncated to its first n coefficients
    (exact, sympy, n = 2..6).
 2. the wire-width step: with outputs w_i = (x_{i+1} - r x_i) y(r), 0 <= i < b, and deg y < b, the products v_i = x_i y
    are recovered exactly: [r^j] v_0 = -[r^{b+j}] sum_i r^{b-1-i} w_i, then v_{i+1} = w_i + r v_i (random integer data).
    Control: with deg y = b (one more coefficient) the same formulas fail.
 3. (b+1) floor(w/b) - B >= (1 + 1/b)(w - B) with B = b(b+1), exhaustively for b <= 40, w <= 4000.
 4. the parameters b = ceil(t/log t), H = t^4, k = ceil(t/log(1 + 1/b)): starting from width t^5 the wires reach e^t >= m
    after k steps; 2k log((1 + 1/(2b))(1 + 1/H)) = t + O(log t); log kappa_0 = O(t^2) for kappa_0 = C(2k,k)(bH)^{2k}; and
    the initial dimension t^10 ((2b+1)(H+1))^{2k} is at most m kappa_0 poly(t) (log ratio O(log t)), for t up to 10^4.
"""
import math, random
import sympy as sp
random.seed(173)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)

r, z = sp.symbols('r z')
ok1 = True
for n in range(2, 7):
    for _ in range(3):
        a = random.randint(-5, 5) + random.randint(-5, 5)*r
        c = sum(random.randint(-5, 5)*r**i for i in range(n))
        node = sp.prod([r - z**i for i in range(1, n + 1)])
        rem = sp.rem(sp.expand(a*c), sp.expand(node), r)
        P = sp.Poly(rem, r)
        ok1 &= all(sp.denom(sp.together(co)) == 1 for co in P.all_coeffs())
        trunc = sp.expand(sum(sp.Poly(sp.expand(a*c), r).coeff_monomial(r**i)*r**i for i in range(n)))
        ok1 &= sp.expand(rem.subs(z, 0) - trunc) == 0
report("step (1): remainder modulo prod (r - z^i) lies in Z[z][r] and at z = 0 is the truncated product (n = 2..6)", ok1)

def pmul(a, b):
    out = [0]*(len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b): out[i + j] += ai*bj
    return out
def padd(a, b):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]
def shift(a, k): return [0]*k + a
ok2 = True
for _ in range(500):
    b = random.randint(1, 8)
    xs = [random.randint(-9, 9) for _ in range(b + 1)]
    y = [random.randint(-9, 9) for _ in range(b)]
    w = [pmul([xs[i + 1], -xs[i]], y) for i in range(b)]          # (x_{i+1} - r x_i) y
    S = [0]
    for i in range(b): S = padd(S, shift(w[i], b - 1 - i))
    S = S + [0]*(3*b)
    v0 = [-S[b + j] for j in range(b)]
    v = [v0]
    for i in range(b):
        v.append(padd(w[i], shift(v[i], 1)))
    for i in range(b + 1):
        target = [xs[i]*yy for yy in y]
        got = (v[i] + [0]*(2*b))[:2*b]
        ok2 &= got[:b] == target and all(g == 0 for g in got[b:])
# control: with deg y = b the same formulas no longer recover the products
bad = 0
for _ in range(500):
    b = random.randint(1, 8)
    xs = [random.randint(-9, 9) for _ in range(b + 1)]
    y = [random.randint(-9, 9) for _ in range(b + 1)]
    w = [pmul([xs[i + 1], -xs[i]], y) for i in range(b)]
    S = [0]
    for i in range(b): S = padd(S, shift(w[i], b - 1 - i))
    S = S + [0]*(3*b)
    v0 = [-S[b + j] for j in range(b)]
    bad += (v0 + [0]*3)[:b + 1] != [xs[0]*yy for yy in y]
report("wire-width step: the products x_i y are recovered exactly from the outputs (500 cases)", ok2)
report("control: with deg y = b the recovery fails (%d of 500)" % bad, bad > 0)

ok3 = True
for b in range(1, 41):
    B = b*(b + 1)
    for w in range(0, 4001):
        ok3 &= (b + 1)*(w//b) - B >= (1 + 1/b)*(w - B) - 1e-9
report("(b+1) floor(w/b) - B >= (1 + 1/b)(w - B), exhaustive for b <= 40, w <= 4000", ok3)

ok4 = True; rows = []
for t in (20, 50, 100, 300, 1000, 3000, 10000):
    b = math.ceil(t/math.log(t)); H = t**4; k = math.ceil(t/math.log(1 + 1/b)); B = b*(b + 1)
    # widths reach e^t: (t^5 - B)(1 + 1/b)^k + B >= e^t
    logw = math.log(t**5 - B) + k*math.log(1 + 1/b)
    ok4 &= logw >= t
    E = 2*k*math.log((1 + 1/(2*b))*(1 + 1/H))
    logk0 = math.lgamma(2*k + 1) - 2*math.lgamma(k + 1) + 2*k*math.log(b*H)
    logdim = 10*math.log(t) + 2*k*math.log((2*b + 1)*(H + 1))
    ratio = logdim - t - logk0                          # log(dim/(m kappa_0)) with m = e^t at the top of its range
    rows.append((t, round((E - t)/math.log(t), 2), round(logk0/t**2, 2), round(ratio/math.log(t), 2)))
    ok4 &= abs(E - t) <= 12*math.log(t) and logk0 <= 20*t**2 and ratio <= 30*math.log(t)
report("parameters: wires reach e^t; (E - t)/log t, log kappa_0/t^2, log(dim/(m kappa_0))/log t bounded: %s" % rows, ok4)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
