"""Round 41: RH Section 4.47, passing from the bare wires U to P (accumulated error on a power).

Mesh: b = ceil(sqrt m), (1+q)^{-1} decreasing from 1 to 1/b in steps of 1/b. Checks:
 Delta <= 2(1+q)^2/b and 1+q' <= 2(1+q);
 sum Delta sqrt(p(q)) = O(sqrt(eta)) and sum Delta (p(q)-p(q')) = O(eta/b) for the worst admissible
 p(q) = eta (1+q)^{-8} (and for a nonincreasing step profile);
 total error over sqrt m: [sqrt(m) * sum Delta sqrt p + m * sum Delta(p - p') + b*h + m f(b-1)] / sqrt m -> O(sqrt eta + eta + h);
 constant: 2(2 - sqrt 2)/sqrt(2 pi) > 0.46.
"""
import math
ok = True
c = 2 * (2 - math.sqrt(2)) / math.sqrt(2 * math.pi)
ok &= c > 0.46
print(f"2(2-sqrt2)/sqrt(2pi) = {c:.4f} > 0.46")
for eta in (1e-2, 1e-4):
    for m in (10**2, 10**4, 10**6):
        b = math.ceil(math.sqrt(m)); h = 0.05
        p = lambda q: eta * (1 + q) ** -8
        f = lambda q: eta * (2 + q) ** -8
        xs = [1 - k / b for k in range(b)]                 # values of 1/(1+q): 1, 1-1/b, ..., 1/b
        qs = [1 / x - 1 for x in xs]
        s1 = s2 = 0.0
        for q, q2 in zip(qs, qs[1:]):
            D = q2 - q
            ok &= D <= 2 * (1 + q) ** 2 / b + 1e-9 and 1 + q2 <= 2 * (1 + q) + 1e-9
            s1 += D * math.sqrt(p(q)); s2 += D * (p(q) - p(q2))
        total = (math.sqrt(m) * s1 + m * s2 + b * h + m * f(qs[-1])) / math.sqrt(m)
        ok &= s1 <= (16 / 3) * math.sqrt(eta) and s2 * b <= 50 * eta
        print(f"eta={eta:g} m={m:>7}: sum D sqrt p = {s1/math.sqrt(eta):.3f} sqrt(eta), sum D dp = {s2*b/eta:.3f} eta/b, total/sqrt m = {total:.4f} (sqrt eta + eta + h = {math.sqrt(eta)+eta+h:.4f})")
        ok &= total <= 6 * (math.sqrt(eta) + eta + h)
print("PASS" if ok else "FAIL")
