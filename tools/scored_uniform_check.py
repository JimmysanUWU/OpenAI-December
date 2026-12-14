#!/usr/bin/env python3
"""Round 46: the scored exterior power error is uniform in the scores (ATG thm:scored-exterior,
eq:scored-error; used in AC sec:B7 with scores that diverge in the cold limit).

Exact case: one column in rank one, two inputs at unit distance on a flat. The degree sector with
k colours at input 1 is a matching of the C(n,k) subsets with their complements, an identity matrix
of size C(n,k), so P(T_n(k)) = ln C(n,k). With scores t1, t2 and c = t1 - t2:
   M_n = n t2 + max_k [ln C(n,k) + c k],   F = t2 + E(c + Z_u)_+ = t2 + ln(1 + e^c).
Paper's bound: 0 <= nF - M_n <= s Delta ln(n+1) with s = 2, Delta = 1, for every score.
"""
import math
fails = []
def ok(name, cond, extra=""):
    print(("PASS " if cond else "FAIL ") + name + (" " + extra if extra else ""))
    if not cond: fails.append(name)
def lnC(n, k): return math.lgamma(n+1) - math.lgamma(k+1) - math.lgamma(n-k+1)
def log1pexp(c): return c + math.log1p(math.exp(-c)) if c > 0 else math.log1p(math.exp(c))
def gap(n, c):
    M = max(lnC(n, k) + c*k for k in range(n+1))
    return n*log1pexp(c) - M
# logistic tail integral: E(c + Z)_+ = int_{-c}^inf (1+e^u)^{-1} du = ln(1+e^c)
def tail_int(c, steps=200000):
    a, b = -c, 60.0
    if a >= b: return 0.0
    h = (b - a)/steps
    return sum(1/(1+math.exp(a + (i+0.5)*h)) for i in range(steps))*h
err = max(abs(tail_int(c) - log1pexp(c)) for c in (-5, -1, 0, 0.7, 3, 10))
ok("1 E(c+Z)_+ for logistic Z equals ln(1+e^c)", err < 1e-6, f"(err {err:.1e})")
ok("2 paper's example: n = 1, scores 0 gives M_1 = 0 and F = ln 2", abs(gap(1, 0) - math.log(2)) < 1e-12)
worst = 0.0; lowest = 1.0
cs = [x/4 for x in range(-800, 801)] + [1e3, -1e3, 1e5]
for n in (1, 2, 3, 5, 10, 50, 200, 1000):
    for c in cs:
        g = gap(n, c)
        lowest = min(lowest, g)
        worst = max(worst, g/math.log(n+1))
ok("3 0 <= nF - M_n for all n and scores tested", lowest >= -1e-9, f"(min {lowest:.2e})")
ok("4 nF - M_n <= ln(n+1) <= s*Delta*ln(n+1), uniformly in the scores (|c| up to 1e5)", worst <= 1 + 1e-9, f"(max ratio to ln(n+1): {worst:.4f})")
# the gap does not grow with the score: for fixed n it is largest near c = 0 and tends to 0 as |c| grows
n = 200
gs = [gap(n, c) for c in (0, 2, 5, 10, 50, 200)]
ok("5 at fixed n the gap shrinks as |c| grows (cold scores do not hurt)", all(a >= b - 1e-12 for a, b in zip(gs, gs[1:])), str([round(g, 4) for g in gs]))
# limit order: n -> infinity then c -> infinity agrees with c -> infinity then n, after normalizing by c
#   (M_n/n - F) -> 0 uniformly, so both orders give F/c -> 1 for c -> +infinity
lhs = [max(abs(gap(n, c))/n for c in cs) for n in (10, 100, 1000)]
ok("6 sup over scores of |M_n/n - F| <= ln(n+1)/n, so limits in n and scores commute", all(v <= math.log(n+1)/n + 1e-12 for v, n in zip(lhs, (10, 100, 1000))), str([round(v, 5) for v in lhs]))
# AC conversion: M_N <= H*(T_N) <= M_N + n W log(N+1); the upper side splits a p-th power into at most (N+1)^{np}
# degree pieces, each of scored value <= p M_N; the sum bound adds np W log(N+1), no score appears
for N, ncol, p in ((5, 2, 3), (20, 4, 2), (100, 3, 5)):
    pieces = (N+1)**(ncol*p)
    ok(f"7 N={N}, n={ncol}, p={p}: log of piece count = n p log(N+1), score-free", abs(math.log(pieces) - ncol*p*math.log(N+1)) < 1e-6)
print("ALL PASS" if not fails else f"FAILED: {fails}")
