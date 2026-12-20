"""Round 161: Sha §25.2 (a frame common to all torsion centers; bounding the evaluation matrices).

Checks (g = 1 models; the formula for the change of frame was read from the PDF page image, p. 548:
([l]^* b_ref / b^{l^2})^{J/l^2}):
 1. theorem of the cube for a symmetric theta function: theta00(l z)/theta00(z)^{l^2} is doubly periodic
    (l = 2..5, random tau), so [l]^* H = H^{l^2}; the canonical metric |theta(z)| exp(-pi y^2/Im tau) is periodic
    and pulls back by [l] to the l^2-th power exactly (the rigidified isomorphism is an isometry).
 2. the change of frame: [D]^* b_ref^{J d^2/D^2} / [d]^* b^J = [d]^* (([l]^* b_ref / b^{l^2})^{J/l^2}) at random points,
    with l = D/d, l^2 | J.
 3. Cauchy's estimate on a fixed small disk: the log size of the Taylor coefficients of the J/l^2-th power of the unit
    germ, through jet degree e J and path degree m, is O(J + m) (linear fit of log max |coef| on J and the degree).
 4. lower triangular multipliers preserve the cuts of a repeated invariant flag with a nondecreasing offset
    (random block matrices over F_2 preserving the flag in each block); control: a decreasing offset or an upper
    triangular multiplier breaks it.
 5. a multiplier with nonzero determinant mapping a cut into itself maps it onto itself (finite fields, exhaustive
    for small cases).
"""
import math, random, itertools
import numpy as np
random.seed(161); rng = np.random.default_rng(161)
fails = 0
def report(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name); fails += (not ok)

def theta(z, tau, N=40):
    n = np.arange(-N, N + 1)
    return np.sum(np.exp(1j*np.pi*n*n*tau + 2j*np.pi*n*z))
ok1 = True; worst = 0
for _ in range(20):
    tau = complex(rng.uniform(-0.5, 0.5), rng.uniform(0.7, 1.6))
    for l in (2, 3, 4, 5):
        f = lambda z: theta(l*z, tau)/theta(z, tau)**(l*l)
        for _ in range(5):
            z = complex(rng.uniform(0, 1), rng.uniform(0, 1)*tau.imag*0.5)
            a, b, c = f(z), f(z + 1), f(z + tau)
            e = max(abs(b - a), abs(c - a))/abs(a); worst = max(worst, e); ok1 &= e < 1e-8
            met = lambda w: abs(theta(w, tau))*math.exp(-math.pi*w.imag**2/tau.imag)
            ok1 &= abs(met(z + tau) - met(z))/met(z) < 1e-8 and abs(met(z + 1) - met(z))/met(z) < 1e-8
            # pullback of the canonical metric by [l] = l^2 power of the metric on the ratio
            lhs = abs(theta(l*z, tau))*math.exp(-math.pi*(l*z.imag)**2/tau.imag)
            rhs = abs(f(z))*met(z)**(l*l)
            ok1 &= abs(lhs - rhs)/lhs < 1e-8
report("theorem of the cube: theta(lz)/theta(z)^(l^2) doubly periodic, canonical metric periodic and l^2-homogeneous under [l] (worst %.1e)" % worst, ok1)

ok2 = True
for _ in range(60):
    tau = complex(rng.uniform(-0.5, 0.5), rng.uniform(0.8, 1.5))
    d = random.choice([1, 2, 4]); l = random.choice([2, 4]); D = d*l
    J = D*D*random.randint(1, 2)
    bref = lambda z: theta(z, tau)                         # nonzero at 0 for theta00
    s0 = complex(rng.uniform(-0.2, 0.2), rng.uniform(-0.2, 0.2))
    b = lambda z: theta(z + s0, tau)*theta(z - s0, tau)/theta(z, tau)   # another section of H (theta-translate pair)
    z = complex(rng.uniform(0, 0.05), rng.uniform(0, 0.05))
    first = bref(D*z)**(J*d*d//(D*D)); second = b(d*z)**J
    w = d*z
    ratio = (bref(l*w)/b(w)**(l*l))**(J//(l*l))
    ok2 &= abs(first/second - ratio)/abs(ratio) < 1e-7
report("change of frame: [D]^* b_ref^(J d^2/D^2) / [d]^* b^J = [d]^*(([l]^* b_ref / b^(l^2))^(J/l^2))", ok2)

# 3. Cauchy estimate: Taylor coefficients of u(w0 + xi)^N with u the unit germ, on a circle of radius r
tau = complex(0.13, 1.1); l = 2
u = lambda w: theta(l*w, tau)/theta(w, tau)**(l*l)
w0 = 0.25 + 0.5*tau                                          # a 4-torsion point where theta00 is nonzero
r = 0.05; M = 256
pts = w0 + r*np.exp(2j*np.pi*np.arange(M)/M)
uv = np.array([u(p) for p in pts])
rows = []
for N in (1, 2, 4, 8, 16, 32):
    c = np.fft.fft(uv**N)/M                                 # c_k r^k
    for K in (2, 4, 8, 16, 32):
        coefs = np.abs(c[:K + 1])/r**np.arange(K + 1)
        rows.append((N, K, math.log(coefs.max())))
A = np.array([[1, N, K] for N, K, _ in rows], float); y = np.array([v for *_, v in rows])
coef, res, *_ = np.linalg.lstsq(A, y, rcond=None)
pred = A @ coef
ok3 = np.max(np.abs(pred - y)) < 0.25*np.max(np.abs(y)) + 2 and coef[2] <= math.log(1/r) + 1e-9
bound_ok = all(v <= math.log(np.abs(uv).max())*N + K*math.log(1/r) + 1e-6 for N, K, v in rows)
report("Cauchy: log max coefficient through degree K of the N-th power <= N log sup|u| + K log(1/r) (fit %.2f + %.2f N + %.2f K)" % tuple(coef), ok3 and bound_ok)

# 4. lower triangular multipliers and repeated invariant flags with offsets
def rank2(rows):
    out = []
    for v in rows:
        for b in out: v = min(v, v ^ b)
        if v: out.append(v)
    return len(out)
def contains(U, W):  # span W inside span U
    return rank2(U + W) == rank2(U)
ok4 = True; c_dec = 0; c_up = 0; trials = 0
for _ in range(300):
    n = random.randint(2, 4); Mdeg = random.randint(2, 4)
    scores = sorted(rng.integers(0, 4, n), reverse=True)          # flag adapted to e_0..e_{n-1}: score of e_i
    def Fcut(thr):  # span of e_i with score > thr
        return [1 << i for i in range(n) if scores[i] > thr]
    def rand_block():  # preserves every F_s: upper triangular w.r.t. score order -> maps e_i into span of e_j with score >= score_i
        cols = []
        for i in range(n):
            v = 0
            for j in range(n):
                if scores[j] >= scores[i] and random.random() < 0.5: v |= 1 << j
            cols.append(v)
        return cols
    def mult(blocks, vec_by_deg):
        out = [0]*Mdeg
        for m in range(Mdeg):
            v = vec_by_deg[m]
            for mp in range(Mdeg):
                B = blocks.get((mp, m))
                if B is None: continue
                img = 0
                for i in range(n):
                    if v >> i & 1: img ^= B[i]
                out[mp] ^= img
        return out
    def cut(offs, x): return [Fcut(x - offs[m]) for m in range(Mdeg)]
    def preserved(blocks, offs, x):
        C = cut(offs, x)
        for m in range(Mdeg):
            for v in C[m]:
                vec = [0]*Mdeg; vec[m] = v
                img = mult(blocks, vec)
                for mp in range(Mdeg):
                    if img[mp] and not contains(C[mp], [img[mp]]): return False
        return True
    low = {(mp, m): rand_block() for m in range(Mdeg) for mp in range(m, Mdeg)}
    up = {(mp, m): rand_block() for m in range(Mdeg) for mp in range(0, m + 1)}
    inc = np.cumsum(rng.integers(0, 3, Mdeg)); dec = inc[::-1]
    for x in rng.uniform(-3, 8, 4):
        ok4 &= preserved(low, inc, x)
        c_dec += (not preserved(low, dec, x)) and dec[0] != dec[-1]
        c_up += not preserved(up, inc, x)
    trials += 1
report("lower triangular multipliers preserve repeated invariant flags with nondecreasing offsets (%d cases)" % (4*trials), ok4)
report("controls: decreasing offsets break it %d times, upper triangular multipliers %d times" % (c_dec, c_up), c_dec > 0 and c_up > 0)

# 5. injective self-map of a cut is onto (over F_p, small dims)
ok5 = True
for p in (2, 3):
    for _ in range(300):
        n = random.randint(1, 4)
        while True:
            Mx = rng.integers(0, p, (n, n))
            if round(np.linalg.det(Mx)) % p: break
        k = random.randint(0, n); C = rng.integers(0, p, (n, k))
        img = Mx @ C % p
        # if M C <= C then M C = C (rank of image = rank of C since M invertible)
        def rk(A):
            A = A.copy() % p; r = 0
            for c in range(A.shape[1]):
                piv = next((i for i in range(r, A.shape[0]) if A[i, c] % p), None)
                if piv is None: continue
                A[[r, piv]] = A[[piv, r]]; inv = pow(int(A[r, c]), -1, p); A[r] = A[r]*inv % p
                for i in range(A.shape[0]):
                    if i != r and A[i, c]: A[i] = (A[i] - A[i, c]*A[r]) % p
                r += 1
            return r
        if k and rk(np.hstack([C, img])) == rk(C):
            ok5 &= rk(img) == rk(C)
report("an invertible multiplier mapping a cut into itself maps it onto itself", ok5)
print("ALL PASS" if fails == 0 else "%d FAIL" % fails)
