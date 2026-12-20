"""Round 42: RH Section 4.48 (the separating segment), numbers and chains.

C(a, s) = E(aZ - s)_+ (Gaussian tail at strike s).
 (i)  4 int_0^inf C(a, s) ds = 2 E(aZ)_+^2 = a^2;
 (ii) gate bound: a = 2h sqrt(log k), h = R^{-1/2} gives squared displacement 4 log k / R, i.e. distance 2 sqrt(log k/R),
      exactly the slack in (4.16);
 (iii) (4.190): 4(40 C(2,10) + int_10^inf C(2,s) ds) < 0.002, and C(2, 2z) <= e^{-z^2/2};
 (iv) reading "0.462" as 0.46^2 (extracted superscript): 0.46^2 - 0.002 = 0.2096 => distance >= 0.4578 >= 0.45;
      then 2r >= 0.45 => r/2 >= 0.1125 = 0.45/4 > 0.10, the threshold in (4.16). With the literal 0.462 the
      claim would not follow from (4.188) (d >= 0.46 gives d^2 >= 0.2116 only), so the superscript reading is forced.
"""
import math
Phi = lambda x: 0.5 * (1 + math.erf(x / math.sqrt(2)))
phi = lambda x: math.exp(-x * x / 2) / math.sqrt(2 * math.pi)
def C(a, s):        # E(aZ - s)_+ = a phi(s/a) - s (1 - Phi(s/a)) for a > 0
    z = s / a
    return a * phi(z) - s * (1 - Phi(z))
def intC(a, s0):    # int_{s0}^inf C(a, s) ds = (1/2) E(aZ - s0)_+^2
    z = s0 / a
    return 0.5 * a * a * ((1 + z * z) * (1 - Phi(z)) - z * phi(z))
ok = True
for a in (0.3, 1.0, 2.0):
    ok &= abs(4 * intC(a, 0) - a * a) < 1e-12
print("4 int C(a,s) ds = a^2 for a = 0.3, 1, 2")
for R, k in ((100, 2), (1000, 50)):
    h = R ** -0.5; a = 2 * h * math.sqrt(math.log(k))
    ok &= abs(4 * intC(a, 0) - 4 * math.log(k) / R) < 1e-12
print("gate: a = 2h sqrt(log k) gives squared displacement 4 log k / R = (2 sqrt(log k / log D))^2")
loss = 4 * (40 * C(2, 10) + intC(2, 10))
ok &= loss < 0.002
print(f"(4.190) loss = {loss:.3e} < 0.002")
for z in (0.0, 0.5, 1, 2, 4):
    ok &= C(2, 2 * z) <= math.exp(-z * z / 2) + 1e-15
print("C(2, 2z) <= e^{-z^2/2} on z in {0, .5, 1, 2, 4}")
sq = 0.46 ** 2 - 0.002; d = math.sqrt(sq); r = 0.45 / 2
ok &= d >= 0.45 and r / 2 > 0.10
print(f"0.46^2 - 0.002 = {sq:.4f}, distance >= {d:.4f} >= 0.45; r >= {r}, r/2 = {r/2:.4f} > 0.10")
print("PASS" if ok else "FAIL")
