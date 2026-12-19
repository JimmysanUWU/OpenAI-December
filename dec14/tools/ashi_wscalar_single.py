"""Single-interval case of ASHI (3.6) for T up to 10^7, with negative controls.
margin(T) = RHS - LHS where LHS = sum_{p^j<T} log p (p^-j - 1/T) - (1-1/T) log T,
RHS = -F(q)/2 - F(1-q)/2 - Gamma0 (1-q)/2 - D(T)/4, q=1/T, D(T)=F(2)-2F(1+q)+F(2q)."""
import numpy as np, math
G0 = 0.5772156649015329 + math.log(2*math.pi)
F = lambda t: 0.0 if t<=0 else t*math.log(t)
N = 10**7
s = np.ones(N+1, bool); s[:2]=False
for i in range(2, int(N**0.5)+1):
    if s[i]: s[i*i::i]=False
pp = []  # prime powers with log p
for p in np.nonzero(s)[0]:
    p=int(p); q=p
    while q<=N: pp.append((q, math.log(p))); q*=p
pp.sort()
vals = np.array([v for v,_ in pp], float); lg = np.array([l for _,l in pp])
c1 = np.cumsum(lg/vals); c0 = np.cumsum(lg)   # partial sums of log p / p^j and of log p
def margin(T, scale=1.0, dG=0.0):
    k = np.searchsorted(vals, T, side='left')   # prime powers < T
    S = (c1[k-1] - c0[k-1]/T) if k>0 else 0.0
    q = 1/T
    lhs = scale*S - (1-q)*math.log(T)
    rhs = -F(q)/2 - F(1-q)/2 - (G0+dG)*(1-q)/2 - (F(2)-2*F(1+q)+F(2*q))/4
    return rhs - lhs
# evaluate just below each prime power (where the prime sum is locally largest relative to log T) and on a grid
Ts = list(np.geomspace(1.0001, N, 20000)) + [v*(1-1e-12) for v in vals[:200000]]
m = [(margin(T), T) for T in Ts]
mn = min(m)
print(f"min margin over {len(Ts)} values of T in (1, 1e7]: {mn[0]:.6f} at T = {mn[1]:.6g}")
print("large-T margins:", [round(margin(T),5) for T in (1e3,1e4,1e5,1e6,1e7*0.999)], "(asymptote 0.5772+1-Gamma0/2-log2/2 =", round(0.5772156649+1-G0/2-math.log(2)/2,5), ")")
print("PASS: inequality holds for every tested single interval" if mn[0] >= 0 else "FAIL: violated")
# negative controls: the test must be able to fail
c1m = min(margin(T, scale=1.05) for T in Ts[::50])
c2m = min(margin(T, dG=-0.06) for T in Ts[::50])
print(f"negative control, prime sum x1.05: min margin {c1m:.4f} ->", "detects" if c1m < 0 else "does not detect")
print(f"negative control, Gamma0 - 0.06: min margin {c2m:.4f} ->", "detects" if c2m < 0 else "does not detect")
