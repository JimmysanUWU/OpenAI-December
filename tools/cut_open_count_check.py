"""Round 77: brute-force count of nonzero assignments in cut-open circuits,
the step behind ATG lem:routing's bound 2^{BmR} (L4415, L4766-4776) and the
truncation's precision-free path bound (L4653-4664, L4995-5002).

The paper's argument: after all calls are cut and their incidences and the
external ports are freed, every local factor lies in {0, 1, -1}; given the freely
guessed buffer bits and control bits, processing, checking and replication are
deterministic; decoding a precision-dependent table adds gates but no
nondeterministic choices; invalid settings are rejected and unused bits zeroed;
identifying ports only decreases the count. So the count is at most 2^(free bits),
whatever the precision.

Here every assignment of every wire is enumerated (no reasoning about the
circuit is used to count). Gates are tensors with entries in {0, 1, -1}:
functional gates (support = graph of a function, random signs), copies (fan-out),
checks (support a subset of inputs, output-free), zeroing of unused bits.

1 Acyclic circuits of functional gates, copies and checks with f free inputs:
  sum of |weights| over all wire assignments <= 2^f for every size, and equals
  the number of inputs that pass all checks. Circuit size grows (the stand-in
  for precision-dependent decoding) and the bound does not move.
2 Identifying two ports (an equality constraint) never increases the count.
3 Controls, each of which breaks one hypothesis the paper states:
  a a gate whose support is not a function (a nondeterministic choice): count
    grows with the number of such gates;
  b an unused bit left free instead of zeroed: count doubles per bit;
  c a feedback loop of copies (not a circuit): extra assignments with no free
    input;
  d a false trace: freeing t trace bits that a cut call used to force multiplies
    the count by up to 2^t, which is why the paper charges every trace bit to the
    o(mR) term.
"""
import itertools
import numpy as np
rng = np.random.default_rng(77)
ok = True
def check(name, c):
    global ok
    ok &= bool(c); print(("PASS " if c else "FAIL ") + name)

def count(n_wires, gates):
    """gates: list of (wires tuple, table dict assignment->weight in {+-1}); entries not in table are 0.
    Returns sum over all 2^n_wires assignments of |product of gate entries| by full enumeration."""
    A = ((np.arange(2**n_wires)[:, None] >> np.arange(n_wires)) & 1).astype(np.int64)
    w = np.ones(2**n_wires, dtype=np.int64)
    for wires, table in gates:
        idx = np.zeros(2**n_wires, dtype=np.int64)
        for j, x in enumerate(wires):
            idx |= A[:, x] << j
        lut = np.zeros(2**len(wires), dtype=np.int64)
        for key, val in table.items():
            lut[sum(b << j for j, b in enumerate(key))] = val
        w *= lut[idx]
    return int(np.abs(w).sum()), w

def functional(fn, nin):
    return {tuple(list(x) + [fn(*x)]): int(rng.choice([-1, 1])) for x in itertools.product((0, 1), repeat=nin)}

def random_circuit(f, n_gates, n_checks, nondet=0, unused=0, loop=False):
    wires = list(range(f)); n = f; gates = []
    for g in range(n_gates):
        kind = rng.random()
        if kind < 0.3:                         # copy: one wire in, two out
            a = int(rng.choice(wires)); b, c = n, n + 1; n += 2
            gates.append(((a, b, c), {(x, x, x): 1 for x in (0, 1)}))
            wires += [b, c]
        else:                                  # 2-in 1-out functional gate with random truth table
            a, b = rng.choice(wires, 2, replace=len(wires) < 2)
            tt = rng.integers(0, 2, 4)
            out = n; n += 1
            gates.append(((int(a), int(b), out), functional(lambda x, y, tt=tt: int(tt[2*x + y]), 2)))
            wires.append(out)
    for _ in range(nondet):                    # control a: output not determined by inputs
        a = int(rng.choice(wires)); out = n; n += 1
        gates.append(((a, out), {(x, y): 1 for x in (0, 1) for y in (0, 1)}))
        wires.append(out)
    for _ in range(unused):                    # control b: a bit nobody constrains
        n += 1
    for _ in range(n_checks):                  # checks: accept a subset of pairs
        a, b = rng.choice(wires, 2, replace=False)
        acc = [k for k in itertools.product((0, 1), repeat=2) if rng.random() < 0.75] or [(0, 0)]
        gates.append(((int(a), int(b)), {k: 1 for k in acc}))
    if loop:                                   # control c: ring of copies with no input
        r = [n, n + 1, n + 2]; n += 3
        gates.append(((r[0], r[1]), {(0, 0): 1, (1, 1): 1}))
        gates.append(((r[1], r[2]), {(0, 0): 1, (1, 1): 1}))
        gates.append(((r[2], r[0]), {(0, 0): 1, (1, 1): 1}))
    return n, gates

# 1 and 2
c1 = c2 = True; seen = []
for trial in range(120):
    f = int(rng.integers(2, 5)); size = int(rng.integers(2, 12))
    n, gates = random_circuit(f, size, int(rng.integers(0, 4)))
    if n > 20:
        continue
    tot, w = count(n, gates)
    # inputs passing checks, by running the circuit forward (an independent count)
    passing = 0
    for x in itertools.product((0, 1), repeat=f):
        val = dict(enumerate(x)); good = True
        for wires_, table in gates:
            known = [v for v in wires_ if v in val]
            if len(known) == len(wires_):
                good &= tuple(val[v] for v in wires_) in table
            else:
                outs = [k for k in table if all(k[i] == val[v] for i, v in enumerate(wires_) if v in val)]
                assert len(outs) == 1
                for i, v in enumerate(wires_):
                    val[v] = outs[0][i]
        passing += good
    c1 &= tot <= 2**f and tot == passing
    seen.append((n, tot <= 2**f))
    # identification of two random wires
    a, b = rng.choice(n, 2, replace=False)
    tot2, _ = count(n, gates + [((int(a), int(b)), {(0, 0): 1, (1, 1): 1})])
    c2 &= tot2 <= tot
sizes = sorted({s for s, _ in seen})
check(f"1 {len(seen)} random acyclic circuits with {sizes[0]} to {sizes[-1]} wires, enumerated in full: count <= 2^(free inputs) every time, and equal to the number of inputs that pass all checks when the circuit is run forward", c1 and len(seen) > 80)
check("2 identifying two ports never increases the count", c2)

# fixed f, growing size: count stays <= 2^f (no checks, so exactly 2^f)
f = 3; vals = []
for size in (2, 5, 8, 11, 14):
    n, gates = random_circuit(f, size, 0)
    if n <= 22:
        vals.append(count(n, gates)[0])
check(f"1b with no checks the count is exactly 2^3 = 8 at every size {vals}, so decoding gates add no choices", all(v == 8 for v in vals))

# controls
f = 3
base_n, base = random_circuit(f, 6, 0)
ca = []
for k in (1, 2, 3):
    n, g = random_circuit(f, 6, 0, nondet=k)
    ca.append(count(n, g)[0])
check(f"3a control: nondeterministic gates make the count grow ({ca} for 1, 2, 3 such gates)", ca[0] > 8 and ca[1] > ca[0] and ca[2] > ca[1])
cb = [count(*random_circuit(f, 6, 0, unused=k))[0] for k in (0, 1, 2)]
check(f"3b control: unused bits left free double the count each ({cb})", cb == [8, 16, 32])
cc = count(*random_circuit(f, 6, 0, loop=True))[0]
check(f"3c control: a feedback ring of copies adds assignments with no free input ({cc} > 8)", cc == 16)
# 3d false trace: a cut call used to force t trace bits as functions of inputs; freed, they become free
f = 3; t_vals = []
for t in (0, 1, 2, 3):
    n, g = random_circuit(f, 4, 0)
    n_total = n + t           # t trace bits that only a (cut) call would have tied to the data
    t_vals.append(count(n_total, g)[0])
check(f"3d control: t freed trace bits multiply the count by 2^t ({t_vals}), so every trace bit must be charged, as the paper does", t_vals == [8, 16, 32, 64])
print("ALL PASS" if ok else "SOME FAIL")
