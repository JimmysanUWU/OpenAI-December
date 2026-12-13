# Round 9 adversarial checks on AC §§G9-G10 (horizontal Schwarz estimate, phase averaging of the energy density,
# the join map in the two-flag lemma). Own code, numpy only.
import math, cmath, random, itertools
import numpy as np
rng=np.random.default_rng(910); random.seed(910)
ok=True
def rep(name,cond,extra=''):
    global ok
    ok&=bool(cond); print(('PASS' if cond else 'FAIL'),name,extra)
def hs2(A): return float(np.sum(np.abs(A)**2))
def lowering(sizes):
    # random complex matrix taking block p to block p+1 only (Hodge index lowered by one)
    n=sum(sizes); R=np.zeros((n,n),dtype=complex); off=np.cumsum([0]+sizes)
    for p in range(len(sizes)-1):
        R[off[p+1]:off[p+2],off[p]:off[p+1]]=rng.normal(size=(sizes[p+1],sizes[p]))+1j*rng.normal(size=(sizes[p+1],sizes[p]))
    return R
# 1. Re<[[R,R*],R],R> = ||[R,R*]||^2 with <A,B> = tr(A B*)
good=True
for _ in range(300):
    R=rng.normal(size=(5,5))+1j*rng.normal(size=(5,5))
    K=R@R.conj().T-R.conj().T@R
    lhs=np.trace((K@R-R@K)@R.conj().T).real
    good&=abs(lhs-hs2(K))<1e-8*max(1,hs2(K))
rep("Re<[[R,R*],R],R> = ||[R,R*]||^2 (cyclic trace; holds for every R)",good)
# 2. c_d = min ||[R,R*]||^2/||R||^4 over Hodge-lowering R is positive; rank 2 value is exactly 2
def ratio(R): return hs2(R@R.conj().T-R.conj().T@R)/hs2(R)**2
mins={}
for sizes in [(1,1),(1,1,1),(2,2),(1,2,1),(2,1,2),(1,1,1,1),(2,2,2),(3,3)]:
    best=1e9
    for _ in range(300):
        R=lowering(list(sizes)); r=ratio(R)
        # local descent
        step=0.3
        for it in range(200):
            Rn=R+step*lowering(list(sizes))*(np.abs(R)>0)
            rn=ratio(Rn)
            if rn<r: R,r=Rn,rn
            else: step*=0.97
        best=min(best,r)
    mins[sizes]=best
rep("min ||[R,R*]||^2/||R||^4 over Hodge-lowering R stays bounded away from 0 (ranks <= 6)", all(v>0.05 for v in mins.values()),
    " ".join(f"{''.join(map(str,k))}:{v:.3f}" for k,v in mins.items()))
rep("rank two: the ratio is exactly 2", abs(mins[(1,1)]-2)<1e-9)
# the infimum decreases with rank but is positive: normal nilpotent => 0
N=np.diag([1,1,1],-1).astype(complex); rep("a normal nilpotent matrix vanishes (the shift is not normal)", hs2(N@N.T-N.T@N)>0)
# 3. d_z d_zbar log rho_a^2 = rho_a^2/2, rho_a = 2a/(a^2-|z|^2)
good=True
for _ in range(50):
    a=random.uniform(0.5,1); z=complex(*np.random.default_rng(random.randint(0,99999)).uniform(-0.4,0.4,2))*a
    f=lambda w: math.log((2*a/(a*a-abs(w)**2))**2)
    h=1e-4; lap=(f(z+h)+f(z-h)+f(z+1j*h)+f(z-1j*h)-4*f(z))/h**2
    good&=abs(lap/4-(2*a/(a*a-abs(z)**2))**2/2)<1e-4*(2*a/(a*a-abs(z)**2))**2
rep("d_z d_zbar log rho_a^2 = rho_a^2/2 (curvature -1)",good)
# 4. sharpness check on the weight-one VHS of elliptic curves over the upper half plane:
#    ||theta(d/dtau)|| / |d/dtau|_hyp = 1/2 = 1/sqrt(2 c_2)
def hodge_ratio(tau):
    w=np.array([1,tau]); J=np.array([[0,1],[-1,0]])
    hn=lambda u: (1j*(u@J@u.conj())).real   # Hodge norm^2 on H^{1,0}, -(...) on H^{0,1}
    dw=np.array([0,1],dtype=complex)
    # component of dw along wbar in the decomposition C^2 = span(w) + span(wbar)
    M=np.array([w,w.conj()]).T; coef=np.linalg.solve(M,dw)
    th=coef[1]*w.conj()
    return math.sqrt(abs(hn(th))/abs(hn(w)))/(1/tau.imag)
vals=[hodge_ratio(complex(random.uniform(-3,3),random.uniform(0.1,5))) for _ in range(20)]
rep("elliptic family: ||theta(v)|| = |v|_hyp/2 exactly, so the Schwarz constant 1/sqrt(2 c_2) is sharp", max(abs(v-0.5) for v in vals)<1e-12)
# ||Psi(v)|| <= 2||theta(v)|| (in fact sqrt(2) here since theta and theta* are HS-orthogonal)
good=True
for _ in range(200):
    R=lowering([1,2,2]); zeta=complex(*rng.normal(size=2))
    th=R*zeta; Psi=th+th.conj().T
    good&=math.sqrt(hs2(Psi))<=2*math.sqrt(hs2(th))+1e-12 and abs(hs2(Psi)-2*hs2(th))<1e-9
rep("||Psi(v)|| = sqrt(2)||theta(v)|| <= 2||theta(v)||",good)

# 5. averaging a real quadratic form in the entries over independent wire phases removes cross terms
n=4; sizes=[1,1,2]
mask=np.abs(lowering(sizes))>0; idx=list(zip(*np.nonzero(mask)))
m=len(idx); Qm=rng.normal(size=(2*m,2*m)); Qm=Qm+Qm.T
def Q(A):
    v=np.concatenate([[A[i].real for i in idx],[A[i].imag for i in idx]]); return v@Qm@v
A=lowering(sizes); M=5
avg=0; cnt=0
for ks in itertools.product(range(M),repeat=n):
    ph=np.exp(2j*np.pi*np.array(ks)/M); U=np.diag(ph)
    avg+=Q(U@A@U.conj().T); cnt+=1
avg/=cnt
diag=sum((Qm[e,e]+Qm[e+m,e+m])/2*abs(A[idx[e]])**2 for e in range(m))
rep("phase average of the density = sum over entries of (coefficient) |a|^2: no cross terms", abs(avg-diag)<1e-9*max(1,abs(diag)), f"{avg:.6f} vs {diag:.6f}")
# distinct entries have distinct characters, even up to inversion
chars=[(t,s) for (t,s) in idx]; inv=set((s,t) for (t,s) in idx)
rep("characters phi_t/phi_s distinct and no entry's character is another's inverse", len(set(chars))==m and not (set(chars)&inv))
# the single-entry generator after a phase rotation is |a zeta| times the swap
a=complex(*rng.normal(size=2)); zeta=complex(*rng.normal(size=2)); X=np.array([[0,a*zeta],[np.conj(a*zeta),0]])
al=cmath.phase(a*zeta); D=np.diag([np.exp(-1j*al),1])
rep("phase rotation takes [[0,a zeta],[conj,0]] to |a zeta| times the swap", np.allclose(D@X@D.conj().T,abs(a*zeta)*np.array([[0,1],[1,0]])))

# 6. join map in the subspace lattice of F_2^n: [b,u] x [b,v] -> [b,u v v] with u ^ v = b preserves joins and meets and adds ranks
def rank2(vs):
    rows=[int(x) for x in vs]; r=0
    rows=list(rows)
    for bit in reversed(range(16)):
        piv=None
        for i in range(r,len(rows)):
            if rows[i]>>bit&1: piv=i;break
        if piv is None: continue
        rows[r],rows[piv]=rows[piv],rows[r]
        for i in range(len(rows)):
            if i!=r and rows[i]>>bit&1: rows[i]^=rows[r]
        r+=1
    return r
def span(vs):
    S={0}
    for v in vs: S|={s^v for s in S}
    return frozenset(S)
def randsub(gens,k):
    return span(random.sample(gens,k)) if k<=len(gens) else span(gens)
good=True
for _ in range(200):
    # b = 0, u = span(e0..e2), v = span(e3..e5) inside F_2^6, a,a' <= u, c,c' <= v random subspaces
    U=[1,2,4]; V=[8,16,32]
    def sub(base): 
        k=random.randint(0,3); vs=[sum(random.choice([0,b]) for b in base) for _ in range(k)]; return span(vs)
    a,a2,c,c2=sub(U),sub(U),sub(V),sub(V)
    join=lambda X,Y: span(list(X)+list(Y))
    meet=lambda X,Y: X&Y
    lg=lambda X: int(round(math.log2(len(X))))
    good&= lg(join(a,c))==lg(a)+lg(c)
    good&= meet(join(a,c),join(a2,c2))==join(meet(a,a2),meet(c,c2))
    good&= join(join(a,c),join(a2,c2))==join(join(a,a2),join(c,c2))
rep("join map preserves joins and meets and adds ranks (subspaces of F_2^6, u ^ v = 0)",good)
print("ALL PASS" if ok else "SOME FAIL")
