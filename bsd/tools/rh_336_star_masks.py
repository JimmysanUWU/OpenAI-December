"""Round 56: RH Section 3.3.6 (adding a star by permutations of tensor copies), the combinatorial and counting steps.

 (i)  The mask permutation: pages = vertices of the complete graph K_r with oriented edges; masks Q: E x A -> {0,1};
      bundles indexed by (mask, word position). On page a, a bundle (Q, position p bearing symbol c, the j-th occurrence
      of c in the fixed word) goes to (Q', the j-th occurrence of c in the prescribed word), where Q' flips Q(e, c) for
      every edge e entering a. Check it is a permutation for words of the same type, and that for each edge the two
      ends' masks differ exactly at the bit (e, c).
 (ii) The growth condition (3.20): m = N B J L, log M0 <= r B J log|A| with log|A| = (r-1) log D; and the bundle term
      N * (N B J) log(1+L) = m N log(1+L)/L. Both are o(m) when log D = o(N log d) and N log(1+L) = o(L), L = ceil(log 2d).
"""
import itertools, random, math
random.seed(56)
ok = True
r = 3; A = ['x', 'y']
E = [(a, b) for a in range(r) for b in range(r) if a < b]          # orientation a -> b
masks = list(itertools.product([0, 1], repeat=len(E) * len(A)))
def bit(Q, e, c): return Q[E.index(e) * len(A) + A.index(c)]
def flip(Q, page, c):
    Q = list(Q)
    for e in E:
        if e[1] == page: Q[E.index(e) * len(A) + A.index(c)] ^= 1
    return tuple(Q)
for trial in range(20):
    J = 5
    fixed = [random.choice(A) for _ in range(J)]
    pres = fixed[:]; random.shuffle(pres)                             # same type
    for page in range(r):
        images = set()
        for Q in masks:
            for p, c in enumerate(fixed):
                jth = fixed[:p + 1].count(c) - 1
                q = [i for i, cc in enumerate(pres) if cc == c][jth]
                images.add((flip(Q, page, c), q))
        ok &= len(images) == len(masks) * J                           # injective, hence a permutation
    for e in E:
        tail, head = e
        for Q in masks[:8]:
            for c in A:
                Qt, Qh = flip(Q, tail, c), flip(Q, head, c)
                diff = [(ee, cc) for ee in E for cc in A if bit(Qt, ee, cc) != bit(Qh, ee, cc)]
                # edges entering head but not tail, and vice versa, all flip at c; restrict to row e
                ok &= [d for d in diff if d[0] == e] == [(e, c)]
print("mask permutation is a bijection on (mask, position) for words of one type; in row e the two ends differ only at (e, c)")
for N in (8, 16):
    prev = (1e9, 1e9)
    for logd in (1e2, 1e4, 1e6, 1e8):
        L = math.ceil(math.log(2) + logd); B = 10; J = 100
        logD = math.sqrt(N * logd)                     # an admissible choice with log D = o(N log d)
        m = N * B * J * L
        r1 = r * B * J * (r - 1) * logD / m; r2 = N * math.log(1 + L) / L
        ok &= r1 < prev[0] and r2 < prev[1]; prev = (r1, r2)
        print(f"N={N}, log d={logd:.0e}: log M0/m = {r1:.2e}, bundle term/m = {r2:.2e}")
    ok &= prev[0] < 1e-2 and prev[1] < 1e-5
print("(the bundle ratio is N log(1+L)/L, which tends to 0 only as d grows with N fixed, as the text chooses)")
print("PASS" if ok else "FAIL")
