"""Round 107: BSD Sections 14.9-14.10 (Lemma 14.30 replacement, transfer at the origin and to the Frobenius
bracket, Lemma 14.31 common subspace, completion of the proof of Theorem 14.3).

The constants in these sections are tiny (t = 1e-300, l < 1e-800), so the bookkeeping is done in exact
rational arithmetic (fractions.Fraction). Also checked: the distance computation in Lemma 14.30 as a
polynomial identity in (t, s), the determinant identity that eliminates the replacement pencil, the
binomial step behind the power 0.03nK, the Frobenius step (y^q - x lies in (x - a^q) + (y - a)^q over F_q),
and the size of the expressions enumerating all pairs of labels of E[2^20].
"""
from fractions import Fraction as F
import math, random, itertools
random.seed(107)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)
E = lambda k: F(1, 10**k) if k >= 0 else F(10**(-k))

# admissible parameter choices (the paper: 0 < l < 1e-800, h < l, h log p < 1e-6, t = 1e-300)
ell = E(801); h = E(900); t = E(300)
expl = lambda x: 1 + x + x*x            # e^x <= 1 + x + x^2 for 0 <= x <= 1 (upper bound)
for hp in (h, F(9999, 10000)*h):
    check(2*hp + F(9999, 10**7)*expl(ell) + E(8) < F(1, 1000), "origin rectangle in the cone: 2h' + 0.0009999 e^l + 1e-8 < 0.001" + (" (h' = h)" if hp == h else " (h' = 0.9999h)"))
d0 = F(3, 2**40)
check(d0 < E(10), "grid: d0 = 3 * 2^-40 < 1e-10 (largest physical grid depth below 1e-10 b)")
check(2**80 < 10**40, "expressions enumerating all pairs of the 2^40 labels of E[2^20] have < 2^80 < 10^40 inputs")

# Lemma 14.30
r = t - t*t
check(all(t <= (1 - r)/20 <= F(1, 10) for _ in [0]), "the twenty auxiliary depths (1 - r)/20 lie between t and 0.1")
check(2*h + expl(ell)*(r + t*t/2) < t, "the cone contains the rectangle of fraction r on one factor and t^2/2 on the other: 2h' + e^l (r + t^2/2) < t")
# (14.33): deviation from the h' = l = 0 value st - t^2/2 is at most 10 l < t^2/2
good = True
for s in (t, F(1, 10**6), F(1, 1000), F(1, 10)):
    val = (1 - ell)*((s - 2*h)*(t - 2*h) - (t - 2*h)**2/2)     # e^-l >= 1 - l
    good &= val >= s*t - t*t and abs((s*t - t*t/2) - val) <= 10*ell and 10*ell < t*t/2
check(good, "(14.33): e^-l((s - 2h')(t - 2h') - (t - 2h')^2/2) >= st - t^2, deviation from st - t^2/2 at most 10 l < t^2/2 (s = t ... 0.1)")
# distance: 2(2t - r(1-s) - (1-r+s)t + 21t^2) = 2(23t^2 - st^2 - t^3) <= 46 t^2, as a polynomial identity
good = True
for _ in range(200):
    tt = F(random.randint(1, 10**6), 10**9); ss = F(random.randint(0, 10**6), 10**6)
    rr = tt - tt*tt
    lhs = 2*(2*tt - rr*(1 - ss) - (1 - rr + ss)*tt + 21*tt*tt)
    good &= lhs == 2*(23*tt*tt - ss*tt*tt - tt**3) and lhs <= 46*tt*tt
    # the intersection lower bound: (st - t^2) + 20 * (((1-r)/20) t - t^2) = (1 - r + s)t - 21 t^2
    good &= (ss*tt - tt*tt) + 20*(((1 - rr)/20)*tt - tt*tt) == (1 - rr + ss)*tt - 21*tt*tt
check(good, "Lemma 14.30: the inverse images meet in (1 - r + s)t - 21t^2 and their distance 2(2t - r(1-s) - (1-r+s)t + 21t^2) = 2(23 - s - t)t^2 <= 46t^2 (exact, 200 rational (t, s)); first-order terms cancel because r = t - t^2")
check(10**40*100*t*t/r < E(180), "Lemma 14.30: 10^40 * 100 t^2/r < 1e-180")
check(E(170)*10**82 == E(88), "normalizing by both admissible ranks: 1e-170 * 1e82 = 1e-88")

# transfer at the origin
u0 = F(100005, 10**8)
check(d0 + F(100001, 10**8) < F(100002, 10**8) and F(100002, 10**8) + E(8) < u0, "transfer at the origin: d0 + 0.00100001 < 0.00100002 and 0.00100002 + 1e-8 < u0 = 0.00100005")
check(1 - 2*F(100002, 10**8) - E(8) > 0, "residual polarization stays positive definite: 1 - 2 * 0.00100002 - 1e-8 > 0")

# transfer to the Frobenius bracket
good = True
for n in (1, 2, 10, 1000):
    for K in (10**6, 10**12):
        rho = F(1, 10**4) - E(12)
        good &= d0 + F(100001, 10**8) + F(math.ceil(rho*K), n*K) < F(5, 1000)
check(good, "factors needed: d0 + 0.00100001 + ceil(rho K)/(nK) < 0.005 for rho < 1e-4 (n >= 1, K large)")
# determinant identity G_j [U, H] = U_j [G, H] - H_j [G, U] with [A, B] = A0 B1 - A1 B0
good = True
br = lambda A, B: A[0]*B[1] - A[1]*B[0]
for _ in range(500):
    G, U, H = [(random.randint(-99, 99), random.randint(-99, 99)) for _ in range(3)]
    for j in (0, 1):
        good &= G[j]*br(U, H) == U[j]*br(G, H) - H[j]*br(G, U)
check(good, "determinant identity G_j[U, H^q] = U_j[G, H^q] - H_j^q[G, U] (500 random pencils, j = 0, 1)")
good = all(i >= 5 or N - i >= 5 for N in (30,) for i in range(N + 1))
check(good and 2*F(3, 100)*3 < 1, "(G_j[U,H^q])^{0.03nK}: every binomial term has >= 0.005nK factors of one bracket; widths 2 * 0.03 * 3 < 1")
check(not all(i >= 5 or 8 - i >= 5 for i in range(9)), "control: with exponent 0.008nK some term has fewer than 0.005nK of each")
# Frobenius: y^q - x = (y - a)^q - (x - a^q) in F_q[x, y]
good = True
for q in (3, 5, 7, 11, 13):
    for a in range(q):
        # coefficients of (y - a)^q mod q
        co = [math.comb(q, i)*(-a)**(q - i) % q for i in range(q + 1)]
        good &= co[q] == 1 and all(c == 0 for c in co[1:q]) and co[0] == (-pow(a, q, q)) % q
check(good, "Frobenius step: (y - a)^q = y^q - a^q in F_q[y], so y^q - x lies in (x - a^q) + (y - a)^q (q = 3..13, all a)")

# Section 14.10 and Lemma 14.31 (D1 = 1e-13 R, w = 0.9999 D1, s = 1.00001 D1)
D1 = F(1); w = F(9999, 10000)*D1; s = F(100001, 100000)*D1
check(s*u0/w < F(1001, 10**6), f"(14.34): s u0/w = {float(s*u0/w):.9f} < 0.001001")
check(F(1, 10**5) > F(1, 10**6), "B receives the whole origin packet: s - h' log p > D1 since 1e-5 D1 > 1e-6 >= h log p (D1 >= 1)")
check(expl(ell) - 1 < 2*E(800), "e^l - 1 < 2e-800")
R = 10**13*D1
check(E(40)*R == E(27)*D1, "admissibility: negative slope of T_b at most 1e-40 R b = 1e-27 D1 b")
gmax = (E(23) + E(25))/(1 - w/D1)
check(1 - w/D1 == E(4) and gmax <= 2*E(19), f"g <= (1e-23 + 1e-25)/(1 - w/D1) M = {float(gmax):.3e} M <= 2e-19 M")
kernel = F(9999, 10**7) - E(27) - E(24) - 2*E(19)
check(kernel >= F(999, 10**6), "(14.35): (0.0009999 - 1e-27) - 1e-24 - 2e-19 >= 0.000999")
# completion
good = True
for Y in (F(1), F(7)):
    for J in (F(0), Y/2, Y):
        for n in (1, 5):
            Eb = n*(w + E(90)*D1)*Y - n*(w - 1)*J
            good &= Eb <= 2*D1*n*Y * (1 if D1 >= 1 else 0) or D1 < 1
check(good, "isogeny loss E <= n(w + 1e-90 D1)|Y_n| - n(w - 1)|J_n| <= 2 D1 n |Y_n| (0 <= |J_n| <= |Y_n|, D1 >= 1)")
check(2*10**6*D1/(10**13*D1) == F(2, 10**7), "rho log q >= 2e-7 R n is exactly 2 D1 n/(rho log q) <= 1e-6")
high = F(9999, 10**4)*F(999, 10**6) - E(6)
check(high >= F(997, 10**6), f"high grid: 0.9999 * 0.000999 - 1e-6 = {float(high):.9f} >= 0.000997")
common = F(999, 10**6) + F(997, 10**6) - F(1001, 10**6)
check(common == F(995, 10**6), "common part >= 0.000999 + 0.000997 - 0.001001 = 0.000995")
gap = 1 - (common - E(88))/F(1001, 10**6)
check(gap < F(2, 100), f"relative gap 1 - (0.000995 - 1e-88)/0.001001 = {float(gap):.5f} < 0.02")
# control: had (14.34) only given 0.00105, the common part would shrink and the gap bound would still hold,
# but with 0.002 the common part 0.000999 + 0.000997 - 0.002 is negative: (14.34) is load-bearing
check(F(999, 10**6) + F(997, 10**6) - F(2, 1000) < 0, "control: if |J_b|/|Y_b| were only <= 0.002 the two intersections need not overlap, so (14.34) carries the argument")
print("ALL PASS" if ok_all else "SOME FAIL")
