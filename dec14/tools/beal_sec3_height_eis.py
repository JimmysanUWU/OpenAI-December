"""Lemma 3.2 on X for primitive sums of Eisenstein integers (A,B,C in Z[zeta]).
Reuses the exact PARI computation; |T| is the complex modulus."""
import sys, os, math, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9, silent=True)
from math import log, sqrt
import beal_sec3_height as base   # runs its own tests on import; keep them

def fibre_height_E(A, B, C):
    # A,B,C given as (u,v) meaning u + v*zeta; K = Q(zeta_12), zeta = y^4, i = y^3
    K = pari.nfinit(pari('polcyclo(12,y)'))
    zs = lambda t: f'(({t[0]})+({t[1]})*y^4)'
    f = pari(f'{zs(C)}*(x^3-y^3)^4 + {zs(B)}*(x^3+y^3)^4')
    f = pari.liftpol(pari.Mod(f, pari('polcyclo(12,y)')))
    dgf = int(pari.poldegree(f, 'x')); lc = pari.pollead(f, 'x')
    # make monic over K: substitute x -> x/lc, multiply by lc^(d-1), reduce mod cyclotomic
    f = pari.liftpol(pari.Mod(pari.substpol(f,'x',pari('x')/lc)*lc**(dgf-1), pari('polcyclo(12,y)')))
    fac = pari.nffactor(K, f)
    G = [[2/sqrt(3), 1/sqrt(3)],[1/sqrt(3), 2/sqrt(3)]]
    hsum=0.0; tot=0; d2s=0.0; d3s=0.0
    for kk in range(len(fac[0])):
        g = fac[0][kk]; e = int(pari.poldegree(g))
        rr = pari.rnfequation(K, g, 1); P, a_y, k = rr[0], rr[1], int(rr[2])
        nf = pari.nfinit(P); n = int(pari.poldegree(P))
        Y = pari.lift(a_y); th = pari('x')
        lcv = pari.lift(pari.Mod(pari.subst(pari.lift(lc) if pari.type(lc)=='t_POLMOD' else lc,'y',Y),P))
        U = pari.lift(pari.Mod((th - k*Y)/lcv, P))
        zt = pari.lift(pari.Mod(Y**4, P)); iv = pari.lift(pari.Mod(Y**3, P))
        x0 = pari.lift(pari.Mod(1-U,P)); x1 = pari.lift(pari.Mod(zt - zt**2*U, P))
        r1 = int(nf[1][0])
        e0 = pari.nfeltembed(nf, x0); e1 = pari.nfeltembed(nf, x1)
        arch=0.0
        for j in range(len(e0)):
            z0=complex(e0[j]); z1=complex(e1[j])
            q = G[0][0]*abs(z0)**2 + 2*G[0][1]*(z0*z1.conjugate()).real + G[1][1]*abs(z1)**2
            arch += (1 if j<r1 else 2)*0.5*log(q)
        fin = -float(pari.log(pari.idealnorm(nf, pari.idealadd(nf,x0,x1))))
        hsum += e*(arch+fin)/n; tot += e
        zz = pari.lift(pari.Mod((U**3-iv)/(U**3+iv),P))
        for p in (2,3):
            acc=0.0
            for pr in pari.idealprimedec(nf,p):
                ep,fp=int(pr[2]),int(pr[3]); wt=ep*fp/n
                def val(xx):
                    xx=pari.lift(pari.Mod(xx,P))
                    return math.inf if xx==0 else int(pari.nfeltval(nf,xx,pr))/ep
                if p==2: acc += wt*(min(val(1+zz),val(1-zz))-min(0,val(zz)))/3
                else:
                    acc += wt*(min(0.5,val(1-U)) if val(U)>=0 else 0.0)
            if p==2: d2s+=e*acc
            else: d3s+=e*acc
    assert tot==12
    mod = lambda t: abs(complex(t[0]+t[1]*(-0.5), t[1]*sqrt(3)/2))
    Mx = max(mod(A),mod(B),mod(C)); H=log(Mx)
    a,b,c = mod(A)/Mx, mod(B)/Mx, mod(C)/Mx
    pred = H/12 + 0.25*log(3) + base.RXs(a,b,c) - d2s/tot*log(2) - d3s/tot*log(3)
    return hsum/tot, pred

def egcd_unit(B, C):
    nf = pari.nfinit(pari('y^2+y+1'))
    I = pari.idealadd(nf, pari(f'{B[0]}+{B[1]}*y'), pari(f'{C[0]}+{C[1]}*y'))
    return int(pari.idealnorm(nf, I)) == 1

random.seed(7)
worst=0.0; cnt=0
while cnt < 8:
    B=(random.randint(-40,40),random.randint(-40,40)); C=(random.randint(-40,40),random.randint(-40,40))
    A=(B[0]+C[0],B[1]+C[1])
    if 0 in (B[0]**2+B[1]**2, C[0]**2+C[1]**2, A[0]**2+A[1]**2): continue
    if B[1]==0 and C[1]==0: continue
    if not egcd_unit(B,C): continue
    hb, pr = fibre_height_E(A,B,C)
    worst=max(worst,abs(hb-pr)); cnt+=1
    print(f"E-sum A={A} B={B} C={C}: mean h={hb:.12f} formula={pr:.12f}")
print("PASS Lemma 3.2 on X over Z[zeta]" if worst<1e-9 else "FAIL", f"(worst {worst:.1e})")
