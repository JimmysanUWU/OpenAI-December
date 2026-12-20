"""Round 194: Sha §7.3.4 (cited by BSD 5 times as [34, Section 7.3.4]): linear systems on direct sums.
Checks:
 1. Block lower-triangular T over F_p: rank T_{<=i} - rank T_{<=i-1} >= rank T_ii and
    rank T >= sum rank T_ii (random blocks, ranks deficient on purpose). Control: an upper-triangular
    matrix with zero diagonal blocks can have positive rank, so the bound is about T_ii only.
 2. Partial products by the system p_0 = id, p_i - f_i p_{i-1} = 0: the block matrix has identity
    diagonal, is invertible, and its unique solution is p_i = f_i ... f_1; splitting the list gives the
    same products.
 3. Horner action of integers: the recursion M_{i} = 2 M_{i-1} + digit_i * A reproduces n*A; the carry
    identity E_i = W_i - U_i - V_i - c_i id satisfies E_0 = 0 and E_i = 2 E_{i-1}, so all E_i vanish
    (additivity), for random n, m and matrices A over Z.
 4. Directed loss r(A|B) = |A| - |A cap B| and discrepancy rho = |A+B| - |A cap B| = r(A|B) + r(B|A),
    and the directed triangle inequality r(A|C) <= r(A|B) + r(B|C) on subspaces of F_2^4 (exhaustive).
"""
import itertools, random
import numpy as np
random.seed(194); np.random.seed(194)
P = 7
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
def rank(M):
    M = [list(map(int, r)) for r in np.array(M) % P]; r = 0
    if not M: return 0
    rows, cols = len(M), len(M[0])
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c] % P), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]; inv = pow(M[r][c], P - 2, P)
        M[r] = [x*inv % P for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c]: f = M[i][c]; M[i] = [(x - f*y) % P for x, y in zip(M[i], M[r])]
        r += 1
    return r
def low_rank(n, k):
    return (np.random.randint(0, P, (n, k)) @ np.random.randint(0, P, (k, n))) % P if k else np.zeros((n, n), dtype=int)

ok1 = True; ctrl1 = 0
for _ in range(300):
    nb = random.randint(2, 4); n = random.randint(1, 3); N = nb*n
    T = np.zeros((N, N), dtype=int); diag = []
    for i in range(nb):
        D = low_rank(n, random.randint(0, n)); T[i*n:(i+1)*n, i*n:(i+1)*n] = D; diag.append(rank(D))
        for j in range(i): T[i*n:(i+1)*n, j*n:(j+1)*n] = np.random.randint(0, P, (n, n))
    prev = 0
    for i in range(1, nb + 1):
        r_i = rank(T[:i*n, :i*n]); ok1 &= r_i - prev >= diag[i - 1]; prev = r_i
    ok1 &= rank(T) >= sum(diag)
    U = np.zeros((N, N), dtype=int)
    for i in range(nb):
        for j in range(i + 1, nb): U[i*n:(i+1)*n, j*n:(j+1)*n] = np.random.randint(0, P, (n, n))
    ctrl1 += rank(U) > 0
check("triangular rank bounds (300 random block matrices)", ok1)
check("control: zero diagonal blocks do not force rank zero", ctrl1 > 0, f"{ctrl1}/300")

ok2 = True
for _ in range(100):
    n = random.randint(1, 3); k = random.randint(1, 5)
    fs = [np.random.randint(0, P, (n, n)) for _ in range(k)]
    N = n*(k + 1); M = np.zeros((N, N), dtype=int); rhs = np.zeros((N, n), dtype=int)
    for i in range(k + 1):
        M[i*n:(i+1)*n, i*n:(i+1)*n] = np.eye(n, dtype=int)
        if i: M[i*n:(i+1)*n, (i-1)*n:i*n] = (-fs[i - 1]) % P
    rhs[:n] = np.eye(n, dtype=int)
    ok2 &= rank(M) == N
    # forward substitution (the unique solution)
    p = [np.eye(n, dtype=int)]
    for i in range(1, k + 1): p.append(fs[i - 1] @ p[-1] % P)
    sol = np.vstack(p)
    ok2 &= np.all((M @ sol - rhs) % P == 0)
    # splitting the list at s: products of the tail starting from p_s
    s = random.randint(0, k); q = [p[s]]
    for i in range(s + 1, k + 1): q.append(fs[i - 1] @ q[-1] % P)
    ok2 &= all(np.array_equal(q[i - s], p[i]) for i in range(s, k + 1))
check("partial products: identity-diagonal system invertible, unique solution, split lists agree", ok2)

ok3 = True
for _ in range(300):
    A = np.random.randint(-5, 6, (2, 2))
    a, b = random.randint(0, 200), random.randint(0, 200)
    L = max(a, b, a + b).bit_length() + 1
    da = [(a >> (L - 1 - i)) & 1 for i in range(L)]; db = [(b >> (L - 1 - i)) & 1 for i in range(L)]
    dc = [((a + b) >> (L - 1 - i)) & 1 for i in range(L)]
    def horner(ds):
        Ms = [np.zeros((2, 2), dtype=int)]
        for d in ds: Ms.append(2*Ms[-1] + d*A)
        return Ms
    Ua, Vb, Wc = horner(da), horner(db), horner(dc)
    ok3 &= np.array_equal(Ua[-1], a*A) and np.array_equal(Wc[-1], (a + b)*A)
    E_prev = None
    for i in range(L + 1):
        ui = a >> (L - i) if i else 0; vi = b >> (L - i) if i else 0; wi = (a + b) >> (L - i) if i else 0
        ci = wi - ui - vi
        E = Wc[i] - Ua[i] - Vb[i] - ci*A
        ok3 &= ci in (0, 1)
        if i == 0: ok3 &= not E.any()
        else: ok3 &= np.array_equal(E, 2*E_prev)
        E_prev = E
    ok3 &= not E_prev.any() and (wi - ui - vi) == 0
check("Horner action and the carry recursion E_i = 2E_{i-1}, E_0 = 0 (300 cases)", ok3)

def span(vs):
    S = {0}
    for v in vs: S |= {s ^ v for s in S}
    return frozenset(S)
def dim(S): return len(S).bit_length() - 1
subs = {span(c) for r in range(5) for c in itertools.combinations(range(1, 16), r)}
ok4 = True
rl = lambda A, B: dim(A) - dim(A & B)
for A in subs:
    for B in subs:
        ok4 &= dim(span(list(A) + list(B))) - dim(A & B) == rl(A, B) + rl(B, A)
subl = list(subs)
for _ in range(20000):
    A, B, C = random.choice(subl), random.choice(subl), random.choice(subl)
    ok4 &= rl(A, C) <= rl(A, B) + rl(B, C)
check(f"rho = r(A|B) + r(B|A) (all {len(subs)}^2 pairs) and the directed triangle inequality", ok4)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
