"""ROUND 47 NOTE: the conclusion below is proved only for a Hilbert-Schmidt metric. The step "P near I (x) Q, so
d(X^{+D}, tau X^{+D}) small" does not hold for the paper's rank (joint-law) metric, where HS-closeness does not give
rank-closeness. This script checks the HS steps only. See ROUNDS.md round 47."""
"""RH Def 4.19 / Def 6.18 separating flags: they cannot exist in a rank category whose lengths are normalised
dimensions of vector spaces with the copy changes acting linearly (so the RH system must be non-classical there).
Argument: take the list (1, s_1), (1, s_2), (1, s_3) of three random permutation matrices of the D copies. Their action
on pairs is (whp) 2-transitive with a spectral gap gamma, i.e. on End(R^D) the conjugation average has invariants
span{I, J} only and gap gamma. For a cut V of U (x) R^D with projection P, d(X, sX) <= eps forces
sum_s ||(s (x) 1)P(s (x) 1)^T - P||_HS^2 <= O(eps) * dim, hence ||P - Pi(P)||^2 <= O(eps/gamma) * dim with Pi(P) in
span{I, J} (x) End(U); the J part has rank <= dim U = dim/D, so P is near I (x) Q: X is near a repetition, which
transposition fixes, so d(X^{+D}, tau X^{+D}) = O(sqrt(eps/gamma)) < 0.10 for small eps. Contradiction with (4.16).
This script computes gamma for D = 12, 16, 24, 32 (uniformly bounded below) and checks the projection inequality on
random projections, plus that repetitions are tau-invariant and a non-repetition example is moved by tau."""
import numpy as np
rng=np.random.default_rng(17); ok=True; gammas=[]
def perm_mat(p):
    D=len(p); M=np.zeros((D,D)); M[p,np.arange(D)]=1; return M
for D in [12,16,24,32]:
    S=[perm_mat(rng.permutation(D)) for _ in range(3)]
    # operator on End(R^D) (vectorised): L(P) = sum_s (2P - sPs^T - s^T P s)
    n=D*D; L=np.zeros((n,n))
    for s in S:
        K=np.kron(s,s)   # vec(s P s^T) = (s (x) s) vec(P)
        L+=2*np.eye(n)-K-K.T
    I=np.eye(D).reshape(-1); J=np.ones((D,D)).reshape(-1)
    B=np.linalg.qr(np.stack([I,J],1))[0]; Pc=np.eye(n)-B@B.T
    w=np.linalg.eigvalsh(Pc@L@Pc); w=np.sort(w); gamma=w[2]   # first two are the invariant directions (0)
    ok&= abs(w[0])<1e-8 and abs(w[1])<1e-8 and gamma>0.3
    gammas.append(round(gamma,3))
    # projection inequality: ||P - Pi P||^2 <= (sum_s ||sPs^T - P||^2)/gamma  for random projections P
    for _ in range(20):
        r=rng.integers(1,D); Q,_=np.linalg.qr(rng.normal(size=(D,r))); P=Q@Q.T
        v=P.reshape(-1); off=Pc@v
        lhs=off@off; rhs=sum(np.sum((s@P@s.T-P)**2) for s in S)/gamma
        ok&= lhs<=rhs*1.0000001+1e-9
# transposition: repetition Y (x) R^D on (copy, rep) is tau-invariant; a non-repetition (e.g. diagonal span) is not
D=6; U=1
def tau_mat(D):
    T=np.zeros((D*D,D*D))
    for i in range(D):
        for j in range(D): T[j*D+i,i*D+j]=1
    return T
T=tau_mat(D)
Qy=np.zeros((D,D)); Qy[0,0]=Qy[1,1]=1            # flag cut on one block of D copies (copy index i)
P_rep=np.kron(Qy,np.eye(D))                        # X^{+D}: cut on (i, j) = Qy on i, everything on j ... ordering i*D+j
ok&= np.allclose(T@P_rep@T.T, np.kron(np.eye(D),Qy)) and not np.allclose(T@P_rep@T.T,P_rep)
# a true repetition of a flag on U (U = R, so a cut of U (x) R^D that is a repetition is 0 or all): tau fixes those
for P in [np.zeros((D*D,D*D)),np.eye(D*D)]: ok&= np.allclose(T@P@T.T,P)
print("spectral gaps on End(R^D) minus span{I,J}:",gammas)
print("PASS" if ok else "FAIL")
