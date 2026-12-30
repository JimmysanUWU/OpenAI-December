# Paper I, products of sections (S1 §§36–49)

What this block is for: the main theorem of paper I (S1 53.1, see [paper_I_sections.md](paper_I_sections.md)) needs a commutative algebra of sections with **exact** bounds and **no nilpotents**. S1 49.1 supplies it.
This page follows the argument from the tensor functional up to that algebra. Status words are the ones of the proof map. "Redone" means the step was worked again by hand here.

**Result of the reading: no gap.** The block rests on the Dec 19 RH paper (H) in three places, listed at the end.

## The chain
1. **36.7:** one inequality on lengths decides whether a scalar tensor functional extends to arrays of arrows.
2. **37.6 → 38.2 → 39.3:** the section diagram satisfies that inequality, with one Gaussian functional for all its objects.
3. **40.1, 41.20, 41.23, 42.4:** restriction to a thin diagonal turns W(p) ⊗ W(q) into sections at p + q with an error small compared with the sample.
4. **44.1, 44.2:** many such samples add up to *commuting* operators, injective where they must be.
5. **45.2, 46.2:** equations that force lengths to survive; the entropy bound on addition recovered from powers.
6. **47.4, 47.8, 47.9, 48.4:** the functional from step 2 removes nilpotents and gives exact bounds. Then 49.1 assembles.

## 1. The rank criterion (36.7) — re-derived
Let S, T be scalar arrays and let the same pair of maps A, B carry S⊗1_X to T⊗g. The criterion asks e^{p(T)} ℓ(im g) ≤ e^{p(S)} ℓ(X) for all such data.

- *Equivalence with the displayed inequality.* Put U = im A′ (blocks stacked). B′ kills Σ(M_j − t_jW)U and sends ΣM_jU onto im g, so ℓ(im g) is at most the length difference. Equality is attained by the inclusion of U and the quotient by the second sum.
- *Extension.* Put h(F) = inf(p(S) + log ℓ(X) − log D) over factorizations of D copies of F. The criterion says exactly that h is at least the prescribed value on T⊗g; factoring g through its image gives the other inequality. So h has the right values and is subadditive.
- *Multiplicativity.* Take a minimal h with these properties. The replacements lim(h(FM^k) − k h(M)) and lim h(F^k)/k keep the prescribed values, so by minimality they change nothing. The first gives additivity against prescribed arrays, the second homogeneity on powers, and the first again gives full additivity. The order matters and is right: the lower bound for a general M uses homogeneity already proved.
- *Generators.* A violation by a factor c on a subquotient Y of X becomes c^h on X^{⊗k} with h ≥ const·k. The piece carrying it has a fraction of the length that is only polynomially small, so the violation survives.

## 2. One functional for all sections
**37.6, the moment formula — two key steps re-derived, rest read.** For aligned tensors, r_t(A) = E e^{Z/t}, where Z is the displacement law of A in the lattice. For a diagonal matrix this is the average of e^{v_i/t}.

- *Convexity of the stack weight.* A homogeneous submodular function has a Hessian with off-diagonal entries ≤ 0 that kills the argument vector. After scaling by that vector the rows sum to zero, so it is Σ c_ij(x_i − x_j)² with c_ij ≥ 0. Hence convex.
- *Long against short (37.11):* r_s(A) ≤ E W_t^{t/s}. With p = t/s, use columns "long, short" and "short, long" and B = diag(U₀, U₁), T = D − E. The triangular bound gives (1 + ε^p r_s)^n ≤ M_p(T^n | B^n). Expanding in D and E gives at most (d + ε^p E W_t^p)^n up to subexponential factors, with d = ε^p f_s(ε^{−p}). Since (d − 1)/ε^p = f_s(c) − c at c = ε^{−p}, and this tends to 0, the claim follows. Redone, including the tangent bound h_j(1,c) − mc ≤ d^j c^{1−p}/p.
- *Transposition.* l′_{B_v}(u) = u₊ + l′_A(v + min(0,u)) gives l_A ≤ l′_A. The same for the transpose gives equality, hence V = V₀. Only after that may convolution be used for the reverse bound. The paper keeps this order.

**38.2, the window estimate — re-derived given 37.6.** The point is how a scalar rank enters a statement about lattices.

- L = (F_kE_j) factors through *one* copy of the window top b, so its rank is at most 1. Tensoring with the pencil S(ζ) and contracting equal indices turns it into ΣD_i ⊗ ζ_i, where D_i acts by S_i.
- D_i − T_iW maps U into the smaller term G. As a map into the top of the window it has rank at most m e^{−M}.
- Subtract: W ⊗ P(ζ) is left, so c·r(W) ≤ H(S(z)) + Σ m e^{−M} H(z_i) ≤ 1. As M → ∞ this is the criterion of step 1.
- *38.8.* Only one ratio of values involves points beyond the two endpoints. It is represented on two points by formal variables with independent permutations at each end. Substituting back costs a factor n! on both sides, which cancels. Redone.
- *38.11.* The residual rank is the rank of ker b → coker c′ induced by z. The block move behind it was redone.
- *Passage to the final system.* The inequality is proved for **every** input at a fixed place first, then carried through the construction of H Thm 4.41 step by step. This order is needed, because the criterion quantifies over all subobjects and enlarging a category can add new ones.
- *Is the list of stages complete?* Compared with H §§4.8–4.11 and 4.52–4.56 (table below). Yes.

| Stage in the proof of H Thm 4.41 | What could add new subobjects | Why the inequality survives |
|---|---|---|
| §4.52–4.53 extra legs for separating tests | registers with a non-empty word | labels are assigned to initial registers only, i.e. the empty word |
| §4.54 rescaling, tight limit over scales | limit points | bounded windows; b is represented by shifting a, and U is clipped to the window |
| §4.55–4.56 averaging over samples, generic cone | extra local inputs, limits of rays | operations are pointwise and the inequality holds for every input before averaging |
| §4.8 change of basepoint | classes of rays along a moving origin | copy changes fix the repeated origin, so windows move with it |
| §4.9 auxiliary factors | points on A ⊗ K | K is a product of assigned registers, so A ⊗ K is already in the family tested |
| §4.9 doubling | squares A ⊗ A | again assigned registers; nothing is claimed about indicators going to indicators |
| §4.9 limit stages, union, final dense restriction | sequences of registers, completion | sequences of assigned registers; continuity |
| §4.10 change of width at one prime | none (new predicates in the same system) | nothing to prove |
| §4.11 all places, second lift | one more limit and one more lift | same two arguments, same p |

**39.2, 39.3 — read.** A table of lengths on products determines the closed sublattice generated by cylinders. So the arithmetic diagram can be replaced by a copy in which the functional extends. The density step was redone: a level between 1/3 and 2/3 gives gap ≤ 9·(distance)².

## 3. Multiplying sections by restricting to a diagonal
**40.1 — length count re-derived, rest read.** With seam mass m and energy 𝓔 = o(m): ℓ(S_n)/m = f²(a + b − m + 𝓔/m), and the image K_n has ℓ(K_n)/m ≥ f²(a + b − m). They differ by at most f²𝓔/m → 0, so in the limit only p + q matters.

**41.x — read; estimates redone.**
- *Superharmonicity (41.13).* The Gauss valuation of an ordinary section satisfies (n+1)G(B) ≥ G(B₀) + ΣG(B_i), because its zeros are counted once. The inequality is transported as an inclusion of filtration levels.
- *Excess of orders (41.18).* Σ_P(r_P(f) − λ) ≤ 2A + Cλ. If not, take a pencil fibre over a large integer z. Two probes cost (2A + Cδ)(log z)/D in width, while the contacts gain R(log z)/D on disjoint places with R > 2A + Cδ, so the output vanishes. The equal split of the contact over the fibre needs the fibre to be one Galois orbit. This is arranged by a total ramification argument, and k is fixed before the list of points.
- *Diagonal restriction (41.20).* The image of a **sum** of narrowed wires has length ≤ δ^b(w∏S_i + O(δ log(2/δ))). Test rectangles have sides α = δ + O(δ²), β ≈ δ². About S/β of them suffice, each of rank wαβ. On P¹×P¹ the exact count is δ(a+b) − δ², in agreement.
- *Samples (41.23).* |U + U′| − |U′| = o(δ^b), so two images that nearly fill the same quotient match. The bound on sums, not on single wires, is what makes this work.

**42.4 — read.** The image of multiplication by a section is cut out by jet and place conditions alone. If the quotient had order e < K(1−δ)m along a component, the restriction to it would vanish to order ≥ Kδm/(2b) on a grid of side N₀. It has degree ≤ CK, which is impossible for large N₀.

## 4. Commuting operators
**44.1 — re-derived.** One sample is a map of rank about m with error o(m). Add N ≈ L/m copies, each acting on its own tensor factor. They commute, and every linear relation is kept.
- *Error:* N·o(m) → 0 at fixed L.
- *Injectivity:* filter each factor by ker e ⊂ S ⊕ im e. On k middle pieces the sum acts as the "add one element" operator on subsets of a k-set. D₀U − UD₀ = (k − 2a) gives injectivity below the middle layer, so the kernel is the fraction 2^{−k}C(k, ⌊k/2⌋) → 0. The number k is binomial with mean ≥ 2cL/(ℓ(S) + m), so let L → ∞ last.

**44.2 — read.** Exact shifts, all poles and countable systems come from successive limits. Linear equations with a solution that is non-zero after every padding are solved by commuting operators, with the designated one injective (the "witness property").

## 5. Equations that force lengths
**45.3 — re-derived.** To prescribe projections on small boxes, measure each box after setting earlier ones to zero and take a partition with nearly maximal ∫v². Refining changes ∫v² by ∫(v′ − v)². If some child had zero pivot when placed last, that would gain m^{−2k}v². So the bad volume is at most L^{k/2}m^k√Δ. On a good parent the operator is onto: tiling n^k translates gives 0 ≤ n^k h ≤ (ns+δ)^k − (ns)^k, so h = 0.

**45.2 — length argument re-derived, mesh presentation read.** ℓ(U∩V) + ℓ(U+V) = ℓ(U) + ℓ(V). Lower bounds on both terms on the left are therefore equalities.

**46.2 — main estimates redone.** The relations only allow cost log 2 for a sum, and the entropy H₂(i/n) is wanted. Pass to (u+v)^n and divide out the gcd d_J on each dyadic interval J, so the partial expressions stay small: log(c_i/d_J) ≤ |J| log n. The factors multiply back to C(n,i), and log C(n,i) ≤ nH₂(i/n). Used at amount 1/n, the crude cost log 2 per split is harmless.

## 6. No nilpotents and exact bounds
**47.4, 47.6, 47.9 — re-derived.** With loss ℓ(f) = δU − δV + δV_f one has ℓ(f) + ℓ(g) − ℓ(fg) = loss of Z_{fg} → V_f ≥ 0. The product rule for losses gives additivity of entropy, exactness, and e(A:B) + δB ≤ δ(A − B). Continuity along decreasing sequences uses one diagonal arrow through all finite stages.

**48.4 — read; scales checked.** It is enough to solve finite vanishing tests with Σm(P_i) > Σm(Q_j).
- *Cost of an order (48.8).* Imposing order (h′, c′) after (h, c) costs ∫(h′ − h + (c − c′)r)₊ dλ. The lower bound follows a history with independent splits.
- *Survival (48.13).* If z p^n = z(−q)^n for all n with growing gaps, then zp = zq = 0. This is where commutativity is used, and it is why nilpotents disappear.
- *Scales.* β = N^{−.98}, R = N^{−.96}, b = N^{−.20}, δ = N^{−.15}, ρ = N^{−.01}, α = N^{−.75}. The two terms are R²·N·b^{−2} = N^{−.52} and R²N²δρ^{−3} = N^{−.04}, and the shells cost N^{−.5}. All tend to zero, but the second leaves a margin of only N^{−.04}. The argument needs only its sign.
- *Linear auxiliaries.* The shell argument needs degree at most one in them. 45.2 provides exactly that.

**49.1 — read.** Combines 44.2, 45.2, 46.2 with the packets of 48.4.

## Where this rests on the Dec 19 RH paper
| Place | Uses |
|---|---|
| 37.6, 38.2 | H §§4.8–4.16, Prop 4.54, Thm 4.41, Lemma 4.67, Prop 4.115 (15 citations in 38.2) |
| 39.3 | H Thms 4.41, 5.29, 5.62, Lemmas 6.85, 6.101 |
| 48.4 (48.8, 48.10, 48.12) | H §3.4, Defs 3.25 and 3.54–3.58; also the Dec 11 and Dec 12 tensor papers |

So this block has the status of H's Theorem 4.41 and §3.4. H §3.4 is fully covered in `bsd/` (rounds 253–254). H Thm 4.41 was read there.

## What to press
- **37.6 and H's local construction.** The moment formula works inside H's space of aligned tensors (H §§4.12–4.16, Prop 4.54). Those rules are taken from H as stated.
- **The margin N^{−.04} in 48.4.** The exponents are free choices, so a slip would probably be repairable, but this is where a wrong constant would show.
