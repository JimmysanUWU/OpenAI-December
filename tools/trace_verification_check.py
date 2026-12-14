#!/usr/bin/env python3
"""Round 39: checks for the verification layer of ATG section
'Reducing compression to exact permutation calls' (modular:lem:speed,
L3857-3990): sorting with tagged permutations, Batcher's bitonic network
with packet-aligned partners, and the offline memory check.
Self-written; reads nothing from the release.

 1. Bitonic network on m = 2^p items with partners i xor 2^j sorts every
    0-1 input (exhaustive, p <= 4) and random integer inputs (p <= 8);
    it has p(p+1)/2 layers = O((log m)^2).
 2. Packet alignment: with packets of t = 2^s records, a partner bit j < s
    stays in the packet; j >= s pairs packet P with P xor 2^(j-s).
    Comparator directions depend only on (layer, index bits), and for
    bits >= s only on (layer, packet index).
 3. Tag forcing: for lists with ties, exactly one tag permutation makes
    the output sorted with ties broken by source position (brute force),
    so each computation path leaves exactly one accepted trace.
 4. Offline memory check: sort records by (address, time), accept iff
    every read equals the previous record's value at that address (or the
    initial value).  All valid traces of random programs are accepted,
    and on every single-value corruption the check agrees with replaying
    the trace in time order.
"""
import itertools, random

ok_all = True
def check(name, cond, info=""):
    global ok_all
    print(("PASS " if cond else "FAIL ") + name + (" " + info if info else ""))
    ok_all &= bool(cond)
random.seed(39)

def bitonic_layers(p):
    layers = []
    for k in range(1, p + 1):          # stage: merge blocks of size 2^k
        for j in range(k - 1, -1, -1):  # partner bit j
            layers.append((k, j))
    return layers

def bitonic_sort(a):
    m = len(a); p = m.bit_length() - 1; a = list(a)
    for k, j in bitonic_layers(p):
        for i in range(m):
            l = i ^ (1 << j)
            if l > i:
                up = ((i >> k) & 1) == 0   # direction from bit k of index
                if (a[i] > a[l]) == up:
                    a[i], a[l] = a[l], a[i]
    return a

bad = 0
for p in range(1, 5):
    for bits in itertools.product([0, 1], repeat=2 ** p):
        if bitonic_sort(bits) != sorted(bits):
            bad += 1
check("1a bitonic network sorts all 0-1 inputs, m <= 16 (0-1 principle)", bad == 0)
bad = 0
for p in range(1, 9):
    for _ in range(50):
        a = [random.randint(0, 20) for _ in range(2 ** p)]
        if bitonic_sort(a) != sorted(a):
            bad += 1
check("1b sorts random integer inputs, m <= 256", bad == 0)
check("1c layer count p(p+1)/2", all(len(bitonic_layers(p)) == p * (p + 1) // 2 for p in range(1, 20)))

bad = 0
for p in range(2, 10):
    for s in range(1, p):
        t = 2 ** s
        for k, j in bitonic_layers(p):
            for i in range(2 ** p):
                l = i ^ (1 << j)
                Pi, Pl = i // t, l // t
                if j < s and Pi != Pl:
                    bad += 1
                if j >= s and Pl != Pi ^ (1 << (j - s)):
                    bad += 1
                if k >= s:
                    # direction bit k is a packet-index bit
                    if ((i >> k) & 1) != ((Pi >> (k - s)) & 1):
                        bad += 1
check("2 partners are in-packet for j < log t, packet-xor for j >= log t; directions from (layer, packet) when k >= log t", bad == 0)

bad = 0; tested = 0
for m in range(1, 8):
    for _ in range(40):
        a = [random.randint(0, 2) for _ in range(m)]
        good = 0
        for sigma in itertools.permutations(range(m)):
            out = [(a[s], s) for s in sigma]
            if all(out[i] < out[i + 1] for i in range(m - 1)):
                good += 1
        tested += 1
        if good != 1:
            bad += 1
check("3 exactly one tag permutation passes the order check with source tie-breaks", bad == 0, f"{tested} lists")

def run_program(nsteps, naddr):
    mem = [0] * naddr; trace = []
    for t in range(nsteps):
        a = random.randrange(naddr)
        if random.random() < 0.5:
            v = random.randint(0, 3); mem[a] = v; trace.append((a, t, 'w', v))
        else:
            trace.append((a, t, 'r', mem[a]))
    return trace

def memcheck(trace):
    recs = sorted(trace, key=lambda r: (r[0], r[1]))
    prev_addr = None; prev_val = 0
    for a, t, op, v in recs:
        if a != prev_addr:
            prev_addr = a; prev_val = 0
        if op == 'r' and v != prev_val:
            return False
        prev_val = v
    return True

def semantic_ok(trace):
    mem = {}
    for a, t, op, v in sorted(trace, key=lambda r: r[1]):
        if op == 'w':
            mem[a] = v
        elif mem.get(a, 0) != v:
            return False
    return True

acc_bad = rej_bad = 0; corruptions = 0
for _ in range(300):
    tr = run_program(random.randint(1, 14), random.randint(1, 4))
    if not memcheck(tr):
        acc_bad += 1
    for idx, (a, t, op, v) in enumerate(tr):
        for nv in range(4):
            if nv == v:
                continue
            tr2 = list(tr); tr2[idx] = (a, t, op, nv)
            corruptions += 1
            if memcheck(tr2) != semantic_ok(tr2):
                rej_bad += 1
check("4a every valid trace accepted", acc_bad == 0)
check("4b memory check agrees with chronological semantics on all single-value corruptions", rej_bad == 0, f"{corruptions} corrupted traces")
print("ALL PASS" if ok_all else "SOME FAIL")
