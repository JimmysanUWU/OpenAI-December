#!/usr/bin/env python3
"""Round 93: Sha paper §25.3 on an actual elliptic curve: theta sections of a degree-n line bundle on
E = C/(Z + iZ) with the canonical (Gaussian) metric, jets on a d x d torsion grid, and the localized
approximation V = B* U + E1 + E2 of (25.8).

Model (exact up to floating point): the Fock kernel K(z,w) = (2N/pi) e^{2N z conj(w)} for the weight
e^{-2N|z|^2}, periodized by the magnetic translations tau_l f(z) = f(z - l) e^{2N z conj(l) - N|l|^2}; with
2N covol = pi n and n even these commute and the invariant space is the space of sections of a degree-n line
bundle.  Jet functionals: the a-th Taylor coefficient of f / e_x at x in the unit Gaussian frame e_x, normalized
to norm one (frame of the paper's reproducing-kernel paragraph).  Self-checks: the Gram matrix is Hermitian, has
rank exactly n, and its diagonal is 1 up to the lattice tail."""
import numpy as np, math, sys, itertools
np.random.seed(93)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c

def gram(P, Qp, J, N, Lr=2):
    """Gram matrix <k_{x,a}, k_{y,b}> for x in P (rows), y in Qp (cols), jets a, b < J (normalized)."""
    s = math.sqrt(2*N)
    fact = [math.factorial(i) for i in range(J)]
    G = np.zeros((len(P)*J, len(Qp)*J), dtype=complex)
    lams = [complex(a, b) for a in range(-Lr, Lr + 1) for b in range(-Lr, Lr + 1)]
    for i, x in enumerate(P):
        for j, y in enumerate(Qp):
            blk = np.zeros((J, J), dtype=complex)
            for l in lams:
                c0 = 2*N*x*np.conj(y) + 2*N*x*np.conj(l) - 2*N*l*np.conj(y) - N*abs(l)**2 - N*abs(x)**2 - N*abs(y)**2
                if c0.real < -60: continue
                At = 2*N*(np.conj(y) + np.conj(l) - np.conj(x))/s
                Bt = 2*N*(x - l - y)/s
                e = np.exp(c0)
                for a in range(J):
                    for b in range(J):
                        tot = 0
                        for k in range(min(a, b) + 1):
                            tot += At**(a - k)*Bt**(b - k)/(fact[k]*fact[a - k]*fact[b - k])
                        blk[a, b] += e*tot*math.sqrt(fact[a]*fact[b])
            G[i*J:(i + 1)*J, j*J:(j + 1)*J] = blk
    return G

# ---- self-checks on a small instance ----
n0 = 8; N0 = math.pi*n0/2            # covol 1
pts = [complex(u, v) for u in np.linspace(0, 1, 4, endpoint=False) + .03 for v in np.linspace(0, 1, 4, endpoint=False) + .05]
Gs = gram(pts[:6], pts[:6], 3, N0)     # 18 functionals > n0 = 8
ev = np.linalg.eigvalsh((Gs + Gs.conj().T)/2)
herm = np.max(np.abs(Gs - Gs.conj().T))
rk = int(np.sum(ev > 1e-9*ev.max()))
check(herm < 1e-9 and rk == n0, f"theta model: Gram of 18 jet functionals is Hermitian (err {herm:.1e}) and has rank "
      f"exactly n = {n0}, so the periodization gives the sections of a degree-{n0} line bundle")
check(np.max(np.abs(np.diag(Gs) - 1)) < 1e-2, f"diagonal entries are 1 (unit jets) up to the lattice tail at this tiny N, max deviation {np.max(np.abs(np.diag(Gs) - 1)):.1e}")

# ---- the paper's regime: d x d grid, J jets per point, n = d^2 (J + 1) sections (m/N = J/(J+1)) ----
d, J = 6, 8
n = d*d*(J + 1); N = math.pi*n/2
src = [complex(i/d + .013, k/d + .021) for i in range(d) for k in range(d)]
t = complex(.31/d, .17/d)            # a translation off the grid (a "non-torsion" shift)
tgt = [z + t for z in src]
G = gram(src, src, J, N); Q = gram(tgt, src, J, N); VV = gram(tgt, tgt, J, N)
m = len(src)*J
evG = np.linalg.eigvalsh((G + G.conj().T)/2)
# Gaussian decay (25.6): |G_xy| <= exp(O(J) - c N dist^2)
dec_ok = True
for i in range(len(src)):
    for j in range(len(src)):
        dist = min(abs(src[i] - src[j] - complex(a, b)) for a in (-1, 0, 1) for b in (-1, 0, 1))
        blk = np.abs(G[i*J:(i+1)*J, j*J:(j+1)*J]).max()
        dec_ok &= blk <= math.exp(3*J - 0.5*N*dist**2)
check(dec_ok, f"(25.6) Gaussian decay of the Gram entries: |G_xy| <= exp(3J - N dist^2/2) on the {d}x{d} grid, "
      f"N = {N:.0f}, J = {J}")
# (25.7): small singular values: (1/m) sum log+ 1/sigma_i bounded; fraction of eigenvalues below lambda
T0 = 25.0; lam = math.exp(-T0)
frac_small = np.mean(evG < 2*lam)
avg_log = np.mean([max(0, -0.5*math.log(max(e, 1e-300))) for e in evG])
check(frac_small < 0.2, f"(25.7): {np.sum(evG < 2*lam)} of {m} source eigenvalues below 2e^-T0 (T0 = {T0}); "
      f"average log+ 1/sigma = {avg_log:.2f}")
def regularize(M, lam):
    w, U = np.linalg.eigh((M + M.conj().T)/2)
    w = np.maximum(w, lam)
    return U @ np.diag(1/w) @ U.conj().T, U @ np.diag(w) @ U.conj().T
def error_spectrum(B):
    EE = VV - B @ Q.conj().T - Q @ B.conj().T + B @ G @ B.conj().T
    w = np.linalg.eigvalsh((EE + EE.conj().T)/2)
    return np.sort(np.maximum(w, 0))[::-1]
def relrank(w, thr): return np.sum(w > thr)/m
thr = math.exp(-12)
# global approximation B = Q G_+^-1
Ginv, _ = regularize(G, lam)
Bglob = Q @ Ginv
wg = error_spectrum(Bglob)
# localized: cells of c x c grid points (matched source = same index since |t| < spacing/2)
def localized(c):
    cell = [((i // d)//c, (i % d)//c) for i in range(len(src))]
    mask = np.zeros((m, m), dtype=bool)
    for i in range(len(src)):
        for j in range(len(src)):
            if cell[i] == cell[j]:
                mask[i*J:(i+1)*J, j*J:(j+1)*J] = True
    Gc = np.where(mask, G, 0); Qc = np.where(mask, Q, 0)
    Gci, _ = regularize(Gc, lam)
    return Qc @ Gci
B3 = localized(3); w3 = error_spectrum(B3)
B1 = localized(1); w1 = error_spectrum(B1)
kernel_frac = (n - m)/m
print(f"  relative rank of the error above e^-12: global {relrank(wg, thr):.3f}, cells 3x3 {relrank(w3, thr):.3f}, "
      f"single points {relrank(w1, thr):.3f}; kernel fraction (n - m)/m = {kernel_frac:.3f}")
check(relrank(wg, thr) <= kernel_frac + frac_small + 1e-9,
      "(25.8) global: V - Q G_+^-1 U has relative rank at most (kernel of u0) + (small eigenvalues), rest of norm < e^-6")
check(relrank(w1, thr) > relrank(w3, thr) > relrank(wg, thr) - 1e-9,
      "control: cells of a single grid point leave a much larger error than 3x3 cells, which leave more than the global "
      "inverse; the cells must be large compared with the Gaussian width")
nB3 = np.linalg.norm(B3, 2); nB0 = np.linalg.norm(Q @ np.linalg.pinv((G + G.conj().T)/2, rcond=1e-16), 2)
check(math.log(nB3) <= T0 + 3*J, f"log ||B*|| = {math.log(nB3):.1f} <= T0 + O(J) = {T0 + 3*J:.0f} with the "
      f"regularization; without it log||B|| = {math.log(nB0):.1f}")
# translation by a grid vector permutes rows exactly (Example 25.2 / Prop 24.9 last clause)
tg = complex(1/d, 0)
Qg = gram([z + tg for z in src[:6]], src, J, N)
perm_ok = True
for i in range(6):
    z = src[i] + tg
    jidx = min(range(len(src)), key=lambda j: min(abs(z - src[j] - complex(a, b)) for a in (-1, 0, 1) for b in (-1, 0, 1)))
    row = Qg[i*J:(i+1)*J, :]
    tgt_rows = G[jidx*J:(jidx+1)*J, :]
    perm_ok &= np.allclose(np.abs(row), np.abs(tgt_rows), atol=1e-8)
check(perm_ok, "translation by a grid vector t in X[d] acts on the jets by the grid permutation (up to the unit "
      "frame phases)")

# ---- cell-size sweep on a 12 x 12 grid: the localization excess tracks the boundary fraction ----
d2, J2 = 12, 4
n2 = d2*d2*(J2 + 1); N2 = math.pi*n2/2
src2 = [complex(i/d2 + .007, k/d2 + .011) for i in range(d2) for k in range(d2)]
t2 = complex(.29/d2, .23/d2)
tgt2 = [z + t2 for z in src2]
G2 = gram(src2, src2, J2, N2); Q2 = gram(tgt2, src2, J2, N2); VV2 = gram(tgt2, tgt2, J2, N2)
m2 = len(src2)*J2
def spec2(B):
    EE = VV2 - B @ Q2.conj().T - Q2 @ B.conj().T + B @ G2 @ B.conj().T
    w = np.linalg.eigvalsh((EE + EE.conj().T)/2); return np.maximum(w, 0)
def loc2(c):
    cell = [((i // d2)//c, (i % d2)//c) for i in range(len(src2))]
    mask = np.zeros((m2, m2), dtype=bool)
    for i in range(len(src2)):
        for j in range(len(src2)):
            if cell[i] == cell[j]: mask[i*J2:(i+1)*J2, j*J2:(j+1)*J2] = True
    Gc = np.where(mask, G2, 0); Qc = np.where(mask, Q2, 0)
    Gi, _ = regularize(Gc, lam); return Qc @ Gi
base = np.sum(spec2(Q2 @ regularize(G2, lam)[0]) > thr)/m2
kf2 = (n2 - m2)/m2
rows = []
for c in (1, 2, 3, 4, 6, 12):
    ex = np.sum(spec2(loc2(c)) > thr)/m2 - base
    # fraction of grid points with a neighbour (one spacing) in another cell, on the torus
    def strip(i, k):
        ci, ck = i//c, k//c
        for di in range(-1, 2):
            for dk in range(-1, 2):
                if ((i+di) % d2)//c != ci or ((k+dk) % d2)//c != ck: return True
        return False
    bf = np.mean([strip(i, k) for i in range(d2) for k in range(d2)]) if c < d2 else 0.0
    rows.append((c, ex, bf))
    print(f"  cells {c}x{c}: excess relative rank {ex:.3f}, boundary-strip fraction {bf:.3f}")
check(abs(base - kf2) < 0.02, f"12x12 grid, J = {J2}: the global error has relative rank {base:.3f} = kernel fraction {kf2:.3f}")
prods = [r[0]*r[1] for r in rows if r[0] in (3, 4, 6)]
check(max(prods)/min(prods) < 1.3, f"excess x cell side is nearly constant ({', '.join(f'{x:.2f}' for x in prods)}): the "
      "excess is a boundary layer of fixed width (about a third of a spacing), i.e. O(perimeter/area) as in the proof")
check(all(r[1] <= r[2] + 1e-9 for r in rows) and rows[-1][1] < 1e-9 and rows[0][1] > rows[3][1],
      "(25.8) localization: the excess relative rank is at most the boundary-strip fraction for every cell size and "
      "vanishes for a single cell; it decreases as the cells grow")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
