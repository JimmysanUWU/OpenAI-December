"""Round 60: the Gaussian cut formula (ATG thm:code-cut) against the readable
label corollary (ATG cor:partial-label-entropy, eq:read-copy and
eq:read-entropy), which holds in every spectral space and is not implied by
rank monotonicity alone.

For a code C with a label lambda: C -> Z_q read at every point of A
(lambda(c) = c_j mod q for each j in A), kernel C0 and copies at a set B:
  (lower)  H(T_C) >= delta(A) log q' + H(T_C0)          (eq:read-entropy, cosets equal)
  (upper)  H(T_C^+_B) <= H(T_C) + (delta(A u B) - delta(A)) log q'   (eq:read-copy)
with q' = |lambda(C)|.  The cut formula is a Gaussian average over
directions of I_g = integral of log2 r(cut) over thresholds, and delta = W
is the average of the projected range.  We test both inequalities
direction by direction (stronger than on average), on random codes, labels
and planar placements of 4 to 6 points, and record how often they are tight.
A control: dropping the label agreement (a label not readable on A) breaks
the lower bound.
"""
import numpy as np, itertools
rng = np.random.default_rng(60)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

def span_code(gens, mods):
    C = {tuple(0 for _ in mods)}; fr = list(C)
    while fr:
        new = []
        for c in fr:
            for g in gens:
                d = tuple((a+b) % m for a, b, m in zip(c, g, mods))
                if d not in C: C.add(d); new.append(d)
        fr = new
    return C
def r(C, S, n):
    Sc = [j for j in range(n) if j not in S]
    return len({tuple(c[j] for j in S) for c in C})*len({tuple(c[j] for j in Sc) for c in C})//len(C)
def I_dir(C, X, g):
    """integral over thresholds of log2 r({j: g.x_j > t})"""
    n = len(X); pr = X @ g; order = np.argsort(-pr)
    tot = 0.0
    for k in range(1, n):
        S = sorted(order[:k].tolist()); gap = pr[order[k-1]] - pr[order[k]]
        if gap > 0: tot += gap*np.log2(r(C, S, n))
    return tot
def rng_dir(X, idx, g):
    if not idx: return 0.0
    p = X[idx] @ g; return p.max() - p.min()

lower_ok = upper_ok = True; tight_lo = tight_up = 0; tests = 0; control_broke = 0
for trial in range(120):
    n = int(rng.integers(4, 7)); q = int(rng.choice([2, 3]))
    mods = [q*int(rng.integers(1, 3)) for _ in range(n)]
    A = sorted(rng.choice(n, size=int(rng.integers(2, n)), replace=False).tolist())
    gens = [tuple(int(rng.integers(0, m)) for m in mods) for _ in range(int(rng.integers(2, 5)))]
    # force label agreement on A: adjust each generator so g_j = g_{A0} mod q for j in A
    G2 = []
    for gg in gens:
        gg = list(gg); base = gg[A[0]] % q
        for j in A[1:]: gg[j] = (gg[j] - gg[j] % q + base) % mods[j]
        G2.append(tuple(gg))
    C = span_code(G2, mods)
    lab = {c: c[A[0]] % q for c in C}
    assert all(c[j] % q == lab[c] for c in C for j in A)
    qp = len(set(lab.values()))
    if qp == 1: continue
    C0 = {c for c in C if lab[c] == 0}
    B = [j for j in range(n) if j not in A][:2]
    # C^+_B: append label copies as new coordinates placed at the points of B
    Cplus = {c + tuple(lab[c] for _ in B) for c in C}
    X = rng.normal(size=(n, 2))
    Xplus = np.vstack([X, X[B]]) if B else X
    for _ in range(40):
        g = rng.normal(size=2); tests += 1
        lo = I_dir(C, X, g) - I_dir(C0, X, g) - rng_dir(X, A, g)*np.log2(qp)
        lower_ok &= lo >= -1e-9; tight_lo += abs(lo) < 1e-9
        if B:
            up = I_dir(Cplus, Xplus, g) - I_dir(C, X, g) - (rng_dir(X, A+B, g) - rng_dir(X, A, g))*np.log2(qp)
            upper_ok &= up <= 1e-9; tight_up += abs(up) < 1e-9
    # control: a "label" c_{A0} mod q that is NOT read consistently at the other A points
    G3 = [tuple(int(rng.integers(0, m)) for m in mods) for _ in range(3)]
    D = span_code(G3, mods)
    if len({c[A[0]] % q for c in D}) > 1 and any(c[A[0]] % q != c[A[1]] % q for c in D):
        D0 = {c for c in D if c[A[0]] % q == 0}; qd = len({c[A[0]] % q for c in D})
        worst = min(I_dir(D, X, g) - I_dir(D0, X, g) - rng_dir(X, A, g)*np.log2(qd) for g in rng.normal(size=(40, 2)))
        control_broke += worst < -1e-9
check(f"1 lower bound eq:read-entropy holds direction by direction ({tests} directions, tight in {tight_lo})", lower_ok and tests > 1000)
check(f"2 upper bound eq:read-copy holds direction by direction (tight in {tight_up})", upper_ok)
check(f"3 control: without label agreement the lower bound fails ({control_broke} codes)", control_broke > 0)
print("ALL PASS" if ok else "SOME FAIL")
