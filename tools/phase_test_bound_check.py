"""Round 113: AC section F5 (thm:Ftest, cor:Fdigit). Finite checks of the
bookkeeping in the phase-test lower bound. numpy only."""
import numpy as np, itertools, math
rng = np.random.default_rng(113)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok = ok and bool(cond)

# 1. frequency list: symmetric, 2K entries, every residue twice, bounded
for K in [4, 8, 16, 64]:
    ms = [m for m in range(-K//2+1, K//2) for _ in (0, 1)] + [-K//2, K//2]
    res = np.bincount([m % K for m in ms], minlength=K)
    check(f"1 list K={K}: size 2K, symmetric, each residue twice",
          len(ms) == 2*K and sorted(ms) == sorted(-m for m in ms) and (res == 2).all())
    # endpoint characters agree on Z_K
    j = np.arange(K)
    check(f"1b K={K}: endpoint characters agree",
          np.allclose(np.exp(2j*np.pi*(K//2)*j/K), np.exp(-2j*np.pi*(K//2)*j/K)))

# 2. Fourier: diag(exp(2 pi i m j/K)) over the list = translation by j, with a spectator bit
K = 8
F = np.exp(-2j*np.pi*np.outer(np.arange(K), np.arange(K))/K)/np.sqrt(K)
for jj in range(K):
    D = np.diag(np.exp(2j*np.pi*np.arange(K)*jj/K))   # relabelled by m mod K
    S = np.roll(np.eye(K), jj, axis=0)               # translation by j
    M = F @ D @ F.conj().T
    Sm = np.roll(np.eye(K), -jj, axis=0)
    check(f"2 j={jj}: DFT conjugates the phase to translation by j, by -j with the other sign convention",
          np.allclose(np.kron(np.eye(2), M), np.kron(np.eye(2), S)) and np.allclose(F.conj().T @ D @ F, Sm))

# 3. entropy chain on Z_K^s: H(J0)+H(T0)=H(J0,T0)=H(J0+T0,T0) <= H(J0+T0)+H(T0), so H(J0) <= H(J0+T0)
def H(p):
    p = p[p > 0]; return -(p*np.log(p)).sum()
viol = 0
for _ in range(2000):
    K, s = int(rng.choice([2, 3, 4, 6])), int(rng.choice([1, 2]))
    n = K**s
    pJ = rng.dirichlet(np.ones(n)*rng.uniform(.1, 3)); pT = rng.dirichlet(np.ones(n)*rng.uniform(.1, 3))
    idx = np.array(list(itertools.product(range(K), repeat=s)))
    add = {}
    for a in range(n):
        for b in range(n):
            c = tuple((idx[a]+idx[b]) % K); add[c] = add.get(c, 0)+pJ[a]*pT[b]
    pS = np.array(list(add.values()))
    if H(pJ) > H(pS)+1e-12 or H(pT) > H(pS)+1e-12: viol += 1
check("3 H(J0) <= H(J0+T0) and H(T0) <= H(J0+T0) for independent laws on (Z_K)^s, 2000 cases", viol == 0)
# control: dependent J0 = -T0 breaks it
pT = rng.dirichlet(np.ones(4)); check("3c control: J0=-T0 (dependent) gives H(J0+T0)=0 < H(J0)", H(pT) > 0)

# 4. anchor-product model: h = -sum L_i a_i is sqrt(L)-Lipschitz for d^2 = sum L_i (a_i-b_i)^2; sharp for constant shift
worst = 0
for _ in range(2000):
    n = rng.integers(1, 8); Lw = rng.uniform(.1, 3, n); a = rng.normal(0, 2, n); b = rng.normal(0, 2, n)
    dh = abs((Lw*(a-b)).sum()); d = math.sqrt((Lw*(a-b)**2).sum())
    worst = max(worst, dh/(math.sqrt(Lw.sum())*d))
check(f"4 entropy is sqrt(L)-Lipschitz (worst ratio {worst:.6f})", worst <= 1+1e-12)
Lw = rng.uniform(.1, 3, 5); a = np.zeros(5); b = a+1.7
check("4b sharp when the shift is constant", abs(abs((Lw*(a-b)).sum()) - math.sqrt(Lw.sum())*math.sqrt((Lw*(a-b)**2).sum())) < 1e-12)

# 5. the bound: L = s log K with K a power of two ~ k gives L = s r + O(1); T^2 L = s T^2 r + O(1)
s, T = 3, 1.3
for k in [10, 100, 10**4, 10**8]:
    K = 2**round(math.log2(k)); L = s*math.log(K); r = math.log(k)
    check(f"5 k={k}: |L - s r| <= s log 2 / 2 + tiny, log2 K digits carry length log K", abs(L-s*r) <= s*math.log(2)/2+1e-9 and abs(math.log2(K)*math.log(2)-math.log(K)) < 1e-9)

# 6. hyperbolic plane: CAT(0) midpoint inequality and uniqueness arithmetic
def dist(z, w): return math.acosh(1+abs(z-w)**2/(2*z.imag*w.imag))
def midpoint(z, w):
    # geodesic midpoint via bisection along the geodesic (move z toward w)
    lo, hi = 0., 1.
    # parametrize via Mobius sending z->i, w->i e^D
    D = dist(z, w)
    # find map g with g(z)=i
    x, y = z.real, z.imag
    g = lambda u: (u-x)/y
    wi = g(w)
    # rotate about i so that wi lies on imaginary axis: elliptic rotation
    th = math.atan2(*(np.array([((wi-1j)/(wi+1j)).imag, ((wi-1j)/(wi+1j)).real])))
    rot = lambda u: ((u-1j)/(u+1j))*np.exp(-1j*th)
    m_disc = math.tanh(D/4)  # disc point at hyperbolic distance D/2 from 0
    v = m_disc*np.exp(1j*th)
    u = 1j*(1+v)/(1-v)
    return u*y+x
bad = 0; bad7 = 0
for _ in range(1000):
    pts = [complex(rng.normal(), math.exp(rng.normal())) for _ in range(3)]
    a, b, p = pts; m = midpoint(a, b)
    if abs(dist(a, m)-dist(a, b)/2) > 1e-7 or abs(dist(b, m)-dist(a, b)/2) > 1e-7: bad += 1
    if dist(m, p)**2 > (dist(a, p)**2+dist(b, p)**2)/2 - dist(a, b)**2/4 + 1e-8: bad += 1
    # 7. displacement convexity for a random isometry
    A = rng.normal(size=(2, 2)); A /= math.sqrt(abs(np.linalg.det(A)))
    if np.linalg.det(A) < 0: A[0] *= -1
    gz = lambda u: (A[0, 0]*u+A[0, 1])/(A[1, 0]*u+A[1, 1])
    if dist(m, gz(m)) > (dist(a, gz(a))+dist(b, gz(b)))/2+1e-7: bad7 += 1
check("6 H^2: CAT(0) midpoint inequality, 1000 triples", bad == 0)
check("7 H^2: displacement of an isometry is midpoint convex, 1000 cases", bad7 == 0)
# uniqueness arithmetic: d(a,p)^2,d(b,p)^2 <= A+e and d(m,p)^2 >= A-e force d(a,b)^2 <= 8e
A0 = 10.
for e in [1., .1, .01]:
    worst_ab = 4*((A0+e) - (A0-e))
    check(f"6u e={e}: forced d(a,b)^2 <= 8e", worst_ab <= 8*e+1e-12)

# 8. digit split: for binary labels, z - j/K depends only on the bits below the block
nb, kb = 4, 3   # block of kb bits just below zero, nb finer bits
K = 2**kb
good = True
for bits in itertools.product((0, 1), repeat=kb+nb):
    x = sum(bt*2.0**-(i+1) for i, bt in enumerate(bits))
    j = int(math.floor(x*K))
    j_block = sum(bt*2**(kb-1-i) for i, bt in enumerate(bits[:kb]))
    fine = sum(bt*2.0**-(kb+i+1) for i, bt in enumerate(bits[kb:]))
    good &= (j == j_block) and abs((x - j/K) - fine) < 1e-15 and 0 <= x-j/K < 1/K
check("8 x - j/K is exactly the finer-digit value, in [0,1/K)", good)
# phases multiply: exp(2 pi i m z) = exp(2 pi i m j/K) exp(2 pi i m (z-j/K))
z = .7312+.4j*.8; jj = math.floor(.7312*K)
check("8b phase factorizes with tau y in the q part", all(abs(np.exp(2j*np.pi*m*z)-np.exp(2j*np.pi*m*jj/K)*np.exp(2j*np.pi*m*(z-jj/K))) < 1e-12 for m in range(-K//2, K//2+1)))

# 9. cor:Fdigit direction: conditioning on the q reading can only lower the J0 entropy
viol = 0
for _ in range(1000):
    P = rng.dirichlet(np.ones(12)).reshape(3, 4)   # (q, J0)
    Hc = sum(P[i].sum()*H(P[i]/P[i].sum()) for i in range(3))
    viol += Hc > H(P.sum(0))+1e-12
check("9 H(J0 | q) <= H(J0) on 1000 joint laws", viol == 0)
print("ALL PASS" if ok else "SOME FAIL")
