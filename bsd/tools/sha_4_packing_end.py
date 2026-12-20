#!/usr/bin/env python3
"""Round 103: Sha §§4.4-4.5 (packing theorem): Lemma 4.22's coupling algebra, the deduction of Thm 4.4 from
Lemma 4.19 (final arithmetic), the probe-averaging variance bound, and §4.5's scalar identity and dithered
rounding."""
import math, random, sys
random.seed(103)
ok = True
def check(c, msg):
    global ok
    print(("PASS " if c else "FAIL ") + msg); ok = ok and c
# Lemma 4.22: rho_ij from b_i b_j, sum_j rho_ij = nu_i/N, 2 b_i b_j = (b_i + b_j)^2 - b_i^2 - b_j^2;
# along a chain, the sum over intervals of Delta nu0 * phi(b) increases under refinement (Jensen, convex phi)
good = True
for trial in range(300):
    N = random.randrange(2, 6); K = random.randrange(2, 6)
    # a chain with K intervals; masses Delta nu_i on each interval with sum_i Delta nu_i / N = Delta nu_0
    dnu = [[random.random() for _ in range(N)] for _ in range(K)]
    d0 = [sum(row)/N for row in dnu]
    b = [[x/(N*d) for x in row] for row, d in zip(dnu, d0)]
    good &= all(abs(sum(bi) - 1) < 1e-12 for bi in b)
    for i in range(N):
        for j in range(N):
            lhs = sum(d*bi[i]*bi[j] for d, bi in zip(d0, b))
            rhs = .5*sum(d*((bi[i] + bi[j])**2 - bi[i]**2 - bi[j]**2) for d, bi in zip(d0, b)) if i != j else lhs
            good &= abs(lhs - rhs) < 1e-12
        good &= abs(sum(sum(d*bi[i]*bi[j] for d, bi in zip(d0, b)) for j in range(N)) - sum(row[i] for row in dnu)/N) < 1e-12
    # refinement: merging two intervals decreases sum d phi(b) for phi = sum b^2
    phi = lambda v: sum(x*x for x in v)
    merged_d = d0[0] + d0[1]
    merged_b = [(d0[0]*b[0][i] + d0[1]*b[1][i])/merged_d for i in range(N)]
    good &= merged_d*phi(merged_b) <= d0[0]*phi(b[0]) + d0[1]*phi(b[1]) + 1e-12
check(good, "Lemma 4.22: the b_i b_j valuations have marginals nu_i/N, the off-diagonal ones are differences of convex "
      "tests, and refinement increases the convex sums (Jensen) (300 random chains)")
# probe averaging: |n^-1 sum D_k^2 - d^2| has standard deviation <= 4 M^2 / sqrt(n) for |D_k| <= 2M
for n in (10, 1000):
    M = 1.0
    devs = []
    for rep in range(400):
        Ds = [random.uniform(-2*M, 2*M) for _ in range(n)]
        devs.append(sum(D*D for D in Ds)/n - (4*M*M/3))
    sd = math.sqrt(sum(x*x for x in devs)/len(devs))
    check(sd <= 4*M*M/math.sqrt(n), f"probe averaging, n = {n}: sd of the empirical mean of D^2 = {sd:.4f} <= 4M^2/sqrt(n)")
# final arithmetic of Thm 4.4: min d_ij <= 2 P^-375/sqrt(a) + 2 theta (1 + r/P) max d_i0 + 2 P^-20000 with
# a >= P^-2, max d_i0 <= 1 + 2 P^-10000, theta = (1 + 3/P) H/log N, H/log N >= P^-106
good = True
for P in (1e3, 1e5, 1e8):
    for logx in (-106*math.log(P), math.log(1e-5), math.log(.3), math.log((1 - 1/P)/(1 + 3/P))):
        x = math.exp(logx) if logx > -700 else 0.0
        th = (1 + 3/P)*x; r = 1 - th
        bound_over_x = 2*(1 + 3/P)*(1 + r/P)*(1 + 2*math.exp(max(-700, -10000*math.log(P))))
        extra = 2*math.exp(-374*math.log(P) - logx) + 2*math.exp(max(-700, -20000*math.log(P) - logx))
        good &= bound_over_x + extra <= 2 + 10/P
check(good, "Thm 4.4 from Lemma 4.19: 2P^-375/sqrt(a) + 2(1 - r lambda) max d_i0 + 2P^-20000 <= (2 + 10/P) H/log N for "
      "all admissible H/log N >= P^-106 (P = 1e3, 1e5, 1e8)")
# §4.5 scalar identity with r + theta = 1
good = True
for trial in range(2000):
    x, y, z = (random.uniform(-3, 3) for _ in range(3)); th = random.uniform(.01, .99); r = 1 - th
    lhs = (x - z)**2/(2*r) + (y - z)**2/(2*th)
    rhs = (x - y)**2/2 + (z - th*x - r*y)**2/(2*r*th)
    good &= abs(lhs - rhs) < 1e-9*(1 + abs(lhs))
check(good, "§4.5: (x-z)^2/(2r) + (y-z)^2/(2 theta) = (x-y)^2/2 + (z - theta x - r y)^2/(2 r theta) (2000 cases)")
# dithered rounding: x -> s delta floor(x/(s delta) + u), u uniform: mean error zero, |error| <= s delta
good = True
for trial in range(200):
    x = random.uniform(-5, 5); q = random.choice((.1, .01, .003))
    us = [(k + .5)/4000 for k in range(4000)]
    errs = [q*math.floor(x/q + u) - x for u in us]
    good &= abs(sum(errs)/len(errs)) < 1e-3*q and max(abs(e) for e in errs) <= q + 1e-12
check(good, "dithered rounding: each score's mean error over u is zero and the error is at most s delta")
# delta^2 / min(r, theta)^2 < delta with delta = P^-2000, min(r, theta) >= P^-106
for lP in (5.0, 20.0):
    check(-4000*lP + 212*lP < -2000*lP, f"log P = {lP}: delta^2/min(r, theta)^2 <= P^(-4000+212) < delta = P^-2000")
print("ALL PASS" if ok else "SOME FAIL"); sys.exit(0 if ok else 1)
