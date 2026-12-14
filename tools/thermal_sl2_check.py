"""Round 67: the representation theory in AC lem:Fthermal (L10313-10520),
built exactly on the exterior algebra of 2B fermionic modes (Jordan-Wigner),
B = 1..5, with E+ = sum_i c^dag_{l,i} c_{u,i}, E- its adjoint and
H0 = sum_i (n_{l,i} - n_{u,i}).

1 [E+, E-] = H0, [H0, E+-] = +-2 E+-, so the B mode pairs give one sl2
  action on the whole exterior algebra (the pair operators are even, so
  the fermionic signs never interfere).
2 The Casimir H0^2 + 2 H0 + 4 E- E+ is real symmetric and has spectrum
  {s(s+2)}; its eigenspaces have dimension (s+1) * mult(s) with the
  multiplicities of the decomposition (Lambda C^2)^{(x)B}; interpolation at
  these distinct values gives rational orthogonal projections.
3 String relation: for a highest weight vector xi of weight s,
  E+ E-^j xi = j(s-j+1) E-^{j-1} xi and E-^{s+1} xi = 0 (tested on random
  vectors of every isotypic highest-weight space).
4 Mean highest weight: the torus weight on the full space is the difference
  of two independent Binomial(B, 1/2) counts, mean |weight| in the
  summand of highest weight s is >= s/2, so the dimension-weighted mean of
  s is at most 2 E|W| = O(sqrt B) (exact for B = 1..5 and by the closed
  formula up to B = 4000).
5 Shear on |z| = sqrt(eps): the two-mode shear has norm <= e^{sqrt eps}, and
  exp(z E+) restricted to the highest-weight-s summand has norm
  <= e^{s sqrt eps}, so damping by exp(-2 sqrt(eps) s) makes it contractive.
6-9 The analytic steps: logistic E(Z)_+ = log 2, the gain integral, the
  choice h = k e^{-ca/2}, the Holder interpolation with the units factor
  sqrt2/k, the commutator identity and the two-term decomposition of small
  coefficients.
"""
import numpy as np, math, itertools
from math import comb
rng = np.random.default_rng(67)
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

def fermions(n):
    a = np.array([[0, 1], [0, 0]], float); Z = np.diag([1., -1.]); I = np.eye(2)
    ops = []
    for k in range(n):
        m = np.array([[1.]])
        for j in range(n):
            m = np.kron(m, Z if j < k else (a if j == k else I))
        ops.append(m)
    return ops  # annihilators
def expm(M, terms=60):
    out = np.eye(len(M)); t = np.eye(len(M))
    for k in range(1, terms):
        t = t @ M / k; out = out + t
    return out
c1 = c2 = c3 = c4 = c5 = True; info = []; nhv = 0
for B in range(1, 6):
    n = 2*B; c = fermions(n)  # modes: l_i = i, u_i = B + i (first register before second)
    cd = [x.T for x in c]
    Ep = sum(cd[i] @ c[B+i] for i in range(B)); Em = Ep.T
    H0 = sum(cd[i] @ c[i] - cd[B+i] @ c[B+i] for i in range(B))
    c1 &= np.allclose(Ep@Em - Em@Ep, H0) and np.allclose(H0@Ep - Ep@H0, 2*Ep) and np.allclose(H0@Em - Em@H0, -2*Em)
    Cas = H0@H0 + 2*H0 + 4*Em@Ep
    c2 &= np.allclose(Cas, Cas.T)
    ev = np.linalg.eigvalsh(Cas)
    vals, cnts = np.unique(np.round(ev).astype(int), return_counts=True)
    svals = [(-2 + math.isqrt(4 + 4*v))//2 for v in vals]
    c2 &= all(s*(s+2) == v for s, v in zip(svals, vals)) and np.allclose(ev, np.round(ev))
    # multiplicities from (Lambda C^2)^B = (2 trivial + 1 doublet)^B
    poly = {0: 2, 1: 1}  # highest weight -> multiplicity in one factor
    tot = {0: 1}
    for _ in range(B):
        new = {}
        for s, m in tot.items():
            for t, mt in poly.items():
                for r in range(abs(s-t), s+t+1, 2):
                    new[r] = new.get(r, 0) + m*mt
        tot = new
    c2 &= all(cnts[list(svals).index(s)] == (s+1)*m for s, m in tot.items())
    # projections
    w, V = np.linalg.eigh(Cas)
    for s in svals:
        P = V[:, np.isclose(w, s*(s+2))]; P = P @ P.T
        c2 &= np.allclose(P, P.T) and np.allclose(P@P, P)
        # highest weight vectors: kernel of E+ inside the s-isotypic space of weight s
        Hw = P @ np.diag(np.isclose(np.diag(H0), s).astype(float)) @ P
        hv = [v for v in np.linalg.eigh(Hw)[1].T if np.linalg.norm(Hw@v - v) < 1e-8 and np.linalg.norm(Ep@v) < 1e-8]
        for xi in hv[:3]:
            nhv += 1
            prev = xi
            for j in range(1, s+2):
                cur = Em @ prev
                lhs = Ep @ cur; rhs = j*(s-j+1)*prev
                c3 &= np.allclose(lhs, rhs)
                prev = cur
            c3 &= np.linalg.norm(prev) < 1e-8
        # shear norm on summand
        for eps in (1e-2, 1e-4):
            z = math.sqrt(eps)*np.exp(1j*rng.uniform(0, 2*np.pi))
            G = expm(z*Ep)
            nrm = np.linalg.norm(G @ P, 2)
            c5 &= nrm <= math.exp(s*math.sqrt(eps)) + 1e-9
            c5 &= nrm*math.exp(-2*math.sqrt(eps)*s) <= 1 + 1e-9
    # mean highest weight vs 2E|W|
    D = 4**B
    mean_s = sum(s*(s+1)*m for s, m in tot.items())/D
    EW = sum(comb(B, a)*comb(B, b)*abs(a-b) for a in range(B+1) for b in range(B+1))/D
    diagw = np.diag(H0); c4 &= abs(np.abs(diagw).mean() - EW) < 1e-12 and mean_s <= 2*EW + 1e-12
    info.append((B, round(mean_s, 3), round(2*EW, 3)))
for s in range(0, 200):
    wts = list(range(-s, s+1, 2)); c4 &= np.mean(np.abs(wts)) >= s/2 - 1e-12
for B in (10, 100, 1000, 4000):
    # E|Bin - Bin| = E|Bin(2B,1/2) - B|; ratio to sqrt(B) stays bounded
    EW = sum(comb(2*B, k)*abs(k-B) for k in range(2*B+1))/4**B
    c4 &= EW/math.sqrt(B) < 0.6
    info.append((B, None, round(2*EW/math.sqrt(B), 4)))
check("1 [E+,E-] = H0 and [H0,E+-] = +-2E+- on the exterior algebra, B = 1..5", c1)
check("2 Casimir symmetric, spectrum s(s+2), multiplicities (s+1)mult(s) from (Lambda C^2)^B, projections orthogonal", c2)
check(f"3 string relation E+E-^j xi = j(s-j+1)E-^(j-1) xi and E-^(s+1) xi = 0 on {nhv} highest weight vectors", c3 and nhv > 10)
check(f"4 mean highest weight <= 2E|W| = O(sqrt B) {info}", c4)
check("5 exp(zE+) on the highest-weight-s summand has norm <= e^(s sqrt eps) on |z| = sqrt eps; damped gate contractive", c5)

# 6 logistic horizontal marginal: E(Z)_+ = log 2 for the standard logistic law
x = np.linspace(0, 60, 2000001); dens = np.exp(-x)/(1+np.exp(-x))**2
Ep_ = np.trapezoid(x*dens, x)
check(f"6 logistic E(Z)_+ = log 2 ({Ep_:.6f} vs {math.log(2):.6f}), the per-colour contribution 2h log 2", abs(Ep_ - math.log(2)) < 1e-6)
# 7 gain term: int (A - h|x|)_+ dx = A^2/h; with A = (|D y| - p)_+, |D| <= Ck/sqrt B, p = ak/(2 sqrt B),
#   int (|D y| - p)_+^2 e^{-c|y|} dy / h <= C k^2 e^{-c a /(2C)} / (B h)
c7 = True
for _ in range(2000):
    A, h = rng.uniform(0, 5), rng.uniform(0.01, 3)
    xs = np.linspace(-A/h-1, A/h+1, 20001); c7 &= abs(np.trapezoid(np.maximum(A - h*np.abs(xs), 0), xs) - A*A/h) < 1e-3*max(1, A*A/h)
for k in (1, 5, 20):
    for B in (4, 100):
        for a in (0, 1, 3, 10, 30):
            Cc, cc = 2.0, 1.0; D = Cc*k/math.sqrt(B); p = a*k/(2*math.sqrt(B))
            ys = np.linspace(-200, 200, 400001)
            val = np.trapezoid(np.maximum(np.abs(D*ys) - p, 0)**2*np.exp(-cc*np.abs(ys)), ys)
            bound = D*D*np.trapezoid(ys**2*np.exp(-cc*np.abs(ys))*(np.abs(ys) >= a/(2*Cc)), ys)
            c7 &= val <= bound*(1+1e-6) + 1e-12 and bound <= (Cc*k)**2/B*4/cc**3*(1+a/(2*Cc)*cc)**2*math.exp(-cc*a/(2*Cc)) + 1e-12
check("7 gain term: x-integral A^2/h; y-integral only from |y| >= a/(2C), giving C k^2 e^(-ca)/(B h)", c7)
# 8 choice of h and Holder interpolation
c8 = True
for k in (1, 3, 10, 100):
    for a in np.linspace(0, 40, 81):
        cc = 0.7; eps = math.exp(-a*k); h = k*math.exp(-cc*a/2)
        tot = math.sqrt(eps) + h + k*k*math.exp(-cc*a)/h
        c8 &= tot <= (2*k + 1)*math.exp(-min(cc, 1)*a/2) + 1e-12
for _ in range(2000):
    X = rng.standard_t(df=rng.uniform(4.5, 30), size=2000)*rng.uniform(0.1, 5)
    n1, n2, n4 = np.mean(np.abs(X)), math.sqrt(np.mean(X**2)), np.mean(X**4)**0.25
    c8 &= n2 <= n1**(1/3)*n4**(2/3)*(1+1e-12)
check("8 h = k e^(-ca/2) gives C k e^(-c'a); ||X||_2 <= ||X||_1^(1/3) ||X||_4^(2/3); with ||X||_4 = O(k) and the factor sqrt2/k of the units the bound is free of k", c8)
# 9 commutator and decomposition of small coefficients
c9 = True
for _ in range(500):
    x, y = complex(*rng.normal(size=2)), complex(*rng.normal(size=2))
    E12 = np.zeros((3, 3), complex); E12[0, 1] = 1; E23 = np.zeros((3, 3), complex); E23[1, 2] = 1; E13 = np.zeros((3, 3), complex); E13[0, 2] = 1
    g1, g2 = np.eye(3) + x*E12, np.eye(3) + y*E23
    comm = g1 @ g2 @ np.linalg.inv(g1) @ np.linalg.inv(g2)
    c9 &= np.allclose(comm, np.eye(3) + x*y*E13)
    r = rng.uniform(0, 1); w = r*np.exp(1j*rng.uniform(0, 2*np.pi)); m = 1.0
    th = math.acos(min(1, abs(w)/(2*m)))
    u1 = m*np.exp(1j*(np.angle(w)+th)); u2 = m*np.exp(1j*(np.angle(w)-th))
    c9 &= abs(u1+u2-w) < 1e-12 and abs(abs(u1)-m) < 1e-12 and abs(abs(u2)-m) < 1e-12
check("9 [I+xE12, I+yE23] = I + xyE13; every |w| <= 2m is a sum of two numbers of modulus m", c9)
print("ALL PASS" if ok else "SOME FAIL")
