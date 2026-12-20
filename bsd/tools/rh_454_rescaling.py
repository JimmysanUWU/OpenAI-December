"""Round 44: RH Section 4.54 (rescaling along scales, proof of (4.194) in Prop 4.136).

Toy model of the telescoping: means b_i(u) with b_{i+1}(u) <= b_i(u) + lam_i F0/W, b_i convex, b_i(0) = 0,
Lipschitz. Then b_i + (F0/W) sum_{j>=i} lam_j is nonincreasing, b = lim b_i, c = inf_u b(u)/u = b'(0+), and
ct - b_i(lam_i t)/lam_i <= (F0/W) sum_{j>=i} lam_j / lam_i -> F0/W when lam_{i+1}/lam_i -> 0.
Control: with lam_{i+1}/lam_i -> 1/2 (ratio not tending to 0) the tail ratio tends to 2, so the bound F0/W fails.
"""
import math, random
random.seed(44)
ok = True
F0W = 0.7
for name, lam in (("lam_i = e^{-i^2}", [math.exp(-i * i) for i in range(25)]),):
    ratios = []
    for i in range(1, 15):
        tail = sum(lam[j] for j in range(i, 25)) / lam[i]
        eta = max(lam[j + 1] / lam[j] for j in range(i, 24))
        ratios.append(tail)
        ok &= 1 <= tail <= 1 / (1 - eta) + 1e-12
    ok &= abs(ratios[-1] - 1) < 1e-6
    print(f"{name}: tail ratio sum_(j>=i) lam_j/lam_i = {ratios[0]:.4f}, ..., {ratios[-1]:.8f} -> 1, within 1/(1-eta_i)")
lam = [2.0 ** -i for i in range(60)]
tail = sum(lam[10:]) / lam[10]
ok &= abs(tail - 2) < 1e-9
print(f"control lam_i = 2^-i: tail ratio = {tail:.4f} (not 1), so the mean bound would be 2 F0/W instead of F0/W")
# monotone quantity and slope: generic convex b with b(0)=0 has inf b(u)/u = right derivative
for _ in range(100):
    a1, a2 = random.uniform(0, 2), random.uniform(0, 2)
    bb = lambda u: a1 * u + a2 * u * u
    c = min(bb(u) / u for u in [10 ** -k for k in range(1, 9)])
    ok &= abs(c - a1) < 1e-6
    for i in range(1, 10):
        li = math.exp(-i * i)
        ok &= bb(li * 1.0) >= c * li - 1e-15
print("inf_u b(u)/u = b'(0+) and b(lam_i t) >= c lam_i t checked for convex b with b(0) = 0")
# monotonicity of b_i + tail given b_{i+1} <= b_i + lam_i F0/W
lamE = [math.exp(-i * i) for i in range(30)]
bi = 1.0
for i in range(20):
    nxt = bi + lamE[i] * F0W * random.random()
    q_i = bi + F0W * sum(lamE[i:]); q_n = nxt + F0W * sum(lamE[i + 1:])
    ok &= q_n <= q_i + 1e-15
    bi = nxt
print("b_i + (F0/W) sum_{j>=i} lam_j nonincreasing along the recursion")
print("PASS" if ok else "FAIL")
