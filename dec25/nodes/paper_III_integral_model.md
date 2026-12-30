# Paper III, what Theorem 26.3 takes from it (S3), and the input on Artin L-functions (Hol)

Every statement of S3 and Hol that lies under Theorem 26.3 has now been read with its proof. **No gap was found.**
Most of this is a reading, not a re-derivation. Three statements are marked re-derived (18.3, 20.8, 34.4). For the others, the steps listed here are the ones redone by hand.

## The chain
1. **§§7–13:** the coefficient systems, their Betti lattices and local transport.
2. **§§14–20:** one integral projector for each primary coefficient.
3. **§§21–27:** from one letter to all words, then duals and extensions; cutoff intervals as divisors.
4. **§§30–37:** stars, change of root, removal of a leaf, multipliers in time, division of a Tate cutoff.
5. **§§38–52:** matrices indexed by depth, split resolutions, the recurrence and its residues.

## 1. One coefficient at a time
- **8.6.** Newton's identity on primitive classes gives c_m = (−1)^{m−1}(m−1)!·ch_m. With the rank filtration this forces w = r and d = 2r−1. Redone.
- **11.12.** A product of m_x + m_y − 1 cyclotomic factors lies in (u^{m_x}, v^{m_y}) by pigeonhole. Redone.
- **18.3, re-derived.** A map killed by p^r at all levels vanishes: ιT_nπ = p^rT_{n+r} = 0. This is the argument of S2 47.4.
- **20.8, re-derived.** The update sends P to P + PX(1−P), so it keeps X. The two recurrences then satisfy Δw_n = h_nΔY_n and Δt_n = −p_nΔZ_n, and the exponents k_n = n + 1 + 4a_{n+1} leave k_{n−1} − 2a_{n−1} ≥ 2a_n. The limit is integral even at primes dividing the denominators.

## 2. All words at once
- **21.6, descent.** Put p_r = q_r + q_r p_{r−1}(1 − q_r). If both operators take values in B and fix B, then q_r p_{r−1} = p_{r−1} and p_{r−1}q_r = q_r, so p_r = p_{r−1} up to negligible rank. The kernels of the q_r may differ. Redone.
- **21.7, removing the shift.** Given G F = π, change the first H units of b so that Gb is divisible by π, using the next H units of Gb. A shift by H is zero on a marker of length H, so the change works, and it does nothing to b = Fp. Then Tb′/π is a projector onto the image of F. Redone.
- **22.1.** Transport across a short edge changes the length by (m_i − m_j)ν, a short pin by O(mε), and a pad by 2√(E(S)E(Z)) = O(h^{1.8}). All are O(mε), and the number of copies times mε is e^{−2r}. Redone.
- **22.2.** The margins are (C + α)c and (C − β)c, both positive. The outer repetition count is e^{(B₁ + 4(a₁+2))r}, so the second edge must be chosen after it. The paper has this order right.
- **26.3, duals.** x ⊗ id_B − y∘ρ is killed by ρ, so it lands in the subobject. That gives the lift for the dual sequence. Redone.
- **27.3, exact denominators.** On a phase the two interval equations generate (a₋, p^r). So N = ∏p^{max r_p} kills the kernel on either side, and N times the rational inverse is integral. The limit step uses
  n(H_{j+1} − H_j) = H_{j+1}(n − fH_j) − (n − H_{j+1}f)H_j. Redone.

## 3. Stars, roots and time
- **32.7.** At critical widths the sections split as U ⊕ ⊕E_i, because two critical leaves give an acyclic line. General widths are recovered from two auxiliary primes, by v_p a + v_q b = y. Redone.
- **33.8.** A change of root acts by ι^{η_j − η_i}. The exponents telescope, so composites agree.
- **34.4, re-derived.** At cutoff c a finite band has dimension d(l−k)/b up to 2dMc/b. Finite inversion makes the dimension independent of c, and c → 0 removes the error.
- **36.8.** At mesh 2^{−J} and trim r_J = N − J log 2 − C₁u, the pole cost J log 2 + r_J is constant in J while each correction has weight −J log 2 − r_J. This is why one pole of size SN serves every scale. Redone.
- **37.9.** The pole on the receiving axis is removed by rank: the obstruction factors through U_h/U_0 for every h, and that rank tends to 0.

## 4. Recurrence and residues
- **40.3.** The corrected transition is strictly triangular, so its square is zero.
- **45.5.** After the shear the blocks of the differential are PW, (J − PU)W, 1 − W and UW. This follows from d² = 0. Every correction therefore contains W, whose delay is at least 10, because a vertex inserted at offset 0 must reach offset 10 before it is removed. Redone.
- **45.8, 46.2, 51.8.** The gain of one tier needs 2 + 8w e^{−9} ≤ w, and the change of center needs e^{3.98}(b−1) > 32b. Both hold for the stated parameters.
- **48.4.** T/2 ≤ M ≤ b_* + 110, so the alternating sum is (M/b_* − 1)^{n−1} and decays.
- **52.2.** The chain-map identity reduces to c(jv + d_Lh + hd_L − 1) = 0. The three identities for the corrected map f′ were expanded and hold.

## 5. The input on Artin L-functions (Hol)
Hol Theorem 1.1 says that Artin L-functions satisfy Artin's conjecture and the Riemann hypothesis. Paper I uses it for every irreducible type.

- **Location of the zeros.** The bound for each label is turned into a bound by the mean over labels, where only the trivial character survives. ζ has no real zero in (0, 1), so Landau's argument applies. A residue then shows that each order off the line is 0.
- **Signs.** Returns of an almost periodic vector let the total amplitude A grow while the error is O((1 + A)/A²). So the form is nonnegative on a cone, and a nonnegative character weight isolates one representation.
- **The comparison (3.2).** The bookkeeping was redone: the coefficients of the δ_i and of the e_i are both ≤ 0, and Σ(μ − μ_i)ℓ_i is the sum of the pole terms.
- **Interpolation (§6).** With b = B + 4 + 8aC and L_n = A + (M+5) log r_n the discarded tails contract, with no loss of derivatives at each step. Redone.

**What it rests on.** All the arithmetic is in the inequality (3.2), and its proof uses the Dec 19 RH paper: H §§3.4–3.6 and Lemma 3.130.
The subsections of H §3.6 that had not been read before (3.6.2, 3.6.3, 3.6.7–3.6.9, 3.6.16, 3.6.17) were read for this. No gap was seen. They are read, not re-derived.
Hol also spells out two points of H: one functional can be chosen for all tests at once, and which entries a rounding correction may use.

## Not done
- The numerical test of (3.2) against zeros of L-functions was carried out later: `tools/hol_interval_test.py`. It tests normalizations, not the proof.
- The estimates cited from outside the release (Barr, Shih, Müntz, Burnol) were taken as cited.
