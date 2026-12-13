"""Checks for Vojta sections 6-7 (auxiliary polynomials, gluing, probes, certificate).
Self-written; standard library only; reads nothing from the release.
Run: python3 -I tools/vojta_aux_check.py"""
import math, random, fractions
R = random.Random(2026)
F = fractions.Fraction
ok = True
def rep(name, cond):
    global ok
    ok &= bool(cond)
    print(f"{name}: {'True' if cond else 'FALSE'}")

# 1. Variance of Z_i for uniform barycentric coordinates (aux:auxiliary, counting)
def var_exact(m, sp):
    a0 = m*sp + 1
    u = sum(F(1, j) for j in range(1, sp+1)); L = F(a0)/u
    # E t_a t_b = L^2 (1+delta)/(a0(a0+1))
    E2 = sum(F(1, j*k) * L*L*(1 + (j == k)) / (a0*(a0+1)) for j in range(1, sp+1) for k in range(1, sp+1))
    return E2 - 1, u, a0
allv = True
for m in (2, 4, 6):
    for sp in (1, 2, 5, 12):
        v, u, a0 = var_exact(m, sp)
        formula = (a0*sum(F(1, j*j) for j in range(1, sp+1)) - u*u)/((a0+1)*u*u)
        allv &= (v == formula) and (v < 2/(u*u)) and v >= 0
rep("variance formula exact and < 2/u^2 (m=2,4,6; s'=1..12)", allv)
# Monte Carlo of E Z = 1 and Var for m=2, s'=3
m, sp = 2, 3; a0 = m*sp+1; u = sum(1/j for j in range(1, sp+1)); L = a0/u
zs = []
for _ in range(200000):
    e = [R.expovariate(1) for _ in range(a0)]; S = sum(e)
    zs.append(sum(L*e[j-1]/S/j for j in range(1, sp+1)))
mu = sum(zs)/len(zs); vv = sum((z-mu)**2 for z in zs)/len(zs)
rep(f"Monte Carlo E Z={mu:.4f}, Var={vv:.4f} vs exact {float(var_exact(2,3)[0]):.4f}",
    abs(mu-1) < 0.01 and abs(vv-float(var_exact(2, 3)[0])) < 0.01)

# 2. Rounding (aux:rounding) on random contact patterns
good = True
for _ in range(200000):
    r = R.randint(1, 5); E = R.randint(1, 8)
    v = [R.choice([0, 0, 1, 2, R.randint(0, 300)]) for _ in range(r)]
    if max(v) == 0: continue
    a = max(1, max(v)//E); e = [vi//a for vi in v]
    err = sum(v) - 1 - a*(sum(e)-1)
    good &= 0 <= err <= (r+1)*max(v)/E + 1e-12 and max(e) <= 2*E and sum(e) >= 1 \
            and all(a*ei <= vi for ei, vi in zip(e, v)) and (a > 1 or err == 0)
rep("rounding: 0 <= error <= (r+1)max v/E, e_i <= 2E, sum e >= 1, a e_i <= v_i", good)

# 3. Transference constant (2^l/vol B^l)^2 <= l^l
good = True
for l in range(1, 400):
    logvol = (l/2)*math.log(math.pi) - math.lgamma(l/2+1)
    good &= 2*(l*math.log(2) - logvol) <= l*math.log(l) + 1e-9
rep("Minkowski product constant (2^l/vol B)^2 <= l^l for l<400", good)

# 4. Witt vector identities via ghost components, exact over Z
def ghost(a, p):
    return [sum(p**i * a[i]**(p**(k-i)) for i in range(k+1)) for k in range(len(a))]
def unghost(w, p):
    c = []
    for k in range(len(w)):
        t = w[k] - sum(p**i * c[i]**(p**(k-i)) for i in range(k))
        assert t % p**k == 0
        c.append(t//p**k)
    return c
def wadd(a, b, p): return unghost([x+y for x, y in zip(ghost(a, p), ghost(b, p))], p)
def wmul(a, b, p): return unghost([x*y for x, y in zip(ghost(a, p), ghost(b, p))], p)
def wneg(a, p): return unghost([-x for x in ghost(a, p)], p)
def scal(a, lam, p): return [lam**(p**i)*a[i] for i in range(len(a))]
good_h = good_b = good_t = good_n = True
for p in (2, 3, 5):
    s = 3 if p < 5 else 2
    for _ in range(60):
        x = [R.randint(-9, 9) for _ in range(s)]; y = [R.randint(-9, 9) for _ in range(s)]
        lam, mu = R.randint(-5, 5), R.randint(-5, 5)
        S = wadd(x, y, p); Sl = wadd(scal(x, lam, p), scal(y, lam, p), p)
        good_h &= Sl == scal(S, lam, p)
        Pm = wmul(x, y, p); Pl = wmul(scal(x, lam, p), scal(y, mu, p), p)
        good_b &= Pl == [lam**(p**j)*mu**(p**j)*Pm[j] for j in range(s)]
        g = R.randint(-9, 9); Tg = [g] + [0]*(s-1)
        good_t &= wmul(Tg, x, p) == scal(x, g, p)
        N = [0] + [R.randint(-9, 9) for _ in range(s-1)]
        Np = N
        for _ in range(s-1): Np = wmul(Np, N, p)
        good_n &= all(c % p == 0 for c in Np)
rep("slot j of a sum is homogeneous of degree p^j", good_h)
rep("slot j of a product is bihomogeneous of degree p^j", good_b)
rep("Teichmuller [g] scales slot j by g^(p^j)", good_t)
rep("N^s = 0 mod p for N with base slot 0", good_n)

# 4e. index claim: slot j of U(z+Xi)-U(z) has index >= p^j in Xi (mod p).
# Polynomials in lam with integer coefficients; Xi scaled by Teichmuller [lam].
def padd(a, b):
    n = max(len(a), len(b)); return [(a[i] if i < len(a) else 0)+(b[i] if i < len(b) else 0) for i in range(n)]
def pmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): r[i+j] += x*y
    return r
def ppow(a, e):
    r = [1]
    for _ in range(e): r = pmul(r, a)
    return r
def psc(a, c): return [c*x for x in a]
def pghost(a, p):
    out = []
    for k in range(len(a)):
        acc = [0]
        for i in range(k+1): acc = padd(acc, psc(ppow(a[i], p**(k-i)), p**i))
        out.append(acc)
    return out
def punghost(w, p):
    c = []
    for k in range(len(w)):
        t = w[k]
        for i in range(k): t = padd(t, psc(ppow(c[i], p**(k-i)), -p**i))
        assert all(x % p**k == 0 for x in t)
        c.append([x//p**k for x in t])
    return c
def pw(op, a, b, p):
    ga, gb = pghost(a, p), pghost(b, p)
    return punghost([op(x, y) for x, y in zip(ga, gb)], p)
good = True; attained = set()
for p in (2, 3):
    s = 3
    for trial in range(12):
        z = [[R.randint(-6, 6)] for _ in range(s)]
        Xi = [[0]*(p**i) + [R.randint(-6, 6)] for i in range(s)]   # [lam]*Xi
        c3 = [[3]] + [[0]]*(s-1)
        def U(v):  # U(v) = v^2 + 3 v  (a ring polynomial of degree 2)
            return pw(padd, pw(pmul, v, v, p), pw(pmul, c3, v, p), p)
        zX = pw(padd, z, Xi, p)
        neg = punghost([psc(g, -1) for g in pghost(U(z), p)], p)
        diff = pw(padd, U(zX), neg, p)
        for j in range(s):
            low = [x % p for x in diff[j][:p**j]]
            good &= all(x == 0 for x in low)
            if len(diff[j]) > p**j and diff[j][p**j] % p: attained.add((p, j))
rep("slot j of the Witt difference U(z+Xi)-U(z) has index >= p^j (p=2,3, s=3)", good)
rep("control: the bound p^j is attained for every slot (so the test can fail)", len(attained) == 6)

# 5. Taylor recentering (probes:translation) and the truncation error divisibility
good = True
for _ in range(300):
    ell, s = R.choice([3, 5, 7]), R.randint(1, 3)
    deg = R.randint(3, 9); J = R.randint(2, deg); j0 = J//2
    coef = {(i, k): R.randint(-20, 20) for i in range(deg+1) for k in range(deg+1-i)}
    zs = (R.randint(-50, 50), R.randint(-50, 50))
    zl = (zs[0]+ell**s*R.randint(-30, 30), zs[1]+ell**s*R.randint(-30, 30))
    def taylor(c, z):  # coefficients of u^R of F(z+u)
        out = {}
        for (i, k), a in c.items():
            for r1 in range(i+1):
                for r2 in range(k+1):
                    out[(r1, r2)] = out.get((r1, r2), 0) + a*math.comb(i, r1)*math.comb(k, r2)*z[0]**(i-r1)*z[1]**(k-r2)
        return out
    cl, cs = taylor(coef, zl), taylor(coef, zs)
    d = (zs[0]-zl[0], zs[1]-zl[1])
    for al in [(a, b) for a in range(j0+1) for b in range(j0+1-a)]:
        full = sum(c*math.comb(Rr[0], al[0])*math.comb(Rr[1], al[1])*d[0]**(Rr[0]-al[0])*d[1]**(Rr[1]-al[1])
                   for Rr, c in cl.items() if Rr[0] >= al[0] and Rr[1] >= al[1])
        trunc = sum(c*math.comb(Rr[0], al[0])*math.comb(Rr[1], al[1])*d[0]**(Rr[0]-al[0])*d[1]**(Rr[1]-al[1])
                    for Rr, c in cl.items() if Rr[0] >= al[0] and Rr[1] >= al[1] and sum(Rr) <= J)
        good &= full == cs.get(al, 0) and (full-trunc) % ell**(s*(J+1-j0)) == 0
rep("Taylor recentering exact; truncation error divisible by ell^(s(J+1-j0))", good)

# 6. Amplification: F_b^T - Phi_a divisible by (F_b-F_a)^(k+1), Phi_a(target)=F_a^T when F_a=F_b
good = True
for _ in range(2000):
    Fa, Fb = R.randint(-50, 50), R.randint(-50, 50); T = R.randint(2, 30); k = R.randint(0, T-1)
    Phi_a = sum(math.comb(T, j)*Fa**(T-j)*(Fb-Fa)**j for j in range(k+1))
    D = (Fb-Fa)**(k+1)
    good &= (Fb**T-Phi_a) == 0 if D == 0 else (Fb**T-Phi_a) % D == 0
rep("amplification: Phi_b - Phi_a divisible by (F_b-F_a)^(2 rho T + 1)", good)

# 7. Section 7 parameter chain: choose constants as the paper does and check every inequality
good = True
for _ in range(20000):
    D0 = F(R.randint(1, 400), R.randint(1, 40)); C = math.floor(D0)+3 + R.randint(0, 5)
    delta = min(F(R.randint(1, 100), 100), D0/2)
    da = D0 - delta/2 + (delta/2)*F(R.randint(0, 99), 100)   # D0 - delta/2 <= da < D0
    Dl = D0 - da
    rho = min(F(1, 5), delta/(5*C), Dl/(13*D0)); zeta = min(F(1), Dl/(5*(C+1)))
    K = math.ceil(5/Dl) + 1
    c1 = 2*rho*C < delta/2 and 3*rho*D0 < Dl/4 and (C+1)*zeta < Dl/4 and F(1, K) < Dl/4
    sav = (da + F(1, K) - (1-3*rho)*D0)/(C+1)
    amp = D0 - delta + 2*rho*C < da          # degree bound for Phi_a
    good &= c1 and sav < -zeta and amp and C > D0+2
rep("section 7 parameter chain: saving < -zeta, Phi_a degree bound, C > D0+2", good)

print("ALL PASS" if ok else "SOME FAILED")
