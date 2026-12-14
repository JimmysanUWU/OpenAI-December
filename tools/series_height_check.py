"""Round 130: AC section H7 (prop:Hseries, lem:Hdyadic, H7b slopes).
Exact rational and p-adic valuation checks. C, 2026-12-14."""
from fractions import Fraction as Fr
import math, random

ok_all = True
def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))

def nu(x, p):
    if x == 0: return 10**9
    x = Fr(x); a, b, v = x.numerator, x.denominator, 0
    while a % p == 0: a //= p; v += 1
    while b % p == 0: b //= p; v -= 1
    return v
def binom(x, l):
    r = Fr(1)
    for i in range(l): r = r * (x - i) / (i + 1)
    return r
def nu_fact(l, p):
    v, q = 0, p
    while q <= l: v += l // q; q *= p
    return v

# 1. |binom(1/2, j)|_2 <= |4|_2^{-j}, integral at odd places
okb = all(nu(binom(Fr(1, 2), j), 2) >= -2 * j for j in range(1, 200))
oko = all(nu(binom(Fr(1, 2), j), p) >= 0 for j in range(1, 120) for p in (3, 5, 7, 11, 13))
check("1a nu_2(binom(1/2,j)) >= -2j for j < 200 (nu_2(j!) <= j)", okb)
check("1b binom(1/2,j) integral at odd places", oko)
exact = all(nu(binom(Fr(1, 2), j), 2) == -j - nu_fact(j, 2) for j in range(1, 200))
check("1c exact: nu_2(binom(1/2,j)) = -j - nu_2(j!)", exact)

# 2. sqrt(1+s) over Q_2: the binomial series converges for nu_2(s) >= 3 and the radius |4| is sharp
def series_sqrt(s, J):
    return sum(binom(Fr(1, 2), j) * Fr(s) ** j for j in range(J))
conv = all(nu(binom(Fr(1, 2), j) * Fr(8) ** j, 2) >= j for j in range(1, 150))
check("2a terms binom(1/2,j) 8^j have nu_2 >= j -> 0: converges on nu_2(s) >= 3", conv)
y = series_sqrt(8, 120); err = nu(y * y - 9, 2)
check("2b partial sums for s = 8 square to 9 to 2-adic precision >= 100", err >= 100, "nu_2(y^2-9) = %d" % err)
sq_mod = {(x * x) % 64 for x in range(64) if x % 2}
check("2c control: 1+4 = 5 is not a 2-adic square (no odd x with x^2 = 5 mod 8), so nu_2(s) = 2 fails", 5 % 8 not in {q % 8 for q in sq_mod})

# 3. tower of square roots: loss per step at most |4| (lemma), truth |2|
ok3 = True
for m in range(1, 7):
    for j in range(1, 120):
        v = nu(binom(Fr(1, 2 ** m), j), 2)
        ok3 &= v == -m * j - nu_fact(j, 2)          # exact
        ok3 &= v + (m + 2) * j >= 1                  # converges on nu_2(s) >= m+2
check("3a (1+s)^(1/2^m): nu_2 of coefficients = -mj - nu_2(j!), converges on nu_2(s) >= m+2", ok3)
check("3b the lemma's radius |4|^m (nu_2(s) >= 2m+1) lies inside the true radius nu_2(s) >= m+2 for every m >= 1",
      all(2 * m + 1 >= m + 2 for m in range(1, 50)))
# sharpness of m+2: 1 + 2^(m+1) has no 2^m-th root in Q_2 for m = 1, 2, 3
def has_root(c, n, prec=12):
    mod = 2 ** prec
    return any(pow(x, n, mod) == c % mod for x in range(1, mod, 2))
check("3c control: 1+2^(m+1) has no 2^m-th root in Z_2 for m = 1,2,3", not any(has_root(1 + 2 ** (m + 1), 2 ** m) for m in (1, 2, 3)))

# 4. binomials with fractional upper index a/e at p | e: positive log <= 2 l log|e|^-1
ok4 = True; worst = 0.0
for e in (2, 3, 4, 6, 8, 12, 9):
    for p in (2, 3):
        if e % p: continue
        ve = nu(e, p)
        for a in random.Random(e * 10 + p).sample(range(-50, 50), 12):
            if Fr(a, e).denominator == 1: continue
            for l in range(1, 70):
                v = nu(binom(Fr(a, e), l), p)
                ok4 &= -v <= 2 * l * ve
                ok4 &= nu_fact(l, p) <= l * ve
                worst = max(worst, -v / (l * ve))
check("4a nu_p(binom(a/e,l)) >= -2 l nu_p(e) and nu_p(l!) <= l nu_p(e), e in {2,3,4,6,8,9,12}", ok4, "worst ratio %.2f (bound 2)" % worst)
ok4b = all(nu(binom(Fr(a, e), l), p) >= 0 for e in (2, 4, 8) for a in range(1, 30, 2) for l in range(1, 40) for p in (3, 5, 7))
check("4b upper index in Z_p (p not dividing e): integral", ok4b)

# 5. simple-root contraction: y = u s + v y^2 with |u|,|v| <= M; root coefficients on |s| <= M^{-4}
p, k = 3, 2; M = p ** k
u = Fr(1, M); vv = Fr(1, M)                          # |u|_3 = |v|_3 = M
cat = lambda n: math.comb(2 * n, n) // (n + 1)
coef = [Fr(0)] + [cat(n - 1) * u ** n * vv ** (n - 1) for n in range(1, 60)]
# verify they solve the equation formally
ys = coef; ys2 = [sum(ys[i] * ys[n - i] for i in range(n + 1)) for n in range(60)]
solves = all(ys[n] == (u if n == 1 else 0) + vv * ys2[n] for n in range(60))
la = 4 * k                                          # a = M^-4: nu_3(a) = 4k
bound = all(nu(coef[n], p) + n * la >= la - k for n in range(1, 60))   # |c_n| a^n <= M a
check("5 root series of y = us + vy^2 (|u|,|v| = M): |c_n| a^n <= M a on a = M^-4", solves and bound)

# 6. H7b slope: i-th derivative / i! of a frame entry, then w = u(t) = t(1 + t/2)
def slope_case(rho, i, J):
    L = i + J + 1
    F = [Fr(1) / rho ** l for l in range(L)]                 # [w^l] F
    Fi = [math.comb(l, i) * F[l] for l in range(i, L)]       # [w^(l-i)] of F^(i)/i!
    uu = [Fr(0), Fr(1), Fr(1, 2)]
    out = [Fr(0)] * (J + 1); pw = [Fr(1)] + [Fr(0)] * J      # u^0
    for c in Fi:
        for j in range(J + 1): out[j] += c * pw[j]
        new = [Fr(0)] * (J + 1)
        for a in range(J + 1):
            if pw[a]:
                for b in (1, 2):
                    if a + b <= J: new[a + b] += pw[a] * uu[b]
        pw = new
    return out
worst = 0.0
for rho in (Fr(1, 2), Fr(1, 8)):
    ap = math.log(1 / rho)
    for i in (0, 5, 10, 20):
        out = slope_case(rho, i, 30)
        for j, c in enumerate(out):
            if c:
                worst = max(worst, math.log(abs(c)) / ((ap + 2) * (j + i) + 1))
check("6 log|[t^j] (F^(i)/i!)(u(t))| <= (a' + 2)(j + i) + 1 (slope a' plus the 2a_v j' of u_>)", worst <= 1.0, "max ratio %.3f" % worst)

# 7. compositions and product formula bookkeeping
check("7a number of compositions of j' is 2^(j'-1): log = O(j')", all(sum(math.comb(jp - 1, r - 1) for r in range(1, jp + 1)) == 2 ** (jp - 1) for jp in range(1, 40)))
def factor(n):
    f, d = {}, 2
    while d * d <= n:
        while n % d == 0: f[d] = f.get(d, 0) + 1; n //= d
        d += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
check("7b sum_p nu_p(e) log p = log e (weighted finite places)", all(abs(sum(v * math.log(q) for q, v in factor(e).items()) - math.log(e)) < 1e-9 for e in range(2, 3000)))
ok7c = True
for k in (2 ** 4, 2 ** 8, 2 ** 16):
    e0 = 12; orders = [2 ** g for g in range(1, int(3 * math.log2(k)) + 1)] + [e0]
    L = 1
    for o in orders: L = L * o // math.gcd(L, o)
    ok7c &= math.log(L) <= math.log(e0) + 3 * math.log(k) + 1e-9
check("7c lcm of e0 and 2-group orders up to k^3: log e = O(1 + log k)", ok7c)
# control: lcm of many distinct primes is not log-bounded in their count
P = [q for q in range(2, 200) if all(q % d for d in range(2, int(q ** .5) + 1))]
check("7d control: lcm of the primes below 200 has log ~ 200 >> log(#primes) (why 2-groups matter)", math.log(math.prod(P)) > 10 * math.log(len(P)))

print("ALL PASS" if ok_all else "SOME FAIL")
