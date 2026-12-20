"""Round 48: BSD Ch. 12 (and its preview in the introduction, L481, L26233): H (x)_R H^op = M_4(R), so a real space with
commuting left and right quaternion actions splits into four isometric summands; the projection onto the first is
z -> (z - i z i - j z j - (ij) z (ij))/4 = Re z on H. Checks: the 16 maps L_a R_b (a, b in {1,i,j,k}) are linearly
independent in End(R^4) (so they span M_4(R)); the projection formula; on H^n with left and right actions the four
diagonal matrix units give four isometric summands of real dimension n each, the first being R^n (real parts).
"""
import numpy as np, itertools
def qmul(p, q):
    a1, b1, c1, d1 = p; a2, b2, c2, d2 = q
    return np.array([a1*a2 - b1*b2 - c1*c2 - d1*d2, a1*b2 + b1*a2 + c1*d2 - d1*c2,
                     a1*c2 - b1*d2 + c1*a2 + d1*b2, a1*d2 + b1*c2 - c1*b2 + d1*a2])
E = np.eye(4); one, i, j, k = E
units = [one, i, j, k]
def L(a): return np.column_stack([qmul(a, e) for e in E])
def R(b): return np.column_stack([qmul(e, b) for e in E])
ok = True
maps = [L(a) @ R(b) for a in units for b in units]
M = np.array([m.reshape(-1) for m in maps])
ok &= np.linalg.matrix_rank(M) == 16
ok &= all(np.allclose(L(a) @ R(b), R(b) @ L(a)) for a in units for b in units)
print("16 maps L_a R_b commute pairwise across sides and are linearly independent: H (x) H^op = M_4(R)")
rng = np.random.default_rng(48)
for _ in range(100):
    z = rng.normal(size=4)
    proj = (z - qmul(qmul(i, z), i) - qmul(qmul(j, z), j) - qmul(qmul(k, z), k)) / 4
    ok &= np.allclose(proj, [z[0], 0, 0, 0])
print("(z - izi - jzj - (ij)z(ij))/4 = Re z on 100 random quaternions")
# the projection is L-and-R equivariant combination: P = (1/4) sum_u ubar . u (conjugation average); check P^2 = P, rank 1 on H
P = (np.eye(4) - L(i) @ R(i) - L(j) @ R(j) - L(k) @ R(k)) / 4
ok &= np.allclose(P @ P, P) and np.linalg.matrix_rank(P) == 1
# four summands: e_uu = L(u) P L(u)^{-1}-type idempotents; on H^n each has rank n
n = 3
Pn = np.kron(np.eye(n), P)
idem = []
for u in units:
    Lu = np.kron(np.eye(n), L(u)); idem.append(Lu @ Pn @ Lu.T)
ok &= np.allclose(sum(idem), np.eye(4 * n))
ok &= all(np.linalg.matrix_rank(e) == n for e in idem)
ok &= all(np.allclose(idem[a] @ idem[b], 0) for a in range(4) for b in range(4) if a != b)
print(f"on H^{n}: four orthogonal idempotents L_u P L_u^T, each of rank {n}, summing to the identity (isometric via L_u)")
print("PASS" if ok else "FAIL")
