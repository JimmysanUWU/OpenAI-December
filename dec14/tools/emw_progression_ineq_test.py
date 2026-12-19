#!/usr/bin/env python3
"""Proves-too-much test of EMW Theorem A:progression (eq. A:primitive), an
unconditional inequality for all coprime N > D > 0, on the most extreme data
we have: every pair from the paper's step-one and step-two tables (n and n+d
powerful, up to ~2^114) used as N = n or N = n + d with D = d, plus all
N < 2*10^6, D <= 6, and powers N = p^k with D <= 50, p^k < 10^15.
Factorizations by PARI (cypari2).  Reports the smallest margin RHS - LHS
for both quadratic intervals; any negative margin refutes the theorem."""
import json, sys
from math import log, sqrt, gcd
import cypari2
pari = cypari2.Pari(); pari.allocatemem(2*10**9)
s_ = 2/sqrt(3)
def consts(b, Cs):
    R = 8*b/3 - 1/b; Y = 2 - 2/b
    return dict(R=R, Y=Y, A=Y - R/6, C=Cs)
bs = 1 + sqrt(5/8)
K = {'sqrt3': consts(sqrt(3), (12.823642, 15.625, 14.22431, 13.1952, 13.3491)),
     'b*': consts(bs, (13.436237, 16.35881, 14.89752, 13.8339, 13.9872))}
A0 = K['sqrt3']['A']
def fac(n):
    if n == 1: return {}
    f = pari.factor(n)
    return {int(p): int(e) for p, e in zip(f[0], f[1])}
def P(f): 
    r = 1
    for p, e in f.items():
        if e == 1: r *= p
    return r
def logWstar_over_N(f):
    s = 0.0
    for p, e in f.items():
        if e >= 3: s += (3.09 + 1.801*(e-3)) * log(p)
    return s
def margin(N, D, fN=None, fm=None, fp=None):
    fN = fN or fac(N); fm = fm or fac(N-D); fp = fp or fac(N+D)
    prod = dict(fm)
    for p, e in fp.items(): prod[p] = prod.get(p, 0) + e
    v2 = fN.get(2, 0)
    out = {}
    for k, c in K.items():
        col = 0 if D % 2 == 0 else 1 + min(v2, 3)
        lhs = c['A']*log(N) + A0*logWstar_over_N(fN)
        rhs = c['C'][col] + c['Y']*log(P(fN)) + c['R']/2*log(P(prod)) + 5*c['R']/6*log(D)
        out[k] = rhs - lhs
    return out
worst = {k: (1e9, None) for k in K}
def upd(m, tag):
    for k, v in m.items():
        if v < worst[k][0]: worst[k] = (v, tag)
base = '/home/claude/EMW/verification/computations/'
rows = [l.rstrip('\n').split('\t') for l in open(base + 'verify/pairs.tsv')][1:]
cnt = 0
for r in rows:
    n = int(r[0])
    upd(margin(n, 1), ('step1 N=n', n)); upd(margin(n+1, 1), ('step1 N=n+1', n)); cnt += 2
for b, n, y, d, p in json.load(open(base + 'step2/pairs.json'))['pairs']:
    upd(margin(n, 2), ('step2 N=n', n)); upd(margin(n+2, 2), ('step2 N=n+2', n)); cnt += 2
print("table points", cnt, {k: (round(v[0], 3), v[1]) for k, v in worst.items()})
# small range sweep using a sieve of factorizations
LIM = 2*10**6 + 10
spf = list(range(LIM))
for i in range(2, int(LIM**.5)+1):
    if spf[i] == i:
        for j in range(i*i, LIM, i):
            if spf[j] == j: spf[j] = i
def sf(n):
    f = {}
    while n > 1:
        p = spf[n]; f[p] = f.get(p, 0) + 1; n //= p
    return f
for N in range(3, 2*10**6):
    fN = sf(N)
    for D in range(1, 7):
        if D >= N or gcd(N, D) != 1: continue
        upd(margin(N, D, fN, sf(N-D), sf(N+D)), ('small', N, D)); cnt += 1
print("after small sweep", cnt, {k: (round(v[0], 3), v[1]) for k, v in worst.items()})
# high powers
for k_ in range(3, 50):
    p = 2
    while p**k_ < 10**15:
        N = p**k_
        for D in range(1, 51):
            if gcd(N, D) == 1 and D < N:
                upd(margin(N, D), ('power', p, k_, D)); cnt += 1
        p = int(pari.nextprime(p+1))
print("after powers", cnt, {k: (round(v[0], 3), v[1]) for k, v in worst.items()})
print("RESULT:", "CONSISTENT (no counterexample)" if min(v[0] for v in worst.values()) > 0 else "COUNTEREXAMPLE")
