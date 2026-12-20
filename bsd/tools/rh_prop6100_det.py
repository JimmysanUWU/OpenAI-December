"""RH Prop 6.100 (assembly), triangle condition: f(s,s') = det(A - s vv^T - s' v'v'^T) is affine in each variable,
so det A - det(A - s[v]) - det(A - s'[v']) + det(A - s[v] - s'[v']) = e s s' with
e = det A [(v^T A^-1 v)(v'^T A^-1 v') - (v^T A^-1 v')^2] >= 0 (Cauchy-Schwarz for A > 0), zero iff v, v' dependent.
Also the mesh argument: the region {x <= a or y <= T - a for every mesh point a} inside [0,T]^2 has area -> T^2/2."""
import numpy as np
rng=np.random.default_rng(23); ok=True
for _ in range(500):
    n=rng.integers(2,6); G=rng.normal(size=(n,n)); A=G@G.T+0.5*np.eye(n)
    v,vp=rng.normal(size=n),rng.normal(size=n); s,sp=rng.uniform(0,0.3,2)
    f=lambda a,b: np.linalg.det(A-a*np.outer(v,v)-b*np.outer(vp,vp))
    alt=f(0,0)-f(s,0)-f(0,sp)+f(s,sp)
    Ai=np.linalg.inv(A); e=np.linalg.det(A)*((v@Ai@v)*(vp@Ai@vp)-(v@Ai@vp)**2)
    ok&= abs(alt-e*s*sp)<1e-8*max(1,abs(np.linalg.det(A))) and e>=-1e-9
    ok&= abs(f(2*s,0)-2*f(s,0)+f(0,0))<1e-8*max(1,abs(np.linalg.det(A)))   # affine in s
e_dep=np.linalg.det(np.eye(3))*((1*4)-(2)**2); ok&= abs(e_dep)<1e-12   # v'=2v -> zero
for T in [1.0,3.0]:
    for M in [10,100,1000]:
        mesh=np.linspace(0,T,M+1); xs=(np.arange(2000)+0.5)/2000*T
        X,Y=np.meshgrid(xs,xs)
        inside=np.ones_like(X,dtype=bool)
        for a in mesh: inside&= (X<=a)|(Y<=T-a)
        area=inside.mean()*T*T
        ok&= abs(area-T*T/2) <= 2*T*T/M+4*T*T/2000
print("PASS" if ok else "FAIL")
