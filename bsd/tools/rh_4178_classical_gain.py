"""Round 39: RH (4.178), the transposition lower bound d(P, SP) >= liminf (2/sqrt m)[v(P^m * (SP)^m) - m v(P)],
is vacuous for every classical rank-type volume.

For v(T) = log rank of the center flattening (rows x transverse vs center letters), or any sup over thresholds u of
u + log rank(span of center slices of score >= u), concatenation at the center satisfies v(A * B) <= max(v(A), v(B))
+ log 2, and a row permutation S preserves v. So the bracket in (4.178) is at most log 2 and the right side is 0.
The separating flags therefore need a volume whose gain on concatenated tensor powers grows like sqrt m (the
Gaussian/pressure scale of Sections 4.43-4.47), which no rank functional has. Numerical check on random tensors.
"""
import numpy as np, itertools, math
rng = np.random.default_rng(39)
def flat_rank(T):           # T: rows x transverse x center -> matrix (rows*transverse) x center
    r, t, c = T.shape
    return np.linalg.matrix_rank(T.reshape(r * t, c).astype(float))
def tpow(T, m):
    out = T
    for _ in range(m - 1):
        out = np.einsum('abc,def->adbecf', out, T).reshape(out.shape[0] * T.shape[0], out.shape[1] * T.shape[1], out.shape[2] * T.shape[2])
    return out
def scored_v(T, scores):     # sup_u [u + log rank(slices with score >= u)]
    best = -1e9
    for u in sorted(set(scores)):
        idx = [i for i, s in enumerate(scores) if s >= u]
        rk = np.linalg.matrix_rank(T[:, :, idx].reshape(-1, len(idx)).astype(float))
        if rk > 0: best = max(best, u + math.log(rk))
    return best
ok = True
worst = 0.0
for trial in range(30):
    r, t, c = 3, 2, 2
    P = rng.integers(-2, 3, size=(r, t, c))
    perm = rng.permutation(r); SP = P[perm]
    for m in (1, 2, 3):
        A, B = tpow(P, m), tpow(SP, m)
        cat = np.concatenate([A, B], axis=2)          # concatenation at the center
        gain = math.log(max(flat_rank(cat), 1)) - math.log(max(flat_rank(A), 1))
        worst = max(worst, gain); ok &= gain <= math.log(2) + 1e-12
    # scored version with integer scores on center letters, product scores add
    sc = list(rng.integers(0, 3, size=c))
    for m in (1, 2):
        A, B = tpow(P, m), tpow(SP, m)
        s_m = [sum(x) for x in itertools.product(sc, repeat=m)]
        vA = scored_v(A, s_m); vcat = scored_v(np.concatenate([A, B], axis=2), s_m + s_m)
        ok &= vcat - vA <= math.log(2) + 1e-12
print(f"max gain over 30 random tensors, m <= 3: {worst:.4f} <= log 2 = {math.log(2):.4f}")
print("so (2/sqrt m) * gain -> 0: (4.178) gives d(P, SP) >= 0 only, for rank-type volumes")
print("PASS" if ok else "FAIL")
