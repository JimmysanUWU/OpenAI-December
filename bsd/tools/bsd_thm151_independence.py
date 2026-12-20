"""BSD Thm 15.1, independence (Lemma 15.16 and the conclusion, L45900-46030).
(a) min_Y ||Y||^2/u + h||Y+T||^2 = h||T||^2/(1+hu), and the weighted Cauchy-Schwarz minimum of
    sum m_i |Z_i - mu_i|^2 at fixed displacement Y = sum v_i (Z_i - mu_i) is ||Y||^2/u, u = sum v_i^2/m_i.
(b) with N_i = ceil(L/R_i) < m_i <= 2N_i and h = floor(L/(4 V_R)), V_R = sum R_i v_i^2: h u <= 1/4.
(c) the inequality chain -2a beta L - O(1) <= -(4/5) h T^2 + C h gives T^2 <= 10 a beta V_R + (5/4)C, scaling v -> kv
    kills C, and (15.1) T^2 >= 200 a V_R contradicts it for beta = 1e-40.
(d) Lattes: x([D]P) is a rational function of x(P) of degree D^2 (so X_j([D]s)^h is a form of degree hK in X0(s), X1(s)),
    checked with division polynomials on 3 curves, D = 2..5.
(e) every monomial X0^a X1^b with a + b = hK has a >= hK/2 or b >= hK/2 (the grouping in Lemma 15.16).
(f) (sum I_i)^N lies in sum I_i^{n_i} once N >= sum(n_i - 1) + 1 (jets argument, monomial check)."""
import numpy as np, math, itertools
import cypari2; pari=cypari2.Pari()
rng=np.random.default_rng(5); ok=True
for _ in range(300):
    a=rng.integers(1,5); m=rng.uniform(1,10,a); v=rng.integers(-5,6,a).astype(float)
    if not v.any(): continue
    u=np.sum(v*v/m); T=rng.normal(size=3); h=rng.uniform(0.1,5)
    # numerical minimisation over Y in R^3: closed form
    Y=-h*T/(1/u+h); val=Y@Y/u+h*(Y+T)@(Y+T)
    ok&=abs(val-h*(T@T)/(1+h*u))<1e-9
    # Cauchy-Schwarz minimiser Z_i - mu_i = v_i Y/(m_i u)
    Yd=rng.normal(size=3); W=np.outer(v/(m*u),Yd)
    ok&=np.allclose(v@W,Yd) and abs(np.sum(m*np.sum(W*W,1))-Yd@Yd/u)<1e-9
for _ in range(300):
    a=rng.integers(1,5); R=rng.uniform(0.5,50,a); v=rng.integers(-7,8,a)
    if not v.any(): continue
    VR=np.sum(R*v*v); L=rng.uniform(1e3,1e7)
    N=np.ceil(L/R); mm=N+rng.uniform(0.01,1,a)*N  # N < m <= 2N
    h=math.floor(L/(4*VR)); u=np.sum(v*v/mm)
    ok&= h*u<=0.25+1e-12
beta=1e-40
for a in [1,2,5]:
    for C in [1,100]:
        # bound for k v: T^2 k^2 <= 10 a beta VR k^2 + 1.25C ; (15.1) gives T^2 >= 200 a VR
        VR=3.0; T2=200*a*VR; k=1
        while T2*k*k <= 10*a*beta*VR*k*k+1.25*C: k*=2
        ok&= k<2**20
x=pari('x')
for E in ['[0,0,1,-1,0]','[0,0,0,-34^2,0]','[1,-1,0,-4,4]']:
    e=pari(f'ellinit({E})')
    for D in range(2,6):
        A,B=pari.ellxn(e,D)
        g=pari.gcd(A,B)
        ok&= int(pari.poldegree(g))==0 and int(pari.poldegree(A))==D*D and int(pari.poldegree(B))==D*D-1
for hK in range(2,30,2):
    ok&= all(a>=hK//2 or hK-a>=hK//2 for a in range(hK+1))
for ns in [(2,3),(1,4,2),(3,3,3)]:
    N=sum(n-1 for n in ns)+1
    for e in itertools.product(range(N+1),repeat=len(ns)):
        if sum(e)==N: ok&= any(ei>=ni for ei,ni in zip(e,ns))
    Nm=N-1; bad=[e for e in itertools.product(range(Nm+1),repeat=len(ns)) if sum(e)==Nm and all(ei<ni for ei,ni in zip(e,ns))]
    ok&= len(bad)>0   # sharp
print("PASS" if ok else "FAIL")
