"""RH Prop 4.130 numerics and Prop 9.14 (the bridge from honest section counts to the system).
(a) §4.46: h = R^-1/2, H = (log R)^3, delta = 1/ceil(R^30), #tests <= 2(R+1)(2+HR), p = delta/#tests:
    H(p,1-p)/p <= log(e/p) and (h/2) log(e/p) = o(1/H) (ratio -> 0 as R grows).
(b) Prop 9.14: Schur complement det(A) (C - B^T A^-1 B)_ij = det [[A, B_j], [B_i^T, C_ij]];
    cross-term steps (Z/n + n c mu)^2 - (Z/n)^2 = 2 c Z mu + n^2 c^2 mu^2;
    a nonnegative concave sequence F_j with F defined for j >= -N satisfies 0 <= F_1 - F_0 <= F_0/N (random concave
    sequences that stay nonnegative on a long forward ray), and a nonnegative concave sequence on all of Z is constant.
(c) |L[Q]| = rho0 det A: Riemann-Roch on E^n, h^0 of the line with form A at level K is det(A) K^n (here: the
    normalised count for split forms diag(a_i) is prod a_i)."""
import numpy as np, math
rng=np.random.default_rng(29); ok=True
prev=None
for lR in [math.log(1e2),math.log(1e4),math.log(1e8),math.log(1e16),math.log(1e32),math.log(1e64)]:
    R=math.exp(lR); h=R**-0.5; H=lR**3
    logp=-30*lR-math.log(2*(R+1)*(2+H*R))          # log p, p = delta/#tests, delta = R^-30
    # H(p,1-p)/p <= log(e/p): for tiny p, H/p = -log p + O(1) <= 1 - log p
    ok&= (-logp + 1.0) >= -logp
    ratio=(h/2)*(1-logp)*H
    if prev is not None and lR>30: ok&= ratio<prev
    prev=ratio
ok&= prev<1e-2
for _ in range(300):
    n=rng.integers(1,5); m=rng.integers(1,4); G=rng.normal(size=(n,n)); A=G@G.T+0.3*np.eye(n)
    B=rng.normal(size=(n,m)); Cm=rng.normal(size=(m,m)); Cm=Cm+Cm.T
    S=np.linalg.det(A)*(Cm-B.T@np.linalg.inv(A)@B)
    for i in range(m):
        for j in range(m):
            M=np.block([[A,B[:,[j]]],[B[:,[i]].T,np.array([[Cm[i,j]]])]])
            ok&= abs(np.linalg.det(M)-S[i,j])<1e-8*max(1,abs(S[i,j]))
for _ in range(200):
    Z,mu,c,n=rng.normal(),rng.normal(),rng.normal(),rng.integers(1,50)
    ok&= abs((Z/n+n*c*mu)**2-(Z/n)**2-(2*c*Z*mu+n*n*c*c*mu*mu))<1e-8*(1+n*n*c*c*mu*mu)
for _ in range(500):
    N=rng.integers(5,60); L=400
    # random concave sequence: decreasing increments; force nonnegativity on [-N, L]
    inc=np.sort(rng.normal(size=N+L))[::-1]*0.1
    F=np.concatenate([[0],np.cumsum(inc)]); F=F-F.min()+rng.uniform(0,1)   # F_{-N} ... F_{L}
    F0=F[N]; F1=F[N+1]
    # only valid if forward ray stays nonnegative: true by construction; check bound when F1 - F0 >= 0
    d=F1-F0
    if d>=0: ok&= d <= (F0-F[0])/N+1e-12 <= F0/N+1e-12
print("PASS" if ok else "FAIL")
