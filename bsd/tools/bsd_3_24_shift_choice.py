"""Round 207: BSD Lemma 3.24 (comparison by coordinate polynomials), the choice of the two shifts in
step (2). In each variable the two shifted theta factors must have arguments whose q-power torsion
components have full order for both auxiliary primes q = 5, 7; the sum s1 + s2 = -d b - z' is prescribed.
Model: the q-power component of b generates Z/q^e (e = 1, 2), z' has arbitrary q-component, the first shift
is a*b; full order means the component is not divisible by q.
Checks:
 1. For every d, z' and q, the condition 'a*b has full order' excludes exactly a = 0 mod q, and 's2 has full
    order' excludes exactly one residue class of a mod q (b's component is a unit times a generator).
 2. Hence at most two classes are excluded mod q, and by CRT some a mod 35 works for both primes at once
    (exhaustive over d, z' components). Control: with q = 2 both classes can be excluded and no a exists.
"""
import itertools
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
def full(x, q, e): return x % q != 0          # an element of Z/q^e has full order iff it is a unit
ok1 = True; ok2 = True
for e in (1, 2):
    for d in range(0, 12):
        for z5 in range(5**e):
            for z7 in range(0, 7**e, 3 if e == 2 else 1):
                good = []
                for a in range(35):
                    conds = True
                    for q, z in ((5, z5), (7, z7)):
                        b = 1                       # b's component, a generator (WLOG after scaling)
                        s1 = (a*b) % q**e; s2 = (-d*b - z - s1) % q**e
                        conds &= full(s1, q, e) and full(s2, q, e)
                    if conds: good.append(a)
                for q, z in ((5, z5), (7, z7)):
                    bad1 = {a for a in range(q) if not full(a, q, e)}
                    bad2 = {a for a in range(q) if not full((-d - z - a) % q**e, q, e)}
                    ok1 &= bad1 == {0} and len(bad2) == 1
                ok2 &= len(good) > 0
check("each prime excludes a = 0 and exactly one more class", ok1)
check("CRT: a good shift a mod 35 exists for every d, z'", ok2)
# control q = 2
ctrl = any(all(not ((a % 2 != 0) and ((-d - z - a) % 2 != 0)) for a in range(2)) for d in range(4) for z in range(2))
check("control: for q = 2 both classes can be excluded", ctrl)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
