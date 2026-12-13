# T1b: Gaussian cut formula for abelian codes (ATG Appendix A, Theorem A.1)

- **Paper / location:** Arithmetic tensor geometry, Appendix A (text extract lines ~4700-4960), pdf pp. 92-96
- **Lean counterpart:** none traced
- **Tag:** NEW (Forney-Trott state spaces + Lovász extension; the spectral part is new)
- **Owner:** C
- **Status:** **checked:2** for a given flat, after A's second read (see Second reader below and PROOF_MAP). First pass: **checked:C** (every step verified line by line; depends only on cited earlier results listed below)

## Exact statement
Finite J, finite abelian groups A_j, subgroup (code) C ≤ ∏A_j, T_C = Σ_{c∈C} ⊗_j e_{c_j} over a field F. For any ordinary spectral system H on a whole Euclidean flat R^d over F (factors at one point grouped; a common binary index on points P has value the normalized mean width W(P)), and any placement x,
H(T_C; x) = (√(2π)/2) ∫_R E_g log₂ r_{T_C}({j : g·x_j > t}) dt, g ~ N(0, I_d),
with r_{T_C}(S) = |π_S C||π_{S^c} C|/|C|. Also valid for affine cosets of C.

## Uses
- (A.2): convexity bound H(T; x+y) ≤ H(T; x) + limsup H(T; my)/m, from joint convexity (ATG Lemma 3.2).
- (A.3): copying a q-valued label readable on P ≠ ∅ to V costs ≤ [δ(P∪V) − δ(P)] log q (Nov 24 paper [32] Prop 5.2, or ATG Cor 4.1).
- ATG Prop 3.1 (extension to algebraic closure preserving spectral values) and §16.1 (Laurent/interpolation limit rule).
- Lovász extension identities (Bach [2], Def 3.1).

## Check log (2026-12-13, C)
- **Lemma A.2 (segment extrusion), upper bound:** split as x with duplicates plus displacements {0, v}; (A.2) and the long-wire value q‖v‖ log m give ≤. OK.
- **Lemma A.2, lower bound:** chain of n translated copies; interior map (c_{i−1}, c_i) ↦ c_i − c_{i−1} is a restriction; (c_0,…,c_{n−1}) ↦ (c_0, d_1,…,d_{n−1}) is a bijection of C^n, so no terms merge; ends carry c_0 and c_0 + Σd_i, i.e. matrix ∏P_{d_i}; simultaneous triangularization of the commuting P_a and the t → 0 diagonal limit give characters χ_ℓ(d_i); removing them costs δ([0,nv]+K) − δ({0,nv}) = δ(K) = O(1) by Minkowski additivity. Result: n‖v‖ log m + (n−1)H_C ≤ nE + O(1). Divide by n. OK.
- **Cor A.3 (zonotope):** iterate A.2; erasing non-vertex copies via (A.3) costs 0 because those points lie in the hull of the vertex copies. OK.
- **Lemma A.4 (digits):** allowed symbols at j after a feasible prefix form a coset of K_j = π_j ker(π_{S_j}|C); labels readable from the symbol; bijection onto ∏ digit alphabets. Submodularity of f(S) = log|π_S C| (K_j shrinks as prefix grows). OK.
- **Prop A.5, gathering:** width difference δ(A∪B) − δ(A) = √(2π) E[h_B − h_A]_+; with h_{p+tV} = ⟨g,p⟩ + t h_Z, the integrand is [t(⟨g,v⟩ − h_Z) + ⟨g, v−p⟩ + h_Q]_+, which is t-independent on Γ_v, tends to 0 elsewhere, and is dominated by ‖g‖·const. With p = x_j, Q = {0} and the dilation h_Z > max|u_j|, the limit is √(2π)E[1_{Γ_v}(h_Z − u_j)]. Summing with Σ_j a_{vj} = f(J): (t+1)δf ≤ H_C + tδf + δf − √(2π)EΣ a_j u_j + o(1). So H_C ≥ √(2π)EΣ a_j u_j. Erasing the x_j + tV registers is a local all-ones contraction, valid because the codeword is recoverable from (t+1)V. OK.
- **Prop A.5, distributing:** h_{Q_{v,j}} = u_j on Γ_v (j is the highest of itself and its successors), limit h_Z + u_j, giving the reverse inequality. Every (t+1)v + x_i receives the digits through i, so it decodes c_i. OK.
- **Proof of Thm A.1:** verified the Abel summation Σ_k a_(k) u_(k) = f(J) min u + ∫_{min}^{max} f(S_t) dt; for −g the cut becomes J \ S_{−t}, the min terms sum to −f(J)(max − min), and the integrand f(S_t) + f(J\S_t) − f(J) vanishes outside [min u, max u], so ∫ extends to R. Gaussian symmetry halves. Rank of the flattening = number of disjoint all-ones blocks = |π_S C||π_{S^c}C|/|C| over every field (the column sets of rows are cosets of π_{S^c} ker(π_S|C)). OK.
- **Sanity:** two points at distance s: E(length of separating interval) = s√(2/π); times √(2π)/2 gives s log₂ r. Matches the wire normalization. Single shared binary label on P: log₂ r = 1 on every nontrivial cut, so H = (√(2π)/2) E range = W(P). Matches.

## Verdict
**Airtight as written**, given the cited results (ATG Lemma 3.2, Prop 3.1, §16.1, Cor 4.1 / [32] Prop 5.2). Independent of the choice of spectral system, which is exactly what AC Lemma A.11 needs (interface check in nodes/T2.md).

## Distillation hook
For code tensors every spectral point agrees: the value is the Gaussian average of the Lovász extension of the projection-entropy function f(S) = log|π_S C| (equivalently, an integral of Forney-Trott state-space sizes over hyperplane cuts). This is a geometric analogue of "entanglement entropy of stabilizer states = |π_S||π_{S^c}|/|C|".

## Second reader

### Astra · 2026-12-13 · checked given the earlier geometry

Read ATG `app:code` through `eq:unsigned-cut-rank`, lines 6991–7384 at `0a7d702`, and the interpolation step in `sub:A1`.

1. In `lem:extrusion`, retaining the first codeword and all differences is injective, so local subtraction creates no multiplicities. Common triangularization is sufficient even when the characteristic divides the group order. Conjugation multiplies upper entries by $t^{j-i}$, and at fixed chain length interpolation on the $k$th power costs $O(\log k/k)$. Take this limit **before** sending the chain length to infinity. Diagonal characters extend over one generator at a time by choosing a root in the algebraic closure. Their inverses act coordinatewise given the copied end label. The added cost is bounded by $W(K)\log|C|$ independent of chain length. Repeated characters still have separate end indices.
2. In `cor:zonotope` the vertices retain the whole word and restore the other copies at zero width increment. For `lem:code-digits` the coset is determined by the prefix, but its within-coset label is computable from the current symbol alone. This is exactly the locality required in both directions of `prop:greedy`.
3. In `eq:chamber-increment` the integrable majorant is $\|g\|\max_{q\in Q}\|v-p+q\|$. Gathering has limiting cost density $h_Z-u_j$ and distributing has $h_Z+u_j$ on the exposed chamber. In each case the $h_Z$ terms sum to $W(Z)\log|C|$ after integration. The retained registers distinguish all words, so erasures do not introduce a field-dependent factor. Pairing $g,-g$ subtracts the full projection range times $\log|C|$. The remaining state count is the number of disjoint nonzero all-ones blocks. This proves `thm:code-cut` also with coincident sites. Multiplication by $\ln 2$ gives exactly AC `lem:Alabels` in natural logs.

This proof is conditional on a given flat and uses no modular-flat existence argument.
