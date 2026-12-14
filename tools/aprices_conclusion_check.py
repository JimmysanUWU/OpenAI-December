"""Round 135: AC section A9 (conclusion of thm:Aprices: local soft-sum bound, roots-of-unity
maximum principle, translation averaging). C, 2026-12-14."""
import math
import numpy as np
rng = np.random.default_rng(135)
ok_all = True
def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))
def soft(w, xs):
    xs = np.asarray(xs, float); m = xs.max()
    return m + w * math.log(np.sum(np.exp((xs - m) / w)))

# 1. weights sqrt(p_i): soft_{w'}(x_i - s(lambda/2) log p_i) with p_i ~ exp(x_i/(w'+s lambda/2)) equals soft_{w'+s lambda/2}(x)
ok1 = True; ok1b = True
for trial in range(300):
    s = int(rng.integers(1, 6)); wp = rng.uniform(0.05, 3); lam = rng.uniform(0.01, 2)
    x = rng.normal(size=s) * 3
    W = wp + s * lam / 2
    p = np.exp(x / W); p /= p.sum()
    val = soft(wp, x - s * lam / 2 * np.log(p))
    ok1 &= abs(val - soft(W, x)) < 1e-9
    for _ in range(20):                                   # the choice is the minimizer over the simplex
        q = rng.dirichlet(np.ones(s))
        ok1b &= soft(wp, x - s * lam / 2 * np.log(q)) >= val - 1e-9
check("1a the stated p_i turn the weighted bound into the ordinary sum bound with parameter w'+s lambda/2", ok1)
check("1b and that choice minimizes the weighted bound over all probability vectors", ok1b)

# 2. T(0)^n is the average of T(zeta)^n over the dn+1 roots of zeta^{dn+1} = 1
ok2 = True; ctrl = False
for trial in range(40):
    d = int(rng.integers(1, 4)); n = int(rng.integers(1, 5)); k = 3
    coefs = [rng.normal(size=(k, k)) + 1j * rng.normal(size=(k, k)) for _ in range(d + 1)]
    Tz = lambda z: sum(c * z ** i for i, c in enumerate(coefs))
    Np = d * n + 1
    avg = sum(np.linalg.matrix_power(Tz(np.exp(2j * np.pi * a / Np)), n) for a in range(Np)) / Np
    ok2 &= np.allclose(avg, np.linalg.matrix_power(Tz(0), n), atol=1e-8)
    if d * n >= 1:
        Nb = d * n
        avg2 = sum(np.linalg.matrix_power(Tz(np.exp(2j * np.pi * a / Nb)), n) for a in range(Nb)) / Nb
        ctrl |= not np.allclose(avg2, np.linalg.matrix_power(Tz(0), n), atol=1e-6)
check("2a T(0)^n = mean of T(zeta)^n over the (dn+1)-th roots of unity", ok2)
check("2b control: with only dn roots the top degree aliases onto the constant term", ctrl)

# 3. the resulting disk maximum principle per copy: (1/n) log||T(0)^n|| <= max log||T(z)|| + log(dn+1)/n
ok3 = True
for trial in range(40):
    d = 2; k = 3
    coefs = [rng.normal(size=(k, k)) for _ in range(d + 1)]
    Tz = lambda z: sum(c * z ** i for i, c in enumerate(coefs))
    mx = max(math.log(np.linalg.norm(Tz(np.exp(1j * th)), 2)) for th in np.linspace(0, 2 * np.pi, 721))
    for n in (1, 5, 20):
        lhs = math.log(np.linalg.norm(np.linalg.matrix_power(Tz(0), n), 2)) / n
        ok3 &= lhs <= mx + math.log(d * n + 1) / n + 1e-6
check("3 (1/n) log||T(0)^n|| <= max_{|z|=1} log||T(z)|| + O(log(n+1))/n (soft sum of dn+1 equal terms)", ok3)

# 4. continuity from the ordinary sum bound: |e^{P(T)/w} - e^{P(T')/w}| <= e^{P(T-T')/w}, model P = w log ||.||
ok4 = True
for trial in range(300):
    w = rng.uniform(0.1, 3); A = rng.normal(size=(3, 3)); B = rng.normal(size=(3, 3)) * rng.uniform(0, 2)
    P = lambda X: w * math.log(np.linalg.norm(X, 2) + 1e-300)
    ok4 &= P(A + B) <= soft(w, [P(A), P(B)]) + 1e-9
    ok4 &= abs(math.exp(P(A) / w) - math.exp(P(B) / w)) <= math.exp(P(A - B) / w) + 1e-9
check("4 sum bound and its continuity consequence for a norm-type local functional", ok4)

# 5. averaging over boxes of integer powers of commuting translations: boundary loss <= 2/L
ok5 = True
for L in (5, 20, 80):
    f = rng.uniform(size=(3 * L, 3 * L))
    box = lambda a, b: f[a:a + L, b:b + L].mean()
    for (a, b) in ((L, L), (L + 1, L), (L, L + 1)):
        ok5 &= abs(box(a, b) - box(L, L)) <= 2 / L + 1e-12
check("5 Folner boxes: a unit translation changes a box average by at most 2/L (boundary loss -> 0)", ok5)

# 6. subtraction of harmonic polynomials: Re of a holomorphic polynomial, so |e^{h}| = e^{Re h}
ok6 = True
for trial in range(50):
    deg = 4; a = rng.normal(size=deg + 1); b = rng.normal(size=deg + 1)
    z = complex(*rng.uniform(-0.7, 0.7, 2)); rr, th = abs(z), np.angle(z)
    u = sum(a[j] * rr ** j * math.cos(j * th) + b[j] * rr ** j * math.sin(j * th) for j in range(deg + 1))
    h = sum((a[j] - 1j * b[j]) * z ** j for j in range(deg + 1))
    ok6 &= abs(abs(np.exp(h)) - math.exp(u)) < 1e-9 * math.exp(abs(u))
check("6 every harmonic trigonometric polynomial is Re h for a holomorphic polynomial h, and |e^h| = e^{Re h}", ok6)

print("ALL PASS" if ok_all else "SOME FAIL")
