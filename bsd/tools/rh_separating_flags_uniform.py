"""Round 34: round 29's obstruction is uniform in the size of the copied object.

Round 29 showed separating flags (RH Def 4.19, (4.16)) cannot exist on D copies of a vector space U with the copy
changes acting by permutations. Here we check that the spectral gap behind it does not depend on dim U, so the same
argument applies internally in ultraproducts of normalized-dimension subspace lattices and in projection lattices of
finite von Neumann algebras (M (x) M_D). Superoperator L(X) = sum_s (X - (s(x)1) X (s(x)1)^T); its gap above the
commutant span{I,J}(x)End(U) is that of L_D alone, for every n = dim U.
"""
import numpy as np
rng = np.random.default_rng(34)
D = 8
perms = [rng.permutation(D) for _ in range(3)]
def pm(p, n):
    S = np.zeros((D, D)); S[p, np.arange(D)] = 1
    return np.kron(S, np.eye(n))
ok = True
gaps = []
for n in (1, 2, 3):
    N = D * n
    Ss = [pm(p, n) for p in perms]
    # superoperator on vec(X): sum_s (I - S (x) S)
    Lop = sum(np.eye(N * N) - np.kron(S, S) for S in Ss)
    Lop = (Lop + Lop.T) / 2
    w = np.sort(np.linalg.eigvalsh(Lop))
    kernel = int(np.sum(w < 1e-9))
    expected_kernel = 2 * n * n          # span{I,J} (x) End(R^n) if action on ordered pairs has 2 orbits
    gap = w[kernel]
    gaps.append(gap)
    print(f"n={n}: kernel dim {kernel} (expected {expected_kernel}), gap {gap:.6f}")
    ok &= kernel == expected_kernel
ok &= max(gaps) - min(gaps) < 1e-8
# control: a single transposition-free cyclic shift alone has a much larger commutant, so no gap argument
S = pm(np.roll(np.arange(D), 1), 1)
w = np.linalg.eigvalsh(np.eye(D * D) - np.kron(S, S) + (np.eye(D * D) - np.kron(S, S)).T)
print("control (one cyclic shift): kernel dim", int(np.sum(np.abs(w) < 1e-9)), "> 2, so near-invariance under it alone does not force a repetition")
ok &= int(np.sum(np.abs(w) < 1e-9)) > 2
print("PASS" if ok else "FAIL")
