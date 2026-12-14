"""Round 133: AC section H1 (setup of thm:transport): label action, the puncture example,
inertia, level-N kernel size. C, 2026-12-14."""
import numpy as np, math, itertools
rng = np.random.default_rng(133)
ok_all = True
def check(name, cond, info=""):
    global ok_all
    ok_all &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name + ("  " + info if info else ""))

N = 2 ** 5
def rand_gl(n):
    while True:
        A = rng.integers(0, N, size=(n, n))
        if round(np.linalg.det(A)) % 2: return A % N
def inv_mod(A):
    n = len(A); M = np.concatenate([A % N, np.eye(n, dtype=int)], axis=1).astype(object)
    for c in range(n):
        r = next(i for i in range(c, n) if M[i, c] % 2)
        M[[c, r]] = M[[r, c]]
        M[c] = (M[c] * pow(int(M[c, c]), -1, N)) % N
        for i in range(n):
            if i != c: M[i] = (M[i] - M[i, c] * M[c]) % N
    return np.array(M[:, n:], dtype=np.int64)

# 1. transport of readings (gE)(l) = E(g^t l) is a left action; labels pair invariantly under g^{-t}
n = 4; g = rand_gl(n); h = rand_gl(n)
E = {}
labels = [np.array(l) for l in itertools.product(range(4), repeat=n)]
key = lambda l: tuple(int(x) % N for x in l)
Efun = lambda l: (int(l @ np.array([3, 5, 7, 11])) % N)
act = lambda gg, F: (lambda l: F((gg.T @ l) % N))
ok1 = all(act(g, act(h, Efun))(l) == act((g @ h) % N, Efun)(l) for l in labels[:200])
check("1a (gE)(l) = E(g^t l) is a left action: g(hE) = (gh)E", ok1)
J = np.diag([1, 1, -1, -1])                                   # minus sign on imaginary coordinates
x = rng.integers(0, N, n); l = rng.integers(0, N, n)
gi = inv_mod(g)
pair = lambda lp, xx: int(lp @ xx) % N                       # dual coordinates l' = J l absorb the sign
lp = (J @ l) % N
ok1b = pair((gi.T @ lp) % N, (g @ x) % N) == pair(lp, x)
ok1c = (int(l @ J @ x) % N) == pair(lp, x)
check("1b in dual coordinates (sign absorbed) labels move by g^{-t} and the pairing is invariant", ok1b and ok1c)
check("1c control: without the inverse transpose the pairing moves", pair((g @ lp) % N, (g @ x) % N) != pair(lp, x) or pair((g.T @ lp) % N, (g @ x) % N) != pair(lp, x))

# 2. the puncture example g(y,s,u) = (y, s, u + pi(y) + s v*), commuting with inertia
dV, dQ = 4, 2
T = rand_gl(dV)                                                # inertia on V (unipotent-ish not needed)
P = np.zeros((dQ, dV), dtype=int); P[0, 0] = 1; P[1, 1] = 1     # coordinate projection
# trivial inertia on the quotient means pi(T y) = pi(y): force T to be identity on the first two coordinates mod N
T[:2, :] = 0; T[0, 0] = 1; T[1, 1] = 1
vs = rng.integers(0, N, dQ)
def G(y, s, u): return y % N, s % N, (u + P @ y + s * vs) % N
def I(y, s, u): return (T @ y) % N, s, u
ok2 = True
for _ in range(200):
    y = rng.integers(0, N, dV); s = int(rng.integers(0, N)); u = rng.integers(0, N, dQ)
    a = G(*I(y, s, u)); b = I(*G(y, s, u))
    ok2 &= all(np.array_equal(np.asarray(p), np.asarray(q)) for p, q in zip(a, b))
check("2a the shear test commutes with inertia when the quotient has trivial inertia", ok2)
T2 = rand_gl(dV)
bad = False
for _ in range(50):
    y = rng.integers(0, N, dV); s = 0; u = np.zeros(dQ, int)
    a = G((T2 @ y) % N, s, u)[2]; b = G(y, s, u)[2]
    bad |= not np.array_equal(a, b)
check("2b control: if inertia moves the quotient the test does not commute", bad)
# transpose: g^t (l_y, l_s, l_u) = (l_y + pi^t l_u, l_s + v*.l_u, l_u)
M = np.zeros((dV + 1 + dQ, dV + 1 + dQ), dtype=int)
M[:dV, :dV] = np.eye(dV); M[dV, dV] = 1; M[dV + 1:, dV + 1:] = np.eye(dQ)
M[dV + 1:, :dV] = P; M[dV + 1:, dV] = vs
lab = rng.integers(0, N, dV + 1 + dQ)
gt = (M.T @ lab) % N
expect = np.concatenate([(lab[:dV] + P.T @ lab[dV + 1:]) % N, [(lab[dV] + vs @ lab[dV + 1:]) % N], lab[dV + 1:]])
check("2c g^t inserts the coordinates of l_u among zeros and the extra column adds v*.l_u", np.array_equal(gt, expect))

# 3. level-N frame torsor kernel: |ker(GL_n(Z/2^m) -> GL_n(Z/2))| = 2^{n^2(m-1)}, so log2|G| = O(r) = O(log k)
def kernel_order(nn, m):
    return 2 ** (nn * nn * (m - 1))
ok3 = True
for nn, m in ((1, 3), (2, 2), (2, 3)):
    NN = 2 ** m
    cnt = 0
    for entries in itertools.product(range(NN), repeat=nn * nn):
        A = np.array(entries).reshape(nn, nn)
        if np.array_equal(A % 2, np.eye(nn, dtype=int)) and round(np.linalg.det(A)) % 2: cnt += 1
    ok3 &= cnt == kernel_order(nn, m)
check("3a kernel of reduction mod 2 has order 2^{n^2(m-1)} (brute force n<=2, m<=3)", ok3)
ok3b = True
for k in (10 ** 3, 10 ** 6, 10 ** 12):
    r = math.log(k); positions = math.ceil(5 * r); rank = 6
    ok3b &= rank * rank * (positions - 1) <= 36 * 5 * (1 + math.log(k))
check("3b with O(r) digit positions and fixed rank, log2|G| = O(1 + log k), as section H7 uses", ok3b)

# 4. S window and the puncture radius: e^{-S} <= e^{-k^{7/10}} makes |u(t)| >= |t|/2 for |u_j| <= C0^j
ok4 = True
for k in (200, 2000, 20000):
    S = k ** 0.7; t = math.exp(-S)
    for C0 in (2.0, 10.0, 50.0):
        tail = sum((C0 ** j) * t ** j for j in range(2, 40))
        ok4 &= t - tail >= t / 2
check("4 on |t| = e^{-S}, S >= k^{7/10}: |u(t)| >= |t|/2 for C0 up to 50 once k >= 200", ok4)

print("ALL PASS" if ok_all else "SOME FAIL")
