# Toy check of the Sylvester-row estimate in ZP lem:packet-obstruction (r = 1).
# Translated coefficients a_j satisfy |a_j| <= exp(-L + j H), normalized so max |a_j| <= 1.
# Claim: rows of the Sylvester matrix of (P, P') ordered by output degree; the first
# q0 = floor(L/(8 r H)) rows have entries <= exp(-L/2) (with the derivative's +1 index and log n),
# hence log|Res| <= -q0 L/2 + (Hadamard bound of the remaining rows).
import numpy as np, math
rng=np.random.default_rng(1)
worst=-1e9; trials=0
for n in [20,40,60]:
  for H in [0.5,1.0,2.0]:
    for L in [n*H*0.3, n*H*0.6, n*H*0.9]:
      for _ in range(20):
        a=np.array([min(1.0,math.exp(-L+j*H))*rng.uniform(-1,1) for j in range(n+1)])
        a[n]=1.0 if a[n]==0 else a[n]
        d=np.array([(j+1)*a[j+1] for j in range(n)])   # derivative coefficients
        N=2*n-1; S=np.zeros((N,N))
        for i in range(n-1):          # columns Y^i P
          for j in range(n+1): S[i+j,i]=a[j]
        for i in range(n):            # columns Y^i P'
          for j in range(n): S[i+j,n-1+i]=d[j]
        q0=int(L//(8*H))
        assert q0<n
        rowmax=np.abs(S).max(axis=1)
        for dd in range(q0): assert math.log(max(rowmax[dd],1e-300)) <= -L/2+1e-9, (n,H,L,dd)
        sign,ld=np.linalg.slogdet(S)
        if sign==0: continue
        rest=sum(math.log(np.linalg.norm(S[dd])) for dd in range(q0,N) if np.linalg.norm(S[dd])>0)
        bound=-q0*L/2 + q0*0.5*math.log(N) + rest
        worst=max(worst, ld-bound); trials+=1
print('trials',trials,'max(log|Res| - bound) =',round(worst,3),'(must be <= 0)')
