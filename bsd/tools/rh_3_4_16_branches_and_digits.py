#!/usr/bin/env python3
"""Round 237: RH paper §§3.4.10, 3.4.15-3.4.17 (Witt lifts, branches over a number field, copying digits).

 1. §3.4.16, order of composition: for K = Q(cbrt2, omega) (Galois group S3) and p = 5, 7, 31 (unramified), the
    residue embedding u: O_K -> F_{p^f} satisfies Frob(u(sigma a)) = u(tau sigma a) for every sigma, where tau is the
    Frobenius of the prime selected by u.  This is the paper's phi (e_U W(z))_sigma = (e_{pU} W(z))_{tau sigma}.
    Control: the other order u(sigma tau a) fails for non-central tau (p = 5: a transposition; p = 7: a 3-cycle).
 2. §3.4.17, physical recovery: for an alphabet of m p-adic integers with distinct residues, the Lagrange indicators
    H_b' have p-integral coefficients, prod_{a != b}(b - a) is a unit, and the coefficient of the recovery
    polynomial prod_a (X - a)^i H_b'(X) at the symbol value b is H_b'(b) prod_{a != b}(b - a)^i.
    The hinge comparison: (sr - c - h)_+ and (sr - c - mh)_+ differ by at most (m-1)h on r > c/s, and
    (m-1)h int_{c/s}^inf dr/r^2 = (m-1)hs/c <= smh/c.
 3. §3.4.17, bits good through all digits: if B = b mod p with b idempotent (0 or 1), then B^{p^m} = b mod p^m
    (in fact mod p^{m+1}); the lowest digit of z is sum_c c [z = c mod p], and (z - lowest digit)/p is integral.
 4. §3.4.10, tap rule (3): dividing exponents by m with remainder loses at most (m-1)(b-a)/t per copy; and
    v(x^m) = m v(x) for the p-adic valuation (power-multiplicative norm).
 5. §3.4.17, probe sandwich: sufficient probes (depth s sup r per cell) minus necessary ones (s inf r) cost at most
    k s mesh Lambda(shell) in the cost model of round 227, and both tend to the copy increment as mesh -> 0.
"""
import itertools, math, sys
from fractions import Fraction
import numpy as np

rng = np.random.default_rng(237)
ok = True
def check(name, cond, info=""):
    global ok
    print(("PASS " if cond else "FAIL ") + name + (("  " + info) if info else ""))
    ok = ok and bool(cond)

# ---- finite field F_p[y]/(mod) with polynomials as tuples of coefficients (low degree first)
class FF:
    def __init__(self, p, mod):
        self.p, self.mod = p, mod  # mod: monic list low->high
        self.n = len(mod) - 1
    def red(self, c):
        c = [x % self.p for x in c]
        while len(c) > self.n:
            lead = c.pop()
            if lead:
                for i in range(self.n):
                    c[len(c) - self.n + i] = (c[len(c) - self.n + i] - lead * self.mod[i]) % self.p
        return tuple(c + [0] * (self.n - len(c)))
    def mul(self, a, b):
        c = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                c[i + j] += x * y
        return self.red(c)
    def add(self, a, b): return tuple((x + y) % self.p for x, y in zip(a, b))
    def pw(self, a, e):
        r = self.red([1]); base = a
        while e:
            if e & 1: r = self.mul(r, base)
            base = self.mul(base, base); e >>= 1
        return r
    def const(self, c): return self.red([c])

def setup(p):
    """returns field, image of cbrt2 (alpha), image of omega (w0)"""
    if p % 3 == 2:        # omega not in F_p: F_{p^2} = F_p[y]/(y^2+y+1); 2 has a unique cube root in F_p
        F = FF(p, [1, 1, 1]); alpha = next(x for x in range(p) if pow(x, 3, p) == 2)
        return F, F.const(alpha), F.red([0, 1])
    else:                 # omega in F_p
        w = next(x for x in range(2, p) if pow(x, 3, p) == 1)
        roots = [x for x in range(p) if pow(x, 3, p) == 2]
        if roots:
            F = FF(p, [0, 1]); return F, F.const(roots[0]), F.const(w)
        F = FF(p, [-2 % p, 0, 0, 1]); return F, F.red([0, 1]), F.const(w)

# Galois group of Q(cbrt2, omega): sigma_(i, e): cbrt2 -> omega^i cbrt2, omega -> omega^e
G = [(i, e) for i in range(3) for e in (1, 2)]
def compose(s, t):  # (s o t)(x) = s(t(x))
    i1, e1 = s; i2, e2 = t
    # t: c -> w^{i2} c, w -> w^{e2};  s applied: c -> w^{i1} c, w -> w^{e1}
    # s(t(c)) = s(w^{i2} c) = w^{e1 i2} w^{i1} c ; s(t(w)) = w^{e1 e2}
    return ((e1 * i2 + i1) % 3, (e1 * e2) % 3)
def image(F, alpha, w0, s, j, k):
    """u(s(c^j w^k)) for the monomial cbrt2^j omega^k"""
    i, e = s
    c_img = F.mul(F.pw(w0, i), alpha); w_img = F.pw(w0, e)
    return F.mul(F.pw(c_img, j), F.pw(w_img, k))
ok1 = True; ctrl = {}
for p in (5, 7, 31):
    F, alpha, w0 = setup(p)
    frob = lambda x: F.pw(x, p)
    ident = (0, 1)
    # tau: the element with frob(u(x)) = u(tau x) on the generators
    taus = [t for t in G if frob(alpha) == image(F, alpha, w0, t, 1, 0) and frob(w0) == image(F, alpha, w0, t, 0, 1)]
    good = len(taus) == 1
    tau = taus[0] if good else None
    alt_fail = 0
    for s in G:
        for j in range(3):
            for k in range(2):
                good &= frob(image(F, alpha, w0, s, j, k)) == image(F, alpha, w0, compose(tau, s), j, k)
                if frob(image(F, alpha, w0, s, j, k)) != image(F, alpha, w0, compose(s, tau), j, k): alt_fail += 1
    ok1 &= good
    ctrl[p] = (tau, alt_fail)
check("1 Frob(u(sigma a)) = u(tau sigma a) for all sigma in S3, p = 5, 7, 31 (paper's order tau sigma)", ok1,
      "; ".join(f"p={p}: tau={t}" for p, (t, _) in ctrl.items()))
check("1 control: the order sigma tau fails for non-central tau (p = 5, 7) and is harmless for tau = 1 (p = 31)",
      ctrl[5][1] > 0 and ctrl[7][1] > 0 and ctrl[31][1] == 0, "; ".join(f"p={p}: {f} failures" for p, (_, f) in ctrl.items()))

# 2. physical recovery
import sympy as sp
X = sp.symbols('X')
def vp(fr, p):
    fr = Fraction(fr)
    if fr == 0: return 10 ** 9
    n, d, v = fr.numerator, fr.denominator, 0
    while n % p == 0: n //= p; v += 1
    while d % p == 0: d //= p; v -= 1
    return v
ok2 = True
for p in (3, 5, 7, 11):
    for _ in range(20):
        m = int(rng.integers(2, p + 1))
        residues = rng.choice(p, size=m, replace=False)
        alph = [int(r + p * rng.integers(-20, 20)) for r in residues]
        for bprime in alph:
            H = sp.prod([(X - a) for a in alph if a != bprime]) / sp.prod([(bprime - a) for a in alph if a != bprime])
            Hc = sp.Poly(sp.expand(H), X).all_coeffs()
            ok2 &= all(vp(Fraction(int(sp.Rational(c).p), int(sp.Rational(c).q)), p) >= 0 for c in Hc)
            for b in alph:
                ok2 &= vp(math.prod(b - a for a in alph if a != b), p) == 0
                ok2 &= sp.simplify(H.subs(X, b) - (1 if b == bprime else 0)) == 0
                # coefficient of the recovery polynomial in w at the actual value: the a = b factor (X - b)^i = w^i
                # leaves H_b'(b) prod_{a != b} (b - a)^i after extracting the w-degree i part (X = b + w)
                i = int(rng.integers(0, 3)); w = sp.symbols('w')
                poly = sp.expand(sp.prod([(b + w - a) ** i for a in alph]) * H.subs(X, b + w))
                coeff = sp.Poly(poly, w).coeff_monomial(w ** i) if i > 0 else poly.subs(w, 0)
                # lowest w-degree term is w^i with coefficient H_b'(b) prod_{a != b}(b - a)^i (higher terms have degree > i)
                ok2 &= sp.simplify(coeff - H.subs(X, b) * sp.prod([(b - a) ** i for a in alph if a != b])) == 0
check("2 Lagrange indicators p-integral, prod_{a != b}(b - a) a unit, H_b'(b) = [b = b'] (alphabets with distinct residues)", ok2)
ok2b = True
for _ in range(2000):
    s_, c_, h_, m_ = rng.uniform(0.1, 3), rng.uniform(0.5, 5), rng.uniform(0.01, 1), int(rng.integers(1, 10))
    rs = np.linspace(0, 50, 2001)
    d = np.maximum(s_ * rs - c_ - h_, 0) - np.maximum(s_ * rs - c_ - m_ * h_, 0)
    ok2b &= np.all(d <= (m_ - 1) * h_ + 1e-12) and np.all(d[rs <= c_ / s_] == 0)
    ok2b &= (m_ - 1) * h_ * s_ / c_ <= s_ * m_ * h_ / c_
check("2 hinge difference <= (m-1)h on r > c/s, zero below; (m-1)h s/c <= smh/c", ok2b)

# 3. bits good through all digits
ok3 = True
for p in (2, 3, 5, 7):
    for m in range(1, 5):
        for _ in range(200):
            b = int(rng.integers(0, 2)); B = b + p * int(rng.integers(-10 ** 6, 10 ** 6))
            ok3 &= (pow(B, p ** m, p ** (m + 1)) - b) % p ** (m + 1) == 0
    for _ in range(500):
        z = int(rng.integers(-10 ** 9, 10 ** 9))
        low = sum(c * (1 if z % p == c else 0) for c in range(p))
        ok3 &= (z - low) % p == 0
check("3 B = b mod p, b idempotent => B^{p^m} = b mod p^{m+1}; lowest digit = sum_c c [z = c]; (z - low)/p integral", ok3)
ctrl3 = any((pow(2 + 3 * k, 3, 9) - 2) % 9 != 0 for k in range(1, 5))
check("3 control: for a non-idempotent residue (2 mod 3) the powering does not stabilize to it", ctrl3)

# 4. tap rule (3) and power-multiplicativity
ok4 = True
for _ in range(5000):
    mm = int(rng.integers(1, 9)); a, b = sorted(rng.uniform(-3, 3, size=2)); t = rng.uniform(1, 100)
    e = int(rng.integers(0, 1000)); q_, r_ = divmod(e, mm)
    loss = r_ * (b - a) / t
    ok4 &= loss <= (mm - 1) * (b - a) / t + 1e-15
for p in (2, 3, 5):
    for _ in range(300):
        x = Fraction(int(rng.integers(1, 10 ** 6)) * p ** int(rng.integers(0, 6)), int(rng.integers(1, 1000)))
        mm = int(rng.integers(1, 7))
        ok4 &= vp(x ** mm, p) == mm * vp(x, p)
check("4 remainder loss <= (m-1)(b-a)/t; v(x^m) = m v(x)", ok4)

# 5. probe sandwich on one shell
p_, s_, k_ = 5, 0.8, 3
w = lambda r: 1 + 0.3 * np.cos(r)
fine = np.linspace(1, p_, 400001); mid = (fine[1:] + fine[:-1]) / 2; dr = fine[1] - fine[0]
Lam = np.sum(w(mid)) * dr
diffs = []; vals = []
for mesh in (0.5, 0.1, 0.02, 0.004):
    cell = ((mid - 1) // mesh).astype(int); nc = cell.max() + 1
    sup = np.full(nc, -np.inf); inf_ = np.full(nc, np.inf)
    np.maximum.at(sup, cell, mid); np.minimum.at(inf_, cell, mid)
    suff = k_ * np.sum(s_ * sup[cell] * w(mid)) * dr
    nec = k_ * np.sum(s_ * inf_[cell] * w(mid)) * dr
    diffs.append((suff - nec, k_ * s_ * mesh * Lam)); vals.append((suff, nec))
exact = k_ * np.sum(s_ * mid * w(mid)) * dr
check("5 sufficient minus necessary probe increments <= k s mesh Lambda(shell)", all(d <= bnd + 1e-9 for d, bnd in diffs))
check("5 both tend to the copy increment k s int r dLambda as mesh -> 0", abs(vals[-1][0] - exact) < 0.01 * exact and abs(vals[-1][1] - exact) < 0.01 * exact,
      f"{vals[-1][1]:.4f} <= {exact:.4f} <= {vals[-1][0]:.4f}")

print("ALL PASS" if ok else "SOME FAIL")
sys.exit(0 if ok else 1)
