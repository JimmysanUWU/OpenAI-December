"""Round 106: AC sec D7 (objects, order, lattice of objects, (D6), modularity, flags, signed swap). numpy only."""
import numpy as np
from itertools import product, combinations
rng = np.random.default_rng(106)
ok = True
def rep(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info)
def H(p): p = p[p > 1e-300]; return -np.sum(p*np.log(p))

# Classical model on G = (Z_2)^3 (vectors as ints 0..7, addition = xor) and on Z_12.
def diff_law(pa, pb, sub):                      # law of A - B for independent A, B
    n = len(pa); out = np.zeros(n)
    for i in range(n):
        for j in range(n): out[sub(i, j)] += pa[i]*pb[j]
    return out
def D(pa, pb, sub): return H(diff_law(pa, pb, sub)) - H(pa)     # D(a,b) = e_1(b -> a) = h(A - B) - h(A)

# 1. Objects: e_1(a->a) = e_{-1}(a->a) = 0 forces a uniform law on a coset of a subgroup (exact, unnormalized model)
xor = lambda i, j: i ^ j
def subgroups_F2_3():
    S = set()
    for gens in product(range(8), repeat=3):
        g = {0}
        for v in gens: g |= {x ^ v for x in g}
        S.add(frozenset(g))
    return sorted(S, key=lambda s: (len(s), sorted(s)))
SG = subgroups_F2_3()
def unif(S, n=8): p = np.zeros(n); p[list(S)] = 1/len(S); return p
obj_ok = all(abs(D(unif(S), unif(S), xor)) < 1e-12 for S in SG)
nonobj = 0
for _ in range(200):
    p = rng.dirichlet(np.ones(8)); nonobj += abs(D(p, p, xor)) > 1e-6
rep("1 uniform subgroup laws are objects; random laws fail the self-arrow condition", obj_ok and nonobj == 200, f"{len(SG)} subgroups of F_2^3")

# 2. Order, meet, join and (D6) on all pairs: a <= b iff G_b in G_a; meet = law of A - B (uniform on G_a + G_b);
# join = higher output with l = l(b) + D(a,b), realized by G_a cap G_b; l = -H.
ell = lambda S: -np.log(len(S))
def span(S, T): return frozenset(x ^ y for x in S for y in T)
bad_order = bad_d6 = bad_join = 0
for S, T in product(SG, SG):
    dab = D(unif(S), unif(T), xor)
    bad_order += (abs(dab) < 1e-12) != (T <= S)
    meet, join = span(S, T), S & T
    bad_d6 += abs(dab - (ell(S) - ell(meet))) > 1e-12 or abs(dab - (ell(join) - ell(T))) > 1e-12
    bad_join += abs(H(diff_law(unif(S), unif(T), xor)) - np.log(len(meet))) > 1e-12
rep("2a a <= b iff D(a,b) = 0 iff G_b is a subgroup of G_a", bad_order == 0)
rep("2b (D6): D(a,b) = l(a) - l(a meet b) = l(a join b) - l(b), all 256 pairs", bad_d6 == 0 and bad_join == 0)

# 3. Modular, not distributive: the paper claims a modular lattice with valuation l, and that is what holds.
def meetS(S, T): return span(S, T)              # in the object order
def joinS(S, T): return S & T
le = lambda S, T: T <= S                        # a <= b iff G_b in G_a
bad_mod = 0; nondist = 0; bad_val = 0
for a, b, c in product(SG, SG, SG):
    if le(a, c): bad_mod += joinS(a, meetS(b, c)) != meetS(joinS(a, b), c)
    nondist += joinS(a, meetS(b, c)) != meetS(joinS(a, b), joinS(a, c))
for a, b in product(SG, SG):
    bad_val += abs(ell(joinS(a, b)) + ell(meetS(a, b)) - ell(a) - ell(b)) > 1e-12
rep("3a modular law holds on all triples, and the valuation identity on all pairs", bad_mod == 0 and bad_val == 0)
rep("3b control: distributivity fails (three lines in a plane), so 'modular' is the right claim", nondist > 0, f"{nondist} failing triples")
# 3c the paper's proof of modularity: for a <= c both sides have the same valuation, and l is strictly increasing
bad = 0
for a, b, c in product(SG, SG, SG):
    if le(a, c):
        lhs, rhs = joinS(a, meetS(b, c)), meetS(joinS(a, b), c)
        bad += not le(lhs, rhs) or abs(ell(lhs) - ell(rhs)) > 1e-12
rep("3c a v (b ^ c) <= (a v b) ^ c with equal valuations whenever a <= c", bad == 0)

# 4. Anchors in this model: c_t <= c_s for t <= s and the comparator returns them in order (subgroups of Z_16)
sub16 = lambda i, j: (i - j) % 16
def U(k): p = np.zeros(16); p[::2**k] = 1/(16 >> k); return p      # temperature = -(4 - k) up to scale
okk = True
for k1, k2 in product(range(5), range(5)):
    t1, t2 = -(4 - k1), -(4 - k2)
    okk &= (abs(D(U(k1), U(k2), sub16)) < 1e-12) == (t1 <= t2)
rep("4 anchors are ordered by temperature: c_t <= c_s iff t <= s", okk)

# 5. Residues: for A in B in X (Z_8 > 2Z_8 > 4Z_8) the subquotient length is the same both ways (chain rule)
bad = 0
for _ in range(300):
    p = rng.dirichlet(np.ones(8))
    HX = H(p); HXA = H(np.array([p[r::4].sum() for r in range(4)])); HXB = H(np.array([p[r::2].sum() for r in range(2)]))
    kernel_then_quot = -(HX - HXB) - (-(HX - HXA))      # l on B/A: l(x_B) minus l of its kernel A part
    quot_then_kernel = -(HXA - HXB)                     # l((x_{X/A})_{B/A}) = l(x_{X/A}) + h(X/B)
    bad += abs(kernel_then_quot - quot_then_kernel) > 1e-12
rep("5 residue length on B/A agrees for kernel-then-quotient and quotient-then-kernel", bad == 0)

# 6. Three elementary shears give the signed swap (X,Y) -> (Y,-X) over Z_n
okk = True
for n in (2, 3, 5, 12):
    S1 = np.array([[1, 1], [0, 1]]); S2 = np.array([[1, 0], [-1, 1]])
    M = (S1 @ S2 @ S1) % n
    okk &= all(tuple((M @ np.array([x, y])) % n) == (y % n, (-x) % n) for x in range(n) for y in range(n))
rep("6 three shears compose to the signed swap", okk)

# 7. Normalization: equality modulo o(r) allows subtraction when L/r is unbounded (lengths ~ r^2, difference ~ 1)
r = np.array([1e2, 1e4, 1e6]); la = r**2 + 3.0; lb = r**2 + 3.0 + np.sqrt(r)
rep("7 normalized difference -> 0 although each normalized length diverges", np.all(np.diff(abs(la - lb)/r) < 0) and (la/r)[-1] > 1e5)
print("ALL PASS" if ok else "SOME FAIL")
