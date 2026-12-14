"""Round 132: AC section H9 (prop:volume-concentration (H15)-(H19)).
C, 2026-12-14. numpy and exact rationals."""
import math, itertools
from fractions import Fraction as Fr
import numpy as np
rng = np.random.default_rng(132)
ok_all = True
def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))

# 1. archimedean decomposition count: sum over p-tuples of exponents j_i in (1/e)Z, j_i >= -m
ok1 = True
for e in (1, 2, 3, 6):
    for p in (1, 2, 3, 4):
        Kmax = 400
        one = sum(math.exp(-kk / e) for kk in range(Kmax))      # j + m = k/e
        ok1 &= abs(one ** p - (1 - math.exp(-1 / e)) ** (-p)) < 1e-6 * one ** p
        # brute force for p = 2 at small truncation agrees with the product
        if p == 2:
            bf = sum(math.exp(-(a + b) / e) for a in range(Kmax) for b in range(Kmax))
            ok1 &= abs(bf - one ** 2) < 1e-6 * bf
check("1 sum over p-tuples of exp(-sum(j_i+m)) = (1-e^{-1/e})^{-p} (denominators e = 1,2,3,6)", ok1)

# 2. multinomial with counts as equal as possible: (1/p) log(p!/prod alpha_i!) -> log q
ok2 = True; last = None
for q in (2, 3, 5):
    errs = []
    for p in (10, 100, 1000, 10000):
        al = [p // q + (1 if i < p % q else 0) for i in range(q)]
        val = (math.lgamma(p + 1) - sum(math.lgamma(a + 1) for a in al)) / p
        errs.append(math.log(q) - val)
    ok2 &= all(x >= 0 for x in errs) and errs[-1] < 5e-3 and all(b < a for a, b in zip(errs, errs[1:]))
    last = errs
check("2 balanced pivot words: log(#words)/p increases to log q", ok2, "q=5 deficits %s" % ", ".join("%.1e" % x for x in last))

# 3. Frobenius <= sqrt(rows) * operator norm, sharp for an isometry-like block
ok3 = True
for trial in range(50):
    n = rng.integers(2, 9); A = rng.normal(size=(n, n))
    ok3 &= np.linalg.norm(A) <= math.sqrt(n) * np.linalg.norm(A, 2) + 1e-12
Q, _ = np.linalg.qr(rng.normal(size=(6, 6)))
ok3 &= abs(np.linalg.norm(Q) - math.sqrt(6) * np.linalg.norm(Q, 2)) < 1e-9
check("3 ||A||_F <= rows^{1/2} ||A||_op (so d_*^{p/2} on the p-th power), equality for unitary", ok3)

# 4. Poisson kernel minimum between radii differing by a factor e
gam = (math.e - 1) / (math.e + 1)
th = np.linspace(0, 2 * np.pi, 20001)
r = math.exp(-1)
P = (1 - r * r) / np.abs(np.exp(1j * th) - r) ** 2
check("4 min of the Poisson kernel of the unit disk at radius e^{-1} is (e-1)/(e+1)", abs(P.min() - gam) < 1e-9, "%.6f" % P.min())

th2 = np.linspace(0, 2 * np.pi, 4000, endpoint=False)
# 5. sup-to-mean step for V = log|f| with a pole of order m at 0
ok5 = True; tight = 0.0
for trial in range(200):
    m = int(rng.integers(0, 4)); S = float(rng.uniform(1, 4))
    deg = 6
    coefs = rng.normal(size=deg + m + 1) + 1j * rng.normal(size=deg + m + 1)   # f(t) = sum c_i t^{i-m}
    f = lambda t: sum(c * t ** (i - m) for i, c in enumerate(coefs))
    big = math.exp(-S) * np.exp(1j * th2); small = math.exp(-S - 1) * np.exp(1j * th2)
    Vb = np.log(np.abs(f(big))); Vs = np.log(np.abs(f(small)))
    L = Vb.max()
    lhs = gam * np.mean(L - Vb); rhs = L - Vs.max() + m
    ok5 &= lhs <= rhs + 1e-6
    tight = max(tight, lhs / rhs if rhs > 0 else 0)
check("5 gamma E_theta[L - V(e^{-S+i theta})] <= L - sup_{|t|=e^{-S-1}} V + m (pole order m)", ok5, "max ratio %.3f" % tight)
# control: without the pole correction the inequality can fail
fail = False
for trial in range(200):
    m = 3; S = 2.0
    coefs = np.zeros(10, complex); coefs[0] = 1.0; coefs[1:] = 1e-3 * rng.normal(size=9)
    f = lambda t: sum(c * t ** (i - m) for i, c in enumerate(coefs))
    big = math.exp(-S) * np.exp(1j * th2); small = math.exp(-S - 1) * np.exp(1j * th2)
    Vb = np.log(np.abs(f(big))); Vs = np.log(np.abs(f(small)))
    L = Vb.max()
    if gam * np.mean(L - Vb) > L - Vs.max() + 1e-6 and gam * np.mean(L - Vb) <= L - Vs.max() + m: fail = True
    if L - Vs.max() < 0: fail = True
check("5b control: without the +lambda m pole term the step fails (sup on the small circle exceeds L)", fail)

# 6. discrete Fourier sampling at p^2 points: frequency f recovered up to aliases f + a p^2
ok6 = True
for p in (4, 6, 9):
    N = p * p; ts = np.exp(2j * np.pi * np.arange(N) / N)
    freqs = list(range(-2 * p, 3 * N))
    c = {fq: complex(*rng.normal(size=2)) for fq in freqs}
    vals = sum(cv * ts ** fq for fq, cv in c.items())
    target = p                                            # ej = O(p)
    dft = np.mean(vals * ts ** (-target))
    alias = sum(cv for fq, cv in c.items() if (fq - target) % N == 0)
    ok6 &= abs(dft - alias) < 1e-8
    # negative aliases target - a p^2 lie below the pole bound -2p once p^2 > 3p
    ok6 &= all(target - a * N < -2 * p for a in range(1, 5)) == (N > 3 * p)
check("6 DFT on p^2 samples returns the sum over aliases ej + a p^2; negative aliases fall below a pole bound O(p) once p^2 >> p", ok6)

# 7. (H17) and the good-place / final bookkeeping
ok7 = True
for k in (10 ** 2, 10 ** 4, 10 ** 6):
    rr = math.log(k); R = k * math.sqrt(rr)
    for S in (k / 10, k, 3 * k):
        lam_m = math.sqrt(rr)                         # lambda m = O(sqrt r)
        ok7 &= lam_m <= 6 * R / S                          # negative j side of (H17)
for k in (10 ** 3, 10 ** 6, 10 ** 9):
    S = k; hb = A = 1.0; delta = (1 + math.log(k) + hb + A) ** 0.5 / S ** 0.5   # makes 1+log k+h_b+A = o(delta S)
    bound = 1 / (delta * k) + (1 + hb + math.log(k) + A) / (delta * S)
    ok7 &= bound < 3 / math.sqrt(k / math.log(k)) + 1e-12
check("7 lambda m <= C R/S for S <= 3k, and the final bound 1/(delta k) + (1+h_b+log k+A)/(delta S) -> 0 under (H1)", ok7)

# 8. biquadratic sampling: masses
ok8 = True
for dK in (4, 8, 12):
    complex_places = dK // 2
    emb_mass = Fr(1, dK)
    w_mass = Fr(2, 4 * dK)
    ok8 &= w_mass == emb_mass / 2
    ok8 &= 4 * complex_places * w_mass == 1                 # all places of L sum to 1
    for delta_count in range(1, dK + 1):                    # a packet of delta_count embeddings
        sampling = delta_count * w_mass                     # one assigned place per embedding in the packet
        ok8 &= sampling == Fr(delta_count, dK) / 2
check("8 each place of K(sqrt p1, sqrt p2) above a complex place has weight 2/(4 d_K) = half an embedding; sampling sets have mass delta/2", ok8)

print("ALL PASS" if ok_all else "SOME FAIL")
