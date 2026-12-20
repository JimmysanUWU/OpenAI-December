#!/usr/bin/env python3
"""Round 90: Sha paper §§27.4-27.7 (pairing bound, Lemma 27.11's arithmetic, the height bound (27.10) ending in
C(M), the penalties and the comparison (27.5)), with the linear model of round 89."""
import random, sys, math, importlib.util, os
random.seed(90)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c
spec = importlib.util.spec_from_file_location("bc", os.path.join(os.path.dirname(__file__), "sha_278_block_counting.py"))
src = open(spec.origin).read().split("T = 14")[0]       # reuse the model's functions only
ns = {}; exec(src, ns)
family, rank, G, nullspace, p = ns["family"], ns["rank"], ns["G"], ns["nullspace"], ns["p"]

# 1. the end of (27.10): deg(S/M at R) - delta sum nu_{t-m} -> deg(S/M at mu) + nu E[(1 - m0) tau], and with
#    deg S_Q[mu] = b_S - nu E tau this equals C(M) = b_S - deg M - nu E[m0 tau]
worst = 0
for trial in range(200):
    nu = 1 - math.exp(-.1); mu = random.uniform(.5, 3); e = random.uniform(.5, 4)
    # joint law of (tau, m0): tau in [0, e], m0 in {0, 1}
    atoms = [(random.uniform(0, e), random.random() < .5, random.random()) for _ in range(6)]
    tot = sum(w for _, _, w in atoms); atoms = [(t, m, w/tot) for t, m, w in atoms]
    k = sum(w for t, m, w in atoms if m)                       # length fraction of the mask
    bS = random.uniform(0, 5); degM = random.uniform(-2, 2)
    Etau = sum(t*w for t, m, w in atoms); Em0tau = sum(t*w for t, m, w in atoms if m)
    CM = bS - degM - nu*Em0tau
    T = 20000; delta = 1/T
    eplus = delta*(math.floor(e/delta) + 1); m = delta*math.ceil(mu/delta) + delta; R = eplus + m - delta
    deg_quot_mu = (bS - nu*Etau) - degM
    deg_quot_R = deg_quot_mu + nu*(1 - k)*(R - mu)             # slope nu(1 - k) of the quotient
    nur = lambda r: 0.0 if r < 0 else nu*sum(w for t, mm, w in atoms if not mm and t <= r)
    s = delta*sum(nur(j*delta - m) for j in range(1, int(round(R/delta)) + 1))
    val = deg_quot_R - s
    worst = max(worst, abs(val - CM))
check(worst < 5e-3, f"(27.10) endgame: deg(S_Q[R]/M) - delta sum nu_(t-m) -> C(M) = b_S - deg M - nu E[m0 tau] "
      f"(200 random laws, T = 20000, worst error {worst:.1e})")
# control: without the shift m (adjoining reference cuts at t instead of t - m) the limit is off by nu(1-k)(mu+...)
nu = 1 - math.exp(-.1); err_ctrl = []
for trial in range(20):
    mu = random.uniform(.5, 3); e = 2.0
    atoms = [(random.uniform(0, e), random.random() < .5, 1/4) for _ in range(4)]
    k = sum(w for t, mm, w in atoms if mm); T = 4000; delta = 1/T
    m = delta*math.ceil(mu/delta) + delta; R = delta*(math.floor(e/delta) + 1) + m - delta
    nur = lambda r: 0.0 if r < 0 else nu*sum(w for t, mm, w in atoms if not mm and t <= r)
    s_shift = delta*sum(nur(j*delta - m) for j in range(1, int(round(R/delta)) + 1))
    s_noshift = delta*sum(nur(j*delta) for j in range(1, int(round(R/delta)) + 1))
    err_ctrl.append((s_noshift - s_shift, nu*(1 - k)*m))
check(all(abs(a - b) < 2e-3 for a, b in err_ctrl) and max(a for a, b in err_ctrl) > 0, "control: without the delay m the subtracted sum is too large by about nu(1-k) m, so "
      "the bound would undershoot C(M); the reference cuts must enter with delay m")

# 2. penalties: (27.10) + (27.12) give (27.4) with the factor 1/2
for trial in range(1000):
    bev = random.uniform(0, 3); bt = random.uniform(0, 3); h = random.uniform(0, 3); CMv = h + bev + bt + random.uniform(0, .1)
    Dd1 = random.uniform(0, bev + 2*bt)          # any value allowed by (27.12)
    lhs = h + .5*Dd1
    if lhs > CMv + 1e-12: ok = False; print("FAIL penalty step"); break
else:
    print("PASS (27.4) from (27.10) and (27.12): h_T + (1/2)(b_ev + 2 sum b_t) <= h_T + b_ev + sum b_t, the 2 in "
          "(27.12) is absorbed by the 1/2")

# 3. inverse images do not increase discrepancy: Delta(pi^-1 A, pi^-1 B) <= Delta(A, B), even if pi is not onto
def span_dim(vs): return rank(vs) if vs else 0
def rand_sub(n, d): return [[random.randrange(p) for _ in range(n)] for _ in range(d)]
def inter_dim(A, B, n):
    return span_dim(A) + span_dim(B) - span_dim(A + B)
def preimage_dim(Pi, A, n_src, n_tgt):
    # dim {x : Pi x in span A} = dim ker(Pi) + dim(span A ∩ im Pi)
    im = [[Pi[i][j] for i in range(n_tgt)] for j in range(n_src)]
    return (n_src - span_dim(im)) + inter_dim(A, im, n_tgt)
good = True
for trial in range(300):
    ns_, nt = random.randrange(2, 7), random.randrange(2, 7)
    Pi = [[random.randrange(p) for _ in range(ns_)] for _ in range(nt)]
    if random.random() < .5:                     # make it lose rank
        Pi[-1] = [0]*ns_
    A = rand_sub(nt, random.randrange(0, nt + 1)); B = rand_sub(nt, random.randrange(0, nt + 1))
    dA, dB, dAB = span_dim(A), span_dim(B), inter_dim(A, B, nt)
    Delta = dA + dB - 2*dAB
    pA, pB = preimage_dim(Pi, A, ns_, nt), preimage_dim(Pi, B, ns_, nt)
    # preimage of A ∩ B is the intersection of preimages
    AB = nullspace([[x for x in row] for row in []], 0) if False else None
    # compute A ∩ B explicitly: solve a A = b B
    M = [[A[i][c] for i in range(len(A))] + [(-B[j][c]) % p for j in range(len(B))] for c in range(nt)] if (A and B) else []
    if A and B:
        sol = nullspace(M, len(A) + len(B))
        ABv = [[sum(s[i]*A[i][c] for i in range(len(A))) % p for c in range(nt)] for s in sol]
    else:
        ABv = []
    pAB = preimage_dim(Pi, ABv, ns_, nt) if ABv else (ns_ - span_dim([[Pi[i][j] for i in range(nt)] for j in range(ns_)]))
    good &= pA + pB - 2*pAB <= Delta
check(good, "§27.7: discrepancy of inverse images under the specialized evaluation is at most that of the masks "
      "(300 random cases, half of them with evaluation losing rank)")

# 4. comparison of generated cuts for two block families (27.5 before reduction): sum over t of discrepancies of
#    G_t(X), G_t(Y) <= the counts for X, Y minus twice the count for X∩Y, and (27.7) turns this into
#    Delta(X[R], Y[R]) + 8 R^2 / T (units D = 1, delta = 1)
good = True
for trial in range(12):
    l = 3
    c1 = [[random.randrange(p) for _ in range(l)] for _ in range(1)]
    c2 = [[random.randrange(p) for _ in range(l)] for _ in range(1)]
    X, Y, XY = family(c1, l), family(c2, l), family(c1 + c2, l)
    T = 12; R = 5
    tot = 0
    for t in range(1, R + 1):
        gx = []; gy = []
        for start in range(0, T - t + 1):
            gx += [[0]*start + v + [0]*(T - t - start) for v in X(t)]
            gy += [[0]*start + v + [0]*(T - t - start) for v in Y(t)]
        dx, dy = span_dim(gx), span_dim(gy); dxy = dx + dy - span_dim(gx + gy)
        tot += dx + dy - 2*dxy
        good &= dxy >= G(XY, t, T)            # generated by the intersection family is inside the intersection
    dXR, dYR = len(X(R)), len(Y(R))
    dXYR = len(XY(R))
    good &= tot/T <= (dXR + dYR - 2*dXYR) + 8*R*R/T + 1e-12
check(good, "(27.5) mechanism: G_t(X ∩ Y) ⊆ G_t(X) ∩ G_t(Y), and (1/T) sum_t Delta(G_t X, G_t Y) <= Delta(X[R], Y[R]) "
      "+ 8R^2/T in the linear model")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
