# T3F. The two Hodge lines of an elliptic curve (AC §F)

- **Paper** — AC §F1–F14: holomorphic gates and matched drift, the thermal bit estimate, phase displacement at a reading, cyclic crossing, the phase-test lower bound and its attainment, Maxwell activations and the first square of the Hodge grid (F4), detection of small shears (Prop F.15, used by Monodromy Lemma 9.2), the theta matrix, the cusp energy estimate and the heat comparison on Γ(3)\H (Thm F.16). Used by AC §§G–H.
- **Tag** — NEW
- **Owner** — C (second line on an input that [T3](T3.md) lists as open).
- **Status** — **checked:C** for §F1–F14, conditional on §§B–E ([T3B](T3B.md)–[T3E](T3E.md)) and the cited classical facts (Jacobi triple product, theta and eta transformation laws, Hoeffding–Azuma, Fatou and uniformization). A independently checked the crossing, phase lower bound and F.15; C rebuilt all of §F in round 4 (HUNT.md). Same verdict.

## Check log

2026-12-13 C. §F1–F14 read (extract lines 6802–8204).

1. **Lemma F.2 (matched drift).** Strip maximum principle gives F_{p,gp}(s/N) ≤ N^{−1}F_{p,g^N p}(s) for all s; with equal (zero) means this is convex domination of X₁ by X_N/N, so d(p, gp) ≤ d(p, g^N p)/N ≤ (2d(p, O) + N·drift)/N → drift. Correct.
2. **Lemma F.3 (thermal bit), recomputed.** E₊E₋^jξ = Σ_{i<j}(s − 2(j − 1 − i))E₋^{j−1}ξ = j(s − j + 1)E₋^{j−1}ξ; Casimir H₀² + 2H₀ + 4E₋E₊ = s(s + 2) on the weight-s string. Torus weight is a difference of two Bin(B, ½) counts, so the mean highest weight is O(√B) and the damping costs O(√ε). Logistic: E(Z)₊ = ∫₀^∞(1 + e^t)^{−1}dt = log 2, so the per-colour gain is hE|Z_x| = 2h log 2. Extra basis: ∫(A − h|x|)₊dx = A²/h with A = (Δy − p)₊ and p/|Δ| ≍ a gives (Ck²/(Bh))e^{−ca}. With h = ke^{−ca/2} the tail integral is ≤ Cke^{−c′a}; Hölder ‖X‖₂ ≤ ‖X‖₁^{1/3}‖X‖₄^{2/3} with ‖X‖₄ = O(k) and the 2/k unit change give (F1). Commutator [I + αE₁₂, I + βE₂₃] = I + αβE₁₃ gives coefficient e^{−ak} with any phase. Correct.
3. **Lemma F.4, F.5, F.6.** Elementary coefficients Σ b_j(w)(kz)^j with |kz| ≤ ke^{−ak} give geometric bounds e^{−ajk/2}; entropy bounds via balanced compression and Lemma F.2; perfectness of SU gives pairwise control; crossing paths by bitwise apartment rule plus staggered temperatures for carries. Correct.
4. **Thm F.8 (phase-test lower bound), recomputed.** Frequencies w = 2πim/k make kw·j/K = 2πimj/K, bounded since |m| < K/2 ≍ k. Entropy chain h(J₀) + h(T₀) = h(J₀, T₀) ≤ h(J₀ + T₀) + h(T₀) = 2h(T₀) + o(r), so h(J₀) ≤ −uL + o(r), against −lL for the step; the √L-Lipschitz bound gives d ≥ T√L − o(r)/√L with L = sr, hence (F3). Uniqueness by the CAT(0) midpoint inequality. Correct.
5. **Lemma F.10 and Prop F.11.** Hitting probability log 2/log(2d₀e^{Ck}) ≍ 1/k per step, survival (1 − c/k)^{Ak} ≤ e^{−cA}, Azuma at threshold ≍ A√k gives exp(−cA). Knot entropy ≤ log Σ_j e^{−|j|²/k} + E|j|²/k = log k + O(1). Correct.
6. **Prop F.12 (passing after rotation).** n^{−1}E|wᵗb|² = n^{−1}E|w₁|²‖b‖² for independent centred entries. Gaussian decomposition: with probability 1/m the pair is ξ ± b/2 (common density f), otherwise a common sample from (γ − f/m)/(1 − 1/m); each marginal is γ and the differences sum to b. Correct.
7. **Thm F.14.** T² ≤ d(a, m₀)² ≤ T(ℓ(a) − ℓ(m₀)) ≤ T² (Thm F.8, chord bound (D7), length bound), so saturated and pure by Prop D.15(3); (F4) by order uniqueness and the valuation identity. Correct.
8. **Prop F.15 (detection of small shears), recomputed.** kw·tj/K = m′j log q, so the Laurent diagonal is q^{jm′}, and |w| = O(1/k) on |q − 1| ≤ t/(4K²). The harmonic majorant (K²/k)(2 log(8K²|q − 1|/t) − log|q|) is at least (K²/k)(2 log 2 − log(1 + t/(4K²))) > 0 on the small circle (the −log|q| term was dropped in the first version of this note; corrected after A's note, no estimate changes) and grows like |log|q|| at 0 and ∞; on the unit circle it is O((K²/k)log(16K²/t)) = O(k^{−β}(log k + k^β)) = O(1) with K ≍ k^{(1−β)/2} and log(1/t) = O(k^β). The contradiction T log K = o(r) against log K/r → (1 − β)/2 > 0. Correct. (This is the input used for η₀ in [S2](S2.md) item 6, now read directly.)
9. **Lemma F.17 (theta matrix), recomputed.** Addition identity: with a = (n + m)/2, b = (n − m)/2 ∈ Z + ½, n² + m² = 2(a² + b²), the two parity sums combine with sign (−1)^{a+b} = e(a/2)e(b/2), which is exactly θ(2z)θ(2u). Siegel order: D(f₂ + ½)²/2 − 1/24 = ({f₂}² − {f₂})/2 + 1/12 = B₂({f₂})/2. θ′(0) = −2πη³ from θ(z) = −θ₁(πz). Log singular values ≲ 1 + log⁺(1/dist(2f, Z²)) + log⁺(1/dist(p, Z²)) with O(s²) mass near the exceptional set, so all moments are bounded. Finite projective monodromy via the Clifford normalizer. Correct.
10. **Prop F.18 (cusp energy).** d(I, I*)² = 2 log M (two mesh coordinates moved from 0 to 1), so the last term is ≤ 1/k once L ≥ k log M; digit-by-digit Busemann comparison with rate changes O(2^{−j}) sums to C/k. Correct.
11. **Lemmas F.19, F.20 and Prop F.21.** Interpolating entire F = U Σ π cot π(z − t)/U′(t) with U = θ(2z); the Fourier property of a dyadic cyclic register via e(xy/2^d) = (−1)^{bε}e(x′ε/2^d)e(x′y′/2^{d−1}); H(S) − H(S₀) = 2 log N − 2 log(N/P) = 2 log P = r + O(1) with P ≍ √k, and E H(S₀ | S) = O(1) from the excursion second moment. Correct.
12. **Thm F.16 (heat comparison), recomputed.** From (C4) with test G: d₂(F_t, G) ≤ √(δ² + 2tJ(G)), so d₂(F_t, F₀) ≤ 2δ + √(2tJ(G)), and J(F_t) ≤ J(G) + δ²/(2t). With J(G) = O(1/k), δ² = o(r) and t = o(kr) both bounds are o(√r) and o(r/t); t = kr^{3/5} qualifies. Cusp control of δ via the cusp Poincaré argument with kernel e^{−s/2}1_{s≥0}. Correct.

**Verdict.** checked:C. No gap.

### A · F.15, independent check at `prop:Fshear` (L11232–11296)

**Verdict.** No gap found in small-shear detection or the use of its uniform lower bound in Monodromy L5317–5340. I rebuilt the phase-to-entropy step including the crossing, and checked the dependence on the exponent. I used the phase estimates, existence of the activations and the later theta comparison as inputs.

Assume displacement divided by $\sqrt r$ tends to zero on a violating sequence, $r=\log k$. Replacing the marker by its step costs $O(1)$ twice. Conjugating and canceling the activation test leaves the fractional source query. The integer-source contribution is read hot, carries take boundedly many values, and rounding is removed at fixed scale. For the leading block $j$ write $y=j/K+y_{\rm tail}$. Subtract its reflected query with half frequencies. The tail cancels exactly and the difference is $tj/K-t(K-1)/(2K)$. The constant costs bounded displacement.

Choose dyadic $K\asymp k^{(1-\beta)/2}$ with fixed $\beta<1$. On $|q-1|\le t/(4K^2)$ take the local logarithm. Then $|Km'\log q/(kt)|\le 1/(4k)$ for $|m'|\le K/2$. Uniformity follows by selecting a violating list if necessary. The barrier has positive inner boundary value since $8K^2|q-1|/t=2$ there. Its two logarithmic slopes at zero and infinity have absolute value $K^2/k$ before multiplication by a constant. Send the two auxiliary radii to their limits at fixed $k$. On the unit circle the extra cost is bounded by

$$
O\left(k^{-\beta}(\log k+\log(1/t))\right)=O(1).
$$

The doubled list means two copies of each interior representative and one copy of each endpoint. The endpoints coincide modulo $K$, so every character occurs twice even for dyadic $K$. Fourier inversion gives translation by $j$, with a spectator bit. The simultaneous classical and quantum translation has convex displacement bounded on the forward crossing ray because the difference label is fixed there. It cannot increase. At the joint, cancel the quantum translation. For a hot anchor $U$, invertibility and subadditivity give $h(j)\le h(j+U)=h(U)+o(r)$ by the $\sqrt{\log K}$ Lipschitz estimate. But the step reads $j$ cold, forcing $T\log K=o(r)$, contradicted by $\log K/r\to(1-\beta)/2$.

The argument requires a fixed growth constant in $\log(1/t)=O(k^\beta)$. In the Monodromy application a common exponent and bound are fixed before the data vary. Failure of a positive infimum would produce the violating sequence above. Dividing the squared shear bound by $T^2r$ gives $2\eta\ge c^2/T^2$. No uniformity up to $\beta=1$ follows.
