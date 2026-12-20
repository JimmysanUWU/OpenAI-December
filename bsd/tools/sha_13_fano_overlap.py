"""Round 190: Sha §13.2.5, "Overlap forced by the Fano plane". The contradiction is the classical
fact that the Fano plane has no linear realization when 2 is invertible.
Checks:
 1. Over F_p, p = 2, 3, 5, 7: search all assignments of points of P^2(F_p) to the 7 nonzero vectors of
    F_2^3 with the three coordinate vectors independent (normalized to the standard basis) and every
    Fano line (u, v, u+v) collinear. A realization exists for p = 2 only (control: 2 not invertible).
 2. The paper's diagonal argument: with the coordinate objects identified through the cut of 111,
    the cuts of 110, 101, 011 are the pair diagonals; the map (x,y,z) -> x + y - z kills the 101 and
    011 diagonals and doubles the 110 diagonal, so 110 in 101 + 011 forces 2a = 0. Checked
    symbolically, and the incidence 110 subset 101 + 011 holds over F_2 but fails over Q.
 3. The additivity C_{U+V} = C_U + C_V (U cap V = 0) of the span assignment over F_2, for all pairs of
    independent subspaces of F_2^3.
"""
import itertools
import sympy as sp
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1

nonzero = [v for v in itertools.product(range(2), repeat=3) if any(v)]
lines = set()
for u in nonzero:
    for v in nonzero:
        if u < v:
            w = tuple((a + b) % 2 for a, b in zip(u, v))
            lines.add(tuple(sorted([u, v, w])))
lines = sorted(lines)
check("the Fano plane has 7 lines", len(lines) == 7)

def det3(a, b, c, p):
    return (a[0]*(b[1]*c[2] - b[2]*c[1]) - a[1]*(b[0]*c[2] - b[2]*c[0]) + a[2]*(b[0]*c[1] - b[1]*c[0])) % p
def proj_points(p):
    pts = []
    for v in itertools.product(range(p), repeat=3):
        if not any(v): continue
        f = next(x for x in v if x)                       # normalize: first nonzero entry 1
        inv = pow(f, p - 2, p)
        w = tuple(x*inv % p for x in v)
        if w not in pts: pts.append(w)
    return pts
found = {}
for p in (2, 3, 5, 7):
    pts = proj_points(p)
    basis = {(1, 0, 0): (1, 0, 0), (0, 1, 0): (0, 1, 0), (0, 0, 1): (0, 0, 1)}
    rest = [v for v in nonzero if v not in basis]
    count = 0
    for choice in itertools.product(pts, repeat=len(rest)):
        a = dict(basis); a.update(zip(rest, choice))
        if all(det3(a[x], a[y], a[z], p) == 0 for x, y, z in lines):
            # points must be distinct (a realization of the plane, not a degenerate one)
            if len(set(a.values())) == 7: count += 1
    found[p] = count
check("realization over F_2 exists", found[2] > 0, f"{found[2]}")
check("no realization over F_3, F_5, F_7 (2 invertible)", all(found[p] == 0 for p in (3, 5, 7)),
      str({p: found[p] for p in (3, 5, 7)}))

a = sp.symbols('a')
phi = lambda v: v[0] + v[1] - v[2]
d110, d101, d011 = (a, a, 0), (a, 0, a), (0, a, a)
check("x + y - z kills the 101 and 011 diagonals and doubles 110",
      phi(d101) == 0 and phi(d011) == 0 and sp.simplify(phi(d110) - 2*a) == 0)
M = sp.Matrix([[1, 0], [0, 1], [1, 1]])   # columns: generators (1,0,1), (0,1,1) of the 101 and 011 diagonals
v = sp.Matrix([1, 1, 0])
inQ = sp.Matrix.hstack(M, v).rank() == M.rank()
# over F_2: (1,0,1) + (0,1,1) = (1,1,0)
inF2 = tuple((x + y) % 2 for x, y in zip((1, 0, 1), (0, 1, 1))) == (1, 1, 0)
check("110 diagonal lies in 101 + 011 over F_2 but not over Q", inF2 and not inQ)

def span(vs):
    S = {(0, 0, 0)}
    for v in vs: S |= {tuple((x + y) % 2 for x, y in zip(s, v)) for s in S}
    return frozenset(S)
subs = {span(c) for r in range(4) for c in itertools.combinations(nonzero, r)}
ok3 = True; npairs = 0
for U in subs:
    for V in subs:
        if U & V == {(0, 0, 0)}:
            ok3 &= len(span(list(U) + list(V))) == len(U)*len(V); npairs += 1
check(f"C_(U+V) = C_U + C_V for independent U, V ({npairs} pairs)", ok3)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
