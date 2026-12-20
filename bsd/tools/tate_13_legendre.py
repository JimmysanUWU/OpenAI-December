"""Round 182: Tate paper Lemma 13.12 and (13.1) on a nonconstant curve: the Legendre curve
E: y^2 = x(x-1)(x-t) over F_p(t), p = 3, 5, 7.
 1. Euler product over all places of P^1 (good places by point counts over F_{p^n}; t = 0, 1
    multiplicative with split/nonsplit sign read from the node; infinity additive, factor 1)
    is 1 to degree 4 (p = 3, 5) and 3 (p = 7): L = 1, so in Lemma 13.12 M = 0, T = 0, N = 1, h = 0.
    Control: wrong sign at t = 0 makes the product differ from 1.
 2. deg omega = (sum of v(Delta_min))/12 = (2 + 2 + 8)/12 = 1, so chi(B, Lie A) = 1 - deg omega = 0
    and (13.1) reads 1 = q^{chi + d - b} #D^g, i.e. d = b - chi - h = 0 and #D^g = 1, consistent
    with L(A,1) = 1 = q^{chi+d} R #D^g / #T(k0)^2.
"""
import itertools
from fractions import Fraction
import sympy as sp
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1

def irreducibles(p, n):
    """monic irreducible polynomials of degree n over F_p, as coefficient tuples (low..high)"""
    X = sp.symbols('X'); out = []
    for c in itertools.product(range(p), repeat=n):
        f = sp.Poly([1] + list(c), X, modulus=p)
        if f.is_irreducible: out.append(f)
    return out

class Fq:
    """F_{p^n} = F_p[X]/(m)"""
    def __init__(self, p, m):
        self.p = p; self.m = [int(c) % p for c in m.all_coeffs()]  # high..low, monic
        self.n = len(self.m) - 1
    def mul(self, a, b):
        p, n = self.p, self.n
        r = [0]*(2*n - 1)
        for i, x in enumerate(a):
            if x:
                for j, y in enumerate(b): r[i + j] = (r[i + j] + x*y) % p
        # reduce, low..high representation; m high..low monic
        low = self.m[::-1]
        for k in range(2*n - 2, n - 1, -1):
            c = r[k]
            if c:
                for j in range(n + 1): r[k - n + j] = (r[k - n + j] - c*low[j]) % p
        return r[:n]
    def pow(self, a, e):
        res = [1] + [0]*(self.n - 1); base = a
        while e:
            if e & 1: res = self.mul(res, base)
            base = self.mul(base, base); e >>= 1
        return res
    def elems(self):
        return [list(c) for c in itertools.product(range(self.p), repeat=self.n)]

def legendre_trace(F, tv):
    """a_v = -sum_x chi(x(x-1)(x-t_v)) over the residue field F"""
    p, n = F.p, F.n; q = p**n; s = 0
    one = [1] + [0]*(n - 1)
    for x in F.elems():
        xm1 = x[:]; xm1[0] = (xm1[0] - 1) % p
        xmt = [(x[i] - tv[i]) % p for i in range(n)]
        y = F.mul(F.mul(x, xm1), xmt)
        if any(y):
            c = F.pow(y, (q - 1)//2)
            s += 1 if c == one else -1
    return -s

def mul(A, B, D): return [sum(A[i]*B[k - i] for i in range(k + 1)) for k in range(D + 1)]
def inv(A, D):
    R = [Fraction(1, 1)/A[0]] + [Fraction(0)]*D
    for k in range(1, D + 1): R[k] = -sum(A[i]*R[k - i] for i in range(1, k + 1))/A[0]
    return R

X = sp.symbols('X')
for p, DEG in [(3, 4), (5, 4), (7, 3)]:
    eps0 = 1 if pow(p - 1, (p - 1)//2, p) == 1 else -1   # t = 0: y^2 ~ -x^2 split iff -1 is a square
    eps1 = 1                                              # t = 1: y^2 ~ (x-1)^2, always split
    results = {}
    for e0 in (eps0, -eps0):
        prod = [Fraction(1)] + [Fraction(0)]*DEG
        for n in range(1, DEG + 1):
            for f in irreducibles(p, n):
                if n == 1:
                    root = (-int(f.all_coeffs()[-1])) % p
                    if root == 0:
                        loc = [1, -e0] + [0]*(DEG - 1); prod = mul(prod, inv(loc, DEG), DEG); continue
                    if root == 1:
                        loc = [1, -eps1] + [0]*(DEG - 1); prod = mul(prod, inv(loc, DEG), DEG); continue
                F = Fq(p, f)
                if n == 1: tv = [(-int(f.all_coeffs()[-1])) % p]
                else: tv = [0, 1] + [0]*(n - 2)      # the class of X is a root of f
                a = legendre_trace(F, tv)
                loc = [0]*(DEG + 1); loc[0] = 1; loc[n] -= a
                if 2*n <= DEG: loc[2*n] += p**n
                prod = mul(prod, inv(loc, DEG), DEG)
        # place at infinity: additive (I_2^*), factor 1
        results[e0] = prod
    check(f"p = {p}: Euler product of the Legendre curve is 1 to degree {DEG}",
          results[eps0] == [1] + [0]*DEG)
    check(f"p = {p}: control, wrong sign at t = 0 gives a nonzero term", results[-eps0] != [1] + [0]*DEG)

s, x = sp.symbols('s x')
t = sp.symbols('t')
D_aff = sp.factor(sp.discriminant(x*(x - 1)*(x - t), x)*16)
D_inf = sp.factor(sp.discriminant(x*(x - s)*(x - s**2), x)*16)
v_0 = sp.Poly(D_aff, t).monoms()[-1][0]
v_1 = sp.roots(sp.Poly(D_aff, t)).get(1, 0)
v_inf = sp.Poly(D_inf, s).monoms()[-1][0]
check("v(Delta) at 0, 1, infinity = 2, 2, 8 (model at infinity minimal: 8 < 12)", (v_0, v_1, v_inf) == (2, 2, 8),
      f"{(v_0, v_1, v_inf)}")
check("deg omega = 1, chi = 1 - deg omega = 0, d = b - chi - h = 0", (v_0 + v_1 + v_inf) == 12)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
