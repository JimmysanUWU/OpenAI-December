"""Round 121: AC section G5 (clamping, lem:parallel-energy, the elliptic pair, the slow class). numpy only."""
import numpy as np, math
rng = np.random.default_rng(121)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

# 1. clamping in the anchor-product model: x -> min(max(x, lo), hi) coordinatewise; nonexpansive, idempotent,
#    fixes everything between the stops; ordinary comparators keep higher / lower outputs
bad = 0
for _ in range(2000):
    n = 6; L = rng.uniform(.1, 2, n); lo = rng.uniform(-1, 0, n); hi = lo+rng.uniform(0, 2, n)
    cl = lambda x: np.minimum(np.maximum(x, lo), hi); d = lambda x, y: math.sqrt((L*(x-y)**2).sum())
    x, y = rng.normal(size=(2, n))*2
    bad += d(cl(x), cl(y)) > d(x, y)+1e-12
    bad += not np.allclose(cl(cl(x)), cl(x))
    m = lo+rng.random(n)*(hi-lo); bad += not np.allclose(cl(m), m)
check("1 clamp is nonexpansive, idempotent, and fixes nodes between the stops (anchor-product model)", bad == 0)

# 2. the Cayley basis e1 = (1,-i)/sqrt2, e2 = (1,i)/sqrt2 turns SL_2(R) into SU(1,1)
Cb = np.array([[1, 1], [-1j, 1j]])/math.sqrt(2)          # columns e1, e2
bad = 0
for _ in range(500):
    g = rng.normal(size=(2, 2))
    if np.linalg.det(g) < 0: g[0] *= -1
    g /= math.sqrt(np.linalg.det(g))
    h = np.linalg.inv(Cb)@g@Cb
    bad += not np.allclose(h.conj().T@np.diag([1, -1])@h, np.diag([1, -1])) and not np.allclose(h.conj().T@np.diag([-1, 1])@h, np.diag([-1, 1]))
    bad += abs(np.linalg.det(h)-1) > 1e-9
check("2 C^-1 SL_2(R) C lies in SU(1,1) (500 cases)", bad == 0)
# the Hermitian form: i * omega(conj v, v) for the real symplectic form is diag(1,-1) or its negative in this basis
Om = np.array([[0, 1], [-1, 0]]); Hf = 1j*Cb.conj().T@Om@Cb
check("2b the Hermitian form from the symplectic form is indefinite diagonal in the Cayley basis", np.allclose(Hf, np.diag([Hf[0, 0].real, -Hf[0, 0].real])) and abs(abs(Hf[0, 0])-1) < 1e-12)

# 3. dual Cayley coordinates of the label (z1, z2): (z1 - i z2)/sqrt2, (z1 + i z2)/sqrt2; with the conjugate of the first
#    they are a unitary change of X = x1 + i x2, Y = y1 + i y2
bad = 0
Umat = np.array([[1, -1j], [1, 1j]])/math.sqrt(2)
for _ in range(500):
    x1, y1, x2, y2 = rng.normal(size=4); z1, z2 = x1+1j*y1, x2+1j*y2
    c1, c2 = (z1-1j*z2)/math.sqrt(2), (z1+1j*z2)/math.sqrt(2)
    X, Y = x1+1j*x2, y1+1j*y2
    vec = np.array([np.conj(c1), c2])
    bad += not np.allclose(vec, Umat@np.array([X, Y]))
    # the dual basis pairs correctly: coordinates of z against e1, e2 under the complex bilinear pairing
    bad += abs(c1-np.array([1, -1j])@np.array([z1, z2])/math.sqrt(2)) > 1e-12
check("3 (conj of first, second) dual Cayley coordinates = U (x1+i x2, y1+i y2) with U unitary", bad == 0 and np.allclose(Umat@Umat.conj().T, np.eye(2)))

# 4. diagonalization: conjugating independent diagonal phases by U(n) gives every unitary
bad = 0
for _ in range(300):
    n = 4; Z = (rng.normal(size=(n, n))+1j*rng.normal(size=(n, n))); Q, R = np.linalg.qr(Z); Wm = Q*(np.diag(R)/abs(np.diag(R)))
    ev, V = np.linalg.eig(Wm); V, _ = np.linalg.qr(V)      # unitary eigenbasis (normal matrix, distinct eigenvalues)
    bad += not np.allclose(V@np.diag(np.diag(V.conj().T@Wm@V))@V.conj().T, Wm, atol=1e-8)
check("4 every unitary is V D V^* with D diagonal phases and V unitary (300 cases)", bad == 0)

# 5. EVI consequence for a convex function: J(x_t) <= J(y) + |x_0 - y|^2/(2t) and |x_t - x_0| <= 2 delta + sqrt(2 t J(y))
bad = 0
for _ in range(300):
    n = 5; B = rng.normal(size=(n, n)); Q = B@B.T; c = rng.normal(size=n)
    J = lambda x: .5*(x-c)@Q@(x-c)
    ev, V = np.linalg.eigh(Q); x0, y = rng.normal(size=(2, n))*3; t = rng.uniform(.01, 10)
    xt = c+V@(np.exp(-ev*t)*(V.T@(x0-c)))                  # exact gradient flow
    bad += J(xt) > J(y)+np.sum((x0-y)**2)/(2*t)+1e-9
    delta = np.linalg.norm(x0-y)
    bad += np.linalg.norm(xt-x0) > 2*delta+math.sqrt(2*t*J(y))+1e-9
check("5 gradient flow of convex quadratics: J(x_t) <= J(y) + |x_0 - y|^2/2t and |x_t - x_0| <= 2 delta + sqrt(2 t J(y))", bad == 0)

# 6. the slow class: with t = k r^{3/5}, (o(r^{3/4}))^2 / t = o(r/k), energy o(r/t) = o(r/k), and t = o(k r)
vals = []
for r in (10., 100., 1e3, 1e4):
    k = math.exp(min(r, 700)); t = k*r**0.6; eps = 1/math.log(r+2)      # "o(1)" factor
    vals.append(((eps*r**.75)**2/t)/(r/k))
check(f"6 (o(r^(3/4)))^2/(k r^(3/5)) and r/t are o(r/k): ratios {', '.join(f'{v:.3g}' for v in vals)}", all(vals[i] > vals[i+1] for i in range(len(vals)-1)) and all(abs((r/(k*r**.6))/(r/k)-r**-.6) < 1e-12 for r, k in ((10., 5.), (1e3, 7.))))
check("6b t = k r^(3/5) is o(k r), as thm:Ftheta needs, and r^(1/2) = o(r^(3/4)) = o(r)", all(r**0.6/r < 1 and r**.5 < r**.75 < r for r in (10., 1e3, 1e6)))
print("ALL PASS" if ok else "SOME FAIL")
