#!/usr/bin/env python3
"""Exhaustive test of the matching inside S3 Theorem 28.2 (packing a family of idempotents).

Walk: +(N-M) for a success, -M for a failure, minimum r (start included), endpoint >= r+M.
For h=r..r+M-1 flip the last rise from <=h to >h, colour h mod N.
Checks: edges of one colour are vertex-disjoint (hence Q is multiplicative, U U^t = Q(b)),
the target and colour determine h, and each source gets exactly M edges (U^t U = E I_M).
Control: colouring by h mod (N-1) must fail."""
from itertools import product
def run(n, N, M, mod):
    used = {}; sources = 0; bad = 0
    for pat in product((0, 1), repeat=n):
        H = [0]
        for b in pat: H.append(H[-1]+(N-M if b else -M))
        r = min(H)
        if H[-1] < r+M: continue
        sources += 1
        for h in range(r, r+M):
            z = max(i for i in range(n) if H[i] <= h < H[i+1])
            assert pat[z] == 1 and all(x > h for x in H[z+1:])
            tgt = pat[:z]+(0,)+pat[z+1:]
            K = [0]
            for b in tgt: K.append(K[-1]+(N-M if b else -M))
            if mod == N:
                r2 = min(K)
                assert r2+M <= h <= r2+N-1
                assert z == min(i for i in range(n) if K[i+1] <= h-M)
            for v in (pat, tgt):
                if used.setdefault((h % mod, v), (pat, tgt)) != (pat, tgt): bad += 1
    return sources, bad
for N, M in [(2,1),(3,1),(4,1),(3,2),(5,2),(5,3),(7,4)]:
    out = [run(n, N, M, N) for n in range(1, 14)]
    ctl = sum(run(n, N, M, N-1)[1] for n in range(1, 10)) if N > 2 else None
    print((N, M), 'sources tested', sum(s for s, _ in out), 'colour clashes', sum(b for _, b in out), '| control clashes', ctl)
    assert not any(b for _, b in out) and ctl != 0
print('PASS')
