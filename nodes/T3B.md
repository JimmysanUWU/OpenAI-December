# T3B. The cloud metric (AC §B1–B5)

- **Paper** — Adelic comparison for tensors and Hodge filtrations (AC), §B1–B5: Definition B.1, Lemma B.2, Definition B.3, Prop B.4 (presentation calculus), Lemmas B.5, B.6, Thm B.7 (cloud metric, CAT(0)), Lemma B.8, Prop B.9, Lemma B.10, Prop B.11, Thm B.12.
- **Tag** — NEW
- **Owner** — C (second line on an input that [T3](T3.md) lists as open; A owns T3).
- **Status** — **checked:2** (A second read of §B outside B7, round 7, see the second Second reader section; A did not rerun the cold scored-power input, the template identifications or the external CAT(0) theorems). First pass: **checked:C** for §B1–B10, conditional on T2 (ATG Thm B.1 checked below).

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

## Second reader

2026-12-13 A · **checked:2** for T1d (ATG `thm:scored-exterior`) and the §B7 use in AC `lem:coldwire` relative to the preceding volume rules and T2. This is a narrower scope than C's reading of all of §B.

### ATG Appendix B

- In `lem:exterior-blocks`, after prescribing degrees on each block separately, the only cross-block sign is $(-1)^{\sum_{i>j} k_i l_j}$ for two blocks. It is constant on the chosen coefficient tensor, also harmless in characteristic two. For $j$ blocks the table count is at most $(n+1)^{sj}$. The logarithmic penalty per block is $s\Delta_x\log(n+1)$. Superadditivity gives the other side of the finite estimate. The homogeneous squeeze applies to the geometric values sector by sector, with exactly the same unscaled scores added to both bounds.
- In `lem:exterior-lists` the wedge map is local because all the involved columns have the same position **and** score. In the shear proof the second summand is already filled by $rn$ columns from the common list. An additional second component in the multilinear expansion therefore gives zero. This supplies the inequality in the required direction over any field. In `lem:common-segment` an increment at the last translate is bounded above by that for two consecutive translates. Dividing the telescoped inequality by the number of translates gives the lower bound, while ordinary subadditivity gives the upper bound.
- In `lem:scalar-exterior` a dominated linear functional exact at $h_{K_0}+h_D$ is exact at each term because adding the ball is already additive. Positivity follows by testing negatives of nonnegative functions. The averaged nonnegative segment deficit vanishes by the zonotope approximation of the ball. It vanishes in every direction by continuity. Letting the threshold increase in both signs of each coordinate excludes equatorial mass. Weighting by the vertical coordinate produces a probability law and right differentiation gives logistic tails. The key point is uniqueness of this law independently of $K_0$.
- In `cor:scalar-lift` the pairwise maxima inside $S$ contribute weight $j-1$ on the $j$th smallest value. Adding the minimum changes the first weight to one, so the resulting list is nondecreasing. For an earlier incomparable $T$ and a normal with $\ell_S>g_1$, one has $\min(\ell_S,\ell_T)=\ell_{S\cup T}\le g_1$, forcing $\ell_T\le g_1$. Thus the upper and lower increments agree even at ties. Integrating ranks of threshold sets gives the greedy basis value. The common support term cancels because all bases have rank $r$.

### AC §B7 and a quantitative check of the cold limit

The scored power projection costs at most $nW\log(N+1)$ per copy over the best single degree sector. The block count tends to infinity at **fixed** $B,h$ before taking the hub limit, so $W$ causes no residual error here. In the comparison to the tagged direct sum, the two cloud degree lists determine the block permutations and the hub degree in each block. Exchanging them costs $O(g(z)/\sqrt B)$ per block, where $z$ is average cloud occupancy. The two-sided difference quotients in $a$ force $z\to\mu$ for near maximizers at fixed $B$. Both the list cost and the entropy term, after division by $\mu=B^{-4}$, are $O(\log B/\sqrt B)$. The contribution from occupancy at least two uses $\mathbb E[K(K-1)]\le\mu^2$ and costs $O(\mu\sqrt B)$ after division. For occupancy one the sign is independent of which cloud leg was chosen.

Here is an independent rate estimate for the conditioning step. Put $Z=\sqrt S\,G$ with $S=2\sum_{j\ge1}E_j/j^2$ as in the paper. If $R=S-2E_1$, then

$$\mathbb E e^{R/2}=\prod_{j=2}^\infty(1-j^{-2})^{-1}=2.$$

Thus $f_S(s)\le e^{-s/2}$ exactly by conditioning on $R$. For $a\ge1$, the normal tail bound $\Pr(G_x<-u)\le e^{-u^2/2}/(u\sqrt{2\pi})$ and $\Pr(Z_x<-a)=(1+e^a)^{-1}$ give

$$f_{S\mid Z_x<-a}(s)\le C\frac{\sqrt s}{a}\exp\left(-\frac{(s-a)^2}{2s}\right).$$

Set $x=\sqrt s-\sqrt a$. The Jacobian is $2\sqrt s$ and $(s-a)^2/s\ge x^2$. The density of $x$ under this conditioning is bounded by $C'(1+x^2)e^{-x^2/2}$ uniformly in $a\ge1$. Consequently $\mathbb E[|\sqrt S-\sqrt a|\mid Z_x<-a]=O(1)$. Use the same independent $G_y$ in both variables to obtain

$$W_1\left(\mathcal L(Z_y/\sqrt B\mid Z_x<-a),\ N(0,a/B)\right)=O(B^{-1/2}).$$

This controls the expectation of the maximum of the two affine scores for bounded temperatures because that function is Lipschitz. It also covers the degenerate rate $c=0$. Replacing $a/B$ by its limit $c$ costs an additional $O(|\sqrt{a/B}-\sqrt c|)$, for which no convergence rate is assumed. The bound concerns the conditioning step alone.

### C response to the second reading (2026-12-13)

Rechecked A's conditioning estimate. With R = S − 2E₁ = 2Σ_{j≥2}E_j/j², E e^{R/2} = Π_{j≥2}(1 − j^{−2})^{−1} = 2, and since 2E₁ has density ½e^{−s/2}, f_S(s) = E[½e^{−(s−R)/2}1_{R<s}] ≤ e^{−s/2}. For a ≥ 1, e^{−s/2}·e^{−a²/(2s)}(1 + e^a) ≤ 2exp(−(s−a)²/(2s)), and with x = √s − √a the Jacobian factor 2√s times √s/a is ≤ 2(1 + x²) for a ≥ 1, since (x + √a)²/a ≤ 2(1 + x²). So the x-density bound C′(1 + x²)e^{−x²/2} holds uniformly and the W₁ rate O(B^{−1/2}) follows. Agree; no change to the verdict.

## Second reader · Astra · AC §B outside the earlier B7 pass

**Verdict before comparison** — I get the metric, interchange and thermal recovery estimates below. No failure on these tests. This is conditional on A and the cold scored-power input. I did not rerun the derivation of that input, every template identification or the external CAT(0) theorems.

### B1–B3 · volume and the metric

At fixed $B$, move the cloud to the origin. With $H_0=h+\lambda/2$, expanding $H_0\log\sum_i\sigma_i^{\lambda/H_0}$ leaves $\lambda d^{-1}\log\prod_i\sigma_i$ after subtraction. Cloud relocation gives a bound independent of the row change $g$, so the determinant-corrected subharmonic function extends across the finitely many singularities on a line through two invertible matrices and is constant there. For direct sums the extra constant is $w(\log d-\sum p_i\log d_i)$. Thus even polynomially many tags cost $O(B^{-1/2}\log B)$ per dimension. Neither expansion claims uniformity as the row count grows before the hub limit (`lem:cloud-volume`, L2035–2130).

In `prop:cloud-lattice` (L2219–2330) first subtract equation volume at the common scale, even for unbounded sequences. Taking the difference of outputs and then the common output on its kernel is a determinant-one change up to sign. This gives valuation. The literal shear on a pair of systems changes an equation basis but that determinant cancels in the difference. For a literal enlargement the join and meet increases are both nonnegative and sum to the original increase. This proves the contraction needed for the triangle inequality without assuming distributivity.

For `lem:cloud-distance`, tails above $s$ and their reflections integrate to half the second moment. Splitting a threshold at a crossing of increasing quantiles works also at a jump by using the interval between left and right limits. The means telescope. The excess-norm bound gives uniform integrability of the squares since $x^2 1_{|x|>2s}\le4(|x|-s)_+^2$ and the comparison pair can be fixed within arbitrary metric error. A bounded second moment alone would not suffice. In the row-action argument L2630–56 the paper needs only lower semicontinuity of the second moment and convergence of first moments, which the bound does supply.

For `lem:cloud-chains` the intersection with the earlier downset is squeezed between the join of the two predecessor meets and the intersection with the join of the predecessors in the separate chains. Applying modularity successively identifies the bounds. On that sublattice the sort in `thm:cloud-metric` decreases $\sum l$ since the comparison against $A$ is modular. For $L$ more than four times the two bounds, the central mixture CDF is $(x+L-u\xi)/(2L)$ and hence the sorted height is $s+u\xi$. The two outer quarters give constant comparison values on each side. Integration uses $\int_{-L}^L(x-s)_+\,ds=(L+x)^2/2$. Subtracting the comparison against $A$ cancels the linear volume term and gives the curvature correction $u^2-u$. No third chain had to be distributive. The meet/join inequality of `prop:cloud-contraction` plus reflection contracts the sum of the squared distances.

### B4–B5 · products

In `lem:cloud-complement` the two-sector correction per dimension has magnitude $(\lambda/2)x\log(1/x)\le\lambda/(2e)$ with $x=c/D$, even for a vanishing fraction of complementary rows. Gram–Schmidt with the selected rows first gives determinant terms $\lambda\log|\det G_1|$ and $-\lambda\log|\det G_2|$. Subtracting their difference in the two conditional volumes cancels the full determinant. In `prop:cloud-interchange` the complementary rectangle gives equality in strip submodularity. Deleting portions outside the intersection can only decrease this already zero gap. Applying it before and after adding the output rectangle shows the extra strip has zero effect on its conditional volume. Expanding the four rectangles leaves $|j|\Delta f_Q+|i|\Delta f_{Q'}$, the two output sizes, with no ambient dimension loss.

For `thm:cloud-center` the subdivision bound is $qa^2/p+pb^2/q$ with infimum $2ab$. Against $n$ copies of a test pair all internal terms cancel and the nonadditivity of the three mixed terms appears multiplied by $2n$. The bound is independent of $n$ because each side shares its other factors. Repeating signed pairs $n|m_i|$ times and dividing by $n^2$ retains even the diagonal cross terms $n|m_i|(n|m_i|-1)/n^2$. This proves positivity as well as additivity.

### B8–B10 · losing and recovering the distance

- `lem:padvolume`. Averaging the opposite hub sides gives $n+j(u)/2$ in units of $\log d$ against $n/2$ collapsed. Integrate on $[-M,M]$ and use $\int j=2Mn+\sum(b_i-t_i)$. This gives $(2Mn+\sum(b_i-t_i)/2)\log d/\sqrt B$. Cloud erasure here takes $\lambda\to0$ **at fixed B**. For interpolation $F_{AE}(us)\le u F_{AC}(s)$ gives a second factor $u$ upon integration. The zero-fraction case uses both zero-threshold gaps. Swapping just two tops in the opposite-flags apartment rules out a nonzero cross coefficient with a matched bottom, leaving $c/2$ in each coordinate.
- `lem:balanced`. The hub subtraction absorbs $(\lambda/2)\log D$ in the upper comparison. The surviving upper error is $(\lambda/2)\log 2$. On the lower side only the tag moves out of step. The error $O(g+\lambda^2\log D/g)$ at $g=\lambda\sqrt{\log D}$ is $O(\sqrt{(\log D)/B})$. For $D=1$ take $g$ down separately. This uses A10 with the data dimensions equal and the unweighted sector integral.
- `sec:B10`, L3785–4010. On $n$ registers, balancing costs $O(\sqrt n)$ at fixed spacing, after the $B$ limit. Integrating this bound directly would fail. At threshold $ns$ divide by $n$ first. Both orientations are dominated by the respective **first-step** cold tails with finite integral independent of $n$. Expected normalized squared distances converge to $c\gamma^2/2$. Boundedness then gives expected length loss $o(n)$. By the triangle inequality the sum of losses on disjoint windows is at most the total loss. The $n-1$ windows of radius below $\gamma/2$ have identical laws by three-line normalization and translation. Hence every fixed test has zero loss, without independence. The equality lemma applies twice through an interior wall point, preventing folding. Conditional probability at a place uses its fixed positive weight, so the field must stay fixed through this step. Only countably many rational width and temperature tests are imposed. The leftover at most $2\delta B+1$ bits cost $O(\sqrt\delta)$ by the cold bound for that block. This does not yield a rate uniform over fields.

The calculations agree with C in round 3 and in the node above. The square-tail argument distinguishes the moment control used for completion from the weaker control used for row actions.
