"""RH Lemma 9.35 / Def 9.36: costs of upper level sets. For a nonnegative submodular c on events with c(empty)=0,
C(X) = int_0^inf c({X > s}) ds (Lovasz/Choquet extension) is positively homogeneous and subadditive, and
C(X 1_E) <= C(X) + ||X||_inf c(E). Checked on random submodular functions on a 6-point ground set (concave of
modular sums, coverage functions, cut functions). Control: a supermodular c breaks subadditivity."""
import itertools, random
random.seed(5); n=6; ok=True
subsets=list(range(1<<n))
def concave_mod():
    w=[random.uniform(0,2) for _ in range(n)]; f=random.choice([lambda x: x**0.5, lambda x: min(x,1.5), lambda x: 1-2**(-x)])
    return lambda S: f(sum(w[i] for i in range(n) if S>>i&1))
def cover():
    sets=[set(random.sample(range(10),random.randint(1,4))) for _ in range(n)]
    return lambda S: len(set().union(*[sets[i] for i in range(n) if S>>i&1])) if S else 0
def cut():
    W=[[random.uniform(0,1) if i<j else 0 for j in range(n)] for i in range(n)]
    return lambda S: sum(W[i][j] for i in range(n) for j in range(n) if i<j and ((S>>i&1)!=(S>>j&1)))
def is_submod(c):
    return all(c(A|B)+c(A&B)<=c(A)+c(B)+1e-9 for A in subsets for B in subsets)
def C(c,X):
    vals=sorted(set([0.0]+X)); tot=0.0
    for a,b in zip(vals,vals[1:]):
        S=sum(1<<i for i in range(n) if X[i]>a); tot+=(b-a)*c(S)
    return tot
for maker in [concave_mod,cover,cut]*6:
    c=maker(); assert is_submod(c)
    for _ in range(60):
        X=[random.choice([0,random.uniform(0,3)]) for _ in range(n)]; Y=[random.uniform(0,3) for _ in range(n)]
        ok&= C(c,[x+y for x,y in zip(X,Y)]) <= C(c,X)+C(c,Y)+1e-9
        lam=random.uniform(0.1,4); ok&= abs(C(c,[lam*x for x in X])-lam*C(c,X))<1e-9
        E=random.randrange(1<<n); XE=[X[i] if E>>i&1 else 0 for i in range(n)]
        ok&= C(c,XE) <= C(c,X)+max(X)*c(E)+1e-9
# control: supermodular c(S) = |S|^2
csup=lambda S: bin(S).count('1')**2
viol=0
for _ in range(300):
    X=[random.uniform(0,3) for _ in range(n)]; Y=[random.uniform(0,3) for _ in range(n)]
    viol+= C(csup,[x+y for x,y in zip(X,Y)]) > C(csup,X)+C(csup,Y)+1e-9
ok&= viol>0
print(f"supermodular control violations {viol}/300")
print("PASS" if ok else "FAIL")
