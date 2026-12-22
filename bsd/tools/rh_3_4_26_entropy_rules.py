"""Round 220: RH §3.4.26 (entropy under successive observations), cited 13 times by the Sha paper.
Classical model: a desk carries a random symbol, a signal is a function of it, and entropy is Shannon entropy
(natural log). The copying increment for a tuple of signals copied to distances d_i >= 0 along the axis is the
layer cake F(d) = int_0^inf H(A_i : d_i >= t) dt (copying past t needs the tuple of signals still being copied).
Checks (random joint distributions on small alphabets, 400 cases each):
 1. Def 3.89: entropy is monotone under determination, subadditive on tuples, at most log of the alphabet size.
 2. Def 3.92: after revealing f = f(X), the residual entropy is e(X) - e(f) = H(X | f).
 3. Example 3.93: for independent full alphabets of sizes m, n, revealing the first coordinate leaves log n, and
    revealing it again changes nothing.
 4. The subgradient inequality F(d) >= sum_i d_i e_i, where e_i = H(A_i | A_1..A_{i-1}) is the entropy just before
    A_i is revealed, for every order of revelation and every d >= 0.
 5. Independent summands: H(X + Y) >= max(H(X), H(Y)) for independent X, Y in Z/n.
 6. The four-term comparison: if (A, B) is independent of C, then H(A+B) + H(C) <= H(A+C) + H(B-C) in Z/n.
Controls: with C correlated with (A, B) the four-term comparison fails in some cases; without independence
H(X + Y) < H(X) occurs (Y = -X); and the subgradient inequality fails for the supermodular functional H^2.
"""
import itertools, math, random
random.seed(220)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
def H(dist):
    return -sum(p * math.log(p) for p in dist.values() if p > 0)
def push(joint, f):
    out = {}
    for w, p in joint.items():
        k = f(w); out[k] = out.get(k, 0) + p
    return out
def rand_joint(sizes, sparsity=0.5):
    pts = list(itertools.product(*[range(s) for s in sizes]))
    wts = [random.random() if random.random() > sparsity else 0 for _ in pts]
    if sum(wts) == 0: wts[0] = 1
    tot = sum(wts); return {w: x / tot for w, x in zip(pts, wts) if x > 0}
eps = 1e-9
ok1 = ok2 = True
for _ in range(400):
    J = rand_joint([3, 3, 2])
    X = H(J); A = H(push(J, lambda w: w[0])); AB = H(push(J, lambda w: (w[0], w[1])))
    f = H(push(J, lambda w: (w[0] + w[1]) % 3))
    ok1 &= A <= AB + eps and f <= AB + eps and AB <= A + H(push(J, lambda w: w[1])) + eps and X <= math.log(18) + eps
    cond = sum(p * H({k: q / p for k, q in push({w: v for w, v in J.items() if (w[0] + w[1]) % 3 == c}, lambda w: w).items()})
               for c, p in push(J, lambda w: (w[0] + w[1]) % 3).items())
    ok2 &= abs((X - f) - cond) < 1e-9
check("1. monotone under determination, subadditive, at most log alphabet", ok1)
check("2. residual entropy after revealing f is e(X) - e(f) = H(X | f)", ok2)
m, n = 4, 7
J = {(i, j): 1/(m*n) for i in range(m) for j in range(n)}
first = H(push(J, lambda w: w[0])); resid = H(J) - first; again = resid - (H(push(J, lambda w: w[0])) - first)
check("3. Example 3.93: residual log n after revealing the first coordinate, unchanged on revealing it again",
      abs(resid - math.log(n)) < 1e-12 and abs(again - math.log(n)) < 1e-12)
def layer(J, fs, d, ent=H):
    order = sorted(range(len(fs)), key=lambda i: -d[i]); tot = 0.0
    for k in range(len(order)):
        top = order[:k+1]; nxt = d[order[k+1]] if k + 1 < len(order) else 0.0
        tot += (d[order[k]] - nxt) * ent(push(J, lambda w: tuple(fs[i](w) for i in top)))
    return tot
def succ(J, fs, order, ent=H):
    es = {}; prev = ()
    for i in order:
        es[i] = ent(push(J, lambda w: tuple(fs[j](w) for j in prev + (i,)))) - ent(push(J, lambda w: tuple(fs[j](w) for j in prev))) if prev else ent(push(J, lambda w: (fs[i](w),)))
        prev = prev + (i,)
    return es
ok4 = True; viol_sq = 0
fs = [lambda w: w[0], lambda w: w[1], lambda w: (w[0] + w[2]) % 3, lambda w: (w[1] * w[2]) % 3]
for _ in range(400):
    J = rand_joint([3, 3, 3])
    d = [random.choice([0, random.uniform(0, 3)]) for _ in fs]
    order = tuple(random.sample(range(len(fs)), len(fs)))
    es = succ(J, fs, order); ok4 &= layer(J, fs, d) >= sum(d[i] * es[i] for i in es) - 1e-9
    sq = lambda D: H(D)**2
    es2 = succ(J, fs, order, sq)
    if layer(J, fs, d, sq) < sum(d[i] * es2[i] for i in es2) - 1e-9: viol_sq += 1
check("4. subgradient inequality F(d) >= sum d_i e_i for every order of revelation", ok4)
ok5 = True; bad5 = 0
for _ in range(400):
    k = random.choice([3, 4, 5, 6])
    PX = rand_joint([k], 0.3); PY = rand_joint([k], 0.3)
    JXY = {(x[0], y[0]): p * q for x, p in PX.items() for y, q in PY.items()}
    S = H(push(JXY, lambda w: (w[0] + w[1]) % k))
    ok5 &= S >= max(H(PX), H(PY)) - 1e-9
    Jdep = {(x[0], (-x[0]) % k): p for x, p in PX.items()}
    if H(push(Jdep, lambda w: (w[0] + w[1]) % k)) < H(PX) - 1e-9: bad5 += 1
check("5. independent summands: H(X + Y) >= max(H(X), H(Y))", ok5)
ok6 = True; bad6 = 0
for _ in range(400):
    k = random.choice([2, 3, 4, 5])
    PAB = rand_joint([k, k], 0.4); PC = rand_joint([k], 0.3)
    J = {(a, b, c[0]): p * q for (a, b), p in PAB.items() for c, q in PC.items()}
    lhs = H(push(J, lambda w: (w[0] + w[1]) % k)) + H(PC)
    rhs = H(push(J, lambda w: (w[0] + w[2]) % k)) + H(push(J, lambda w: (w[1] - w[2]) % k))
    ok6 &= lhs <= rhs + 1e-9
    Jc = rand_joint([k, k, k], 0.5)
    l2 = H(push(Jc, lambda w: (w[0] + w[1]) % k)) + H(push(Jc, lambda w: w[2]))
    r2 = H(push(Jc, lambda w: (w[0] + w[2]) % k)) + H(push(Jc, lambda w: (w[1] - w[2]) % k))
    if l2 > r2 + 1e-9: bad6 += 1
check("6. e(A+B) + e(C) <= e(A+C) + e(B-C) when (A, B) is independent of C", ok6)
check("control: the four-term comparison fails when C depends on (A, B)", bad6 > 0, f"({bad6} of 400)")
check("control: H(X + Y) < H(X) without independence (Y = -X)", bad5 > 0, f"({bad5} of 400)")
check("control: the subgradient inequality fails for the supermodular H^2", viol_sq > 0, f"({viol_sq} of 400)")
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
