# Paper I's main theorem on sections (S1 53.1), written out from §50 on

S1 53.1 says that one tensor category contains section objects Γ(p) for all poles p, with length w(p)₊, Γ(p) ∩ Γ(q) = Γ(p ∧ q), the jet laws at every algebraic point, an entropy inequality for intersections, and the "sharp pair" property on two axes.
About half of the results under S4 26.3 sit below it. The proof has three layers. This page covers the top one, §§50–53, where the jet laws are shown to be rigid and the category is built. It takes from below:

- **A local system (S1 49.1):** commuting operators on grids and spectral packets with products. The proof of 49.1 was read; what it rests on (§§36–48) was not.
- **Laws of sections (S1 14.6, 14.9) and the first sharp system (S1 33.1, 34.1, 41.4).** All read. The link to the Dec 19 RH paper sits here (17.6, 15.12).
- **Limits (S1 4.3, 4.5) and stability of sharpness (35.3).** Statement only.

## 1. The entropy inequality (S1 51.2)

**Statement.** Independent inputs X_j are known on sets A_j of sectors, and outputs Y_b must be predictable by each sector in B_b from its inputs and earlier outputs. All outputs together recover all inputs. If p(A) is the length of the intersection of cuts L_i, i ∈ A, then Σ_j p(A_j)Ent(X_j) ≤ Σ_b p(B_b)Ent(Y_b | Y_{<b}).

**1a. Scores of powers are exact (S1 51.4, 51.7).** Sections multiply, with no nilpotents, and frequencies add. For a flag F with g(xy) ≥ g(x) + g(y):
- x ↦ x^k sends level s on (I, a) into level ks on (kI, ka) with zero fibre {0}, so |F_s(I,a)| ≤ |F_{ks}(kI,ka)|. The total lengths agree and so do the means, so the lengths are equal for every s.
- Suppose g(x^l) ≥ ls. Let A be level s and X = {x : g(x^l) ≥ ls} ⊇ A. For x ∈ X and y ∈ A, group the factors x in blocks of l: (x − y)^k has score ≥ ks − C₀ with C₀ independent of k. The power map gives
  e(X:A) + |A| ≤ δ(X − A) ≤ |F_{ks−C₀}(kI)| = |F_{s−C₀/k}(I)| → |A|. So X = A, and **g(x^l) = l·g(x)**.
- Hence the length of a simultaneous level at zero on a band is additive and dilation invariant, so proportional to log(end/start).

**1b. One charge per bit (S1 51.8).** Take fair bits and binary outputs. The idea is to make the bits satisfy x² = mx, with a small-frequency section m in place of 1, to encode the outputs as polynomials, and to show that all variables must vanish.
Put k_i = 2^ik, ε = k^{−1/2}, J = (1+ε, 2−ε), a₀ = 1/k_n, L = (a₀, 1). For each input take H_i ∈ V_J in the assigned levels, u_i ∈ V_{J/k_i}, v_i ∈ V_L. The bands J/k_i are disjoint. Put m = Σu_i and x_i = H_i + v_i.

| Condition | Cost | Balanced by |
|---|---|---|
| u_i^{k_i} = H_i | \|V_J\| | \|V_{J/k_i}\|, equal by dilation |
| x_i² = m x_i below frequency 2 | \|V_{2L}\| | \|V_L\|, equal by dilation |
| high part of output b is zero | p(B_b) + o(1) | nothing |

- *Low part follows from high part.* If z² = m^h z and the part z_h above frequency 1 has score ≥ −O(1/k), so does z. Otherwise write z_l² = m^h z_l + m^h z_h − 2z_l z_h − z_h². If g(z_l) < min(g(z_h), g(m^h)), every term on the right has score > 2g(z_l), but the left side has score exactly 2g(z_l) by 1a.
- *Prediction bounds the cost.* At a sector in B_b the output is a polynomial in things of score ≥ −O(1/k), so its high part already lies in the intersection of the assigned levels lowered by O(1/k).
- *Recovery kills everything.* After all outputs are imposed, m^p x_i has no part above 1 + ε. As p/k < ε, that part is all of m^pH_i. So m^p u_i^{k_i} = 0 without truncation. In (Σu_i)^K with K = Σk_i some exponent is ≥ k_i, so m^{p+K} = 0, so m = 0, all u_i = 0, all H_i = 0, and v_i² = 0 gives v_i = 0.

So the initial dimension is at most the total cost. The balanced terms cancel, which leaves Σp(A_j) ≤ Σp(B_b).

**1c. From bits to entropy.** Use blocks of length N. A list of N^{O(1)} position permutations makes every input tuple jointly typical for at least one entry, since a random one works with probability ≥ N^{−C} by independence. Announcing which costs O(log N). Then output b needs N·Ent(Y_b | Y_{<b}) + O(log N) bits. Divide by N. ∎

*Status: re-derived, given the packets of S1 49.1 and the cost rules on a site.*

## 2. Independence by maximality (S1 52.6)

**Statement.** Suppose the lengths of labelled cuts are exchangeable over the axes, each label is independent of every linear condition on other axes, and the entropy inequality holds. Then there is a tensor category in which *all* linear conditions on disjoint axes are independent, with the same prescribed lengths.

**Argument.**
1. *Choose a model.* The tables of lengths of all solution objects form a compact set. Well-order the systems and maximize lexicographically.
2. *Split.* Let K be a cut on some axes, a = ℓ(K)/m. For a system on the other axes let u be its length, and u₊, u₋ its lengths recomputed on K and on the quotient. Solutions restrict exactly and map into solutions on the quotient, so u ≤ a·u₊ + (1−a)u₋.
3. *Compare.* If both sides satisfy all hypotheses, each has a table lexicographically ≤ the maximum. At the first system where one differs, both are ≤ u and one is < u, against step 2. So all agree and every inclusion is an equality.
4. *Conclude.* The recomputed solution object on the quotient has length (m − ℓ(K))ℓ(B), so ℓ(K ⊠ B) = mℓ(B) − (m − ℓ(K))ℓ(B) = ℓ(K)ℓ(B).
5. *The hypothesis in step 3* is the entropy inequality on each side. This is done twice: first for K a level of a flag, by grading along fine levels (52.9), then for arbitrary K, where the first case makes grading commute with sums and joins of flags.
6. *Tensor category.* Independence makes the rectangle product exact. Sum over ordered decompositions of finite axis sets and put ℓ_t(E) = Σ t^k ℓ(E_[k])/k!. Then (t^k/k!)·C(k,i) = (t^i/i!)(t^j/j!), so ℓ_t is multiplicative.

**Why entropy is preserved in step 5.** The inequality for levels is equivalent to one for mean scores (52.7). One direction uses private copies of information. Raising a constant floor from u to u + d changes the mean of a join by the integral of the fraction below it, and with b_j = n^{−2j−1}, ρ_j = n^{−2j}, d = n^{−2m−2} the errors b_j/ρ_j, ρ_j/b_{j−1} and d/b_j are all ≤ 1/n.
Mean scores can be integrated separately above and below a level of Z after adding a large multiple RZ. This is where the two sides separate.

*Status: steps 1 to 4 and 6 and the bookkeeping of 52.7 re-derived. 52.9 (grading commutes with sums and joins in the limit): its two estimates d² loss ≥ η²/2 and the boundary bound redone, the induction read.*

## 3. Assembly (S1 53.1)

1. *Independence of labels (53.3).* For a cut D on axes A and a system Y on other axes, let Y(B) be the solution object with the A-interval equal to B. Subdivision and translation make ℓ(Y(B)) proportional to vol(B), so Y is again a realization on A, and D takes the same fraction in it. So ℓ(D^k ∩ Y) = ℓ(D)ℓ(Y).
   In the opposite category k − ℓ(D^k ∨ Y) = (1 − ℓ(D))(k − ℓ(Y)).
2. *Exchangeability.* Average over permutations of n axes, then let n → ∞. The fraction for a single label does not depend on its place, so step 1 survives averaging.
3. *Apply 52.6* with t the width of the top. The two-axis wire J(p, q) lies in Γ(p) ⊗ Γ(q) and has the same length w(p)₊w(q)₊, so they are equal.
4. *Remove the top.* Tops of width i(1 + π(i) + 2i) exhaust all poles; one free ultrafilter does it for all poles, levels and curves. Sharpness passes by 35.3, which needs no common threshold.

*Status: re-derived given 33.1, 35.3, 4.3, 4.5 and 49.1.*

## 4. Rigidity on one axis (S1 50.4)

**Statement.** Take *any* system W(p, a) of length L·w(p)₊∏a_i with commuting operators T(σ, r) for the sections σ of the curves, multiplicative in σ and r, with the expected bounds and an approximate addition rule. Then it has jet filtrations at every algebraic point, and all their joint laws with the place filtrations are the
ones on ordinary sections. This is what lets step 3.1 pass to new systems cut out by linear equations.

**Argument.**
1. *Local coordinates (50.7–50.9).* At a good split prime v over ℓ take sections u, e of degree D whose leading Taylor terms sit at index D and 0. The images of T(u, t/D) and T(e, (A−t)/D) split the local quotient of width A. So a vector at v has a depth z and a position y ∈ [0, A], and a local score min(h, z + βy) with 0 < β < 1.
2. *Shift of score (50.11).* T(σ, r) raises the score by at least r·min_I(ν(c_I) + β·I), with c_I the Taylor coefficients of σ, and by exactly that when the least term is unique.
3. *Lower bound (50.12).* Let ℓ_t be the reference length of a level t of an expression f. Ordinary sections of degree na provide a set Y_n with log #Y_n = (ℓ_t + o(1))·n·M_n·d whose differences all satisfy the tests at s < t.
   - For each difference take the coefficient of least valuation j·log ℓ and least index I. Let q_n be the number of positions (j, I) that occur. Reading the base-ℓ digits at those positions separates Y_n, so #Y_n ≤ ℓ^{q_n}.
   - Pick one difference σ per position and map a small object of widths λ²/n and pole width ω_vλ²log ℓ/n into W by T(σ, λ/n), with λ < 1 and 1 − λ ≍ n^{−1/2}. The scores of the images lie in the intervals (log ℓ/n)[λj, λj + λ²] and, coordinate by coordinate, [λI_i, λI_i + λ²]/n. These are disjoint because λ² < λ.
     A cancellation would need two terms of equal least score, so the direct sum embeds.
   - Its length is q_n·L(λ²/n)^{b+1}·log ℓ/d ≥ L·λ^{2(b+1)}·(log #Y_n/(nM_nd))·(M_n/n^b) → L·ℓ_t·∏a_i. All images lie in the level s' < s. So every upper level is at least as long as the reference.
4. *Equality.* If f and g have the reference laws, f + g has the reference mean, and its upper tails dominate, so they are equal. Applied to min(f − s, 0) + min(g − t, 0) ≥ 0, this gives every joint tail [f ≥ s] ∩ [g ≥ t]. Induct on the expression.
5. *From local scores to jets (50.13).* Put [J ≥ s] = ∩_v [f_v ≥ s] over infinitely many primes v. If a reference section meets the local tests at k primes with kβ(s − s')/(2[F:Q]) > C, its Taylor coefficients up to depth s' would have total valuation too large for the product formula, so they vanish. So finitely many primes approximate the jet uniformly, and the laws pass to the limit.

*Status: re-derived given the counts S1 14.6 and the certificates 14.12–14.13, which are read.*

## 5. What to press

- **Products without nilpotents.** The entropy inequality needs a commutative algebra of sections with no nilpotents and with exact bands. It comes from S1 48.4, which rests on the tensor functional of §§36–39 and, below that, on the Dec 19 RH paper. Now read, with the key steps redone: [paper_I_products.md](paper_I_products.md). No gap. It remains the longest chain of estimates in the paper.
- **The two systems are not circular.** The first sharp system (34.1) gives lengths, the operators are built on copies of it, and 53.1 builds a second system. Nothing in §§50–53 uses 53.1, except an outlook to 56.1.
- **The places enter through the product formula twice,** in step 4.5 and in the scalars T(α, r). A system in which one place carried a wrong weight would fail the second hypothesis of 50.4, since T(α, r) must be an isomorphism onto an object of the same width.
