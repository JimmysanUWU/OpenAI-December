"""Round 160: Sha §23 (Definition 23.2 probe cuts, Proposition 23.4 proof: the threshold inequalities of
Theorem 7.2, the binomial array, the clipping constant C0).

Checks:
 1. the array rows: row j applied to the coefficient vector (column i <-> coefficient of degree k-1-i) equals
    [X^{k-1}] (theta (1+X))^j f(X); multiplying f by (theta(1+X))^a advances the row index by a; diagonal entries
    of G are theta^i (units). Exact, sympy, symbolic theta.
 2. first threshold inequality: l_{i'} - l_i <= (k0 L r0 / k)(i' - i) + k0 (L r0 + 1) delta + 1 <= i' - i + alpha k0
    for all i <= i' and many x, with t_i = min(1, max(0, delta ceil(L (x + r0 xi_i)/delta))), xi_i = delta floor(i/(k delta)),
    l_i = floor(k0 t_i), under k >= n s L^2, k0 = floor(n s), L >= r0, (L r0 + 1) delta <= alpha/2, 1/k0 <= alpha/2.
    Control: with k = k0 (no factor L^2) the first inequality's coefficient exceeds 1 and the bound fails.
 3. second threshold inequality at x = -4 C0: i + k0 - l_i <= k for all i (uses delta a reciprocal power of two).
    Control: a mesh delta that is not a reciprocal power of two (1/3) can make xi_i < 1/2 for i >= k/2.
 4. C0: the least C0 with RMS clipping error < 1e-3/sqrt(k*) for k* = 200 B g^2 (B = g = 1 and larger).
"""
import math, random
from fractions import Fraction as Fr
import sympy as sp
random.seed(160)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)

X, th = sp.symbols('X theta')
ok = True
for k in (3, 4, 6):
    nK = 2
    G = sp.Matrix((1 + nK)*k, k, lambda j, i: th**j*sp.binomial(j, i))
    fcoef = [sp.Symbol('f%d' % d) for d in range(k)]
    f = sum(c*X**d for d, c in enumerate(fcoef))
    vec = sp.Matrix([fcoef[k - 1 - i] for i in range(k)])
    for j in range((1 + nK)*k):
        lhs = (G[j, :]*vec)[0]
        rhs = sp.expand((th*(1 + X))**j*f).coeff(X, k - 1)
        ok &= sp.expand(lhs - rhs) == 0
    for a in range(1, nK*k):
        g = sp.expand((th*(1 + X))**a*f)
        for j in range((1 + nK)*k - a):
            rj = sp.expand((th*(1 + X))**j*g).coeff(X, k - 1)
            rja = sp.expand((th*(1 + X))**(j + a)*f).coeff(X, k - 1)
            ok &= sp.expand(rj - rja) == 0
    ok &= all(G[i, i] == th**i for i in range(k))
report("binomial array: rows compute [X^(k-1)] (theta(1+X))^j f, shifts advance rows, diag(G) = theta^i", ok)

def l_at(i, k, k0, L, r0, delta, x):
    xi = delta*math.floor(Fr(i)/(k*delta))
    t = min(Fr(1), max(Fr(0), delta*math.ceil(Fr(L)*(x + r0*xi)/delta)))
    return math.floor(k0*t)
def thresholds(k, k0, L, r0, delta, x):
    ts, ls = [], []
    for i in range(k):
        xi = delta*math.floor(Fr(i)/(k*delta))
        t = min(Fr(1), max(Fr(0), delta*math.ceil(Fr(L)*(x + r0*xi)/delta)))
        ts.append(t); ls.append(math.floor(k0*t))
    return ls
ok = True; ctrl = 0; cases = 0
for _ in range(120):
    C0 = random.choice([2, 3, 4]); r0 = 64*C0
    L = random.randint(r0, 3*r0); RK = Fr(random.randint(0, 5))
    alpha = 1/(1 + RK)
    e = 1
    while (Fr(L*r0 + 1)/2**e) > alpha/2: e += 1
    delta = Fr(1, 2**e)
    ns = random.randint(int(2*(1 + RK)) + 1, 60); k0 = ns
    k = random.randint(ns*L*L, 2*ns*L*L)
    x = Fr(random.randint(-40*C0, 40*C0), 10)
    # sample pairs i <= i', including pairs straddling a jump of xi
    for _ in range(400):
        i = random.randrange(k)
        ip = min(k - 1, i + random.choice([0, 1, random.randrange(1, 50), random.randrange(k - i)]))
        mid = Fr(k0*L*r0, k)*(ip - i) + k0*(L*r0 + 1)*delta + 1
        li, lip = l_at(i, k, k0, L, r0, delta, x), l_at(ip, k, k0, L, r0, delta, x)
        ok &= lip - li <= mid <= (ip - i) + alpha*k0
    # control: no L^2 factor
    kc = max(k0, 2)
    lc = thresholds(kc, k0, L, r0, delta, Fr(-r0, 2))
    ctrl += any(lc[ip] - lc[i] > (ip - i) + alpha*k0 for i in range(kc) for ip in range(i, kc))
    cases += 1
report("first threshold inequality of Theorem 7.2 (%d parameter sets)" % cases, ok)
report("control: without the factor L^2 in k the inequality fails (%d of %d)" % (ctrl, cases), ctrl > 0)

ok = True; ctrl = 0
for _ in range(200):
    C0 = random.choice([2, 3, 4]); r0 = 64*C0; L = random.randint(r0, 2*r0)
    delta = Fr(1, 2**random.randint(10, 16)); k0 = random.randint(1, 30); k = 2*k0 + random.randint(0, 200)
    x = Fr(-4*C0)
    ls = thresholds(k, k0, L, r0, delta, x)
    ok &= all(i + k0 - ls[i] <= k for i in range(k))
    ok &= all(delta*math.floor(Fr(i)/(k*delta)) >= Fr(1, 2) for i in range((k + 1)//2, k))
    d3 = Fr(1, 3)
    ctrl += any(d3*math.floor(Fr(i)/(k*d3)) < Fr(1, 2) for i in range((k + 1)//2, k))
report("second threshold inequality at x = -4 C0: i + k0 - l_i <= k, and xi_i >= 1/2 for i >= k/2", ok)
report("control: the mesh 1/3 gives xi_i < 1/2 for some i >= k/2 (%d of 200)" % ctrl, ctrl > 0)

def clip_rms(C):
    # E[(|Z| - C)_+^2] = 2 [ (1 + C^2) Q(C) - C phi(C) ]
    phi = math.exp(-C*C/2)/math.sqrt(2*math.pi); Q = 0.5*math.erfc(C/math.sqrt(2))
    return math.sqrt(2*((1 + C*C)*Q - C*phi))
ok = True; out = []
for kstar in (200, 800, 1800, 200*10*9):
    C = 0.0
    while clip_rms(C) >= 1e-3/math.sqrt(kstar): C += 0.01
    out.append((kstar, round(C, 2)))
    ok &= C < 10
report("C0 exists and is small: " + ", ".join("k*=%d: C0=%.2f" % z for z in out), ok)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
