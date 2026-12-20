"""Round 111: BSD Prop 5.20 (height and projection after insertion) and the scalar reduction behind (4.4).

Checks:
  - the pencil sequence 0 -> V_- -> O + O -> V_+ -> 0 with maps (-c, a) and (a, c) for commuting a, c with a
    Bezout relation r a + s c = 1: for a subspace V the plus cut aV + cV and the minus cut {v : cv, av in V}
    have lengths adding to 2 l(V), and half their difference is the leakage l(V + a^-1 cV) - l(V)
    (over F_p, a = f(T), c = g(T) with gcd(f, g) = 1; control with a common factor);
  - the expected height increment (b/2s)[(l + e) - (l - e)] = (b/s) e and (b/s) 2 eta_h hC[e_i] <= hC[e_i]
    since s >= R, b = R/(2 eta_h);
  - the midpoint error: sqrt(2D) = O(W^0.979) Lipschitz, a point within O(W^-0.98) changes D by O(W^-0.001);
  - the law identity 2 int_K^inf E[(T - t)_+ + (-T - t)_+] dt = E(|T| - K)_+^2, its K = 0 case (1/2)E T^2,
    and T^2 <= 4(|T| - K)_+^2 on |T| > 2K;
  - the scalar reduction: min over SPD C' of the distance from C with log C[l] lowered by y is y^2/2
    (attained by S = -y l l^T in coordinates where C = I), and min x^2 + y^2/2 over x + y = z is z^2/3,
    via x^2 + y^2/2 = z^2/3 + (3/2)(x - z/3)^2, giving the penalty z^2/(6 tau) of h_tau.
"""
import math, random
import numpy as np
random.seed(111); rng = np.random.default_rng(111)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

p = 11
def rank(M):
    M = [list(map(int, r)) for r in M]; r = 0
    if not M: return 0
    for c in range(len(M[0])):
        pr = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]; iv = pow(M[r][c], p - 2, p); M[r] = [v*iv % p for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]; M[i] = [(a - f*b) % p for a, b in zip(M[i], M[r])]
        r += 1
    return r
def nullspace(M, ncols):
    M = [list(map(int, r)) for r in M]; r = 0; piv = []
    for c in range(ncols):
        pr = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if pr is None: continue
        M[r], M[pr] = M[pr], M[r]; iv = pow(M[r][c], p - 2, p); M[r] = [v*iv % p for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]; M[i] = [(a - f*b) % p for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    out = []
    for fc in [c for c in range(ncols) if c not in piv]:
        v = [0]*ncols; v[fc] = 1
        for i, c in enumerate(piv): v[c] = (-M[i][fc]) % p
        out.append(v)
    return np.array(out, dtype=np.int64).T if out else np.zeros((ncols, 0), dtype=np.int64)
def polymat(coefs, T):
    n = T.shape[0]; R = np.zeros((n, n), dtype=np.int64); P = np.eye(n, dtype=np.int64)
    for c in coefs:
        R = (R + c*P) % p; P = (P @ T) % p
    return R
def pgcd_is_one(f, g):
    def trim(a):
        while a and a[-1] % p == 0: a = a[:-1]
        return a
    f, g = trim([x % p for x in f]), trim([x % p for x in g])
    while g:
        while len(f) >= len(g) and f:
            c = f[-1]*pow(g[-1], p - 2, p) % p; sh = len(f) - len(g)
            f = trim([(a - c*(g[i - sh] if 0 <= i - sh < len(g) else 0)) % p for i, a in enumerate(f)])
        f, g = g, f
    return len(f) == 1
good = True; ctrl_break = False; tested = 0
for _ in range(400):
    n = random.randint(3, 7)
    T = rng.integers(0, p, size=(n, n))
    f = [random.randrange(p) for _ in range(random.randint(1, 3))] + [1]
    g = [random.randrange(p) for _ in range(random.randint(1, 3))] + [1]
    a, c = polymat(f, T), polymat(g, T)
    Vb = rng.integers(0, p, size=(n, random.randint(1, n - 1)))
    lV = rank(Vb.T)
    plus = rank(np.hstack([(a @ Vb) % p, (c @ Vb) % p]).T)
    # minus cut: v with c v in V and a v in V: solve [c; a] v = [V y1; V y2]
    Z = np.zeros_like(Vb)
    big = np.vstack([np.hstack([c, -Vb, Z]), np.hstack([a, Z, -Vb])]) % p
    ns = nullspace(big, n + 2*Vb.shape[1])
    minus = rank((ns[:n, :] % p).T) if ns.shape[1] else 0
    coprime = pgcd_is_one(f, g)
    a_inv = rank(a.T) == n
    if coprime and a_inv:
        tested += 1
        good &= plus + minus == 2*lV
        # leakage l(V + a^-1 c V) - l(V) equals (plus - minus)/2
        # compute a^-1 c V by solving a X = c V
        ainv = None
        A = np.hstack([a % p, np.eye(n, dtype=np.int64)])
        M = [list(map(int, r)) for r in A]; r = 0
        for col in range(n):
            pr = next(i for i in range(r, n) if M[i][col] % p)
            M[r], M[pr] = M[pr], M[r]; iv = pow(M[r][col], p - 2, p); M[r] = [v*iv % p for v in M[r]]
            for i in range(n):
                if i != r and M[i][col] % p:
                    fct = M[i][col]; M[i] = [(x - fct*y) % p for x, y in zip(M[i], M[r])]
            r += 1
        ainv = np.array([row[n:] for row in M], dtype=np.int64)
        leak = rank(np.hstack([Vb, (ainv @ c @ Vb) % p]).T) - lV
        good &= 2*leak == plus - minus
    elif not coprime:
        if plus + minus != 2*lV: ctrl_break = True
check(good and tested > 50, f"pencil sequence with Bezout (gcd(f, g) = 1, a invertible): l(plus) + l(minus) = 2 l(V) and (plus - minus)/2 = l(V + a^-1 cV) - l(V) ({tested} cases over F_11)")
check(ctrl_break, "control: when f and g share a factor (no Bezout relation) the lengths need not add to 2 l(V)")

# height bookkeeping
good = True
for _ in range(1000):
    l, e, s = random.uniform(1, 10), random.uniform(0, 1), random.uniform(1, 100)
    R = random.uniform(.1, s); eta = random.uniform(1e-6, 1); b = R/(2*eta); hC = random.uniform(0, 5)
    good &= abs((b/(2*s))*((l + e) - (l - e)) - (b/s)*e) < 1e-9
    good &= (b/s)*2*eta*hC <= hC + 1e-12
check(good, "expected height increment (b/2s)[(l + e) - (l - e)] = (b/s) e, and (b/s) 2 eta_h hC[e_i] <= hC[e_i] since s >= R, b = R/(2 eta_h)")
good = True
for W in (1e3, 1e6, 1e12):
    D = W**1.958; root = math.sqrt(2*D); dl = W**-0.98
    dD = root*dl + dl*dl/2
    good &= dD <= 3*W**-0.001 and abs(math.log(root)/math.log(W) - (0.979 + math.log(math.sqrt(2))/math.log(W))) < 1e-9
check(good, "midpoint: D = O(W^1.958), sqrt(2D) = O(W^0.979) 1-Lipschitz, a point within O(W^-0.98) changes D by O(W^-0.001)")

# law identities
good = True
for _ in range(30):
    T = rng.normal(size=200000)*random.uniform(.2, 2) + random.uniform(-.5, .5)
    K = random.uniform(0, 2)
    ts = np.linspace(K, K + 12, 1201)
    integrand = [np.maximum(T - t, 0).mean() + np.maximum(-T - t, 0).mean() for t in ts]
    lhs = 2*np.trapezoid(integrand, ts)
    rhs = (np.maximum(np.abs(T) - K, 0)**2).mean()
    good &= abs(lhs - rhs) < 2e-3*(1 + rhs)
    mask = np.abs(T) > 2*K
    good &= np.all(T[mask]**2 <= 4*np.maximum(np.abs(T[mask]) - K, 0)**2 + 1e-12)
check(good, "2 int_K^inf E[(T - t)_+ + (-T - t)_+] dt = E(|T| - K)_+^2 (K = 0 gives (1/2)E T^2 summed), and T^2 <= 4(|T| - K)_+^2 on |T| > 2K")

# scalar reduction
def logm_spd(M):
    w, V = np.linalg.eigh(M); return V @ np.diag(np.log(w)) @ V.T
def expm_sym(S):
    w, V = np.linalg.eigh(S); return V @ np.diag(np.exp(w)) @ V.T
good_lb = good_att = True
for _ in range(3000):
    n = random.randint(2, 5)
    S = rng.normal(size=(n, n)); S = (S + S.T)/2*random.uniform(.05, 2)
    l = rng.normal(size=n); l /= np.linalg.norm(l)
    y = -math.log(l @ expm_sym(S) @ l)              # drop in log C[l], C = I
    good_lb &= 0.5*(S**2).sum() >= 0.5*y*y - 1e-9
    yy = random.uniform(0, 3); S0 = -yy*np.outer(l, l)
    good_att &= abs(-math.log(l @ expm_sym(S0) @ l) - yy) < 1e-9 and abs(0.5*(S0**2).sum() - 0.5*yy*yy) < 1e-9
check(good_lb and good_att, "lowering log C[l] by y costs squared distance >= y^2/2 (Jensen: l'e^S l >= e^{l'Sl}, |l'Sl| <= |S|_F), attained by S = -y l l' (3000 random cases)")
good = True
for _ in range(10000):
    x, z = random.uniform(-5, 5), random.uniform(-5, 5); y = z - x
    good &= abs(x*x + y*y/2 - (z*z/3 + 1.5*(x - z/3)**2)) < 1e-9
xs = np.linspace(-5, 5, 100001)
z = 1.7
check(good and abs(min(xs**2 + (z - xs)**2/2) - z*z/3) < 1e-8, "x^2 + y^2/2 = z^2/3 + (3/2)(x - z/3)^2 for x + y = z, so the minimum is z^2/3 at x = z/3, y = 2z/3: penalty z^2/(6 tau)")
print("ALL PASS" if ok_all else "SOME FAIL")
