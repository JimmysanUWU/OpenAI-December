"""Round 107: AC sec D8-D9 (metric formula (D7), one-step bounds, saturation, interval preservation, clips, (D9),
purity, Prop D.15). Model: tensor products of anchors on k wires, object = temperature vector tau in [0,1]^k,
l = sum L_i tau_i, D(a,b) = sum L_i max(a_i - b_i, 0) (tensorized anchor order), d^2 = sum L_i (a_i - b_i)^2,
meet/join = min/max, central shift a - s = tau - s. numpy only."""
import numpy as np
rng = np.random.default_rng(107)
ok = True
def rep(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info)
k = 5
def mk(): return rng.uniform(0.2, 3, k)
def D(a, b, L): return float(np.sum(L*np.maximum(a - b, 0)))
def ell(a, L): return float(np.sum(L*a))
def d2(a, b, L): return float(np.sum(L*(a - b)**2))
def integral(f, T, n=4000):
    s = (np.arange(n) + 0.5)*T/n; return float(sum(f(x) for x in s)*T/n)

# 0. the model satisfies the axioms used: D >= 0, opposite-defect identity, (D6) with min/max, (D2) for shifts
bad = 0
for _ in range(300):
    L = mk(); a, b = rng.uniform(0, 1, k), rng.uniform(0, 1, k); s = rng.uniform(-1, 1)
    bad += abs((D(b, a, L) - D(a, b, L)) - (ell(b, L) - ell(a, L))) > 1e-12
    bad += abs(D(a, b, L) - (ell(a, L) - ell(np.minimum(a, b), L))) > 1e-12 or abs(D(a, b, L) - (ell(np.maximum(a, b), L) - ell(b, L))) > 1e-12
    bad += abs(d2(a + s, b, L) - (d2(a, b, L) + 2*s*(ell(a, L) - ell(b, L)) + np.sum(L)*s*s)) > 1e-12   # (D2)
rep("0 model satisfies the opposite-defect identity, (D6) and (D2)", bad == 0)

# 1. (D7) metric formula and its chord bound; Pythagoras through the join; anchor example L (s-t)^2
bad7 = badc = badj = 0
for _ in range(60):
    L = mk(); a, b = rng.uniform(0, 1, k), rng.uniform(0, 1, k); T = 1.0
    I = 2*integral(lambda s: D(a - s, b, L) + D(b - s, a, L), T)
    bad7 += abs(I - d2(a, b, L)) > 1e-5
    badc += d2(a, b, L) > T*(D(a, b, L) + D(b, a, L)) + 1e-12
    j = np.maximum(a, b); badj += abs(d2(a, b, L) - d2(a, j, L) - d2(b, j, L)) > 1e-12
rep("1a d^2 = 2 int_0^T [D(a-s,b) + D(b-s,a)] ds (60 pairs)", bad7 == 0)
rep("1b chord bound d^2 <= T [D(a,b) + D(b,a)] and Pythagoras through the join", badc == 0 and badj == 0)
Lw, s_, t_ = 1.3, 0.9, 0.25
rep("1c anchor example: 2L int_0^{s-t} (s-t-v) dv = L (s-t)^2", abs(2*Lw*integral(lambda v: s_ - t_ - v, s_ - t_) - Lw*(s_ - t_)**2) < 1e-9)
# control: the formula needs the integral up to the cap width; stopping at T/2 undercounts when |a_i - b_i| > T/2
L = np.ones(k); a = np.array([0.9, 0.1, 0.5, 0.5, 0.5]); b = np.array([0.0, 1.0, 0.5, 0.5, 0.5])
rep("1d control: integrating only to half the cap width misses", 2*integral(lambda s: D(a - s, b, L) + D(b - s, a, L), 0.5) < d2(a, b, L) - 0.1)

# 2. one-step bounds: for a >= b, z = (a-h) v b: 2h D(z,b) <= d(a,b)^2 - d(z,b)^2 <= 2h D(a,b); Riemann sums converge
bad = 0; errs = []
for _ in range(200):
    L = mk(); b = rng.uniform(0, .5, k); a = b + rng.uniform(0, .5, k); h = rng.uniform(0.01, 0.3)
    z = np.maximum(a - h, b); mid = d2(a, b, L) - d2(z, b, L)
    bad += not (2*h*D(z, b, L) - 1e-12 <= mid <= 2*h*D(a, b, L) + 1e-12)
for n in (10, 100, 1000):
    L = np.array([1.0, 2.0, .5, 1.5, 1.0]); b = np.array([.1, .2, .0, .3, .4]); a = b + np.array([.5, .1, .7, .3, .2])
    h = 1.0/n; lo = hi = 0.0; x = a.copy()
    for i in range(n):
        z = np.maximum(x - h, b); lo += 2*h*D(z, b, L); hi += 2*h*D(x, b, L); x = z
    errs.append(hi - lo)
rep("2a one-step sandwich 2h D(z,b) <= d(a,b)^2 - d(z,b)^2 <= 2h D(a,b) (200 cases)", bad == 0)
rep("2b left and right Riemann sums close up like 1/n", errs[0] > errs[1] > errs[2] and errs[2] < 1e-2, " ".join(f"{e:.1e}" for e in errs))

# 3. saturation (T = 1): d(a,b)^2 = l(b) - l(a) for a <= b holds iff D(b-s,a) equals its chord; with one endpoint pure
# (tau in {0,1}) the pair is saturated exactly when the other endpoint is pure (Prop D.15(3))
bad = 0
grid = [0.0, 0.25, 0.5, 0.75, 1.0]
for _ in range(400):
    L = mk(); x = rng.choice([0.0, 1.0], k)                   # pure
    y = np.minimum(x, rng.choice(grid, k))                    # y <= x
    sat = abs(d2(x, y, L) - (ell(x, L) - ell(y, L))) < 1e-12
    pure_y = np.all(np.isin(y, [0.0, 1.0]))
    chord = all(abs(D(x - s, y, L) - (1 - s)*D(x, y, L)) < 1e-12 for s in np.linspace(0, 1, 11))
    bad += sat != pure_y or sat != chord
rep("3 saturation = chord condition = purity of the other endpoint (400 pairs)", bad == 0)

# 4. purity: D(a,c_t) = (1-t) l(a) iff l(a ^ c_t) = t l(a) iff tau in {0,1}^k; clip lengths l([a]_{l,u}) = l(c_l) + (u-l) l(a)
bad = 0; ctrl = 0
for _ in range(300):
    L = mk(); pure = rng.uniform() < .5
    a = rng.choice([0.0, 1.0], k) if pure else rng.uniform(0, 1, k)
    Lt = float(np.sum(L))
    t = rng.uniform(0.05, 0.95); l_, u_ = np.sort(rng.uniform(0, 1, 2))
    c = lambda t: np.full(k, t)
    eq1 = abs(D(a, c(t), L) - (1 - t)*ell(a, L)) < 1e-12; eq2 = abs(ell(np.minimum(a, c(t)), L) - t*ell(a, L)) < 1e-12
    clip = np.minimum(np.maximum(a, c(l_)), c(u_))
    clipform = abs(ell(clip, L) - (l_*Lt + (u_ - l_)*ell(a, L))) < 1e-12
    if pure: bad += not (eq1 and eq2 and clipform)
    else: ctrl += (not eq1) and (not clipform)
rep("4a pure objects: both purity forms and the clip length formula hold", bad == 0)
rep("4b control: generic objects fail both", ctrl > 100, f"{ctrl} of ~150")
# 4c the two clip expressions agree (modularity) and the product example: clipping a 0/1 reading at t scales length by t
bad = 0
for _ in range(200):
    a = rng.uniform(0, 1, k); l_, u_ = np.sort(rng.uniform(0, 1, 2))
    bad += np.abs(np.minimum(np.maximum(a, l_), u_) - np.maximum(np.minimum(a, u_), l_)).max() > 0
rep("4c (a v c_l) ^ c_u = (a ^ c_u) v c_l", bad == 0)

# 5. (D9): D(a-s,b) = D((a-s) v c_0, b ^ c_{1-s}) for objects with caps [0,1]
bad = 0
for _ in range(300):
    L = mk(); a, b = rng.uniform(0, 1, k), rng.uniform(0, 1, k); s = rng.uniform(0, 1)
    bad += abs(D(a - s, b, L) - D(np.maximum(a - s, 0), np.minimum(b, 1 - s), L)) > 1e-12
rep("5 identity (D9)", bad == 0)

# 6. Prop D.15(2): for pure a, (a-s) v c_0 = a ^ c_{1-s}; if a-h <= b <= a+h then interior clips agree. Controls.
bad = 0
for _ in range(300):
    a = rng.choice([0.0, 1.0], k); s = rng.uniform(0, 1)
    bad += np.abs(np.maximum(a - s, 0) - np.minimum(a, 1 - s)).max() > 1e-12
    l_, u_ = 0.3, 0.6; h = rng.uniform(0, 0.29); b = np.clip(a + rng.uniform(-h, h, k), 0, 1)
    bad += np.abs(np.clip(a, l_, u_) - np.clip(b, l_, u_)).max() > 1e-12
a = np.full(k, 0.45); b = a + 0.1
rep("6a pure: (a-s) v c_0 = a ^ c_{1-s} and nearby objects have the same interior clips", bad == 0)
rep("6b control: for a non-pure object nearby clips differ", np.abs(np.clip(a, .3, .6) - np.clip(b, .3, .6)).max() > 0.05)

# 7. Prop D.15(4): m <= a pure-local, b >= m, a - s <= b for all s > 0 => a <= b; deficit of (a-s) v m is s (l(a) - l(m))
bad = 0
for _ in range(300):
    L = mk(); a = rng.choice([0.0, 1.0], k); m = np.zeros(k)          # m = c_0 is pure and local
    s = rng.uniform(0, 1)
    bad += abs((ell(a, L) - ell(np.maximum(a - s, m), L)) - s*(ell(a, L) - ell(m, L))) > 1e-12
rep("7 length deficit of (a-s) v m from a is s (l(a) - l(m)) for pure m <= a", bad == 0)

# 8. Lemma D.14 (preservation on an interval): passage to a residue (a subset S of the wires) that preserves the
# length difference of [a,b] preserves every defect D(x-s,y) inside the interval. Control: a residue that loses length.
bad = 0; ctrl = 0
for _ in range(200):
    L = mk(); S = rng.uniform(size=k) < .6; S[0] = True
    a = rng.uniform(0, .5, k); b = a.copy(); b[S] += rng.uniform(0, .5, S.sum())          # differ only on S
    for _ in range(5):
        x = a + rng.uniform(0, 1, k)*(b - a); y = a + rng.uniform(0, 1, k)*(b - a); s = rng.uniform(0, .5)
        bad += abs(D(x - s, y, L) - D((x - s)[S], y[S], L[S])) > 1e-12
    b2 = b.copy(); b2[~S] += 0.3
    if (~S).any():
        x, y = b2, a; ctrl += abs(D(x, y, L) - D(x[S], y[S], L[S])) > 1e-6
rep("8a residue preserving the length difference preserves defects in the interval", bad == 0)
rep("8b control: a residue that loses length changes defects", ctrl > 0, f"{ctrl} cases")
print("ALL PASS" if ok else "SOME FAIL")
