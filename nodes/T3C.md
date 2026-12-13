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

2026-12-13 C. §C4–C5 read (extract lines 3102–3595).

5. **Prop C.4.** ∫₀^α q(t)dt = inf_r(αr + F(r)) (upper-tail average of the decreasing quantile), subharmonic by Kiselman's minimum principle; equality at α = 1. Writing the decreasing q₀ as a constant plus nonnegative multiples of 1_{[0,α]} gives ‖q₀‖² ≤ ⟨q₀, q̄⟩, so distance is subharmonic. Correct.
6. **Thm C.5 and flats.** Exterior-hole approximation with harmonic measure O(1/|log ϵ|) beyond a fixed neighborhood; uniqueness by comparison with hole maps; harmonicity of the center by the b-term expansion of d(u⊗C^{⊗n}, A⊗D^{⊗n})² divided by n; on a flat, Busemann equalities force the harmonic extension. Correct.
7. **Lemma C.8.** The majorant cD(tx + y² + x(t−x)) = cD(2tx + y² − x²) is harmonic, nonnegative at x = 0, ≥ cDt|y| at x = t, and ≤ 2cDst at (s,0). Correct.
8. **Thm C.7 (first variation), recomputed.** For C ≤ A, modularity gives v((A∧T)∨C) − v(C) = F_CU(sx) − F_AU(sx). With X_PU supported in [−sM, sM], ∫_{−M}^{M} F_PU(sx)dx = E(X + sM)²/(2s) = d(P,U)²/(2s) + M(v(U) − v(P)) + sM²/2; the mean terms cancel the negative-mode term. The normalization 2πλ/d_B · d_B · (dθ/2π)(dx/λ) = dθ dx matches (C1). Moving values: [d(A′,U)² − d(A,U)²]/(2sh) → −⟨N, Ȧ⟩ + (r/2)|Ȧ|², giving dJ/dt = −Σ∫⟨N_i, Ȧ_i⟩dθ after r ↓ 0. Moving a circle: ∫(K + e x)(Pr(ξ > x) − 1_{x<0})dx = KEξ + (e/2)Eξ², the K term cancels by harmonic flux, giving ∂J/∂log R = ½∫|N|²dθ. Annulus sanity: ½·2π·(d/a)² = πd²/a², the derivative of πd²/a. All correct.
