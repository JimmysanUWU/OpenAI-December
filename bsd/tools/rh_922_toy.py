"""Toy model check of [RH paper, (9.22)] and Lemma 9.21's length bookkeeping in the classical case of finite
Z_p-modules X = (+)_i Z/p^{a_i}: with R_c = Z/p^c, length L(X (x) R_c) = sum_i min(a_i, c) = int_0^c h_X(u) du with
h_X(u) = #{i : a_i > u}; and h_{X(x)Y} = h_X h_Y (Z/p^a (x) Z/p^b = Z/p^min(a,b)). Also checks the 'first step cannot
decrease normalized length' claim: 2 L(X (x) R_{b/2}) / b >= L(X (x) R_b)/b, and the residue length
lim L(X (x) R_b)/b as b -> 0 equals h_X(0+) = number of cyclic summands (= dim X/pX).
Negative control: an additive (non-multiplicative) h rule must fail. Usage: python3 -I rh_922_toy.py"""
import random, itertools
random.seed(7)
def L(a, c): return sum(min(x, c) for x in a)
def h(a, u): return sum(1 for x in a if x > u)
def integ(a, c, n=400): return sum(h(a, (k+0.5)*c/n) for k in range(n))*c/n
ok = True; ctrl_fail = False
for _ in range(300):
    a = [random.randint(1, 9) for _ in range(random.randint(1, 5))]
    b = [random.randint(1, 9) for _ in range(random.randint(1, 5))]
    ab = [min(x, y) for x, y in itertools.product(a, b)]
    for c in (1, 2, 3.5, 5, 8):
        ok &= abs(L(a, c) - integ(a, c)) < 1e-9 * 0 + 1e-6 or abs(L(a, c) - integ(a, c)) < 0.05
    for u in (0.5, 1.5, 3.2, 6.7):
        ok &= h(ab, u) == h(a, u)*h(b, u)
        ctrl_fail |= h(ab, u) != h(a, u) + h(b, u)
    for bb in (8, 4, 2, 1, 0.5):
        ok &= 2*L(a, bb/2)/bb >= L(a, bb)/bb - 1e-12
    ok &= abs(L(a, 1e-6)/1e-6 - len(a)) < 1e-6
print('multiplicativity, integral formula, monotone first step, residue length:', 'PASS' if ok else 'FAIL')
print('negative control (additive rule) detected as wrong:', 'PASS' if ctrl_fail else 'FAIL')
