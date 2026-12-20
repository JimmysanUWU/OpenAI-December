"""Round 206: RH Def 6.59 (Zhang's metric on the origin line): the canonical height it produces scales by
four under doubling and differs by a bounded amount from half the naive height of X(R). Tate's limit on
y^2 = x^3 + 17 (rank 2, generators R1 = (-2, 3), R2 = (-1, 4)), exact rationals.
Checks:
 1. h_n(P) = h(x(2^n P)) / (2 * 4^n) converges with |h_(n+1) - h_n| <= C/4^n, C bounded (the 1/4
    contraction of Zhang's iteration applied to a bounded difference of metrics).
 2. hhat(2P) = 4 hhat(P) and the parallelogram law hhat(P+Q) + hhat(P-Q) = 2 hhat(P) + 2 hhat(Q) to the
    accuracy of the limit.
 3. |hhat(P) - h(x(P))/2| stays bounded over the points a R1 + b R2, |a|, |b| <= 2 (the "bounded amount").
 Control: with 2*hhat in place of hhat the difference from h(x)/2 grows like hhat (several times the bound).
"""
import math
from fractions import Fraction as Fr
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
def add(P, Q):
    if P is None: return Q
    if Q is None: return P
    if P[0] == Q[0]:
        if P[1] + Q[1] == 0: return None
        l = 3*P[0]**2/(2*P[1])
    else:
        l = (Q[1] - P[1])/(Q[0] - P[0])
    x3 = l*l - P[0] - Q[0]; return (x3, l*(P[0] - x3) - P[1])
neg = lambda P: (P[0], -P[1])
def mul(n, P):
    R = None; Q = P if n >= 0 else neg(P); n = abs(n)
    while n:
        if n & 1: R = add(R, Q)
        Q = add(Q, Q); n >>= 1
    return R
def h(x): return math.log(max(abs(x.numerator), abs(x.denominator)))
def hhat(P, N=5):
    seq = []; Q = P
    for n in range(N + 1):
        seq.append(h(Q[0])/(2*4**n)); Q = add(Q, Q)
    return seq
R1, R2 = (Fr(-2), Fr(3)), (Fr(-1), Fr(4))
s = hhat(R1, 7); d = [abs(s[i + 1] - s[i]) for i in range(len(s) - 1)]
scaled = [d[i]*4**i for i in range(len(d))]
check("Tate's limit: |h_(n+1) - h_n| <= C/4^n with C bounded", max(scaled) < 2,
      "4^n |h_(n+1) - h_n| = " + ", ".join(f"{v:.3f}" for v in scaled))
H = lambda P: hhat(P, 5)[-1]
hP, hQ = H(R1), H(R2)
ok2 = abs(H(add(R1, R1)) - 4*hP) < 1e-3 and abs(H(add(R1, R2)) + H(add(R1, neg(R2))) - 2*hP - 2*hQ) < 1e-3
check("hhat(2P) = 4 hhat(P) and the parallelogram law", ok2, f"hhat(R1) = {hP:.6f}, hhat(R2) = {hQ:.6f}")
diffs = []; raw = []
for a in range(-2, 3):
    for b in range(-2, 3):
        P = add(mul(a, R1), mul(b, R2))
        if P is None: continue
        hh = H(P); diffs.append(abs(hh - h(P[0])/2)); raw.append((hh, abs(2*hh - h(P[0])/2)))
check("|hhat - h(x)/2| bounded over the points a R1 + b R2", max(diffs) < 3, f"max {max(diffs):.3f} over {len(diffs)} points")
big = max(r for _, r in raw)
check("control: without the factor 1/2 the difference is several times larger and grows with the height", big > 3*max(diffs), f"max {big:.1f}")
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
