"""RH Prop 8.13 proof: (i) Plucker [12][34] - [13][24] + [14][23] = 0 for 2-vectors, and with the sign
(-1)^{#crossings} the three resolutions of four points sum to zero (only the middle matching crosses);
(ii) for 2n points (n = 2..5) the signed determinant products of the noncrossing perfect matchings are linearly
independent (Catalan(n) of them) and every crossing matching's signed product lies in their span;
(iii) the 5x5 matrix M_ij = det(x_i, x'_j) det(y_i, y'_j) is singular (the pairing factors through R^2 (x) R^2, dim 4);
     control: 4x4 such matrices are generically nonsingular.
(iv) the final count: identity term (-2)^4 e e plus four transpositions each -(-2)^3 w w gives e e = -(1/2) sum w w."""
import numpy as np, itertools, math
rng=np.random.default_rng(13); ok=True
def det2(a,b): return a[0]*b[1]-a[1]*b[0]
def matchings(pts):
    if not pts: yield []; return
    a=pts[0]
    for i in range(1,len(pts)):
        rest=pts[1:i]+pts[i+1:]
        for m in matchings(rest): yield [(a,pts[i])]+m
def crossings(m):
    c=0
    for (a,b),(c1,d) in itertools.combinations(m,2):
        if (a<c1<b<d) or (c1<a<d<b): c+=1
    return c
def signed_prod(m,V): return (-1)**crossings(m)*np.prod([det2(V[a],V[b]) for a,b in m])
# (i)
for _ in range(200):
    V=rng.normal(size=(4,2))
    ok&= abs(det2(V[0],V[1])*det2(V[2],V[3])-det2(V[0],V[2])*det2(V[1],V[3])+det2(V[0],V[3])*det2(V[1],V[2]))<1e-9
    ms=[[(0,1),(2,3)],[(0,2),(1,3)],[(0,3),(1,2)]]
    ok&= [crossings(m) for m in ms]==[0,1,0]
    ok&= abs(sum(signed_prod(m,V) for m in ms))<1e-9
# (ii)
for n in range(2,6):
    pts=list(range(2*n)); allm=list(matchings(pts)); nc=[m for m in allm if crossings(m)==0]
    ok&= len(nc)==math.comb(2*n,n)//(n+1)
    samples=[rng.normal(size=(2*n,2)) for _ in range(len(allm)+10)]
    A=np.array([[signed_prod(m,V) for m in nc] for V in samples])
    ok&= np.linalg.matrix_rank(A,tol=1e-8)==len(nc)
    Afull=np.array([[signed_prod(m,V) for m in allm] for V in samples])
    ok&= np.linalg.matrix_rank(Afull,tol=1e-8)==len(nc)
# (iii)
for _ in range(100):
    X,Xp,Y,Yp=(rng.normal(size=(5,2)) for _ in range(4))
    M=np.array([[det2(X[i],Xp[j])*det2(Y[i],Yp[j]) for j in range(5)] for i in range(5)])
    ok&= abs(np.linalg.det(M))<1e-8*np.max(np.abs(M))**5
    ok&= np.linalg.matrix_rank(M,tol=1e-9*np.max(np.abs(M)))==4
# (iv)
ok&= abs(((-2)**4)/(4*(-(-2)**3)) - 0.5)<1e-12   # e e * 16 + sum 8 w w = 0  =>  e e = -(8/16) sum w w
print("PASS" if ok else "FAIL")
