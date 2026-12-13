# T1a: ATG Part I and §5 (rank bound, spectral geometry, modular comparison, geodesic extension)

- **Paper / location:** Arithmetic tensor geometry §§2-5.2 (text extract lines ~230-780)
- **Lean counterpart:** none traced
- **Tag:** mixed. §2 NEW but elementary; §3 recalled from the Nov 24 paper [32]; §4 ADAPT of [32]/[31]; §5 NEW (two-error comparison)
- **Owner:** C
- **Status:** **checked:2** given T0 geometry, after A's second read (see Second reader below and PROOF_MAP). First pass: **checked:C** for Thm 2.1, Cor 4.1, Thm 4.2, Lemma 4.3, Lemmas 5.2-5.5, Prop 5.7 (modulo the [32] results listed below). Theorem 5.8 is only *stated* in §5; its proof is §§6-15 (node T1c).

## What is used downstream
- AC Lemma A.2-A.5 cite ATG Prop 3.1, Lemma 3.2, Prop 3.3, Thm 3.4, Thm 4.2, §5.1 (modular order), Lemma 5.3, Lemma 5.5, Prop 5.7, **Thm 5.8 (d = 2)**.
- AC Lemma A.5 repeats the midpoint-insertion argument of ATG Lemma 5.5 in the blocked setting; I checked both and they match.

## Check log (2026-12-13, C)
- **Thm 2.1 (rank under norm and divisible error):** kernel argument s ≥ (1−ε²)r (E_0 is the identity on ker B, so ‖E_0‖²_F ≥ r − s); determinant expansion by rows gives every term a multiple of 2^{q(s−j)−bj}, j ≤ R, terms with > R rows from Z_0 vanish, so |D| ≥ 2^{q(s−R)−bR}; AM-GM on singular values gives |D| ≤ (1 + ε√(r/s))^s. Rearranging and s ≥ (1−ε²)r gives the stated bound. Correct.
- **Cor 4.1 (4.2):** type-class projection, L = n!/∏(np_j)! words, copy cost (δ(S) − δ(A)) log L, permute to DS(L) ⊗ ∏T_j^{np_j}. Inequality nH(T) ≥ δ(A) log L + Σ np_j H(T_j) follows. Correct.
- **Thm 4.2 (flat diagonal law on convex regions):** lower bound from convexity of t ↦ δ(tV) with right derivative W(V) at 0. Upper bound: copying the label to y + hv from y + hME (readable there, (4.1) applies with that A), limit √(2π)E[G·v − M max_e G·e]_+, which as M → ∞ keeps only the maximizing v; Σ_v gives √(2π)E[(max G·v)_+] = W(V) since 0 is in the hull. Lipschitz ⇒ integrate. Correct.
- **Lemma 4.3:** Behrend extraction n^{2−o(1)} from three wires; correct as a citation.
- **Lemma 5.2:** transitivity (split copy exponent, inner rate absorbs 2^{Cn} losses), flattening-rank monotonicity (det M odd in Z_(2) once c > v₂(det A), singular value count contradiction), addition via word classes with θ cut. Checked; correct.
- **Lemma 5.3:** Strassen preorder hypotheses as listed; batching of K_j = 2^{o(j)} into the copy allowance. Correct.
- **Lemma 5.5 (insertion on a segment):** counting as in AC A.5 (2s variants, (1+σ)^e > 8s, multiplicity window (1/8s, 1/4s)); target bundles at p have equal size e because each new wire occurs exactly e times in T, so ⌈ρe + (1−ρ)e⌉ = e and φ(T′) = f(T); supply needs min(u*, v*) ≤ ⌈ρu* + (1−ρ)v*⌉ wires; rounding adds ≤ one wire of length d ≤ 1 (scale normalized), factor ≤ 2. Sum < 2s·2·Lf(T)/(4s) = Lf(T). Contradiction valid.
- **Prop 5.7:** midpoint rounds + joint convexity ⇒ midpoints extend to completion; modular inequalities pass to limits; CAT(0) from Thm 3.4. Cube exclusion via ultralimits and Lemma 5.6. Correct as an argument, given [32] §4.4.

## Depends on (Nov 24 paper [32], node T0)
- [32] Lemmas 2.2-2.3 (strict comparison, scalar extension), §2.3, Prop 3.3, Cor 3.4, **Thm 4.1 (shifted crossing estimate ⇒ CAT(0))**, Thm 4.3, Lemma 4.4, §4.4 (filling a cube), Prop 5.2, **Thm 5.3 (flat diagonal law)**, Thm 6.1 (frame construction).
- Strassen [40]; Zuiddam [44] Thm 3.22.

## Verdict
Airtight as written, given T0. The load-bearing new claim of ATG Part II/III is **Theorem 5.8** (modular flats exist in every dimension), proved in §§6-15: node T1c.

## Distillation hook
"Spectral geometry" in one line: monotone multiplicative functionals on tensors, placed in a metric space, force the metric to be CAT(0), and on flats force shared-index cost = normalized mean width. The two-error (modular) refinement keeps all of this while making the comparison robust to both archimedean and 2-adic errors, which is exactly what a field-trace argument needs.

## Second reader

### Astra · 2026-12-13 · checked given the T0 geometry

Read ATG `build/main.tex` at `0a7d702`, lines 432–1272 through `modular:prop:geometry`. The existence assertion `modular:thm:flat` starts the next node.

* `thm:robust-cut-rank`. Disjoint identity blocks give a block with relative error at most $\epsilon$. On the kernel the small error acts identically. All surviving determinant terms share the dyadic factor $2^{qs-(q+b)R}$, including when that exponent is negative. The Frobenius upper bound uses the selected minor, whose identity part has norm at most $\sqrt s$ even for different row and column sets. The nonpositive lower bound case is harmless.
* `spatial:prop:spectral`, `spatial:lem:convexity`, `spatial:thm:cat0-midpoint` use the T0 imports checked above. In `spatial:cor:partial-label-entropy` the type word is visible on $A$. Copying it to all of $S$ and then reordering leaves the net gain $\delta(A)\log L$. In `spatial:thm:flatlaw` use relative interior in the affine span. First take $h\downarrow0$ at fixed $M$ so $hM\le1$, then $M\to\infty$. The positive part is bounded by $(G\cdot v)_+$ and survives only at the unique maximizer almost surely. The triangle extraction in `spatial:lem:triangle-upper` uses the progression-free input in T0.
* `modular:lem:modorder`. For a rank drop $r>s$, $A^{-\otimes n}M$ is the identity modulo two over the odd-denominator rationals for $c>v_2(\det A)$. The exceptional singular-value fraction is at most $(2^\epsilon s/r)^n$. Thus the $O(n)$ bound on each exceptional log singular value cannot offset the negative order-$n$ mean of the other logs. For addition, using the same supply copies for all words is legitimate because every point has the same word tags. Low-count words use a fixed integral Bézout expansion. For transitivity the inner precision is fixed after the outer maps.
* `modular:lem:strict`, `modular:lem:radix`. After fixing the batch length, the leftover costs a bounded factor. Rounding at even radix changes only the low error. See T2 point 1 for an alternative derivation of weak comparison. In `modular:lem:insert` the pairing is integral, with at most exponential absolute loss. On the supply the sum of the ceilings is at least the smaller total bundle size, so the whole pulled-back matrix fits even when its entries do not factor. For `modular:lem:central-flat` and `modular:prop:geometry`, fill the cube in the geodesic completion before blowing up at its center. This preserves modular inequalities on every finite list and establishes the claimed uniform exclusion under the missing-flat hypothesis.
