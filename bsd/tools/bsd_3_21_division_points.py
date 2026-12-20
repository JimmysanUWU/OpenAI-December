"""Round 204: BSD Lemma 3.21 (evaluation on division points), the group theory of its proof, in the
torus model E = R^2/Z^2 with m a power of two (m >= 4), psi = quotient by <(1/2, 0)>, phi = psi o [m/2].
Checks:
 1. ker phi = {t : (m/2) t in <(1/2,0)>} has order d = m^2/2, lies in E[m], contains E[2], has index 2 in
    E[m] (the two halves of each fiber), and its elements sum to zero.
 2. The m^2 points s with m s = b (b fixed) map under psi in pairs to d distinct points (psi has kernel of
    order 2), matching the d solutions of phi-hat(alpha) = b.
 3. Fourier inversion on ker phi: its d characters (restrictions of t -> exp(2 pi i <c, t>)) form a d x d
    matrix whose inverse is (1/d) times the conjugate transpose, the factor 1/d of the proof.
 Control: for m/2 odd (m = 6) ker phi does not contain E[2] and the elements need not sum to zero.
"""
import itertools
from fractions import Fraction as Fr
import numpy as np
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
def ker_phi(m):
    pts = []
    N = 2*m        # search on the 1/(2m) grid, which contains E[m]
    for a in range(N):
        for b in range(N):
            t = (Fr(a, N), Fr(b, N))
            u = ((t[0]*(m//2)) % 1, (t[1]*(m//2)) % 1) if m % 2 == 0 else None
            if u in [(Fr(0), Fr(0)), (Fr(1, 2), Fr(0))]: pts.append(t)
    return pts
ok1 = True
for m in (4, 8, 16):
    K = ker_phi(m); d = m*m//2
    Em = {(Fr(a, m), Fr(b, m)) for a in range(m) for b in range(m)}
    E2 = {(Fr(a, 2), Fr(b, 2)) for a in range(2) for b in range(2)}
    S = (sum(t[0] for t in K) % 1, sum(t[1] for t in K) % 1)
    ok1 &= len(K) == d and set(K) <= Em and E2 <= set(K) and len(Em)//len(K) == 2 and S == (0, 0)
check("ker phi: order m^2/2, in E[m], contains E[2], index 2, sums to zero (m = 4, 8, 16)", ok1)
K6 = ker_phi(6); E2 = {(Fr(a, 2), Fr(b, 2)) for a in range(2) for b in range(2)}
check("control: m = 6 (m/2 odd) does not contain E[2]", not E2 <= set(K6))
ok2 = True
for m in (4, 8):
    b = (Fr(1, 7), Fr(2, 7))
    sols = [((b[0] + Fr(a, 1))/m % 1, (b[1] + Fr(c, 1))/m % 1) for a in range(m) for c in range(m)]
    images = {}
    for s in sols:
        key = (s[0] % Fr(1, 2), s[1])          # psi: quotient by (1/2, 0)
        images.setdefault(key, []).append(s)
    ok2 &= len(sols) == m*m and len(images) == m*m//2 and all(len(v) == 2 for v in images.values())
check("the m^2 solutions of m s = b map in pairs to d = m^2/2 points", ok2)
ok3 = True
for m in (4, 8):
    K = ker_phi(m); d = len(K)
    # distinct restrictions to K of the characters t -> exp(2 pi i (a t_1 + b t_2)), a, b integers
    chars = []
    seen = set()
    for a in range(2*m):
        for b in range(2*m):
            row = tuple(np.round([np.exp(2j*np.pi*float(a*t[0] + b*t[1])) for t in K], 9))
            if row not in seen: seen.add(row); chars.append(row)
    Mx = np.array(chars)
    ok3 &= Mx.shape == (d, d) and np.allclose(np.linalg.inv(Mx), Mx.conj().T/d)
check("character table of ker phi is d x d with inverse (1/d) conj transpose (Fourier inversion)", ok3)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
