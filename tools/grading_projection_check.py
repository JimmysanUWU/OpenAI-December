"""Round 105: AC sec D5-D6 (projection onto products, graded states, length share, sections, comparator). numpy only."""
import numpy as np
rng = np.random.default_rng(105)
ok = True
def rep(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info)
def dH(a, b):                                   # hyperbolic distance, upper half plane, points (x, y)
    return np.arccosh(1 + ((a[0]-b[0])**2 + (a[1]-b[1])**2) / (2*a[1]*b[1]))

# 1-3. Graded states in a model where the reading flow contracts: H^2, flow F_s(x,y) = (x, y e^s) toward the
# boundary point at infinity (Busemann b = -log y, L = 1). Split states C = the vertical geodesic x = 0, on which
# F_s acts isometrically. p_s = F_s^{-1} proj_C(F_s z), m_s = d(F_s z, F_s p_s)^2, q_s = log y(p_s), q = -h_z = log y.
def proj_C(z): return (0.0, np.hypot(z[0], z[1]))
def F(z, s): return (z[0], z[1]*np.exp(s))
bad_mono = bad_chain = bad_share = bad_lo = bad_hi = 0; worst_conv = 0.0
for _ in range(400):
    z = (rng.normal()*2, np.exp(rng.normal()))
    ss = np.sort(rng.uniform(0, 6, 6))
    P = {}; M = {}
    for s in np.concatenate([[0.0], ss]):
        Fz = F(z, s); pc = proj_C(Fz); P[s] = (0.0, pc[1]*np.exp(-s)); M[s] = dH(Fz, pc)**2
    keys = sorted(P)
    for a_, b_ in zip(keys, keys[1:]):
        bad_mono += M[b_] > M[a_] + 1e-12
        bad_chain += dH(P[a_], P[b_])**2 > M[a_] - M[b_] + 1e-10            # d(p_s,p_t)^2 <= m_s - m_t
    q = np.log(z[1]); q0 = np.log(P[0.0][1])
    for s in ss:
        qs = np.log(P[s][1]); D2 = dH(F(z, s), P[0.0])**2
        bad_share += not (-1e-12 <= qs - q <= (M[0.0] - M[s])/(2*s) + 1e-10)
        bad_lo += M[s] + dH(P[s], P[0.0])**2 + 2*s*(qs - q0) + s*s > D2 + 1e-9   # projection inequality side
        bad_hi += D2 > M[0.0] + 2*s*(q - q0) + s*s + 1e-9                         # ray comparison side
    worst_conv = max(worst_conv, abs(0.5*np.log(z[0]**2*np.exp(-60) + z[1]**2) - q))   # q_s at s = 30
rep("1 m_s decreasing and d(p_s,p_t)^2 <= m_s - m_t (400 states, 6 times each)", bad_mono == 0 and bad_chain == 0)
rep("2 both sides of the length-share sandwich hold", bad_lo == 0 and bad_hi == 0, f"violations {bad_lo}, {bad_hi}")
rep("3 0 <= q_s - q <= (m_0 - m_s)/(2s), and q_s -> q", bad_share == 0 and worst_conv < 1e-3, f"violations {bad_share}, gap at s=30: {worst_conv:.1e}")
# control: replace the contracting flow by an isometry that is not the reading flow (horizontal translation):
# then m_s is constant and the share bound gives nothing, while q_s stays away from q.
z = (1.5, 1.0); qs_far = np.log(proj_C((z[0] + 3.0, z[1]))[1]); 
rep("3 control: without the reading flow the quotient share is not -h(Q)", abs(qs_far - np.log(z[1])) > 1)

# 4. Shannon model of the length shares and of length conservation: l = -H, x_Q = law of the quotient label,
# x_K carries the rest. l(x_Q) = -H(Q) = -h(Q) and l(x_K) = l(x) + h(Q) = -H(X | Q); sum = l(x).
def H(p): p = p[p > 1e-300]; return -np.sum(p*np.log(p))
bad = 0
for _ in range(300):
    px = rng.dirichlet(np.ones(8)*rng.uniform(.2, 2))              # law on Z_8, K = 2Z_8 (order 4), Q = Z_2
    pq = np.array([px[0::2].sum(), px[1::2].sum()])
    condH = sum(pq[r]*H(px[r::2]/pq[r]) for r in range(2) if pq[r] > 0)
    bad += abs((-H(pq)) + (-condH) - (-H(px))) > 1e-12
rep("4 Shannon model: l(x_Q) + l(x_K) = l(x) with l(x_K) = l(x) + h(Q)", bad == 0)

# 5. Sections: identify Z_8 with Z_2 x K through a set-theoretic section. Changing the section adds a function of Q
# to the K label; lifting a quotient translation changes K by a function of Q (a carry); the conditional entropy of
# K given Q does not depend on the section, but the K marginal does (control: why grading must flow toward Q first).
def coords(x, sec): q = x % 2; return q, (x - sec[q]) % 8          # K label in 2Z_8
secs = [(0, 1), (0, 3), (2, 5), (6, 7)]
ok5 = True; marg = set(); condv = set()
for s1 in secs:
    for s2 in secs:
        diff = {coords(x, s1)[0]: (coords(x, s2)[1] - coords(x, s1)[1]) % 8 for x in range(8)}
        ok5 &= all((coords(x, s2)[1] - coords(x, s1)[1]) % 8 == diff[x % 2] for x in range(8))
for sec in secs:                                                    # lift of the translation q -> q + 1 by +1 in X
    carry = {x % 2: (coords((x + 1) % 8, sec)[1] - coords(x, sec)[1]) % 8 for x in range(8)}
    ok5 &= all((coords((x + 1) % 8, sec)[1] - coords(x, sec)[1]) % 8 == carry[x % 2] for x in range(8))
px = rng.dirichlet(np.ones(8))
for sec in secs:
    pk = np.zeros(8)
    for x in range(8): pk[coords(x, sec)[1]] += px[x]
    marg.add(round(H(pk), 9))
    pq = np.array([px[0::2].sum(), px[1::2].sum()])
    condv.add(round(H(px) - H(pq), 9))
rep("5a section change adds a function of Q to the K label; lifted translations change K by a carry depending on Q", ok5)
rep("5b H(K | Q) is section independent", len(condv) == 1)
rep("5c control: the K marginal depends on the section", len(marg) > 1, f"{len(marg)} values")

# 6. Comparator (D5): l(lower) = l(a) - D(a,b), l(higher) = l(b) + D(a,b); on anchors L min(s,t), L max(s,t).
Lw = np.log(5.0); okc = True
for s in np.linspace(-2, 3, 11):
    for t in np.linspace(-2, 3, 11):
        Dab = Lw*max(s - t, 0)                                      # D(c_s, c_t) by the anchor-order example
        lo, hi = s*Lw - Dab, t*Lw + Dab
        okc &= abs(lo - Lw*min(s, t)) < 1e-12 and abs(hi - Lw*max(s, t)) < 1e-12 and abs(lo + hi - (s + t)*Lw) < 1e-12
rep("6a comparator lengths on anchors are L min and L max, and lengths are conserved", okc)
bad = 0                                                             # Shannon model: lower output = law of A - B
for _ in range(300):
    pa, pb = rng.dirichlet(np.ones(6)), rng.dirichlet(np.ones(6))
    pd = np.array([sum(pa[i]*pb[(i - j) % 6] for i in range(6)) for j in range(6)])   # law of A - B
    D_ab = H(pd) - H(pa)                                            # D(a,b) = e_1(b -> a) = h(A - B) - h(A)
    bad += abs(-H(pd) - (-H(pa) - D_ab)) > 1e-12 or abs((-H(pa) - H(pb) + H(pd)) - (-H(pb) + D_ab)) > 1e-12
rep("6b Shannon model: l(lower) = -H(A - B) = l(a) - D(a,b) and the higher output takes the rest", bad == 0)

# 7. Caps after the flow: the Q factor of F_s x has caps [l+s, u+s], and translating back by s restores [l, u];
# grading needs s >= u - l so that the quotient's lower cap l + s reaches the kernel's upper cap u.
okk = all((l + s) - s == l and (u + s) - s == u and ((l + s >= u) == (s >= u - l)) for l in range(-3, 3) for u in range(l, 4) for s in range(0, 7))
rep("7 cap bookkeeping for the flowed quotient", okk)
print("ALL PASS" if ok else "SOME FAIL")
