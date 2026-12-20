"""Round 197: Sha §15.2 (proof of the interpolation theorem), the change-of-basis bound for
normalized log row norms: with row norms clipped below at one (Def 15.3), changing basis on each lane
by C (D x D, the embedding matrix) changes the log of the largest clipped row norm of a rectangular
operator by at most log+ ||C||_inf + log+ ||C^-1||_inf, independently of the number of lanes, because
tensoring with identity matrices leaves ||.||_inf (max row l1 norm) unchanged and ||.||_inf is
submultiplicative. Also: signed outputs are recovered from cyclic residues once the modulus exceeds
twice their size.
Checks:
 1. ||C (x) I_N||_inf = ||C||_inf for N = 1..6.
 2. For T of size (D N1) x (D N2) and T' = (C^-1 (x) I) T (C (x) I):
    | log max(1, rownorm(T')) - log max(1, rownorm(T)) | <= log+||C|| + log+||C^-1|| (both directions).
    Control: the same bound fails for the smallest row norm, so it is a statement about the largest one.
 3. Residues modulo m > 2B determine integers in [-B, B]; modulo m = 2B they do not (control).
"""
import math, random
import numpy as np
random.seed(197); np.random.seed(197)
fails = 0
def check(name, ok, info=""):
    global fails
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else ""))
    if not ok: fails += 1
inf = lambda M: np.abs(M).sum(axis=1).max()
lp = lambda x: max(0.0, math.log(x))
ok1 = ok2 = True; ctrl = 0; NN = 0
for _ in range(400):
    D = random.randint(2, 4)
    while True:
        C = np.random.randint(-3, 4, (D, D)).astype(float)
        if abs(np.linalg.det(C)) > 0.5: break
    Ci = np.linalg.inv(C)
    for N in range(1, 7):
        ok1 &= abs(inf(np.kron(C, np.eye(N))) - inf(C)) < 1e-9
    N1, N2 = random.randint(1, 4), random.randint(1, 4)
    T = np.random.randn(D*N1, D*N2)*random.choice([1e-3, 1, 30])
    Tp = np.kron(Ci, np.eye(N1)) @ T @ np.kron(C, np.eye(N2))
    bound = lp(inf(C)) + lp(inf(Ci))
    clipped = lambda M: math.log(max(1.0, inf(M)))
    ok2 &= abs(clipped(Tp) - clipped(T)) <= bound + 1e-9
    # control: per-row (unclipped, smallest row) comparison can exceed the bound
    rmin = lambda M: math.log(np.abs(M).sum(axis=1).min() + 1e-300)
    ctrl += abs(rmin(Tp) - rmin(T)) > bound + 1e-9
    NN += 1
check("||C (x) I||_inf = ||C||_inf (lanes do not matter)", ok1)
check("clipped log row norm moves by at most log+||C|| + log+||C^-1|| (400 cases)", ok2)
check("control: unclipped smallest-row norms can move by more", ctrl > 0, f"{ctrl}/{NN}")
ok3 = True; ctrl3 = 0
for _ in range(200):
    B = random.randint(1, 500); m = 2*B + 1 + random.randint(0, 50)
    vals = list(range(-B, B + 1)); res = [v % m for v in vals]
    ok3 &= len(set(res)) == len(vals)
    m2 = 2*B; ctrl3 += len(set(v % m2 for v in vals)) < len(vals)
check("residues mod m > 2B determine signed values in [-B, B]", ok3)
check("control: m = 2B does not", ctrl3 == 200)
print("ALL PASS" if fails == 0 else f"{fails} FAIL")
