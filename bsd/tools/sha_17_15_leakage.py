"""Round 187: Sha Thm 17.15 (matrix invariance), the leakage estimates in its proof.
Model: V = F_p^n (p = 101, so q! is invertible for q < p), a cut C = subspace, a "scalar" = a linear
map, leakage L(f) = dim((f(C) + C)/C).
Checks:
 1. L(f+g) <= L(f) + L(g) and L(fg) <= L(f) + L(g) (subadditivity used to telescope).
 2. Taylor coordinates: for p(z) = a z + b and Y of degree < q written in powers of (z - x), the
    degree-j coefficient of p(z)Y(z) is p(x)Y_j + p'(x)Y_{j-1} (symbolic).
 3. The block lower-triangular map with diagonal D (= q! p(x)) and subdiagonal E (= q! p'(x)) on
    C^q has leakage >= q L(D) (the telescoping |I_j| - |I_{j-1}| >= L(D)), for random D, E.
    Control: q(L(D) + 1) is not a valid lower bound.
 4. Scaled Lagrange basis: q! l_i(z) = (-1)^(q-i) C(q,i) prod_{j != i}(z - j) has integer
    coefficients and interpolates: sum_i q! l_i(z) f(i) = q! f(z) for every f of degree <= q.
 5. The replacement factor: ((q+1)/q)^q < e, so q replacements cost a bounded factor.
"""
import math, random
import numpy as np
import sympy as sp
random.seed(187); np.random.seed(187)
P = 101
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1

def rank_mod(A):
    A = [list(map(int, r)) for r in A]; r = 0
    rows, cols = len(A), (len(A[0]) if A else 0)
    for c in range(cols):
        piv = next((i for i in range(r, rows) if A[i][c] % P), None)
        if piv is None: continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], P - 2, P)
        A[r] = [x*inv % P for x in A[r]]
        for i in range(rows):
            if i != r and A[i][c] % P:
                f = A[i][c]; A[i] = [(x - f*y) % P for x, y in zip(A[i], A[r])]
        r += 1
    return r
def leak(F, Cb):
    """F: n x n matrix, Cb: n x k basis columns of C. dim(F C + C) - dim C"""
    k = Cb.shape[1]
    if k == 0: return 0
    return rank_mod(np.hstack([F @ Cb % P, Cb]).T) - rank_mod(Cb.T)
def rmat(n): return np.random.randint(0, P, (n, n))
def near_preserving(n, Cb, s):
    """a map leaking about s dimensions: preserving map plus a rank-s perturbation"""
    k = Cb.shape[1]
    # build a map preserving C: in a basis adapted to C, block upper triangular
    B = np.hstack([Cb, np.random.randint(0, P, (n, n - k))])
    while rank_mod(B.T) < n: B = np.hstack([Cb, np.random.randint(0, P, (n, n - k))])
    M = np.random.randint(0, P, (n, n)); M[k:, :k] = 0
    Binv = np.array(sp.Matrix(B.tolist()).inv_mod(P).tolist(), dtype=np.int64)
    F = B @ M % P @ Binv % P
    if s: F = (F + np.random.randint(0, P, (n, s)) @ np.random.randint(0, P, (s, n))) % P
    return F

ok1 = ok3 = True; ctrl3 = 0; n3 = 0
for _ in range(60):
    n = random.randint(3, 6); k = random.randint(1, n - 1)
    Cb = np.random.randint(0, P, (n, k))
    F = near_preserving(n, Cb, random.randint(0, 2)); G = near_preserving(n, Cb, random.randint(0, 2))
    ok1 &= leak((F + G) % P, Cb) <= leak(F, Cb) + leak(G, Cb)
    ok1 &= leak(F @ G % P, Cb) <= leak(F, Cb) + leak(G, Cb)
    # 3. block lower-triangular map on C^q
    q = random.randint(2, 4); D = F; E = rmat(n)
    N = n*q
    M = np.zeros((N, N), dtype=np.int64)
    for j in range(q):
        M[j*n:(j + 1)*n, j*n:(j + 1)*n] = D
        if j: M[j*n:(j + 1)*n, (j - 1)*n:j*n] = E
    Cq = np.zeros((N, k*q), dtype=np.int64)
    for j in range(q): Cq[j*n:(j + 1)*n, j*k:(j + 1)*k] = Cb
    LM, LD = leak(M, Cq), leak(D, Cb)
    ok3 &= LM >= q*LD
    ctrl3 += LM < q*(LD + 1); n3 += 1
check("leakage subadditive under sum and composition (60 cases)", ok1)
check("block lower-triangular map: leakage >= q L(diagonal)", ok3)
check("control: q(L(D) + 1) is not a valid lower bound", ctrl3 > 0, f"{ctrl3}/{n3}")

# 2. Taylor coordinates
z, x, a, b = sp.symbols('z x a b'); ok2 = True
for q in range(1, 6):
    Ys = sp.symbols(f'Y0:{q}')
    Y = sum(Ys[j]*(z - x)**j for j in range(q))
    prod = sp.expand((a*z + b)*Y)
    w = sp.symbols('w')
    coeffs = sp.Poly(sp.expand(prod.subs(z, w + x)), w).all_coeffs()[::-1]
    for j in range(q + 1):
        Yj = Ys[j] if j < q else 0; Yjm = Ys[j - 1] if j >= 1 else 0
        cj = coeffs[j] if j < len(coeffs) else 0
        ok2 &= sp.simplify(cj - ((a*x + b)*Yj + a*Yjm)) == 0
check("Taylor coordinates: degree j coefficient = p(x)Y_j + p'(x)Y_{j-1}", ok2)

# 4. scaled Lagrange basis
ok4 = True
for q in range(1, 9):
    for i in range(q + 1):
        li = sp.prod([(z - j) for j in range(q + 1) if j != i])/sp.prod([(i - j) for j in range(q + 1) if j != i])
        scaled = sp.expand(math.factorial(q)*li)
        claimed = sp.expand((-1)**(q - i)*sp.binomial(q, i)*sp.prod([(z - j) for j in range(q + 1) if j != i]))
        ok4 &= sp.expand(scaled - claimed) == 0 and all(c.is_integer for c in sp.Poly(scaled, z).all_coeffs())
    f = sum(random.randint(-5, 5)*z**e for e in range(q + 1))
    interp = sum(f.subs(z, i)*(-1)**(q - i)*sp.binomial(q, i)*sp.prod([(z - j) for j in range(q + 1) if j != i]) for i in range(q + 1))
    ok4 &= sp.expand(interp - math.factorial(q)*f) == 0
check("q! l_i = (-1)^(q-i) C(q,i) prod (z - j), integral, and interpolates q! f", ok4)
check("((q+1)/q)^q < e for q = 1..1000", all(((q + 1)/q)**q < math.e for q in range(1, 1001)))
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
