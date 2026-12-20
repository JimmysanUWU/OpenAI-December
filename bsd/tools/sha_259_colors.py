#!/usr/bin/env python3
"""Round 94: Sha paper §25.4, Lemma 25.9 (compression by colors) and the comparison (25.9), in a finite
model: the register is functions on the circle Z/(20W) (positions), a matrix has 'motion in [lo, hi]' if its
(i, j) entry vanishes unless i - j (mod 20W, taken in (-10W, 10W]) lies in [lo, hi]; the colors are the twenty
intervals of length W, P_j their projections, I(x) the initial segments of length x of every color, and
[A] = sum_j P_j A P_j."""
import numpy as np, sys
rng = np.random.default_rng(94)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c
W = 12; L = 20*W
pos = np.arange(L)
diff = (pos[:, None] - pos[None, :]) % L
diff = np.where(diff > L//2, diff - L, diff)
def rand_motion(lo, hi, density=0.15):
    M = rng.standard_normal((L, L))*(rng.random((L, L)) < density)
    return np.where((diff >= lo) & (diff <= hi), M, 0.0)
color = pos // W
P = [np.diag((color == j).astype(float)) for j in range(20)]
def br(A): return sum(P[j] @ A @ P[j] for j in range(20))
def Imask(x): return ((pos % W) < x).astype(float)
def on_domain(M, x):   # restrict to the domain I(x)
    return M * Imask(x)[None, :]
def mod_range(M, x):   # quotient by I(x) in the target
    return M * (1 - Imask(x))[:, None]
# 1. independence of rounding: a difference of motion in [-8W, -4W + a] has zero bracket
a = 2
D = rand_motion(-8*W, -4*W + a)
check(np.allclose(br(D), 0), "Lemma 25.9: a matrix of motion in [-8w, -4w + a] has zero bracket, so the bracket is "
      "independent of the rounding")
# 2. multiplicativity for nonpositive motion (growth <= 0)
good = True
for _ in range(20):
    A = rand_motion(-4*W, 0); B = rand_motion(-4*W, 0)
    good &= np.allclose(br(A @ B), br(A) @ br(B))
check(good, "on matrices of motion in [-4w, 0] the bracket is multiplicative (20 random pairs)")
# control: with forward motion the bracket is not multiplicative
A = rand_motion(-4*W, W//2); B = rand_motion(-4*W, W//2)
check(not np.allclose(br(A @ B), br(A) @ br(B)), "control: with forward motion w/2 multiplicativity fails")
# 3. the comparison for small positive growth a < w/20 (here a = 2 positions out of W = 12, a stand-in for a < w/20)
good_l = good_r = True
for _ in range(20):
    E = rand_motion(-4*W, 0)          # e.g. a place indicator (nonpositive motion)
    B = rand_motion(-4*W, a)
    good_l &= np.allclose(on_domain(br(E @ B) - br(E) @ br(B), W - a), 0)
    good_r &= np.allclose(mod_range(br(B @ E) - br(B) @ br(E), a), 0)
check(good_l, "e_v[B_v] = [e_v B_v] on I(w - a) for B of motion <= a (left multiplication)")
check(good_r, "[B_v]e_v = [B_v e_v] modulo I(a) (right multiplication)")
# control: on the whole domain, or without the quotient, the identities fail
E = rand_motion(-4*W, 0); B = rand_motion(-4*W, a)
check(not np.allclose(br(E @ B) - br(E) @ br(B), 0) and not np.allclose(br(B @ E) - br(B) @ br(E), 0),
      "control: without restricting to I(w - a), resp. passing to the quotient by I(a), the identities fail")
# 4. rank bound: rank [E] <= 20 rank E
good = True
for _ in range(10):
    r = rng.integers(1, 5)
    X = rng.standard_normal((L, r)); Y = rng.standard_normal((r, L))
    E = X @ Y
    good &= np.linalg.matrix_rank(br(E)) <= 20*r
check(good, "rank [E] <= 20 rank E (the bound 20 rho, independent of the number of places)")
# 5. (25.9): U of motion [0, c] and V of motion [0, a] (exact roundings of forward evaluations), B = B0 + Bneg with
#    B0 of motion [0, a - c] and Bneg a rounding error of motion in [-8w, -4w]; V = B0 U + E1 with E1 of small
#    rank. Then on I(w - a - c): V - [B]U = [E1] exactly, of rank <= 20 rank E1, with no commutation hypothesis.
c = 1
good = True; nontriv = 0
for _ in range(10):
    U = rand_motion(0, c); B0 = rand_motion(0, a - c); Bneg = rand_motion(-8*W, -4*W)
    k = 2; E1 = np.zeros((L, L))
    for _ in range(k):
        i0 = rng.integers(L); u = np.zeros(L); v = np.zeros(L); u[i0] = 1; v[(i0 - 1) % L] = rng.standard_normal()
        E1 += np.outer(u, v)
    V = B0 @ U + E1
    B = B0 + Bneg
    lhs = on_domain(V - br(B) @ U, W - a - c)
    rhs = on_domain(br(E1), W - a - c)
    good &= np.allclose(lhs, rhs) and np.linalg.matrix_rank(lhs) <= 20*k
    nontriv += not np.allclose(on_domain(V - B @ U, W - a - c), lhs)
check(good and nontriv > 0, "(25.9): on I(w - a - c), V - [B]U = [E1] exactly (rank <= 20 rank E1), although V - BU "
      "itself differs (the backward rounding error of B drops out of the bracket)")
# I(x) has normalized length x/w
check(abs(Imask(5).mean() - 5/W) < 1e-12, "I(x) has normalized length x/w")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
