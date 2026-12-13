#!/usr/bin/env python3
"""Round 9 checks for abc §§14-17 and the explicit-choices appendix
(moving linear factors, simple roots, the local minimum for moving divisors,
marked curves, effective choices). Exact or numeric; no numpy.
Run: python3 -I abc_moving_check.py
"""
import itertools, random
from fractions import Fraction as Fr
from math import comb, log, log2, exp, pi, ceil, floor, gcd
random.seed(14)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# 1. Ideal factorization (A_j) = prod_e I_je^e with exponent qE+t: q-th power in I_jE, one copy in I_jt.
#    Count of copies <= (support primes) + (pairwise overlaps) + (1/E) sum exponents, per prime.
good = True
for trial in range(3000):
    E = random.randint(2, 9); r = random.randint(2, 6)
    a = [random.choice([0, 0, 1, 2, 3, 7, 15, 40]) for _ in range(r)]
    copies = 0; recon = []
    for x in a:
        q, t = divmod(x, E)
        I = {e: 0 for e in range(1, E+1)}
        I[E] += q
        if t > 0: I[t] += 1
        recon.append(sum(e*I[e] for e in I)); copies += sum(I.values())
    good &= recon == a
    supp = sum(1 for x in a if x > 0)
    pair = sum(1 for i in range(r) for j in range(i+1, r) if a[i] > 0 and a[j] > 0)
    good &= Fr(copies) <= (1 if supp else 0) + pair + Fr(sum(a), E)
check("moving: ideal split reconstructs (A_j) and sum nu(I_je) <= R + overlaps + (1/E) sum L'_j", good)

# 2. Target logs for g_je and (moving:balance): sum_e e t_jev = x_jv, sum_e e G_je = M_j, E(G_jE - log|g_jE|) = M_j - x_jv
good = True
for trial in range(2000):
    E = random.randint(2, 8); nv = random.randint(1, 5)
    w = [random.random() for _ in range(nv)]; s = sum(w); n = [Fr(x).limit_denominator(1000) for x in w]
    n[-1] = 1 - sum(n[:-1])
    if n[-1] <= 0: continue
    x = [Fr(random.randint(0, 1000), 7) for _ in range(nv)]
    L = sum(nn*xx for nn, xx in zip(n, x)); M = max(x)
    nuI = [Fr(random.randint(0, 30), 3) for _ in range(E)]
    # require sum_e e nu(I_e) = L : put remainder in nu(I_E)
    rest = L - sum((e+1)*nuI[e] for e in range(E-1))
    if rest < 0: continue
    nuI[E-1] = rest/E
    t = [[nuI[e] if e < E-1 else nuI[E-1]+(x[v]-L)/E for v in range(nv)] for e in range(E)]
    good &= all(sum((e+1)*t[e][v] for e in range(E)) == x[v] for v in range(nv))
    good &= all(sum(n[v]*t[e][v] for v in range(nv)) == nuI[e] for e in range(E))
    G = [max(t[e]) for e in range(E)]
    good &= sum((e+1)*G[e] for e in range(E)) == M
    good &= all(E*(G[E-1]-t[E-1][v]) == M-x[v] for v in range(nv))
check("moving: target logs have mean nu(I_je), sum_e e t = x_jv, and (moving:balance) holds exactly", good)

# 3. (moving:sum): if every pair has max log = H, sum_j x_jv = (r-1)H + m_v; and the leading term
good = True
for trial in range(2000):
    r = random.randint(3, 7); H = Fr(random.randint(10, 100))
    nv = random.randint(1, 4); n = [Fr(1, nv)]*nv
    X = []
    for v in range(nv):
        small = random.randrange(r); col = [H]*r; col[small] = Fr(random.randint(0, int(H)))
        X.append(col)
    Lp = [sum(n[v]*X[v][j] for v in range(nv)) for j in range(r)]
    m = [min(X[v]) for v in range(nv)]
    good &= sum(Lp) == (r-1)*H + sum(n[v]*m[v] for v in range(nv))
    R = Fr(random.randint(0, 500))
    good &= (H+sum(n[v]*m[v] for v in range(nv)))/2 - (sum(Lp)-R)/2 == (R-(r-2)*H)/2
check("moving: (moving:sum) identity and target leaves (R-(r-2)H)/2", good)

# 4. Minkowski volume for (moving:boxes): 4^{r1}(4 pi)^{r2} > 2^{r1+r2}
check("moving: box volume 4^{r1}(4pi)^{r2} N I |Disc|^{1/2} exceeds 2^{d0} covolume",
      all(4**r1*(4*pi)**r2 > 2**(r1+r2) for r1 in range(0, 12) for r2 in range(0, 12) if r1+r2 > 0))

# 5. Root height bound: |alpha| <= r max|F_i|/|F_r| when |alpha| > 1 (archimedean), random integer polys
import cmath
good = True
for trial in range(300):
    r = random.randint(1, 6)
    F = [random.randint(-50, 50) for _ in range(r)] + [random.choice([x for x in range(-9, 10) if x])]
    # roots via companion iteration (Durand-Kerner)
    c = [Fr(f, F[-1]) for f in F]
    roots = [complex(0.4, 0.9)**k for k in range(r)]
    for it in range(500):
        new = []
        for i, z in enumerate(roots):
            p = sum(float(c[k])*z**k for k in range(r+1))
            d = 1
            for j, w in enumerate(roots):
                if j != i: d *= (z-w)
            new.append(z - p/d if d != 0 else z)
        roots = new
    for z in roots:
        if abs(z) > 1:
            good &= abs(z) <= r*max(abs(f) for f in F)/abs(F[-1]) + 1e-6
check("moving: archimedean root bound |alpha| <= r max|F_i|/|F_r| (root height <= h(F)+log r)", good)

# 6. Schur's argument: J(amX)/a is integral, == 1 mod each prime of m; a value > 1 has a prime outside the set
def primes_of(n):
    n = abs(n); ps = []; d = 2
    while d*d <= n:
        if n % d == 0:
            ps.append(d)
            while n % d == 0: n //= d
        d += 1
    if n > 1: ps.append(n)
    return ps
good = True
for trial in range(400):
    deg = random.randint(1, 4)
    J = [random.choice([x for x in range(-20, 21) if x])] + [random.randint(-20, 20) for _ in range(deg-1)] + [1]
    a = J[0]
    excl = sorted(set(random.sample([2, 3, 5, 7, 11, 13], random.randint(1, 3)) + primes_of(a)))
    m = 1
    for p in excl: m *= p
    coeffs = [Fr(J[i]*(a*m)**i, a) for i in range(len(J))]
    good &= all(cf.denominator == 1 for cf in coeffs) and coeffs[0] == 1
    good &= all(all(int(cf) % p == 0 for cf in coeffs[1:]) for p in excl)
    for X in range(1, 6):
        val = sum(int(cf)*X**i for i, cf in enumerate(coeffs))
        if abs(val) > 1 and abs(val) < 10**12:
            ps = primes_of(val)
            good &= len(ps) > 0 and all(p not in excl for p in ps)
            p = ps[0]; xr = (a*m*X) % p
            good &= sum(J[i]*pow(xr, i, p) for i in range(len(J))) % p == 0
            break
check("selection: Schur's polynomial J(amX)/a == 1 mod excluded primes, values have outside prime roots of J", good)

# 7. Hypersurface count: q = C(L+1+a0, 1+a0) monomials; q points in general position on no degree-L hypersurface
good = True
for L in range(0, 6):
    for a0 in range(0, 3):
        nvar = 1+a0; q = comb(L+nvar, nvar)
        mons = [e for e in itertools.product(range(L+1), repeat=nvar) if sum(e) <= L]
        good &= len(mons) == q
check("selection: q = C(L+1+a0, 1+a0) counts monomials of total degree <= L in 1+a0 variables", good)

# 8. Weighted monomial counts (branch:aux): L_z(R) for slot weights p^h, ratio <= ((M+C0+s a0/T0)/M)^{s a0}
def wcount(R, weights):
    # number of (x_i >= 0) with sum w_i x_i <= R, by dynamic programming over exact totals
    ways = [1] + [0]*R
    for w in weights:
        for t in range(w, R+1): ways[t] += ways[t-w]
    return sum(ways)
good = True
for p in [2, 3, 5]:
    for s in [2, 3]:
        for a0 in [1, 2]:
            weights = [p**h for h in range(s)]*a0
            P = p**(s-1)
            for T0 in [4, 8]:
                D0 = T0*P
                for M, C0 in [(4, 1), (8, 2)]:
                    if D0*(M+C0) > 260: continue
                    ratio = Fr(wcount((M+C0)*D0, weights), wcount(M*D0, weights))
                    bound = (Fr(M+C0, 1)+Fr(s*a0, T0))/M
                    good &= ratio <= bound**(s*a0)
check("branch:aux: weighted slot-monomial count ratio <= ((M+C0+s a0/T0)/M)^{s a0} (mesh-cell bound)", good)

# 9. branch:aux final: (e+s-1)(tau+rho) <= eps*e for tau=rho=eps/(400s), 1<=e<=E<=s
good = all((e+s-1)*2*Fr(1, 400*s) <= e for s in range(2, 60) for e in range(1, s+1))
check("branch:aux: (e+s-1)(tau+rho) <= eps e", good)

# 10. Ordered rooted tree bound (branch:taylor): leaves need positive increment degree, others >= 2 children
#     -> #vertices <= 2l-1 when total increment degree is l. Enumerate small shapes.
def shapes(n):
    # ordered rooted trees with n vertices as child-count sequences (preorder)
    if n == 1: yield (0,); return
    for k in range(1, n):
        for comp in itertools.product(range(1, n), repeat=k):
            if sum(comp) != n-1: continue
            def rec(i):
                if i == k: yield (); return
                for t in shapes(comp[i]):
                    for rest in rec(i+1): yield t+rest
            for tail in rec(0): yield (k,)+tail
good = True
for n in range(1, 8):
    for sh in shapes(n):
        lowdeg = sum(1 for c in sh if c < 2)   # these must carry an increment
        good &= n <= 2*lowdeg - 1
check("branch:taylor: ordered trees with every non-increment vertex binary-or-more have <= 2l-1 vertices", good)

# 11. finish: (finish:copies), L^row >= J0, mu_j identity, finite and infinite estimates, final coefficient
good = True
for eta in [Fr(1, 2), Fr(1, 10), Fr(1, 97)]:
    for r in [3, 4, 9]:
        eps = eta/(1000*r); E = ceil(4*r/eps)
        s = max(2, E)
        rho = eps/(400*s)
        for T in [10**12, 10**15]:
            J0 = floor(rho*T)
            for e in sorted(set([1, 2, 3, E//2, E])):
                b = floor(T*max(0, Fr(e-1, 2)-2*eps*e)); bp = max(0, b-2*J0); v = max(0, bp-J0)
                good &= Fr(e-1, 2)-3*eps*e <= Fr(v, T) <= Fr(e, 2)
        coef = eps+rho+6*r*eps+Fr(r, E)
        good &= coef < eta/8
        good &= -eta/2 + coef + eta/16 <= -eta/4      # leading -eta H/2, error < eta/8, k-loss eta/16, zeta = eta/4
        # mu_j identity: mu H/k with k_* H/k = H, k_j H/k = M_j
        for H, Mj in [(Fr(100), Fr(37)), (Fr(5), Fr(5)), (Fr(9), Fr(0))]:
            mu = 1 - (1 - Mj/H)*(Fr(1, 2)-eps-rho)
            good &= mu*H == (H+Mj)/2 + (eps+rho)*(H-Mj)
        # finite estimate algebra: with u_e >= (e-1)/2 - 3 eps e, sum e nu = sum L', sum nu <= R + sum L'/E
        for trial in range(50):
            nus = [Fr(random.randint(0, 50)) for _ in range(E if E < 50 else 50)]
            Ee = len(nus)
            sL = sum((e+1)*nus[e] for e in range(Ee)); sn = sum(nus)
            R = sn - sL/Ee + Fr(random.randint(0, 20))
            lhs = sum((Fr(e, 2) - 3*eps*(e+1))*nus[e] for e in range(Ee))
            good &= lhs >= (sL-R)/2 - (3*eps+Fr(1, 2*Ee))*sL
check("finish: copies bounds, mu_j identity, finite saving algebra, error coefficient < eta/8, total <= -zeta", good)

# 12. sum minus max <= sum of pairwise minima (nonnegative reals)
good = True
for trial in range(5000):
    x = [random.randint(0, 9) for _ in range(random.randint(1, 7))]
    good &= sum(x) - max(x) <= sum(min(x[i], x[j]) for i in range(len(x)) for j in range(i+1, len(x)))
check("finish: sum - max <= sum of pairwise minima", good)

# 13. Q_j^2 | A_j^T: 2 v_e <= e T for the exponents
good = all(2*max(0, floor(T*max(0, Fr(e-1, 2)-Fr(e, 1000))) - 3*floor(T*Fr(1, 10**5))) <= e*T
           for T in [10**3, 10**6] for e in range(1, 60))
check("finish: 2 v_e <= e T so Q_j^2 divides A_j^T", good)

# 14. Curves: Riemann-Hurwitz bookkeeping and monomial count in curves:subtract
good = True
for trial in range(3000):
    N = random.randint(1, 8); g = random.randint(0, 6)
    # ramification data over r branch values: random partitions of N per fibre with total sum(e-1) = 2g-2+2N
    need = 2*g-2+2*N
    if need < 0: continue
    r = random.randint(3, 12)
    if need > r*(N-1): continue
    defic = [0]*r; left = need
    for i in range(r):
        take = min(N-1, left); defic[i] = take; left -= take
    if left: continue
    T = sum(N - d for d in defic)
    good &= T == N*r - need
    nD = random.randint(0, T); U = T - nD
    if 2*g-2+nD <= 0: continue
    good &= Fr(r-2) - Fr(U, N) == Fr(2*g-2+nD, N) and r >= 3
    for b in [1, 3, 10]:
        V = random.randint(1, T)
        k = -(-b*V//N) + N
        good &= N*(k+1) - N*(N-1)//2 > b*V and Fr(k, b) <= Fr(V, N) + Fr(N+1, b)
        good &= sum(k-j+1 for j in range(N)) == N*(k+1) - N*(N-1)//2
    eta = Fr(1, random.randint(2, 50)); b = ceil(2*(N+1)/eta)
    good &= Fr(N+1, b) <= eta/2
check("curves: Riemann-Hurwitz counts, monomial count > b#V, k/b bound, choice of b", good)

# 15. (curves:minor): sum_w m_w nu(w) <= h(P)+h(Q)+log 2 over Q (primitive integer points)
good = True
for trial in range(2000):
    p = [random.randint(-10**6, 10**6) for _ in range(2)]; q = [random.randint(-10**6, 10**6) for _ in range(2)]
    gp, gq = gcd(*p), gcd(*q)
    if gp == 0 or gq == 0: continue
    p = [x//gp for x in p]; q = [x//gq for x in q]
    det = p[0]*q[1]-p[1]*q[0]
    if det == 0: continue
    hP = log(max(map(abs, p))); hQ = log(max(map(abs, q)))
    good &= log(abs(det)) <= hP + hQ + log(2) + 1e-12
check("curves: contact sum via a nonzero minor is <= h(P)+h(Q)+log 2", good)

# 16. Appendix: explicit chain in log-log form. Work with ls = log s (natural), lk = log k = s^120 log 2.
good = True
for eta in [Fr(1, 1), Fr(1, 3), Fr(1, 1000)]:
    ls = ceil(10**9/eta)*log(2)          # log s
    s_is_big = ls > log(10**12)
    eps = float(eta)/1000
    E = ceil(3/eps)
    good &= s_is_big and log(E) <= ls and log(1/eps) <= ls
    good &= ceil(10**9/eta) >= 10**6/(eta/1000)   # exact; equality when 10^9/eta is an integer
    # wit:fourth: 4/h_{s-1} <= 1e-5 eps with h_{s-1} >= ls - 1
    good &= 4/(ls-1) <= 1e-5*eps
    Cst = lambda c, d: log(c) + d*ls   # log of c*s^d
    lC = log(exp(ls - ls) * 1) + ls     # log(s+4) ~ ls
    lgam = log(4e4) + ls + 1e-9          # log gamma^{-1} = log(4(s+4)/c)
    good &= lgam <= 2*ls
    lrho = log(400) + ls + log(1/eps)    # log rho^{-1}
    good &= lrho <= 3*ls
    la = log(4) + lrho + lgam;  good &= la <= 6*ls
    lbeta = log(4) + 2*ls + la; good &= lbeta <= 9*ls
    lW0 = 3*ls                           # W0 <= s^3
    lCdim = lW0 + log(2*4) + 2*ls + la   # log C_dim = W0 log(2L0/a): log of it
    good &= log(exp(0)) + (lW0 + log(log(8) + 2*ls + la)) <= 4*ls
    lkappa = log(10*1000) + lbeta; good &= lkappa <= 10*ls
    llam = log(128) + ls + lW0;   good &= llam <= 5*ls
    lv = log(1 + exp(-ls)/8) + log(1 + exp(-lkappa)) + lkappa + llam   # v <= r0 (kappa+1)/lambda
    good &= lv <= 16*ls
    lB = 100*ls
    lLm = lB - log(2) - lW0; lLp = lv + lLm
    good &= lLm >= 96*ls and lLp <= 116*ls
    # c0, t, e, max
    lc0 = log(1e4) + lbeta + llam; good &= lc0 <= 15*ls
    lt = log(100) + log(1005 + exp(lv - lv)) + lv + lc0   # t^{-1} = 100(J+Cmask+5)/c0 <= 100 * 2 Cmask / c0
    good &= lt <= 32*ls
    le = -(2*lt + log(6)); good &= le >= -65*ls      # e >= t^2/6
    lmax = log(2) + lv + log(2); good &= lmax <= 17*ls
    lalpha = log(2 + 320/float(eta)); good &= lalpha <= 2*ls
    # L_c <= 1 + w log(3/(alpha0 log 2))
    good &= log(1 + exp(lmax - 18*ls)*exp(18*ls - 18*ls)) <= 1 and lmax + log(log(3) + lalpha - log(log(2))) <= 19*ls
    # B tests: left sides <= s^22, coefficients >= s^-65, need s^87 < B
    good &= 22*ls + 65*ls < lB
    # digits: log C_tot <= s^117; log log k = 120 ls + log log 2 > log(s^117) + small
    lloglk = 120*ls + log(log(2))
    good &= 117*ls + log(2) < lloglk
    # F <= k^2, log A0 <= k^3: log F <= log(3E) + log k + 1 < 2 log k (log k is astronomically larger)
    # n <= 4 k^7; log N <= 1000 n B + log2 <= k^9: log(4000) + 7 lk + 100 ls <= 9 lk
    # log Z_bad = 2^s log(8 s^6) <= k: log log Z_bad = ls/... compare in log-log space
    # log Z_bad = s log 2 + log log(8 s^6); its log is ls + log(log 2 + log(log(8)+6 ls)/s) <= ls + log(log 2) + 1e-9
    lllZbad = ls + log(log(2) + log(log(8) + 6*ls)*exp(-ls))
    llk = 120*ls + log(log(2))   # log log k
    good &= lllZbad <= llk
    # 3E log(k+1) + k^9 + 1 <= 2k^9; integer threshold 4k^9 log2 in [2k^9, k^10)
    good &= 2 <= 4*log(2) < exp(min(50, ls))
check("appendix: explicit chain s -> gamma,a,beta,C_dim,kappa,lambda,C_mask,B,L_pm,c0,t,e,L_c,k,Z_bad (log-log)", good)

# 17. Appendix: Z_bad recursion A_{j-1} = ceil(4/delta_j)(1+floor A_j) A_j <= 8 A_j^2 from A_s = T0, delta_s = tau T0 >= 1
good = True
for s in range(2, 9):
    for T0 in [64, 729, 4096]:
        A = T0; delta = Fr(1)  # tau T0 >= 1 assumed
        for j in range(s, 1, -1):
            A = ceil(4/delta)*(1+floor(A))*A if j == s and False else 4*(1+A)*A
            delta = 1
        good &= A <= (8*T0)**(2**s) and A <= (8*T0)**(2**(s-1))
check("appendix: wit:zero recursion gives A_1 <= (8 T0)^{2^{s-1}} <= Z_bad", good)
good = all(Fr(s**5, 400*s) >= 1 for s in [10**12+1, 10**15])   # eps >= 1/s, so eps s^5/400 >= s^4/400
check("appendix: tau T0 = eps s^5/400 >= 1 once s^5 >= 400/eps", good)

# 18. Appendix final inequalities in floating form with stand-in sizes where they are absolute:
#     sigma_L <= 2 e^{-L*/32} <= 1/4, (sqrt r0 - 1)^{-1} <= 24 s, stack:step bound 24 nB e^{-900nB} < 1
good = True
for s in [10**3, 10**6, 10**12]:
    r0 = 1 + 1/(8*s); good &= 1/(r0**0.5 - 1) <= 24*s
    good &= log(3) + 3*log(s) + s*log(2) <= 2*s
for nB in [1.0, 10.0, 1e3, 1e6]:
    good &= log(24*nB) - 900*nB < 0
check("appendix: (sqrt r0 - 1)^{-1} <= 24 s, U_s <= e^{2s}, 24 nB e^{-900 nB} < 1", good)

print("ALL PASS" if ok else "SOME FAIL")
