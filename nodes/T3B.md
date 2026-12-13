# T3B. The cloud metric (AC §B1–B5)

- **Paper** — Adelic comparison for tensors and Hodge filtrations (AC), §B1–B5: Definition B.1, Lemma B.2, Definition B.3, Prop B.4 (presentation calculus), Lemmas B.5, B.6, Thm B.7 (cloud metric, CAT(0)), Lemma B.8, Prop B.9, Lemma B.10, Prop B.11, Thm B.12.
- **Tag** — NEW
- **Owner** — C (second line on an input that [T3](T3.md) lists as open; A owns T3).
- **Status** — **reading:C**.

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
