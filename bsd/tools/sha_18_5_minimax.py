"""Round 192: Sha Thm 18.5 (simultaneous intervals), the minimax step.
Setting: m mesh slots, menu = all probability vectors with denominator Q averaged with the uniform
vector; for each menu row i a nonnegative row u_i with sum_j rho_ij u_ij <= 3000 (Prop 18.3).
Checks:
 1. For any distribution q on the slots, a_j = ceil(Q q_j / 2) has sum a_j/Q <= 1/2 + m/Q < 1 when
    Q > 2m, and completing it and averaging with uniform gives a menu row with rho_ij >= q_j/4.
    Control: with Q <= 2m the sum can exceed 1.
 2. Hence sum_j q_j u_ij <= 4 * 3000 = 12000; with the internal slack 3250 the bound is 13000.
 3. min_pi max_j sum_i pi_i u_ij = max_q min_i sum_j q_j u_ij <= 12000 (LP on random instances).
 4. Caratheodory: an optimal pi with at most m + 1 nonzero weights (a basic LP solution); discarding
    weights below 1/(2(m+1)) removes at most half the mass, and after renormalizing every column bound
    is at most twice the optimum.
"""
import itertools, math, random
import numpy as np
from scipy.optimize import linprog
random.seed(192); np.random.seed(192)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1

def compositions(Q, m):
    for c in itertools.combinations(range(Q + m - 1), m - 1):
        parts = []; prev = -1
        for x in c: parts.append(x - prev - 1); prev = x
        parts.append(Q + m - 2 - prev)
        yield parts

ok1 = True; ctrl1 = 0
for _ in range(2000):
    m = random.randint(2, 6); Q = random.randint(2*m + 1, 60)
    q = np.random.dirichlet(np.ones(m)*random.choice([0.2, 1, 5]))
    a = np.ceil(Q*q/2)
    ok1 &= a.sum()/Q <= 0.5 + m/Q + 1e-12 and a.sum()/Q < 1
    # complete: put the remaining units on slot 0, average with uniform
    p = a.copy(); p[0] += Q - a.sum(); rho = 0.5*(p/Q) + 0.5/m
    ok1 &= np.all(rho >= q/4 - 1e-12)
    Qs = random.randint(2, 2*m)
    qs = np.ones(m)/m
    ctrl1 += np.ceil(Qs*qs/2).sum()/Qs >= 1
check("a_j = ceil(Q q_j/2) fits and the menu row has rho_j >= q_j/4 (Q > 2m, 2000 cases)", ok1)
check("control: Q <= 2m can leave no room", ctrl1 > 0, f"{ctrl1}/2000")

ok3 = True; ok4 = True; worst = 0
for _ in range(60):
    m = random.randint(2, 4); Q = random.randint(2*m + 1, 2*m + 5)
    menu = [0.5*np.array(c)/Q + 0.5/m for c in compositions(Q, m)]
    R = len(menu)
    U = np.random.exponential(1, (R, m))**2
    for i in range(R):
        s = menu[i] @ U[i]
        U[i] *= 3000*random.uniform(0.3, 1)/s            # sum_j rho_ij u_ij <= 3000
    # min over pi of t s.t. sum_i pi_i U[i, j] <= t for all j
    c = np.zeros(R + 1); c[-1] = 1
    A_ub = np.hstack([U.T, -np.ones((m, 1))]); b_ub = np.zeros(m)
    A_eq = np.hstack([np.ones((1, R)), np.zeros((1, 1))]); b_eq = [1]
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=[(0, None)]*(R + 1), method='highs-ds')
    t = res.x[-1]; pi = res.x[:-1]
    worst = max(worst, t)
    ok3 &= t <= 12000 + 1e-6
    support = np.sum(pi > 1e-12)
    ok4 &= support <= m + 1
    keep = pi >= 1/(2*(m + 1))
    ok4 &= pi[~keep].sum() <= 0.5 + 1e-12
    pi2 = np.where(keep, pi, 0); pi2 /= pi2.sum()
    ok4 &= np.max(pi2 @ U) <= 2*t + 1e-6
check("minimax value <= 12000 on random instances (60 LPs)", ok3, f"largest value {worst:.0f}")
check("basic optimum has <= m+1 rows; discarding small weights costs at most a factor 2", ok4)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
