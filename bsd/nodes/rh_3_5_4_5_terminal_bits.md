# RH §§3.5.4–3.5.5: the pressure comparison for terminal bits, and recovering the bits (round 255)

§3.5.4 recovers the term G₀(τ/B) in the cap. It does this by replacing each terminal bit with two sensors and paying
for the change. §3.5.5 shows that the bits and two auxiliary wires can be read back exactly. Every step was checked;
`tools/rh_3_5_4_5_terminal_bits.py` tests the constants and the exact algebra.

## §3.5.4

1. **The coefficient of an isolated scale is the sum of the terminal entropies.** The text: each leg's response is linear
   with slope its entropy, "by sublinearity the slope for simultaneous unit motion is the sum". Sublinearity alone gives
   only ≤. Equality needs the lemma written out in round 254, extended to m axes by induction: a sublinear function that
   is linear on each coordinate line (both signs) is linear. The legs move on whole lines, so the lemma applies.
   *Sound. Control: max(x₁, …, x_m, 0) is linear on rays only, and its diagonal slope is 1, not m.*
2. **z_l = αl + P(0) − P(l) is concave** because P is convex. z₀ = 0, and transport gives |z_l| ≤ 2mLl. *Sound.*
3. **The concavity bound.** For l′ < l < l″, concavity gives z_l ≥ [(l″ − l)z_{l′} + (l − l′)z_{l″}]/(l″ − l′), so
   (z_{l′} − z_l)₊ ≤ (l − l′)/(l″ − l′)·(|z_{l′}| + |z_{l″}|). With uniformly bounded limiting means, letting l″ → ∞ makes
   the means of z_l nondecreasing and bounded. *Checked on random concave sequences; a convex control fails.*
4. **Local versus global.** |z_l^loc| ≤ |z_l^glob| + D(0) + D(l), with D ≥ 0 by integrality of the ungauged
   coefficients. *Sound.*
5. **Wire value.** Per copy, the multinomial count tends to 2l times the Shannon entropy of the geometric law of ratio
   q = e^{−s/T}. The mean-degree term cancels the score, leaving 2l log Z_s. This is the Gibbs identity
   H − (s/T)E[deg] = log Z_s, which holds exactly. Truncating at degree 10gT changes log Z_s by at most 2e^{−10gs}.
   *Checked.*
6. **First sensor.** The tent l·min(r − p, 2p − r) integrated against dr/r² over (p, 2p) is exactly l·log(9/8) for every
   p. Since Z₁Z₂/Z_{3/2}² → 9/8, adding back the baseline 2l log Z_{3/2} gives l(log Z₁ + log Z₂) + O(lε_g).
   *Checked symbolically.*
7. **Second sensor.** The strips of width ηp beyond the octave, with tent height ≤ lηp, contribute (5/4)lη² + o(lη²),
   which is O(lη²). Subtracting the wires leaves l(log Z₁ − log Z₂) + O(l(η² + ε_g)), and Z₁/Z₂ = 1 + e^{−1/T} ≤ 2.
   *Checked.*

## §3.5.5

8. **Exact two-sensor computation.** For b ∈ {0, 1}: (b + w)(b + w − 1) = (2b − 1)w + w² and (2b − 1)^{2h} = 1. So
   [z(z − 1)]^h P_i(z) at z = b + w has no w^j term for j < h, and its w^h coefficient times (2b − 1)^h is
   P_i(b) = [i = b]. The matrix is triangular with diagonal one, and the diagonal forces the terminal index to be the
   bit. *Checked symbolically for h ≤ 6. Control: at b = ½ the identity fails, so the step uses b² = b.*
9. **Histograms force equality.** With the strings restricted to the prescribed histograms, the two total degrees of
   each wire agree. Triangularity then forces equality in every copy. *Sound.*
10. **Scores at the midpoint.** The diagonal degrees (2h + 1, h) under scores −(l/T)(1, 2) give −(4h + 1)l/T, which is
    the wire score −4hl/T less l/T. The second sensor's endpoints sum to 3 and match its wire, s = 3/2, exactly. So the
    group score is the wire score less Nml/T, as stated. *Checked.*
11. **Cutoff and discarded terms.** Each unit move lowers the score by at least ηl/T. The retained parts have bounded
    degree changes; the discarded parts are bounded through the source of the suffix. The number of terms is polynomial
    in N for fixed t. *Read; consistent with steps 6–10.*

**Verdict:** no gap. The one place where the text is terser than the proof needs is step 1: "by sublinearity" should
be "by sublinearity and linearity on each axis", which is the round-254 lemma. §§3.5.6–3.5.7 come next.
