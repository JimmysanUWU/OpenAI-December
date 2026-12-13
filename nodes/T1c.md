# T1c: Existence of modular spectral flats (ATG Theorem 5.8), and the two-error bound (ATG Thm 1.1 / 8.1)

- **Paper / location:** Arithmetic tensor geometry, statement §5.2; proof §§6-15 (text extract lines ~880-3800). Two-error bound Thm 8.1 (§8), Thm 1.1 completed at end of §15.
- **Lean counterpart:** none
- **Tag:** NEW (Part II); ADAPT of the Nov 24 paper [32] §§8-16 (Part III)
- **Owner:** C+A
- **Status:** partial. **checked:C** for §§6-8 (Thm 6.1, Lemma 6.2, Lemma 7.1, Thm 8.1, Thm 8.3, Cor 8.4, Cor 8.5), Lemma 5.10, Cor 5.11, Lemma 9.2, the k = 1 base estimate, §10.2 squared-width bound (10.2), §10.4 repacking statistics, and the final contradiction in §15. **read at outline level only** for the compression, routing and controller construction (§§10.3, 10.5-15), which transplant [32] §§8-16.

## Why this node is load-bearing
AC Lemma A.5 starts from "the rational modular plane of [34, Theorem 5.8, d = 2]". So **every Dec 12 flagship result rests on ATG Theorem 5.8 for d = 2**, i.e. on the induction step from a modular line (k = 1) to a modular plane. If this step fails, H in AC Theorem A.1 has no starting point.

## Proof architecture (as read)
1. §6 Thm 6.1: in a modular k-flat, an approximation A_m of a shared-label product Y_m with spectral bound c_m and error 2^{−ω(m)} (or a divisible + small error with denominator exponent h_m) has c_m + ∆(S) log₂(2 + h_m) ≥ w_m − o(m). Via Lemma 6.2 (from a subsequence of approximations to a modular comparison T ⪯_M X′, contradicting H_*(X′) < H_*(T)).
2. §7 Lemma 7.1 (boundary flux): an approximation of a boundary tensor whose support is determined by incoming legs needs uniform bound ≥ flux. Moves (exterior multiplication/contraction interpolation) and copies (Vandermonde zero tests) act by integer maps, so both errors survive.
3. §8 Thm 8.1: θ(w − P_k(Z)) ≤ αK_L + βK_G + ∆(S)h(θ, α, β). Box of tiles joined by mod-q parity checks (a normal realization of a group code), random signed permutations kill cross terms, divisibility handles G.
4. §9: if no modular (k+1)-flat, cube exclusion (Prop 5.7) gives a uniform gap. Theorem 9.1: an accelerated program R̂ with R − R̂ = C + G + L on rails, P_k(C) ≤ (2 − d*)E.
5. §§10-14: compression of internal wires (six-point substitution with J = 31/16 from [32] Lemma 12.2 + CAT(0); degree restoration via bounded-degree port graphs from cube exclusion; repacking; halving loads; address shortening by tagged permutation routing).
6. §15: a controller programmed through the original network's pins executes the compressed sum and adds I, so Z(u) = I + F(u); self-reference handled as in [32] §16.3 (Kleene recursion). Then I − C ∈ 2^{20E}Z + [−2^{−18E}, 2^{−18E}] with denominator exponent E·h^{O(1)}, and Cor 8.5 gives P_k(C) ≥ 2E − O(log h), contradicting P_k(C) ≤ 2E − d*E/2.

## Check log (2026-12-13, C)
- **Lemma 6.2, divisible case:** threshold r = ⌈b/R⌉ with R = ⌈4 + 4h_n/n + 4/δ⌉ gives h_n(r − 1) < nb/4, so words with < r factors A land in D^{⌈Mnb⌉}Z after multiplying by D^d U with d > (M+2)nb; at most R + 1 generations; history length b log₂(2R+3) + b + O(log b) ≤ b log₂(2 + h_n) + O_δ(b). Consistent with k₀ ≥ limsup log₂(2 + h_n)/n. OK.
- **Thm 6.1 reduction:** X′ = X ⊗ D_S(2^{k₀}), H_*(X′) ≤ sh + O(1) + k₀∆(S) < H_*(T) by the choice s + (ℓ + ξ)∆(S) < y. Max over subsets P captures t_f. OK.
- **Lemma 7.1:** pole construction (sum of signed normals gives a unique maximizing pole per chamber); telescoping copy costs Σ r_j(∆(A_j ∪ C_j) − ∆(A_j)) → ∆(P)a − F_B; outer diagonal (H+1)∆(P)a minus adjusted bound ≥ F_B − M − o(N). Interval-splitting move: weights (1 − t), t cancel the r-terms, excess O((N/h + 1)(2^{−s}h + s)). Vandermonde zero test on consistent input forces g = i and all v_j equal. All maps integer, so both errors pass through with 2^{O(N)} amplification. OK.
- **Thm 8.1:** binomial tail Σ_{j>ln} C(n,j)ε^j(1+ε)^{n−j} ≤ ((1+3ε)2^{−l})^n < 1 since l > α; Gram identity E V̂*V̂ = (‖V‖²_F/d_in) I for random signed permutations; divisibility exponent (uQ − (1−u)B)n with u > β; ratio monotonicity d/dp_L[h(p)/p_Z]·p_Z² = −(1−p_G)log p_L − p_G log p_G ≥ 0 (verified); flux of the parity-check box equals N·w_* exactly. OK.
- **Cor 8.5:** χ = 0 (origin on every segment); ε ≤ 2^E 2^{−4E}/2^{E/2}; h(θ, α, β)/θ = O(1 + log₂(1 + B/E)). OK.
- **k = 1 base step:** Thm 2.1 gives rank ≥ (1 − o(1))2^E·4E/(B + 4E); value 2 log₂ rank ≥ 2E − 2 log₂(1 + B/(4E)) − o(1). OK.
- **Lemma 9.2:** window cutoff 2^{bU}2^{−z−(b+2)U} ≤ 2^{−z−1}; low discard 2^{3bU + z − c_Lδ U/q*} ≤ 2^{−z−1} with c_Lδ/q* ≥ 5b + 1 and z ≤ bU; high exponent ≥ 2bU − z ≥ z. OK.
- **(10.2):** ‖w_sup‖_q ≤ λ′(‖b‖_p + m) + C f, and the slack J′ − λ′² absorbs the cross term. OK.
- **§10.4 statistics:** exceptional-base fraction ≤ D²R²/H_hi by Chebyshev on slice means; Σ_G E(S_G − t_vµ_v)² ≤ 2nM₂² from the character-sum shear bound (10.6) and t_v ≤ R. OK.
- **§15 final contradiction:** E = 2^{h+o(h)}, so d*E/2 ≫ O(log h); denominator exponent E h^{O(1)} meets log₂(B + 1) = o(E). OK.

## Transplant points for the second reader (highest priority)
1. **RESOLVED 2026-12-13 (see nodes/T0.md): holds.** **[32] Prop 11.2 / Lemma 11.3 (port graphs) applied to modular spaces.** ATG states the proposition is for ordinary spectral spaces over a finite field and argues it transfers because the Grassmannian argument only uses CAT(0) quadrilateral comparison plus uniform cube exclusion (B_b ≤ (b − ε_b)B_1). This must be checked against [32] §11 directly.
2. **RESOLVED 2026-12-13 (see nodes/T0.md): holds.** **[32] Lemma 12.2 (six-point inequality with J = 31/16).** Used for modular spaces "since Prop 5.7 supplies the requisite CAT(0) metric". Check that [32]'s proof of Lemma 12.2 uses only CAT(0) and not other properties of ordinary spectral spaces over a specific field.
3. **[32] §§13-16 slot assignment, routing and controller.** ATG adds precision bookkeeping (both error levels tracked through every substitution). The bookkeeping lemmas (5.10, 5.11, 9.2) check out; the claim that every later step only multiplies path weights by 2^{O(·)} within the stated windows has to be read step by step in §§10.5-14.
4. **Self-application (§15.4).** Same as [32] §16.3. Check the time and advice bounds are independent of the program bits, as claimed.

## Verdict
Part II (§§6-8) is airtight as written, given T1a. Part III is consistent at every point I checked, but I have not verified it line by line. **Not yet airtight.** Combined with T0, this is the single deepest dependency of the whole release.

## Distillation hook
Existence of "modular spectral flats" is proved by contradiction through computation: if the (k+1)-cube cannot be realized, wire networks can be compressed (energy factor 31/32 per round), so a short network computes the identity on rails, which the two-error lower bound in dimension k forbids. A geometric statement (Euclidean flats exist) is equivalent to a complexity statement (no super-efficient compression of tensor networks).
