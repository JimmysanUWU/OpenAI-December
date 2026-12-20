"""Round 212: Sha §7.3.9 (Def 7.36 pooling, coarse comparison, grid rounding, Example 7.37).
Apartment model: a flag on V is a score s_i on each basis line of mass m_i > 0, |V| = sum m_i,
d(X,Y) = sqrt(sum m_i (s_i - t_i)^2), d1(X,Y) = sum m_i |s_i - t_i|.
Checks:
 1. d1 <= sqrt(|V|) d and d^2 <= 2B d1 when |s|, |t| <= B (2000 random flags with masses and scores);
 2. pooling: the aggregate distance sqrt(sum w_j d_j^2) obeys the triangle inequality and
    aggregate d1 <= sqrt(total length) * aggregate d (the mixture formula for the pooled pair law is immediate from
    componentwise intersections, so it is read, not tested);
 3. rounding scores to a grid of mesh delta moves a flag by at most delta sqrt(|V|) (in fact delta/2 sqrt(|V|));
 4. nested lifts: over F_2^3 and F_2^4 with a null subspace N, cut lifts L_a with images C_a (C_a decreasing) need not
    be nested, but L'_a = sum_{b >= a} L_b is nested and has the same images (exhaustive over chains of length 3);
 5. Example 7.37: scores 0 and 1/G on a length-one object are at distance 1/G, yet at threshold 1/(2G) the cuts are
    zero and the whole object.
Controls: scores up to 3B break d^2 <= 2B d1; replacing |V| by the number of lines breaks d1 <= sqrt(.) d for large
masses; the raw lifts in check 4 fail to be nested in some cases.
"""
import itertools, math, random
from fractions import Fraction
random.seed(212)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
def d2(m, s, t): return math.sqrt(sum(mi*(a - b)**2 for mi, a, b in zip(m, s, t)))
def d1(m, s, t): return sum(mi*abs(a - b) for mi, a, b in zip(m, s, t))

ok1 = True; ctrl_B = ctrl_n = False
for _ in range(2000):
    n = random.randint(1, 8); B = random.uniform(0.1, 5)
    m = [random.choice([random.uniform(0.01, 1), random.uniform(1, 50)]) for _ in range(n)]
    s = [random.uniform(-B, B) for _ in range(n)]; t = [random.uniform(-B, B) for _ in range(n)]
    V = sum(m); D = d2(m, s, t); D1 = d1(m, s, t)
    ok1 &= D1 <= math.sqrt(V)*D + 1e-9 and D**2 <= 2*B*D1 + 1e-9
    s3 = [random.uniform(-3*B, 3*B) for _ in range(n)]; t3 = [random.uniform(-3*B, 3*B) for _ in range(n)]
    if d2(m, s3, t3)**2 > 2*B*d1(m, s3, t3) + 1e-9: ctrl_B = True
    if D1 > math.sqrt(n)*D + 1e-9: ctrl_n = True
check("1. d1 <= sqrt|V| d and d^2 <= 2B d1", ok1)

# pooling
ok2 = True
for _ in range(300):
    k = random.randint(2, 4)
    pools = []
    for j in range(k):
        n = random.randint(1, 5)
        m = [Fraction(random.randint(1, 9), random.randint(1, 4)) for _ in range(n)]
        s = [random.randint(-3, 3) for _ in range(n)]; t = [random.randint(-3, 3) for _ in range(n)]
        u = [random.randint(-3, 3) for _ in range(n)]
        pools.append((Fraction(random.randint(0, 5), random.randint(1, 3)), m, s, t, u))
    total = sum(w*sum(m) for w, m, *_ in pools)
    if total == 0: continue
    agg = lambda P, Q: math.sqrt(sum(float(w)*d2(m, P(r), Q(r))**2 for r in pools for w, m in [(r[0], r[1])]))
    S = lambda r: r[2]; T = lambda r: r[3]; U = lambda r: r[4]
    ok2 &= agg(S, U) <= agg(S, T) + agg(T, U) + 1e-9
    aggd1 = sum(float(w)*d1(m, s, t) for w, m, s, t, u in pools)
    ok2 &= aggd1 <= math.sqrt(float(total))*agg(S, T) + 1e-9
check("2. aggregate distance: triangle inequality and d1 <= sqrt(total length) d", ok2)

ok3 = True; worst = 0
for _ in range(2000):
    n = random.randint(1, 8); m = [random.uniform(0.01, 20) for _ in range(n)]
    s = [random.uniform(-5, 5) for _ in range(n)]; delta = random.choice([0.5, 0.1, 0.01])
    r = [delta*round(x/delta) for x in s]
    D = d2(m, s, r); V = sum(m)
    ok3 &= D <= delta*math.sqrt(V) + 1e-12; worst = max(worst, D/(delta*math.sqrt(V)))
check("3. grid rounding moves a flag by at most delta sqrt|V|", ok3, f"(worst ratio {worst:.3f}, at most 1/2)")

# nested lifts over F_2^n with null N
def span(gens, n):
    S = {0}
    for g in gens: S |= {x ^ g for x in S}
    return frozenset(S)
def subspaces(n):
    out = set()
    for k in range(n + 1):
        for gens in itertools.combinations(range(1, 1 << n), k): out.add(span(gens, n))
    return list(out)
def join(A, B, n): return span(list(A) + list(B), n)
ok4 = True; raw_bad = 0; cases = 0
for n in (3, 4):
    subs = subspaces(n)
    for N in [S for S in subs if len(S) == 2]:
        img = lambda L: frozenset(span(list(L) + list(N), n))   # image in V/N, recorded as L + N
        for L1, L2, L3 in itertools.product(subs, repeat=3) if n == 3 else (tuple(random.sample(subs, 3)) for _ in range(4000)):
            C1, C2, C3 = img(L1), img(L2), img(L3)
            if not (C3 <= C2 <= C1): continue           # images must form a decreasing chain of cuts
            cases += 1
            if not (L3 <= L2 <= L1): raw_bad += 1
            M3 = L3; M2 = join(L2, M3, n); M1 = join(L1, M2, n)
            ok4 &= (M3 <= M2 <= M1) and img(M1) == C1 and img(M2) == C2 and img(M3) == C3
check("4. joined lifts are nested with the same images", ok4 and cases > 0, f"({cases} chains; raw lifts not nested in {raw_bad})")

G = 10**6
s0, s1 = Fraction(0), Fraction(1, G)
cut = lambda s, th: 1 if s >= th else 0
check("5. Example 7.37: distance 1/G, cuts at 1/(2G) are zero and whole", abs(s1 - s0) == Fraction(1, G) and cut(s0, Fraction(1, 2*G)) == 0 and cut(s1, Fraction(1, 2*G)) == 1)
check("control: scores up to 3B break d^2 <= 2B d1", ctrl_B)
check("control: the number of lines in place of |V| breaks d1 <= sqrt(.) d", ctrl_n)
check("control: raw lifts are not always nested", raw_bad > 0)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
