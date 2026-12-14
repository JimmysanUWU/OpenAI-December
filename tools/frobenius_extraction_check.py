"""Round 18 (C): exact checks of Frobenius extraction (F) and of the
nonvanishing step of degree restoration (Step 6) in the B0 line lemma
(nodes/B0-line-proof.md, sections 6 and 7).  Self-written.

Over F_p, with r Witt variables of length s, a "lower" of level k is killed
by every D_{i,k}.  (F): for j' = k-1, ..., 0 and each i replace f by
D_{i,j'}^{p-1}(f X_{i,j'}^a), a <= p-1 chosen greedily.  Claims checked:
  (1) D_{i,j'} X_{i,j'} = 1 exactly, so (n+1) D^n g = D^{n+1}(gX) - D^{n+1}(g) X;
  (2) after the step, D_{i,j'} kills f and earlier kills survive;
  (3) weights never increase; the end result is a p-th power y^p with
      wt(y) <= wt(f)/p;
  (4) for a monomial Gauss norm w with w(X_{i,j}) <= p^j t,
      w(f) <= p w(y) + r p^k t, and the greedy chain gives each step's a;
  (5) with w = "nonzero at a point" (Step 6), g(pt) != 0 forces y(pt) != 0.
Negative controls: a fixed a = 0, and D^{p-2} in place of D^{p-1}.
"""
from fractions import Fraction as Fr
import itertools, random

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1

def tangents(p, s):
    """A[(j,n)] as dict exponent-tuple(len s) -> Fraction, via ghost components."""
    def padd(a, b, sc):
        out = dict(a)
        for k, v in b.items():
            out[k] = out.get(k, 0) + sc*v
            if out[k] == 0: del out[k]
        return out
    def pmul(a, b):
        out = {}
        for ka, va in a.items():
            for kb, vb in b.items():
                k = tuple(x + y for x, y in zip(ka, kb)); out[k] = out.get(k, 0) + va*vb
        return {k: v for k, v in out.items() if v != 0}
    def mono(n, e):
        k = [0]*s; k[n] = e; return {tuple(k): Fr(1)}
    A = {}
    for j in range(s):
        for n in range(s):
            if n < j: A[(j, n)] = {}; continue
            acc = {tuple([0]*s): Fr(p**j)} if n == j else {}
            for k in range(n):
                acc = padd(acc, pmul(mono(k, p**(n - k) - 1), A[(j, k)]), -Fr(p**n))
            A[(j, n)] = {k: v/Fr(p**n) for k, v in acc.items()}
    return A

class Ring:
    def __init__(self, p, r, s):
        self.p, self.r, self.s, self.N = p, r, s, r*s
        A = tangents(p, s)
        assert all(v.denominator == 1 for P in A.values() for v in P.values())
        self.A = {}
        for (j, n), P in A.items():
            for i in range(r):
                emb = {}
                for k, v in P.items():
                    kk = [0]*self.N; kk[i*s:(i+1)*s] = k
                    c = int(v) % p
                    if c: emb[tuple(kk)] = c
                self.A[(i, j, n)] = emb
    def idx(self, i, j): return i*self.s + j
    def add(self, a, b, sc=1):
        p = self.p; out = dict(a)
        for k, v in b.items():
            out[k] = (out.get(k, 0) + sc*v) % p
            if out[k] == 0: del out[k]
        return out
    def mul(self, a, b):
        p = self.p; out = {}
        for ka, va in a.items():
            for kb, vb in b.items():
                k = tuple(x + y for x, y in zip(ka, kb)); out[k] = (out.get(k, 0) + va*vb) % p
        return {k: v for k, v in out.items() if v}
    def var(self, i, j, e=1):
        k = [0]*self.N; k[self.idx(i, j)] = e; return {tuple(k): 1}
    def partial(self, f, m):
        p = self.p; out = {}
        for k, v in f.items():
            if k[m]:
                kk = list(k); kk[m] -= 1; c = (v*k[m]) % p
                if c: out[tuple(kk)] = (out.get(tuple(kk), 0) + c) % p
        return {k: v for k, v in out.items() if v}
    def D(self, i, j, f):
        out = {}
        for n in range(self.s):
            if self.A[(i, j, n)]:
                out = self.add(out, self.mul(self.A[(i, j, n)], self.partial(f, self.idx(i, n))))
        return out
    def Dpow(self, i, j, f, e):
        for _ in range(e): f = self.D(i, j, f)
        return f
    def wt(self, f):
        return max((sum(e*self.p**(m % self.s) for m, e in enumerate(k)) for k in f), default=None)
    def gauss(self, f, rad):
        return max((sum(e*rad[m] for m, e in enumerate(k)) for k in f), default=None)
    def ev(self, f, pt):
        p = self.p
        return sum(v*eval_mono(k, pt, p) for k, v in f.items()) % p

def eval_mono(k, pt, p):
    out = 1
    for e, x in zip(k, pt): out = out*pow(x, e, p) % p
    return out

def rand_poly(R, slots, maxe, nterms, rng):
    f = {}
    for _ in range(nterms):
        k = [0]*R.N
        for i in range(R.r):
            for j in slots:
                k[R.idx(i, j)] = rng.randint(0, maxe)
        f[tuple(k)] = rng.randint(1, R.p - 1)
    return f

def rand_lower(R, k, rng):
    """A level-k lower: sum of (poly in slots < k) * (poly)^p.  For k = s, anything."""
    if k == R.s: return rand_poly(R, range(R.s), R.p, 4, rng)
    f = {}
    for _ in range(2):
        low = rand_poly(R, range(k), R.p, 2, rng) if k > 0 else {tuple([0]*R.N): 1}
        h = rand_poly(R, range(R.s), 1, 2, rng)
        hp = {tuple(e*R.p for e in key): v for key, v in h.items()}   # h^p over F_p
        f = R.add(f, R.mul(low, hp))
    return f

def extract(R, f, k, choose):
    """Run (F) at level k; choose(i, j, f) returns a.  Returns final f and a log."""
    log = []
    for j in range(k - 1, -1, -1):
        for i in range(R.r):
            a = choose(i, j, f)
            g = R.Dpow(i, j, R.mul(f, R.var(i, j, a)), R.p - 1)
            log.append((i, j, a, f, g)); f = g
    return f, log

def greedy_a(R, i, j, f, wfun, xval):
    """The chain from the identity: keep b with w(D^n(f X^b)) >= w(f) - (n-b) * loss."""
    b = 0
    cur = f
    for n in range(R.p - 1):
        up = R.Dpow(i, j, R.mul(f, R.var(i, j, b + 1)), n + 1)
        stay = R.Dpow(i, j, R.mul(f, R.var(i, j, b)), n + 1)
        wn = wfun(R.Dpow(i, j, R.mul(f, R.var(i, j, b)), n))
        wu, ws = wfun(up), wfun(stay)
        if wu is not None and wn is not None and wu >= wn: b += 1
        elif ws is not None and wn is not None and ws + xval(i, j) >= wn: pass
        elif wu is not None and wu >= (wn if wn is not None else wu): b += 1
        else: return None
    return b

def nn(x): return -10**9 if x is None else x

rng = random.Random(18)
for (p, r, s) in [(2, 1, 2), (2, 1, 3), (3, 1, 2), (3, 1, 3), (5, 1, 2), (2, 2, 2), (3, 2, 2), (5, 2, 2)]:
    R = Ring(p, r, s)
    one = all(R.D(i, j, R.var(i, j)) == {tuple([0]*R.N): 1} and
              R.D(i, j, R.D(i, j, R.var(i, j))) == {} for i in range(r) for j in range(s))
    check(f"p={p}, r={r}, s={s}: D_(i,j) X_(i,j) = 1 exactly", one)
    okkill = okw = okpow = okgauss = okpt = okgreedy = True
    ctrl0 = ctrlD = 0; trials = 0; pt_trials = 0
    for k in range(1, s + 1):
        for _ in range(5 if p < 5 else 3):
            f0 = rand_lower(R, k, rng)
            if not f0: continue
            assert all(not R.D(i, k, f0) for i in range(r)) if k < s else True
            trials += 1
            # (4) Gauss norm with w(X_ij) <= p^j t, t = 1
            rad = [rng.randint(-3*p**(m % s), p**(m % s)) for m in range(R.N)]
            w = lambda g: R.gauss(g, rad)
            def choose_w(i, j, f):
                best = max(range(p), key=lambda a: nn(w(R.Dpow(i, j, R.mul(f, R.var(i, j, a)), p - 1))))
                return best
            fF, log = extract(R, f0, k, choose_w)
            for (i, j, a, fin, g) in log:
                okkill &= bool(g) and not R.D(i, j, g)
                okkill &= all(not R.D(i2, j2, g) for i2 in range(r) for j2 in range(j, k) if (j2 > j or i2 <= i)) \
                          and (k == s or all(not R.D(i2, k, g) for i2 in range(r)))
                okw &= R.wt(g) <= R.wt(fin)
                okgauss &= w(g) >= w(fin) - (p - 1)*p**j
                ga = greedy_a(R, i, j, fin, w, lambda i_, j_: rad[R.idx(i_, j_)])
                okgreedy &= ga is not None and w(R.Dpow(i, j, R.mul(fin, R.var(i, j, ga)), p - 1)) >= w(fin) - (p - 1)*p**j
            okpow &= all(e % p == 0 for key in fF for e in key) and R.wt(fF)//p <= R.wt(f0)//p
            y = {tuple(e//p for e in key): v for key, v in fF.items()}
            okgauss &= w(f0) <= p*w(y) + r*p**k
            # (5) point semivaluation at level s (Step 6)
            if k == s:
                for _ in range(4):
                    pt = [rng.randint(0, p - 1) for _ in range(R.N)]
                    if R.ev(f0, pt) == 0: continue
                    pt_trials += 1
                    nz = lambda g: 0 if R.ev(g, pt) else None
                    def choose_pt(i, j, f):
                        return next(a for a in range(p) if R.ev(R.Dpow(i, j, R.mul(f, R.var(i, j, a)), p - 1), pt))
                    try:
                        fP, _ = extract(R, f0, k, choose_pt)
                        okpt &= R.ev(fP, pt) != 0 and all(e % p == 0 for key in fP for e in key)
                    except StopIteration:
                        okpt = False
                    f0z, _ = extract(R, f0, k, lambda i, j, f: 0)
                    ctrl0 += (R.ev(f0z, pt) == 0)
            # control: D^{p-2} leaves something not killed (when p > 2)
            if p > 2:
                g = R.Dpow(0, k - 1, R.mul(f0, R.var(0, k - 1, 1)), p - 2)
                ctrlD += bool(R.D(0, k - 1, g))
    check(f"p={p}, r={r}, s={s}: each step kills its tangent, earlier kills survive ({trials} lowers)", okkill)
    check(f"p={p}, r={r}, s={s}: weights never increase", okw)
    check(f"p={p}, r={r}, s={s}: end result is a p-th power with wt(y) <= wt(f)/p", okpow)
    check(f"p={p}, r={r}, s={s}: Gauss bounds per step and w(f) <= p w(y) + r p^k t", okgauss)
    check(f"p={p}, r={r}, s={s}: the identity's greedy chain finds a valid a at every step", okgreedy)
    check(f"p={p}, r={r}, s={s}: Step 6 keeps nonvanishing at the point ({pt_trials} points)", okpt and pt_trials > 0)
    print(f"   controls: a = 0 always loses the point {ctrl0} times; D^(p-2) fails to kill {ctrlD} times")
    if p > 2: check(f"p={p}, r={r}, s={s}: control D^(p-2) is detected", ctrlD > 0)
print("ALL PASS" if fails == 0 else f"{fails} FAILED")
