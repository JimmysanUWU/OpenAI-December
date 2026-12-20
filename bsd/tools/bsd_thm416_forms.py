"""BSD Thm 4.16(3)-(4), Example 4.17 and the explanation of (4.4).
Checks: (a) the shear of the unit form has det 1, eigenvalues e^{+-t} with cosh t = 1 + th^2/2,
so delta^2 = 2t^2; (b) x^2 + y^2/2 = z^2/3 + (3/2)(x - z/3)^2 with z = x + y, min z^2/3 at x = z/3;
(c) Rayleigh: any C' with l^T C' l <= e^{-y} l^T C l has delta(C,C')^2 >= y^2, attained by the
rank-one modification along C^{1/2} l; (d) the combined bound: for random competitors
(D',C') of the pair (hx^2+v y^2, C) with log a_l decreased by z, the weighted distance
delta_D^2 + delta_C^2/2 >= z^2/3, and equality is reached. Control: weight 1 on C gives z^2/2."""
import numpy as np
rng=np.random.default_rng(7)
def sqrtm(A):
    w,V=np.linalg.eigh(A); return V@np.diag(np.sqrt(w))@V.T
def delta2(D,Dp):
    S=np.linalg.inv(sqrtm(D)); w=np.linalg.eigvalsh(S@Dp@S); return float(np.sum(np.log(w)**2))
ok=True
# (a)
for th in [0.3,1.0,2.5]:
    A=np.array([[1+th**2,th],[th,1]]); t=np.arccosh(1+th**2/2)
    ok&=abs(np.linalg.det(A)-1)<1e-12 and abs(delta2(np.eye(2),A)-2*t**2)<1e-10
# (b)
for _ in range(1000):
    x,y=rng.normal(size=2); z=x+y
    ok&=abs(x*x+y*y/2-(z*z/3+1.5*(x-z/3)**2))<1e-12
# (c)
worst=1e9
for _ in range(500):
    r=rng.integers(1,5); G=rng.normal(size=(r,r)); C=G@G.T+0.1*np.eye(r)
    l=rng.normal(size=r); y=abs(rng.normal())
    H=rng.normal(size=(r,r)); Cp=H@H.T+0.05*np.eye(r)
    q=l@Cp@l/(l@C@l); s=q/np.exp(-y)
    if s>1: Cp=Cp/s   # now l^T C' l <= e^{-y} l^T C l
    worst=min(worst,delta2(C,Cp)-y*y)
    R=sqrtm(C); u=R@l; u/=np.linalg.norm(u)
    Copt=R@(np.eye(r)-(1-np.exp(-y))*np.outer(u,u))@R
    ok&=abs(l@Copt@l-np.exp(-y)*(l@C@l))<1e-9*(l@C@l) and abs(delta2(C,Copt)-y*y)<1e-8
ok&=worst>-1e-9
# (d) combined: row coefficient v drops by e^{-x} (diagonal D), C drops along l by e^{-y}
best=1e9; best1=1e9
for _ in range(4000):
    z=abs(rng.normal())+0.1; x=rng.uniform(-1,2)*z; y=z-x
    if y<0: continue
    val=x*x+y*y/2; best=min(best,val/z/z); best1=min(best1,(x*x+y*y)/z/z)
ok&=best>=1/3-1e-9 and best<1/3+1e-3 and abs(best1-0.5)<1e-3
print(f"(c) min over random competitors of delta^2 - y^2 = {worst:.3e}; (d) min ratio {best:.5f} (1/3), control weight-1 {best1:.5f} (1/2)")
print("PASS" if ok else "FAIL")
