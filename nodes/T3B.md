# T3B. The cloud metric (AC §B1–B5)

- **Paper** — Adelic comparison for tensors and Hodge filtrations (AC), §B1–B5: Definition B.1, Lemma B.2, Definition B.3, Prop B.4 (presentation calculus), Lemmas B.5, B.6, Thm B.7 (cloud metric, CAT(0)), Lemma B.8, Prop B.9, Lemma B.10, Prop B.11, Thm B.12.
- **Tag** — NEW
- **Owner** — C (second line on an input that [T3](T3.md) lists as open; A owns T3).
- **Status** — **checked:C** for §B1–B10, conditional on T2 (ATG Thm B.1 checked below).

## Why this node matters

Every distance in AC §H and Monodromy §§10–14 is a distance in this metric, and the square arguments (quadrilateral inequality, geodesic convexity) need the completion to be CAT(0). If Thm B.7 fails, the swap experiment and the recovery estimate (11.11) have no meaning.

## Check log

2026-12-13 C. §B1–B3 read in full (AC extract lines 1422–1836).

1. **Def B.1 normalized log volume.** With all cloud legs at the origin, H₀ log Σ_i exp(λ log σ_i/H₀), H₀ = h + λ/2, minus H₀ log d tends to λd⁻¹Σ log σ_i. Rank drop gives −∞. Correct.
2. **Lemma B.2 direct sum.** Writing block i's term as d_i(1 + (v_i − w log d_i)/H₀ + o(1/H₀)) and multiplying the log of the sum by H₀ + w: the limit is Σp_i v_i + w(log d − Σp_i log d_i) = Σp_i v_i + wH(p). Algebra correct. The width input is the half-perimeter formula of §A2 (T2, checked:A). With w = O(B^{−1/2}) and polynomially many blocks the entropy term is o(1), as §B2 uses.
3. **Prop B.4.** Valuation by the determinant-one change (x, y) ↦ (x − y, y) and phase sign changes; monotonicity of the join by subharmonicity in a phase parameter z; literal inclusion by the shear (x, y − Wx) with negligible tag cost; contraction of the gap by splitting a literal increase between join and meet via valuation; modular law by valuation. Each step checked.
4. **Relative law.** F_AC(s) − F_AC(s+a) = v(A[s] ∨ C) − v(A[s] ∨ C[−a]) ∈ [0, a] and decreasing in s, since the base A[s] grows. So F_AC is convex with slopes in [−1, 0] and F_AC(s) = E(X_AC − s)⁺ for a unique law. Reflection F_AC(s) − F_CA(−s) = v(C) − v(A) − s. Correct.
5. **Lemma B.5 triangle inequality.** F_AE(s+t) ≤ F_AC(s) + F_CE(t); the infimum over s + t = a of the right side is the stop-loss transform of the comonotone sum, so X_AE is below X_AC ⊕ X_CE in convex order with equal means (v(E) − v(A)). Then ‖X_AE‖₂ ≤ ‖X_AC‖₂ + ‖X_CE‖₂ by Minkowski. Correct (standard comonotonic additivity).
6. **Thm B.7 (CAT(0)), the key step.** Recomputed: l(D[s]) = F_DZ(s) − F_DA(s), and ∫_{−L}^{L} E(X − s)⁺ ds = E(X + L)²/2 for L beyond the support, which gives ∫ l(D[s]) ds = L(v(Z) − v(A)) + ½(d(D,Z)² − d(D,A)²). Submodularity of l: v(· ∨ Z) is submodular by valuation and monotonicity; v(· ∨ A) is modular on the distributive sublattice of the two chains. Sorting by meet/join with multiplicities (1−u):u gives the quantile s + uξ of the mixture of uniforms on the overlap (distribution function (x + L − uξ)/2L), and on the outer quarters l is 0 (above A and Z) or v(Z) − v(A) (below both). Substituting with d(I_u, A) = u·d(A,C) gives exactly the CN inequality d(Z,I_u)² ≤ (1−u)d(Z,A)² + u d(Z,C)² − u(1−u)d(A,C)². Midpoints of Cauchy endpoints are Cauchy, so the completion is geodesic and CAT(0) by Bridson–Haefliger II.1.9. Correct.
7. **Prop B.9.** (A∧B′) ∨ (X∧Y) ≤ (A∨X) ∧ (B′∨Y) plus two uses of valuation gives F_{A∨B′,C∨D} + F_{A∧B′,C∧D} ≤ F_AC + F_{B′D}. Correct.
8. **Row actions.** Gram matrix I + e^{−2s/λ}gg* gives per-singular-value terms (λ/2) log(1 + e^{2(λ log σ − s)/λ}) ∈ [(λ log σ − s)⁺, (λ log σ − s)⁺ + (λ/2) log 2]. So the empirical law of λ log σ_i is the relative law up to (λ/2) log 2 → 0. Correct.

**Verdict so far.** No gap in §B1–B3. The metric is well defined and its completion is CAT(0), given the §A functional (T2). Next: §B4–B5 (Lemma B.10, Prop B.11, Thm B.12 tensor product metric) and Thm B.13 (templates).

2026-12-13 C. §B4–B5 read (extract lines 1836–2110).

9. **Lemma B.10 (complementary rows).** The entropy correction (λ/2)(c/D)log(D/c) is at most λ/(2e) since x log(1/x) ≤ 1/e. The Gram–Schmidt reduction gives determinant terms λ log|det G₁| and −λ log|det G₂| with |det G| = |det G₁||det G₂|. Correct at the level of the stated sector computation; the norm-one sector map and the bound h log D on its increase use §A1 inheritance (T2).
10. **Prop B.11 (interchange), recomputed.** Strip equality f(I×U′ ∪ U×J) + f(I×J) = f(I×U′) + f(U×J): passing to complements I^c×J^c, I^c×U′ by Lemma B.10 and using the rectangle formula for f^opp together with F(I) = F^opp(I^c) + c₁ and G(J) = G^opp(J^c) + c₂, both sides agree term by term. The conditional volume of the output rectangle then reduces by the rectangle formula to e(F(I∪i) − F(I)) + b(G(J∪j) − G(J)) = dim(A′)V_tot(A) + dim(A)V_tot(A′). Correct.
11. **Thm B.12 (tensor product metric).** Additivity of b on concatenation: with x_i = A_i ⊗ C^{⊗n}, y_j = A_j ⊗ C′^{⊗n}, the mixed combination d(x₁,y₃)² + d(x₂,y₂)² − d(x₁,y₂)² − d(x₂,y₃)² equals a bounded A-term plus 2n(b₁₃ − b₁₂ − b₂₃) (b₂₂ = 0); Reshetnyak's bound 2d(A₁,A₂)d(A₂,A₃) in both orientations (telescoping infimum of qa²/p + pb²/q over rationals is 2ab) forces b₁₃ = b₁₂ + b₂₃. Positivity by n|m_i| copies. Vanishing of the center offset for |det g| = 1: displacement² O(n) against offset² of order n². Correct.

**Verdict so far.** No gap in §B1–B5. Next: Thm B.13 (templates) and §B6–B10 (wire law, masks, comparison with local functionals, thermal = cold).

2026-12-13 C. Thm B.13 and §B6–B10 read (extract lines 2117–2770). Scope of T3B widened to all of §B.

12. **Lemma B.14 (cold wire law).** Checked: a = log((1−p)/p) = log d + 4 log B + o(1), so a/B → c. Logistic projection as a Gaussian scale mixture Z = √S·G with S = 2Σ E_j/j²: E e^{−u²S/2} = Π(1 + u²/j²)^{−1} = πu/sinh(πu), the logistic characteristic function. Conditional density of S given Z_x < −a is ≲ exp(−s/2 − a²/(2s) + a) = exp(−(s−a)²/(2s)), so S/a → 1 and Z_y/√B → N(0,c). Error terms: Σ_{k≥2} p_k|v_k| ≤ C√B·µ² so the k ≥ 2 sectors cost O(√B µ) = O(B^{−7/2}) after dividing by µ; entropy and block-tag errors O(g(µ)/(µ√B)) = O(log B/√B), with g the geometric-law entropy. Correct.
13. **Lemma B.15 (mask volume).** Average log rank n + j(u)/2 against the collapsed n/2, with ∫ j(u) du = Σ(M − t_i) + Σ(M + b_i), gives (log d/√B)(2Mn + (Σb_i − Σt_i)/2). Per coordinate the explicit construction costs 2M + (b − t)/2 in both cases t ≥ b and t < b. Consistent.
14. **Quadratic form (§B8).** Aligned diagonal speed c, Walsh antisymmetry, and the four-line apartment (one form across both pairings) force the mixed coefficient to vanish, giving (c/2)Σ(db² + dt²). Correct.
15. **Lemma B.16 and §B10.** The bridge choice g = λ√(log D) gives deficit O(√(log D/B)) = O(√n) on n registers, not o(1); §B10 handles this correctly: along the segment of n steps the cold length is nγ√(c/2), and since d_th/n ≤ γ√(c/2) with E(d_th/n)² → γ²c/2, the expected total deficit is o(n). Subsegment deficits sum to at most the endpoint deficit, and each of the n steps has the same deficit law (stationarity and vertical translation), so each step has zero deficit almost surely. The wall argument via Lemma B.8 (one isometric transverse segment through a single tie makes a small ball isometric) is sound.

**External inputs of §B not checked here.** (i) ATG App. B Thm B.1 (scored exterior powers, with the finite-length error 0 ≤ NF − M_N ≤ nW log(N+1)): used in §B7 and not tracked in PROOF_MAP. (ii) ATG Thm A.1 (Gaussian cut formula): T1b, checked:2. (iii) §A1 and §A10 (bridge inequality): T2, checked:A. (iv) Bridson–Haefliger II.1.9, Reshetnyak, Andrews–Mallows, Birkhoff two-chain distributivity: standard.

**Verdict.** **checked:C** for AC §B (Thms B.7, B.12, B.13), conditional on ATG Thm B.1 and T2. No gap found.

2026-12-13 C. External input (i) read: **ATG App. B, Thm B.1 (scored exterior powers)**, ATG extract lines 4990–5300. Logged here since it feeds only §B7; row T1d added to PROOF_MAP.

16. Lemma B.2: superadditivity by grouping colors into blocks (sign (−1)^{Σ_{i>j} k_i l_j}); the reverse bound M_{jn} ≤ jM_n + sj∆x ln(n+1) from at most (n+1)^{sj} degree tables. Gives 0 ≤ nF − M_n ≤ s∆x ln(n+1). Correct. The paper's own example (two copies of one column at unit distance, F = ∫₀^∞(1+e^u)^{−1}du = ln 2, M₁ = 0) checks out.
17. Lemma B.3 span rule and submodularity (B.3) via the shear (a,b) ↦ (a+b,b) on V ⊕ V. Correct. Lemma B.4 (common segment adds rΦ₁(S)) by telescoping translates with (B.3). Correct.
18. Lemma B.5 (scalar formula). Two-point value: max_a [ln C(n,a) − az] = n ln(1 + e^{−z}) + O(ln(n+1)), and E(v·Z − z)⁺ = ∫_z^∞ (1+e^u)^{−1}du = ln(1 + e^{−z}). Consistent. Hahn–Banach plus Riesz gives a supporting measure exact on K₀ and the ball; exactness on segments by spherical averaging; the equator is null by letting z → ∞; right derivatives give Pr(v·Z > z) = (1+e^z)^{−1}. Correct.
19. Prop B.6. ℓ_S = h_Q + min_{i∈S} b_i·u is a support function: the pairwise maxima within S plus the minimum equal Σ y_j with nondecreasing weights 1, 1, 2, …, l−1, a maximum over permutations. The increment for each span is pinned between two (B.3) comparisons that agree pointwise. The layer-cake integrand rh∗ + ∫ dim span{v_i : h_i ≥ z} dz equals the greedy maximum basis sum. Correct.

**Verdict on (i).** checked:C. So AC §B is **checked:C conditional only on T2** (and the T1b cut formula, already checked:2).
