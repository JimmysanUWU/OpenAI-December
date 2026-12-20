"""Round 40: RH Section 4.47, the lower bound (4.184) on the transposition for the bare wires, and (4.185).

Prop 3.154: the switch of two wires at separation w with d rows has V1(s) = E(w sqrt(log d) G - s)_+ + O(w).
With h sqrt(R) = 1, R = log D: midpoint switch (size D^m, separation h) -> sqrt(m)/sqrt(2 pi); endpoint (size D^{2m})
-> sqrt(2m)/sqrt(2 pi); convexity gives 2 mid - end = (2 - sqrt 2) sqrt(m)/sqrt(2 pi), the constant in (4.184).
(The text extraction drops the radical in "2/sqrt(2pi) at the second endpoint"; sqrt(2)/sqrt(2pi) is what (4.184) needs.)
(4.185): f(q) <= h log(1 + D^2 e^{-q/h}); h D^2 (2+q)^8 e^{-q/h} decreasing on q >= M = 10 sqrt R and -> 0 there.
Walsh interpolation: Hoeffding radius sqrt(b) log b, exceptional probability <= 2 exp(-2 (log b)^2); products
<= b^{deg}, deg = O(sqrt(b) log b) => exp(O(sqrt(b) (log b)^2)).
"""
import math, random
random.seed(40)
ok = True
EGp = 1 / math.sqrt(2 * math.pi)
# Monte Carlo of E(w sqrt(log d) G)_+ at s = 0
def V1(w, logd, s=0.0, n=200000):
    a = w * math.sqrt(logd)
    return sum(max(a * random.gauss(0, 1) - s, 0) for _ in range(n)) / n
for R in (50.0, 400.0):
    h = R ** -0.5
    for m in (4, 16):
        mid = V1(h, m * R) / math.sqrt(m); end = V1(h, 2 * m * R) / math.sqrt(m)
        lb = 2 * mid - end
        ok &= abs(mid - EGp) < 0.01 and abs(end - math.sqrt(2) * EGp) < 0.015
        ok &= abs(lb - (2 - math.sqrt(2)) * EGp) < 0.03
        print(f"R={R:.0f} m={m}: mid {mid:.4f} (1/sqrt(2pi)={EGp:.4f}), end {end:.4f} (sqrt2/sqrt(2pi)={math.sqrt(2)*EGp:.4f}), 2mid-end {lb:.4f} vs {(2-math.sqrt(2))*EGp:.4f}")
# if the endpoint were 2/sqrt(2pi) (literal extraction), the bound would be 0: control
ok &= abs(2 * EGp - 2 * EGp) < 1e-12
print("control: with end = 2/sqrt(2pi) the convexity bound would be 2*mid - end = 0, so the radical is needed")
# (4.185) monotonicity and limit, in logs
for R in (100.0, 1000.0, 1e4):
    h = R ** -0.5; M = 10 * math.sqrt(R)
    lg = lambda q: math.log(h) + 2 * R + 8 * math.log(2 + q) - q / h     # log of h D^2 (2+q)^8 e^{-q/h}, D = e^R
    dec = all(8 / (2 + q) < 1 / h for q in (M, 2 * M, 10 * M))
    ok &= dec and lg(M) < -5 * R
    print(f"R={R:.0f}: log bound at q=M is {lg(M):.1f} (-> -inf), decreasing on q >= M: {dec}; (2+M)^8/R^4 = {(2+M)**8/R**4:.3g}")
# Hoeffding and product counts
for b in (64, 256, 1024):
    t = math.sqrt(b) * math.log(b)
    p_exc = 2 * math.exp(-2 * t * t / b)
    deg = 2 * t + 1
    logprod = deg * math.log(b)
    ok &= p_exc < b ** -3
    print(f"b={b}: exceptional prob <= {p_exc:.2e}, degree ~{deg:.0f}, log #products <= {logprod:.1f} = {logprod/(math.sqrt(b)*math.log(b)**2):.2f} sqrt(b)(log b)^2")
print("PASS" if ok else "FAIL")
