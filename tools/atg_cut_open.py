#!/usr/bin/env python3
"""Finite negative controls for ATG §§13–15. No source code from the release.
Run with python3 tools/atg_cut_open.py. The sizes are toys, not asymptotic tests.
"""
from collections import Counter
from itertools import permutations, product
from math import factorial


def bits(n):
    return product((0, 1), repeat=n)


def check(test, msg):
    if not test:
        raise AssertionError(msg)


def tag(data, output, addresses, flag=1):
    if not flag:
        return (data == output == (0,) * len(data)
                and addresses == tuple(range(len(data))))
    return (sorted(addresses) == list(range(len(data)))
            and output == tuple(data[i] for i in addresses))


def memory():
    # One address, step zero writes x, step one reports a read y.
    # Chronological instruction checks allow either read value. In the
    # sorted scan the first record must write and the second read it.
    counts = Counter()
    sample = None
    for x, y in bits(2):
        trace = ((0, x), (1, y))
        for a in bits(2):
            for t0, v0, t1, v1 in bits(4):
                out = ((t0, v0), (t1, v1))
                if (t0, t1) != (0, 1) or v0 != v1:
                    continue
                ok = tag(trace, out, a)
                for cut in (False, True):
                    if cut or ok:
                        counts[cut, x, y] += 1
                        if cut and y != x and a == (0, 1):
                            sample = (trace, a, out)
    for x, y in bits(2):
        check(counts[False, x, y] == int(x == y), "wrong exact multiplicity")
        check(counts[True, x, y] == 8, "cut count missed a free bit")
    check(sample is not None, "expected a forged read")
    print("Memory verifier: 2 exact, 32 after cut, 16 with a false read")
    print("One forgery (trace, addresses, claimed sorted rows)", sample)


def flags():
    # Each of two physical children has two input bits, two output bits,
    # two address bits and one flag. The announced active count is one.
    # Count all port assignments with each subset of the calls removed.
    table = Counter()
    for ports in bits(7):
        data, out, a, f = ports[:2], ports[2:4], ports[4:6], ports[-1]
        table[f, False] += tag(data, out, a, f)
        table[f, True] += 1
    totals = []
    for c0, c1 in bits(2):
        n = sum(table[f, c0] * table[1-f, c1] for f in (0, 1))
        totals.append(n)
    check(totals == [16, 576, 576, 8192], "wrong cut count")
    # Removing the count test frees an illegal branch with both enabled.
    illegal = table[1, True] ** 2
    check(illegal == 4096, "expected an invalid count after detaching test")
    print("Two switches, cut subsets 00, 01, 10, 11:", totals)
    print("Both active if count check removed:", illegal)


def reverse_padding():
    # Source positions from a realignment scan are already assigned.
    # Even for identical dummy words there must be a unique completion.
    total = 0
    for n in (2, 4, 8):
        for k in range(n + 1):
            for chosen in permutations(range(n), k):
                holes = sorted(set(range(n)) - set(chosen))
                source = tuple(int(i in chosen) for i in range(n))
                out = (1,) * k + (0,) * (n-k)
                valid = ordered = 0
                for p in permutations(holes):
                    if tag(source, out, chosen + p):
                        valid += 1
                        ordered += int(list(p) == holes)
                check(valid == factorial(n-k) and ordered == 1, "reverse padding")
                total += 1
    print("Reverse gap insertions:", total, "unique with the suffix test")
    print("8 slots, 3 prescribed: 120 extensions without suffix ordering")


def wide_chain():
    # Fix a source and enumerate actual internal bits, not just inputs.
    # At each link there is one AND and one XOR with a fixed control.
    # The second variant hides an extra free bit under a zero mask.
    for depth in range(1, 8):
        for x, control in bits(2):
            n = 0
            for assignment in bits(2*depth):
                state = x
                for a, b in zip(assignment[::2], assignment[1::2]):
                    if a != (state & control) or b != (a ^ control):
                        break
                    state = b
                else:
                    n += 1
            check(n == 1, "deterministic chain not functional")
        # The mask outputs all vanish independently of their inputs.
        leaked = sum(all((b & 0) == 0 for b in hidden) for hidden in bits(depth))
        check(leaked == 2**depth, "missed hidden assignments")
    print("Deterministic residual: 1 extension. Seven masked guesses: 128")


def controller():
    # Different old pairs can request equal pins. Two bits pass as
    # messages, one from a worker to itself. A third bit pads each copy.
    old = [(d, tag_bit, d ^ tag_bit) for d, tag_bit in bits(2)]
    # Two active data bits and one zero pad per endpoint.
    endpoint = [(a, b) for a in bits(3) for b in bits(3)
                if a[:2] == b[:2] and a[-1] == b[-1] == 0]
    check(len(endpoint) == 4, "copy equality or pad")
    for table in product((-1, 0, 1), repeat=8):
        def evaluate(pin, w):
            return table[4*pin + 2*w[0] + w[1]]
        direct = sum(evaluate(p, w) for _, _, p in old for w in bits(2))
        compiled = sum(evaluate(d ^ tag_bit, a)
                       for d, tag_bit in bits(2) for a, _ in endpoint)
        check(direct == compiled, "side trace failed to preserve signed weight")
    # Two coincident old pairs per pin. A second untested pad bit would
    # double each count. Identifying equal pins would halve it.
    check(len(old) * len(endpoint) == 16, "wrong multiplicity")
    print("Controller: 6561 signed tables. All-ones sum 16, deduplicated 8")


if __name__ == "__main__":
    memory()
    flags()
    reverse_padding()
    wide_chain()
    controller()
