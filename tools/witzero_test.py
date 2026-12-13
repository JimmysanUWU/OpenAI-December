# abc wit:zero: on W_2's additive group over F_p, D = d/dx - x^{p-1} d/dY satisfies D^p = d/dY. Also the
# invariant-derivation formula from the Witt addition law. Self-written.
import random
from math import comb
ok=True
def chk(c,m):
    global ok
    if not c: ok=False; print("FAIL",m)
def D(F,p):  # F: dict (i,j)->c for x^i Y^j
    G={}
    for (i,j),c in F.items():
        if i: G[(i-1,j)]=(G.get((i-1,j),0)+c*i)%p
        if j: G[(i+p-1,j-1)]=(G.get((i+p-1,j-1),0)-c*j)%p
    return {k:v for k,v in G.items() if v}
def dY(F,p):
    G={}
    for (i,j),c in F.items():
        if j: G[(i,j-1)]=(G.get((i,j-1),0)+c*j)%p
    return {k:v for k,v in G.items() if v}
for p in (3,5,7,11,13):
    # invariant derivation: second Witt sum coordinate S1(x,x')=(x^p+x'^p-(x+x')^p)/p ; dS1/dx' at x'=0 = -x^{p-1} mod p
    coef={k:-(comb(p,k))//p for k in range(1,p)}  # S1 = -sum_{k=1}^{p-1} C(p,k)/p x^{p-k} x'^k
    chk(coef[1]%p==(-1)%p,"dS1/dx' = -x^{p-1}")
    for t in range(40):
        F={(random.randint(0,3*p),random.randint(0,6)):random.randint(1,p-1) for _ in range(6)}
        G=F
        for _ in range(p): G=D(G,p)
        chk(G==dY(F,p),f"D^p=dY p{p}")
print("ALL PASS" if ok else "SOME FAIL")
