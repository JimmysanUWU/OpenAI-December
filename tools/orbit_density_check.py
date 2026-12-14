"""Round 102: AC sec C11 (transport energy density of a group orbit). numpy only."""
import numpy as np
rng = np.random.default_rng(102)
ok = True
def rep(name, cond, info=""):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name, info)
def expm(M, terms=40):
    out = np.eye(len(M)); P = np.eye(len(M))
    for k in range(1, terms): P = P @ M / k; out = out + P
    return out

# 1. Speed of an SL2(R) orbit in the upper half plane (isometries of H^2): p(U)^2 = lim d(x, exp(hU)x)^2/h^2 is quadratic
def mob(g, z): return (g[0, 0]*z + g[0, 1]) / (g[1, 0]*z + g[1, 1])
def dH(z, w): return np.arccosh(1 + abs(z - w)**2 / (2*z.imag*w.imag))
def p2(U, x, h=1e-5): return dH(x, mob(expm(h*U), x))**2 / h**2
bad = 0
for _ in range(200):
    x = complex(rng.normal(), np.exp(rng.normal()))
    U = rng.normal(size=(2, 2)); U[1, 1] = -U[0, 0]; V = rng.normal(size=(2, 2)); V[1, 1] = -V[0, 0]
    lhs = p2(U+V, x) + p2(U-V, x); rhs = 2*p2(U, x) + 2*p2(V, x)
    bad += abs(lhs - rhs) > 1e-4*(1 + rhs)
rep("1a orbit speed satisfies the parallelogram law (quadratic)", bad == 0, f"violations {bad}")
x = 1j; K = np.array([[0, 1], [-1, 0.]])                     # rotation generator fixes i
rep("1b ker p is the stabilizer's Lie algebra (rotation about i)", p2(K, x) < 1e-8)
# 1c left translation: speed at gx of gUg^-1 equals speed at x of U (left coordinates independent of base point)
g = expm(np.array([[0.3, 1.1], [0.2, -0.3]])); U = np.array([[0.5, 0.7], [-0.4, -0.5]])
rep("1c speed in left coordinates independent of base point", abs(p2(g @ U @ np.linalg.inv(g), mob(g, x)) - p2(U, x)) < 1e-5*p2(U, x))

# 2. First-order product formula remainder O(h^2)
U = rng.normal(size=(3, 3)); V = rng.normal(size=(3, 3))
rs = [np.linalg.norm(expm(h*U) @ expm(h*V) - expm(h*(U+V))) / h**2 for h in (1e-1, 1e-2, 1e-3)]
rep("2 exp(hU)exp(hV) - exp(h(U+V)) = O(h^2)", np.ptp(rs[1:]) < 0.05*rs[-1], " ".join(f"{r:.3f}" for r in rs))

# 3. Parallelogram additivity: P(v,w) + (v + P(v',w)) = P(v+v',w) up to two opposite triangles (signed areas)
def shoelace(P): P = np.asarray(P); x, y = P[:, 0], P[:, 1]; return 0.5*np.sum(x*np.roll(y, -1) - np.roll(x, -1)*y)
bad = 0
for _ in range(500):
    v, vp, w = rng.normal(size=(3, 2))
    a1 = shoelace([0*v, v, v+w, w]); a2 = shoelace([v, v+vp, v+vp+w, v+w]); a3 = shoelace([0*v, v+vp, v+vp+w, w])
    t = shoelace([0*v, v, v+vp]); tw = shoelace([w, v+w, v+vp+w])
    bad += abs(a1 + a2 - a3 - (t - tw)) > 1e-12 or abs(t - tw) > 1e-12   # the two triangles are translates: they cancel
rep("3 parallelogram decomposition: the two triangles are translates and cancel", bad == 0)

# 4. Positive semidefiniteness: Q(U,V) = (p(U)^2 + p(V)^2)/2 + b(U,V) >= 0 iff |b| <= area bound in the p-metric
def Qmat(P, B): return np.block([[P/2, B/2], [B.T/2, P/2]])
bad = 0; ctrl = 0
for _ in range(500):
    k = rng.integers(2, 5); Mh = rng.normal(size=(k, k)); P = Mh @ Mh.T + 0.1*np.eye(k)
    A = rng.normal(size=(k, k)); A = A - A.T
    S = np.linalg.cholesky(P); Sinv = np.linalg.inv(S)
    nrm = np.linalg.norm(Sinv @ A @ Sinv.T, 2)
    B1 = A / nrm * rng.uniform(0, 1)                         # |b(v,w)| <= |v|_p |w|_p
    bad += np.min(np.linalg.eigvalsh(Qmat(P, B1))) < -1e-9
    B2 = A / nrm * 1.2                                        # exceeds the area bound on some pair
    ctrl += np.min(np.linalg.eigvalsh(Qmat(P, B2))) < -1e-9
rep("4a area bound makes the density PSD", bad == 0)
rep("4b control: exceeding the area bound breaks PSD", ctrl == 500)

# 5. Frame independence: rotating the oriented frame leaves the density unchanged; reversing orientation flips b
bad = 0
for _ in range(300):
    k = 3; Mh = rng.normal(size=(k, k)); P = Mh @ Mh.T; A = rng.normal(size=(k, k)); A = A - A.T
    U, V = rng.normal(size=(2, k)); th = rng.uniform(0, 7); c, s = np.cos(th), np.sin(th)
    dens = lambda U, V: 0.5*(U @ P @ U + V @ P @ V) + U @ A @ V
    bad += abs(dens(c*U + s*V, -s*U + c*V) - dens(U, V)) > 1e-9
    bad += abs((dens(V, U) - 0.5*(U @ P @ U + V @ P @ V)) + (dens(U, V) - 0.5*(U @ P @ U + V @ P @ V))) > 1e-9
rep("5 density invariant under frame rotation; b odd under orientation reversal", bad == 0)

# 6. Prescribing both first derivatives at a point determines b: b(U,V) recovered from densities of g = exp(sU + tV)-type maps
k = 3; A = rng.normal(size=(k, k)); A = A - A.T; Mh = rng.normal(size=(k, k)); P = Mh @ Mh.T
dens = lambda U, V: 0.5*(U @ P @ U + V @ P @ V) + U @ A @ V
E = np.eye(k); Brec = np.array([[dens(E[i], E[j]) - 0.5*(P[i, i] + P[j, j]) for j in range(k)] for i in range(k)])
rep("6 b recovered from densities on basis pairs", np.allclose(Brec, A))
print("ALL PASS" if ok else "SOME FAIL")
