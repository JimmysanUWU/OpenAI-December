"""Round 147: BSD §§11.4-11.7 (induced cuts on slots, the stable-subobject degree (11.10), restriction sequences for
a code interval (11.13)-(11.17), preservation of degree in the limit), the explicit arithmetic.

Model for slope laws: finite measures sigma on R (atoms), d = int lambda, |X| = mass,
H(X, u) = int (lambda + u)_+, N(X, u) = H - d - u|X| = int (-lambda - u)_+.
Checks:
 1. (11.11): R+ t/(delta D) with D = R-(1-delta)hP, t = (delta + 1/p)hP and R+/R- <= e^delta is at most
    e^delta (1 + 1/(delta p))/(1 - delta), which is 1 + O(delta) once p >= delta^-2; and the lower depth
    (t - delta h P) p R- equals hPR- >= D.
 2. Vector spaces: (Y (x) F) n (C (x) N) = Y (x) N for Y <= C, N <= F (random real subspaces), used in §11.5.
 3. The N/H identities: N(X,u) = int (-lambda-u)_+; the two-prime codimension
    |G_W| - |G_{W-s}| - |G_{W-t}| + |G_b| vanishes exactly when |G_V(X)| = rho(V|X| + d(X)) and W = b + s + t;
    the cokernel bound rho(w|A| - H(A,W) + H(A,b)) = rho(N(A,b) - N(A,W)) <= rho N(A,b); and (11.18):
    rho(m|A| - H(A,W) + H(A,W-m)) = rho(N(A,W-m) - N(A,W)).
 4. (11.13) at the quotient: (-lambda - b - w)_+ <= |lambda + b| for w >= 0 (control: fails for some w < 0), and
    N is additive for split laws, N(A) = N(B) + N(A/B).
 5. Quantile telescoping of §11.7: if 0 <= Q_{j+1} - Q_j <= D then (-Q_0)_+ <= D #{j : Q_j < 0}.
 6. The width shift: with d(S(W)) = d(S(w)) + b M(S), (11.8) at width W gives (11.15),
    d = |A/B| d(S(w)) + (d(A/B) + b|A/B|) M(S), and the same algebra gives the transfer bound
    |A/B| d(L) + (d(A/B) + b|A/B|) M(L); both tend to d(.) when |A/B| -> 1 and int |lambda + b| d sigma_{A/B} -> 0.
"""
import numpy as np
rng = np.random.default_rng(147)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1

# 1
ok = True; worst = 0
for t in range(5000):
    delta = rng.uniform(1e-3, 0.49); p = rng.uniform(2, 1e7); h = rng.uniform(0.01, 5); P = np.log(p)
    Rm = rng.uniform(0.1, 100); Rp = Rm*np.exp(rng.uniform(0, delta))
    D = Rm*(1 - delta)*h*P; tt = (delta + 1/p)*h*P
    coef = Rp*tt/(delta*D); bound = np.exp(delta)*(1 + 1/(delta*p))/(1 - delta)
    ok &= coef <= bound*(1 + 1e-12)
    ok &= np.isclose((tt - delta*h*P)*p*Rm, h*P*Rm) and h*P*Rm >= D
    if p >= delta**-2: worst = max(worst, (bound - 1)/delta)
report("(11.11): coefficient <= e^d(1+1/(dp))/(1-d), = 1 + O(d) for p >= d^-2 (max (c-1)/d = %.2f); depth hPR- >= D"
       % worst, ok and worst < 6)

# 2
def colspace_dim(M): return np.linalg.matrix_rank(M, tol=1e-9)
ok = True
for t in range(300):
    c, f = rng.integers(2, 5), rng.integers(2, 5)
    y, nn = rng.integers(1, c + 1), rng.integers(1, f + 1)
    Y = rng.standard_normal((c, y)); N = rng.standard_normal((f, nn)); Fm = np.eye(f); Cm = np.eye(c)
    U1 = np.kron(Y, Fm); U2 = np.kron(Cm, N)
    inter = U1.shape[1] + U2.shape[1] - colspace_dim(np.hstack([U1, U2]))
    ok &= inter == colspace_dim(np.kron(Y, N))
    # and Y (x) N lies in both
    YN = np.kron(Y, N)
    ok &= colspace_dim(np.hstack([U1, YN])) == colspace_dim(U1) and colspace_dim(np.hstack([U2, YN])) == colspace_dim(U2)
report("(Y (x) F) n (C (x) N) = Y (x) N (300 random real cases)", ok)

# 3
def law(k):
    return rng.normal(0, 3, k), rng.uniform(0.1, 1, k)
H = lambda L, u: np.sum(L[1]*np.maximum(L[0] + u, 0))
dg = lambda L: np.sum(L[1]*L[0]); rk = lambda L: np.sum(L[1])
Nf = lambda L, u: H(L, u) - dg(L) - u*rk(L)
ok = True
for t in range(2000):
    A = law(rng.integers(1, 8)); u = rng.normal(0, 5)
    ok &= np.isclose(Nf(A, u), np.sum(A[1]*np.maximum(-A[0] - u, 0)))
    rho = rng.uniform(0.5, 3); b = rng.uniform(0, 20); w = rng.uniform(0, 10); s = rng.uniform(0, w); tt = w - s
    W = b + w
    G = lambda V: rho*(V*rk(A) + dg(A))
    ok &= abs(G(W) - G(W - s) - G(W - tt) + G(b)) < 1e-9
    ok &= np.isclose(rho*(w*rk(A) - H(A, W) + H(A, b)), rho*(Nf(A, b) - Nf(A, W))) and Nf(A, W) >= -1e-12
    m = rng.uniform(0, W)
    ok &= np.isclose(rho*(m*rk(A) - H(A, W) + H(A, W - m)), rho*(Nf(A, W - m) - Nf(A, W)))
report("N = int(-lambda-u)_+; two-prime codimension 0; cokernel bound rho(N(A,b) - N(A,W)); (11.18) identity", ok)

# 4
ok = True; ctrl = 0
for t in range(5000):
    lam, b = rng.normal(0, 10), rng.uniform(0, 20); w = rng.uniform(0, 10)
    ok &= max(-lam - b - w, 0) <= abs(lam + b) + 1e-12
    if max(-lam - b + w, 0) > abs(lam + b) + 1e-12: ctrl += 1
    Bl, Ql = law(rng.integers(1, 5)), law(rng.integers(1, 5)); u = rng.normal(0, 5)
    Al = (np.concatenate([Bl[0], Ql[0]]), np.concatenate([Bl[1], Ql[1]]))
    ok &= np.isclose(Nf(Al, u), Nf(Bl, u) + Nf(Ql, u))
report("(-lambda-b-w)_+ <= |lambda+b| for w >= 0 (control w < 0 fails %d times); N additive on split laws" % ctrl,
       ok and ctrl > 0)

# 5
ok = True; used = 0
for t in range(5000):
    D = rng.uniform(0.1, 5); k = 200
    Q = rng.normal(0, 30) + np.concatenate([[0], np.cumsum(rng.uniform(0, D, k - 1))])
    if Q[-1] < 0: continue          # truncated sequence never turns nonnegative: the bound is then infinite anyway
    used += 1
    ok &= max(-Q[0], 0) <= D*np.sum(Q < 0) + 1e-9
report("0 <= Q_{j+1} - Q_j <= D gives (-Q_0)_+ <= D #{Q_j < 0} (%d sequences)" % used, ok and used > 4000)

# 6
ok = True
for t in range(2000):
    dSw, M = rng.normal(), rng.uniform(0, 5); b = rng.uniform(0, 50)
    Ar, Br = rng.uniform(1, 10), None; Br = Ar - rng.uniform(0.5, 1.5)
    dA, dB = rng.normal(0, 10), rng.normal(0, 10)
    dSW = dSw + b*M
    lhs = (Ar*dSW + dA*M) - (Br*dSW + dB*M)            # (11.8) at width W for A minus B
    rhs = (Ar - Br)*dSw + ((dA - dB) + b*(Ar - Br))*M
    ok &= np.isclose(lhs, rhs)
# limit: quotient law concentrated near -b with mass -> 1
errs = []
for scale in (1e-1, 1e-2, 1e-3):
    b = 1e4; lamQ = -b + rng.normal(0, scale, 50); wQ = np.full(50, (1 + scale)/50)
    dQ, rQ = np.sum(wQ*lamQ), np.sum(wQ)
    dSw, M = 2.0, 3.0
    errs.append(abs(rQ*dSw + (dQ + b*rQ)*M - dSw))
ok &= errs[0] > errs[1] > errs[2] and errs[2] < 1e-2
report("(11.15) and the transfer bound follow from (11.8)/(11.10) with d(S(W)) = d(S(w)) + bM; they tend to d(S(w)) "
       "as |A/B| -> 1 and int|lambda+b| -> 0 (errors %s)" % ", ".join("%.1e" % e for e in errs), ok)

print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
