"""Round 92: AC section B2 (L2143-2347), prop:cloud-lattice and the generator comparisons.

Model: all cloud legs at the origin.  A generator is then a matrix G on its
register, f(U) = lambda * sum log sigma_i(U G) = (lambda/2) logdet(U Q U^T) with
Q = blockdiag(G_i G_i^T), and V_tot = f(R,S) - f(R) is (lambda/2) logdet of the
Gaussian covariance of the output given the equations.  The valuation formula,
monotonicity along a coefficient-free inclusion and the meet increment bound
are exact here.  Idempotence of the join (E v E ~ E) is not: in this model the
literal inclusion E v E -> E costs (lambda/2) log 2 per dimension, the
lambda log sqrt(m) of the negligible-increase bound with m = 2.  So join and
meet contraction hold here only up to (lambda/2) log 2 per dimension, which
vanishes because lambda = B^{-1/2} -> 0 (tests 3b, 5b; the first run of this
script tested them as exact and they failed, as they should).  numpy only.
"""
import numpy as np
rng = np.random.default_rng(92)
fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1
ld = lambda M: np.linalg.slogdet(M)[1]
def rpsd(n, spread=3.0):
    U, _ = np.linalg.qr(rng.normal(size=(n, n)))
    return U @ np.diag(np.exp(rng.uniform(-spread, spread, n))) @ U.T
def gen(n):  # generator matrix with full row rank
    return rng.normal(size=(n, n + 2)) * np.exp(rng.uniform(-2, 2, (n, 1)))
def Vtot(Gs, R, S):
    Q = np.zeros((sum(g.shape[0] for g in Gs),) * 2); o = 0
    for g in Gs:
        k = g.shape[0]; Q[o:o+k, o:o+k] = g @ g.T; o += k
    f = lambda U: 0.5 * ld(U @ Q @ U.T) if U.shape[0] else 0.0
    return f(np.vstack([R, S]) if R.shape[0] else S) - f(R)

n = 4; ok = True; ok2 = True
for _ in range(200):
    Ga, Gc = gen(n), gen(n); I = np.eye(n); Z = np.zeros((0, 2*n))
    VA = Vtot([Ga], np.zeros((0, n)), I); VC = Vtot([Gc], np.zeros((0, n)), I)
    Vjoin = Vtot([Ga, Gc], Z, np.hstack([I, I]))
    Vdiff = Vtot([Ga, Gc], Z, np.hstack([I, -I]))
    Vmeet = Vtot([Ga, Gc], np.hstack([I, -I]), np.hstack([I, 0*I]))
    ok &= abs(VA + VC - Vjoin - Vmeet) < 1e-8 and abs(Vjoin - Vdiff) < 1e-9
    Sa, Sc = Ga @ Ga.T, Gc @ Gc.T
    ok2 &= abs(Vjoin - 0.5*ld(Sa+Sc)) < 1e-8 and abs(Vmeet - 0.5*ld(np.linalg.inv(np.linalg.inv(Sa)+np.linalg.inv(Sc)))) < 1e-8
check("1a valuation V(A)+V(C) = V(join)+V(meet), from the PP definition (200 cases); sum and difference agree", ok)
check("1b join = covariance sum, meet = precision sum (closed forms)", ok2)

def D(Sa, Sc): return 0.5 * (ld(Sa + Sc) - ld(Sc))
def meet(Sa, Se): return np.linalg.inv(np.linalg.inv(Sa) + np.linalg.inv(Se))
ok = {k: True for k in "mono subq meetc tri join joinx meetx".split()}
for _ in range(500):
    m = 5; Sa, Sc, Se = rpsd(m), rpsd(m), rpsd(m)
    ok["mono"] &= D(Sa, Sc) >= -1e-10
    # exact step: V(AvCvE) - V(CvE) <= gap(A,C)
    ok["join"] &= D(Sa, Sc + Se) <= D(Sa, Sc) + 1e-9
    # full contraction: excess only from E v E, at most (1/2) log 2 per dimension (times lambda)
    ok["joinx"] &= D(Sa + Se, Sc + Se) - D(Sa, Sc) <= 0.5*m*np.log(2) + 1e-9
    M = rng.normal(size=(3, m))
    ok["subq"] &= D(M @ Sa @ M.T, M @ Sc @ M.T) <= D(Sa, Sc) + 1e-9
    # exact step: meet increment along C -> AvC is at most gap(A,C)
    ok["meetc"] &= 0.5*(ld(meet(Sa + Sc, Se)) - ld(meet(Sc, Se))) <= D(Sa, Sc) + 1e-9
    ok["meetx"] &= D(meet(Sa, Se), meet(Sc, Se)) - D(Sa, Sc) <= 0.5*m*np.log(2) + 1e-9
    ok["tri"] &= D(Sa, Se) <= D(Sa, Sc) + D(Sc, Se) + 1e-9
check("2 gap nonnegative (monotonicity of the join, 500 cases)", ok["mono"])
check("3a exact step: V(AvCvE) - V(CvE) <= gap(A,C)", ok["join"])
check("3b join contraction up to the idempotence cost (lambda/2) log 2 per dimension", ok["joinx"])
check("4 gap contracts under a linear map / subquotient", ok["subq"])
check("5a exact step: meet increment along C -> AvC is at most gap(A,C)", ok["meetc"])
check("5b meet contraction up to the idempotence cost (lambda/2) log 2 per dimension", ok["meetx"])
check("6 directed triangle inequality", ok["tri"])
# controls: the exact step is strict in general, and E v E is not E at fixed lambda
rev = any(D(Sa, Sc) > D(Sa, Sc + Se) + 1e-3 for Sa, Sc, Se in
          ((rpsd(5), rpsd(5), rpsd(5)) for _ in range(50)))
Se = rpsd(5); idem = D(Se, Se) / 5
check("3c controls: reverse of the exact step fails; gap(E,E) per dimension = (1/2) log 2 = %.4f" % idem,
      rev and abs(idem - 0.5*np.log(2)) < 1e-9)
# tropical regime: excess of join contraction per dimension -> 0 with lambda
ex = []
for lam in [0.5, 0.2, 0.1, 0.05]:
    Ts = [np.linalg.qr(rng.normal(size=(5, 5)))[0] for _ in range(3)]
    Ss = [T @ np.diag(np.exp(2*rng.uniform(-0.3, 0.3, 5)/lam)) @ T.T for T in Ts]
    ex.append(lam*max(0, D(Ss[0]+Ss[2], Ss[1]+Ss[2]) - D(Ss[0], Ss[1]))/5)
check("3d tropical: join contraction excess per dimension <= (lambda/2) log 2 -> 0: %s" % np.round(ex, 5),
      all(e <= l/2*np.log(2) + 1e-12 for e, l in zip(ex, [0.5, 0.2, 0.1, 0.05])) and np.isfinite(ex).all())

# 7. modular law in the tropical regime: A <= E, gap per dimension -> 0, volumes of
# A v (C ^ E) and (A v C) ^ E agree per dimension in the limit lambda -> 0
m = 6; res = []
U = [np.linalg.qr(rng.normal(size=(m, m)))[0] for _ in range(3)]
s = [rng.uniform(-0.3, 0.3, m) for _ in range(3)]
for lam in [0.5, 0.2, 0.1, 0.05]:
    T = lambda k, shift=0.0: U[k] @ np.diag(np.exp(2*(s[k]+shift)/lam)) @ U[k].T
    Se = T(2); Sa = U[2] @ np.diag(np.exp(2*(s[2]-0.3)/lam)) @ U[2].T  # A = E[-1/2] <= E
    Sc = T(1)
    gapAE = lam * D(Sa, Se) / m
    lhs = 0.5*ld(Sa + meet(Sc, Se)); rhs = 0.5*ld(meet(Sa + Sc, Se))
    res.append((gapAE, lam * abs(lhs - rhs) / m))
check("7 modular law: gap(A,E) and |V(Av(C^E)) - V((AvC)^E)|/dim -> 0 with lambda: %s"
      % [tuple(np.round(r, 5)) for r in res], np.isfinite(res).all() and res[-1][0] < 1e-3 and res[-1][1] < 1e-3 and res[0][1] > res[-1][1])

# 8. shift A[s] adds s per dimension; 9. L(O) inside O[s]
ok = True
for _ in range(50):
    lam = rng.uniform(0.01, 1); s_ = rng.normal(); Sa = rpsd(4)
    ok &= abs(lam*0.5*ld(np.exp(2*s_/lam)*Sa) - lam*0.5*ld(Sa) - 4*s_) < 1e-8
check("8 A[s] adds s to v", ok)
ok = True
for _ in range(200):
    lam = rng.uniform(0.01, 0.5); n_, k_ = 4, rng.integers(1, 7)
    L = rng.normal(size=(n_, k_)); s_ = lam * np.log(np.linalg.norm(L, 2))
    Lp = np.exp(-s_/lam) * L
    ok &= np.linalg.norm(np.vstack([np.eye(n_), Lp.T]), 2) <= np.sqrt(2) + 1e-9
    # Gaussian side: gap per dimension of L(O) over O[s] is at most (lam/2) log 2
    ok &= lam * D(L @ L.T, np.exp(2*s_/lam)*np.eye(n_)) / n_ <= lam/2*np.log(2) + 1e-12
check("9 L(O) in O[s]: cloud map norm <= sqrt 2, gap per dimension <= (lambda/2) log 2", ok)

# 10. shear at the hub = sum of cloud relabelings (two cloud points)
d, k1, k2, nv = 2, 3, 2, 3
T = rng.normal(size=(d, k1, k2))
G = np.zeros((nv*d, nv*k1, nv*k2))
for i in range(nv): G[i*d:(i+1)*d, i*k1:(i+1)*k1, i*k2:(i+1)*k2] = T
a, i_, j_ = 1.7, 0, 2
Sh = np.eye(nv*d); Sh[j_*d:(j_+1)*d, i_*d:(i_+1)*d] = a*np.eye(d)
hub = np.einsum('xy,ybc->xbc', Sh, G)
def relabel(k, frm, to):
    P = np.zeros((nv*k, nv*k)); P[to*k:(to+1)*k, frm*k:(frm+1)*k] = np.eye(k); return P
P1, P2 = relabel(k1, j_, i_), relabel(k2, j_, i_)
cloud = G + a*np.einsum('xbc,Bb,Cc->xBC', G, P1, P2)
one = G + a*np.einsum('xbc,Bb->xBc', G, P1)
check("10 hub shear a*id (i -> j) equals identity + a * relabel(j -> i) at every cloud point", np.allclose(hub, cloud))
check("10c control: relabeling at only one cloud point does not give the shear", not np.allclose(hub, one))

# 11. entropy correction of unused systems: n w H(p) / D -> 0
r = []
for B in [1e2, 1e4, 1e8, 1e12]:
    Dm = 50*B; nb = B**2; w = 1/(2*np.sqrt(B))
    r.append(Dm * w * np.log(nb) / Dm)
check("11 entropy correction per dimension <= w log(#blocks) -> 0: %s" % np.round(r, 4), r[-1] < 1e-4 and r == sorted(r, reverse=True))
print("ALL PASS" if fails == 0 else "FAILS: %d" % fails)
