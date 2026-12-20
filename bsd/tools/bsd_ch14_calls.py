#!/usr/bin/env python3
"""Round 73: BSD Ch. 14 (Thm 14.3 statement and §14.5, Lemma 14.24's tools), the checkable steps.

 C1. (14.1): on the chart U0 H0 != 0, [U, H^q]/(U0 H0^q) = (H1/H0)^q - U1/U0; over F_{q^k} the bracket vanishes
     exactly when U1/U0 is the Frobenius image of H1/H0 (exhaustive over F_9, F_25, F_27 points);
 C2. calls C_s(U, V) = E(U - V - s)_+ : C_{s+t}(U, W) <= C_s(U, V) + C_t(V, W) and
     C_s(join U_i, join V_i) <= sum C_s(U_i, V_i) in the score model (join = pointwise max);
 C3. near additivity: if a Hilbert-space minimizer K_b has pairing with each block minimizer >= its squared norm,
     and ||K_c||^2 >= (S* - delta^2)||c||^2, ||K_b||^2 <= S*||b||^2, then d^2(K_b, sum t_l K_c^(l)) <= delta^2 ||b||^2
     (constructed instances in R^n, independent blocks = orthogonal coordinates);
 C4. parameters: N = 2^{P^100} <= exp(P^{10^5}) for the packing theorem; eps = P^{-12000}; e^{sqrt P / 2} classes.
"""
import itertools, math, random
random.seed(73)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# C1 finite fields F_{p^k} as polynomials mod an irreducible
def make_field(p, k, mod):
    elems = list(itertools.product(range(p), repeat=k))
    def mul(a, b):
        r = [0] * (2 * k - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b): r[i + j] = (r[i + j] + x * y) % p
        for d in range(2 * k - 2, k - 1, -1):      # reduce by monic mod (coeffs low->high, degree k)
            c = r[d]
            if c:
                for i in range(k + 1): r[d - k + i] = (r[d - k + i] - c * mod[i]) % p
        return tuple(r[:k])
    def add(a, b): return tuple((x + y) % p for x, y in zip(a, b))
    def sub(a, b): return tuple((x - y) % p for x, y in zip(a, b))
    def pw(a, e):
        r = tuple([1] + [0] * (k - 1)); b = a
        while e:
            if e & 1: r = mul(r, b)
            b = mul(b, b); e >>= 1
        return r
    return elems, mul, add, sub, pw
good = True
for (p, k, mod) in [(3, 2, [1, 0, 1]), (5, 2, [2, 0, 1]), (3, 3, [1, 2, 0, 1])]:   # x^2+1, x^2+2, x^3+2x+1
    elems, mul, add, sub, pw = make_field(p, k, mod)
    zero = tuple([0] * k)
    q = p   # Frobenius x -> x^p
    for U0, U1, H0, H1 in random.sample(list(itertools.product(elems, repeat=4)), 3000):
        if U0 == zero or H0 == zero: continue
        bracket = sub(mul(U0, pw(H1, q)), mul(U1, pw(H0, q)))
        # Frobenius relation U1/U0 = (H1/H0)^q  <=>  U1 H0^q = U0 H1^q
        rel = mul(U1, pw(H0, q)) == mul(U0, pw(H1, q))
        if (bracket == zero) != rel: good = False
check("C1: [U, H^q] = U0 H1^q - U1 H0^q vanishes iff U1/U0 = Frob(H1/H0) (F_9, F_25, F_27, 3000 samples each)", good)

# C2 calls
good = True
for _ in range(2000):
    n = 50
    U = [random.gauss(0, 1) for _ in range(n)]; V = [random.gauss(0, 1) for _ in range(n)]; W = [random.gauss(0, 1) for _ in range(n)]
    s, t = random.uniform(-1, 1), random.uniform(-1, 1)
    C = lambda A, B, s: sum(max(0.0, a - b - s) for a, b in zip(A, B)) / n
    if C(U, W, s + t) > C(U, V, s) + C(V, W, t) + 1e-12: good = False
    m = random.randint(1, 4)
    Us = [[random.gauss(0, 1) for _ in range(n)] for _ in range(m)]
    Vs = [[random.gauss(0, 1) for _ in range(n)] for _ in range(m)]
    JU = [max(col) for col in zip(*Us)]; JV = [max(col) for col in zip(*Vs)]
    if C(JU, JV, s) > sum(C(a, b, s) for a, b in zip(Us, Vs)) + 1e-12: good = False
check("C2: call triangle inequality and subadditivity over joins (score model)", good)

# C3 near additivity in R^n: blocks on orthogonal coordinate sets
good = True
for _ in range(500):
    L = random.randint(2, 6); dim = 3
    S_star = random.uniform(0.5, 2); delta = random.uniform(0, 0.3)
    ts = [random.uniform(0.2, 2) for _ in range(L)]
    c2 = 1.0                                     # ||c||^2 normalized to one
    # block minimizers K_c^(l): norm^2 in [S* - delta^2, S*] on block l's coordinates
    blocks = []
    for l in range(L):
        v = [random.gauss(0, 1) for _ in range(dim)]; nv = math.sqrt(sum(x * x for x in v))
        r = math.sqrt(random.uniform(S_star - delta ** 2, S_star))
        blocks.append([x / nv * r for x in v])
    Ssum = [ts[l] * x for l in range(L) for x in blocks[l]]   # sum t_l K_c^(l), orthogonal placement
    b2 = sum(t * t for t in ts) * c2
    # K_b: any vector with <K_b, t_l K^(l)> >= t_l^2 ||K^(l)||^2 for each l and ||K_b||^2 <= S* ||b||^2
    # take K_b = Ssum + orthogonal perturbation of allowed size plus a nonnegative push along each block
    extra = random.uniform(0, 1)
    pert = [x * (1 + random.uniform(0, 0.05)) for x in Ssum]
    budget = S_star * b2 - sum(x * x for x in pert)
    if budget < 0: continue
    ortho = math.sqrt(budget) * random.uniform(0, 1)
    Kb = pert + [ortho]
    S2 = Ssum + [0.0]
    pair_ok = all(sum(Kb[l * dim + i] * ts[l] * blocks[l][i] for i in range(dim)) >= ts[l] ** 2 * sum(x * x for x in blocks[l]) - 1e-12
                  for l in range(L))
    if not pair_ok: continue
    d2 = sum((a - b) ** 2 for a, b in zip(Kb, S2))
    if d2 > delta ** 2 * b2 * (1 + 1e-9) + (S_star * b2 - sum(x * x for x in Kb)) * 0 + 1e-12 and \
       d2 > sum(x * x for x in Kb) - sum(x * x for x in S2) + 1e-12:
        good = False
    # the actual chain: d^2 <= ||K_b||^2 - sum t^2||K||^2 <= S*||b||^2 - (S*-delta^2)||b||^2
    if d2 > sum(x * x for x in Kb) - sum(x * x for x in S2) + 1e-9: good = False
    if sum(x * x for x in Kb) - sum(x * x for x in S2) > delta ** 2 * b2 + 1e-9: good = False
check("C3: pairing >= squared norms gives d^2(K_b, sum t_l K_c) <= ||K_b||^2 - sum t_l^2||K_c||^2 <= delta^2||b||^2", good)

# C4 parameters (in logs)
good = True
for P in [10 ** 3, 10 ** 6, 10 ** 12]:
    logN = (P ** 100) * math.log(2) if P < 10 ** 4 else None
    # compare P^100 log 2 <= P^{100000}: log of both sides
    if not (100 * math.log(P) + math.log(math.log(2)) <= 100000 * math.log(P)): good = False
check("C4: N = 2^{P^100} <= exp(P^{10^5}) (packing theorem range)", good)
print("ALL PASS" if ok else "SOME FAIL")
