"""Round 110: AC sec E4-E6 (borrow prediction in slicing and tails, low-tail boundary fraction, triangle inequality
for D_s, (E3) speed formula in a Gaussian entropy model with a non-Maxwell control, shear and dilation bounds,
unitary = orthogonal on the realification). numpy only."""
import numpy as np
rng = np.random.default_rng(110)
ok = True
def rep(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info)

# 1. borrow prediction (prop:padslice high digit, lem:padtails lower output): the borrow from the lower positions of
# X - Y is [x_low < y_low]; predicting it from the top b digits is exact unless the two buffers coincide (prob 2^-b)
okk = True; rows = []
for nlow, b in [(8, 2), (10, 4), (12, 5)]:
    M = 1 << nlow; x, y = np.meshgrid(np.arange(M), np.arange(M), indexing="ij")
    true = x < y; xb, yb = x >> (nlow - b), y >> (nlow - b)
    pred = xb < yb; tie = xb == yb
    okk &= np.all(pred[~tie] == true[~tie]) and abs(tie.mean() - 2.0**-b) < 1e-12
    rows.append(f"nlow={nlow}, b={b}: tie prob {tie.mean():.4f}")
rep("1 borrow predicted from buffers exactly unless buffers coincide (probability 2^-b)", okk, "; ".join(rows))

# 2. low-digit borrow (prop:padslice): doing the unit change cyclically on the lowest q digits instead of the full
# word differs only if a carry runs through that buffer: probability 2^-q under uniform labels
okk = True
for nw, q in [(10, 3), (12, 5)]:
    M = 1 << nw; x = np.arange(M)
    full = (x - 1) % M
    cyc = (x & ~((1 << q) - 1)) | (((x & ((1 << q) - 1)) - 1) % (1 << q))
    okk &= abs((full != cyc).mean() - 2.0**-q) < 1e-12
rep("2 cyclic buffer replacement fails exactly when a borrow runs through the buffer (2^-q)", okk)

# 3. low tails (lem:padtails): toggling X by one unit at depth i changes the low part above depth floor(i/2) only when
# X is within one such unit of a block boundary: fraction <= 2 * 2^{-(i - floor(i/2))}
okk = True; rows = []
for i in (6, 10, 14):
    h = i//2; nbits = i + 4; M = 1 << nbits; x = np.arange(M)
    for sign in (+1, -1):
        y = (x + sign*(1 << 0)) % M                   # unit at depth i in units where depth i is bit 0
        changed = (x >> (i - h)) != (y >> (i - h))     # the part above depth floor(i/2) (i - h bits up)
        frac = changed.mean(); rows.append(f"i={i}: {frac:.2e}")
        okk &= frac <= 2*2.0**-(i - h) + 1e-12
rep("3 boundary fraction for the low-tail toggle is exponentially small", okk, "; ".join(rows[::2]))

# 4. D_s in the anchor-product model: nonincreasing in s, vanishing beyond the cap width, triangle inequality
bad = 0
for _ in range(500):
    L = rng.uniform(.2, 2, 4); a, b, c = rng.uniform(0, 1, (3, 4)); s, t = rng.uniform(0, 1, 2)
    Ds = lambda x, y, s: float(np.sum(L*np.maximum(x - s - y, 0)))
    bad += Ds(a, c, s + t) > Ds(a, b, s) + Ds(b, c, t) + 1e-12
    bad += Ds(a, b, s + t) > Ds(a, b, s) + 1e-12 or Ds(a, b, 1.0) > 1e-12
rep("4 D_{s+t}(a,c) <= D_s(a,b) + D_t(b,c); D_s nonincreasing and zero beyond the cap width", bad == 0)

# 5. (E3) in the Gaussian entropy model (Shannon sign, T = 1): a Maxwell state is an isotropic Gaussian; with
# D(a,b) = h(A - B) - h(A) computed by numerical convolution, D(g_t a, g_v a) = m log(sqrt(e^{2t}+e^{2v})/e^t)
xs = np.linspace(-40, 40, 16001); dx = xs[1] - xs[0]
def ent(p): p = p/np.sum(p*dx); q = p[p > 1e-300]; return -np.sum(q*np.log(q))*dx
def conv(p, q): r = np.convolve(p, q[::-1], mode="same")*dx; return r       # law of A - B
gauss = lambda s: np.exp(-xs**2/(2*s*s))/np.sqrt(2*np.pi)/s
worst = 0.0
for t, v in [(0.0, 0.0), (0.3, -0.5), (-0.4, 0.8), (1.0, 1.2)]:
    pa, pb = gauss(np.exp(t)), gauss(np.exp(v))
    Dnum = ent(conv(pa, pb)) - ent(pa)
    worst = max(worst, abs(Dnum - np.log(np.sqrt(np.exp(2*t) + np.exp(2*v))/np.exp(t))))
rep("5a (E3) per real dimension in the Gaussian model, by numerical convolution", worst < 1e-4, f"max error {worst:.1e}")
ua = np.where(np.abs(xs) <= np.sqrt(3), 1/(2*np.sqrt(3)), 0.0)                  # uniform law with variance 1
Du = ent(conv(ua, ua)) - ent(ua)
rep("5b control: a non-Maxwell (uniform) state misses the formula at t = v = 0", abs(Du - np.log(np.sqrt(2))) > 0.02, f"{Du:.4f} vs log sqrt2 = {np.log(np.sqrt(2)):.4f}")
# 5c the normalized comparator on (a,a): outputs g_{+log sqrt2} a and g_{-log sqrt2} a; the unit diagonal is (1,1)/sqrt2
R = np.array([[1, -1], [1, 1]])/np.sqrt(2)
rep("5c rotating (X, Y) to ((X-Y)/sqrt2, (X+Y)/sqrt2) is orthogonal and the diagonal entries are 1/sqrt2", np.allclose(R @ R.T, np.eye(2)))

# 6. shear and dilation bounds: (D3) with e = m T log sqrt(1+z^2) gives displacement^2 <= m T^2 log(1+z^2);
# [[1, 2 sinh t],[0,1]] has singular values e^t, e^{-t}; d(a, g_t a) <= C T sqrt(m) min(|t|, sqrt|t|)
okk = True
for z in rng.normal(size=50)*3:
    m, T = 3, 0.7; e = m*T*np.log(np.sqrt(1 + z*z)); okk &= abs(2*T*e - m*T*T*np.log(1 + z*z)) < 1e-12
for t in rng.normal(size=50)*3:
    sv = np.linalg.svd(np.array([[1, 2*np.sinh(t)], [0, 1]]), compute_uv=False)
    okk &= np.allclose(sorted(sv), sorted([np.exp(t), np.exp(-t)]))
ts = np.concatenate([np.logspace(-4, 0, 50), np.logspace(0, 3, 50)])
ratio = np.where(ts < 300, np.sqrt(np.log1p(4*np.sinh(np.minimum(ts, 300))**2)), np.sqrt(2*ts))/np.minimum(ts, np.sqrt(ts))
rep("6 shear bound arithmetic, singular values of the 2 sinh t shear, and sqrt(log(1+4 sinh^2 t)) / min(t, sqrt t) bounded",
    okk and ratio.max() < 2.5, f"max ratio {ratio.max():.2f}")

# 7. tensor square of a real Maxwell state is complex Maxwell: a unitary acts orthogonally on real coordinates
okk = True
for n in (1, 2, 4):
    A = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); U, _ = np.linalg.qr(A)
    Rr = np.block([[U.real, -U.imag], [U.imag, U.real]])
    okk &= np.allclose(Rr.T @ Rr, np.eye(2*n))
rep("7 realification of a unitary is orthogonal", okk)

# 8. paddefect determinant step: a change c(g) that is additive under iteration and never makes D negative is zero
okk = True
for c in (-0.3, 0.0, 0.4):
    D0 = 1.0; vals = [D0 + k*c for k in range(-20, 21)]
    okk &= (min(vals) >= 0) == (c == 0.0)
rep("8 iterating g and g^-1 with nonnegative defects forces the constant change to vanish", okk)
print("ALL PASS" if ok else "SOME FAIL")
