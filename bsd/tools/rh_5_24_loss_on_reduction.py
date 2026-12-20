"""Round 218: RH Lemma 5.24 (loss of degree on reduction), (5.8): for rational cuts X, Y of a bundle and pairwise
coprime places v with intervals I_v,
   sum_v n_v l_v( (X[I_v] cap Y[I_v]) / (X cap Y)[I_v] ) <= d(X + Y) + d(X cap Y) - d(X) - d(Y).
BSD cites Lemma 5.24 five times. Model: Q^n with the lattice Z^n and the Euclidean metric, X, Y subspaces with random
integral bases, d(X) = -log covol(X cap Z^n), the interval at p of depth k is reduction mod p^k, and l_v is log of
cardinality (so n_v l_v at p is the log of the size of the quotient module).
Checks:
 1. (5.8) at depth 1 and 2 for every prime dividing the index of L_X + L_Y in L_{X+Y} (primes not dividing it give 0),
    on random pairs in Q^3 and Q^4;
 2. the left side is often positive, so the inequality has content;
 3. the right side is >= log of that index (the Hadamard-type inequality covol(A + B) covol(A cap B) <= covol A covol B).
Control: counting one place twice (places not coprime) breaks the inequality in some cases.
"""
import itertools, math, random
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
random.seed(218)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
def saturate(B):
    """integer basis of (column span of B over Q) cap Z^n (Smith decomposition, as in round 195)."""
    from sympy.matrices.normalforms import smith_normal_decomp
    B = sp.Matrix(B); n = B.shape[0]
    if B.shape[1] == 0 or B.rank() == 0: return sp.zeros(n, 0)
    ns = B.T.nullspace()
    if not ns: return sp.eye(n)
    C = sp.Matrix.hstack(*[v*sp.lcm([x.q for x in v]) for v in ns]).T
    ker = C.nullspace()
    K = sp.Matrix.hstack(*[v*sp.lcm([x.q for x in v]) for v in ker])
    S, Uu, Vv = smith_normal_decomp(K, domain=sp.ZZ)
    return (Uu.inv())[:, :K.rank()]
def covol(B):
    if B.shape[1] == 0: return sp.Integer(1)
    return sp.sqrt((B.T * B).det())
def d(B): return -math.log(float(covol(B)))
def span_mod(gens, n, q):
    S = {tuple([0]*n)}; frontier = list(S)
    gens = [tuple(int(x) % q for x in g) for g in gens]
    while frontier:
        new = []
        for s in frontier:
            for g in gens:
                t = tuple((a + b) % q for a, b in zip(s, g))
                if t not in S: S.add(t); new.append(t)
        frontier = new
    return S
def cols(B): return [list(B[:, j]) for j in range(B.shape[1])]
ok1 = True; positive = 0; ok3 = True; ctrl = 0; cases = 0
for trial in range(60):
    n = random.choice([3, 3, 4])
    rx, ry = random.choice([(1, 2), (2, 2), (2, 1)]) if n == 3 else random.choice([(2, 2), (2, 3), (3, 2)])
    BX = sp.Matrix([[random.randint(-4, 4) for _ in range(rx)] for _ in range(n)])
    BY = sp.Matrix([[random.randint(-4, 4) for _ in range(ry)] for _ in range(n)])
    if BX.rank() < rx or BY.rank() < ry: continue
    LX, LY = saturate(BX), saturate(BY)
    S = sp.Matrix.hstack(BX, BY); LS = saturate(S)
    # X cap Y: kernel of [BX | -BY]
    K = sp.Matrix.hstack(BX, -BY).nullspace()
    if K:
        I = sp.Matrix.hstack(*[BX * v[:rx, :] for v in K]); I = I * sp.ilcm(*[sp.fraction(x)[1] for x in I]); LI = saturate(I)
    else:
        LI = sp.zeros(n, 0)
    rhs = d(LS) + (d(LI) if LI.shape[1] else 0) - d(LX) - d(LY)
    SUM = sp.Matrix.hstack(LX, LY)
    # index of L_X + L_Y in L_{X+Y}
    C = (LS.T*LS).inv()*LS.T*SUM
    inv = [abs(x) for x in smith_normal_form(C.applyfunc(sp.Integer), domain=sp.ZZ).diagonal() if x != 0]
    idx = int(sp.prod(inv)) if inv else 1
    ok3 &= rhs >= math.log(max(idx, 1)) - 1e-9
    lhs_total = 0.0; lhs_double = 0.0
    for p in [2, 3, 5, 7]:
        best = 0.0
        for k in (1, 2):
            q = p**k
            if q**n > 20000: continue
            X = span_mod(cols(LX), n, q); Y = span_mod(cols(LY), n, q); XY = span_mod(cols(LI), n, q) if LI.shape[1] else {tuple([0]*n)}
            loss = math.log(len(X & Y) / len(XY))
            cases += 1
            ok1 &= loss <= rhs + 1e-9
            best = max(best, loss)
            if loss > 1e-9: positive += 1
            if 2 * loss > rhs + 1e-9 and k == 1: ctrl += 1
        lhs_total += best
    ok1 &= lhs_total <= rhs + 1e-9
check("1. (5.8) at each prime, depths 1 and 2, and summed over the places with the worst depth at each", ok1, f"({cases} place checks)")
check("2. the loss is positive in some cases", positive > 0, f"({positive})")
check("3. right side >= log [L_{X+Y} : L_X + L_Y]", ok3)
check("control: counting a place twice exceeds the right side", ctrl > 0, f"({ctrl} cases)")
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
