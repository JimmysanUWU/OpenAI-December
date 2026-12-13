#!/usr/bin/env python3
"""Round 9 checks for Vojta Section 5 (adelic comparison and the obstruction)
and the threshold lemma lem:thresholds. High-precision decimals, no numpy.
Run: python3 -I vojta_adelic_check.py
"""
from decimal import Decimal as Dm, getcontext
from math import comb, log, exp, sqrt, ceil
getcontext().prec = 200
ok = True
def check(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name); ok &= bool(cond)

# 1. entropy lemma: max_z e^{-uz}-e^{-z} at z=log(1/u)/(1-u), value gives (pr:entropy); u(1-log u) bound
good = True
for u in [1e-12, 1e-6, 1e-3, 0.01, 0.1, 0.3, 0.5, 0.7, 0.9]:
    z0 = log(1/u)/(1-u); f = lambda z: exp(-u*z)-exp(-z)
    best = max(f(z0*k/1000) for k in range(1, 5001))
    good &= f(z0) >= best - 1e-15
    delta = -log(f(z0))                      # Delta/w
    ent = (-u*log(u)-(1-u)*log(1-u))/(1-u)
    good &= abs(delta-ent) < 1e-9*max(1, ent)
    good &= -u*log(u)-(1-u)*log(1-u) <= u*(1-log(u)) + 1e-15
check("local approximation: optimal z and entropy formula, -u log u-(1-u)log(1-u) <= u(1-log u)", good)

# pr:cheap: u <= 10 e^{-102X}, w <= e^X, m_* <= 2 e^{100X} -> m_* Delta <= 40(1+102X)e^{-X} < 1
good = True
for X in [100, 150, 400]:
    lu = log(10) - 102*X                     # log u, kept in logs to avoid underflow
    # log(m_* Delta) <= log 2 + 100X + X + log 2 + lu + log(1 - lu)
    lhs = log(2) + 100*X + X + log(2) + lu + log(1-lu)
    rhs = log(40*(1+102*X)) - X
    good &= lhs <= rhs + 1e-9 and rhs < 0
    # Lambda/(R a) with Lambda <= 5h, R >= e^{512X}, a >= e^{-410X}h/2 gives log u = log 10 - 102X
    good &= abs((log(5) - 512*X - log(0.5) + 410*X) - lu) < 1e-9
check("(pr:cheap) arithmetic", good)

# 2. geometry with the actual constants, for several s, C_*, rho
def constants(s, Cst, rho):
    c = Dm(1)/10**4; gam = min(Dm(1), c/(4*Cst)); a = Dm(1)/4*min(Dm(1), rho*gam)
    L0 = 4*s*s; W0 = comb(s+2, 3); beta = a/L0; Cdim = (2*L0/a)**W0; J = 1000; kappa = 10*J/beta
    r0 = 1+Dm(1)/(8*s); lam = Dm(1)/(128*s*W0)
    j = 0
    while lam*r0**j < kappa+1: j += 1
    Cmask = r0**j
    Us = 3*s**3*2**s; Cs = 90*L0*Us/(r0.sqrt()-1)
    return dict(c=c, gam=gam, a=a, L0=L0, W0=W0, beta=beta, Cdim=Cdim, J=J, kappa=kappa, r0=r0, lam=lam, Cmask=Cmask, Us=Us, Cs=Cs)
good_det = good_thr = good_misc = True
for s in [2, 3, 4]:
    for Cst in [Dm(1), Dm(7)]:
        for rho in [Dm(1), Dm(1)/10]:
            for zeta in [Dm(1), Dm(1)/50]:
                K = constants(s, Cst, rho)
                lh = Dm(1)/100; G0 = 2*K['Cmask']; c0 = lh*K['beta']*K['lam']/100
                t = c0/(100*(K['J']+K['Cmask']+5))
                AL = (1+t*t).sqrt(); MT = (G0*G0+t*t).sqrt(); AM = ((1+lh)**2+t*t).sqrt()
                sA = 1+lh+G0; w = (AL+lh+MT+sA)/2; eg = w-sA
                good_det &= (AL-1)+K['Cmask']*(MT-G0) <= 5*eg
                good_det &= AL+lh-AM <= eg/10
                good_det &= t*t/6 <= eg <= t*t/2 and 100*eg <= c0
                good_det &= abs(2*eg-((AL-1)+(MT-G0))) < Dm(10)**-150
                good_det &= lh*K['beta']*K['lam']/4 == 25*c0
                good_det &= t*(K['J']+K['Cmask']+5) <= c0/100*(1+Dm(10)**-100)   # equality by definition of t
                # thresholds
                L0, W0, Us = K['L0'], K['W0'], K['Us']
                lst = [24*s, L0, W0, (2*Us)**s, 2160*s*L0*Us, 1/K['gam'], 1/K['a'], 1/K['beta'], K['Cdim'], 1/K['lam'], K['kappa'], K['Cmask'], 1/zeta]
                R = max(Dm(10**6)+1, *[Dm(x) for x in lst])
                r0 = K['r0']
                good_thr &= 1/r0.ln() <= 24*s and 1/(r0.sqrt()-1) <= 24*s and K['Cs'] <= R
                good_thr &= max(w, sA, MT) <= 4*R and 1/c0 <= R**3 and 1/t <= R**5 and 1/eg <= R**11
                sig0 = zeta/2; al0 = sig0/(2*(sig0+20))
                good_thr &= abs(1/al0 - (2+80/zeta)) < Dm(10)**-100 and 1/al0 <= 82*R
                Lc = 1+w*(3/(Dm(2)**al0-1)).ln()
                good_thr &= Lc <= R**3
                Bsize = max(4*Dm(4).ln()/(K['beta']*K['lam']), (G0*K['Cdim'].ln()+MT)/(19*c0))
                Bgap = (Lc+MT+sA*K['Cdim'].ln()+(2*w+eg)*Dm(2).ln())/(85*eg)
                good_thr &= Bsize < R**15 and Bgap < R**15
                coef = Us*(2+8*W0/K['a'])*(2+24*s)+24*s**3*L0*Us*(2*Us)**s+4*s**3
                good_thr &= coef <= R**10
                # misc: coupon sum, rank-cut arithmetic with B at its threshold scale
                good_misc &= Dm(1)/8+Dm(1)/4-1+Dm(1)/8 == -Dm(1)/2
                B = Bsize*2
                bl = float(K['beta']*K['lam'])
                for n in [4, 16, 64]:
                    X = n*float(B)
                    # log(3^n (e^{-bl X/2} + 2 e^{-4JX})) <= -bl X/4 ; work in logs
                    lhs = n*log(3) + (-bl*X/2) + log(1+2*exp(-4*1000*X+bl*X/2))
                    good_misc &= lhs <= -bl*X/4
                    # final contradiction: -5X + 0.9*log m >= 85X when log m >= 100X
                    good_misc &= -5*X+0.9*100*X >= 85*X*(1-1e-12)   # equality case
check("(pr:detours) and rectangle constants with exact geometry", good_det)
check("lem:thresholds: C_s, geometry, c0, t, e_gap, L_c, B-lower bounds < R^15, leakage coefficient <= R^10", good_thr)
check("coupon log-sum, rank-cut arithmetic (n >= 4), final contradiction arithmetic", good_misc)

# 3. pr:ref equality at ordinate zero: upper bound = lower bound
good = True
for s in [2, 3]:
    for (lmm, lmp, lD) in [(3.0, 5.0, 11.0), (1.0, 2.0, 9.0)]:
        n = 7; G0 = 5.0; lh = 0.01; sA = 1+lh+G0
        upper = 1*n*lmm + lh*n*lD + G0*n*lmp
        lower = sA*n*lD - n*(lD-lmm) - G0*n*(lD-lmp)
        good &= abs(upper-lower) < 1e-9
check("(pr:ref) wire bound equals lower bound at ordinate zero", good)

# 4. error grouping: Y-Y_* bound vs P_id, and the excess in Lemma pr:errors
good = True
for (lmm, lmp, lD, lb, ldV, lr, ld) in [(3, 5, 11, 2, 4, 9, 6), (1, 2, 30, 7, 9, 40, 35)]:
    n = 5; G0 = 4.0; lh = 0.01; AL = 1.0001; MT = 4.0002; sA = 1+lh+G0
    Pref = AL*n*lmm + lh*n*lD + MT*n*lmp + MT*ld; Pid = Pref + sA*n*lb
    tot = n*lb + G0*n*ldV + AL*n*lmm + MT*n*lmp + MT*lr + lh*n*(lD+lb)
    good &= abs(tot - (Pid + G0*n*(ldV-lb) + MT*(lr-ld))) < 1e-9
check("Lemma pr:errors: moved-index cost adds to P_id + G0 n log(dV/b) + |MT0| log(r/d)", good)

print("ALL PASS" if ok else "SOME FAIL")
