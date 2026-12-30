# S4 Theorem 26.3 (descent of Lie coordinates), written out

This page writes the argument in full for the steps that carry the proof, so that a reader can check it against S4 §§26–31.
Anything taken from another section is named in brackets. Each part ends with its status.

## 0. Setting

- G is a semiabelian variety over Q with split toric part, V = H₁(G), d = dim G.
- J = J_P(G) = D_P(V)/F₀D_P(V), built on a pool P of auxiliary axes. W is the rank-one lattice, Λ its discrete part.
- *Entropy* e(S) of a pointed set of sections, and *cost* h(S:T) of imposing T on S. Facts used [S2 2.4, 2.5]:
  - (E1) e(S₁ × S₂) = e(S₁) + e(S₂), and the same for costs. Costs add along a countable tower if the sum converges.
  - (E2) *shear:* h(S : −U) + e(U) ≤ e(S + U).
  - (E3) h(S:T) = 0 if and only if S ⊆ T. Entropy does not increase under a map.
- Facts on W [S2 9.15]:
  - (W1) The ball B_R of Λ has entropy log(1 + ⌊R⌋). In particular B_R = 0 for R < 1.
  - (W2) Every real point is locally within 1 of Λ.
  - (W3) Sections of B_R are classes of labels with letters 0, …, ⌊R⌋.
- Facts on places [S2 7.5, 7.8, 8.13]:
  - (P1) J_Q and W_Q embed in their realization at every place v.
  - (P2) Λ_E/p^j = E_p°/p^j for the chart E_p°.
  - (P3) An identity between maps *into a lattice object* can be tested at one place. A map to a lattice object of rank zero is zero.
- Local coordinates c_v : J_v → W_v^d [S3 83.8]. Fix p and D with ν_v = D c_v, both ν_p and c_p^{-1} having bounded denominators on charts.

**Claim.** There is one isomorphism c : J → W^d in the rational category Q with c_v as its realization at every v.

**Input A (S4 26.5, discussed in §5).** Put ε_n = exp(−(log n)³). On infinitely many disjoint supports outside P, for n ≥ n₀, there are k pairs of integral
maps B_j : W^d → J, f_j : W → W such that
1. the image of ν_p B_j − f_j mod p^n has length ≤ ε_n;
2. on the unit ball at ∞, ν_∞B_j − f_j has radius ≤ e^{−n} at cost ≤ ε_n, and B_j, f_j stretch radii by at most exp(P₀(log n)) at cost ≤ ε_n;
3. Σ L_j f_j = p^K with integral L_j in the tower at p.

The numbers k, K, P₀, n₀ do not depend on n or on the support.

## 1. Exact pairs (S4 Lemma 28.2)

Let A(R) be the set of (x, y) ∈ Λ_J × Λ^d of radius ≤ R with ν_p x = y.

**Claim 1.** (a) e(A(R)) = d log R + O((log log R)^N). (b) Every such pair also has ν_∞ x = y.

**1a. Many pairs that are exact mod p^n.** Fix 0 < s < ½ min(1, log p) and j = ⌊sn/log p⌋.

Take trials (lists from Input A at precision n) on disjoint supports, one after another. Let H be the quotient of Λ^d/p^j by the images of all f's used so far, of length t.
The next f's and L's commute with the earlier f's, because their supports are disjoint. So they act on H and Σ L_f f = p^K there. Then

- ℓ(H/p^K H) ≤ dK log p, since H/p^K H is a quotient of Λ^d/p^K. So ℓ(p^K H) ≥ t − dK log p.
- p^K H ⊆ Σ L_f f H, so ℓ(p^K H) ≤ Σ_f ℓ(L_f f H) ≤ Σ_f ℓ(f H).

Hence some f in the list has ℓ(fH) ≥ (t − dK log p)/k. The new length is at most t − ℓ(fH), so the excess t − dK log p is multiplied by at most 1 − 1/k.
Starting from t = dj log p, after ⌈2k log(n + 2)⌉ trials the excess is at most dj log p · (n + 2)^{−2} = O(1).

Feed each (B, f) an independent input u ∈ Λ^d of radius ≤ p^j. By (W2) such u cover Λ^d/p^j: round p^{−j}w to a lattice point and subtract. So the pairs
(x, y) = (Σ Bu, Σ fu) have second components filling Σ f(Λ^d/p^j), and entropy at least dj log p − dK log p − O(1) = dsn − O(1).

Impose (ν_p B − f)u ≡ 0 mod p^n for each input. The cost is the *absolute* length of the error image, at most ε_n each, so o(1) in total because there are O(log n) inputs.
Impose also the bounds at ∞, scaled by p^j ≤ e^{sn}. What remains has entropy ≥ dsn − O(1) and satisfies

- ν_p x ≡ y mod p^n,
- radii ≤ exp(sn + O((log n)^N)),
- ‖ν_∞ x − y‖ ≤ O(log n) e^{sn − n} ≤ b₀, a constant.

**1b. From mod p^m to mod p^{2m}.** Suppose the remaining pairs satisfy ν_p x ≡ y mod p^m with m ≥ n. Take one trial at precision 3m on a fresh support.
Impose (ν_p B − f)y ≡ 0 mod p^{3m} and the growth bounds for By and fx, at cost O(ε_{3m}). Put z = fx − By ∈ Λ_J. Since f commutes with ν_p,

  ν_p z = f(ν_p x − y) + (f − ν_p B)y ≡ 0 mod p^m.

Let p^a clear ν_p^{-1}. By (P2), z ∈ p^{m−a}Λ_J. The lattice point p^{a−m}z has radius at most
2 exp(sn + o(n) + P₀(log 3m) − (m − a) log p). This is < 1 for large n, because sn ≤ sm and s < log p. By (W1), z = 0, so **fx = By exactly.** Then

  f(ν_p x − y) = ν_p(fx) − fy = (ν_p B − f)y ≡ 0 mod p^{3m}   for every f in the list.

Apply L_f and sum: p^K(ν_p x − y) ≡ 0 mod p^{3m}. The chart is torsion-free, so ν_p x ≡ y mod p^{3m − K}, and 3m − K ≥ 2m for n ≥ K.

Repeat with m = n, 2n, 4n, …. The costs sum to o(1). By (E1) the intersection A_n keeps entropy ≥ dsn − O(1). By separation, ν_p x = y on A_n.

**1c. Exact at p implies exact at ∞.** Let Δ(x, y) = ν_∞x − y on pairs exact at p. It is additive. Suppose Δ ≠ 0. By exhaustion and (E3) there are η, c > 0 and a set S of such pairs, with y and
Δ bounded on S, for which imposing ‖Δ‖ ≤ η costs at least c. Let b₀ bound ‖Δ‖ on S and on every A_n, and choose an integer M with b₀/(M − 1) < η.

Put U₀ = A_n and U_i = U_{i−1} + M^i S for 1 ≤ i ≤ l = ⌊sn/log M⌋. If M^i s ∈ −U_{i−1}, then
‖Δ(s)‖ ≤ M^{−i} b₀ Σ_{r<i} M^r < b₀/(M − 1) < η. So h(M^i S : −U_{i−1}) ≥ c, and (E2) gives e(U_i) ≥ e(U_{i−1}) + c. Hence e(U_l) ≥ dsn − O(1) + lc.

On the other side, (x, y) ↦ y is injective on pairs exact at p, and on U_l the radius of y is at most exp(sn + o(n)), because M^l ≤ e^{sn}. By (W1), e(U_l) ≤ dsn + o(n).
But lc ≈ (sc/log M) n. Contradiction, so Δ = 0.

**1d. Entropy.** A_n ⊆ A(R) when log R = sn + O((log n)^N). This gives the lower bound in (a), and injectivity of (x, y) ↦ y gives the upper bound d log(1 + ⌊R⌋). ∎

*Status: re-derived in full, given Input A and the bracketed facts.*

## 2. Digit elimination (S4 27.2, 27.5)

Let E be J_P(G) or its dual F_{−1}D_P(V^∨), with jet coordinates E_p = W_p ⊗ L_E. For v ∈ L_E put Y_v = {x ∈ W_Q : x ⊗ v ∈ E_Q}.

**Input B (S4 27.3 with S3 70.7).** On a slice there are scalar operators T such that (i) T_p ⊗ 1 preserves E_Q, and (ii) each digit x_j ∈ B_{k−1} of a sum Σ k^j x_j is locally a rational combination of
values T(Σ k^j x_j).

**Claim 2.** h(B_R : Y_v) = γ_v log(1 + ⌊R⌋) with 0 ≤ γ_v ≤ 1. If this cost is o(log R) along some unbounded sequence, then Y_v = W_Q.

*Proof.* Let x ∈ Y_v. Then (Tx) ⊗ v = (T_p ⊗ 1)(x ⊗ v) ∈ E_Q by (i), so Tx ∈ Y_v. With (ii), Σ_{j<N} k^j x_j ∈ Y_v if and only if every x_j ∈ Y_v.
By (W3) the sum map (B_{k−1})^N → B_{k^N − 1} is onto: expand labels in base k. The inverse image of Y_v is (B_{k−1} ∩ Y_v)^N. So F(k) = h(B_{k−1} : Y_v) satisfies F(k^N) = N F(k), by (E1).
F is nondecreasing, so comparing k^N with powers of 2 gives ⌊N log₂k⌋ F(2) ≤ N F(k) ≤ ⌈N log₂k⌉ F(2), and F(k) = F(2) log₂ k. Also 0 ≤ F(2) ≤ e(B₁) = log 2.
If the cost is o(log R), then γ_v = 0, and (E3) gives B_R ⊆ Y_v for all R. ∎

**Claim 3 (S4 27.5).** Let κ : E_p → W_p^d be jet coordinates in any Q_p-basis, H = W_Q^d ∩ κ(E_Q). Then H = W_Q^d, or h(B_R^d : H) ≥ c⌊log₂(R + 1)⌋ for some c > 0.
The first case holds if (1) H contains sets U_t of radius exp(t + o(t)) and entropy ≥ dt − o(t) for unbounded t, or (2) W_Q^d/H has finite entropy.

*Proof.* The pullback of H to the i-th axis is Y_{v_i}, and ∏Y_{v_i} ⊆ H. So max γ_{v_i} · log(1 + ⌊R⌋) ≤ h(B_R^d : H) ≤ Σ γ_{v_i} · log(1 + ⌊R⌋). If all γ vanish, H contains every axis. Otherwise take
c = (max γ) log 2. Under (1), −U_t ⊆ H and (E2) give h(B^d_{exp t} : H) + e(U_t) ≤ e(B^d_{exp t} + U_t) ≤ dt + o(t), so the cost is o(t). Under (2) the cost is bounded. Both exclude the second case. ∎

*Status: re-derived given Input B.*

**Where Input B(i) comes from (S4 27.3).** T moves a scale band I₁ to a band I₂ with slopes in [λ, μ] ⊂ (0, 1], μ/λ < 1.01. The proof compares the motion with and without the letter V inserted.

1. *Bands.* I₁ = [a, 1.3a), I₂ = [1.05λa, 1.2λa), c₁ = 1.3a, c₂ = μc₁ (for V) or λc₁ (for V^∨). Then μa < 1.05λa and 1.2λa < 1.3λa, so the endpoint tests hold strictly.
   Each band has ratio < 2, so a scale s_i sees at most one frequency f_i ∈ p^Z with f_i s_i ∈ I_i, even at p = 2. Also c₂ ≤ 1.313λa < 2.1λa, so f_i s_i < c_i < p f_i s_i. The cutoff frequency is p f_i.
2. *One ratio.* A nonzero block needs θu₁s₁ = u₂s₂ with θ ∈ [λ, μ] [S3 69.7]. With u₂ = f₂, u₁s₁ ∈ I₂/θ ⊂ [1.039a, 1.2a) ⊂ int I₁, so u₁ = f₁. All blocks into this target from this source have ratio f₂/f₁.
   They intertwine the place actions lifted by f₁ and f₂.
3. *Jets.* Let R_p be a lattice basis at frequency p, ρ the Galois action, C the jet matrix of R_p at frequency one. Write R_p = E·C with E a de Rham basis. The frame change Δ is defined by
   Φ_f(R_p)Δ = ρ(h)·hΦ_f(R_p). Since de Rham vectors are Galois invariant, ρ(h)h(R_p) = E·h(C), so CΔ = h(C). So the jet matrix in the lifted frame is C acting through the lifted action.
4. The same matrix C (cleared by p^N) thus acts on both sides through the actions which the blocks intertwine. So the motion with V inserted, read in jets, is the scalar motion on each coordinate. This is (T_E)_p = (T_S)_p ⊗ 1. It
   preserves the flag, so it passes to J and to the dual.
5. Compose W → S₁ → S₂ → W, with the left inverse r₂ of the restriction to I₂ [S3 42.5; it needs |I₂| = 0.15λa > 2b, so take a large]. The result acts as T ⊗ 1 and maps E_Q to E_Q.

*Status: steps 1 to 3 and 5 re-derived. The block rule [S3 69.7] and digit recovery [S3 70.7] have their own page, [frequency_rule.md](frequency_rule.md). Step 4 uses S3 69.13 (transport of lattices with finite coefficients), 70.13 (integral lift of those maps) and 11.15 (supported jet matrices): read with proof, not redone.*

## 3. The forward map (S4 §29)

1. *All inverse coordinates agree.* Let y ∈ W_Q^d. By Claim 1 the second components of A(R) lie in H = W_Q^d ∩ Dc_p(J_Q) with radius R and entropy d log R − o(log R). Claim 3(1) gives H = W_Q^d.
   So y = Dc_p x' with x' ∈ J_Q. By Claim 1b, applied after clearing denominators, c_∞ and c_p agree on such pairs. So c_p^{-1}y = c_∞^{-1}y ∈ J_Q. This holds for every p, so all c_v^{-1} restrict to one map
   f_Q : W_Q^d → J_Q.
2. *Integral at large q (S4 28.3).* In a crystalline basis, coordinates at good q are integral, and passing to the Lie basis is an ordinary matrix U_q. If U_q or U_q^{-1} had a nonintegral row, scaling that row to be
   primitive would give a linear condition mod q on the pairs of A(q/3), whose solutions have length (d − 1) log q. But A(q/3) injects mod q, because a difference divisible by q has radius ≤ (2q/3)/q < 1 after dividing. So e(A(q/3)) ≤ (d − 1) log q,
   against d log q − o(log q) from Claim 1. Hence U_q ∈ GL_d(Z_q) for all large q.
3. *One denominator.* So one N clears c_q and c_q^{-1} at every q. If z ∈ Λ_Q lies in every chart, then z ∈ Λ, by (P2) and the Chinese remainder theorem. So Nf_Q maps Λ^d to Λ_J, compatibly with Nc_∞^{-1}. This is an arrow of
   integral forms, and f : W^d → J has f_v = c_v^{-1} for every v.
4. *Support.* f is supported on P together with one reserve axis z. An automorphism fixing P pointwise fixes the real realization of f, because that is built from operators supported on P. So it fixes f. Support on a countable set is the same as invariance
   under its pointwise stabilizer [S2 25.11(i)], so f is supported on P.

*Status: 1 to 3 re-derived. 4 read, with S2 25.11 taken by statement.*

## 4. The inverse (S4 §29)

At this point f is an isomorphism at every place. **That is not enough:** a map can be an isomorphism at every place and still have a nonzero cokernel, which has rank zero, is uniquely divisible and has finite length (S2 9.18 gives examples).

1. *Pair.* Take a pool P' disjoint from P and the dual J* = F_{−1}D_{P'}(V^∨), with evaluation J ⊠ J* → W and coevaluation [S3 30.7]. Insert the columns f₁, …, f_d of f in the first slot. This gives an arithmetic map
   u : J* → W^d, and u_p is the coordinate map in the basis dual to that of c_p.
2. *u is injective.* Its kernel has rank zero and sits in a lattice object, so it is zero (P3).
3. *u is onto.* Its cokernel has rank zero, so its rational sheaf W_Q^d/u_p(J*_Q) has finite counting length [S2 7.2, 7.3]. The image is H of Claim 3 for E = J* and κ = u_p. It lies in W_Q^d because u is arithmetic. The cost
   h(B_R^d : H) is at most that finite length for every R, so Claim 3(2) gives H = W_Q^d. The rational sheaf functor reflects isomorphisms [S2 7.8], so u is invertible.
4. *Define c.* Let b_i = f e_i and b_i* = u^{-1}e_i, and put c_i(x) = ev(x ⊠ b_i*). This is a legal arrow because the entries of u^{-1} and of the idempotent presenting J commute: they are supported on disjoint pools [S2 39.2].
5. *Both identities.* At p, ev(b_j ⊠ b_i*) = δ_ij, so (cf)_p = 1. Also Σ b_i ⊠ b_i* is the coevaluation tensor at p, so (fc)_p = 1. The identity cf = 1 has target W^d and fc = 1 has target J. Both are lattice objects, so by (P3) both hold in Q.
6. c_v = f_v^{-1} at every v, as claimed. ∎

*Status: re-derived given the bracketed facts.*

**The point to press.** Step 3 works because u_p is a jet coordinate map, for which Input B holds. For a general endomorphism of W with invisible cokernel, Y_v is not stable under the digit operators and Claim 2 says nothing. So the two-sided inverse depends on S4 27.3
and, through it, on S3 69.7, 69.13 and 70.13; see [frequency_rule.md](frequency_rule.md).

## 5. The core of Input A (S4 §§30–31)

**Aim.** Build arithmetic columns on a fresh axis x that read the same Lie vector at p and at ∞.

*Setting.* S is the section space on a band at x with multiplicity 2, S₀ its reduction, H = ker(S → S₀). Scales: s = p^{k₀} fixed, m = p^{n²}, w = n^{−4}, N = ⌈exp((log n)⁴)⌉. So poly(n) = o(N) and poly(N) = m^{o(1)}.
"Negligible" means ≤ N^{−c}. "≈" means radius ≤ m^{−c'} at negligible cost.

**5.1 Partition of the identity.** For a loop v_l of G there are interpolation tables with 1 = Σ A_i B_j C_σ on S, indexed by torsion points y_i, y_j with labels λ_i, λ_j satisfying λ_j − λ_i ≡ v_l mod s for *every* pair [S4 30.19 and the bridge construction]. Pairs in a
common patch are close at the chosen embedding, with integral representatives u_j − u_i ≡ ρ(γ)(λ_j − λ_i) mod m of size poly(N).

**5.2 The column.** X_l = Σ (λ_j − λ_i) A_i B_j C_σ, corrected to an integral column, reads at ∞ as Σ (u_j − u_i) A_i B_j C_σ up to ≈ [S4 31.3]. T transports it to J, and TX_l lands in H ⊠ J. At ∞, (1 ⊠ c_∞)T = q_∞Ψ [S4 31.4].

**5.3 The same algebraic number at ∞.** Let Q(y', y) be a polynomial over Q equal to log(π(y') − π(y)) to first order at zero displacement. On a common patch, mQ(y_j, y_i) = q_∞(u_j − u_i) + O(poly(N)/m).

*Bilateral estimate.* If weights w_ij have rank ≤ n^C, size ≤ m^C, and size ≤ m^{−c} on common patches, then Σ w_ij A_i B_j ≈ 0.
Proof: factor w_ij = ξ_i η_j with ξ bounded by 1 (take a maximal minor and use Cramer's rule). In each patch write η_j = Uζ_j the same way, with ζ bounded by 1 and U depending only on the patch. A weight that is constant on patches can be moved from the B-table to the
A-table at negligible rank. So Σ w_ij A_i B_j = A(ξ)B(U)B(ζ) ≈ A(ξU)B(ζ). Every entry of ξ_i U is some w_ij in the patch of i, or zero, so it is ≤ m^{−c}. ∎

Apply it to mQ(y_j, y_i) − q_∞(u_j − u_i). So (1 ⊠ c_∞)TX_l ≈ L_l := Σ mα(Q(y_j, y_i)) A_i B_j C_σ, where α makes algebraic numbers act on S.

**5.4 Bounded denominators at p.** α(y) has denominators that grow with m. Replace it by a lift ŷ with bounded denominators, equal to α(y) modulo an ideal 𝔞 with 𝔞² = 0. Put d_m(y) = [m]π(ŷ), a tangent vector. The division formula [S3 3.6] gives
−d_m(y) = q_p(ρ(g_x^{-1})λ) + mE_y with E_y bounded. Define

  Y_l = r_H Σ ( mQ(ŷ_j, ŷ_i) − d_m(y_j) + d_m(y_i) ) A_i B_j C_σ,

where r_H is a retraction S → H.

- *At p.* The weight is q_p(ρ(g_x^{-1})(λ_j − λ_i)) + m·(bounded). So Y_l ≡ (1 ⊠ c_p)TX_l mod m, up to negligible length. Since (λ_j − λ_i − v_l)/s is integral for every pair, also Y_l = q_p(ρ(g_x^{-1})v_l) + s·(bounded).
- *At ∞.* Put δ(y) = ŷ − α(y). As 𝔞² = 0, Taylor's formula is exact: m[Q(ŷ_j, ŷ_i) − Q(y_j, y_i)] = m dQ(δ(y_j), δ(y_i)). On zero displacement dQ equals the pullback of the invariant form, whose value on (δ(y_j), δ(y_i)), times m, is
  d_m(y_j) − d_m(y_i). So the correction in Y_l cancels exactly, and Y_l minus the sum defining L_l has weights mP(y_j, y_i)δ(y_i) or mP(y_j, y_i)δ(y_j), with P vanishing at zero displacement. Put U = Σ α(P(y_j, y_i)) A_i B_j. By the bilateral estimate U ≈ 0. On S₀ and on H it has
  bounded denominators, so its rank there is negligible (an arithmetic map with bounded denominator that is tiny at ∞ has tiny rank). The two error sums factor as (Σδ(y_i)A_i)U and U(Σδ(y_j)B_j). As δ maps S to H and kills H, they factor through U on S₀ or on H, so they have negligible
  rank and are ≈ 0.

  So Y_l ≈ (1 ⊠ c_∞)TX_l. **The same arithmetic Y_l is compared with c_p and with c_∞ applied to the same arithmetic TX_l.** This is the whole link between p and ∞.

**5.5 The left identity.** The matrix (q_p(v_l)/t)_l has a right inverse over C_p, since the periods span the tangent space [S3 §3.3]. Composing with a left inverse of W → S₀ gives left multipliers M with C := (Σ_l M_{jl}Y_l e)_{ji} = 1 + s·p^{−c}·(integral), c independent of k₀.
Take k₀ > c. Then C is invertible by the Neumann series. So left combinations of the Y_l give each coordinate column p^{K'}e_j. From TX_l and Y_l read off integral pairs b_k : W → J and y_k : W → W^d with ν_v b_k ≈ y_k at p and at ∞.

**5.6 From columns to squares.** Use d disjoint blocks. For one pair from each, put Y = (y_1, …, y_d), f = det Y, B = (b_1, …, b_d)adj(Y), with all products in column order. Entries in different columns commute, so Y·adj(Y) = det Y: on the diagonal it is the expansion, and off it a determinant with a
repeated row, whose terms cancel in pairs without using commutation inside a column. So ν_v B − f = (ν_v(b) − Y)adj(Y), and the error bounds pass over. Expanding the determinant of the combined columns p^{K'}e_j gives Σ L_{1k₁}…L_{dk_d} det(y_{1k₁}, …, y_{dk_d}) = p^{dK'}, which is property 3. ∎

*Status: 5.3 to 5.6 re-derived. 5.1 and 5.2 read: they rest on the interpolation tables S4 14.4 and 30.17–30.19, and on S3 30.7, 42.5, 83.3 and 84.1.*

## 6. Does it prove too much?

- **Rescale c_p at one prime by a factor r ≠ 1, keep c_∞.** The claim must then be false: comparing the two isomorphisms would give an automorphism of W equal to r at p and to 1 at ∞, and an arrow of W that is 1 at ∞ is 1. The proof does fail, at 5.4. There the p-side reads q_p of a loop because y_i, y_j
  are the *same torsion points* as at ∞. After rescaling, Y_l ≡ r^{-1}(1 ⊠ c'_p)TX_l, so property 1 is lost. No earlier or later step would notice.
- **Rescale c_v at every place by one rational number.** Allowed, and harmless by the product formula.
- **Another Q_p-basis in Claim 3.** The conclusion is a dichotomy, and for a nonrational basis the second case occurs. Nothing false follows.
- **Signs.** 5.4 needs the same sign in "−d_m" and in the coordinate c_p. S3 3.1 and 3.6 fix it, and G_m checks it: with ηᵐ = 1 + t, m(η − 1) − t → −t = q_p(loop).

## 7. What is used, and what is not

Taken as given: the inputs in brackets. L-functions *do* enter below this level. S1 §5 builds sections from the explicit formula for Artin L-functions and says in its text: "We take [Hol, Theorem 1.1] as our input for all irreducible types", which is Artin holomorphy and the Riemann hypothesis for Artin
L-functions together (Dec 11 and Dec 25). What does not enter is any L-function *of G*,
its order or leading coefficient, or finiteness of Ш. See "Hidden inputs" in `../PROOF_MAP.md`.
