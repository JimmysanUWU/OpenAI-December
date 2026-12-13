"""Round 9 checks for Vojta section 13 (The height of the canonical bundle).

lem:row-weights: exact grid averages against the simplex limit and the
explicit constant C_a from the exponential-moment proof; the b-vector facts;
the scalar inequality -x - log(1-x) <= 2x^2 on |x| <= 1/2.
Run: python3 -I vojta_canonical_check.py
"""
import math, itertools, random
import numpy as np

FAIL = []
def rep(name, cond):
    print(("PASS " if cond else "FAIL ") + name)
    if not cond: FAIL.append(name)

H = lambda m: sum(1/j for j in range(1, m+1))

# (a) b-vector facts
ok = True
for n in range(1, 6):
    for m in range(1, 40):
        N = n*m + 1
        c = [0.0]*N
        for j in range(1, m+1): c[j-1] = 1/j          # chosen row i = 0
        b = [x - H(m)/N for x in c]
        ok &= abs(sum(b)) < 1e-12 and max(abs(x) for x in b) <= 1 and sum(x*x for x in b) <= math.pi**2/6
rep("b_l = c_l - H_m/N: sum 0, |b_l| <= 1, sum b_l^2 <= pi^2/6 (n<=5, m<40)", ok)

# (b) scalar inequality
xs = np.linspace(-0.5, 0.5, 200001)
f = -xs - np.log1p(-xs)
rep("-x - log(1-x) <= 2x^2 on |x| <= 1/2 (in fact <= x^2)", bool(np.all(f <= 2*xs**2 + 1e-15)) and bool(np.all(f <= xs**2 + 1e-15)))

# (c) explicit C_a: E exp(+-SZ/2) <= exp(2 (1/4) pi^2/6); |x|^a <= (a/(e t))^a e^{t|x|} with t=1/2
G = 2*math.exp(math.pi**2/12)
Ca = lambda a: (2*a/math.e) * G**(1/a)
rng = np.random.default_rng(13)
ok = True
for n, m in [(1, 3), (2, 4), (3, 10)]:
    N = n*m + 1
    b = np.array([1/j for j in range(1, m+1)] + [0.0]*(N-m)) - H(m)/N
    Y = rng.exponential(size=(200000, N))
    S = Y.sum(1); SZ = Y @ b; Z = SZ/S
    # independence of S and U: correlation of S with Z
    ok &= abs(np.corrcoef(S, Z)[0, 1]) < 0.01
    for a in [1, 2, 3, 4]:
        ok &= (np.mean(np.abs(SZ)**a))**(1/a) <= Ca(a)
        ok &= (np.mean(np.abs(Z)**a))**(1/a) <= Ca(a)/N * 1.01
rep("Monte Carlo: ||SZ||_a <= C_a and ||Z||_a <= C_a/N (a=1..4); S, Z uncorrelated", ok)

# (d) exact grid averages over E, uniform in p
def grid(n, m, p, T, R):
    D = T*p**m; cap = R*D
    cost = [j*p**j for j in range(1, m+1)] * n   # flattened row-major (i, j)
    wts = [p**j for j in range(1, m+1)]
    vals = []
    def rec(k, rem, cur):
        if k == n*m:
            vals.append(cur[:]); return
        for e in range(int(rem // cost[k]) + 1):
            cur.append(e); rec(k+1, rem - e*cost[k], cur); cur.pop()
    rec(0, cap, [])
    E = np.array(vals, dtype=float)
    w = [E[:, i*m:(i+1)*m] @ np.array(wts, dtype=float) / D for i in range(n)]
    return w

ok_mean = ok_La = True
lines = []
for n, m in [(1, 2), (2, 1), (2, 2), (1, 3)]:
    N = n*m + 1
    for nu in [1.0]:
        R = nu*N/H(m)
        for p in [3, 5, 7]:
            T = 12 if (n*m >= 4 or (m == 3)) else 40
            if n*m >= 4 and p == 7: T = 6
            w = grid(n, m, p, T, R)
            for i in range(n):
                mean = w[i].mean()
                ok_mean &= abs(mean - nu) < 0.12*nu
                for a in [1, 2, 4]:
                    La = (np.mean(np.abs(w[i] - nu)**a))**(1/a)
                    ok_La &= La <= Ca(a)*R/N
                    lines.append((n, m, p, T, i, a, round(La, 4), round(Ca(a)*R/N, 4)))
rep("grid mean of w_i/D within 12% of R H_m/N for p = 3, 5, 7 (n m <= 4)", ok_mean)
rep("grid L^a distance <= C_a R/N for a = 1, 2, 4 (all cases)", ok_La)
worst = max(l[6]/l[7] for l in lines)
print(f"   worst ratio of grid L^a distance to C_a R/N: {worst:.3f}")

# (e) convergence in T is uniform in p: mean error shrinks with T at fixed (n, m) = (1, 2)
errs = {}
for p in [3, 7, 11]:
    # nu = 0.77 so that the energy cap R D is not a lattice vertex (nu = 1 gives error exactly 0)
    errs[p] = [abs(grid(1, 2, p, T, 0.77*3/H(2))[0].mean() - 0.77)/0.77 for T in (5, 20, 80)]
ok = all(e[2] <= e[0] + 1e-12 and e[2] < 0.02 for e in errs.values()) and any(e[0] > 0 for e in errs.values())
rep("relative mean error (nu = 0.77) shrinks with T and is < 2% at T = 80 for p = 3, 7, 11", ok)
print("   ", {p: [round(x, 4) for x in e] for p, e in errs.items()})

# (f) concentration in m: the simplex L^2 distance of w_i/D to nu, exactly, is nu*sqrt(Var)/... -> 0 like 1/H_m
# Dirichlet(1^N): Var(sum c U) = (N sum c^2 - (sum c)^2)/(N^2 (N+1))
ok = True; prev = None
for m in [1, 2, 4, 8, 16, 32, 64]:
    n = 2; N = n*m + 1
    c = np.array([1/j for j in range(1, m+1)] + [0.0]*(N-m))
    var = (N*np.sum(c*c) - np.sum(c)**2)/(N*N*(N+1))
    R = N/H(m)
    sd = R*math.sqrt(var)
    ok &= sd <= Ca(2)/H(m)
    if prev is not None: ok &= sd < prev
    prev = sd
rep("exact simplex L^2 distance of w_i/D to nu = 1 is <= C_2/H_m and decreases in m (n = 2)", ok)

# (g) arithmetic of the twist and the final step
ok = True
for d, dp, n, m in itertools.product([1, 3, 7], [1, 2, 5], [1, 2, 3], [1, 5, 9]):
    N = n*m + 1; M = d*dp*N/H(m)
    ok &= abs(M*H(m)/N - d*dp) < 1e-9            # limiting mean of w_i/D_0 is dd'
    ok &= abs(n*Ca(1)*M/N - n*Ca(1)*d*dp/H(m)) < 1e-9
# x(1+x)^{n-1} <= 2^{n-1}(x + x^n)
for n in range(1, 8):
    for x in np.linspace(0, 50, 5001):
        ok &= x*(1+x)**(n-1) <= 2**(n-1)*(x + x**n) + 1e-9
# prop:cq: d > 2/eta, d'(hH - d hK) >= -d' hH - O(1)  => hK <= (2/d) hH + O(1) <= eta hH + O(1) when hH >= -c
for eta in [0.1, 0.5, 1.0]:
    d = math.floor(2/eta) + 1
    ok &= 2/d < eta
rep("twist arithmetic: mean dd', the n C_a dd'/H_m bound, x(1+x)^(n-1) <= 2^(n-1)(x+x^n), d > 2/eta", ok)

print("ALL PASS" if not FAIL else f"{len(FAIL)} FAIL: {FAIL}")
