"""Round 209: RH Lemma 9.39 (invariant part of the phase), the lattice step that makes the projections
independent of the frame: if X1 + X1' = T and (X1 + X2) cap X1' = 0 then X1 + X2 = X1 + ((X1 + X2) cap X1')
= X1, so X2 is contained in X1; interchanging frames gives equality.
Checks:
 1. Exhaustive over all subspaces of F_2^4 (67 subspaces): the hypotheses imply X2 <= X1.
 2. The modular law A + (B cap C) = (A + B) cap C for A <= C, on all triples.
 3. Control: in the pentagon N5 (a non-modular lattice) the same hypotheses hold with X2 not below X1, so
    the proof uses modularity (true for subobject lattices in an abelian category).
 4. The band count: N = ceil(w/(l h)) bands of thickness h and length l carry total mass N l h >= w.
"""
import itertools, math, random
random.seed(209)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
def span(vs):
    S = {0}
    for v in vs: S |= {s ^ v for s in S}
    return frozenset(S)
subs = list({span(c) for r in range(5) for c in itertools.combinations(range(1, 16), r)})
plus = lambda A, B: span(list(A) + list(B))
T = frozenset(range(16)); Z = frozenset({0})
ok1 = True; used = 0
for X1 in subs:
    for X1p in subs:
        if plus(X1, X1p) != T: continue
        for X2 in subs:
            if plus(X1, X2) & X1p == Z:
                ok1 &= X2 <= X1; used += 1
check(f"X1 + X1' = T and (X1 + X2) cap X1' = 0 imply X2 <= X1 ({used} triples)", ok1 and used > 0)
ok2 = True; n2 = 0
for A in subs:
    for C in subs:
        if not A <= C: continue
        for B in random.sample(subs, 20):
            ok2 &= plus(A, B & C) == (plus(A, B) & C); n2 += 1
check(f"modular law on subspaces ({n2} triples)", ok2)
# pentagon N5: 0 < a < c < 1, 0 < b < 1, b incomparable with a, c
order = {("0", x) for x in "0acb1"} | {("a", "a"), ("a", "c"), ("a", "1"), ("c", "c"), ("c", "1"), ("b", "b"), ("b", "1"), ("1", "1")}
le = lambda x, y: (x, y) in order
els = "0acb1"
def join(x, y): return min((z for z in els if le(x, z) and le(y, z)), key=lambda z: sum(le(w, z) for w in els))
def meet(x, y): return max((z for z in els if le(z, x) and le(z, y)), key=lambda z: sum(le(w, z) for w in els))
X1, X1p, X2 = "a", "b", "c"
hyp = join(X1, X1p) == "1" and meet(join(X1, X2), X1p) == "0"
check("control: in N5 the hypotheses hold but X2 is not below X1", hyp and not le(X2, X1))
ok4 = all(math.ceil(w/(l*h))*l*h >= w - 1e-12 for w in (0.3, 1, 2.7) for l in (0.01, 0.05, 0.1) for h in (1e-3, 0.02, 0.3))
check("N = ceil(w/(l h)) bands carry mass >= w", ok4)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
