#!/usr/bin/env python3
"""Round 71: where the 'uniformly in the dimensions' of RH Thm 3.5(2) comes from (queue item 0).

 U1. The constant in O_S(log m) is w(S) (fold the direct sum: value <= max + w(S) log m), and w(S) is intrinsic:
     the Gaussian width of S is the same in R^d and after any isometric embedding into R^{d+k} (Monte Carlo);
 U2. w(S) <= length of a spanning tree (the bound for sets not in a common apartment), also intrinsic;
 U3. normalization: for a segment w = length; E range of Gaussian projections = 2 E max (symmetry);
 U4. the direct-sum formula w log sum exp(h_i/w) lies in [max h_i, max h_i + w log m].
"""
import math, random
random.seed(71)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)
def gw(S, samples=60000):
    d = len(S[0]); tot = 0.0
    for _ in range(samples):
        g = [random.gauss(0, 1) for _ in range(d)]
        tot += max(sum(a * b for a, b in zip(g, x)) for x in S)
    return math.sqrt(2 * math.pi) * tot / samples
def frame(d, D):
    vs = []
    while len(vs) < d:
        v = [random.gauss(0, 1) for _ in range(D)]
        for u in vs:
            c = sum(a * b for a, b in zip(v, u)); v = [a - c * b for a, b in zip(v, u)]
        n = math.sqrt(sum(a * a for a in v)); vs.append([a / n for a in v])
    return vs
# Pathwise identity: for an isometric embedding x -> shift + V x (V with orthonormal columns), and G standard in R^D,
# max <G, shift + V x> = <G, shift> + max <V^T G, x>, with V^T G standard in R^d and <G, shift> of mean zero.
good = True
for _ in range(50):
    d = random.randint(1, 3); D = d + random.choice([1, 5, 20])
    V = frame(d, D); shift = [random.uniform(-2, 2) for _ in range(D)]
    S = [[random.uniform(-1, 1) for _ in range(d)] for _ in range(random.randint(2, 5))]
    emb = [[shift[j] + sum(x[i] * V[i][j] for i in range(d)) for j in range(D)] for x in S]
    gram = [[sum(a * b for a, b in zip(V[i], V[k])) for k in range(d)] for i in range(d)]
    if any(abs(gram[i][k] - (i == k)) > 1e-9 for i in range(d) for k in range(d)): good = False
    for _ in range(200):
        G = [random.gauss(0, 1) for _ in range(D)]
        lhs = max(sum(a * b for a, b in zip(G, y)) for y in emb)
        g = [sum(V[i][j] * G[j] for j in range(D)) for i in range(d)]
        rhs = sum(a * b for a, b in zip(G, shift)) + max(sum(a * b for a, b in zip(g, x)) for x in S)
        if abs(lhs - rhs) > 1e-9: good = False
check("U1: max<G, embedded S> = <G,shift> + max<V^T G, S> pathwise, V^T G standard: the width is intrinsic", good)
def mst(S):
    n = len(S); inT = {0}; L = 0.0
    while len(inT) < n:
        b = min((math.dist(S[i], S[j]), j) for i in inT for j in range(n) if j not in inT)
        L += b[0]; inT.add(b[1])
    return L
good = True
for _ in range(10):
    S = [[random.uniform(-1, 1) for _ in range(4)] for _ in range(random.randint(2, 6))]
    if gw(S, 20000) > mst(S) * 1.03: good = False
check("U2: w(S) <= spanning tree length (intrinsic metric bound)", good)
seg = [[0.0, 0.0], [3.0, 4.0]]
check("U3: segment of length 5 has width %.3f" % gw(seg), abs(gw(seg) - 5) < 0.06)
good = True
for _ in range(2000):
    w = random.uniform(0.01, 5); hs = [random.uniform(-10, 10) for _ in range(random.randint(1, 30))]
    mx = max(hs); val = mx + w * math.log(sum(math.exp((h - mx) / w) for h in hs))
    if not (mx - 1e-9 <= val <= mx + w * math.log(len(hs)) + 1e-9): good = False
check("U4: w log sum exp(h_i/w) in [max, max + w log m], so O_S(log m) = w(S) log m", good)
print("ALL PASS" if ok else "SOME FAIL")
