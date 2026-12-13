"""Check the Koszul/Clifford identity of ZP lem:jet-clifford exactly.
R D L D^{-1} + D L D^{-1} R = (sum_i eps_i mu_i) I on the exterior algebra on r generators,
with L = sum L_i (wedge), R = sum eps_i R_i (contraction), D_SS = prod_{i in S} mu_i.
Exact rational arithmetic; random mu_i (nonzero rationals) and eps_i in {0,1,-1}."""
import itertools, random
from fractions import Fraction as Fr

def basis(r):
    B=[frozenset(c) for k in range(r+1) for c in itertools.combinations(range(r),k)]
    return B,{S:n for n,S in enumerate(B)}

def wedge(i,S):      # e_i ^ e_S, ordered basis; returns (sign, S') or None
    if i in S: return None
    return ((-1)**sum(1 for j in S if j<i), S|{i})

def contract(i,S):   # iota_i e_S
    if i not in S: return None
    return ((-1)**sum(1 for j in S if j<i), S-{i})


def mm(A,B):
    n=len(A); return [[sum(A[i][k]*B[k][j] for k in range(n) if A[i][k]) for j in range(n)] for i in range(n)]

def run(r,trials=5,seed=1,control=False):
    random.seed(seed); B,ix=basis(r); n=len(B)
    for _ in range(trials):
        mu=[Fr(random.choice([-1,1])*random.randint(1,9),random.randint(1,9)) for _ in range(r)]
        eps=[random.choice([0,1,-1]) for _ in range(r)]
        L=[[Fr(0)]*n for _ in range(n)]; R=[[Fr(0)]*n for _ in range(n)]
        for S in B:
            for i in range(r):
                t=wedge(i,S)
                if t: L[ix[t[1]]][ix[S]]+=t[0]
                t=contract(i,S)
                if t: R[ix[t[1]]][ix[S]]+=eps[i]*t[0]
        D=[[Fr(0)]*n for _ in range(n)]; Di=[[Fr(0)]*n for _ in range(n)]
        for S in B:
            p=Fr(1)
            for i in S: p*=mu[i]
            D[ix[S]][ix[S]]=p; Di[ix[S]][ix[S]]=1/p
        DLD=mm(mm(Di,L),D) if control else mm(mm(D,L),Di)
        lhs=[[a+b for a,b in zip(r1,r2)] for r1,r2 in zip(mm(R,DLD),mm(DLD,R))]
        P=sum(e*m for e,m in zip(eps,mu))
        ok=all(lhs[i][j]==(P if i==j else 0) for i in range(n) for j in range(n))
        if not ok: return False
    return True

if __name__=="__main__":
    for r in range(1,7):
        print(f"r={r} (dim {2**r}): identity holds:", run(r,trials=4,seed=r))
    print("control (D^-1 L D instead of D L D^-1, r=3): identity holds:", run(3,trials=4,seed=3,control=True))
