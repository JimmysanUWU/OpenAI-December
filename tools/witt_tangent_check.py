"""Round 17 (C): exact checks of the Witt-vector tangent facts that the B0
line lemma (nodes/B0-line-proof.md, section 1) rests on.  Self-written.

For one Witt variable X = (X_0, ..., X_{s-1}) over F_p, the invariant
derivative D_j is the coefficient of eps in f(X (+) eps e_j), i.e.
D_j = sum_n A_{j,n}(X) d/dX_n with A_{j,n} = d/d eps S_n(X, eps e_j)|_0,
S_n the Witt addition polynomials.  Ghost components give
  sum_{k<=n} p^n X_k^{p^{n-k}-1} A_{j,k} = p^j [n = j].
Checked: A integral; D_j^p = D_{j+1}; D_j X_n = 0 for n < j; constant term
of D_j X_n is delta_{jn}; the D_j commute; the Frobenius-root fact (all
D_j f = 0 at slot 0 forces f to be a p-th power) on random polynomials.
"""
from fractions import Fraction as Fr
import itertools, random

fails = 0
def check(name, ok):
    global fails
    print(("PASS " if ok else "FAIL ") + name)
    if not ok: fails += 1

def padd(a, b, sc=1):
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
def mono(s, n, e):
    k = [0]*s; k[n] = e; return {tuple(k): Fr(1)}

def tangents(p, s):
    A = {}
    for j in range(s):
        for n in range(s):
            if n < j:
                A[(j, n)] = {}; continue
            acc = {tuple([0]*s): Fr(p**j)} if n == j else {}
            for k in range(n):
                term = pmul(mono(s, k, p**(n - k) - 1), A[(j, k)])
                acc = padd(acc, term, -Fr(p**n))
            A[(j, n)] = {k: v/Fr(p**n) for k, v in acc.items()}
    return A
def integral(A):
    return all(v.denominator == 1 for P in A.values() for v in P.values())
def modp(P, p):
    out = {}
    for k, v in P.items():
        r = int(v) % p
        if r: out[k] = r
    return out
def pmul_p(a, b, p):
    out = {}
    for ka, va in a.items():
        for kb, vb in b.items():
            k = tuple(x + y for x, y in zip(ka, kb)); out[k] = (out.get(k, 0) + va*vb) % p
    return {k: v for k, v in out.items() if v}
def padd_p(a, b, p):
    out = dict(a)
    for k, v in b.items():
        out[k] = (out.get(k, 0) + v) % p
        if out[k] == 0: del out[k]
    return out
def partial(f, n, p):
    out = {}
    for k, v in f.items():
        if k[n]:
            kk = list(k); kk[n] -= 1; c = (v*k[n]) % p
            if c: out[tuple(kk)] = (out.get(tuple(kk), 0) + c) % p
    return {k: v for k, v in out.items() if v}
def D(j, f, Ap, p, s):
    out = {}
    for n in range(s):
        if Ap[(j, n)]:
            out = padd_p(out, pmul_p(Ap[(j, n)], partial(f, n, p), p), p)
    return out

random.seed(17)
for (p, s) in [(2, 2), (2, 3), (3, 2), (3, 3), (5, 2), (5, 3), (7, 2)]:
    A = tangents(p, s)
    check(f"p={p}, s={s}: tangent coefficients A_(j,n) are integral", integral(A))
    Ap = {k: modp(v, p) for k, v in A.items()}
    zero = tuple([0]*s)
    ok = all((Ap[(j, n)].get(zero, 0) % p) == (1 if j == n else 0) for j in range(s) for n in range(s))
    ok &= all(not Ap[(j, n)] for j in range(s) for n in range(j))
    check(f"p={p}, s={s}: D_j X_n = 0 for n < j and const(D_j X_n) = delta", ok)
    # test polynomials
    tests = []
    for _ in range(6):
        f = {}
        for _ in range(4):
            k = tuple(random.randint(0, 2*p) for _ in range(s)); f[k] = random.randint(1, p - 1)
        tests.append(f)
    okp = okc = True
    for f in tests:
        for j in range(s - 1):
            g = f
            for _ in range(p): g = D(j, g, Ap, p, s)
            okp &= g == D(j + 1, f, Ap, p, s)
        for j, k in itertools.combinations(range(s), 2):
            okc &= D(j, D(k, f, Ap, p, s), Ap, p, s) == D(k, D(j, f, Ap, p, s), Ap, p, s)
    check(f"p={p}, s={s}: D_j^p = D_(j+1) on random polynomials", okp)
    check(f"p={p}, s={s}: the D_j commute", okc)
    # Frobenius root (as the note states it, with D_0 alone): on polynomials
    # with every exponent < 2p, ker D_0 is exactly the span of p-th powers.
    basis = list(itertools.product(range(2*p), repeat=s))
    imgs = [D(0, {k: 1}, Ap, p, s) for k in basis]
    cols = sorted({m for g in imgs for m in g})
    ci = {m: i for i, m in enumerate(cols)}
    rows = [[g.get(m, 0) for m in cols] for g in imgs]       # one row per basis monomial
    # rank mod p by elimination
    M = [r[:] for r in rows]; rank = 0; ncol = len(cols)
    for c in range(ncol):
        piv = next((i for i in range(rank, len(M)) if M[i][c] % p), None)
        if piv is None: continue
        M[rank], M[piv] = M[piv], M[rank]
        inv = pow(M[rank][c], p - 2, p)
        M[rank] = [(x*inv) % p for x in M[rank]]
        for i in range(len(M)):
            if i != rank and M[i][c] % p:
                f = M[i][c]; M[i] = [(a - f*b) % p for a, b in zip(M[i], M[rank])]
        rank += 1
    nker = len(basis) - rank
    npow = sum(1 for k in basis if all(e % p == 0 for e in k))
    inker = all(not imgs[i] for i, k in enumerate(basis) if all(e % p == 0 for e in k))
    check(f"p={p}, s={s}: ker D_0 (exponents < 2p) is exactly the p-th powers (dim {nker} = {npow})",
          nker == npow and inker)

print("ALL PASS" if fails == 0 else f"{fails} FAILED")
