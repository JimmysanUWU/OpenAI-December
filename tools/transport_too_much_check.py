"""Round 73: can AC Thm H.1 (arithmetic transport, L13949) prove too much at
the level of its statement?

Assertion 2 bounds the limiting squared displacement d(y,gy)^2 of a test g
below by 2 lim H(gE|E)/r, where E reads the digits at positions >= 0 on the
block wires of jointly uniform labels and (gE)(l) = E(g^T l) (L13896).
Assertion 3 gives the block size d0 u log 2 / r, and the size is the squared
distance of the step from cold (L15202). A linear test fixes the cold anchor,
so d(y,gy)^2 <= (2 sqrt(size))^2 = 4 size. A conflict would need
H(gE|E) > 2 d0 u log 2. We compute H(gE|E) exactly on labels in (Z/2^m)^n.

1 Random unimodular tests: H(gE|E) <= H(gE) <= d0 u log 2, so the (H2) lower
  bound is at most 2 size, half the triangle bound. No test makes (H2) exceed
  what the anchors allow.
2 Sharpness: swapping the block wires with cold wires, and the shear
  (block, cold) -> (block, cold + block), both reach H(gE|E) = d0 u log 2. For
  the swap the tensor product metric (thm:cloud-center, L2905) gives
  d(y,gy)^2 = size + size = 2 size exactly, so (H2) is an equality there.
3 Controls: a test that fixes the block labels gives H(gE|E) = 0, as it must,
  since such a g fixes y.
4 The integral-marking remark (L13903-13908): a bounded unimodular change of
  basis on block wires changes the upper-digit reading by bounded ambiguity
  (H(E_B|E) stays bounded as the number of digits grows), while a random change
  of basis at level 2^m does not (H grows linearly). So the paper's insistence on
  integral markings is needed, and is enough.
"""
import math, itertools
import numpy as np

rng = np.random.default_rng(73)
ok = True
def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)

def cond_entropy(gT, n, m, d0, u):
    """H(gE|E) for uniform labels l in (Z/2^m)^n; E = top u bits of l[:d0]; gE = same of gT l."""
    N = 2**m
    joint = {}
    for l in itertools.product(range(N), repeat=n):
        l = np.array(l)
        E = tuple(int(x) >> (m - u) for x in l[:d0])
        gl = (gT @ l) % N
        gE = tuple(int(x) >> (m - u) for x in gl[:d0])
        joint[(E, gE)] = joint.get((E, gE), 0) + 1
    tot = N**n
    pE = {}
    for (E, gE), c in joint.items():
        pE[E] = pE.get(E, 0) + c
    H = 0.0
    for (E, gE), c in joint.items():
        H -= c/tot*math.log(c/pE[E])
    return H

def rand_unimodular(n, N):
    while True:
        A = rng.integers(0, N, size=(n, n))
        if int(round(np.linalg.det(A))) % 2 == 1:
            return A

c1 = True; worst = 0.0
for _ in range(300):
    n = int(rng.integers(2, 4)); m = int(rng.integers(2, 5)) if n == 2 else int(rng.integers(2, 4))
    d0 = int(rng.integers(1, n)); u = int(rng.integers(1, m + 1))
    g = rand_unimodular(n, 2**m)
    H = cond_entropy(g.T % 2**m, n, m, d0, u)
    cap = d0*u*math.log(2)
    worst = max(worst, H/cap)
    c1 &= H <= cap + 1e-9
check(f"1 H(gE|E) <= d0 u log 2 for 300 random unimodular tests (largest ratio {worst:.3f}), so (H2) gives at most 2 size, half the anchor bound 4 size", c1)

c2 = True
for (n, m, d0, u) in ((2, 4, 1, 2), (2, 4, 1, 4), (3, 3, 1, 2), (4, 2, 2, 2), (4, 3, 2, 1)):
    N = 2**m
    # swap block wires (first d0) with the next d0 cold wires
    P = np.eye(n, dtype=int)
    for i in range(d0):
        P[[i, d0 + i]] = P[[d0 + i, i]]
    Hs = cond_entropy(P.T, n, m, d0, u)
    # shear (y, c) -> (y, c + y) on labels: g^T adds the cold label to the block label
    S = np.eye(n, dtype=int)
    for i in range(d0):
        S[d0 + i, i] = 1          # g: cold_i += block_i, so g^T: block_i += cold_i
    Hsh = cond_entropy(S.T, n, m, d0, u)
    cap = d0*u*math.log(2)
    c2 &= abs(Hs - cap) < 1e-9 and abs(Hsh - cap) < 1e-9
check("2 the swap with cold wires and the shear into cold wires attain H(gE|E) = d0 u log 2 exactly (5 shapes); with the product metric the swap moves y by 2 size, so (H2) is an equality there", c2)

c3 = True
for (n, m, d0, u) in ((2, 4, 1, 2), (3, 3, 1, 2), (3, 3, 2, 3)):
    N = 2**m
    G = np.eye(n, dtype=int)
    G[:d0, d0:] = 0
    G[d0:, :] = rng.integers(0, N, size=(n - d0, n))
    for i in range(d0, n):
        G[i, i] = 1 + 2*int(rng.integers(0, N//2))      # odd diagonal, block-triangular: unimodular
    # G is g^T; its block rows are the identity, so (gE)(l) = E(l)
    c3 &= abs(cond_entropy(G % N, n, m, d0, u)) < 1e-12
check("3 control: tests whose transposed action fixes the block coordinates give H(gE|E) = 0", c3)

def reading_entropy(B, m, u):
    """H(E_B | E) for l uniform in (Z/2^m)^2, E = top u bits of l, E_B = top u bits of B l."""
    N = 2**m
    joint = {}; pE = {}
    for a in range(N):
        for b in range(N):
            l = np.array([a, b])
            E = (a >> (m-u), b >> (m-u))
            v = (B @ l) % N
            EB = (int(v[0]) >> (m-u), int(v[1]) >> (m-u))
            joint[(E, EB)] = joint.get((E, EB), 0) + 1
            pE[E] = pE.get(E, 0) + 1
    tot = N*N
    return -sum(c/tot*math.log(c/pE[E]) for (E, EB), c in joint.items())

Bint = np.array([[2, 1], [1, 1]])        # integral, det 1
bounded, general = [], []
for m in (4, 5, 6, 7, 8):
    u = m // 2
    bounded.append(reading_entropy(Bint, m, u))
    Hs = []
    for _ in range(3):
        R = rand_unimodular(2, 2**m) % 2**m
        Hs.append(reading_entropy(R, m, u))
    general.append(float(np.mean(Hs)))
print("  integral B:", [round(x, 3) for x in bounded])
print("  random B mod 2^m:", [round(x, 3) for x in general])
c4 = max(bounded) <= math.log(9) and max(bounded) - min(bounded) < 0.3 and general[-1] > general[0] + 1.5 and general[-1] > 3*max(bounded)
check("4 integral markings: a fixed unimodular integer change of basis keeps H(E_B|E) bounded as digits grow; a random change of basis mod 2^m makes it grow", c4)

print("ALL PASS" if ok else "SOME FAIL")
