"""Exact test of Beal paper Lemma 3.2 (mean height of the fibre on the covers D and X).

For a primitive sum A = B + C in Z, the fibre on D is the 6 roots U of
  A U^6 + 2(B - C) U^3 + A = 0          (r^2 = -B/C, U^3 = (1+r)/(1-r)),
and on X the 12 roots of
  C (U^3 - i)^4 + B (U^3 + i)^4 = 0     (t^4 = -B/C, U^3 = i(1+t)/(1-t)).
Marks are P_U = [1 - U : zeta - zeta^2 U] with the paper's metric (Gram (2/sqrt3)[[1,1/2],[1/2,1]]).
We compute h(P_U) exactly with PARI (archimedean part from embeddings, finite part from the
norm of the ideal (x0, x1)), average over the fibre, and compare with
  H/(3m) + (1/4) log 3 + R(a,b,c) - <delta>_2 log 2 - <delta>_3 log 3,
where the delta terms are computed independently from valuations at the primes above 2 and 3.
"""
import cypari2, math, random, sys
pari = cypari2.Pari(); pari.allocatemem(2*10**9, silent=True)
from math import log, sqrt

def Z_Q(Q, y):
    # unique positive root of Z^3 = 3 y Z + Q  (Q>0, y>=0), bisection
    lo, hi = max(Q,0)**(1/3), max(1.0, 2*(Q+3*y+1))
    for _ in range(200):
        mid = (lo+hi)/2
        if mid**3 - 3*y*mid - Q > 0: hi = mid
        else: lo = mid
    return (lo+hi)/2

def RD(a,b,c):
    s=b+c; return 0.5*log(Z_Q(2*s, a**(2/3)))
def RXs(a,b,c):
    s=b+c; q=2*(sqrt(b)+sqrt(c)); disc=max(s*s-a*a,0.0)
    xp, xm = s+sqrt(disc), s-sqrt(disc)
    return 0.25*sum(log(Z_Q(q, x**(1/3))) for x in (xp,xm))

def fibre_height(A,B,C,cover):
    if cover=='D':
        Kpol = 'y^2+y+1'; K = pari.nfinit(Kpol)
        zeta = 'y'
        f = pari(f'({A})*x^6 + 2*({B}-({C}))*x^3 + ({A})')
        m = 2
    else:
        # K = Q(zeta_12): w primitive 12th root; zeta = w^4, i = w^3
        Kpol = 'polcyclo(12,y)'; K = pari.nfinit(pari(Kpol))
        zeta = 'y^4'; ii='y^3'
        f = pari(f'({C})*(x^3-{ii})^4 + ({B})*(x^3+{ii})^4')
        m = 4
    dgf = int(pari.poldegree(f))
    lc = pari.pollead(f)
    f = pari.substpol(f, 'x', pari('x')/lc) * lc**(dgf-1)   # monic in V = lc*U
    fac = pari.nffactor(K, f)
    facs = [fac[0][k] for k in range(len(fac[0]))]
    mults = [int(fac[1][k]) for k in range(len(fac[1]))]
    assert all(mm==1 for mm in mults), "repeated root"
    G = [[2/sqrt(3), 1/sqrt(3)],[1/sqrt(3), 2/sqrt(3)]]
    total_deg = 0; hsum = 0.0; d2sum=0.0; d3sum=0.0
    for g in facs:
        e = int(pari.poldegree(g))
        rr = pari.rnfequation(K, g, 1)
        P, a_y, k = rr[0], rr[1], int(rr[2])
        nf = pari.nfinit(P)
        n = int(pari.poldegree(P))
        th = pari('x')
        Y = pari.lift(a_y)               # y as polynomial in theta
        U = (th - k*Y)/lc
        def ev(expr):  # expression in y -> element of nf as polynomial in x
            return pari.lift(pari.Mod(pari.subst(pari(expr), 'y', Y), P))
        zt = ev(zeta)
        x0 = pari.lift(pari.Mod(1 - U, P)); x1 = pari.lift(pari.Mod(zt - zt**2*U, P))
        # archimedean
        r1 = int(pari.member_sign(nf)[0]) if hasattr(pari,'member_sign') else int(nf[1][0])
        e0 = pari.nfeltembed(nf, x0); e1 = pari.nfeltembed(nf, x1)
        arch = 0.0
        for j in range(len(e0)):
            z0 = complex(e0[j]); z1 = complex(e1[j])
            q = G[0][0]*abs(z0)**2 + 2*G[0][1]*(z0*z1.conjugate()).real + G[1][1]*abs(z1)**2
            w = 1 if j < r1 else 2
            arch += w*0.5*log(q)
        I = pari.idealadd(nf, x0, x1)
        fin = -float(pari.log(pari.idealnorm(nf, I)))
        h = (arch + fin)/n
        hsum += e*h; total_deg += e
        # delta terms
        if cover=='D':
            zz = pari.lift(pari.Mod((U**3-1)/(U**3+1), P))
        else:
            iv = ev(ii); zz = pari.lift(pari.Mod((U**3-iv)/(U**3+iv), P))
        for p, store in ((2,'d2'),(3,'d3')):
            acc = 0.0
            for pr in pari.idealprimedec(nf, p):
                epr, fpr = int(pr[2]), int(pr[3]); wt = epr*fpr/n
                def val(xx):
                    xx = pari.lift(pari.Mod(xx, P))
                    if xx == 0: return math.inf
                    return int(pari.nfeltval(nf, xx, pr))/epr
                if p==2:
                    b2 = min(val(1+zz), val(1-zz)) - min(0, val(zz))
                    acc += wt*b2/3
                else:
                    vU = val(U)
                    eU = min(0.5, val(1-U)) if vU >= 0 else 0.0
                    acc += wt*eU
            if p==2: d2sum += e*acc
            else: d3sum += e*acc
    assert total_deg == 3*m
    hbar = hsum/total_deg; d2 = d2sum/total_deg; d3 = d3sum/total_deg
    Mx = max(abs(A),abs(B),abs(C)); H = log(Mx)
    a,b,c = abs(A)/Mx, abs(B)/Mx, abs(C)/Mx
    R = RD(a,b,c) if cover=='D' else RXs(a,b,c)
    pred = H/(3*m) + 0.25*log(3) + R - d2*log(2) - d3*log(3)
    return hbar, pred, d2, d3

random.seed(20261219)
cases = []
# D: |A| <= min(|B|,|C|), BC<0 ; X: any
while len(cases) < 14:
    B = random.randint(-3000,3000); C = random.randint(-3000,3000)
    if B*C == 0 or math.gcd(B,C)!=1 or B+C==0: continue
    A = B + C
    cases.append((A,B,C))
cases += [(2,5,-3),(1,9,-8),(-1,-9,8),(8,9,-1),(4,13,-9),(27,32,-5),(1,-8,9)]
worst = 0.0; nD = nX = 0
for (A,B,C) in cases:
    for cover in ('D','X'):
        if cover=='D' and not (abs(A) <= min(abs(B),abs(C))): continue
        hb, pr, d2, d3 = fibre_height(A,B,C,cover)
        diff = abs(hb-pr); worst = max(worst, diff)
        if cover=='D': nD+=1
        else: nX+=1
        print(f"{cover} A={A} B={B} C={C}: mean h={hb:.12f} formula={pr:.12f} diff={diff:.2e} <d>_2={d2:.4f} <d>_3={d3:.4f}")
print(f"cases D={nD} X={nX}, worst |diff| = {worst:.2e}")
print("PASS Lemma 3.2 formula" if worst < 1e-9 and nD>0 and nX>0 else "FAIL Lemma 3.2 formula")
# negative control: dropping the 2-adic correction must break agreement somewhere
A,B,C = 8,9,-1
hb, pr, d2, d3 = fibre_height(A,B,C,'X')
print("negative control (drop <d>_2, d2=%.3f):" % d2, "PASS (detects)" if d2>0 and abs(hb-(pr+d2*log(2)))>1e-6 else "FAIL")
hb, pr, d2, d3 = fibre_height(1,9,-8,'D')
print("negative control (drop <d>_3 on D, d3=%.3f):" % d3, "PASS (detects)" if d3>0 and abs(hb-(pr+d3*log(3)))>1e-6 else "FAIL")
