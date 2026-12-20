"""Round 127: BSD Ch. 8 volume-side inequalities, tested on the determinant law they must reproduce.

In the wave limit the energy of a profile is r|q|^2 ((8.2) with delta -> 0), and the volume is the polynomial
F(D) = [u_1...u_n] det(I + diag(u)D)^r of Thm 8.21(iii). Each inequality of §§8.8-8.10 must then hold for F; a
failure would make Thm 8.21 inconsistent. Checks:
  - (8.25): for one edge, u t - V_P(u, t) = r|q|^2 for every u, so the limit is the energy r|q|^2;
  - (8.26) Lemma 8.43: V_new/(k + t) >= V_old(k_x - E/t)/k, adding a wave of mixed degree q_P on x -> y and raising
    k_y by t, on random positive definite D with 3 or 4 vertices (r = 1, 2, 3); and (8.27) as Cauchy-Schwarz;
  - (8.32) Lemma 8.45 holds with equality for F (both sides are affine in the widths);
  - Prop 8.47: the loss R(D, x) = d_[x]F is a Hermitian form in x, >= 0 on the PSD cone; its square root vanishes at
    x = 0, is subadditive and is Lipschitz in x_i with constant sqrt(r F_{-i}); R is nondecreasing in diagonal entries;
  - (8.37): L_new <= (1 + lam)(L_old + F_{-i} p^2/lam) with p^2 = r|q|^2 for an added wave from i, and the infimum
    over lam gives sqrt(L_new) <= sqrt(L_old) + p sqrt(F_{-i});
  - control: with the energy taken as |q|^2 instead of r|q|^2, (8.26) fails for r >= 2.
"""
import math
import numpy as np
rng = np.random.default_rng(127)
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
def randpd(n, s=1.0):
    A = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); return A@A.conj().T/n*s + 0.3*np.eye(n)
def dirder(D, x, r, h=1e-4):
    X = np.outer(x, x.conj())
    return (8*(F(D + h*X, r) - F(D - h*X, r)) - (F(D + 2*h*X, r) - F(D - 2*h*X, r)))/(12*h)
def drop(D, i): return np.delete(np.delete(D, i, 0), i, 1)

good = True
for r in (1, 2, 3):
    q = complex(rng.normal(), rng.normal())
    for u in (0.5, 3.0, 50.0):
        t = 1.7; D = np.array([[u/r, q], [np.conj(q), t/r]])
        good &= abs(u*t - F(D, r) - r*abs(q)**2) < 1e-9
check(good, "(8.25): u t - V_P(u, t) = r|q|^2 for every u, so the one-edge energy is r|q|^2 (the leading term of (8.2))")

def test_826(r, energy_coef, trials=300):
    ok, viol = True, 0
    for _ in range(trials):
        n = rng.integers(2, 5); D = randpd(n); x, y = 0, 1
        qP = complex(rng.normal(), rng.normal())*0.5; t = rng.uniform(0.2, 3.0)
        k = r*D[y, y].real; kx = r*D[x, x].real; E = energy_coef*abs(qP)**2
        Dn = D.copy(); Dn[x, y] += qP; Dn[y, x] += np.conj(qP); Dn[y, y] += t/r
        Do = D.copy(); Do[x, x] -= E/t/r
        if np.linalg.eigvalsh(Dn).min() <= 0 or np.linalg.eigvalsh(Do).min() <= 0: continue   # (8.5) is for D >= 0
        lhs = F(Dn, r)/(k + t); rhs = F(Do, r)/k
        if lhs < rhs - 1e-9: viol += 1
    return viol
good = all(test_826(r, r) == 0 for r in (1, 2, 3))
vc = [test_826(r, 1.0) for r in (2, 3)]
good2 = True
for _ in range(2000):
    a, b = complex(*rng.normal(size=2)), complex(*rng.normal(size=2)); k, t = rng.uniform(.1, 3, 2)
    good2 &= abs(a + b)**2/(k + t) <= abs(a)**2/k + abs(b)**2/t + 1e-12
check(good and good2 and min(vc) > 0, f"(8.26) holds for F on random 2-4 vertex systems (r = 1, 2, 3), (8.27) is Cauchy-Schwarz; control with energy |q|^2: {vc[0]} and {vc[1]} violations of 300 at r = 2, 3")

good = True
for r in (1, 2, 3):
    for _ in range(20):
        n = rng.integers(2, 5); D = randpd(n); c = (rng.normal(size=n) + 1j*rng.normal(size=n))*0.4
        s, x = 0.3, 0
        def V(Dm, T):
            m = Dm.shape[0]; M = np.zeros((m + 1, m + 1), dtype=complex); M[:m, :m] = Dm
            cc = np.delete(c, x) if m < n else c
            M[:m, m] = cc; M[m, :m] = cc.conj(); M[m, m] = T/r; return F(M, r)
        Dm_ = D.copy(); Dm_[x, x] -= s/r
        T, tt = 4.0, 1.5
        dVT = V(D, T) - V(Dm_, T); dV = F(D, r) - F(Dm_, r); Vmx = V(drop(D, x), tt)
        good &= abs(dVT - ((T - tt)*dV + s*Vmx)) < 1e-8
check(good, "(8.32) Lemma 8.45 holds with equality for F")

good = True
for r in (1, 2, 3):
    for _ in range(25):
        n = rng.integers(2, 5); D = randpd(n)
        x = rng.normal(size=n) + 1j*rng.normal(size=n); y = rng.normal(size=n) + 1j*rng.normal(size=n)
        Rx, Ry, Rxy = dirder(D, x, r), dirder(D, y, r), dirder(D, x + y, r)
        good &= Rx >= -1e-7 and math.sqrt(max(Rxy, 0)) <= math.sqrt(max(Rx, 0)) + math.sqrt(max(Ry, 0)) + 1e-5
        a = complex(*rng.normal(size=2)); good &= abs(dirder(D, a*x, r) - abs(a)**2*Rx) < 1e-5*(1 + abs(Rx))
        i = rng.integers(n); p = complex(*rng.normal(size=2)); e = np.zeros(n, dtype=complex); e[i] = p
        lip = math.sqrt(r*F(drop(D, i), r))*abs(p)
        good &= abs(math.sqrt(max(dirder(D, x + e, r), 0)) - math.sqrt(max(Rx, 0))) <= lip + 1e-5
        good &= abs(dirder(D, e, r) - r*abs(p)**2*F(drop(D, i), r)) < 1e-5*(1 + abs(dirder(D, e, r)))
        Dd = D.copy(); Dd[i, i] += 0.4; good &= dirder(Dd, x, r) >= Rx - 1e-6
        good &= dirder(D, 0*x, r) == 0 or abs(dirder(D, 0*x, r)) < 1e-12
        # (8.37) with p^2 = r|q|^2
        Lold, Lnew = Rx, dirder(D, x + e, r)
        for lam in (0.1, 1.0, 5.0):
            good &= Lnew <= (1 + lam)*(Lold + F(drop(D, i), r)*r*abs(p)**2/lam) + 1e-6
check(good, "Prop 8.47 and (8.37) for F: R(D, x) is a nonnegative Hermitian form, sqrt R is a seminorm, Lipschitz in x_i with constant sqrt(r F_{-i}); R nondecreasing in diagonal entries")
print("ALL PASS" if ok_all else "SOME FAIL")
