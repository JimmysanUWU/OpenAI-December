"""Round 208: RH Lemma 11.11 (short intervals; ASTRA_QUEUE item 3), the proof of subadditivity from
submodularity and the positivity step for (11.5).
Checks:
 1. Sorting the 2N values u/j, v/j (1 <= j <= N) in decreasing order, the k-th value W_k (k <= N) satisfies
    (u + v)/(k + 1) <= W_k <= (u + v)/k, and the count of entries >= x is min(N, floor(u/x)) + min(N, floor(v/x)).
 2. For submodular A on nonnegative functions (A(U) = max U, and A(U) = sum_x sqrt((K U)_x) with K >= 0),
    sorting by pointwise max/min never increases the total sum_k A(W_k) compared with sum_j A(U/j) + A(V/j);
    for the homogeneous max this gives subadditivity. Control: the supermodular A(U) = (sum U)^2 is increased.
 3. Positivity: if c <= H <= C and ||T^-1 - 1|| < c/(2C) in sup norm, then T^-1 H >= c/2 > 0.
"""
import random, math
import numpy as np
random.seed(208); np.random.seed(208)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
ok1 = True
for _ in range(5000):
    u, v = random.uniform(0, 10), random.uniform(0, 10); N = random.randint(1, 40)
    vals = sorted([u/j for j in range(1, N + 1)] + [v/j for j in range(1, N + 1)], reverse=True)
    for k in range(1, N + 1):
        ok1 &= (u + v)/(k + 1) - 1e-12 <= vals[k - 1] <= (u + v)/k + 1e-12
    x = random.uniform(0.01, 10)
    ok1 &= sum(1 for t in vals if t >= x) == min(N, math.floor(u/x)) + min(N, math.floor(v/x))
check("(u+v)/(k+1) <= W_k <= (u+v)/k and the counting formula (5000 cases)", ok1)

def sorted_family(U, V, N):
    rows = [U/j for j in range(1, N + 1)] + [V/j for j in range(1, N + 1)]
    S = -np.sort(-np.array(rows), axis=0)          # pointwise decreasing sort = repeated max/min swaps
    return S
K = np.abs(np.random.randn(6, 6))
funcs = {
    "max": lambda U: U.max(),
    "sqrt-concave": lambda U: float(np.sum(np.sqrt(K @ U))),      # concave in U, homogeneous of degree 1/2
}
ok2 = True
for name, A in funcs.items():
    for _ in range(300):
        U = np.random.exponential(1, 6); V = np.random.exponential(1, 6); N = random.randint(2, 15)
        W = sorted_family(U, V, N)
        tot_before = sum(A(U/j) + A(V/j) for j in range(1, N + 1)); tot_after = sum(A(w) for w in W)
        ok2 &= tot_after <= tot_before + 1e-9
check("pointwise sorting never increases the total of a submodular A (max, sqrt of positive linear)", ok2)
# subadditivity for the homogeneous one (max) via the limit, and directly
ok2b = all(funcs["max"](U + V) <= funcs["max"](U) + funcs["max"](V) + 1e-12
           for U, V in ((np.random.exponential(1, 6), np.random.exponential(1, 6)) for _ in range(1000)))
check("max is subadditive (the conclusion)", ok2b)
ctrl = 0
for _ in range(300):
    U = np.random.exponential(1, 6); V = np.random.exponential(1, 6); N = random.randint(2, 15)
    A = lambda X: float(np.sum(X))**2
    W = sorted_family(U, V, N)
    ctrl += sum(A(w) for w in W) > sum(A(U/j) + A(V/j) for j in range(1, N + 1)) + 1e-9
check("control: a supermodular A ((sum U)^2) is increased by sorting", ctrl > 0, f"{ctrl}/300")
ok3 = True
for _ in range(2000):
    c = random.uniform(0.1, 1); C = c*random.uniform(1, 10); n = 8
    H = np.random.uniform(c, C, n)
    E = np.random.randn(n, n); E *= (random.uniform(0, 0.999)*c/(2*C))/np.abs(E).sum(axis=1).max()
    Tinv = np.eye(n) + E                                  # ||Tinv - 1||_inf < c/(2C)
    ok3 &= np.all(Tinv @ H >= c/2 - 1e-12)
check("||T^-1 - 1|| < c/(2C) and c <= H <= C give T^-1 H >= c/2", ok3)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
