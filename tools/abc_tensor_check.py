#!/usr/bin/env python3
"""Round 9 checks for abc §§9-12 (arithmetic tensor geometry, joint convexity and copying,
the stack with a distinguished position, the residue-field test). Exact or numeric; no numpy.
Run: python3 -I abc_tensor_check.py
"""
import itertools, random
from fractions import Fraction as Fr
from math import comb, log, log1p, exp, sqrt, pi, cos, sin, floor
random.seed(9)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# 1. Gaussian width: E max_{x in S} <g,x> = W(S)/sqrt(2 pi), W = half perimeter of hull
def hull(pts):
    pts = sorted(set(pts))
    if len(pts) <= 1: return pts
    def cr(o, a, b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cr(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cr(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1]+up[:-1]
good = True
for trial in range(4):
    S = [(random.uniform(-2, 2), random.uniform(-2, 2)) for _ in range(random.randint(2, 6))]
    if trial == 0: S = [(0.0, 0.0), (3.0, 0.0)]           # a segment: counted twice
    h = hull(S); per = sum(sqrt((h[i][0]-h[i-1][0])**2+(h[i][1]-h[i-1][1])**2) for i in range(len(h)))
    W = per/2
    # exact average over directions: E max<g,x> = E|g| * mean support = sqrt(pi/2) * mean_theta h(theta)
    K = 20000
    mean_supp = sum(max(cos(2*pi*k/K)*x+sin(2*pi*k/K)*y for x, y in S) for k in range(K))/K
    good &= abs(sqrt(pi/2)*mean_supp - W/sqrt(2*pi)) < 1e-4*max(1, W)
check("Gaussian width E max<g,x> = W(S)/sqrt(2 pi) (segment counted twice)", good)

# 2. placewise choice: alpha algebra and the binomial tail bound
good = True
for sig in [Fr(1, 100), Fr(1, 3), Fr(1), Fr(5)]:
    al = sig/(2*(sig+20))
    good &= (1-al)*sig - 20*al == sig/2
for al in [0.01, 0.05, 0.2]:
    for u in [0.0, 0.001, 0.1, 1.0, 3.0]:
        for m in [1, 5, 20, 60]:
            tail = sum(comb(m, j)*(1+u)**(m-j)*u**j for j in range(m+1) if j > al*m)
            good &= tail <= ((1+3*u)/2**al)**m*(1+1e-12)
check("placewise choice: (1-a)s-20a = s/2 exactly; sum_{j>am} C(m,j)(1+u)^{m-j}u^j <= ((1+3u)/2^a)^m", good)

# 3. residue comparison: w log(1+p^{-1/w}) increasing in w and -> 0; lift-difference exponent
good = True
for p in [101, 10007, 10**9+7]:
    vals = [w*log(1+p**(-1/w)) for w in [0.1, 0.5, 1, 2, 5, 20]]
    good &= all(a <= b for a, b in zip(vals, vals[1:]))
for W0 in [1, 5, 30]:
    vals = [W0*log1p(p**(-1/W0)) for p in [10**3, 10**6, 10**12, 10**24, 10**48]]
    good &= all(a > b for a, b in zip(vals, vals[1:])) and vals[-1] < W0*1.1*10**(-48/W0)+1e-300
    for D0 in [1, 3]:
        th = W0*D0+1.5
        good &= -th + W0*D0 <= -1
check("residue comparison: w log(1+p^{-1/w}) increasing in w, -> 0 in p; -theta+W0 D0 <= -1", good)

# 4. exterior algebra: D_j L_i + L_i D_j = delta_ij on degree l; ratio formulas; level choice
def ext_ops(Q, l):
    basis = {k: list(itertools.combinations(range(Q), k)) for k in range(Q+1)}
    idx = {k: {b: n for n, b in enumerate(basis[k])} for k in basis}
    def L(i, k):   # degree k -> k+1
        M = {}
        for b in basis[k]:
            if i in b: continue
            nb = tuple(sorted(b+(i,))); sign = (-1)**nb.index(i)
            M[(idx[k+1][nb], idx[k][b])] = sign
        return M
    def Dd(j, k):  # degree k -> k-1
        M = {}
        for b in basis[k]:
            if j not in b: continue
            r = b.index(j); nb = b[:r]+b[r+1:]
            M[(idx[k-1][nb], idx[k][b])] = (-1)**r
        return M
    def mul(A, B):
        C = {}
        for (a, b), x in A.items():
            for (c, d), y in B.items():
                if b == c: C[(a, d)] = C.get((a, d), 0)+x*y
        return {k: v for k, v in C.items() if v}
    return basis, L, Dd, mul
good = True
for Q in [3, 4, 5]:
    for l in range(1, Q):
        basis, L, Dd, mul = ext_ops(Q, l)
        for i in range(Q):
            for j in range(Q):
                S = mul(Dd(j, l+1), L(i, l))
                T = mul(L(i, l-1), Dd(j, l))
                tot = {k: S.get(k, 0)+T.get(k, 0) for k in set(S) | set(T)}
                tot = {k: v for k, v in tot.items() if v}
                want = {(n, n): 1 for n in range(len(basis[l]))} if i == j else {}
                good &= tot == want
        R, Rp, Rm = comb(Q, l), comb(Q, l+1), comb(Q, l-1)
        good &= Fr(Rp, R) == Fr(Q-l, l+1) and Fr(Rm, R) == Fr(l, Q-l+1)
check("exterior algebra: D_j L_i + L_i D_j = delta_ij on degree l (Q<=5); R+/R=(Q-l)/(l+1), R-/R=l/(Q-l+1)", good)
good = True
q, d = 3, 1.7
for c in [0.4, 1.0, 1.6]:
    errs = []
    for k in [40, 160, 640]:
        Q = q**k; l = max(1, floor(Q**(1-c/(d*log(q)))))
        lp = (d/k)*(log(Q-l)-log(l+1)); lm = (d/k)*(log(l)-log(Q-l+1))
        errs.append(max(abs(lp-c), abs(lm+c)))
    good &= errs[-1] < errs[0] and errs[-1] < 0.02
check("level choice l = floor(Q^{1-c/(d log q)}): (d/k)log(R+-/R) -> +-c", good)

# 5. joint convexity halving step: F_gamma(N^U), F_gamma(N^V) <= F_{gamma/2}(N)
def F(N, al, g):
    return (1-al)*N[0][0]+al*N[1][1]+g*((N[1][0]-N[1][1])-(N[0][0]-N[0][1]))
good = True
for _ in range(20000):
    al = random.uniform(0.01, 0.99); g = random.uniform(0, al*(1-al))
    N = [[random.uniform(-5, 5), random.uniform(-5, 5)] for _ in range(2)]
    d0, d1 = N[0][0]-N[0][1], N[1][0]-N[1][1]; c = (d0+d1)/2
    NU = [[min(N[j][0], N[j][1]+c), N[j][1]] for j in range(2)]
    NV = [[N[j][0], min(N[j][1], N[j][0]-c)] for j in range(2)]
    good &= max(F(NU, al, g), F(NV, al, g)) <= F(N, al, g/2)+1e-12
    # base case weights
    w = [(1-al)**2, al*(1-al), al*(1-al), al**2]
    base = w[0]*N[0][0]+w[1]*N[0][1]+w[2]*N[1][0]+w[3]*N[1][1]
    good &= abs(base - F(N, al, al*(1-al))) < 1e-12
check("joint convexity: halving step F_g(N^U),F_g(N^V) <= F_{g/2}(N) (20000 random tables); base weights", good)

# 6. copying lemma: weights sum to (x-y)^2, and the restricted maps produce X' (x) I_M exactly once
good = True
for M in [2, 3, 5]:
    seen = {}
    for x in range(1, M+1):
        for i in range(1, M+1):
            for j in range(1, 2*M+1):
                y = j-i; out_b = j-x
                if not (1 <= y <= M and 1 <= out_b <= M): continue
                wsum = x*x+2*x*i + y*y + (-2*x*j)
                good &= wsum == (x-y)**2
                if wsum == 0: seen[(x, i)] = seen.get((x, i), [])+[(y, out_b)]
    good &= all(seen.get((x, i)) == [(x, i)] for x in range(1, M+1) for i in range(1, M+1))
    # k copies: totals summing to zero select exactly x=y in every copy
    k = 2
    for xs in itertools.product(range(1, M+1), repeat=k):
        for ys in itertools.product(range(1, M+1), repeat=k):
            tot = sum((a-b)**2 for a, b in zip(xs, ys))
            good &= (tot == 0) == (xs == ys)
check("copying: weights x^2+2xi + y^2 - 2xj = (x-y)^2, unique j=i+x, zero total iff x=y in every copy", good)

# 7. rectangle midpoints and the stack geometry
good = True
for (l_, t_) in [(0.01, 1e-3), (2.0, 3.0)]:
    corners = [(0, 0), (l_, 0), (0, t_), (l_, t_)]
    good &= all(((2*u+0)/2, (0+2*v)/2) == (u, v) for (u, v) in corners)
# m_* Delta_0 <= 4 n e^{-900 nB}(5eB+|MT|): with N >= e^{1000 nB}, m_* <= 2 e^{100 nB}
for nB in [5, 20, 50]:
    for n in [1, 3, 10]:
        # in logs: log(2 n e^{100nB}/(e^{1000nB}-1)) <= log(4n) - 900nB
        good &= log(2*n)+100*nB-(1000*nB+log1p(-exp(-1000*nB))) <= log(4*n)-900*nB
# sum_{i<i*} h_i <= h/(Lambda-1) for h_{i+1} >= Lambda h_i, and (3+z/4) z/64 < z/8
for Lam in [Fr(3, 2), Fr(5), Fr(1000)]:
    h = [Fr(1)]
    for _ in range(8): h.append(h[-1]*Lam*Fr(random.randint(10, 20), 10))
    good &= all(sum(h[:k]) <= h[k]/(Lam-1) for k in range(1, len(h)))
for z in [Fr(1, 100), Fr(1, 2), Fr(1)]:
    good &= (3+z/4)*z/64 < z/8 and z/8+z/4-z+z/8 == -z/2 and 3+z/8+z/4+z/8 == 3+z/2 < 10
check("stack: rectangle midpoints, m_* Delta_0 bound, geometric heights, coupon log sums", good)

# 8. horizontal rank: either u >= bn/2 (factor e^{-lam B b n/2}) or 2e^{-4JnB} <= e^{-b lam nB/2}; 3^n absorbed
good = True
for bl in [1e-6, 1e-3, 0.1]:
    B = 4*log(4)/bl*1.01
    for n in [1, 2, 7, 40]:
        nB = n*B
        good &= log(2) - 4000*nB <= -bl*nB/2
        good &= n*log(3) - bl*nB/2 <= -bl*nB/4
check("residue test: pattern factor <= e^{-b lam nB/2} and 3^n patterns absorbed when log 4 < b lam B/4 (all n >= 1)", good)

print("ALL PASS" if ok else "SOME FAIL")
