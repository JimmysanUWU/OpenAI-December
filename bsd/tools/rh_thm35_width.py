"""RH Thm 3.5(2): w(S) = sqrt(2 pi) E max_{x in S} <G, x> (Gaussian mean width = first intrinsic volume).
Checks (Monte Carlo + exact): segment -> length; planar set -> half perimeter of convex hull; in R^3 a unit
cube -> V_1 = 3 (sum of edge lengths * exterior angle / (2pi)); and the direct-sum rule
value = w log sum exp(h_i/w) is additive under (+) and multiplicative under (x) for F = exp(value/w),
with F(<n>) = n (unit tensor), as a spectral point must be. Width 0 limit = max."""
import numpy as np
rng=np.random.default_rng(11); ok=True
G2=rng.normal(size=(400000,2)); G3=rng.normal(size=(400000,3))
def w(S,G): return np.sqrt(2*np.pi)*np.mean(np.max(G@np.array(S).T,axis=1))
# segment
for s in [0.5,2.0]:
    ok&=abs(w([[0,0],[s,0]],G2)-s)<0.01*s+0.01
# planar random sets: half perimeter of hull
def hull(P):
    P=sorted(map(tuple,P))
    def cross(o,a,b): return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    lo=[];up=[]
    for p in P:
        while len(lo)>=2 and cross(lo[-2],lo[-1],p)<=0: lo.pop()
        lo.append(p)
    for p in reversed(P):
        while len(up)>=2 and cross(up[-2],up[-1],p)<=0: up.pop()
        up.append(p)
    return lo[:-1]+up[:-1]
for _ in range(10):
    P=rng.normal(size=(rng.integers(3,9),2)); H=np.array(hull(P))
    per=np.sum(np.linalg.norm(H-np.roll(H,1,axis=0),axis=1))
    ok&=abs(w(P,G2)-per/2)<0.01*per+0.01
# unit cube in R^3: V_1 = 3
C=[[a,b,c] for a in (0,1) for b in (0,1) for c in (0,1)]
ok&=abs(w(C,G3)-3)<0.03
# direct-sum rule
for _ in range(200):
    wd=rng.uniform(0.1,3); h=rng.normal(size=rng.integers(1,5)); g=rng.normal(size=rng.integers(1,5))
    val=lambda hs: wd*np.log(np.sum(np.exp(np.array(hs)/wd)))
    F=lambda v: np.exp(v/wd)
    ok&=abs(F(val(list(h)+list(g)))-(F(val(h))+F(val(g))))<1e-9*F(val(list(h)+list(g)))
    prod=[a+b for a in h for b in g]   # blocks of a tensor product: values add
    ok&=abs(F(val(prod))-F(val(h))*F(val(g)))<1e-9*F(val(prod))
    n=rng.integers(1,20); ok&=abs(val([0.0]*n)-wd*np.log(n))<1e-12
hs=np.array([0.3,1.7,-2.0])
t=1e-3; ok&=abs(hs.max()+t*np.log(np.sum(np.exp((hs-hs.max())/t)))-hs.max())<1e-6
print("PASS" if ok else "FAIL")
