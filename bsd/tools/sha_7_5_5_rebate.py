"""Round 195: Sha §7.5.5 (cited by BSD 5 times): reduction at places and separation with rebate,
in an honest arithmetic model: subspaces X of Q^n, lattices X cap Z^n, reduction mod p (bar duration 1),
degree d(X) = -log covol(X cap Z^n), A = first a coordinates, f = projection to the rest.
Checks:
 1. delta_p = dim red_p(fX) - dim f(red_p X) >= 0, and it equals the excess of the local kernel
    over the reduced global kernel, dim(red X cap A_p) - dim red(X cap A) (the identity the text uses).
 2. Separation with rebate: d(X) + sum_p delta_p log p <= d(X cap A) + d(fX); here the gap is
    log I - sum_p delta_p log p with I = [fX cap Z^m : f(X cap Z^n)], and delta_p is the number of
    invariant factors of the projected lattice divisible by p, so log I >= sum_p delta_p log p; and
    d(X) = d(X cap A) + d(X/(X cap A)) <= d(X cap A) + d(f(X cap Z^n)) = d(X cap A) + d(fX) - log I since the
    projection is norm-decreasing. We also check that the rebate is often positive (the axiom has content).
 3. Strictification: red(X cap Y) is contained in red X cap red Y, so Delta(red X, red Y) <= Delta(X, Y)
    with Delta = dim X + dim Y - 2 dim(X cap Y).
"""
import math, random
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
random.seed(195)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1

def _rank_p(M, p):
    M = [[int(x) % p for x in row] for row in M.tolist()]; r = 0
    rows = len(M); cols = len(M[0]) if rows else 0
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c]), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]; inv = pow(M[r][c], p - 2, p); M[r] = [x*inv % p for x in M[r]]
        for i in range(rows):
            if i != r and M[i][c]: f = M[i][c]; M[i] = [(x - f*y) % p for x, y in zip(M[i], M[r])]
        r += 1
    return r
def unimodular(n):
    U = sp.eye(n)
    for _ in range(4*n):
        i, j = random.sample(range(n), 2); E = sp.eye(n); E[i, j] = random.choice([-3, -2, -1, 1, 2, 3]); U = E*U
    return U
def invariants(M):
    S = smith_normal_form(M, domain=sp.ZZ)
    return [abs(S[i, i]) for i in range(min(S.shape)) if S[i, i] != 0]
def saturate_cols(M):
    """integer basis of (column span of M over Q) cap Z^n"""
    n = M.shape[0]
    ns = M.T.nullspace()                                  # rational complement
    if not ns: return sp.eye(n)
    C = sp.Matrix.hstack(*[v*sp.lcm([x.q for x in v]) for v in ns]).T
    ker = C.nullspace()
    K = sp.Matrix.hstack(*[v*sp.lcm([x.q for x in v]) for v in ker])
    from sympy.matrices.normalforms import smith_normal_decomp
    S, Uu, Vv = smith_normal_decomp(K, domain=sp.ZZ)         # Uu K Vv = S, so the first r columns of Uu^-1 saturate
    r = K.rank()
    return (Uu.inv())[:, :r]

ok1 = ok2 = ok3 = True; reb = 0; N = 0
for _ in range(60):
    n = random.randint(3, 5); a = random.randint(1, n - 1); k = random.randint(1, n - 1)
    U = unimodular(n)
    # X = span of k columns of D*U, D diagonal on the B part, so that f(X cap Z^n) can be imprimitive
    D = sp.diag(*([1]*a + [random.choice([1, 2, 3, 6, 4, 9]) for _ in range(n - a)]))
    LX = (D*U)[:, :k]
    LX = saturate_cols(LX)                                 # X cap Z^n
    dX = -sp.log(sp.sqrt((LX.T*LX).det()))
    FB = LX[a:, :]                                         # f(X cap Z^n) in Z^(n-a)
    inv = invariants(FB) if FB.rank() else []
    I = math.prod(inv) if inv else 1
    fX = saturate_cols(FB) if FB.rank() else None
    r_f = FB.rank()
    # kernel X cap A: vectors of X with last n-a coordinates zero
    kerv = FB.nullspace()
    if kerv:
        Kv = sp.Matrix.hstack(*[v*sp.lcm([x.q for x in v]) for v in kerv])
        LK = saturate_cols(LX*Kv)
        dK = -sp.log(sp.sqrt((LK.T*LK).det()))
    else:
        LK = None; dK = 0
    dF = -sp.log(sp.sqrt((fX.T*fX).det())) if fX is not None else 0
    rebate = 0
    for p in (2, 3, 5, 7):
        delta = r_f - (_rank_p(FB, p) if r_f else 0)
        ok1 &= delta >= 0
        # local kernel: dim(red X cap A_p) = k - rank_p(f red X); reduced global kernel dim = dim(X cap A) = k - r_f
        loc_ker = k - (_rank_p(FB, p) if r_f else 0); glob_ker = k - r_f
        ok1 &= delta == loc_ker - glob_ker
        ok2 &= delta == sum(1 for d in inv if d % p == 0)
        rebate += delta*math.log(p)
    lhs = float(dX) + rebate; rhs = float(dK) + float(dF)
    ok2 &= lhs <= rhs + 1e-9
    ok2 &= (rhs - float(dX)) >= math.log(I) - 1e-9          # projection is norm-decreasing: gap >= log I >= rebate
    ok2 &= math.log(I) >= rebate - 1e-9
    reb += rebate > 0; N += 1
check("defect >= 0 and equals local minus reduced global kernel (60 lattices, p = 2, 3, 5, 7)", ok1)
check("separation with rebate: d(X) + sum delta_p log p <= d(X cap A) + d(fX); gap >= log I >= rebate", ok2)
check("the rebate is positive in many cases (the axiom has content)", reb > 10, f"{reb}/{N}")

# 3. strictification
for _ in range(100):
    n = random.randint(3, 5); U = unimodular(n)
    LX = saturate_cols(U[:, :random.randint(1, n - 1)])
    V = unimodular(n); LY = saturate_cols(V[:, :random.randint(1, n - 1)])
    inter = sp.Matrix.hstack(LX, -LY).nullspace()
    dI = len(inter)
    for p in (2, 3, 5):
        rx, ry = _rank_p(LX, p), _rank_p(LY, p); rs = _rank_p(sp.Matrix.hstack(LX, LY), p)
        dI_p = rx + ry - rs
        ok3 &= dI_p >= dI and (rx + ry - 2*dI_p) <= (LX.shape[1] + LY.shape[1] - 2*dI)
check("red(X cap Y) in red X cap red Y, so Delta contracts under reduction", ok3)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
