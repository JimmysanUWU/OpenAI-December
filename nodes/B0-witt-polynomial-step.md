# Polynomial level step for the valued zero estimate (Astra's proposal, proved by C)

**Status:** proved on paper by C on 2026-12-14. Nobody has given it a second read. It is an improvement, not a repair: the release's `Bound.step` (Line/ValuedZeroEstimate.lean L106–137) is correct as it stands with the factor 2^N.

**Claim.** In `Bound.step` the hypothesis `Bound g j ((A·2·B)·(2^N·L))` with B = LN + 1 can be replaced by `Bound g j (2A(2L + 1)·N·L)`, with N = binom(L + r, r), provided L ≥ 1 and the prime satisfies p > L and ((N − 1)M + 1)(2L + 1) ≤ p. (For L ≥ 1 and r ≥ 1 we have N ≥ 2, which §4 uses.) For two Witt variables (r = 2) the level step is then quartic in L instead of exponential.

Notation as in the release: v = μ_s (ordinary), v⁺ = μ_j (enlarged), δ = D p i j, D_k = D p i k = δ^p (`iterate_D`), c the error unit, c′ = M p^j t the cost of one δ in v (`Data.tangent`). The facts used from `Data` are `enlarge` (v ≤ v⁺), `free` (v⁺(δx) ≤ v⁺x), `tangent` (v(δx) ≤ vx + c′), and that v and v⁺ are multiplicative and ultrametric. `commute_D` (Zero/Tangent.lean L40) says all tangents commute.

## 1. Columns and their Wronskians

Fix f of degree ≤ L·p^k. Words longer than L kill f (`supported`). Because tangents commute, a word's value depends only on its multiset of letters, so there are at most N values word(l)f. List them by decreasing length. Choose greedily a basis x_1, …, x_m (m ≤ N) of their span over the constants C of δ in the fraction field.

- An upper tangent D′ applied to a listed value gives a longer word, which is earlier in the list or zero, so D′x_q is a C-combination of chosen columns before x_q.
- Write D′x_q = Σ a_r x_r with a_r ∈ C and r < q. Since D′ commutes with δ and δa_r = 0, D′(δ^e x_q) = Σ a_r δ^e x_r. Differentiating a determinant column by column, each term of D′(A_i) or D′(B_{i,n}) has one column replaced by a combination of earlier columns, so it vanishes. Hence every A_i is killed by all level-k tangents: A_i is `Lower`.
- A_i ≠ 0, by the Wronskian criterion over C, which holds in every characteristic. Its degree is at most i·L p^k ≤ N·L p^k, because δ does not raise degree (`deg_tangent'`).

## 2. Operators and coefficients

Put P_0 = id, y_i = P_{i−1}x_i, u_i = δy_i/y_i and P_i = (δ − u_i)P_{i−1}.

- (δ − u)z = y·δ(z/y), so ker(δ − u_i) = C·y_i. By induction ker P_i ∩ span = span(x_1, …, x_i), and y_i ≠ 0.
- Row operations with the monic P_j give A_i = y_1⋯y_i.
- On span(x_1, …, x_m) we have δⁿ = Σ_{j<m} c_j(n)P_j, with c_0(0) = 1 and c_j(n + 1) = δc_j(n) + u_{j+1}c_j(n) + c_{j−1}(n). This uses δP_j = P_{j+1} + u_{j+1}P_j, and the P_m term vanishes on the span. Restricting to span(x_1, …, x_i) and using Cramer's rule on the triangular matrix (P_j x_q) gives c_{i−1}(n) = B_{i,n}/A_i.

These identities are checked in exact arithmetic in `tools/witt_wronskian_check.py`.

## 3. One error unit per coefficient

- *Enlarged norm.* v⁺(u_i) ≤ 0 by `free`, and δ does not expand v⁺ on the fraction field, since δ(a/b) = (bδa − aδb)/b². The recursion is ultrametric, so v⁺(c_j(n)) ≤ 0 for every j and n.
- *Ordinary norm.* Write c_j = B_{j+1,n}/A_{j+1}. Then v(B) ≤ v⁺(B) by `enlarge`, and v(A) ≥ v⁺(A) − c because A is `Lower` of degree ≤ N·L p^k, which is `Stable.lower`. So v(c_j) ≤ v⁺(c_j) + c ≤ c.
- Only the denominator has to be `Lower`; the numerator needs only `enlarge`.

## 4. Two error units per derivative

For x in the span, D_k x = δ^p x = Σ_j c_j(p)P_j x. Each factor δ − u_i costs at most c′ in v, since v(u_i) ≤ c′ by `tangent`. (`tangent` and `free` pass from polynomials to the fraction field: δ(a/b) = (bδa − aδb)/b², and v, v⁺ are multiplicative and ultrametric.) So v(P_j x) ≤ v(x) + j·c′, and

  v(D_k x) ≤ v(x) + c + (N − 1)c′ ≤ v(x) + 2c,

once (N − 1)M p^j ≤ ⌊p^k/B′⌋ with B′ = 2L + 1. That holds when ((N − 1)M + 1)B′ ≤ p, because p^k = p·p^j, exactly as `hc` in `Bound.step`. The same inequality gives 1 ≤ ⌊p^k/B′⌋ (needed for the rounding step `hround`) and, since N − 1 ≥ 1, M p^j ≤ ⌊p^k/B′⌋, which is `Stable.cheap` for the error unit c = ⌊p^k/B′⌋·t.

Then `Stable.word_bound` becomes v(word(l)f) ≤ v(f) + 2·length(l)·c, and `Stable.advance` becomes max(0, μ_k f) ≤ v f + (2L + 1)c. Its two halves use only this cost bound, `Stable.lower` on a top word, and `Data.recover`, all unchanged. Stability is needed at degree N·L·p^k in place of 2^N·L·p^k. `amplify` with H = A·2·B′ and C = ⌊p^k/B′⌋ then asks for `Bound g j (2A(2L + 1)·N·L)`, which is Astra's L′.

## 5. What changes downstream

- The prime threshold changes from (M + 1)(LN + 1) ≤ p to ((N − 1)M + 1)(2L + 1) ≤ p. Both are polynomial in L and N.
- The certificate prime in `Rational/Certificates.lean` is only required to exist for infinitely many p (`Example.cert` is ∃ᶠ), so the explicit cutoff is unaffected, as Astra says.

## Round 20 (C, 14 Dec): section 1 with real Witt tangents

`tools/witt_wronskian_check.py` (round 10b) tested the identities of section 2 for an abstract derivation. `tools/wronskian_lower_check.py` (ALL PASS) now tests section 1 with the actual Witt tangents over F_p, for one and two Witt variables with s = 2 (δ = D_{0,0}, upper tangents D_{i,1}), p ≤ 7 and L ≤ 3. For random f of weight ≤ L·p it lists the word values by decreasing length, picks the columns greedily by nonvanishing Wronskian, and checks:

- every A_i and every B_{i,n} (n from i − 1 to i + p) is killed by every upper tangent, so both are `Lower`;
- A_i ≠ 0, its weight is ≤ i·L·p, and the number of columns is ≤ N.

Control: taking the columns in increasing word length instead gives partial Wronskians that the upper tangents do not kill (in 35 of 36 cases), so the ordering by decreasing length, which the argument uses, is what makes them `Lower`. No change to the note.
