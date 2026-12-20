"""BSD Thm 13.6, Thm 13.18, Thm 14.3 algebra.
(a) Example 13.5: a c (e - Lu)_+/H with H = (1/(nu a) + 1/c)^-1 equals (e - Lu)_+ (nu a + c)/nu.
(b) Def 13.4: simplex probability P(sum xi_i <= s) = s^d/(d! prod H_i) when s < min H_i (Monte Carlo), so the cone's
    rank density is that fraction; (13.2) e < (1/4) min H_i(nu_-) gives e < H_i(nu) for all nu >= nu_-.
(c) (13.12)/(13.4) consistency: a = b + (r0+1) beta = g + n h' with b = g, beta = h', n = r0 + 1;
    deficit factor (r0+1)(b+beta)(w'+delta)/(a w') = prod n_i (g_i+h'_i)(c_i+delta_i)/(a_i c_i);
    and the factor is <= (1 + .3/d)^{2d} <= e^{0.6} < 2 when g/h', delta/c <= .3/d.
(d) (14.1): [U, H^q] / (U0 H0^q) = (H1/H0)^q - U1/U0."""
import numpy as np, math, random
rng=np.random.default_rng(31); random.seed(31); ok=True
for _ in range(500):
    nu,a,c,e,L,u=rng.uniform(0.1,5,6)
    H=1/(1/(nu*a)+1/c); lhs=a*c*max(e-L*u,0)/H; rhs=max(e-L*u,0)*(nu*a+c)/nu
    ok&= abs(lhs-rhs)<1e-9*(1+abs(rhs))
for _ in range(40):
    d=rng.integers(1,4); Hs=rng.uniform(1,3,d); s=rng.uniform(0,0.9*Hs.min())
    X=rng.uniform(0,1,(200000,d))*Hs; pr=np.mean(X.sum(1)<=s)
    ok&= abs(pr - s**d/(math.factorial(d)*np.prod(Hs))) < 4e-3
for _ in range(300):
    nu_m=rng.uniform(0.1,2); a,c=rng.uniform(0.1,5,2); e=0.249/(1/(nu_m*a)+1/c)
    for nu in np.linspace(nu_m,10*nu_m,10): ok&= e < 1/(1/(nu*a)+1/c)
for _ in range(300):
    d=random.randint(1,5); prod1=prod2=1.0; maxf=1.0
    for i in range(d):
        h=random.uniform(0.1,2); g=random.uniform(0,0.3/d)*h; n=random.randint(2,9); a=g+n*h
        c=random.uniform(0.1,5); dl=random.uniform(0,0.3/d)*c
        r0=n-1; b=g; beta=h
        ok&= abs(a-(b+(r0+1)*beta))<1e-12
        f1=(r0+1)*(b+beta)*(c+dl)/(a*c); f2=n*(g+h)*(c+dl)/(a*c)
        ok&= abs(f1-f2)<1e-12
        prod1*=f2
    ok&= prod1 <= (1+.3/d)**(2*d)+1e-12 and (1+.3/d)**(2*d) <= math.exp(0.6) < 2
for _ in range(300):
    q=random.choice([3,5,7]); U0,U1,H0,H1=[random.uniform(0.5,2) for _ in range(4)]
    ok&= abs((U0*H1**q-U1*H0**q)/(U0*H0**q) - ((H1/H0)**q-U1/U0))<1e-9*(1+(H1/H0)**q)
print("PASS" if ok else "FAIL")
