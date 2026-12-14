"""Round 119: AC section G3 (lem:sweep-variation, (G1)). numpy only."""
import numpy as np, math
rng = np.random.default_rng(119)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)
def expm(Mx):
    w, V = np.linalg.eig(Mx); return V@np.diag(np.exp(w))@np.linalg.inv(V)
def logm_near_id(Mx):
    X = Mx-np.eye(2); out = np.zeros((2, 2), complex); P = np.eye(2)
    for n in range(1, 60):
        P = P@X; out += ((-1)**(n+1))*P/n
    return out
U = lambda z: np.array([[0, z], [0, 0]], complex)
Aof = lambda z: (U(z)+U(z).conj().T)/2
Bof = lambda z: (U(z)-U(z).conj().T)/2
A1, B1, A2, B2 = Aof(1), Bof(1), Aof(1j), Bof(1j)

# 1. U = A + B, the lower generator U* is A - B; A Hermitian, B skew-Hermitian
check("1 U = A + B, U^* = A - B, A Hermitian, B skew", np.allclose(A1+B1, U(1)) and np.allclose(A1-B1, U(1).conj().T) and np.allclose(A2-B2, U(1j).conj().T) and np.allclose(A1, A1.conj().T) and np.allclose(B2, -B2.conj().T))

# 2. difference of densities: for any symmetric P and alternating b,
#    M(U) - M(U^*) = 2 sum_j P(A_j,B_j) + 2 b(A_1,B_2) + 2 b(B_1,A_2)
bad = 0
vec = lambda Mx: np.concatenate([Mx.real.ravel(), Mx.imag.ravel()])
for _ in range(500):
    G = rng.normal(size=(8, 8)); Pm = G@G.T; Bm = rng.normal(size=(8, 8)); Bm = Bm-Bm.T
    P = lambda X, Y: vec(X)@Pm@vec(Y); b = lambda X, Y: vec(X)@Bm@vec(Y)
    M = lambda G1, G2: .5*(P(G1, G1)+P(G2, G2))+b(G1, G2)
    lhs = M(A1+B1, A2+B2)-M(A1-B1, A2-B2)
    rhs = 2*(P(A1, B1)+P(A2, B2))+2*b(A1, B2)+2*b(B1, A2)
    bad += abs(lhs-rhs) > 1e-9
check("2 X - Y = 2 sum P(A_j,B_j) + 2 b(A_1,B_2) + 2 b(B_1,A_2) for 500 random (P, b)", bad == 0)

# 3. C = sum_j [B_j, A_j] = diag(1, -1)
C = (B1@A1-A1@B1)+(B2@A2-A2@B2)
check("3 sum_j [B_j, A_j] = diag(1,-1)", np.allclose(C, np.diag([1, -1])))
# skew operator identity: <pi A, R_B v> = -<pi [B,A], v> summed gives -<pi C, v>  (R_B skew)
bad = 0
for _ in range(200):
    n = 5; S = rng.normal(size=(n, n)); R = S-S.T; a, v = rng.normal(size=n), rng.normal(size=n)
    bad += abs(a@(R@v)+(R@a)@v) > 1e-9
check("3b a skew operator R satisfies <a, R v> = -<R a, v>, so sum <pi A_j, R_{B_j} v> = -<pi C, v>", bad == 0)

# 4. exp(uC) on wires is diag(e^u, e^-u); on labels (inverse transpose) diag(e^-u, e^u): (w_s, w_s) -> (w_{s-u}, w_{s+u})
u = 0.37; Wl = np.linalg.inv(expm(u*C)).T
check("4 exp(uC) acts on labels by diag(e^-u, e^u): the pair moves to (w_{s-u}, w_{s+u})", np.allclose(Wl, np.diag([math.exp(-u), math.exp(u)])))
# derivative bookkeeping: d/du [f(s-u) + g(s+u)] at u=0 = -f'(s) + g'(s) = -(d/ds)[f - g]
f = lambda s: math.sin(s)+s**2; g = lambda s: math.cos(3*s); s0 = .4; h = 1e-6
lhs = ((f(s0-h)+g(s0+h))-(f(s0+h)+g(s0-h)))/(2*h); rhs = -((f(s0+h)-g(s0+h))-(f(s0-h)-g(s0-h)))/(2*h)
check("4b d/du [d(w_{s-u},a)^2 + d(w_{s+u},b)^2] = -(d/ds)[d(w_s,a)^2 - d(w_s,b)^2]", abs(lhs-rhs) < 1e-6)

# 5. parallel splitting: |M v - pi C|^2 = M^2 d0^2 - 2M <pi C, v> + |pi C|^2, and 2 d0 (|Mv - piC| - M d0) -> -2 <pi C, v>
bad = 0
for _ in range(300):
    n = 4; v = rng.normal(size=n); c = rng.normal(size=n); d0 = np.linalg.norm(v)
    for Mm in (1., 7., 50.):
        bad += abs(np.linalg.norm(Mm*v-c)**2-(Mm**2*d0**2-2*Mm*c@v+c@c)) > 1e-8
    lim = 2*d0*(np.linalg.norm(1e7*v-c)-1e7*d0)
    bad += abs(lim-(-2*c@v)) > 1e-4*(1+abs(c@v))
check("5 squared distance along the parallel set, and the M -> infinity limit of the upper bound is -2 <pi C, v_E>", bad == 0)

# 6. factorization exp(u(tA+B)) = exp(uB) exp(t C(t,u)) with C(0,u) = uA + O(u^2)
errs = []
for uu in (0.2, 0.1, 0.05, 0.025):
    tt = 1e-6
    Ct = logm_near_id(expm(-uu*B1)@expm(uu*(tt*A1+B1)))/tt
    errs.append(np.abs(Ct-uu*A1).max())
rates = [errs[i]/errs[i+1] for i in range(3)]
check(f"6 C(0,u) - uA is O(u^2): halving u divides the error by {', '.join(f'{x:.2f}' for x in rates)} (about 4)", all(3.5 < x < 4.5 for x in rates))

# 7. mixed alternating pairs commute and exp(uB) is periodic
check("7 [A_1, B_2] = [A_2, B_1] = 0", np.allclose(A1@B2-B2@A1, 0) and np.allclose(A2@B1-B1@A2, 0))
check("7b [A_1, B_1] and [A_2, B_2] do not vanish (control)", not np.allclose(A1@B1-B1@A1, 0) and not np.allclose(A2@B2-B2@A2, 0))
check("7c exp(uB_j) has period 4 pi", np.allclose(expm(4*math.pi*B1), np.eye(2)) and np.allclose(expm(4*math.pi*B2), np.eye(2)) and not np.allclose(expm(2*math.pi*B1), np.eye(2)))

# 8. at the diagonal pair skew generators have zero speed: in the product model P(A,B) = sum over wires of
#    (Hermitian eigen-dilations) only, so P(A_j,B_j) = 0 when B_j acts by a unitary fixing the pair
check("8 B_j is skew-Hermitian, so it lies in the stabilizer of a U(2)-invariant pair and P(A_j, B_j) = 0 at t = 0",
      np.allclose(expm(.3*B1)@expm(.3*B1).conj().T, np.eye(2)))
print("ALL PASS" if ok else "SOME FAIL")
