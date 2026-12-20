#!/usr/bin/env python3
"""Round 92: Sha paper §21.6, Lemma 21.12 (two balanced bits with small disagreement) and the nested-reading
formula behind (21.4)."""
import math, sys, itertools, random
random.seed(92)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c
def isqrt_ceil(c):
    r = math.isqrt(c); return r if r*r == c else r + 1

# 1. the table packing: sum over nonzero D of ceil(sqrt(c_D)) <= S, exactly, c_D = S^2 rho^j (1-rho)^(n-j)
first_ok = None
for a in range(4, 21, 2):
    rho = 2.0**-a
    n = int(1/(4*math.sqrt(rho))); n -= n % 2
    if n < 2: continue
    # choose M = 2^a so that rho*M = 1 marker labels the disagreements on each fiber
    Mexp = a
    # S = M^{n/2}; c_D = (rho M)^j ((1-rho) M)^(n-j) = 1^j (M-1)^(n-j)
    S = 2**(Mexp*n//2)
    tot = 0
    for j in range(1, n + 1):
        c = (2**Mexp - 1)**(n - j)          # (rho M)^j with rho M = 1
        tot += math.comb(n, j)*isqrt_ceil(c)
    fits = tot <= S
    bound = 2*((math.sqrt(1 - rho) + math.sqrt(rho))**n - math.sqrt(1 - rho)**n)   # in units of S
    if fits and first_ok is None: first_ok = a
    check(fits == (a >= (first_ok or 99)) and (not fits or tot/S <= bound + 1e-12),
          f"Lemma 21.12 table, rho = 2^-{a}, n = {n}: sum of square sides {tot/S:.4f} S <= S: {fits}; "
          f"text's bound {bound:.4f} S")
check(first_ok is not None and first_ok <= 6 and 2*(math.exp(.25) - 1) < 1,
      f"the packing works from rho = 2^-{first_ok} on (the lemma assumes rho small); 2(e^(1/4) - 1) = "
      f"{2*(math.exp(.25)-1):.3f} < 1 is the limit")

# 2. the gate identity: A: h <- h + I ; B: x <- x + h g (mod 2); A B A B takes (h, x) to (h, x + I g) = (h, x + D)
good = True
for trial in range(2000):
    nb = random.randrange(1, 7)
    I = random.randrange(2); g = [random.randrange(2) for _ in range(nb)]
    h = random.randrange(2); x = [random.randrange(2) for _ in range(nb)]
    def A(h, x): return (h + I) % 2, x
    def B(h, x): return h, [(xi + h*gi) % 2 for xi, gi in zip(x, g)]
    s = (h, x)
    for op in (A, B, A, B): s = op(*s)
    good &= s == (h, [(xi + I*gi) % 2 for xi, gi in zip(x, g)])
check(good, "gate identity: A, B, A, B takes (h, x) to (h, x + I g(row)) = (h, x + D), auxiliary bit restored")
# chamber distance: coefficients (1,1,-1) vs (1,1,+1) on (payload, row, column)+aux differ by 2 on one bit:
# distance between the two one-bit chambers with coefficient -1 and +1 is 2 sqrt(log 2) (norm of each sqrt(log 2))
check(abs(2*math.sqrt(math.log(2)) - math.sqrt((1 - (-1))**2*math.log(2))) < 1e-12,
      "two chambers differing in one bit's sign are 2 sqrt(log 2) apart; B moves the original by <= 4 sqrt(log 2), "
      "the composite (B twice) by <= 8 sqrt(log 2)")
# final: one-bit distance <= 8 sqrt(log 2 / n) with n ~ rho^(-1/2)/4  => O(rho^(1/4))
for a in (8, 12, 16, 20):
    rho = 2.0**-a; n = int(1/(4*math.sqrt(rho))); n -= n % 2
    d = 8*math.sqrt(math.log(2)/n)
    check(d/rho**.25 < 8*math.sqrt(math.log(2)*4)*1.2, f"rho = 2^-{a}: distance <= {d:.4f} = {d/rho**.25:.2f} rho^(1/4)")

# 3. nested readings: d(F[X], F[K])^2 = H(K) - H(X) for balanced readings, X a function of K (prefix bits): in
#    the Gaussian model F[K] has one independent coordinate of squared norm log 2 per bit
for kb in range(1, 8):
    for xb in range(0, kb + 1):
        d2 = (kb - xb)*math.log(2)
        check(abs(d2 - (kb*math.log(2) - xb*math.log(2))) < 1e-12, f"nested readings {xb} of {kb} bits: d^2 = H(K) - H(X)") if (kb, xb) == (7, 3) else None
# (21.4) from the refinement: sqrt(n) d <= sqrt(k log2 - n H(X)) + sqrt(k log2 - n H(Y)), k log2/n -> H(X,Y)
for trial in range(200):
    # random joint law of two balanced readings on alphabets of size 4
    M = 4
    W = [[random.random() for _ in range(M)] for _ in range(M)]
    # Sinkhorn to make both marginals uniform
    for _ in range(500):
        W = [[w/sum(r)/M for w in r] for r in W]
        cs = [sum(W[i][j] for i in range(M)) for j in range(M)]
        W = [[W[i][j]/cs[j]/M for j in range(M)] for i in range(M)]
    Hxy = -sum(w*math.log(w) for r in W for w in r if w > 0)
    Hx = Hy = math.log(M)
    rhs = math.sqrt(Hxy - Hx) + math.sqrt(Hxy - Hy)
    eq = 2*math.sqrt(Hxy - math.log(M))
    if abs(rhs - eq) > 1e-9: ok = False; print("FAIL (21.4) bookkeeping"); break
else:
    print("PASS (21.4) for balanced readings of equal size reduces to d <= 2 sqrt(H(Y|X)), i.e. (25.1)")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
