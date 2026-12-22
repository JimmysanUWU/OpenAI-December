#!/usr/bin/env python3
"""Round 230: RH paper §3.6.10 (Lemma 3.130, packets at high frequencies): the parameter bookkeeping.

The proof starts from packets with aX <= Cmt and deficit H* <= Cmt, and has a claim: for large g one can pass to
    aX <= A + C{mg + g^2 (H* + g)},   deficit <= m e^{-g}.
It applies the claim with a fixed large g0, then g = sqrt(t), then g = 3t, and concludes aX <= C m t and deficit
<= e^{-t} when t^3 <= m <= 2 e^{t/2}.  We check:
 1. the range t^3 <= m <= 2 e^{t/2} contains a power of two for all t >= t0 (we find t0) and m a = e^t;
 2. the three applications give A/(mt) bounded uniformly in t and both extremes of m, and final deficit <= e^{-t};
 3. controls: dropping the first or the middle application makes A/(mt) grow without bound; the last g must be at
    least 1.5 t + log 2 (so 3t has room, t does not suffice); without m >= t^3 the last step's g^3 term is not O(mt);
 4. inside the claim's proof: b = O(mg) columns make 2^{mn} e^{Cmg} <= beta 2^{mn+b} with beta = e^{-10g};
    g^2 (b+m) beta = O(mg); the deficit O((b+m) beta) leaves room below m e^{-g}; the marker count d*b = O(mg)
    and the loss bound give the increment C{mg + g^2 (H* + g)}.
 5. the marker step: x_j/B_j within A'g e^{-A'g} of the bit and the High bound C m (10g) + m w (w = log of that
    distance, negative) is below log beta = -10g once A' > 10 C + 10 + o(1); fails for small A'.
"""
import math, sys

ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

# 1. powers of two in range
def has_pow2(t):
    lo, hi = math.log2(t ** 3), math.log2(2) + t / 2 / math.log(2)
    return math.floor(hi) >= math.ceil(lo)
t0 = next(t for t in [x / 10 for x in range(10, 2000)] if all(has_pow2(s) for s in [t + k / 10 for k in range(0, 3000)]))
check("1 t^3 <= m <= 2e^{t/2} contains a power of two for all t >= t0", t0 < 40, f"t0 = {t0}")

# 2. three applications (log-space to avoid overflow for huge m)
def run(t, logm, C=1.0, g0=20.0, steps=("g0", "sqrt", "3t"), K0=1.0):
    # everything divided by m t; the deficit kept as a logarithm (it underflows for large t)
    a = K0; logH = math.log(K0) + logm + math.log(t)
    for s in steps:
        g = {"g0": g0, "sqrt": math.sqrt(t), "3t": 3 * t, "t": t, "2t": 2 * t, "1.5t": 1.5 * t}[s]
        Hm = math.exp(logH - logm) if logH - logm < 700 else float("inf")   # H / m
        a = a + C * (g / t + g * g * (Hm / t + g * math.exp(-logm) / t))
        logH = logm - g
    return a, math.exp(min(logH + t, 700))

worstA = 0; worstH = 0
for t in [40, 60, 100, 200, 400, 700, 2000, 5000]:
    for logm in (3 * math.log(t), math.log(2) + t / 2):
        for C in (1.0, 5.0):
            a, hh = run(t, logm, C)
            worstA = max(worstA, a / C); worstH = max(worstH, hh)
# the first application adds g0^2 * H* = g0^2 C m t, so the bound is about g0^2 (fixed): test that it does not grow
late = max(run(t, lm, C)[0] / C for t in (700, 2000, 5000) for lm in (3 * math.log(t), math.log(2) + t / 2) for C in (1.0, 5.0))
early = max(run(t, lm, C)[0] / C for t in (40, 60) for lm in (3 * math.log(t), math.log(2) + t / 2) for C in (1.0, 5.0))
check("2 three applications: A/(Cmt) bounded uniformly in t and m at both ends (about g0^2 + O(1))", late <= early * 1.05 and worstA < 450,
      f"max {worstA:.2f}; t=40..60: {early:.1f}, t=700..5000: {late:.1f}")
check("2 final deficit m e^{-3t} <= e^{-t}", worstH <= 1, f"max ratio to e^-t {worstH:.2e}")

# 3. controls
# without the middle step the last application adds 9 t^2 * m e^{-g0} / (m t) = 9 t e^{-g0}: it grows, but only once
# t is comparable to e^{g0}; so test far out
grow_nomid = [run(t, 3 * math.log(t), steps=("g0", "3t"))[0] for t in (1e3, 1e9, 1e12)]
grow_nofirst = [run(t, 3 * math.log(t), steps=("sqrt", "3t"))[0] for t in (100, 400, 1600)]
check("3 control: without the middle application A/(mt) grows with t", grow_nomid[2] > 5 * grow_nomid[0],
      " ".join(f"{x:.1f}" for x in grow_nomid))
check("3 control: without the first application A/(mt) grows with t", grow_nofirst[2] > 5 * grow_nofirst[0],
      " ".join(f"{x:.1f}" for x in grow_nofirst))
# minimal last g: need m e^{-g} <= e^{-t} at m = 2e^{t/2}
okg = all(run(t, math.log(2) + t / 2, steps=("g0", "sqrt", "t"))[1] > 1 for t in (40, 100, 400))
okg2 = all(run(t, math.log(2) + t / 2, steps=("g0", "sqrt", "2t"))[1] <= 1 for t in (40, 100, 400))
check("3 last g = t fails, g = 2t already works (threshold 1.5t + log 2), so 3t has room", okg and okg2)
# without m >= t^3: take m = t (far below t^3): the g^3 = 27 t^3 term dominates
small_m = [run(t, math.log(t))[0] for t in (100, 400, 1600)]
check("3 control: with m = t (not >= t^3) A/(mt) grows like t", small_m[2] > 10 * small_m[0], " ".join(f"{x:.1f}" for x in small_m))

# 4. inside the claim
ok4 = True
for g in (20, 40, 80):
    for logm in (5, 20, 60):
        m = math.exp(logm); Cc = 3.0
        beta_log = -10 * g
        b = math.ceil((Cc * m * g + 10 * g) / math.log(2))      # columns needed
        ok4 &= b <= (Cc + 1) * m * g / math.log(2) + 1        # b = O(mg)
        # 2^{mn} e^{C m g} <= beta * 2^{mn + b}  <=>  C m g <= -10 g + b log 2
        ok4 &= Cc * m * g <= beta_log + b * math.log(2) + 1e-6
        # g^2 (b + m) beta = O(m g): in log form
        ok4 &= 2 * math.log(g) + math.log(b + m) + beta_log <= math.log(m * g)
        # deficit (b + m) beta <= m e^{-g} / 2
        ok4 &= math.log(b + m) + beta_log <= logm - g - math.log(2)
        # increment: C(m + d b) + C g^2 (H* + 10 d g) <= C' {m g + g^2 (H* + g)} for d <= 4
        for Hs in (0.0, m, m * g):
            d = 4
            lhs = (m + d * b) + g * g * (Hs + 10 * d * g)
            rhs = m * g + g * g * (Hs + g)
            ok4 &= lhs <= 41 * rhs
check("4 claim bookkeeping: b = O(mg), prefix bound, g^2(b+m)beta = O(mg), deficit below m e^-g, increment form", ok4)

# 5. marker step
def high_ok(Ap, Cc, g, m=1):
    w = math.log(Ap * g) - Ap * g
    return Cc * m * 10 * g + m * w <= -10 * g
ok5 = all(high_ok(10 * Cc + 12, Cc, g, m) for Cc in (1, 3, 10) for g in (5, 20, 100) for m in (1, 4, 64))
ctrl5 = not high_ok(5, 1, 20)
check("5 marker within A'g e^{-A'g}; the High token output is within beta = e^{-10g} once A' >= 10C + 12 (any m >= 1, g >= 5)", ok5)
check("5 control: A' = 5 with C = 1 fails", ctrl5)

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
