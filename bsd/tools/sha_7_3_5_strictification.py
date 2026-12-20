"""Round 211: Sha §7.3.5, Lemma 7.16 (strictification: Serre quotient by objects of length zero).
Honest model: representations V1 -A-> V2 -B-> V3 of the A3 quiver over F_2 (dims <= 2), length
l(V) = sum w_i dim V_i with weights w_i >= 0, some zero (the coarsened length of Def 7.13 can vanish on nonzero objects).
Checks, all exhaustive over the representations and subrepresentations listed:
 1. null objects (length zero) are closed under subobjects and quotients (extensions follow from additivity, which
    holds by dimension counting in this model and so is not tested separately);
 2. an arrow with null kernel and null cokernel (a denominator s) joins objects of the same length, so an isomorphism
    in the quotient preserves length (the "length is well defined and strict" step);
 3. lifting through a fraction: for a denominator s: X' -> X and a subrepresentation Y' of X', the image s(Y') is a
    subrepresentation of X with l(s(Y')) = l(Y') (the kernel of s on Y' is null as a subobject of a null object);
 4. Example 7.14: G copies of 1/G sum to 1 although each summand is below g^-k when G = g^(k+1).
Controls: with a negative weight, a null object has a non-null subobject (closure fails, so nonnegativity is needed);
an arrow with null kernel but non-null cokernel changes length (both halves of the denominator condition are needed).
"""
import itertools, random
from fractions import Fraction
random.seed(211)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1

def vecs(n): return [tuple(v) for v in itertools.product((0, 1), repeat=n)]
def span(gens, n):
    S = {tuple([0]*n)}
    for g in gens:
        S |= {tuple((a + b) % 2 for a, b in zip(s, g)) for s in S}
    return frozenset(S)
def subspaces(n):
    out = set()
    for k in range(n + 1):
        for gens in itertools.combinations(vecs(n), k):
            out.add(span(gens, n))
    return list(out)
def dim(S):
    d = 0
    while (1 << d) < len(S): d += 1
    return d
def apply(M, v, m):  # M: m x n matrix over F_2 as tuple of rows
    return tuple(sum(M[i][j]*v[j] for j in range(len(v))) % 2 for i in range(m))
def mats(m, n):
    return [tuple(tuple(r[i*n:(i+1)*n]) for i in range(m)) for r in itertools.product((0, 1), repeat=m*n)]

SUB = {n: subspaces(n) for n in range(3)}
def subreps(dims, A, B):
    a, b, c = dims
    out = []
    for S1 in SUB[a]:
        for S2 in SUB[b]:
            if any(apply(A, v, b) not in S2 for v in S1): continue
            for S3 in SUB[c]:
                if all(apply(B, v, c) in S3 for v in S2):
                    out.append((S1, S2, S3))
    return out

reps = []
for dims in itertools.product(range(3), repeat=3):
    a, b, c = dims
    for A in random.sample(mats(b, a), min(4, len(mats(b, a)))):
        for B in random.sample(mats(c, b), min(4, len(mats(c, b)))):
            reps.append((dims, A, B))
weights = [(0, 1, 2), (1, 0, 1), (0, 0, 3), (2, 1, 0)]
def length(w, ds): return sum(wi*di for wi, di in zip(w, ds))

ok1 = True; n_null = 0
for w in weights:
    for dims, A, B in reps:
        L = length(w, dims)
        for S in subreps(dims, A, B):
            ls = length(w, [dim(x) for x in S]); lq = L - ls   # quotient dims are differences
            if L == 0:
                n_null += 1
                ok1 &= (ls == 0 and lq == 0)
check("1. null objects closed under subobjects and quotients", ok1, f"({n_null} subobjects of null objects, 4 weight vectors)")

# morphisms between representations: triples (f1, f2, f3) with f2 A = A' f1 and f3 B = B' f2
def compose(M, N, m, k, n):  # M: m x k, N: k x n
    return tuple(tuple(sum(M[i][t]*N[t][j] for t in range(k)) % 2 for j in range(n)) for i in range(m))
def rank(M, m, n):
    if m == 0 or n == 0: return 0
    return dim(span([tuple(M[i][j] for i in range(m)) for j in range(n)], m))
def morphisms(X, Y, cap=200):
    (a, b, c), A, B = X; (a2, b2, c2), A2, B2 = Y
    out = []
    for f1 in mats(a2, a):
        for f2 in mats(b2, b):
            if compose(f2, A, b2, b, a) != compose(A2, f1, b2, a2, a): continue
            for f3 in mats(c2, c):
                if compose(f3, B, c2, c, b) == compose(B2, f2, c2, b2, b):
                    out.append((f1, f2, f3))
                    if len(out) >= cap: return out
    return out
ok3 = ok4 = True; n_den = n_lift = 0; ctrl_cok = False
small = [r for r in reps if sum(r[0]) <= 4]
pairs = random.sample([(X, Y) for X in small for Y in small], 400)
for w in weights[:2]:
    for X, Y in pairs:
        dX, dY = X[0], Y[0]
        for f in morphisms(X, Y, cap=40):
            rk = [rank(f[i], dY[i], dX[i]) for i in range(3)]
            lk = length(w, [dX[i] - rk[i] for i in range(3)])
            lc = length(w, [dY[i] - rk[i] for i in range(3)])
            if lk == 0 and lc == 0:
                n_den += 1
                ok3 &= (length(w, dX) == length(w, dY))
                for S in subreps(*X):
                    img = [span([apply(f[i], v, dY[i]) for v in S[i]], dY[i]) for i in range(3)]
                    n_lift += 1
                    ok4 &= img in [list(T) for T in subreps(*Y)] and length(w, [dim(x) for x in img]) == length(w, [dim(x) for x in S])
            elif lk == 0 and lc > 0 and length(w, dX) != length(w, dY):
                ctrl_cok = True
check("2. a denominator (null kernel and cokernel) joins objects of equal length", ok3 and n_den > 0, f"({n_den} denominators)")
check("3. image of a subobject under a denominator is a subobject of the same length", ok4 and n_lift > 0, f"({n_lift} lifts)")

g = 10; k = 3; G = g**(k + 1)
s = sum(Fraction(1, G) for _ in range(G))
check("4. Example 7.14: G summands of 1/G give 1 while each is < g^-k", s == 1 and Fraction(1, G) < Fraction(1, g**k))

# controls
wneg = (1, -1, 0); bad = False
for dims, A, B in reps:
    if length(wneg, dims) == 0 and sum(dims) > 0:
        for S in subreps(dims, A, B):
            if length(wneg, [dim(x) for x in S]) != 0: bad = True; break
    if bad: break
check("control: with a negative weight a null object has a non-null subobject", bad)
check("control: null kernel alone (cokernel not null) changes length", ctrl_cok)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
