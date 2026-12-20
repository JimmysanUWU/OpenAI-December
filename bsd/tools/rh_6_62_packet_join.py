"""Round 198: RH Lemma 6.62, third bullet: "the join of packets with distinct labels has rank min(w, c)".
Over F_1009 on y^2 = x^3 + 2x + 5: for distinct points R_1..R_k (y != 0) and depths c_i, the span of the
first c_i Taylor functionals at each R_i on L(n[O]) has rank min(n, m), m = sum c_i, except that for m = n
it is n - 1 exactly when sum c_i R_i = O (Riemann-Roch: L(n[O] - D) for deg D = m). After normalization
(n = wK, c = depth*K, K -> infinity) this is the paper's min(w, c).
Checks: the rank computed by row reduction of the Taylor coefficients equals the Riemann-Roch prediction
(random points and depths, k = 2, 3); the exceptional m = n case is forced by choosing the last point so
that the divisor is principal (control: the rank then drops to n - 1).
"""
import random
random.seed(198)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
p = 1009; A4, A6 = 2, 5
inv = lambda v: pow(v % p, p - 2, p)
def add(P1, P2):
    if P1 is None: return P2
    if P2 is None: return P1
    x1, y1 = P1; x2, y2 = P2
    if x1 == x2 and (y1 + y2) % p == 0: return None
    l = (3*x1*x1 + A4)*inv(2*y1) % p if P1 == P2 else (y2 - y1)*inv(x2 - x1) % p
    x3 = (l*l - x1 - x2) % p
    return (x3, (l*(x1 - x3) - y1) % p)
def mul(k, P1):
    R, Q = None, P1
    while k:
        if k & 1: R = add(R, Q)
        Q = add(Q, Q); k >>= 1
    return R
def order(P1):
    k, Q = 1, P1
    while Q is not None: Q = add(Q, P1); k += 1
    return k
pts = []
for x0 in range(p):
    r = (x0**3 + A4*x0 + A6) % p
    for y0 in range(1, p):
        if y0*y0 % p == r: pts.append((x0, y0)); break
def series_mul(a, b, N):
    out = [0]*N
    for i, u in enumerate(a[:N]):
        if u:
            for j, v in enumerate(b[:N - i]): out[i + j] = (out[i + j] + u*v) % p
    return out
def taylor_basis(R, n, N):
    x0, y0 = R
    X = [x0, 1] + [0]*(N - 2)                         # x = x0 + t
    # y^2 = f(x0 + t); Hensel: y = y0 + ..., solve coefficient by coefficient
    f = [0]*N
    cub = series_mul(series_mul(X, X, N), X, N)
    for i in range(N): f[i] = (cub[i] + A4*X[i] + (A6 if i == 0 else 0)) % p
    Y = [y0] + [0]*(N - 1)
    for k in range(1, N):
        s = series_mul(Y, Y, N)[k]
        Y[k] = (f[k] - s)*inv(2*y0) % p
    basis = []
    xi = [1] + [0]*(N - 1)
    for i in range(n//2 + 1):
        if 2*i <= n: basis.append(xi[:])
        if 2*i + 3 <= n: basis.append(series_mul(xi, Y, N))
        xi = series_mul(xi, X, N)
    return basis

def rank_mod(rows):
    M = [r[:] for r in rows]; r = 0
    cols = len(M[0]) if M else 0
    for c in range(cols):
        piv = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]; iv = inv(M[r][c]); M[r] = [x*iv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]: f = M[i][c]; M[i] = [(a - f*b) % p for a, b in zip(M[i], M[r])]
        r += 1
    return r
def join_rank(points, depths, n):
    rows = []
    for R, c in zip(points, depths):
        N = max(c, 1) + 1
        B = taylor_basis(R, n, N)              # list over basis elements of Taylor coefficient lists
        for j in range(c): rows.append([b[j] for b in B])
    return rank_mod(rows) if rows else 0
ok = True; cnt = 0
for _ in range(300):
    n = random.randint(2, 10); k = random.randint(2, 3)
    P = random.sample(pts, k)
    if len({q[0] for q in P}) < k: continue
    c = [random.randint(1, n) for _ in range(k)]
    m = sum(c); r = join_rank(P, c, n)
    S = None
    for q, ci in zip(P, c): S = add(S, mul(ci, q))
    pred = min(n, m) if m != n else (n - 1 if S is None else n)
    ok &= r == pred; cnt += 1
check(f"join rank = Riemann-Roch prediction min(n, m) ({cnt} random joins)", ok)
# forced exceptional case: D = c1 R1 + c2 R2 principal with c1 + c2 = n
okx = True; nx = 0
for _ in range(400):
    n = random.randint(3, 9); c1 = random.randint(1, n - 2); c2 = n - c1
    R1 = random.choice(pts)
    # need R2 with c2 R2 = -c1 R1: search
    T = mul(c1, R1)
    if T is None: continue
    target = (T[0], (-T[1]) % p)
    cands = [q for q in pts if q[0] != R1[0] and mul(c2, q) == target]
    if not cands: continue
    R2 = cands[0]
    r = join_rank([R1, R2], [c1, c2], n)
    okx &= r == n - 1; nx += 1
    if nx >= 25: break
check(f"control: principal D of degree n drops the rank to n - 1 ({nx} cases)", okx and nx > 5)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
