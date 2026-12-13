# Witt derivative bound (Astra 14 Dec, item 2): exact checks of the differential algebra
# behind the one-unit coefficient bound, with functions as truncated Taylor series at a point
# (exact rationals) and delta = d/dt.
#  (a) P_i = (delta - delta y_i / y_i) P_{i-1}, y_i = P_{i-1} x_i, kills x_1..x_i;
#  (b) Wronskian A_i = y_1 ... y_i;
#  (c) on span(x_1..x_m), delta^n = sum_{j<m} c_j(n) P_j with
#      c_j(n+1) = delta c_j(n) + u_{j+1} c_j(n) + c_{j-1}(n),  u = delta y / y,
#      and c_{i-1}(n) = B_{i,n} / A_i (last Wronskian row replaced by delta^n).
from fractions import Fraction as F
import random
K = 40                       # truncation order
fails = []
def check(name, ok):
    print(("ok   " if ok else "FAIL ") + name)
    if not ok: fails.append(name)
def add(a, b): return [x+y for x, y in zip(a, b)]
def sub(a, b): return [x-y for x, y in zip(a, b)]
def mul(a, b):
    r = [F(0)]*K
    for i, x in enumerate(a):
        if x:
            for j in range(K-i): r[i+j] += x*b[j]
    return r
def inv(a):
    assert a[0] != 0
    r = [F(0)]*K; r[0] = 1/a[0]
    for n in range(1, K): r[n] = -sum(a[k]*r[n-k] for k in range(1, n+1))/a[0]
    return r
def d(a): return [a[i+1]*(i+1) for i in range(K-1)] + [F(0)]   # loses the top coefficient
def dn(a, n):
    for _ in range(n): a = d(a)
    return a
def det(M):
    n = len(M)
    if n == 1: return M[0][0]
    tot = [F(0)]*K
    for c in range(n):
        minor = [row[:c]+row[c+1:] for row in M[1:]]
        term = mul(M[0][c], det(minor))
        tot = add(tot, term) if c % 2 == 0 else sub(tot, term)
    return tot
SAFE = 12        # compare only low orders: each derivative and division loses accuracy at the top
def eq(a, b): return all(x == y for x, y in zip(a[:SAFE], b[:SAFE]))
rng = random.Random(5)
controls = []
for trial in range(6):
    m = rng.randint(2, 4)
    # random series with independent Wronskian at 0 (generic coefficients)
    xs = [[F(rng.randint(-5, 5)) for _ in range(K)] for _ in range(m)]
    # operators: represent P_j by its action on series, built recursively
    ys, us = [], []
    def P(j, z):
        for i in range(j):
            z = sub(d(z), mul(us[i], z))
        return z
    ok_a = True
    for i in range(m):
        y = P(i, xs[i]); ys.append(y)
        if y[0] == 0: ok_a = None; break
        us.append(mul(d(y), inv(y)))
    if ok_a is None: continue
    for i in range(1, m+1):
        for q in range(i):
            if not all(v == 0 for v in P(i, xs[q])[:SAFE]): ok_a = False
    check(f"trial {trial}, m={m}: P_i kills x_1..x_i", ok_a)
    ok_b = True
    for i in range(1, m+1):
        W = [[dn(xs[q], r) for q in range(i)] for r in range(i)]
        prod = [F(1)]+[F(0)]*(K-1)
        for q in range(i): prod = mul(prod, ys[q])
        ok_b &= eq(det(W), prod)
    check(f"trial {trial}: Wronskian A_i = product of pivots", ok_b)
    # coefficients c_j(n) by the recursion, compared with B_{i,n}/A_i and with delta^n x directly
    c = [[F(1)]+[F(0)]*(K-1)] + [[F(0)]*K for _ in range(m-1)]
    ok_c = True
    for n in range(0, 5):
        if n > 0:
            new = []
            for j in range(m):
                t = add(d(c[j]), mul(us[j], c[j]))
                if j > 0: t = add(t, c[j-1])
                new.append(t)
            c = new
        for q in range(m):    # delta^n x_q = sum_j c_j P_j x_q
            lhs = dn(xs[q], n); rhs = [F(0)]*K
            for j in range(m): rhs = add(rhs, mul(c[j], P(j, xs[q])))
            ok_c &= eq(lhs, rhs)
        for i in range(1, m+1):
            A = det([[dn(xs[q], r) for q in range(i)] for r in range(i)])
            B = det([[dn(xs[q], r) for q in range(i)] for r in range(i-1)] + [[dn(xs[q], n) for q in range(i)]])
            ok_c &= eq(mul(c[i-1], A), B)
            if n == 2 and i == m:   # control: the wrong power must not match
                Bw = det([[dn(xs[q], r) for q in range(i)] for r in range(i-1)] + [[dn(xs[q], n+1) for q in range(i)]])
                controls.append(eq(mul(c[i-1], A), Bw))
    check(f"trial {trial}: recursion for c_j(n) expands delta^n on the span and c_(i-1)(n) = B_(i,n)/A_i (n <= 4)", ok_c)
check(f"control: c_(m-1)(2) A_m differs from B_(m,3) in every trial ({controls})", not any(controls) and len(controls) > 0)
print("ALL PASS" if not fails else "FAILURES: " + ", ".join(fails))
