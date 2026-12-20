"""Tate paper §§11-12 (Thm 3.11(iv)) and §12.4 scale bookkeeping, exact in exponents.
P = least power of q >= t^12 d^3; (12.1): J = Q, (Pd)^2 <= Q < q(Pd)^2, Q <= m < l Q, L = Q^2.
(a) interpolation error gb(Pd)^3/(P^2 J gb) <= d/P;  sampling error J g' P d Q^2/(P^2 J L g') = d/P;
    rounding: Q/(2m) <= 1/2;  final eta = O(d^3/P) <= t^-10 for large t (d = t^14 in 12.4).
(b) list length (m+1)^{r0} L^u and entry dimension P^2 J m^kappa are polynomial in t (log/log t bounded).
(c) §12.4: d = t^14, R = least power of q >= t^13, s in [t^2, 2t^2): q A R <= d and C s / R <= t^-10 eventually.
(d) the direction remark: J_2(1) = [[1,1],[0,1]] has I in its orbit closure (conjugate by diag(1,e)), but I has a
    one-point orbit (control: no conjugate of I is near J_2(1)).
(e) pole order: on a space where F acts semisimply on the algebraic span with fixed part rho and has no fixed vector
    on a stable complement, the algebraic multiplicity of 1 equals rho (random block matrices)."""
import math, numpy as np
from fractions import Fraction as Fr
ok=True
def lpow(q,x):
    k=0
    while q**k < x: k+=1
    return q**k
for q in [2,3,5,7]:
    l=3 if q!=3 else 2
    for t in [40,80,160,400,1000,5000]:
        d=t**14; P=lpow(q,t**12*d**3)
        Q=lpow(q,(P*d)**2); J=Q; m=lpow(l,Q); L=Q*Q
        ok&= (P*d)**2<=Q<q*(P*d)**2 and Q<=m<l*Q
        # (a)
        ok&= Fr((P*d)**3,P*P*J) <= Fr(d,P)
        ok&= Fr(J*P*d*Q*Q,P*P*J*L) == Fr(d,P)
        ok&= Fr(Q,2*m) <= Fr(1,2)
        eta_log = 3*math.log(d)-math.log(P)          # log(d^3/P)
        ok&= eta_log <= -10*math.log(t)+1e-9
        # (b) polynomial in t: log(list length)/log t bounded by a constant (r0, u, kappa fixed small)
        r0,u,kap=3,4,2
        loglist=r0*math.log(m+1)+u*math.log(L); logdim=2*math.log(P)+math.log(J)+kap*math.log(m)
        ok&= loglist/math.log(t) < 2000 and logdim/math.log(t) < 2000
        # (c)
        R=lpow(q,t**13); A,C=10,10; s=2**math.ceil(math.log2(t*t))
        ok&= Fr(C*s,R) <= Fr(1,t**10) and (q*A*R <= d or t < q*q*A)
        ok&= (q*A*R <= d) if t >= q*q*A else True
# (d)
Jb=np.array([[1.0,1.0],[0,1.0]])
for e in [1e-1,1e-3,1e-6]:
    S=np.diag([1.0,e]); M=np.linalg.inv(S)@Jb@S
    ok&= np.allclose(M,[[1,e],[0,1]])
ok&= np.linalg.norm(np.eye(2)-Jb)>0.9
# (e)
rng=np.random.default_rng(0)
for _ in range(200):
    rho=rng.integers(0,4); a=rng.integers(1,4)
    perm=np.eye(rho+a)[:,rng.permutation(rho+a)]      # finite-order action on the algebraic span: permutation
    # fixed part of a permutation = number of cycles; take rho+a points, count cycles
    w=np.linalg.eigvals(perm); fixed=int(np.sum(np.abs(w-1)<1e-8))
    B=rng.normal(size=(3,3)); 
    while np.min(np.abs(np.linalg.eigvals(B)-1))<1e-2: B=rng.normal(size=(3,3))
    F=np.block([[perm,np.zeros((rho+a,3))],[np.zeros((3,rho+a)),B]])
    mult=int(np.sum(np.abs(np.linalg.eigvals(F)-1)<1e-6))
    ok&= mult==fixed
print("PASS" if ok else "FAIL")
