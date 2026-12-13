"""Exact checks for PS section 5 (reduction to simultaneous realization of jets).
1. Endgame algebra: with |K| >= qB + 2(1-eta-B0)*sum|beta| - w*C0*R^h and |K| <= q(B + 2(1-eta)d - wR),
   the mean of |beta| over {|beta|<=d} in h variables is hd/(h+1), and cancelling gives
   wR <= 2(B0 h + 1 - eta) d/(h+1) + w C0 R^h / C(d+h,h).  Checked with exact fractions.
2. Evaluation determinant: for rows P -> P(a + L^s alpha), alpha in A = {|alpha|<=d}, in the monomial basis,
   det = +-L^(s*sum|beta|) * prod beta_r!  (the monic basis change is unitriangular).
3. The contradiction is reached: with d = floor(R^(n/(n+1))), the right side is below 2*eta_*R for large R,
   uniformly in 1<=h<=n, for sample constants."""
import itertools, random
from fractions import Fraction as Fr
from math import comb, factorial

def multi(h,d): return [b for b in itertools.product(range(d+1),repeat=h) if sum(b)<=d]

def check_algebra(rng):
    for _ in range(300):
        h=rng.randint(1,5); d=rng.randint(1,8); R=d+rng.randint(1,30)
        eta=Fr(rng.randint(1,100),100); w=2*eta; B0=Fr(rng.randint(0,50),10); C0=Fr(rng.randint(1,50)); B=Fr(rng.randint(-50,500))
        A=multi(h,d); q=len(A); S=sum(sum(b) for b in A)
        if q!=comb(d+h,h) or Fr(S,q)!=Fr(h*d,h+1): return False
        # condition lower<=upper  <=>  displayed inequality
        lower=q*B+2*(1-eta-B0)*S-w*C0*R**h
        upper=q*(B+2*(1-eta)*d-w*R)
        disp = w*R <= 2*(B0*h+1-eta)*d/(h+1) + w*C0*R**h/q
        if (lower<=upper)!=disp: return False
    return True

def det(M):
    M=[[Fr(x) for x in r] for r in M]; n=len(M); D=Fr(1)
    for c in range(n):
        p=next((i for i in range(c,n) if M[i][c]!=0),None)
        if p is None: return Fr(0)
        if p!=c: M[c],M[p]=M[p],M[c]; D=-D
        D*=M[c][c]
        for i in range(c+1,n):
            f=M[i][c]/M[c][c]; M[i]=[x-f*y for x,y in zip(M[i],M[c])]
    return D

def check_det(rng):
    for _ in range(40):
        h=rng.randint(1,3); d=rng.randint(1,4); L=rng.choice([2,5]); s=rng.randint(0,3)
        a=[rng.randint(-20,20) for _ in range(h)]
        A=multi(h,d)
        M=[[ eval_mono(beta,[a[r]+L**s*al[r] for r in range(h)]) for beta in A] for al in A]
        expect=L**(s*sum(sum(b) for b in A))
        for b in A:
            for br in b: expect*=factorial(br)
        if abs(det(M))!=expect: return False
    return True

def eval_mono(beta,x):
    v=1
    for b,xx in zip(beta,x): v*=xx**b
    return v

def check_asymptotic():
    out=[]
    for n in range(2,7):
        eta=Fr(1,10); w=2*eta; B0=Fr(5); C0=Fr(100)
        R=10
        while True:
            d=int(R**(n/(n+1)))
            if d>=1 and all(w*R > 2*(B0*h+1-eta)*d/(h+1) + w*C0*Fr(R)**h/comb(d+h,h) for h in range(1,n+1)):
                break
            R=int(R*1.5)+1
        out.append((n,R))
    return out

if __name__=="__main__":
    rng=random.Random(5)
    print("1. endgame inequality equivalent to the displayed bound, mean |beta| = hd/(h+1), 300 random cases:", check_algebra(rng))
    print("2. evaluation determinant = L^(s*sum|beta|) * prod beta_r!, 40 random cases:", check_det(rng))
    print("3. contradiction reached (eta_*=1/10, B0=5, C0=100), first R found for n = 2..6:", check_asymptotic())
