"""Independent recheck of the EMW pair tables (step 1: n, n+1 powerful with 4|n; step 2: n, n+2 powerful, n odd):
each listed pair is powerful (from its own a^2 b^3 decomposition, b squarefree), and the third term of the
would-be triple has a prime factor of multiplicity exactly one (the listed witness, primality by sympy)."""
import json, math, sys
from sympy import isprime, factorint
from math import isqrt
def sqf(b): return all(e==1 for e in factorint(b).values())
def is_cube_free_sq(n, b):
    if n % (b**3): return False
    q = n // b**3; r = isqrt(q); return r*r == q
ok = True
rows = [l.rstrip('\n').split('\t') for l in open(sys.argv[1])][1:]
for n,a,b,c,d,p,hits in rows:
    n,a,b,c,d,p = map(int,(n,a,b,c,d,p))
    good = (n == a*a*b**3) and (n+1 == c*c*d**3) and sqf(b) and sqf(d) and n%4==0 and isprime(p) and (n-1)%p==0 and ((n-1)//p)%p!=0
    ok &= good
    if not good: print("FAIL step1 row", n)
print(f"step 1: {len(rows)} rows rechecked:", "PASS" if ok else "FAIL")
data = json.load(open(sys.argv[2]))
ok2 = True
for b,n,y,d,p in data['pairs']:
    good = is_cube_free_sq(n,b) and sqf(b) and (n+2 == y*y*d**3) and sqf(d) and n%2==1 and isprime(p) and (n-2)%p==0 and ((n-2)//p)%p!=0
    ok2 &= good
    if not good: print("FAIL step2 row", n)
print(f"step 2: {len(data['pairs'])} rows rechecked:", "PASS" if ok2 else "FAIL")
