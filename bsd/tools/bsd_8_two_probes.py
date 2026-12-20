"""Round 154: BSD §§8.11-8.13 (Lemma 8.48 integral identity, (8.44) two probes, monotonicity and the left
differential, (8.45) the three-variable inequality) tested on the determinant law F of Thm 8.21(iii), which V must
equal on the PSD cone (as in round 127). Effective widths k sit on the diagonal as k/r.

Checks:
 1. (8.39) for F: F(D + c[x]) - F(D) = int_0^c R(D + s[x], x) ds with R = d_[x]F (Simpson quadrature), and R >= 0.
 2. (8.44): with two probes of widths t, u and no edge between them, V12 >= u V1 + t V2 - t u V on the PSD cone
    (r = 1, 2, 3). Control: adding an edge between the probes breaks it.
 3. §8.12: every PSD Hermitian matrix is a sum of forms [x] by pivoting (exact reconstruction), and V is
    nondecreasing in the PSD order (F(D + P) >= F(D) for P >= 0).
 4. (8.45): for vertices x, y and a probe z with zero background, Delta V(T) <= (Delta V / k_y) V_{-x}(T), Delta in
    k_x, on the PSD cone (r = 1, 2, 3). It holds with equality for F at every r, since F is affine in k_x with slope
    F(M_{-x}); so this is a consistency check, not a sharp test. The factor V_{-x}(T)/(T k_y) lies in [0, 1].
 5. The capacity bound used in §8.13: for H(s) = max_Y (d_Y + s r_Y) with d_Y <= 0, r_Y <= w (Y = 0 included),
    H(b + lam) <= ((b + lam)_+/b) H(b) + w lam_+.
"""
import numpy as np
rng = np.random.default_rng(154)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1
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
def randpd(n, s=1.0):
    A = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); return A@A.conj().T/n*s + 0.3*np.eye(n)
def psd(M): return np.linalg.eigvalsh((M + M.conj().T)/2).min() >= -1e-12
def cv(n, s=1.0): return (rng.normal(size=n) + 1j*rng.normal(size=n))*s

# 1
ok = True; worst = 0
for r in (1, 2, 3):
    for _ in range(15):
        n = rng.integers(1, 4); D = randpd(n); x = cv(n, 0.7); c = rng.uniform(0.1, 2)
        X = np.outer(x, x.conj())
        R = lambda s, h=1e-4: (F(D + (s + h)*X, r) - F(D + (s - h)*X, r))/(2*h)
        ss = np.linspace(0, c, 41); vals = np.array([R(s) for s in ss])
        integral = (c/40/3)*(vals[0] + vals[-1] + 4*vals[1:-1:2].sum() + 2*vals[2:-1:2].sum())
        diff = F(D + c*X, r) - F(D, r)
        worst = max(worst, abs(integral - diff)/(1 + abs(diff))); ok &= vals.min() >= -1e-8
report("(8.39) for F: integral identity along [x] (max rel err %.1e), R >= 0" % worst, ok and worst < 1e-6)

# 2
def two_probe(D, p1, p2, t, u, r, e12=0.0):
    n = D.shape[0]
    M12 = np.zeros((n + 2, n + 2), complex); M12[:n, :n] = D
    M12[:n, n] = p1; M12[n, :n] = p1.conj(); M12[:n, n + 1] = p2; M12[n + 1, :n] = p2.conj()
    M12[n, n] = t/r; M12[n + 1, n + 1] = u/r; M12[n, n + 1] = e12; M12[n + 1, n] = np.conj(e12)
    M1 = M12[np.ix_(list(range(n)) + [n], list(range(n)) + [n])]
    M2 = M12[np.ix_(list(range(n)) + [n + 1], list(range(n)) + [n + 1])]
    return M12, M1, M2
ok = True; cnt = 0; ctrl = 0; ctrl_cnt = 0
for r in (1, 2, 3):
    for _ in range(250):
        n = rng.integers(1, 4); D = randpd(n); p1, p2 = cv(n, 0.4), cv(n, 0.4); t, u = rng.uniform(0.3, 4, 2)
        M12, M1, M2 = two_probe(D, p1, p2, t, u, r)
        if not (psd(M12) and psd(M1) and psd(M2)): continue
        cnt += 1
        ok &= F(M12, r) >= u*F(M1, r) + t*F(M2, r) - t*u*F(D, r) - 1e-8
        e = complex(*rng.normal(size=2))*0.5
        M12c, _, _ = two_probe(D, p1, p2, t, u, r, e)
        if psd(M12c):
            ctrl_cnt += 1
            if F(M12c, r) < u*F(M1, r) + t*F(M2, r) - t*u*F(D, r) - 1e-8: ctrl += 1
report("(8.44): V12 >= uV1 + tV2 - tuV with no probe-probe edge (%d PSD cases); control with an edge fails in %d/%d"
       % (cnt, ctrl, ctrl_cnt), ok and ctrl > 0)

# 3
ok = True
for _ in range(300):
    n = rng.integers(1, 6); k = rng.integers(1, n + 1)
    A = rng.normal(size=(n, k)) + 1j*rng.normal(size=(n, k)); P = A @ A.conj().T
    Rm = P.copy(); terms = []
    for i in range(n):
        if Rm[i, i].real > 1e-10:
            xcol = Rm[:, i]/np.sqrt(Rm[i, i].real); terms.append(xcol); Rm = Rm - np.outer(xcol, xcol.conj())
        else:
            ok &= np.allclose(Rm[i, :], 0, atol=1e-8)
    ok &= np.allclose(sum(np.outer(v, v.conj()) for v in terms), P, atol=1e-8) and np.allclose(Rm, 0, atol=1e-8)
for r in (1, 2, 3):
    for _ in range(60):
        n = rng.integers(1, 4); D = randpd(n); A = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n))
        ok &= F(D + 0.3*A@A.conj().T, r) >= F(D, r) - 1e-9
report("§8.12: PSD = sum of [x] by pivoting (exact), F nondecreasing in the PSD order", ok)

# 4
def three(kx, ky, T, a, b, c, r):
    return np.array([[kx/r, a, b], [np.conj(a), ky/r, c], [np.conj(b), np.conj(c), T/r]])
ok = True; cnt = 0; worst = -np.inf; ctrl = 0; ok_r1 = True; frac_ok = True
for r in (1, 2, 3):
    for _ in range(600):
        kxm = rng.uniform(0.3, 3); kxp = kxm + rng.uniform(0.05, 3); ky, T = rng.uniform(0.3, 3, 2)
        a, b, c = (complex(*rng.normal(size=2))*0.4 for _ in range(3))
        Mp, Mm = three(kxp, ky, T, a, b, c, r), three(kxm, ky, T, a, b, c, r)
        if not (psd(Mp) and psd(Mm)): continue
        cnt += 1
        dVT = F(Mp, r) - F(Mm, r)
        dV = F(Mp[:2, :2], r) - F(Mm[:2, :2], r)
        Vmx = F(Mp[1:, 1:], r)
        rhs = dV/ky*Vmx
        ok &= dVT <= rhs + 1e-9
        worst = max(worst, dVT - rhs)
        if r == 1: ok_r1 &= abs(dVT - rhs) < 1e-9
        frac_ok &= -1e-12 <= Vmx/(T*ky) <= 1 + 1e-12
        # the reason: F is affine in k_x with slope F(M_{-x}), so both sides equal (k_x+ - k_x-) V_{-x}(T)
        ok &= abs(dVT - (kxp - kxm)*Vmx) < 1e-8*(1 + abs(dVT)) and abs(dV - (kxp - kxm)*ky) < 1e-8*(1 + abs(dV))
report("(8.45) on the determinant law: holds in %d PSD cases (max excess %.1e), with equality for every r, because "
       "dF/dk_x = F(M_{-x}); factor V_{-x}(T)/(T k_y) in [0,1]" % (cnt, worst), ok and ok_r1 and frac_ok)

# 5
ok = True
for _ in range(3000):
    w = rng.uniform(0.5, 5); m = rng.integers(1, 6)
    dY = np.concatenate([[0.0], -rng.uniform(0, 5, m)]); rY = np.concatenate([[0.0], rng.uniform(0, w, m)])
    Hs = lambda s: np.max(dY + s*rY)
    b = rng.uniform(0.1, 5); lam = rng.uniform(-6, 6)
    ok &= Hs(b + lam) <= max(b + lam, 0)/b*Hs(b) + w*max(lam, 0) + 1e-12
report("H(b + lam) <= ((b + lam)_+/b) H(b) + w lam_+ for capacities with slopes in [0, w]", ok)

print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
