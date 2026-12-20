"""Round 149: BSD §§12.1-12.3 (Thm 12.6 set-up, Lemma 12.7: polynomial evaluation (12.1), splitting an epimorphism,
the expander of §12.3 and the median inequality (12.2)).

Checks:
 1. (12.1) in exact linear algebra: polynomials of degree < b with coefficients in V^(x)t (V = Q^m), rows j = 1..t:
    evaluate at a distinct rational a_j and apply pi (x) id on factor j, with pi: Q^m -> Q^q onto. The final kernel
    has dimension exactly m^t E(b - Bin(t, q/m))_+ (all b, for (m,q,t) in a small grid).
 2. The recursion k <- (1-theta) k_b + theta k_{b-1} gives E(b - Bin(t,theta))_+, and for b = floor(theta t) this is
    O(sqrt t) (ratio to sqrt(t theta(1-theta)) bounded).
 3. §12.3 union bound: C(k, ceil(9k/10)) (k/n)^(9k/10) <= e^(k/3)(k/n)^(9k/10) (entropy H(1/10) < 1/3), and
    C(n,k) e^(8k/3)(k/n)^(36k/5) <= exp{(11/3)k - (31/5)k log(n/k)}; the sum over 1 <= k <= n/2 tends to zero.
 4. A graph from eight random permutations on n = 16 letters (loops dropped) checked exhaustively for the boundary
    condition (every set of k <= 8 vertices has >= k/10 leaving edges), and then (12.2):
    sum_i |f(i) - med f| <= 10 sum_edges |f(i) - f(j)| for 2000 random f.
"""
import itertools, math, random
from fractions import Fraction as Fr
import numpy as np
random.seed(149); rng = np.random.default_rng(149)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1

def rank_exact(rows):
    """rank of a list of rows of Fractions by Gaussian elimination"""
    M = [r[:] for r in rows]; rk = 0; ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if piv is None: continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = 1 / M[rk][c]
        M[rk] = [v*inv for v in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c]; M[i] = [a - f*b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk
def kron(A, B):
    return [[a*b for a in ra for b in rb] for ra in A for rb in B]
def ident(n): return [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
def expected_kernel(b, t, theta):
    if isinstance(theta, Fr) or t <= 50:
        return sum(math.comb(t, j)*theta**j*(1 - theta)**(t - j)*max(b - j, 0) for j in range(t + 1))
    lp = lambda j: (math.lgamma(t + 1) - math.lgamma(j + 1) - math.lgamma(t - j + 1)
                    + j*math.log(theta) + (t - j)*math.log(1 - theta))
    return sum(math.exp(lp(j))*(b - j) for j in range(0, min(b, t) + 1))

ok = True; cases = 0
for m, q, t in [(2, 1, 1), (2, 1, 2), (2, 1, 3), (3, 1, 2), (3, 2, 2), (3, 2, 3), (2, 2, 2)]:
    pi = [[Fr(random.randint(-3, 3)) for _ in range(m)] for _ in range(q)]
    while rank_exact(pi) < q: pi = [[Fr(random.randint(-3, 3)) for _ in range(m)] for _ in range(q)]
    N = m**t
    for b in range(0, t + 2):
        if b == 0: continue
        args = [Fr(j + 1, 1) for j in range(t)]
        rows = []
        for j in range(t):
            # map on factor j: pi there, identity elsewhere
            op = [[Fr(1)]]
            for f in range(t):
                op = kron(op, pi if f == j else ident(m))
            # evaluation: sum_e a_j^e * coefficient_e ; full row block = [a^0 op, a^1 op, ...]
            for r in op:
                rows.append([args[j]**e * v for e in range(b) for v in r])
        dimsrc = b*N
        ker = dimsrc - rank_exact(rows)
        pred = N*expected_kernel(b, t, Fr(q, m))
        ok &= Fr(ker) == pred; cases += 1
report("(12.1) iterated: kernel = m^t E(b - Bin(t, q/m))_+ exactly (%d (m,q,t,b) cases)" % cases, ok)

ok = True; ratios = []
for theta in (0.1, 0.3, 0.5, 0.8):
    for t in (10, 100, 1000, 4000):
        k = [float(b) for b in range(t + 2)]          # normalized kernel per b before any row
        for _ in range(t):
            k = [0.0] + [(1 - theta)*k[b] + theta*k[b - 1] for b in range(1, len(k))]
        b = int(theta*t)
        ok &= abs(k[b] - expected_kernel(b, t, theta)) < 1e-6*(1 + k[b])
        ratios.append(k[b] / math.sqrt(t*theta*(1 - theta)))
ok &= max(ratios) < 0.5
report("recursion gives E(b - Bin(t,theta))_+; at b = floor(theta t) it is <= %.2f sqrt(t theta(1-theta))" % max(ratios), ok)

ok = True
H = -0.1*math.log(0.1) - 0.9*math.log(0.9)
ok &= H < 1/3
for k in range(1, 400):
    for n in (2*k, 5*k, 50*k):
        lhs = math.comb(k, math.ceil(9*k/10)) * (k/n)**(9*k/10)
        ok &= lhs <= math.exp(k/3)*(k/n)**(9*k/10)*(1 + 1e-12)
        logterm = math.log(math.comb(n, k)) + 8*(k/3 + (9*k/10)*math.log(k/n))
        ok &= logterm <= (11/3)*k - (31/5)*k*math.log(n/k) + 1e-9
sums = []
for n in (100, 1000, 10**4, 10**5):
    sums.append(sum(math.exp((11/3)*k - (31/5)*k*math.log(n/k)) for k in range(1, n//2 + 1)))
ok &= all(sums[i] > sums[i + 1] for i in range(3)) and sums[-1] < 1e-20
report("§12.3 union bound: H(1/10) = %.3f < 1/3, exponent (11/3)k - (31/5)k log(n/k), total %s" %
       (H, ", ".join("%.1e" % s for s in sums)), ok)

# 4. small certified expander and (12.2)
n = 16; good = None
for attempt in range(200):
    edges = []
    for _ in range(8):
        perm = list(range(n)); random.shuffle(perm)
        edges += [(i, perm[i]) for i in range(n) if perm[i] != i]
    deg = [0]*n
    for i, j in edges: deg[i] += 1; deg[j] += 1
    okg = max(deg) <= 16 and len(edges) <= 8*n
    for k in range(1, n//2 + 1):
        if not okg: break
        for S in itertools.combinations(range(n), k):
            Sset = set(S)
            leave = sum(1 for i, j in edges if (i in Sset) != (j in Sset))
            if leave < k/10: okg = False; break
    if okg: good = edges; break
ok = good is not None
if ok:
    for _ in range(2000):
        f = rng.normal(0, 1, n) * rng.choice([1, 10]) + (rng.integers(0, 3, n) if rng.random() < 0.5 else 0)
        med = np.median(f) if n % 2 else np.sort(f)[n//2 - 1]     # a median
        lhs = np.sum(np.abs(f - med)); rhs = 10*sum(abs(f[i] - f[j]) for i, j in good)
        ok &= lhs <= rhs + 1e-9
report("eight permutations on 16 letters: boundary condition verified exhaustively (attempt %d); (12.2) on 2000 f"
       % (attempt + 1), ok)

print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
