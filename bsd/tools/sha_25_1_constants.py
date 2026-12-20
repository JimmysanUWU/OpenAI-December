"""Round 138: Ш §25.1, consistency of the constants and two structural facts.

Checks:
  - with D = P^B, h = .01 L/g, L = log P and y encoded by 2g log2 D bits (entropy 2g log D nats), the flag norm
    ||f_y||^2 = 2g log D/h = 200 B g^2 is bounded in P and equals k* = 200 B g^2, the digit count of §23.1;
  - Example 25.2: recodings compose additively, U_{-beta z} U_{beta(z + t)} = U_{beta t}, independent of z (on Z/N);
  - Def 25.4: a lower-triangular invertible matrix in the degree basis carries each final interval of degrees onto
    itself, so it preserves every nondecreasing offset flag (random exact integer matrices).
"""
import math, random
from fractions import Fraction as Fr
random.seed(138)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)

good = True
for g in (1, 2, 5):
    for B in (10**5, 10**6):
        for P in (1e3, 1e9, 1e50):
            L = math.log(P)
            logD = B*L; h = .01*L/g
            norm2 = 2*g*logD/h
            good &= abs(norm2 - 200*B*g*g) < 1e-6*norm2
check(good, "||f_y||^2 = 2g log D/h = 200 B g^2, independent of P, and equal to k* = 200 B g^2 of §23.1")


good = True
for N in (8, 64, 360):
    for _ in range(200):
        beta, z, t = random.randrange(N), random.randrange(N), random.randrange(N)
        Uc = lambda b: (lambda y: (y - b) % N)
        y = random.randrange(N)
        good &= Uc(-beta*z)(Uc(beta*(z + t))(y)) == Uc(beta*t)(y)
check(good, "Example 25.2: U_{-beta z} U_{beta(z+t)} = U_{beta t} for every z")

good = True
for _ in range(100):
    k = random.randint(2, 7)
    T = [[Fr(random.randint(-5, 5)) if j < i else (Fr(random.choice([1, -1, 2])) if j == i else Fr(0)) for j in range(k)] for i in range(k)]
    # columns indexed by degree; lower triangular means degree i maps into degrees >= i
    for m in range(k):
        for i in range(m, k):
            col = [T[r][i] for r in range(k)]
            good &= all(col[r] == 0 for r in range(m))      # image of e_i (i >= m) lies in span{e_r: r >= m}
check(good, "Def 25.4: a lower-triangular invertible T maps each final interval of degrees into (hence onto) itself")
print("ALL PASS" if ok_all else "SOME FAIL")
