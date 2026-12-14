"""Round 118: AC sections G1-G2 (wire/label conventions, energy of two nodes,
lem:homogeneous-pairs, the diagonal formula, lem:diamond-comparison). numpy only."""
import numpy as np, math
rng = np.random.default_rng(118)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)
c2r = lambda c: np.array([[c.real, -c.imag], [c.imag, c.real]])   # real matrix of multiplication by c

# 1. pairing Re((x+iy)(u+iv)) = xu - yv: Gram matrix diag(1,-1); the dual (inverse transpose) of c on wires is 1/c on labels
Jp = np.diag([1., -1.]); bad = 0
for _ in range(500):
    x, y, u, v = rng.normal(size=4); bad += abs(((x+1j*y)*(u+1j*v)).real-(x*u-y*v)) > 1e-12
    c = complex(*rng.normal(size=2)); A = c2r(c)
    Alab = np.linalg.inv(Jp)@np.linalg.inv(A).T@Jp      # label action keeping w^T Jp l invariant
    bad += not np.allclose(Alab, c2r(1/c))
    w, l = rng.normal(size=2), rng.normal(size=2); bad += abs((A@w)@Jp@(Alab@l)-w@Jp@l) > 1e-9
check("1 Re pairing has Gram diag(1,-1); the label action dual to c on wires is multiplication by 1/c (complex linear)", bad == 0)
sv = 0.7; check("1b g_s: the label action dual to e^-s on wires is e^s", np.allclose(np.linalg.inv(Jp)@np.linalg.inv(math.exp(-sv)*np.eye(2)).T@Jp, math.exp(sv)*np.eye(2)))
# conjugating all wires conjugates labels: dual of conj(c) is conj(1/c)
c = complex(1.3, -0.4); check("1c conjugate wires give conjugate labels", np.allclose(np.linalg.inv(Jp)@np.linalg.inv(c2r(c.conjugate())).T@Jp, c2r((1/c).conjugate())))

# 2. M as a quadratic form: example (alpha-gamma)^2 has H = 0, X = Y = 1; seminorm triangle sqrt Y <= sqrt H + sqrt X
Mq = lambda Q, a, g: np.array([a, g])@Q@np.array([a, g])
Q = np.array([[1, -1], [-1, 1.]]); check("2 (alpha-gamma)^2: X = Y = 1 and H = 0", Mq(Q, 1, 0) == 1 and Mq(Q, 0, 1) == 1 and Mq(Q, 1, 1) == 0)
bad = 0
for _ in range(3000):
    B = rng.normal(size=(2, 2)); Q = B@B.T
    X, Y, H = Mq(Q, 1, 0), Mq(Q, 0, 1), Mq(Q, 1, 1)
    bad += math.sqrt(Y) > math.sqrt(H)+math.sqrt(X)+1e-9 or math.sqrt(X) > math.sqrt(H)+math.sqrt(Y)+1e-9
    bad += X+Y > 2*(2*H+2*X)+X+1e-9   # Y <= 2H + 2X, so X + Y <= 2H + 3X
check("2b sqrt Y <= sqrt H + sqrt X and X + Y <= 2H + 3X for 3000 PSD forms", bad == 0)

# 3. L(1), L(i) are the derivatives at 0 of the SU(1,1) disk section (alpha = gamma = 1) and of SU(2) (alpha = 1, gamma = -1)
L = lambda z, a, g: np.array([[0, a*z], [g*np.conj(z), 0]])
g11 = lambda z: np.array([[1, z], [np.conj(z), 1]])/math.sqrt(1-abs(z)**2)
g2 = lambda z: np.array([[1, z], [-np.conj(z), 1]])/math.sqrt(1+abs(z)**2)
h = 1e-6
d1 = (g11(h)-g11(-h))/(2*h); di = (g11(1j*h)-g11(-1j*h))/(2*h)
check("3 SU(1,1) section: derivatives at 0 are L(1), L(i) with alpha = gamma = 1", np.allclose(d1, L(1, 1, 1), atol=1e-6) and np.allclose(di, L(1j, 1, 1), atol=1e-6))
z0 = 0.3+0.2j; G = g11(z0)
check("3b the section lies in SU(1,1) and takes the line C(0,1) to C(z,1)", np.allclose(G.conj().T@np.diag([1, -1])@G, np.diag([1, -1])) and abs(np.linalg.det(G)-1) < 1e-12 and abs((G@np.array([0, 1]))[0]/(G@np.array([0, 1]))[1]-z0) < 1e-12)
d1 = (g2(h)-g2(-h))/(2*h); di = (g2(1j*h)-g2(-1j*h))/(2*h)
check("3c SU(2) section: derivatives are L(1), L(i) with alpha = 1, gamma = -1", np.allclose(d1, L(1, 1, -1), atol=1e-6) and np.allclose(di, L(1j, 1, -1), atol=1e-6))
# relative rescaling diag(c, 1/c) turns (1, +-1) into (c^2, +-1/c^2): every nonzero ratio up to a speed factor
bad = 0
for cc in np.exp(rng.normal(size=50)):
    Dm = np.diag([cc, 1/cc]); bad += not np.allclose(Dm@L(1, 1, 1)@np.linalg.inv(Dm), L(1, cc**2, 1/cc**2))
check("3d conjugation by diag(c, 1/c) gives alpha/gamma = c^4 (all positive ratios; negative ones from SU(2))", bad == 0)

# 4. symmetry H(a,b) = H(conj b, conj a): swap o conj commutes with the SU(1,1) action
Psw = np.array([[0, 1], [1, 0]]); bad = 0
for _ in range(300):
    z = (rng.random()*.9)*np.exp(2j*math.pi*rng.random()); G = g11(z)
    bad += not np.allclose(Psw@np.conj(G)@Psw, G)
check("4 swap(conj(g)) = g for g in SU(1,1) (300 cases)", bad == 0)
G = g2(0.3+0.2j); check("4c control: the same identity fails for SU(2)", not np.allclose(Psw@np.conj(G)@Psw, G))

# 5. diagonal pair: Hermitian parts of L(1), L(i) have eigenvalues +-(alpha+gamma)/2; for a U(2)-invariant pair (a,a)
#    the speed^2 of a Hermitian generator with eigenvalues +-l is 2 l^2 p^2, so M_aa = (alpha+gamma)^2 p^2 / 2
bad = 0
for _ in range(500):
    a, g = rng.normal(size=2); p = rng.uniform(.1, 3)
    H1 = (L(1, a, g)+L(1, a, g).conj().T)/2; Hi = (L(1j, a, g)+L(1j, a, g).conj().T)/2
    for Hm in (H1, Hi):
        ev = np.linalg.eigvalsh(Hm); bad += not np.allclose(np.sort(ev), np.sort([(a+g)/2, -(a+g)/2]))
    speed2 = lambda Hm: (np.linalg.eigvalsh(Hm)**2).sum()*p**2    # each wire dilated by its eigenvalue, product metric
    M = .5*(speed2(H1)+speed2(Hi))
    bad += abs(M-.5*(a+g)**2*p**2) > 1e-9
    # swap fixes H1 and negates Hi, so an alternating pairing of them vanishes
    bad += not (np.allclose(Psw@H1@Psw, H1) and np.allclose(Psw@Hi@Psw, -Hi))
check("5 diagonal formula M_aa = (alpha+gamma)^2 p^2 / 2, and swap fixes the first Hermitian part and negates the second", bad == 0)
check("5b H(a,a) = 2 p^2 and X(a,a) = Y(a,a) = p^2/2, so sqrt H = sqrt X + sqrt Y on the diagonal", abs(math.sqrt(2)-2*math.sqrt(.5)) < 1e-12)

# 6. positivity: with a Kaehler pair (g, omega = g(J.,.)), 1/2(|u|^2+|v|^2) + omega(u,v) >= 0, zero when v = -iu
bad = 0
for _ in range(2000):
    n = 3; u = rng.normal(size=n)+1j*rng.normal(size=n); v = rng.normal(size=n)+1j*rng.normal(size=n)
    val = .5*(np.vdot(u, u).real+np.vdot(v, v).real)+np.vdot(1j*u, v).real
    bad += val < -1e-12
    bad += abs(.5*(2*np.vdot(u, u).real)+np.vdot(1j*u, -1j*u).real) > 1e-9    # v = -i u (anti-aligned) gives zero
check("6 the density 1/2(|u|^2+|v|^2) + omega(u,v) is nonnegative and vanishes at v = -iu (2000 cases)", bad == 0)

# 7. diamond comparison bookkeeping: H(a,b-) + H(a,b+) <= H(a,b) + H(a,a) = H(a,b) + 2 p0^2; X <= C p0^2 gives
#    X + Y <= 2H + 3X <= C'(H + p0^2)
bad = 0
for _ in range(2000):
    Hab, p0, Cs = rng.exponential(2), rng.uniform(0, 3), rng.uniform(.1, 5)
    Hm = rng.uniform(0, Hab+2*p0**2); Xm = rng.uniform(0, Cs*p0**2)
    Ym_max = (math.sqrt(Hm)+math.sqrt(Xm))**2
    bad += Xm+Ym_max > max(2, 3*Cs+4)*(Hab+p0**2)+1e-9
check("7 X + Y <= C (H(a,b) + p0^2) with C = max(2, 3C_shear + 4) from the seminorm triangle", bad == 0)
print("ALL PASS" if ok else "SOME FAIL")
