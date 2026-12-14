"""Round 62: ATG modular:lem:templates and modular:cor:batch-templates
(L1344-1437), the separate precision bounds for wire substitutions.

1 Lemma arithmetic: with M > max(M0 + 3, log2 D_X + 2) and 0 < delta <= 1,
  2^{-(c_L+1)m} + m^k 2^{(delta+M0-c_L-M)m} <= 2^{-c_L m} and
  D_X^m (Mm+1) <= 2^{Mm} hold for all m beyond a threshold that depends on
  (M0, D_X, k) only, never on c_L, c_H or delta (the lemma's uniformity claim).
2 Re-expansion at the output: an integer multiple of 2^{c_H m} bounded by
  2^{(c_H+M)m} has a signed-binary expansion with places in [c_H m, (c_H+M)m];
  a multiple of 2^{-(c_L+M)m} bounded by 2^{-c_L m} has places in
  [-(c_L+M)m, -c_L m]; at most Mm+1 places each.
3 Corollary, exactly in rationals: random factors X_i = Z_i + G_i + L_i of
  widths m_i (G_i in 2^{c_H m_i} Z, |G_i| <= 2^{(c_H+M)m_i}, L_i in
  2^{-(c_L+M)m_i} Z with |L_i| <= 2^{-c_L m_i}, X_i 0/1 vectors), Kronecker
  product, keep terms with low width <= alpha B and high width <= alpha B.
  The discarded part splits as E1 + E2 with |E1| <= 2^{(2-alpha c_L)B} and
  E2 in 2^{ceil((alpha c_H - c_L - M)B)} Z.
4 Control for the grouping remark: bounding the low-error terms factor by
  factor with |Z_i|, |G_i| in place of |X_i - L_i| gives a bound that grows
  with c_H, so the paper's grouping of Z + G is what keeps the bound free
  of the high scale.
"""
import itertools, math, random
from fractions import Fraction as F
random.seed(62)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# 1
uni = True; thresholds = {}
for M0 in (1, 3, 6):
    for DX in (4, 16, 64):
        for k in (3, 4):
            M = max(M0 + 3, math.floor(math.log2(DX) + 2) + 1)
            def good(m, cL, delta):
                lhs = 2.0**(-(cL+1)*m) + m**k * 2.0**((delta+M0-cL-M)*m)
                return lhs <= 2.0**(-cL*m) and DX**m*(M*m+1) <= 2**(M*m)
            m0 = next(m for m in range(1, 400) if all(good(mm, 1, 1.0) for mm in range(m, m+200)))
            for cL in (1, 5, 40):
                for delta in (0.01, 0.5, 1.0):
                    uni &= all(good(m, cL, delta) for m in range(m0, m0+300))
            thresholds[(M0, DX, k)] = m0
check(f"1 lemma inequalities hold past a threshold independent of c_L, delta (thresholds {sorted(set(thresholds.values()))})", uni)

# 2
def sbin_places(v, unit):
    """signed binary (non-adjacent form) places of integer v/unit, returned as exponents of 2 relative to unit"""
    n = v / unit; assert n.denominator == 1; n = int(n); out = []; e = 0
    while n:
        if n & 1:
            d = 2 - (n % 4); out.append(e); n -= d
        n //= 2; e += 1
    return out
pl_ok = True
for _ in range(3000):
    m, cH, cL, M = random.randint(1, 6), random.randint(1, 4), random.randint(1, 4), random.randint(1, 4)
    g = random.randint(-2**(M*m), 2**(M*m)) * 2**(cH*m)
    places = [p + cH*m for p in sbin_places(F(g), F(2**(cH*m)))]
    pl_ok &= all(cH*m <= p <= (cH+M)*m for p in places) and len(places) <= M*m+1
    low = F(random.randint(-2**(M*m), 2**(M*m)), 2**((cL+M)*m))
    places = [p - (cL+M)*m for p in sbin_places(low, F(1, 2**((cL+M)*m)))]
    pl_ok &= all(-(cL+M)*m <= p <= -cL*m for p in places) and len(places) <= M*m+1
check("2 output re-expansion: high places in [c_H m, (c_H+M)m], low places in [-(c_L+M)m, -c_L m], at most Mm+1 each", pl_ok)

# 3, 4
def kron(a, b): return [x*y for x in a for y in b]
cor_ok = True; ctrl = 0; trials = 0
for trial in range(60):
    cL, cH, M = random.randint(2, 4), random.randint(2, 8), random.randint(1, 3)
    alpha = random.choice([F(1, 3), F(1, 2), F(2, 3)])
    widths = [random.randint(1, 2) for _ in range(random.randint(2, 4))]
    B = sum(widths) + random.randint(0, 1)
    fac = []
    for m in widths:
        n = 2**m
        X = [F(random.randint(0, 1)) for _ in range(n)]
        G = [F(random.randint(-2**(M*m), 2**(M*m)) * 2**(cH*m)) for _ in range(n)]
        L = [F(random.randint(-2**(M*m), 2**(M*m)), 2**((cL+M)*m)) for _ in range(n)]
        Z = [x - g - l for x, g, l in zip(X, G, L)]
        fac.append((m, X, Z, G, L))
    total = None; E1 = None; E2 = None; naive = F(0)
    for choice in itertools.product(range(3), repeat=len(fac)):
        vec = [F(1)]
        for (m, X, Z, G, L), c in zip(fac, choice): vec = kron(vec, (Z, G, L)[c])
        wl = sum(f[0] for f, c in zip(fac, choice) if c == 2); wh = sum(f[0] for f, c in zip(fac, choice) if c == 1)
        if wl > alpha*B:
            E1 = vec if E1 is None else [a+b for a, b in zip(E1, vec)]
            nb = F(1)
            for f, c in zip(fac, choice): nb *= max(abs(x) for x in (f[2], f[3], f[4])[c])
            naive += nb
        elif wh > alpha*B:
            E2 = vec if E2 is None else [a+b for a, b in zip(E2, vec)]
    trials += 1
    b1 = 2.0**((2 - float(alpha)*cL)*B)
    if E1 is not None: cor_ok &= max(abs(float(x)) for x in E1) <= b1 + 1e-12
    if E2 is not None:
        e = math.ceil((alpha*cH - cL - M)*B)
        cor_ok &= all((x / F(2)**e).denominator == 1 for x in E2) if e >= 0 else all((x * F(2)**(-e)).denominator == 1 for x in E2)
    if E1 is not None and float(naive) > b1: ctrl += 1
check(f"3 corollary error split: |E1| <= 2^((2-alpha c_L)B), E2 in 2^ceil((alpha c_H-c_L-M)B) Z ({trials} products)", cor_ok)
check(f"4 control: factor-by-factor bound with |Z|,|G| exceeds the grouped bound in {ctrl} products", ctrl > 0)
print("ALL PASS" if ok else "SOME FAIL")
