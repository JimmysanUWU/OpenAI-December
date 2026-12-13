"""Checks of the final contradiction in Schanuel sec:finish and Prop mean."""
import math, random
from fractions import Fraction as Fr
from math import comb, factorial
ok = True
def check(name, cond, extra=""):
    global ok
    ok &= bool(cond); print(("PASS " if cond else "FAIL ") + name + (("  " + extra) if extra else ""))

# 1. the two elementary inequalities, exactly
bad = 0
for h in range(1, 9):
    for n in range(1, 400):
        if sum(j**(h-1) for j in range(1, n+1)) > n**h: bad += 1
    for d in range(0, 400):
        if Fr(d**h, factorial(h)) > comb(d+h, h): bad += 1
check("sum_{j<=n} j^(h-1) <= n^h and C(d+h,h) >= d^h/h! (h<=8, n,d<400)", bad == 0)

# 2. the chain: if (F')^j has codim <= C1 j^(h-1) then h(F')/q >= n - C1 sum j^(h-1)/q >= Ld - C1 h! L^h
rng = random.Random(7); bad = 0
for trial in range(3000):
    h = rng.randint(1, 5); d = rng.randint(1, 60); L = rng.randint(1, 8); n = L*d
    q = comb(d+h, h); C1 = rng.randint(1, 50)
    codims = [min(q, rng.randint(0, C1*j**(h-1))) for j in range(1, n+1)]
    hF = sum(q-c for c in codims)
    lhs = Fr(hF, q)
    if lhs < n - Fr(C1*sum(j**(h-1) for j in range(1, n+1)), q): bad += 1
    if n - Fr(C1*sum(j**(h-1) for j in range(1, n+1)), q) < L*d - C1*factorial(h)*L**h: bad += 1
check("lower bound chain on random codimension profiles (3000 cases)", bad == 0)

# 3. choice of L then d: contradiction with the upper bound (3-eta0)/(2 eta0) * 2d
def powsum(n, e):  # sum_{j=1}^n j^e, closed forms for e <= 4
    return [n, n*(n+1)//2, n*(n+1)*(2*n+1)//6, (n*(n+1)//2)**2, n*(n+1)*(2*n+1)*(3*n*n+3*n-1)//30][e]
assert all(powsum(n, e) == sum(j**e for j in range(1, n+1)) for n in range(1, 60) for e in range(5))
def dmin(eta0, C1, h, exact=False):
    L = math.floor((3-eta0)/eta0) + 1
    ub = lambda d: (3-eta0)/eta0*d
    if not exact:
        # crude: L d - C1 h! L^h > (3-eta0) d / eta0
        return L, math.floor(C1*factorial(h)*L**h/(L-(3-eta0)/eta0)) + 1
    d = 1
    while True:
        n = L*d; q = comb(d+h, h)
        if n - C1*powsum(n, h-1)/q > ub(d): return L, d
        d = d+1 if d < 50 else int(d*1.01)+1
for eta0, C1, h in ((Fr(1,2), 3, 1), (Fr(1,2), 3, 2), (Fr(3,10), 10, 2), (Fr(3,10), 10, 3), (Fr(1,5), 100, 3)):
    L, dc = dmin(eta0, C1, h); _, de = dmin(eta0, C1, h, exact=True)
    n = L*dc; q = comb(dc+h, h)
    check(f"eta0={eta0}, C1={C1}, h={h}: L={L} > (3-eta0)/eta0 and crude d={dc} gives a contradiction",
          L > (3-eta0)/eta0 and L*dc - C1*factorial(h)*L**h > (3-eta0)/eta0*dc)
    check(f"   exact sums need only d={de} <= crude d", de <= dc)
# L must exceed (3-eta0)/eta0: at L equal to it, no d works (the d terms cancel)
eta0 = Fr(1, 2); Lb = (3-eta0)/eta0
check("at L = (3-eta0)/eta0 = 5 (eta0=1/2) the bound Ld - C1 h! L^h never beats (3-eta0)d/eta0",
      all(Lb*d - 1*1*Lb <= (3-eta0)/eta0*d for d in range(1, 1000)))
# order of choices: d threshold depends on (eta0, C1, s), not on k; h <= s+1 is bounded
s = 3
L, worst = max((dmin(Fr(1,4), 7, h) for h in range(1, s+2)), key=lambda t: t[1])
check(f"one d works for every h <= s+1 = {s+1} (d={worst})",
      all(L*worst - 7*factorial(h)*L**h > (3-Fr(1,4))/Fr(1,4)*worst for h in range(1, s+2)))

# 4. toy model of the uniform contact bound (Lemma contact): curve u -> (u, e^{c_1 u}-1, ..., e^{c_s u}-1),
#    H = kernel of any nonzero linear form; contact order is bounded uniformly in H by s (Wronskian)
def taylor_exp(c, N):  # coefficients of e^{cu}-1 up to u^{N-1}
    out = [Fr(0)]; f = Fr(1)
    for m in range(1, N):
        f = f*c/m; out.append(f)
    return out
def rank(rows):
    rows = [list(r) for r in rows]; r = 0
    for col in range(len(rows[0])):
        piv = next((i for i in range(r, len(rows)) if rows[i][col] != 0), None)
        if piv is None: continue
        rows[r], rows[piv] = rows[piv], rows[r]
        for i in range(len(rows)):
            if i != r and rows[i][col] != 0:
                f = rows[i][col]/rows[r][col]; rows[i] = [x-f*y for x, y in zip(rows[i], rows[r])]
        r += 1
    return r
for cs in ((Fr(1),), (Fr(1), Fr(2)), (Fr(1), Fr(-1), Fr(3)), (Fr(1, 2), Fr(2), Fr(5), Fr(7))):
    s = len(cs); N = s+2
    rows = [[Fr(0), Fr(1)] + [Fr(0)]*(N-2)] + [taylor_exp(c, N) for c in cs]
    # the max vanishing order of a nonzero combination is the least m with rank of first m+1 columns = s+1, minus nothing
    m = next(m for m in range(1, N+1) if rank([r[:m+1] for r in rows]) == s+1)
    # s+1 functions vanishing at 0: by the Wronskian a nonzero combination vanishes to order <= s+1
    check(f"toy contact: s={s}, every nonzero linear form vanishes to order <= {m} = s+1 on the curve, uniformly", m == s+1)
print("ALL PASS" if ok else "SOME FAIL")
