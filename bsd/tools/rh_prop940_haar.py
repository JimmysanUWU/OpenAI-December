"""RH Prop 9.40 (9.38): sum_{p in window} (log p/p) law(log p - n, h_p) -> d kappa (Haar real-part marginal).
On real curves: for a log-window (n, n+l] the weighted mass is ~ l (partial summation), and the weighted moments of
Re h_p = a_p/(2 sqrt p) approach the Haar ones: non-CM (SU(2), semicircle): E x^2 = 1/4, E x^4 = 1/8;
CM (Pin(2) = T u Tj): E x^2 = 1/4, E x^4 = (1/2)(3/8) = 3/16 (half arcsine, half atom at 0).
Curves 11a1, 37a1 (non-CM), 32a1, 27a1 (CM). Control: swapping the expected Haar laws fails at x^4."""
import cypari2, math
pari=cypari2.Pari(); pari.allocatemem(2*10**9)
curves={'11a1':('[0,-1,1,-10,-20]',False),'37a1':('[0,0,1,-1,0]',False),'32a1':('[0,0,0,-1,0]',True),'27a1':('[0,0,1,0,-7]',True)}
n,l=12.0,1.5
lo,hi=int(math.exp(n)),int(math.exp(n+l))
ok=True; res={}
for name,(a,cm) in curves.items():
    E=pari.ellinit(pari(a)); N=int(pari.ellglobalred(E)[0])
    S0=S2=S4=0.0
    for p in pari.primes([lo,hi]):
        p=int(p)
        if N%p==0: continue
        ap=int(pari.ellap(E,p)); x=ap/(2*math.sqrt(p)); w=math.log(p)/p
        S0+=w; S2+=w*x*x; S4+=w*x**4
    m2,m4=S2/S0,S4/S0; res[name]=(S0,m2,m4)
    e4=3/16 if cm else 1/8; other=1/8 if cm else 3/16
    ok&= abs(S0-l)<0.02 and abs(m2-0.25)<0.01 and abs(m4-e4)<0.008 and abs(m4-other)>0.03
    print(f"{name} ({'CM' if cm else 'non-CM'}): weighted mass {S0:.4f} (l = {l}), E x^2 = {m2:.4f} (1/4), E x^4 = {m4:.4f} ({e4})")
print("PASS" if ok else "FAIL")
