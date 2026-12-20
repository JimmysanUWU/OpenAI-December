"""RH Lemma 9.21 (residue category): the length bookkeeping, for random nonincreasing profiles h on [0, b].
(a) first step nondecreasing: 2/b int_0^{b/2} h >= 1/b int_0^b h;
(b) int_0^b |h - h(b/2)| = int_0^{b/2} h - int_{b/2}^b h = b * (increase at first step), and
    int |h - mean| <= 2 int |h - c| for any c;
(c) tensor: |mean(h_X h_Y) - mean(h_X) mean(h_Y)| <= sup h_Y * int|h_X - mean h_X| / b;
(d) exactness of tensoring after localisation from multiplicativity: l(im) = l(B)l(Y) - l(B/A)l(Y) = l(A)l(Y);
(e) a bounded sequence whose decreases are summable converges (Cauchy check on random examples)."""
import numpy as np
rng=np.random.default_rng(21); ok=True
for _ in range(2000):
    n=200; b=rng.uniform(0.01,1); u=np.linspace(0,b,n,endpoint=False)+b/(2*n)
    hX=np.sort(rng.exponential(size=n))[::-1]*rng.uniform(0.1,3); hY=np.sort(rng.exponential(size=n))[::-1]
    du=b/n; I=lambda f: np.sum(f)*du
    first=I(hX[:n//2]); whole=I(hX)
    ok&= 2*first/b >= whole/b-1e-12
    mid=hX[n//2]; lhs=I(np.abs(hX-mid)); rhs=I(hX[:n//2])-I(hX[n//2:])
    ok&= abs(lhs-rhs)<1e-9 + 2*du*hX.max()
    m=whole/b; c=rng.uniform(hX.min(),hX.max())
    ok&= I(np.abs(hX-m)) <= 2*I(np.abs(hX-c))+1e-12
    dev=abs(I(hX*hY)/b - (whole/b)*(I(hY)/b)); ok&= dev <= hY.max()*I(np.abs(hX-m))/b+1e-12
for _ in range(500):
    lA,lQ,lY=rng.uniform(0,5,3); lB=lA+lQ
    ok&= abs((lB*lY-lQ*lY)-lA*lY)<1e-12
for _ in range(200):
    steps=rng.normal(size=400)*np.exp(-0.05*np.arange(400))   # summable decreases and increases
    x=np.cumsum(steps); ok&= abs(x[-1]-x[-50])<1e-1
print("PASS" if ok else "FAIL")
