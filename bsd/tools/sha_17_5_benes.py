"""Round 186: Sha Thm 17.5, existence proof: "every permutation is a product of O(k) layers of swaps
of lanes differing only in one bit" (the Benes construction, by alternating edge colouring of the
degree-two bipartite multigraph on pairs), and the bit-order independence it relies on.
Checks:
 1. The recursive construction described in the proof, implemented as stated (pair inputs and
    outputs along the top bit, colour edges alternately around each cycle, one swap layer on each
    side, recurse on the two halves with k-1 bits), reproduces every random permutation of 2^k
    lanes for k = 1..7, with exactly 2k-1 layers, each a set of swaps along a single bit.
 2. Exhaustive for k = 1, 2, 3 (all 2, 24, 40320 permutations).
 3. Bit-order independence of the binary splitting tree: packing a list of lane values by
    splitting along bits in any order gives the same root (modelled by the lane-weighted mean,
    which is what the length formula says), and swapping lanes differing in one bit is an
    automorphism of the splitting at that bit.
 Control: 2k-2 layers do not reach every permutation (breadth-first search, k = 2, 3).
"""
import itertools, random, math
random.seed(186)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1

def benes(perm, bits):
    """perm: list, output position perm[i] for input i, on lanes indexed 0..2^k-1 by `bits`
    (list of bit positions, most significant first). Returns a list of layers; each layer is
    (bit, set of lane indices whose partner across `bit` is swapped)."""
    n = len(perm)
    if n == 1: return []
    b = bits[0]
    if n == 2:
        return [(b, {i for i in range(2) if perm[i] != i})] if perm != list(range(2)) else [(b, set())]
    # lanes are labelled 0..n-1; partner of i across the top bit is i ^ (n//2)
    h = n//2
    inv = [0]*n
    for i, o in enumerate(perm): inv[o] = i
    colour = [None]*n      # colour of the edge from input i: 0 -> upper subnetwork, 1 -> lower
    for start in range(n):
        if colour[start] is not None: continue
        i, c = start, 0
        while colour[i] is None:
            colour[i] = c
            o = perm[i]                 # its output; the partner output must get the other colour
            o2 = o ^ h; i2 = inv[o2]
            colour[i2] = 1 - c
            i = i2 ^ h                  # the input partner of i2 must get colour c again
    # input layer: swap pair (j, j^h) when lane j (< h) must go to the lower half
    in_swap = {j for j in range(h) if colour[j] == 1}
    in_swap |= {j ^ h for j in in_swap}
    # after the input layer, input i sits at lane i' = i or i^h; upper half gets colour 0
    pos = {}
    for i in range(n):
        lane = i ^ h if i in in_swap else i
        pos[i] = lane
    sub = [[None]*h, [None]*h]
    out_swap = set()
    for i in range(n):
        c = colour[i]; lane = pos[i]; o = perm[i]
        # output o is reached from the subnetwork c at position o mod h, then possibly swapped
        target = o % h
        sub[c][lane % h] = target
        if (o >= h) != (c == 1): out_swap |= {o % h, (o % h) ^ h}
    layers = [(b, in_swap)]
    up = benes(sub[0], bits[1:]); lo = benes(sub[1], bits[1:])
    # merge the two subnetworks layer by layer (they act on disjoint halves)
    for (b1, s1), (b2, s2) in zip(up, lo):
        layers.append((b1, s1 | {x + h for x in s2}))
    layers.append((b, out_swap))
    return layers

def apply(layers, n):
    lanes = list(range(n))        # lanes[position] = input currently there
    for b, S in layers:
        new = lanes[:]
        for pos_ in S:
            partner = pos_ ^ (1 << b)
            new[partner] = lanes[pos_]
        lanes = new
    out = [None]*n
    for p_, inp in enumerate(lanes): out[inp] = p_
    return out

ok1 = True; okl = True
for k in range(1, 8):
    n = 2**k; bits = list(range(k - 1, -1, -1))
    for _ in range(200 if k > 3 else 0):
        perm = list(range(n)); random.shuffle(perm)
        L = benes(perm, bits)
        ok1 &= apply(L, n) == perm
        okl &= len(L) == 2*k - 1 and all(all((x ^ (1 << b)) in S for x in S) for b, S in L)
check("random permutations, k = 4..7: Benes layers reproduce them", ok1)
check("exactly 2k-1 layers, each a set of swaps along one bit", okl)
ok2 = True
for k in (1, 2, 3):
    n = 2**k; bits = list(range(k - 1, -1, -1))
    for perm in itertools.permutations(range(n)):
        perm = list(perm); L = benes(perm, bits)
        ok2 &= apply(L, n) == perm and len(L) == 2*k - 1
check("exhaustive k = 1, 2, 3 (2, 24, 40320 permutations)", ok2)

# 3. bit-order independence of the binary splitting (length formula = lane-weighted mean)
ok3 = True
for _ in range(200):
    k = random.randint(1, 5); n = 2**k
    vals = [random.random() for _ in range(n)]
    def pack(lanes, order):
        if len(order) == 0: return vals[lanes[0]]
        b = order[0]
        a0 = [l for l in lanes if not (l >> b) & 1]; a1 = [l for l in lanes if (l >> b) & 1]
        return (pack(a0, order[1:]) + pack(a1, order[1:]))/2
    o1 = list(range(k)); o2 = o1[:]; random.shuffle(o2)
    r1, r2 = pack(list(range(n)), o1), pack(list(range(n)), o2)
    ok3 &= abs(r1 - r2) < 1e-12 and abs(r1 - sum(vals)/n) < 1e-12
    b = random.randrange(k)
    swapped = [vals[l ^ (1 << b)] for l in range(n)]
    vals_backup = vals; vals = swapped
    ok3 &= abs(pack(list(range(n)), o1) - r1) < 1e-12
    vals = vals_backup
check("splitting order does not change the packed root; one-bit swaps preserve it", ok3)
# control: fewer layers do not suffice (breadth-first search over layers of one-bit swaps)
def reach(k, depth):
    n = 2**k; moves = []
    for b in range(k):
        pairs = [x for x in range(n) if not (x >> b) & 1]
        for m in range(2**len(pairs)):
            S = set()
            for i, x in enumerate(pairs):
                if (m >> i) & 1: S |= {x, x ^ (1 << b)}
            moves.append((b, S))
    frontier = {tuple(range(n))}; seen = set(frontier)
    for _ in range(depth):
        nxt = set()
        for lanes in frontier:
            for b, S in moves:
                new = list(lanes)
                for p_ in S: new[p_ ^ (1 << b)] = lanes[p_]
                t = tuple(new)
                if t not in seen: seen.add(t); nxt.add(t)
        frontier = nxt
    return len(seen)
r2, r3 = reach(2, 2), reach(3, 4)
check("control: 2k-2 layers miss permutations (k = 2: 2 layers, k = 3: 4 layers)",
      r2 < 24 and r3 < 40320, f"{r2}/24, {r3}/40320")
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
