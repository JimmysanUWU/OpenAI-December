"""Round 85: trunk attack on AC lem:hole-jets (L4341-4458), the jet volume bounds
behind the hole maps of section C3, which Astra's notes (rounds 83, 84) leave as
an input. Looks for the failure types of the trunk attack: normalization,
quantifier order (M then delta), and constants that silently depend on M or delta.

Scales: lambda -> 0, N = floor(M/lambda) Laurent modes each way, p = ceil(delta/lambda)
jet coefficients; scaled log norm = lambda * log(operator norm).

 1 Boundary jet extraction (L4373-4384). The map from z^n, -N <= n < N, to the first
   p Taylor coefficients at a point of the unit circle has entries binom(n, k)
   (generalized for n < 0). Cauchy on a circle of radius delta bounds them by
   max((1+delta)^N, (1-delta)^-N) delta^-k, so the scaled log norm is at most
   M delta (1 + O(delta)) + delta log(1/delta) + o(1), the paper's
   O(M delta + delta |log delta|). Exact values: the true size is about
   delta log(e M / delta), which tends to 0 as delta -> 0 at fixed M but grows
   like delta log M at fixed delta, so delta must be chosen after M, as the
   lemma states.
 2 Tail of the section with a pole at z (L4436-4444): coefficients of (w - z)^-k
   satisfy |c_m| <= r'^-m (|z| - r')^-k for 1 < r' < |z| by Cauchy on the enlarged
   circle, i.e. exp(-a' m + O(k)) with a' = log r' depending only on the compact
   set, uniformly in m and k. The bound from the unit circle alone
   (binomial growth) is not of this form; the enlarged circle is what the paper uses.
 3 The map T on principal parts (L4425-4431): multiplying by t^p u with u a unit
   is triangular after reversing the order of coefficients; its inverse norm is
   at most about rho^-p when 1/u is holomorphic on |t| < rho, i.e. e^{Cp}.
 4 Determinant rule (lem:cloud-volume, L2092): v(gT) - v(T) = (lambda/d) log|det g|;
   with ||g||, ||g^-1|| <= e^{Cp} the change is at most lambda C p = C delta,
   the paper's O(delta). Pole orders C p fit the cutoff N exactly when C delta <= M.
"""
import math
import random

import numpy as np

random.seed(85)
np.random.seed(85)
OK = True


def report(name, ok):
    global OK
    OK = OK and ok
    print(("PASS " if ok else "FAIL ") + name)


def log_abs_binom(n, k):
    """log |binom(n, k)| for integer n (any sign), k >= 0"""
    if k == 0:
        return 0.0
    if n >= 0:
        if k > n:
            return -math.inf
        return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)
    m = -n
    return math.lgamma(m + k) - math.lgamma(k + 1) - math.lgamma(m)


# ---------- 1 boundary jet extraction ----------
ok1 = True
rows = []
for M in (2.0, 8.0, 32.0):
    for delta in (0.1, 0.03, 0.01):
        lam = 1e-5
        N = math.floor(M / lam)
        p = math.ceil(delta / lam)
        # largest entry: at n = -N or n = N - 1, k = p - 1 (binomials increase in |n| and in k for k < |n|/2)
        worst = max(log_abs_binom(-N, p - 1), log_abs_binom(N - 1, p - 1))
        # Frobenius bound: at most 2N p entries
        scaled = lam * (worst + 0.5 * math.log(2 * N * p))
        cauchy = lam * (N * max(math.log1p(delta), -math.log1p(-delta)) + (p - 1) * math.log(1 / delta))
        paper = M * delta + delta * abs(math.log(delta))
        ok1 &= scaled <= cauchy + 1e-9
        ok1 &= cauchy <= paper * (1 + 2 * delta) + 1e-9
        rows.append((M, delta, round(scaled, 4), round(delta * math.log(math.e * M / delta), 4)))
# entry-level Cauchy bound on random entries (small exact sizes)
for _ in range(3000):
    n = random.randint(-400, 400)
    k = random.randint(0, 60)
    d = random.uniform(0.01, 0.5)
    if n >= 0 and k > n:
        continue
    bound = max(abs(n) * math.log1p(d), -abs(n) * math.log1p(-d)) + k * math.log(1 / d)
    ok1 &= log_abs_binom(n, k) <= bound + 1e-9
# order of quantifiers: at fixed delta the scaled size grows with M; at fixed M it vanishes with delta
fixed_delta = [r[2] for r in rows if r[1] == 0.01]
fixed_M = [r[2] for r in rows if r[0] == 8.0]
ok1 &= fixed_delta[0] < fixed_delta[1] < fixed_delta[2]
ok1 &= fixed_M[0] > fixed_M[1] > fixed_M[2]
report("1 boundary jet map: scaled log norm <= Cauchy bound <= M delta + delta|log delta|; (M, delta, exact, delta log(eM/delta)) = %s" % rows, ok1)

# ---------- 2 pole tail via the enlarged circle ----------
ok2 = True
crude_fails = False
for zabs in (1.2, 1.5, 3.0):
    rp = (1 + zabs) / 2
    ap = math.log(rp)
    for k in (1, 5, 20, 80):
        for m in list(range(0, 400, 7)) + [10 ** 4, 10 ** 5]:
            logc = log_abs_binom(m + k - 1, k - 1) - (m + k) * math.log(zabs)
            ok2 &= logc <= -ap * m + k * math.log(1 / (zabs - rp)) + 1e-9
        # crude: is |c_m| <= exp(-log(zabs) m + C k) with C fixed? fails as k grows at m ~ k * const
        m = 10 * k
        logc = log_abs_binom(m + k - 1, k - 1) - (m + k) * math.log(zabs)
        if logc > -math.log(zabs) * m + 1.0 * k:
            crude_fails = True
report("2 pole tail |c_m| <= r'^-m (|z| - r')^-k uniformly in m, k (enlarged circle); full rate log|z| with O(k) fails: %s" % crude_fails, ok2 and crude_fails)

# ---------- 3 triangular T and its inverse ----------
ok3 = True
growth = []
for rho in (0.5, 0.8):
    for p in (10, 30, 60):
        # u(t) = 1 - t/rho has its zero at rho; multiplication by t^p u maps principal part
        # coefficients a_k (k = 1..p, part a_k t^-k) to jet coefficient j = p - k + i of u_i
        T = np.zeros((p, p))
        u = [1.0, -1.0 / rho]
        for kk in range(1, p + 1):
            for i, ui in enumerate(u):
                j = p - kk + i
                if j < p:
                    T[j, p - kk] += ui  # column index reversed: p - kk
        ok3 &= np.allclose(T, np.tril(T))  # triangular after reversal
        ninv = np.linalg.norm(np.linalg.inv(T), 2)
        growth.append(round(math.log(ninv) / p, 3))
        ok3 &= math.log(ninv) <= p * math.log(1 / rho) + math.log(p) + 1e-9
report("3 T triangular after reversal; log||T^-1||/p tends to log(1/rho): %s" % growth, ok3)

# ---------- 4 determinant rule and pole orders ----------
ok4 = True
for _ in range(200):
    d = random.randint(2, 40)
    C = random.uniform(0.1, 2)
    p = random.randint(1, 6)
    # random g with singular values in [e^-Cp, e^Cp]
    Q1, _ = np.linalg.qr(np.random.randn(d, d))
    Q2, _ = np.linalg.qr(np.random.randn(d, d))
    s = np.exp(np.random.uniform(-C * p, C * p, d))
    g = Q1 @ np.diag(s) @ Q2
    lam = 10 ** -random.uniform(2, 6)
    change = lam / d * math.log(abs(np.linalg.det(g)))
    ok4 &= abs(change) <= lam * C * p + 1e-9
for M in (1.0, 5.0, 20.0):
    for Cc in (1.0, 4.0):
        for delta in (0.01, 0.1, 1.0, 10.0):
            lam = 1e-4
            fits = Cc * math.ceil(delta / lam) <= math.floor(M / lam)
            if fits:
                ok4 &= Cc * delta <= M + 1e-9
            if Cc * delta <= M - 2 * Cc * lam:
                ok4 &= fits
report("4 determinant rule change <= lambda C p = C delta; pole orders C p fit N iff C delta <= M (up to lambda)", ok4)

print("ALL PASS" if OK else "SOME FAIL")
