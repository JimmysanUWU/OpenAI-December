"""Round 224: RH §3.4.14 (the tilt and its Witt algebra): the Witt-vector conventions the frequency projections use.
Checks (sympy, universal polynomial rings):
 1. Dwork's lemma as the text uses it: solving g_n(S) = g_n(X) + g_n(Y) and g_n(P) = g_n(X) g_n(Y) with
    g_n(X) = sum_i p^i X_i^{p^{n-i}} gives integral polynomials S_n, P_n (n <= 2, p = 2, 3).
 2. In characteristic p, multiplication by p shifts the components one place right and raises each to the p-th power:
    the Witt sum of p copies of (X_0, X_1, X_2) is congruent mod p to (0, X_0^p, X_1^p).
 3. W(F_p) = Z_p with Teichmueller digits: every integer mod p^N has a unique expansion sum p^i [x_i] with [x] the
    Teichmueller lift of x in F_p (computed as x^{p^N} mod p^N), and the lifts are multiplicative.
 4. "Multiplication by [a] multiplies each digit by a" (Def 3.76(1)): in W(F_p) = Z_p, the digits of [a] X are the
    products a x_i.
Control: the non-p-typical sums (replacing p^{n-i} by n - i + 1 in g_n) give non-integral solutions.
"""
import random
import sympy as sp
random.seed(224)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
def witt_polys(p, n, op, expo=lambda p, k: p**k):
    X = sp.symbols(f"x0:{n+1}"); Y = sp.symbols(f"y0:{n+1}")
    g = lambda Z, m: sum(p**i * Z[i]**expo(p, m - i) for i in range(m + 1))
    out = []
    for m in range(n + 1):
        target = sp.expand(g(X, m) + g(Y, m)) if op == "+" else sp.expand(g(X, m) * g(Y, m))
        rest = sp.expand(target - sum(p**i * out[i]**expo(p, m - i) for i in range(m)))
        out.append(sp.expand(rest / p**m))
    return X, Y, out
def integral(poly):
    return all(c.is_integer for c in sp.Poly(poly, *sorted(poly.free_symbols, key=str)).coeffs()) if poly.free_symbols else poly.is_integer
ok1 = all(integral(q) for p in (2, 3) for op in "+*" for q in witt_polys(p, 2, op)[2])
check("1. Witt sum and product polynomials are integral (p = 2, 3; components 0-2)", ok1)
ok2 = True
for p in (2, 3):
    X, Y, S = witt_polys(p, 2, "+")
    def wadd(a, b): return [sp.expand(Si.subs({**dict(zip(X, a)), **dict(zip(Y, b))}, simultaneous=True)) for Si in S]
    Z = sp.symbols("z0:3"); acc = list(Z)
    for _ in range(p - 1): acc = wadd(acc, list(Z))
    target = [0, Z[0]**p, Z[1]**p]
    ok2 &= all(sp.Poly(sp.expand(a - t), *Z).trunc(p).is_zero for a, t in zip(acc, target))
check("2. in characteristic p, p * (z0, z1, z2) = (0, z0^p, z1^p)", ok2)
ok3 = True; ok4 = True
for p in (2, 3, 5, 7):
    N = 6; q = p**N
    teich = {x: pow(x, p**N, q) for x in range(p)}
    ok3 &= all(teich[x] % p == x for x in range(p)) and all(teich[x]*teich[y] % q == teich[x*y % p] for x in range(p) for y in range(p))
    def digits(n):
        ds = []
        for i in range(N):
            x = n % p; ds.append(x); n = (n - teich[x]) // p
        return ds
    for _ in range(200):
        n = random.randrange(q); ds = digits(n)
        ok3 &= sum(p**i * teich[d] for i, d in enumerate(ds)) % q == n
        a = random.randrange(1, p); ok4 &= digits(teich[a] * n % q) == [a * d % p for d in ds]
check("3. W(F_p) = Z_p: unique Teichmueller-digit expansions, multiplicative lifts", ok3)
check("4. multiplying by [a] multiplies each Teichmueller digit by a", ok4)
bad = not all(integral(q) for q in witt_polys(3, 2, "+", expo=lambda p, k: k + 1)[2])
check("control: with exponents n - i + 1 in place of p^{n-i} the solutions are not integral", bad)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
