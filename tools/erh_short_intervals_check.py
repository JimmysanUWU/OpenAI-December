"""Checks (C, round 14) of ERH Appendix A, Corollary cor:short (primes of a
Frobenius class in short intervals).  Self-written; reads nothing from the
release.  ALL PASS expected.
"""
import math, itertools
import numpy as np

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1

# 1. Mellin bound |M(sigma+it)| << eta (1+eta|t|)^-3 for a fixed bump w
def bump(v):
    v = np.asarray(v, dtype=float); out = np.zeros_like(v)
    m = (v > 0) & (v < 1)
    out[m] = np.exp(-1/(v[m]*(1 - v[m])))
    return out
Z = np.trapezoid(bump(np.linspace(0, 1, 200001)), np.linspace(0, 1, 200001))
def M(s, eta, N=40001):
    v = np.linspace(0, 1, N)                 # u = 1 + eta v
    u = 1 + eta*v
    return eta*np.trapezoid(bump(v)/Z*u**(s - 1), v)
ratios = []
for eta in [1, .3, .1, .03, .01]:
    for sig in [-.5, .5, 1, 2]:
        for t in [0, 1, 10, 30, 100, 300, 1000, 3000]:
            if eta*t > 300: continue
            val = abs(M(complex(sig, t), eta))
            ratios.append(val/(eta*(1 + eta*t)**-3))
# The implied constant depends on w (this bump has large third derivative,
# so it is about 2e3); what matters is that it does not grow with eta|t|
# or as eta -> 0.  The ratio peaks near eta|t| ~ 30 and then decays.
check(f"Mellin |M| / (eta (1+eta|t|)^-3) bounded uniformly in eta, t (max {max(ratios):.3g}, a w-constant)",
      max(ratios) < 5000)
tail = [abs(M(complex(.5, 300/eta), eta, 200001))/(eta*(1 + 300)**-3) for eta in [1, .1, .01]]
check(f"... and decays for large eta|t| (at eta|t| = 300: max {max(tail):.2g})", max(tail) < 10)
check("M(1) = eta * int w", abs(M(1, .1) - .1) < 1e-6)

# 2. zero sum: eta * sum_k (A + B log(2+k)) (1+eta k)^-3 << A + B(log(1/eta)+1)
ok = True; worst = 0
for eta in [1, .1, .01, .001, 1e-4]:
    k = np.arange(0, int(200/eta) + 1)
    s0 = eta*np.sum((1 + eta*k)**-3.0)
    s1 = eta*np.sum(np.log(2 + k)*(1 + eta*k)**-3.0)
    worst = max(worst, s0, s1/(math.log(1/eta) + 1))
    ok &= np.all(np.log(2 + k) <= math.log(1/eta) + np.log(2 + eta*k) + 1e-12)
check("log(2+|t|) <= log(1/eta) + log(2+eta|t|) for eta <= 1", ok)
check(f"zero-sum factors bounded uniformly in eta (max {worst:.3g})", worst < 3)
# a zero within unit height of t contributes >= 1/5 to sum Re 1/(2+it-rho)
b = np.linspace(0, 1, 101)[:, None]; d = np.linspace(-1, 1, 201)[None, :]
check("Re 1/(2+it-rho) >= 1/5 when |Im rho - t| <= 1, 0 <= Re rho <= 1",
      np.min((2 - b)/((2 - b)**2 + d**2)) >= .2)

# 3. prime powers: sum_{j>=2} sum_{p^j <= 2x} log p << sqrt x + x^{1/3} log 2x
def primes_upto(n):
    s = np.ones(n + 1, bool); s[:2] = False
    for i in range(2, int(n**.5) + 1):
        if s[i]: s[i*i::i] = False
    return np.nonzero(s)[0]
P = primes_upto(3*10**7)
ok = True
for x in [10**3, 10**5, 10**7]:
    tot = 0.0
    for j in range(2, int(math.log2(2*x)) + 1):
        lim = (2*x)**(1/j)
        tot += np.sum(np.log(P[P <= lim]))
    ok &= tot <= 3*(math.sqrt(x) + x**(1/3)*math.log(2*x))
check("Chebyshev bound for prime powers j >= 2 (constant 3)", ok)

# 4. ramified positivity: sum over chars of U/I of psi(a^j) conj psi(gI)
#    = |U/I| 1{a^j = gI}, for cyclic U/I
ok = True
for n in range(1, 13):
    for a in range(n):
        for g in range(n):
            for j in range(1, 6):
                s = sum(np.exp(2j*np.pi*k*(a*j - g)/n) for k in range(n))
                ok &= abs(s - (n if (a*j - g) % n == 0 else 0)) < 1e-9
check("character sums at prime powers are |U/I| 1{a^j = gI} >= 0", ok)

# 5. lift count: for a in G, #{bU in G/U : b^-1 a b = g} * |U| = |G|/|C| 1_C(a)
def compose(p, q): return tuple(p[i] for i in q)          # (p o q)
def inv(p):
    r = [0]*len(p)
    for i, x in enumerate(p): r[x] = i
    return tuple(r)
def gen_group(gens):
    e = tuple(range(len(gens[0]))); G = {e}; frontier = [e]
    while frontier:
        new = []
        for x in frontier:
            for s in gens:
                y = compose(s, x)
                if y not in G: G.add(y); new.append(y)
        frontier = new
    return sorted(G)
groups = {
    "S3": gen_group([(1, 0, 2), (1, 2, 0)]),
    "D4": gen_group([(1, 2, 3, 0), (3, 2, 1, 0)]),
    "S4": gen_group([(1, 0, 2, 3), (1, 2, 3, 0)]),
    "A4": gen_group([(1, 2, 0, 3), (0, 2, 3, 1)]),
    "C6": gen_group([(1, 2, 3, 4, 5, 0)]),
}
ok = True
for name, G in groups.items():
    for g in G:
        U = gen_group([g]); Uset = set(U)
        C = {compose(compose(b, g), inv(b)) for b in G}
        cosets = {frozenset(compose(b, u) for u in U) for b in G}
        for a in G:
            cnt = 0; deg1 = 0
            for cs in cosets:
                b = next(iter(cs))
                conj = compose(compose(inv(b), a), b)
                # degree one in B <=> a fixes the coset bU <=> b^-1 a b in U
                fixed = frozenset(compose(a, y) for y in cs) == cs
                ok &= fixed == (conj in Uset)
                if fixed and conj == g:
                    # independent of the representative b
                    ok &= all(compose(compose(inv(y), a), y) == g for y in cs)
                    cnt += 1
            ok &= cnt*len(U)*len(C) == (len(G) if a in C else 0)
check("lift count |U| #{bU : b^-1 a b = g} = delta_C^-1 1_C(a) (S3, D4, S4, A4, C6)", ok)

# 6. numerical illustration: L = Q(zeta_q), F = Q, C = {a mod q}
#    normalised weighted count minus main term, divided by sqrt(x)(H + n log(1/eta))
ratios = []
for q in [5, 7, 8]:
    nL = len([a for a in range(1, q) if math.gcd(a, q) == 1])
    DL = {5: 125, 7: 16807, 8: 256}[q]
    H = math.log(2*DL)
    for x in [10**4, 10**5, 10**6, 10**7]:
        for eta in [1, .1, .01, .001]:
            lo, hi = x, x*(1 + eta)
            sel = P[(P > lo) & (P < hi)]
            sel = sel[np.gcd(sel, q) == 1]
            v = (sel - x)/(eta*x)
            for a in [r for r in range(1, q) if math.gcd(r, q) == 1][:2]:
                s = np.sum(bump(v[sel % q == a])/Z*np.log(sel[sel % q == a]))
                err = nL*s - eta*x
                ratios.append(abs(err)/(math.sqrt(x)*(H + nL*math.log(1/eta))))
check(f"Q(zeta_q), q in 5,7,8: |error| / sqrt(x)(H_L + n_L log(1/eta)) small (max {max(ratios):.3g})",
      max(ratios) < 2)

# 7. final step: error <= h/2 once h >= c sqrt(x)(...), with c = 2 C_w;
#    h = x needs x >= c^2 H^2 exactly
ok = True
for c in [1, 4, 30]:
    for H in [1, 5, 50]:
        x = c*c*H*H
        ok &= abs(x - c*math.sqrt(x)*H) < 1e-6*x
check("h = x: h >= c sqrt(x) H_L  <=>  x >= c^2 H_L^2", ok)

print("ALL PASS" if fails == 0 else f"{fails} FAILED")
