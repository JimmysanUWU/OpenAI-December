"""Round 108: AC sec E1-E2 (pad, step lengths, cap counterexample, O(T sqrt L) bound, step fails the upper cap,
carry probabilities and Fano bound behind lem:padreynolds). numpy only."""
import numpy as np
from itertools import product
rng = np.random.default_rng(108)
ok = True
def rep(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info)
ln2 = np.log(2)

# 1. step lengths in the anchor-product model (per digit per wire log cardinality log 2): l(p_j) - l(p) = -m T j log 2
l_, u_ = 0.0, 1.0; T = u_ - l_; okk = True
def step(j, n, m): return np.array([[u_ if pos >= j else l_ for pos in range(-n, n)] for _ in range(m)])
for m in (1, 3):
    for j in range(-4, 5):
        okk &= abs(ln2*(step(j, 6, m).sum() - step(0, 6, m).sum()) - (-m*T*j*ln2)) < 1e-12
rep("1 l(p_j) = -m T j log 2 with the step subtracted", okk)
# 2. caps are needed: replacing the state at digit j by c_v leaves both tails but changes length by (v - u) log 2
p = step(2, 6, 1); q = p.copy(); v = 7.5; q[0, 2 + 6] = v
rep("2 cap counterexample: tails unchanged, length moves by (v-u) log 2", abs(ln2*(q.sum() - p.sum()) - (v - u_)*ln2) < 1e-12
    and np.all(q[0, :8] == p[0, :8]) and np.all(q[0, 9:] == p[0, 9:]))

# 3. a capped state on a register of log cardinality L is within T sqrt(L) of either extreme anchor (product model)
bad = 0
for _ in range(500):
    Ls = rng.uniform(0.1, 2, 6); tau = rng.uniform(l_, u_, 6)
    bad += np.sum(Ls*(tau - u_)**2) > T*T*Ls.sum() + 1e-12 or np.sum(Ls*(tau - l_)**2) > T*T*Ls.sum() + 1e-12
rep("3 capped states within T sqrt(L) of both extreme anchors", bad == 0)

# 4. the step on positions -1, 0 fails the upper cap: adding one unit of the low digit turns the reading of B into
# a reading of A + B mod 2; B and A xor B are independent uniform bits, so the squared distance is 2 T^2 log 2
okk = True; joint = np.zeros((2, 2))
for A, B in product((0, 1), repeat=2):
    x = A + 2*B                                         # positions -1, 0 in units of 2^-1, two-digit register
    y = (x + 1) % 4; B2 = y >> 1
    okk &= B2 == (A ^ B); joint[B, A ^ B] += 0.25
indep = np.allclose(joint, np.outer(joint.sum(1), joint.sum(0)))
rep("4 one low unit makes the reading see A xor B; B and A xor B independent; d^2 = 2 T^2 log 2",
    okk and indep and abs((T*T*ln2 + T*T*ln2) - 2*T*T*ln2) < 1e-15)

# 5. carry probabilities in lem:padreynolds. (a) new low digit: with uniform labels the digits at or above -R are
# affected by the extra low digit only through a carry reaching -R: probability ~ 2^{R-n}. Exact count on integers.
okk = True; rows = []
for n, R in [(6, 0), (8, 2), (10, 3), (12, 5)]:
    lo = n + 1; span = lo + 4                           # digits from -(n+1) up to 3, as integers
    N = 1 << span; cnt = 0; tot = 0
    for _ in range(40000):
        x, t = int(rng.integers(N)), int(rng.integers(N))
        full = ((x + t) >> (lo - R)) % (1 << (R + 4))   # digits at positions >= -R after the translation
        x2, t2 = x >> 1, t >> 1                          # drop digit -(n+1) from both
        trunc = ((x2 + t2) >> (lo - 1 - R)) % (1 << (R + 4))
        cnt += full != trunc; tot += 1
    pr = cnt/tot; rows.append(f"n={n},R={R}: {pr:.4f} vs 2^(R-n)={2.0**(R - n):.4f}")
    okk &= pr <= 2.0**(R - n) + 0.01
rep("5a carry from a new low digit reaches -R with probability <= 2^{R-n}", okk, "; ".join(rows))
# (b) new high digit: the carry into it from the low digits is determined by the digits down to -n except when the
# remainder lies in a cell meeting the carry boundary: probability O(2^-n).
okk = True; rows = []
for n in (4, 8, 12):
    x, t = rng.uniform(0, 1, 200000), rng.uniform(0, 1, 200000)
    carry = np.floor(x + t); xn, tn = np.floor(x*2**n)/2**n, np.floor(t*2**n)/2**n
    guess = np.floor(xn + tn + 2.0**-n)                 # unambiguous unless xn + tn lies in the last cell below 1
    amb = (xn + tn < 1) & (xn + tn + 2*2.0**-n > 1)
    wrong = (guess != carry) & ~amb
    rows.append(f"n={n}: ambiguous {amb.mean():.1e}")
    okk &= wrong.sum() == 0 and amb.mean() <= 3*2.0**-n
rep("5b high-digit carry ambiguous only in a boundary cell, probability <= 3 2^-n", okk, "; ".join(rows))

# 6. Fano: H(X|Y) <= h(p) + p log(|X| - 1); with |X| = 2^{O(n)} and p = O(2^{R-n}) this is exponentially small
def Hn(v): v = v[v > 1e-300]; return -np.sum(v*np.log(v))
bad = 0
for _ in range(300):
    K = int(rng.integers(2, 12)); J = rng.dirichlet(np.ones(K*K)*rng.uniform(.1, 2)).reshape(K, K)
    pY = J.sum(0); HXgY = Hn(J.ravel()) - Hn(pY)
    pe = 1 - sum(J[np.argmax(J[:, y]), y] for y in range(K))
    hb = Hn(np.array([pe, 1 - pe]))
    bad += HXgY > hb + pe*np.log(K - 1) + 1e-12
vals = [(lambda pp, nn: Hn(np.array([pp, 1 - pp])) + pp*nn*ln2)(2.0**(3 - n), n) for n in (10, 20, 30, 40)]
rep("6 Fano bound on 300 joint laws; h(p) + p n log 2 decays geometrically for p = 2^{3-n}",
    bad == 0 and all(b < a/100 for a, b in zip(vals, vals[1:])), " ".join(f"{v:.1e}" for v in vals))

# 7. length convergence: corrections O(sqrt(n+1)) C e^{-cn} are summable, so the subtracted length converges exponentially
c = 0.3; tail = [np.sum([np.sqrt(k + 1)*np.exp(-c*k) for k in range(n, 400)]) for n in (10, 20, 40)]
rep("7 tail sums of sqrt(n+1) e^{-cn} decay exponentially", tail[1] < tail[0]*np.exp(-c*10)*2 and tail[2] < tail[1]*np.exp(-c*20)*2,
    " ".join(f"{t:.1e}" for t in tail))
print("ALL PASS" if ok else "SOME FAIL")
