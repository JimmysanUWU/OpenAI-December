"""Round 52 (exploratory, no PASS/FAIL): on one Schreier graph of 3 random permutations of 12 points, compare the
largest ratio (average pair distance)/(average edge distance) for maps into F_2-subspaces (dim 3 in F_2^6, rank metric)
found by hill climbing with the exact L1 (cut) maximum. A rank-metric ratio above the cut maximum would show the rank
metric beating the L1 Poincare bound on this graph. Inconclusive by design: the question is asymptotic in D."""
import numpy as np, itertools, random, math
random.seed(1); np.random.seed(1)
D=12; k=3; n=6
perms=[np.random.permutation(D) for _ in range(3)]
edges=[(a,int(p[a])) for p in perms for a in range(D) if int(p[a])!=a]
pairs=[(a,b) for a in range(D) for b in range(a+1,D)]
# L1 Poincare constant: max over cuts of (fraction of pairs cut)/(fraction of edges cut)
best_l1=0
for mask in range(1,2**(D-1)):
    S=[(mask>>i)&1 for i in range(D)]
    pc=sum(S[a]!=S[b] for a,b in pairs)/len(pairs); ec=sum(S[a]!=S[b] for a,b in edges)/len(edges)
    if ec>0: best_l1=max(best_l1,pc/ec)
print("L1 (cut) Poincare ratio max:",round(best_l1,4))
# F2 subspaces: represent by row-reduced basis; dim of intersection via ranks
def rank2(M):
    M=M.copy()%2; r=0; rows,cols=M.shape
    for c in range(cols):
        piv=None
        for i in range(r,rows):
            if M[i,c]: piv=i;break
        if piv is None: continue
        M[[r,piv]]=M[[piv,r]]
        for i in range(rows):
            if i!=r and M[i,c]: M[i]^=M[r]
        r+=1
        if r==rows: break
    return r
def rand_sub():
    while True:
        B=np.random.randint(0,2,(k,n))
        if rank2(B)==k: return B
def dist(A,B):
    s=rank2(np.vstack([A,B])); return 2*(s-k)   # dim(A+B)-dim(A^B) = 2(dim(A+B)-k)
def ratio(Y):
    pe=np.mean([dist(Y[a],Y[b]) for a,b in edges]); pp=np.mean([dist(Y[a],Y[b]) for a,b in pairs])
    return pp/pe if pe>0 else 0
best=0
for restart in range(30):
    Y=[rand_sub() for _ in range(D)]; r=ratio(Y)
    for it in range(1500):
        a=random.randrange(D); old=Y[a]
        if random.random()<0.5: Y[a]=rand_sub()
        else:
            b=random.randrange(D); Y[a]=Y[b].copy(); i=random.randrange(k); Y[a][i]=np.random.randint(0,2,n)
            if rank2(Y[a])<k: Y[a]=old; continue
        r2=ratio(Y)
        if r2>=r: r=r2
        else: Y[a]=old
    best=max(best,r)
print("rank-metric (F2, k=3 in F2^6) best ratio found:",round(best,4))
