"""Round 38: the representation theory inside RH Thm 11.17's passage from Lemma 11.15 to (11.12).

For G = SU(2) (non-CM) and G = Pin(2) = T u Tj (CM), on Sym^m(C^2):
 (a) dim of G-invariants is e_m: 0 for SU(2) (m > 0); for Pin(2), 1 iff 4 | m;
 (b) j acts on the middle monomial x^r y^r (m = 2r) by (-1)^r, so m = 2 mod 4 gives a mean-zero line whose
     L-function is L(s, eps_K) (needs GRH for a quadratic Dirichlet L-function: consistent with the ERH paper);
 (c) sum over real and imaginary parts u of the matrix entries of U (complement of invariants, orthonormal basis):
     sum_u int u(g) u(g a) dg = Re tr U(a)  [the paper writes the integrand pointwise via sum_u u(g)u(ga) = Re tr U(g)^*U(ga)];
 (d) Re tr Sym^m at h^j with eigenvalues e^{+-i theta} is b_m(p^j) = sum_k cos((m-2k) j theta).
"""
import numpy as np, itertools, math
rng = np.random.default_rng(38)
def sym_rep(g, m):
    # action on homogeneous polys of degree m in (x, y): (g.f)(x,y) = f((x,y) g); basis x^{m-k} y^k, unitary after scaling
    a, b = g[0, 0], g[0, 1]; c, d = g[1, 0], g[1, 1]
    M = np.zeros((m + 1, m + 1), dtype=complex)
    for k in range(m + 1):
        # (a x + c y)^{m-k} (b x + d y)^k
        p1 = np.polynomial.polynomial.polypow([c, a], m - k) if m - k > 0 else np.array([1.0 + 0j])  # coeffs in t = x/y? use direct expansion
        coeff = np.zeros(m + 1, dtype=complex)
        for i in range(m - k + 1):
            for l in range(k + 1):
                coeff[i + l] += math.comb(m - k, i) * a ** i * c ** (m - k - i) * math.comb(k, l) * b ** l * d ** (k - l)
        # coeff[e] multiplies x^e y^{m-e}; basis index k' = m - e
        for e in range(m + 1):
            M[m - e, k] += coeff[e]
    S = np.diag([math.sqrt(math.comb(m, k)) for k in range(m + 1)])
    return np.linalg.inv(S) @ M @ S
def haar_su2(n):
    q = rng.normal(size=(n, 4)); q /= np.linalg.norm(q, axis=1, keepdims=True)
    return [np.array([[x + 1j * y, z + 1j * w], [-z + 1j * w, x - 1j * y]]) for x, y, z, w in q]
J = np.array([[0, 1], [-1, 0]], dtype=complex)
def haar_pin2(n):
    th = rng.uniform(0, 2 * np.pi, n); out = []
    for t in th:
        g = np.diag([np.exp(1j * t), np.exp(-1j * t)])
        out.append(g if rng.random() < 0.5 else g @ J)
    return out
ok = True
for m in range(1, 7):
    for name, sampler in (("SU2", haar_su2), ("Pin2", haar_pin2)):
        gs = sampler(4000)
        P = sum(sym_rep(g, m) for g in gs) / len(gs)       # ~ projection onto invariants
        inv = int(round(np.real(np.trace(P))))
        em = 0 if name == "SU2" else (1 if m % 4 == 0 else 0)
        ok &= inv == em
        # unitarity check
        g0 = gs[0]; R = sym_rep(g0, m); ok &= np.allclose(R.conj().T @ R, np.eye(m + 1), atol=1e-9)
        # (c) Peter-Weyl correlation identity on the complement of invariants, by exact orthonormal basis
        w, V = np.linalg.eigh((P + P.conj().T) / 2)
        Q = V[:, w < 0.5]                                   # complement basis
        a = sampler(1)[0]
        lhs = 0.0
        for g in gs[:1500]:
            Ug = Q.conj().T @ sym_rep(g, m) @ Q; Uga = Q.conj().T @ sym_rep(g @ a, m) @ Q
            lhs += np.real(np.sum(np.conj(Ug) * Uga))     # sum over entries of Re(conj(u) u'), = sum over Re/Im parts
        lhs /= 1500
        rhs = np.real(np.trace(Q.conj().T @ sym_rep(a, m) @ Q))
        dimU = Q.shape[1]
        ok &= abs(lhs - rhs) < 0.15 * max(1, dimU)
        print(f"m={m} {name}: invariants {inv} (e_m={em}), Peter-Weyl lhs {lhs:+.3f} vs Re tr U(a) {rhs:+.3f}")
    if m % 2 == 0:
        r = m // 2; Rj = sym_rep(J, m)
        mid = Rj[r, r]
        ok &= abs(mid - (-1) ** r) < 1e-9
        print(f"   j on middle monomial x^{r}y^{r}: {mid.real:+.0f} = (-1)^{r}")
# (d) trace at eigenvalues e^{+-i theta}
for m in range(1, 7):
    for th in rng.uniform(0, np.pi, 5):
        for j in (1, 2, 3):
            g = np.diag([np.exp(1j * th), np.exp(-1j * th)])
            tr = np.real(np.trace(sym_rep(np.linalg.matrix_power(g, j), m)))
            ok &= abs(tr - sum(math.cos((m - 2 * k) * j * th) for k in range(m + 1))) < 1e-9
print("traces b_m(p^j) checked for m <= 6, j <= 3")
print("PASS" if ok else "FAIL")
