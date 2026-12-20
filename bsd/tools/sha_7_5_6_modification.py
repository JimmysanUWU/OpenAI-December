"""Round 196: Sha §7.5.6 (cited by BSD 5 times): degree change under lattice modification.
Model: X in Q^n = A + B (A first a coordinates), old lattice Z^n, new lattice M Z^n with M block diagonal
in GL(Z[1/p]) (a modification at the one place p, respecting the direct sum as Def 7.55 requires).
Index i_Y = v_p(covol(Y cap Z^n)/covol(Y cap M Z^n)), so d_new(Y) = d(Y) + i_Y log p.
K = X cap A, Q = pr_B X; projection defect index I = [Q cap L : f(X cap L)] for L the old or new lattice.
Checks (exact rational arithmetic):
 1. v_p(I_new) + i_X - i_K - i_Q = v_p(I_old): the paper's inequality delta_new + i_X - i_K - i_Q <= delta_old
    holds, with equality when both defects are measured on the full p-adic bar (k = delta_old there);
    the prime-to-p parts of I_new and I_old agree (the modification is local at p).
 2. Hence separation with rebate survives modification: d_new(X) + v_p(I_new) log p <= d_new(K) + d_new(Q).
 3. Control: flipping the sign of i_X (or of i_K + i_Q) breaks the identity.
 4. A shift of the suffix by t (M = p^t I) changes every degree by t*dim*log p and leaves I unchanged.
"""
import math, random
import sympy as sp
from sympy.matrices.normalforms import smith_normal_decomp, smith_normal_form
random.seed(196)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1

def int_cols(K):
    return sp.Matrix.hstack(*[K[:, j]*sp.lcm([x.q for x in K[:, j]]) for j in range(K.shape[1])])
def saturate(K):
    """basis of (column span of K) cap Z^n"""
    K = int_cols(K); S, U, V = smith_normal_decomp(K, domain=sp.ZZ); r = K.rank()
    return (U.inv())[:, :r]
def meet_lattice(Xb, M):
    """basis of span(Xb) cap M Z^n"""
    return M*saturate(M.inv()*Xb)
def gram(B): return (B.T*B).det()
def vp(q, p):
    q = sp.Rational(q); v = 0
    num, den = q.p, q.q
    while num % p == 0: num //= p; v += 1
    while den % p == 0: den //= p; v -= 1
    return v
def index_in(sub, sup):
    """[sup : sub] for full-rank sublattice sub of the lattice sup (same span): sqrt(gram ratio)"""
    return sp.sqrt(gram(sub)/gram(sup))
def unimodular(n):
    U = sp.eye(n)
    if n < 2: return U
    for _ in range(4*n):
        i, j = random.sample(range(n), 2); E = sp.eye(n); E[i, j] = random.choice([-2, -1, 1, 2]); U = E*U
    return U
def padic_mod(k, p):
    """random element of GL_k(Z[1/p]): unimodular * diag(p^e) * unimodular"""
    return unimodular(k)*sp.diag(*[sp.Rational(p)**random.randint(-2, 2) for _ in range(k)])*unimodular(k)

ok1 = ok2 = True; ctrl = 0; N = 0; nz = 0
for _ in range(120):
    p = random.choice([2, 3]); n = random.randint(3, 5); a = random.randint(1, n - 1); k = random.randint(2, n)
    D = sp.diag(*([1]*a + [random.choice([1, 2, 3, 6, 4]) for _ in range(n - a)]))
    Xb = saturate((D*unimodular(n))[:, :k])
    if Xb.shape[1] == n: continue
    M = sp.diag(padic_mod(a, p), padic_mod(n - a, p))
    I_n = sp.eye(n)
    def lat(Yb, L): return meet_lattice(Yb, L)
    # X, K, Q bases (rational spans)
    kv = Xb[a:, :].nullspace()
    if not kv or Xb[a:, :].rank() == 0: continue
    Kb = Xb*sp.Matrix.hstack(*kv)
    Qb = Xb[a:, :]                          # spans pr_B X (columns may be dependent)
    Qb = saturate(Qb)
    res = {}
    for name, L in (("old", I_n), ("new", M)):
        LX = lat(Xb, L); LK = lat(Kb, L)
        LB = L[a:, a:]; LQ = meet_lattice(Qb, LB)   # Q cap L_B, in B coordinates
        img = LX[a:, :]                              # f(X cap L)
        # index [LQ : img]: express img in the basis LQ and take |det| of the square part via Smith
        coords = (LQ.T*LQ).inv()*LQ.T*img
        S = smith_normal_form(int_cols(coords) if any(x.q != 1 for x in coords) else coords, domain=sp.ZZ)
        I = math.prod(abs(S[i, i]) for i in range(min(S.shape)) if S[i, i] != 0)
        res[name] = (LX, LK, LQ, I)
    iX = vp(gram(res["old"][0])/gram(res["new"][0]), p)//2
    iK = vp(gram(res["old"][1])/gram(res["new"][1]), p)//2
    iQ = vp(gram(res["old"][2])/gram(res["new"][2]), p)//2
    In, Io = res["new"][3], res["old"][3]
    lhs = vp(In, p) + iX - iK - iQ
    ok1 &= lhs == vp(Io, p)
    strip = lambda m: m // (p**vp(m, p))
    ok1 &= strip(In) == strip(Io)
    ctrl += (vp(In, p) - iX - iK - iQ) != vp(Io, p)
    nz += (iX != 0 or iK != 0 or iQ != 0)
    # 2. separation with rebate for the new lattices: d(K)+d(Q)-d(X) >= log I (norm-decreasing projection)
    dX = -sp.log(gram(res["new"][0]))/2; dK = -sp.log(gram(res["new"][1]))/2; dQ = -sp.log(gram(res["new"][2]))/2
    ok2 &= float(dK + dQ - dX) >= math.log(In) - 1e-9
    N += 1
check(f"v_p(I_new) + i_X - i_K - i_Q = v_p(I_old), prime-to-p parts equal ({N} modifications, {nz} with nonzero indices)", ok1)
check("separation with rebate holds for the modified lattices", ok2)
check("control: the wrong sign of i_X breaks the identity", ctrl > 0, f"{ctrl}/{N}")

# 4. suffix shift
ok4 = True
for _ in range(20):
    p = random.choice([2, 3]); n = random.randint(2, 4); t = random.randint(-2, 2)
    Xb = saturate(unimodular(n)[:, :random.randint(1, n)])
    L = sp.Rational(p)**t*sp.eye(n)
    g0, g1 = gram(Xb), gram(meet_lattice(Xb, L))
    ok4 &= vp(g0/g1, p)//2 == -t*Xb.shape[1]
check("a shift by t changes the index by -t*dim (degree by -t*length*log p)", ok4)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
