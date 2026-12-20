"""Round 129: BSD §9.2, the spreading convention, the critical lengths (9.8) and Lemma 9.12, with the kernel
calculation run on Ch. 8's volume at finite numbers of copies.

Checks:
  - (9.8): l_i(r, n) = 1 + r_an(r - 1)/(n p_s), p_s = 1 + s(r - 1), s = i/n: in (0, 1] for 0 < r <= 1 and large n,
    increasing in r, product -> r^{r_an}, |l_i - (p_{s+1/n}/p_s)^{r_an}| = O(n^-2); for r_an = 1 the product
    telescopes exactly to r (Example 9.10);
  - Lemma 9.12: adjoining a spread column v to the positive definite base [[I, R], [R*, I]] multiplies the rank by
    r^{r_an}, r = 1 - v*Xv, X = (I - RR*)^{-1}, and the covariance becomes X + Xvv*X/r (Sherman-Morrison);
  - (9.9) at c = r: the Schur complement -(r - 1)/p_s + (r - 1) - s(r - 1)^2/p_s vanishes for every s;
  - for an expanded group of individuals: l_i(r, N) <= 1 + r_an(c - 1)/N when 0 < r <= c;
  - the kernel calculation itself, with Ch. 8's volume F: expand the index into n copies (block I/r_an + (c-1)[u]),
    evaluate the copies in decreasing order, shortening copy i by l_i/r_an; the normalized kernel sum
    sum_i F(shortened) prod_{j>i} l_j / F(full) tends to 0 like 1/n when r is the last pivot, for one index and for an
    index coupled to a second expanded index; control: r = 0.85-0.9 x pivot leaves a kernel of 0.1-0.4.
"""
import math, sys, os
import numpy as np
rng = np.random.default_rng(129)
ok_all = True
def check(c, msg):
    global ok_all
    ok_all &= bool(c)
    print(("PASS " if c else "FAIL ") + msg)
def cdet(M): return 1.0 if M.shape[0] == 0 else np.linalg.det(M)
def F(M, r):
    N = M.shape[0]; f = np.zeros(1 << N, dtype=complex)
    for S in range(1 << N):
        idx = [i for i in range(N) if S >> i & 1]; f[S] = cdet(M[np.ix_(idx, idx)])
    pc = np.array([bin(S).count('1') for S in range(1 << N)])
    fh = np.zeros((N + 1, 1 << N), dtype=complex); fh[pc, np.arange(1 << N)] = f
    g = fh.reshape((N + 1,) + (2,)*N)
    for ax in range(1, N + 1): g = np.cumsum(g, axis=ax)
    fh = g.reshape(N + 1, 1 << N); p = np.zeros_like(fh); p[0] = 1
    for _ in range(r):
        q = np.zeros_like(fh)
        for a in range(N + 1): q[a:] += p[a]*fh[:N + 1 - a]
        p = q
    return float(np.real(np.sum(((-1.0)**(N - pc))*p[N])))
def lengths(rr, n, ran): return np.array([1 + ran*(rr - 1)/(n*(1 + (i/n)*(rr - 1))) for i in range(n)])

good = True
for ran in (1, 2, 3, 5):
    for rr in (0.2, 0.5, 0.9, 1.0):
        prev = None
        for n in (50, 200, 800):
            l = lengths(rr, n, ran)
            if n >= 200: good &= l.min() > 0 and l.max() <= 1 + 1e-12
            ps = 1 + (np.arange(n)/n)*(rr - 1); ps1 = 1 + ((np.arange(n) + 1)/n)*(rr - 1)
            dev = np.max(np.abs(l - (ps1/ps)**ran))*n*n
            good &= dev < 10*ran*ran/rr**2
            if ran == 1: good &= abs(np.prod(l) - rr) < 1e-12
            err = abs(np.prod(l) - rr**ran)
            if prev is not None and ran > 1: good &= err <= prev + 1e-15
            prev = err
        good &= abs(np.prod(lengths(rr, 3200, ran)) - rr**ran) < 0.01*rr**ran
        good &= np.all(lengths(rr + 0.05, 400, ran) >= lengths(rr, 400, ran))
check(good, "(9.8): lengths in (0, 1], increasing in r, product -> r^{r_an}, O(n^-2) from (p_{s+1/n}/p_s)^{r_an}; exact telescoping for r_an = 1")

good = True
for _ in range(100):
    a, k = rng.integers(1, 4), rng.integers(1, 4)
    R = (rng.normal(size=(a, k)) + 1j*rng.normal(size=(a, k)))*0.25
    base = np.block([[np.eye(a), R], [R.conj().T, np.eye(k)]])
    if np.linalg.eigvalsh(base).min() <= 0: continue
    X = np.linalg.inv(np.eye(a) - R@R.conj().T)
    v = (rng.normal(size=a) + 1j*rng.normal(size=a))*0.2; rr = 1 - (v.conj()@X@v).real
    if rr <= 0: continue
    big = np.block([[base, np.r_[v, np.zeros(k)][:, None]], [np.r_[v, np.zeros(k)][None, :].conj(), np.eye(1)]])
    good &= abs(np.linalg.det(big).real/np.linalg.det(base).real - rr) < 1e-10
    R2 = np.hstack([R, v[:, None]]); X2 = np.linalg.inv(np.eye(a) - R2@R2.conj().T)
    good &= np.allclose(X2, X + np.outer(X@v, v.conj()@X)/rr)
    good &= np.allclose(np.linalg.inv(big)[:a, :a], X2)
check(good, "Lemma 9.12: new pivot r = 1 - v*Xv (rank x r^{r_an}), covariance X + Xvv*X/r, X the anchor block of the inverse")

good = True
for _ in range(300):
    rr = rng.uniform(0.05, 3); s = rng.uniform(0, 1); ps = 1 + s*(rr - 1); c = rr
    blk = np.array([[1, 0], [0, -(rr - 1)/ps]]) + (c - 1)*np.outer([math.sqrt(s), 1], [math.sqrt(s), 1])
    good &= abs(blk[0, 0] - ps) < 1e-12 and abs(blk[1, 1] - blk[0, 1]**2/blk[0, 0]) < 1e-12
    cc = rr + rng.uniform(0, 2); N = rng.integers(2, 100)
    good &= max(lengths(rr, N, 3)) <= 1 + 3*(cc - 1)/N + 1e-12
check(good, "(9.9) at c = r: spread entry p_s and zero Schur complement for every s; l_i(r, N) <= 1 + r_an(c - 1)/N for r <= c")

def expand(Mu, counts, r):
    N = sum(counts); U = np.zeros((N, len(counts))); s = 0
    for k, m in enumerate(counts): U[s:s + m, k] = m**-0.5; s += m
    return np.eye(N)/r + U@(Mu - np.eye(len(counts)))@U.T
def kernel_sum(Mu, counts, ran, rr):
    n = counts[0]; l = lengths(rr, n, ran); full = expand(Mu, counts, ran); base = F(full, ran); tot = 0
    for i in reversed(range(n)):
        keep = list(range(i + 1)) + list(range(n, full.shape[0]))
        Mi = full[np.ix_(keep, keep)].copy(); Mi[i, i] -= l[i]/ran
        tot += F(Mi, ran)*(np.prod(l[i + 1:]) if i + 1 < n else 1.0)
    return tot/base
good = True; rep = []
for ran in (2, 3):
    for c in (0.6, 0.9):
        ks = [abs(kernel_sum(np.array([[c]]), [n], ran, c)) for n in (4, 8, 12)]
        ctrl = kernel_sum(np.array([[c]]), [12], ran, 0.9*c)
        good &= ks[2] < ks[0] and ks[2] < 0.06 and ks[2]*12 < 1.0 and ctrl > 0.09; rep.append((ran, c, ks[2], ctrl))
    Mu = np.array([[0.9, 0.3], [0.3, 1.1]]); piv = 0.9 - 0.09/1.1
    k2 = abs(kernel_sum(Mu, [8, 4], ran, piv)); c2 = kernel_sum(Mu, [8, 4], ran, 0.85*piv)
    good &= k2 < 0.05 and c2 > 0.1; rep.append((ran, 'pair', k2, c2))
check(good, "Lemma 9.12's kernel calculation on Ch. 8's volume: kernel -> 0 at the last pivot, not elsewhere: "
      + "; ".join(f"r_an={a} c={b}: {k:.4f} vs ctrl {q:.3f}" for a, b, k, q in rep))
print("ALL PASS" if ok_all else "SOME FAIL")
