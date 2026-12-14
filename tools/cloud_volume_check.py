"""Round 91: AC section B1 (L2035-2143), normalized log volume, lem:cloud-volume
and the negligible-increase bound.  numpy only.

1. Width: sqrt(2 pi) E max <x,g> equals half the perimeter of the convex hull,
   and for the hub (h,0) with cloud points (0,a..b) it is h + (b-a)/2 + O(1/h);
   the cloud points alone have width b - a = O(B^-1/2).
2. Matrix model: soft_{H0}(lambda log sigma_i) - H0 log d -> (lambda/d) sum log sigma_i
   with error O(1/H0); at rank r < d the same subtraction goes to -infinity
   like H0 log(r/d).
3. Determinant rule in the matrix model is exact: sum log sigma_i(gM) =
   log|det g| + sum log sigma_i(M) for M of full row rank.
4. Direct sum: soft_{H0+w}(H0 log d_i + v_i) - H0 log d -> sum p_i v_i + w H(p).
   Control: width H0 alone gives no entropy term.
5. Negligible increase: a row of m contractions has norm <= sqrt m (equality at
   identities); the summation map has norm sqrt m; contracting a shared label
   of size m with these row maps gives sum_j (tensor_x A_j^x) T exactly.
6. Vertical displacement of the hub: sqrt(h^2+y^2) - h = O(1/h).
"""
import numpy as np
rng = np.random.default_rng(91)
fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1

def soft(w, a):
    a = np.asarray(a, float); m = a.max()
    return m + w * np.log(np.exp((a - m) / w).sum())

# 1. width
def width(pts):
    th = np.linspace(0, 2*np.pi, 200001)
    u = np.stack([np.cos(th), np.sin(th)], 1)
    hK = (pts @ u.T).max(0)
    # sqrt(2pi) * E|g| * mean support = sqrt(2pi)*sqrt(pi/2)*(1/2pi) int h = (1/2) int h
    return 0.5 * np.trapezoid(hK, th)
def halfper_triangle(h, a, b):
    return ((b - a) + np.hypot(h, a) + np.hypot(h, b)) / 2
ok = True
for h, a, b in [(5, -0.3, 0.7), (50, 0.2, 0.9), (500, -1.0, -0.1)]:
    pts = np.array([[h, 0], [0, a], [0, b]], float)
    W = width(pts)
    ok &= abs(W - halfper_triangle(h, a, b)) < 1e-6 * h
    ok &= abs(W - (h + (b - a) / 2)) <= (a*a + b*b) / (2*h) + 1e-6 * h
check("1a width = half perimeter = h + (b-a)/2 + O(1/h)", ok)
seg = width(np.array([[0, -0.3], [0, 0.7], [0, 0.1]], float))
check("1b cloud points alone: width = b - a (segment length)", abs(seg - 1.0) < 1e-6)

# 2. matrix model
lam = 0.1; d = 6
sig = np.exp(rng.normal(size=d))
target = lam / d * np.log(sig).sum()
errs = []
for H0 in [1e2, 1e3, 1e4, 1e5]:
    val = soft(H0, lam * np.log(sig)) - H0 * np.log(d)
    errs.append(abs(val - target) * H0)
check("2a matrix: error O(1/H0) (H0*err bounded: %s)" % np.round(errs, 4),
      max(errs) < 1.0 and abs(errs[-1] - errs[-2]) < 0.01)
r = 4
vals = [soft(H0, lam * np.log(sig[:r])) - H0 * np.log(d) for H0 in [1e2, 1e3, 1e4]]
check("2b rank 4 < 6: value ~ H0 log(r/d) -> -inf",
      all(abs(v / H0 - np.log(r / d)) < 1e-2 for v, H0 in zip(vals, [1e2, 1e3, 1e4])))

# 3. determinant rule
ok = True
for _ in range(200):
    k = 9
    M = rng.normal(size=(d, k)) + 1j * rng.normal(size=(d, k))
    g = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    s1 = np.log(np.linalg.svd(g @ M, compute_uv=False)).sum()
    s0 = np.log(np.linalg.svd(M, compute_uv=False)).sum()
    ok &= abs(s1 - s0 - np.log(abs(np.linalg.det(g)))) < 1e-8
check("3 determinant rule exact in matrix model (200 cases)", ok)

# 4. direct sum entropy term
ok = True; ctrl = True
for _ in range(50):
    k = rng.integers(2, 5)
    di = rng.integers(1, 20, size=k); D = di.sum(); p = di / D
    v = rng.normal(size=k); w = rng.uniform(0.05, 2)
    H = -(p * np.log(p)).sum()
    tgt = (p * v).sum() + w * H
    H0 = 1e6
    val = soft(H0 + w, H0 * np.log(di) + v) - H0 * np.log(D)
    ok &= abs(val - tgt) < 1e-3
    val0 = soft(H0, H0 * np.log(di) + v) - H0 * np.log(D)
    ctrl &= abs(val0 - (p * v).sum()) < 1e-3 and (H < 1e-9 or abs(val0 - tgt) > 1e-2)
check("4a direct sum: sum p_i v_i + w H(p) (50 cases)", ok)
check("4b control: width H0 alone gives no entropy term", ctrl)

# 5. negligible increase pieces
ok = True
for _ in range(100):
    m = rng.integers(1, 7); n = 3
    A = [rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)) for _ in range(m)]
    A = [a / np.linalg.norm(a, 2) for a in A]
    row = np.hstack(A)
    ok &= np.linalg.norm(row, 2) <= np.sqrt(m) + 1e-9
ok &= abs(np.linalg.norm(np.hstack([np.eye(3)] * 5), 2) - np.sqrt(5)) < 1e-12
ok &= abs(np.linalg.norm(np.ones((1, 7)), 2) - np.sqrt(7)) < 1e-12
check("5a row of m contractions has norm <= sqrt m; identities and summation attain sqrt m", ok)
# label contraction: T has legs at 2 cloud points (dims 2,3); label D(m) on both
m = 4; T = rng.normal(size=(2, 3))
A = [rng.normal(size=(2, 2)) for _ in range(m)]; Bm = [rng.normal(size=(3, 3)) for _ in range(m)]
lab = np.zeros((m, m)); np.fill_diagonal(lab, 1)          # D_S(m) on two points
TL = np.einsum('ab,jk->ajbk', T, lab)                      # legs (a,j) at x, (b,k) at y
RA = np.stack(A, 1)  # (2, m, 2): row map  e_j (x) v -> A_j v
RB = np.stack(Bm, 1)
out = np.einsum('pja,ajbk,qkb->pq', RA, TL, RB)
direct = sum(A[j] @ T @ Bm[j].T for j in range(m))
check("5b shared label + row maps gives sum_j (A_j (x) B_j) T exactly", np.allclose(out, direct))

# 6. vertical displacement
ok = all(np.hypot(h, 0.8) - h <= 0.8**2 / (2*h) + 1e-15 for h in [1e1, 1e2, 1e4])
check("6 hub displacement: extra length O(1/h)", ok)

print("ALL PASS" if fails == 0 else "FAILS: %d" % fails)
