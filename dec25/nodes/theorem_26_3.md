# S4 Theorem 26.3: arithmetic Lie coordinates

**Statement, in plain terms.** V = H₁(A), D(V) its de Rham object, J(A) = D(V)/F₀D(V). W is the rank-one lattice of sections, whose radius-R ball
has entropy log(1 + ⌊R⌋). There is an isomorphism c_A : J(A) → W^g in the rational category which at every prime, and at infinity, is the Lie
coordinate given by a fixed basis of Lie A.

**Why it gives δ = 0.** The product formula S2 7.10 says that an isomorphism of arithmetic objects changes total log volume by zero.
Applied to c_A, the sum of the local discrepancies λ_v is zero, and that sum is δ.

## Forward direction
| Step | Claim | Status | Note |
|---|---|---|---|
| 26.5 | Integral maps B_j, f_j with Σ L_j f_j = p^K, close to the coordinate at p and at ∞ | re-derived | See below |
| 28.2 filling | A ball is filled by ⌈2k log(n+2)⌉ trials up to O(1) length | re-derived | Each trial cuts the excess by the factor 1 − 1/k |
| 28.2 exactness | Precision m improves to 2m, then to 3m − K | re-derived | z = fx − By lies in p^{m−a}Λ with radius < 1, so z = 0. Needs s < ½ min(1, log p). |
| 27.2, 27.5 | An additive cost F with F(k^N) = N F(k), monotone, is F(2) log₂ k. If it is o(log R) it vanishes. | re-derived | Uses 27.3 |
| 27.3 | Moving leg: at most one p-power in each band | arithmetic re-derived, rest read | With I₁ = [a, 1.3a), I₂ = [1.05λa, 1.2λa), μ/λ < 1.01. Holds at p = 2. |
| 28.3 | The map is integral at almost all primes | read | Entropy d log q against (d − 1) log q |

**Inside 26.5 (S4 §§30–31).** Re-derived: the sign on G_m; the congruence of digits λ_j − λ_i mod s for every pair; the choice m = p^{n²}, w = n^{−4},
N = ⌈exp((log n)⁴)⌉ against ε_n = exp(−(log n)³); rank tests 31.2; the bilateral estimate 31.5; 31.7; the Taylor cancellation and both factorizations
in 31.8; the Neumann series for k₀ > c; the adjugate identity with column-ordered (noncommuting) entries; the rounding lemma 30.12.
Read only: 30.13, 30.6, 30.17–30.19 and the tables 14.4.

## Inverse
1. Bound denominators at all places, so f is defined over the rational category.
2. Remove the auxiliary axis, so f has its support on A's own axes (read).
3. At every place f is the Lie coordinate, so its kernel and cokernel are invisible at every place: rank zero, uniquely divisible, finite length.
4. If the cokernel had positive length, 27.5 would give error growing like c·log R with c > 0, more than any finite length. So f is onto. The same
   count on the pairing, taken on disjoint pools, gives the other side.
5. The inverse built from evaluation and coevaluation satisfies both identities, because each is an identity of lattice targets and can be tested at one place (S2 7.8).

Steps 1, 3, 4, 5 follow given S2 7.8, S2 9.18 and S3 30.7.

**Why step 4 is not automatic.** Invisible cokernels do exist for general endomorphisms of W (S2 9.18). The argument excludes one here only because f
is a jet coordinate map, for which the shear rule of 27.5 holds. So 27.5 is where the proof could have failed, and its hypotheses were checked for this f.

## Does it prove too much?
- **Rescale the coordinate at one prime p by u ∈ Q_p^×.** If the theorem survived, δ would shift by log|u|_p and every value of δ would be provable.
  It does not survive. The estimate at p uses that q_p of a period and Q(y_j, y_i) are the same algebraic number up to an integral error, and the estimate at
  infinity uses the same Q(y_j, y_i) in C. Multiplying one side by u breaks 26.5(1).
- **Rescale all places by one rational number.** Allowed, and harmless by the product formula.
- **An arbitrary Q_p-basis in 27.5.** The conclusion becomes a dichotomy: only the rational directions survive (S4 29.3). Nothing false follows.
- **What carries the arithmetic.** The normalization of local lifts (S3 3.1) and the division formula (S3 3.6). Signs were redone there.

## Verdict
No gap in the core argument, given the imports. The verdict on the imports is in `../PROOF_MAP.md`.
