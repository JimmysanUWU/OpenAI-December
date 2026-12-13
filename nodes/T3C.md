# T3C. Transport energy and meromorphic transport (AC §C)

- **Paper** — AC §C1–C12, ending in Thm C.29 (meromorphic transport), used by AC §H4 and Monodromy Lemma 11.4.
- **Tag** — NEW
- **Owner** — C (second line on an input that [T3](T3.md) lists as open).
- **Status** — **reading:C**.

## Check log

2026-12-13 C. §C1–C3 and §C12 read.

1. **Def C.1 and the annulus calibration.** On 1 ≤ |z| ≤ e^a with frames f_y = z f_z, the mode z^{−n} goes to e^{−a(n−1)}y^{n−1} and y^{−n} to e^{−an}z^{n−1}, and these are the only graph entries. A factor e^{−aλm/λ} is a shift by −aλm, so the positive formula is J = lim 2πλ Σ_n [F_CA(aλ(n−1)) + F_AC(aλn)], a Riemann sum with mesh aλ, giving (2π/a)·½d(A,C)² = πd(A,C)²/a. This is the Dirichlet energy ½·(d/a)²·2πa of the constant-speed geodesic. Orientations of F checked against which hole carries which data. Correct.
2. **Graph decay and cutoff independence.** |G_{m,ℓ}| ≤ Ce^{−a(m+ℓ)} from a ∂̄ cutoff and acyclicity of L (degree g−1 off the theta divisor; O(−1) for g = 0); the tail beyond cutoff M has scaled log norm ≤ −aM, which sends O[R] into O[−R] once aM > 2R. Correct.
3. **Lemma C.2 jet bounds.** Monomials of degree ≤ N = M/λ on a circle of radius ~δ and p = δ/λ coefficients give scaled log norm O(Mδ + δ|log δ|). Correct. The dual-jet lower bound via residue pairing with K ⊗ L^{−1} (graph annihilators of complementary dimension) and multiplication by the p-th power of a local coordinate is sound.
4. **Thm C.29 (meromorphic transport).** T^{⊕e} = QGP + R with rank R = O(d) = o(d/λ), so R has zero normalized leak; P and Q are scalar maps on modes and sheets with norms bounded by the multipliers, so zero leak; Lemma C.28 subadditivity then gives e·L(T) ≤ e·J·d/(2πλ). Moving centers: (w−δ)^{−l} = Σ_{j≥l} C(j−1,l−1)δ^{j−l}w^{−j} with column sums (1−|δ|)^{−l}, and [u^m](u+η)^j = C(j,m)η^{j−m} with sums ≤ (1+|η|)^{2M}; with λL, λM bounded these have vanishing scaled log norm as δ, η → 0. Correct.
