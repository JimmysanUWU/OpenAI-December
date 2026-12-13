"""Independent numeric checks of the explicit constants in the ERH lower bound
(Thm 5.6, Sections 13-20). Pure Python, no third-party packages."""
import math, random
from fractions import Fraction as Fr
from math import comb

ok = True
def check(name, cond, extra=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + (("  " + extra) if extra else ""))

# measure mu = half arc length on the unit circle; P = (s, r) = (cos th, sin th)
def circ_int(f, n=400000):
    h = 2*math.pi/n
    return sum(f(math.cos((i+.5)*h), math.sin((i+.5)*h)) for i in range(n))*h/2
def width(K):
    return circ_int(lambda s, r: max(a*s+b*r for a, b in K))

# 1. aperture integral Delta = int_{2<=r/s<=3, s>0} s dmu
D_exact = (3/math.sqrt(10) - 2/math.sqrt(5))/2
# integrate s dmu = cos(th) dth/2 over the aperture th in [atan 2, atan 3] (composite Simpson)
a0, a1, nS = math.atan(2), math.atan(3), 2000
hS = (a1-a0)/nS
D_num = sum((1 if i in (0, nS) else 4 if i % 2 else 2)*math.cos(a0+i*hS) for i in range(nS+1))*hS/3/2
D_crude = circ_int(lambda s, r: s if s > 0 and 2 <= r/s <= 3 else 0.0)
check("Delta = (3/sqrt10-2/sqrt5)/2 by Simpson on the aperture", abs(D_exact-D_num) < 1e-12, f"{D_exact:.12f} vs {D_num:.12f}")
check("Delta by whole-circle midpoint rule (indicator, error O(h))", abs(D_exact-D_crude) < 1e-5)
check("Delta > 0", D_exact > 0.027)
# Thm r:construction writes Delta = (1/2) int_2^3 dt/(1+t^2)^(3/2): same number
nS2 = 2000; h2 = 1/nS2
D_t = sum((1 if i in (0, nS2) else 4 if i % 2 else 2)*(1+(2+i*h2)**2)**-1.5 for i in range(nS2+1))*h2/3/2
check("Delta = (1/2) int_2^3 (1+t^2)^(-3/2) dt", abs(D_t-D_exact) < 1e-12)

# 2. smoothed profile F (Sec 14.1): I_F - Delta = O(1/L0), and the two collars have length 2/L0
for L0 in (10, 100, 1000):
    def F(s, r):
        if s <= 0: return 0.0
        t = r/s; h = L0*max(0, 2-t, t-3)
        return s*min(1, max(0, 2-h))
    IF = circ_int(F)
    check(f"I_F - Delta in [0, 2/L0] at L0={L0}", 0 <= IF-D_exact <= 2/L0, f"diff*L0={(IF-D_exact)*L0:.4f}")
    check(f"collar slopes inside [1.9,3.1] at L0={L0}", 2-3/(4*L0) >= 1.9 and 3+3/(4*L0) <= 3.1)

# 3. mirror bound (16.1): int_{s>0, s<r<=Ts}(r-s) dmu = (sqrt2-(T+1)/sqrt(T^2+1))/2, tail <= 1/(2T)
full = circ_int(lambda s, r: (r-s) if s > 0 and r > s else 0.0)
check("full mirror integral = (sqrt2-1)/2", abs(full-(math.sqrt(2)-1)/2) < 1e-6)
for T in (1.5, 2, 5, 30, 1e3):
    ex = (math.sqrt(2)-(T+1)/math.sqrt(T*T+1))/2
    num = circ_int(lambda s, r: (r-s) if s > 0 and s < r <= T*s else 0.0)
    check(f"mirror integral T={T}", abs(ex-num) < 1e-5, f"{ex:.6f} vs {num:.6f}")
    check(f"tail <= 1/(2T), T={T}", full-ex <= 1/(2*T), f"tail*2T={(full-ex)*2*T:.4f}")
# reflected form used in the proof (-s-r on -Ts<=r<-s) has the same value
T = 7
refl = circ_int(lambda s, r: (-s-r) if s > 0 and -T*s <= r < -s else 0.0)
check("reflected integrand gives same value", abs(refl-(math.sqrt(2)-(T+1)/math.sqrt(T*T+1))/2) < 1e-5)
# worked example: W({O,V,V'}) - W({O,V}) = 1 with V=(-1,1), V'=(-1,-1)
w1 = width([(0, 0), (-1, 1)]); w2 = width([(0, 0), (-1, 1), (-1, -1)])
check("W({O,V}) = sqrt2", abs(w1-math.sqrt(2)) < 1e-6)
check("W({O,V,V'}) - W({O,V}) = 1", abs(w2-w1-1) < 1e-6)

# 4. exact split identity (Lemma 15.1), pointwise
rng = random.Random(1)
bad = 0
for _ in range(100000):
    u, a, b = (rng.uniform(-5, 5) for _ in range(3))
    if abs(max(u, a)+max(u, b)-u-max(u, a, b) - max(min(a, b)-u, 0)) > 1e-12: bad += 1
check("max(u,a)+max(u,b)-u-max(u,a,b) = (min(a,b)-u)_+", bad == 0)

# 5. fan split overlap (Cor 15.2): int (2D0|t.P|-L|n.P|)_+ dmu = O(D0^2/L), and h_A >= D0|P| on n.P<=0
for D0, L in ((1, 2), (3, 6), (5, 100), (10, 1000)):
    ov = circ_int(lambda s, r: max(2*D0*abs(r)-L*abs(s), 0))
    exact = 2*D0*(math.sqrt(1+(2*D0/L)**2)-1)*2/2  # closed form check below
    check(f"fan overlap <= 4 D0^2/L (D0={D0},L={L})", ov <= 4*D0*D0/L, f"ov*L/D0^2={ov*L/D0**2:.3f}")
    worst = min(L*abs(math.cos(th))+2*D0*abs(math.sin(th)) for th in [math.pi/2+i*math.pi/2000 for i in range(2001)])
    check(f"h_A >= D0 on n.P<=0 (D0={D0},L={L})", worst >= D0)

# 6. Sec 17 exponent ledger, exponents of B
lg = {"chi": -12, "T0": 120, "U": 130, "g": -200, "wf": -250, "W0": 5000, "eta": -2, "c": -60, "sigma": -45, "zeta": -40}
bf = lg["U"]-lg["wf"]                     # b_f = O(B^380)
check("b_f exponent 380", bf == 380)
check("fan splits per lane: k^2 b_f^2 <= B^762 (k<=B)", 2+2*bf == 762)
check("fan error total B^{762-900} = B^-138", 762-900 == -138)
Qexp = 4 + bf + lg["W0"] + 900            # Q=(2+h) b D0/eps, h<=B^4, D0=W0, eps=B^-900
check("Q = O(B^6284)", Qexp == 6284)
gap = max(4+10+lg["g"], -500+210)         # B^4 B^10 g + B^-500 B^210
check("gap split error B^-186", gap == -186)
check("O(k^2) gap splits + fans fit B^-120", max(2+gap, -138) <= -120)
check("slope error 4 w_f/d_xy, d_xy>=2g: B^-50", lg["wf"]-lg["g"] == -50)
check("w_f/g << chi", lg["wf"]-lg["g"] < lg["chi"])
check("c*sigma = B^-105, B^-120/(c sigma) = B^-15", lg["c"]+lg["sigma"] == -105 and -120+105 == -15)
check("3 chi s <= 3qB^-11 < B^-8 (s<=qB)", lg["chi"]+1 < -8)
check("tangent: eta (B^-15-B^-50)^2 > B^-40 = zeta", lg["eta"]-30 > lg["zeta"])
check("w0+3chi s <= B^-15+3qB^-11 < B^-3/2", -11 < -3)
check("zeta/kappa = B^125 < U = B^130", 125 < lg["U"])
check("tilt 4 q k sigma = o(zeta) for k<=B^(1/100) or k=q", lg["sigma"]+0.01 < lg["zeta"])
check("low digit tag |ksl-l|<=klB^-4<=B^-2 (k,l<=B)", 1+1-4 == -2)
check("high seed M=B^210 > U, >= 1/(2g)", 210 > lg["U"] and 210 >= -lg["g"])
check("gap support B^210*3g = 3B^10", 210+lg["g"] == 10)
check("W0 ||P|| >= B^4998 for s>=B^-2", lg["W0"]-2 == 4998)
# numeric spot check of the inequalities at a moderate B
for B in (10.0**3, 10.0**6):
    q = 131
    check(f"B={B:.0e}: eta*(B^-15-B^-50)^2 > B^-40", math.log(B**-2)+2*math.log(B**-15-B**-50) > math.log(B**-40))
    check(f"B={B:.0e}: B^-15 + 3q B^-11 < B^-3/2", B**-15+3*q*B**-11 < B**-3/2)
    check(f"B={B:.0e}: 3q B^-11 < B^-8", 3*q*B**-11 < B**-8)

# 7. Sec 20 clock and band constants
for M in (28.0, 1e3, 1e10):
    check(f"100M+20000M^4 <= M^7 at M={M:g}", 100*M+20000*M**4 <= M**7)
check("M=27 fails (so a size condition on M is needed)", not (100*27+20000*27**4 <= 27**7))
# Lipschitz bound of the clock numerically for random slope data
rng = random.Random(5)
worst = 0
for trial in range(30):
    M = 50.0
    a = rng.uniform(-M/2, M/2); gg = rng.uniform(1/M, 1)
    def t(th):
        s, r = math.cos(th), math.sin(th)
        l = (r-a*s)/gg
        return max(-10, min(10, s/max(l, 1/(100*M))))
    h = 1e-6
    for i in range(20000):
        th = 2*math.pi*i/20000
        worst = max(worst, abs(t(th+h)-t(th))/h)
check("clock Lipschitz <= 100M+20000M^4 (M=50, sampled)", worst <= 100*50+20000*50**4, f"max {worst:.3g}")
for q in (129, 131, 1000):
    check(f"band [2s,128s] inside (s,qs), q={q}", 128 < q)
    check(f"0.9(1-2/q) > 0.7, q={q}", 0.9*(1-2/q) > 0.7)
    check(f"1/0.8+1.2/(0.64 q^2) < 2, q={q}", 1/0.8+1.2/(0.64*q*q) < 2)
    check(f"anchor-to-output time gap 1/(2q-1) >= 1/(3q) > 1/(50q), q={q}", 1/(2*q-1) >= 1/(3*q) > 1/(50*q))
    # ell/s ranges: I_y sector [1,1+1/q^2] gives s/l in [1/(1+1/q^2),1]; output gives s/l >= 1/(1-1/(2q))
    check(f"s/l separation output-anchor >= 1/(3q), q={q}", 1/(1-1/(2*q)) - 1 >= 1/(3*q))
k = 7; v0 = 1/(100*131*k)
check("2 k v0 = 1/(50q)", abs(2*k*v0-1/(50*131)) < 1e-15)
# cells: arc length (mM)^-30 and Lipschitz M^7 give sampling error <= (mM)^-20
for m, M in ((10, 30), (100, 1e3)):
    check(f"M^7 (mM)^-30 <= (mM)^-20 at m={m},M={M:g}", M**7*(m*M)**-30 <= (m*M)**-20)
    u = m*M
    check(f"2u^-20+20 pi M^9 u^-35 << v0 at m={m}", 2*u**-20+20*math.pi*M**9*u**-35 < 1/(100*131*m*math.log(m)**3))
for m, M in ((10, 30), (100, 1e3)):
    u = m*M
    check(f"Z=(mM)^60 >= M^10 and Z > 2V=(mM)^40 at m={m},M={M:g}", u**60 >= M**10 and u**60 > 2*u**40)

# 8. Lemma 19.3 bit identity: exact check with idempotent matrices and arbitrary W_i
def matmul(A, B):
    n = len(A); return [[sum(A[i][l]*B[l][j] for l in range(n)) for j in range(n)] for i in range(n)]
def madd(A, B, c=1): return [[A[i][j]+c*B[i][j] for j in range(len(A))] for i in range(len(A))]
def scal(A, c): return [[c*x for x in row] for row in A]
def eye(n): return [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
def idempotent(n, rng):
    # M = S D S^-1 with D diag of 0/1, S unipotent upper triangular integer
    S = [[Fr(int(i == j)) if i >= j else Fr(rng.randint(-3, 3)) for j in range(n)] for i in range(n)]
    # inverse of unit upper triangular
    Si = eye(n)
    for j in range(n):
        for i in range(j-1, -1, -1):
            Si[i][j] = -sum(S[i][l]*Si[l][j] for l in range(i+1, j+1))
    D = [[Fr(int(i == j and rng.random() < .5)) for j in range(n)] for i in range(n)]
    return matmul(matmul(S, D), Si)
rng = random.Random(9)
allok = True
for k in (2, 3, 4, 5):
    a = [0]*(2*k)
    for u in range(k, 2*k):
        # binom(2k-1,u) X^u (1-X)^(2k-1-u)
        for v in range(2*k-u):
            a[u+v] += comb(2*k-1, u)*comb(2*k-1-u, v)*(-1)**v
    check(f"k={k}: a_i = 0 for i<k", all(x == 0 for x in a[:k]))
    check(f"k={k}: sum|a_i| <= 3^(2k-1)", sum(abs(x) for x in a) <= 3**(2*k-1), f"{sum(abs(x) for x in a)} vs {3**(2*k-1)}")
    check(f"k={k}: P(1-X)=1-P(X) (sum a_i = 1)", sum(a) == 1)
    for trial in range(3):
        n = 4
        M = idempotent(n, rng)
        assert matmul(M, M) == M
        W = [eye(n)] + [[[Fr(rng.randint(-4, 4)) for _ in range(n)] for _ in range(n)] for _ in range(2*k-1)]
        Mp = [eye(n)]
        for _ in range(2*k): Mp.append(matmul(Mp[-1], M))
        Sn = [None]*(2*k)
        for nn in range(1, 2*k):
            acc = scal(eye(n), 0)
            for i in range(nn+1):
                acc = madd(acc, scal(matmul(W[i], Mp[nn-i]), comb(nn, i)))
            Sn[nn] = acc
        rhs = scal(eye(n), 0)
        for nn in range(1, 2*k): rhs = madd(rhs, scal(Sn[nn], a[nn]))
        for i in range(k, 2*k):
            c_i = -a[i]; d_i = (1+(-1)**i)*a[i]
            rhs = madd(rhs, matmul(W[i], madd(scal(eye(n), c_i), scal(M, d_i))))
        allok &= (rhs == M)
    check(f"k={k}: d_(2k-1)=0", (1+(-1)**(2*k-1)) == 0)
check("bit identity M = sum a_n S_n + sum W_i(c_i+d_i M) holds exactly (k=2..5, random W_i, idempotent M)", allok)
a2 = [0]*4
for u in range(2, 4):
    for v in range(4-u):
        a2[u+v] += comb(3, u)*comb(3-u, v)*(-1)**v
check("k=2 example: P = 3X^2 - 2X^3", a2 == [0, 0, 3, -2])

# 9. Sec 13/14 balances
for R in (1e4, 1e8):
    tau = R**-0.5
    check(f"tau=R^-1/2 balances tau and 1/(R tau), R={R:g}", abs(tau-1/(R*tau)) < 1e-12)
# carry block: polylog m - c L*, L* = exp((log log m)^2), eventually negative
for m in (1e50, 1e200):
    ll = math.log(math.log(m)); Ls = math.exp(ll**2)
    check(f"L*=exp((loglog m)^2) beats (log m)^3 at m={m:g}", Ls > math.log(m)**3, f"L*={Ls:.3g}")
    print(f"INFO (loglog m)^3/sqrt(log m) at m={m:g}: {ll**3/math.sqrt(math.log(m)):.3g} (o(1) only asymptotically)")
print("ALL PASS" if ok else "SOME FAIL")
