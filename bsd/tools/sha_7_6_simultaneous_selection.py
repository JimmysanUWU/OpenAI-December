"""Round 213: Sha Thm 7.6 (simultaneous selection) and Example 7.7; BSD Thm 3.26 restates it (round 210).
Finite model: D = probability simplex in R^(S+1), S = 6; constraints x_i = 0 (i = 0..S) plus a few x_i <= t_i;
feasible through S (every S constraints have a common point; checked by LP) but not through S + 1.
Checks:
 1. Example 7.7: every list of S constraints x_i = 0 is feasible, all S + 1 are not; each coordinate query is forced
    to answer 0 on a list with its own constraint, the sum query answers 1, and no point realizes all answers.
 2. The Helly step of the proof, for N = 1 and N = 2 queries: with R' = floor(S/(N+1)), there is one answer vector a
    in R^N that every subsystem of at most R' constraints can realize (one LP with a point x_T for every subsystem T),
    so prescribing a keeps feasibility through R'. Checked on 40 random instances.
 3. The recursion R_{j+1} = floor(sqrt(R_j)) with log N = (log S)^a, a = .00057/.0007: (N+1)R_{j+1} <= R_j and
    R_{j+1} > N + 1 for j <= 20 once log S >= 10^40 (in log coordinates; j <= 20 needs
    (log S)^.186 > 2^21, about log S > 10^34). The proof uses this only for standard j and infinite log S.
Controls: with R' = S in place of S/(N+1) the common answer vector fails to exist (each T omits one coordinate and
the query separates the vertices); with a = 1 (log N = log S) the recursion fails at once.
"""
import itertools, math, random
import numpy as np
from scipy.optimize import linprog
random.seed(213); np.random.seed(213)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
S = 6; K = S + 1
def feasible(cons, extra_eq=None):
    # x in simplex, constraints: ('eq0', i) or ('le', i, t); extra_eq: list of (c, a) meaning c.x = a
    A_eq = [np.ones(K)]; b_eq = [1.0]; A_ub = []; b_ub = []
    for c in cons:
        if c[0] == 'eq0': e = np.zeros(K); e[c[1]] = 1; A_eq.append(e); b_eq.append(0.0)
        else: e = np.zeros(K); e[c[1]] = 1; A_ub.append(e); b_ub.append(c[2])
    for c, a in (extra_eq or []): A_eq.append(np.array(c)); b_eq.append(a)
    r = linprog(np.zeros(K), A_ub=A_ub or None, b_ub=b_ub or None, A_eq=A_eq, b_eq=b_eq, bounds=[(0, None)]*K, method="highs")
    return r.status == 0

# 1. Example 7.7
eqs = [('eq0', i) for i in range(K)]
ok = all(feasible(list(T)) for T in itertools.combinations(eqs, S)) and not feasible(eqs)
forced0 = all(not feasible([('eq0', i)], [(np.eye(K)[i], a)]) for i in range(K) for a in (0.3, 1.0))
sum_one = all(feasible([], [(np.ones(K), 1.0)]) and not feasible([], [(np.ones(K), a)]) for a in (0.5,))
all_answers = not feasible([], [(np.eye(K)[i], 0.0) for i in range(K)] + [(np.ones(K), 1.0)])
check("1. Example 7.7: feasible through S not S+1; coordinate answers 0, sum 1, no common point", ok and forced0 and sum_one and all_answers)

def common_answer(cons, queries, R):
    """LP: variables x_T (one per subsystem T of size <= R) and a in R^N; x_T in simplex, satisfies T, q(x_T) = a."""
    subs = [T for r in range(R + 1) for T in itertools.combinations(range(len(cons)), r)]
    N = len(queries); nv = len(subs)*K + N
    A_eq, b_eq, A_ub, b_ub = [], [], [], []
    for s, T in enumerate(subs):
        off = s*K
        row = np.zeros(nv); row[off:off+K] = 1; A_eq.append(row); b_eq.append(1.0)
        for ci in T:
            c = cons[ci]; row = np.zeros(nv); row[off + c[1]] = 1
            if c[0] == 'eq0': A_eq.append(row); b_eq.append(0.0)
            else: A_ub.append(row); b_ub.append(c[2])
        for qi, q in enumerate(queries):
            row = np.zeros(nv); row[off:off+K] = q; row[len(subs)*K + qi] = -1; A_eq.append(row); b_eq.append(0.0)
    bounds = [(0, None)]*(len(subs)*K) + [(None, None)]*N
    r = linprog(np.zeros(nv), A_ub=A_ub or None, b_ub=b_ub or None, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method="highs")
    return r.status == 0

ok2 = True; inst = 0; ctrl = False
while inst < 40:
    extra = [('le', random.randrange(K), round(random.uniform(0.15, 0.9), 2)) for _ in range(random.randint(0, 3))]
    cons = eqs + extra
    if not all(feasible([cons[i] for i in T]) for r in range(1, S + 1) for T in itertools.combinations(range(len(cons)), r)):
        continue
    inst += 1
    for N in (1, 2):
        queries = [np.random.randn(K) for _ in range(N)]
        ok2 &= common_answer(cons, queries, S // (N + 1))
    if not ctrl:
        q = [np.arange(K, dtype=float) + np.random.rand(K)*0.1]   # distinct values at the vertices
        ctrl = not common_answer(eqs, q, S)
check("2. Helly step: one answer vector realizable by every subsystem of size <= S/(N+1)", ok2, f"(40 instances, N = 1, 2)")

def rec_ok(logS, a, J=20):
    logN = logS**a; logN1 = logN + math.log1p(math.exp(-logN))   # log(N + 1)
    lR = logS
    for j in range(J):
        lR1 = lR/2                                        # floor(sqrt) loses at most log 2 in log terms; use lower value
        lR1lo = math.log(max(math.exp(min(lR1, 700)) - 1, 1)) if lR1 < 700 else lR1
        if not (logN1 + lR1 <= lR and lR1lo > logN1): return False
        lR = lR1lo
    return True
a = 0.00057/0.0007
check("3. recursion (N+1)R_{j+1} <= R_j and R_{j+1} > N+1 for j <= 20", all(rec_ok(L, a) for L in (1e40, 1e60, 1e100)) and not rec_ok(1e8, a),
      f"(a = {a:.3f}; fails at log S = 1e8, where 20 halvings outrun the margin)")
check("control: R' = S leaves no common answer vector", ctrl)
check("control: a = 1 fails the recursion", not rec_ok(1e40, 1.0))
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
