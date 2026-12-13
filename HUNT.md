# Targeted hunt: trying to break the riskiest steps

Line-by-line reads (the nodes) can miss a proof that is locally correct but globally wrong. In this file we test the global structure instead. Does each key hypothesis enter where it is quantitatively needed? Do the two sides of each contradiction meet at the same scale? Does the argument prove something known to be false? Each entry gives what was tried and what came out. Owner of an entry: C = Claude, A = Astra.

**Reading note (C, tidy after round 5).** The deep-pass rounds below are kept in order as a log. Each round lists what it had not yet rebuilt, and later rounds close most of those lists, so an earlier "not yet rebuilt" or "on trust" line is superseded by the rounds after it. The current position is the "Status after round 5" paragraph and the summary at the top of PROOF_MAP.md. Reader disagreements are at the end, under "Disagreements".

## ERH (Dedekind zeta), C, 2026-12-13

Source: ERH paper at `0a7d702`, lines 1680–1720 (`a:regular`, `a:target`), 2969–3040 (two bounds, assembly), 6225–6500 (Part III use of the excess), 7005–7530 (assembly estimate).

1. **The two bounds measure the same quantity at the same scale.** Both `r:bound` and `r:construction` bound the excess per output e(T) = (J(T⁺) − H(T) − B_low)/n (`r:outline-excess-price`, line 1031, and `r:normalized`, line 2720). They use the same H, J, the same regular data and the same notion of admissible family. The upper bound is e(T) ≤ o(1) as X → ∞. The lower bound is e(T) ≥ (Δ log q/100)A − o(A) with A = ⌊√(log m)⌋ → ∞. There is no hidden factor of n or m between them. Δ = ½∫₂³(1 + t²)^{−3/2}dt = ½(3/√10 − 2/√5) ≈ 0.0271, with μ half arc length, so ∫ s₊ dμ = 1 = W({O, D}). The computation is consistent. **Passes.**
2. **The prime excess is used exactly where it is needed, and with enough room.** Part III uses `a:excess` at one stage only, the scales X⁻¹𝓗 (lines 6457–6481). The tag-m certificate gains m(log q)/d + m^ξ against the height allowance m(log q)/d + o(log m) (lines 6243–6246). Without the excess the surplus would be at most m times the true prime-sum error. Under ERH that error is about X^{−1/2+ε}, so with m ≍ X^{1/2−δ} the surplus tends to 0 and cannot absorb the o(log m) allowance. That allowance is exactly where the construction hides its A extra digits: A log q = o(log m). So the hypothesis is load-bearing at the right size. A proof that never really used it would be suspect, and this one does use it. **Passes.**
3. **The excess is reachable from a zero off the line.** With a = ½ − δ and ξ = δ/1000, the excess m^{−1+ξ} = X^{−(1/2−δ)(1−ξ)} is beaten by a zero at β with fluctuation X^{β−1} once δ is small compared with β − ½. `a:regular` allows any 0 < δ < 10⁻³. The sign uniformity over all bands is E1's job (checked:2). **Passes.**
4. **The pressure error is really o(n).** With r = m^ξ/2 the displayed increment (line 6471) is 2n·m^{2+60ξ}/X + 2n·m^ξ log m·e^{−m^ξ/4}. The first term tends to 0 because m ≍ X^{1/2−δ} and (½ − δ)(2 + 60ξ) < 1, which is the stated condition 1/(½ − δ) − 2 > 60ξ. The second term is superpolynomially small. **Passes.**
5. **The construction's gain is not an artifact of the normalization.** In `a:estimate` the extra copies of Y₁ at vD add nA log q·∫(vs − h_{K_y})₊dμ ≥ nAvΔ log q to J only, because h_{K_y} = 0 on the aperture. H pays nN·I_F·log q for the read of w mod α^N, and J recovers nNΔ·log q from the masks. The difference N(I_F − Δ) = O(N/L₀) = o(1). The carry costs log|𝒞| = O((1 + log log m)^{C₀}) = o(A). Dropping the final copies gives 0 ≤ H + B_low − J(T_low) ≤ o(nA), as the paper says (line 7518). So the gain is exactly the A extra digits read at the aperture. **Passes.**
6. **Does it prove too much?** The upper bound uses the Euler product, Frobenius classes and Chebotarev for a fixed Galois field (`a:placeweight`, Part III). So it cannot apply to Davenport–Heilbronn or Epstein zeta functions, which violate RH but have no Euler product. The construction uses residue fields F_q at a principal split prime (α). That is genuine arithmetic, so a Beurling generalized-prime system (which can violate RH) has no analogue of it. The function-field analogue is consistent with Weil. **Nothing found.**

7. **Aperture geometry and the digit extrapolation.** With a = L₀(2, −1), b = L₀(−3, 1) and P = (s, r), t = r/s: h_{K_y}/s = L₀ max{0, 2 − t, t − 3}, which vanishes exactly on 2 ≤ t ≤ 3. The minimum of the three share support functions is F/s = min{1, (2 − h_{K_y}/s)₊}, so F = s on the aperture and F is positive outside it only for t in two slivers of length 2/L₀; hence 0 ≤ I_F − Δ = O(1/L₀) with L₀ = m¹⁰. In `a:triangular` the read increment D(t) is convex with D(0) = 0 (`t:read`), so D(1) ≥ D(τ)/τ; removing the auxiliary read costs a₁ − a₀ ≤ nτI_F log q. With τ_j and 1/(Rτ_j) = τ_j the per-digit losses are O(τ_j) and sum to o(1) over the three blocks. The direction of every inequality is the one the contradiction needs. **Passes.**

**Verdict.** No global inconsistency found. Whether the argument is sound now rests on the local machinery already read twice: the Part II reads, the Bose pressure, the masks and probes (E8), the Part III activation (E3), the Part IV–V construction (E4) and the adelic input (E2).

## Fixed line test and period orbit bound (Monodromy `cor:fixedline`, `thm:period-orbit`), C, 2026-12-13

Source: Monodromy paper at `0a7d702`, lines 2568–2700 (`thm:availability`), 3176–3332 (§7).

1. **Each hypothesis is necessary, and the proof uses it.**
   - **Spanning "after every finite extension".** For U = H⁰ of a finite étale algebra (an Artin motive), the comparison is algebraic and the theorem would be false. There the Galois image is finite, so after a finite extension the translates of e are just {e} and do not span. The hypothesis fails, as it must. The proof uses spanning over the extension that defines the flag, to get a fixed finite index of row translates.
   - **Spanning in general.** For U = Q(1)², e = (1, 1) and v = (1, −1) give e(c⁻¹v) = 0 with v ≠ 0. Here Galois acts by the scalar χ, so the translates span only a line, and the hypothesis fails.
   - **e rational.** For a CM elliptic curve whose CM field K has 2 split, a K-rational eigen-row kills an algebraic de Rham eigenvector. But that row is not rational. A rational row has both eigencomponents nonzero, so its translates under the open torus image span, and the theorem predicts no relation. That matches τ ∉ Q, and the linear independence of ω and η over Q̄ (Masser).
2. **Known cases are consistent.** Tate twists, Q(0) ⊕ Q(1) with e = (1, 1) (π transcendental), Kummer extensions with α a root of unity (G = G_m, trdeg 1), and CM elliptic curves (trdeg 2, Chudnovsky) all agree (S2 upstream item 4). The new content is real. Kummer with α not a root of unity gives trdeg Q̄(2πi, log α) = 2, which is open for α = 2. So the result cannot be "known-case consistent by triviality".
3. **The size contradiction does not depend on n circularly.** n is chosen from a, dim U and η₀(β₊) before spreading. η₀ is fixed before the systems, ranks and ranges (`thm:availability`, "Common choices", and Lemma 9.2 with AC Prop F.15). The upper bound (3 − η₀)a/(2η₀) does not involve n. The packet mass bound δ ≥ k^{−εq²}/[E:Q] uses εq² < α. **Passes.**
4. **Where the strength sits.** At a point, every packet embedding restricts to the same embedding of the field of v, so the complex line c⁻¹v and the Betti lattice are literally the same in all packets. Only the 2-adic marking changes, by the Galois element relating the packets. So `thm:availability` at a point asserts this: measuring the fixed complex line through the integral row e·g gives the same limiting size as measuring it through e. This is a Galois-invariance statement with the strength of a linear period conjecture. No purely complex argument could give it. In this proof it comes from the adelic product formula over the growing fields E_k (AC A.1, via the transport theorem AC H.1). The point case still passes through families: generation by Kummer families (Thm 8.8) and then the specialization theorem (§§10–14).

**Verdict.** No global inconsistency found. The conclusions rest on `thm:availability`. Its local steps have now had a read from both A and C (M1, the §H implication in T3, the §§9.1–9.2 flag inputs) or from C alone (§§8, 9.3–14 in S2 upstream, AC §§B–G in T3B–T3G). **The largest single-reader block on this route is AC §§B–G.** A second reader there would do the most for the Schanuel chain.

## Schanuel's final contradiction (`sec:finish`, Prop `mean`), C, 2026-12-13

Source: Schanuel paper at `0a7d702`, lines 1248–1345 (`contact`), 1400–1500 (`slice`, `mean`), 1728–1760 (`sec:finish`).

1. **The two sides meet, and the order of choices is right.** If (H, 1) ⊄ Y_p, then `contact` and `slice` bound the codimension of each step (F′_p)^j in Q_d by C₁j^{h−1}. With q = dim Q_d = binom(d + h, h) ≥ d^h/h! and n = Ld, this gives h(F′_p)/q ≥ n − C₁Σ_{j≤n}j^{h−1}/q ≥ Ld − C₁h!L^h. Prop `mean` gives h(F′_p)/q ≤ ((3 − η₀)/(2η₀))·2d. Here the weight bound a = 2d enters linearly, exactly as in Monodromy Prop 7.1 (bound (3 − η₀)a/(2η₀)). Fix L > (3 − η₀)/η₀, then d large (h ≤ s + 1 is bounded), then k large. Every constant is fixed before the quantity it must beat. **Passes.**
2. **C₁ really is uniform in d, p and H.** The bound in `contact` is on dim O/(J_H + J_Y + 𝔪^j). That quantity does not involve d. Its constant C comes from one Noetherian stabilization over Q̄[W] with the subgroup parametrized by (Λ, r), so it covers every sheet point p and every H at once. The codimension of a kernel is at most the dimension of the target, so the step codimensions in Q_d inherit the same C₁. If C₁ grew with d the argument would collapse. It does not. **Passes.**
3. **η₀ does not depend on d or n.** Prop `mean` states η₀ = η₀(β₊) independent of d and n. It is the Monodromy flag coefficient (Lemma 9.2 with AC Prop F.15), which is fixed before the systems and ranks. **Passes.**
4. **Does it prove too much?** The arithmetic input applies only to compatibly presented systems, here Kummer 1-motives built from z and e^z with their Galois action. The jet count is purely geometric and also holds for arbitrary entire functions. The arithmetic upper bound is what fails for numbers with no Galois structure, such as Liouville-type values. So there is no route to a known-false statement. The function-field analogue is Ax's theorem, which is true. **Nothing found.**

**Verdict.** No global inconsistency. The final contradiction is sound bookkeeping on top of the Monodromy mean order bound. That bound rests on `thm:availability`, as in the fixed line test entry above.

## Effective abc (`thm:abc`), C, 2026-12-13

Source: abc paper at `0a7d702`, lines 120–160.

1. **No conflict with the known lower bounds for abc.** Stewart and Tijdeman (and van Frankenhuysen, with a larger constant) give infinitely many coprime triples with c > rad(abc)·exp(4√(log c)/log log c). For such triples log rad = (1 − o(1))log c, so rad^ε ≥ exp(4√(log c)/log log c) once c is large. The bound c ≤ max{tow₆(10¹⁵N), rad^{1+ε}} is therefore consistent with them. **Passes.**
2. **No conflict with the record triples.** The highest quality known (Reyssat, 2 + 3¹⁰·109 = 23⁵, quality ≈ 1.6299) is far below tow₆(10¹⁵N) for every ε (B2). **Passes.**
3. **What the claim implies.** "For rational ε the least K_ε is computable" means the finitely many exceptional triples can in principle be listed. Through Belyi and Elkies this gives an effective Mordell theorem over Q. That is not known to be false, but it shows how strong the claim is. The only discrepancy found is still the Lean threshold: EffectiveABC.lean states a far sharper constant than the paper's tow₆ (B0).

## Odd zeta values and the Hoffman basis (`thm:headline`, `thm:hoffman`), C, 2026-12-13

Source: zeta values paper at `0a7d702`, lines 116–312 (statements, outline), 877–1117 (§4 density), 1118–1238 (§5).

1. **The new content is exactly one step.** Brown already has both statements for motivic values: the Hoffman basis of 𝓗 and algebraic independence of ζᵐ(2), ζᵐ(3), ζᵐ(5), … What is claimed is that per: Q̄ ⊗ 𝓗 → C is injective. That is the Grothendieck period conjecture for MT(Z), as the paper says (Deligne–Goncharov §5.20). So the claim is neither weaker nor stronger than it advertises. The upper bound d_w is Terasoma and Deligne–Goncharov, so only injectivity is new. **Matches.**
2. **Numbers.** d_w from 1/(1 − t² − t³): 1, 0, 1, 1, 1, 2, 2, 3, 4, 5, 7, 9, 12, so d₁₂ = 12. Admissible indices of weight 12 = compositions of 11 = 2¹⁰. Basis in weight 12: (2⁶), (3⁴) and the 5!/(3!2!) = 10 permutations of (2,2,2,3,3), total 12. The shuffle step (a monomial with bᵢ copies of fᵢ expands to every word with those multiplicities, each with coefficient ∏bᵢ!, disjoint supports) is right. **Passes.**
3. **Density is the known theorem, reproved at ℓ = 2, and the proof is sound.** Hain recalls density of the Galois image in the motivic group of MT(Z). The paper's argument: D maps onto G_m; the image W of D ∩ U in U^ab is a torus-stable subspace (unipotent closed subgroups in characteristic 0 are vector subspaces); a proper W gives an equivariant λ killing it, hence an extension of Q(0) by Q(n), n ≥ 3 odd, on which D acts through the torus D/(D ∩ U), so it splits on Galois. That contradicts `lem:higher-kummer`, which is the nonvanishing of the 2-adic regulator on K_{2n−1}, proved via Beilinson–Lichtenbaum and finite generation. I rechecked the spectral sequence degrees: B_n¹ sits at (1−n, −n); d_r out of it lands in motivic degree 2r ≥ 4 and d_r into it comes from degree 2 − 2r < 0, and both vanish (Borel rationally; cd₂ Q(i) = 2 for torsion). K_{2n−1}(Q(i)) is a quotient of K_{2n−1}(Z[i]) since K_{even>0} of finite fields is 0. Then a subalgebra of a nilpotent Lie algebra that surjects onto the abelianization is everything. **Passes.**
4. **Where the strength sits.** With density in hand, `prop:evaluation` is the Monodromy orbit bound (Thm 7.3) applied with G = H_N, then inversion, determinant clearing, and T_N(C) = P_N·H_N(C). Each of those steps checks. So all of the depth is in the orbit bound, which also carries the period half of MT and the fixed line test above. **Proves too much?** The same argument with Hain–Matsumoto density for MT(Z[1/ℓ]) (as I recall their result; not rechecked here) would give the period conjecture there too (log 2, polylog values). That is conjectural, not known false, so no contradiction. Nothing here touches e or other non-periods.

**Verdict.** No inconsistency. ZV adds a clean density proof and the path presentation needed to meet the orbit bound's hypotheses (§3, C single read). Its truth is the truth of the Monodromy orbit bound.

## Mumford–Tate for abelian varieties (`thm:mt`, `thm:mixed`), C, 2026-12-13

Source: MT paper at `0a7d702`, lines 60–240.

1. **Consistent with Mumford's fourfolds and with Pink's classification.** The claim is G_ℓ = MT(A)_{Q_ℓ}, not G_ℓ = GSp. For Mumford-type fourfolds (End = Z, MT a Q-form of SL₂³ on the 8-dimensional tensor product) it predicts the small group, which is what everyone expects. The paper's warning example, Sym³: SL₂ ⊂ Sp₄ with scalar commutant, is a real abstract obstruction. Pink's theorem that the ℓ-adic representation is a product of minuscule weights already excludes Sym³, so nothing here contradicts known group theory. **Passes.**
2. **"Every ℓ" is not an extra claim.** Larsen–Pink: the conjecture at one ℓ implies it at all ℓ. The paper proves ℓ = 2 and cites exactly that. **Passes.**
3. **The final step checks.** Given D^der normal in M^der (from the normalizer criterion on each Q-simple factor of R^der), a complementary ideal I commutes with D. By Faltings it lies in End(A) ⊗ Q_ℓ, so it commutes with M and sits in the center of the semisimple Lie M^der, so I = 0. Equal connected centers then give D = M. **Passes.**
4. **Known cases.** CM type (Pohlmann, Yu) and non-CM elliptic curves (Serre) are recovered, and the period corollary gives trdeg 2 for CM elliptic curves (Chudnovsky). For non-CM elliptic curves it predicts trdeg(ω₁, ω₂, η₁, η₂) = 4 with 2πi recovered by Legendre, which is open, not false.
5. **Where the strength sits.** Two Monodromy inputs: the orbit span descent (Thm 6.1, which gives a Q-structure on D) and the period orbit bound. A Q-structure on G_ℓ is itself a known open question (Serre), so this is where the novelty is. The normalizer criterion (Hecke points, jets, interpolation determinant) is C single read.

**Verdict.** No inconsistency with known examples or theorems.

## Vojta, products of marked lines (`thm:product`, `thm:vojta`), C, 2026-12-13

Source: Vojta paper at `0a7d702`, lines 253–330, 1188–1240.

1. **The independence hypothesis is necessary, with a concrete failure.** On P¹ × P¹ with marks {0, 1, ∞} on each factor, take (x, y) = (2^a, 2^{2a}), which lies on y = x². The left side is h(x) + h(y) = 3a log 2. The joint prime count is log rad(2(2^a − 1)(2^{2a} − 1)) ≤ (2a + 1) log 2. So the inequality fails by about a log 2. The curve is tangent to y = 0 at the origin, so truncation drops a contact; it belongs in Vojta's exceptional set. The theorem excludes it, since x and y are algebraically dependent over k. The diagonal (x, x) fails the same way and is excluded the same way. **Passes.**
2. **The near-misses are o(H).** (2^a, 2^b) with nonstandard a, b is algebraically independent over k. Shared primes come from 2^g − 1 with g = gcd(a, b), so the gap is about g log 2. If a/g and b/g are standard the point lies on a fixed curve y^{a/g} = x^{b/g} and is excluded. Otherwise g/(a + b) is infinitesimal and the gap is o(H). So the obvious multiplicative attack stays inside the error term. **Passes.**
3. **Scale.** Counting a prime once even when several coordinates touch the boundary is Vojta's truncated counting function for the normal crossings boundary of (P¹)^r, with K + D of multidegree (d₁ − 2, …, d_r − 2). Coefficient one on the log root discriminant is Vojta's own normalization for algebraic points. **Matches.**
4. **Proves too much?** It implies effective abc (B1, B2) and, through Elkies, effective Mordell. The geometric part is Lang's exceptional set conjecture in full. Both are open, not known false. "The union is closed" (rather than "contained in a proper closed set") follows from the latter by Noetherian induction on the components of the exceptional set.

**Verdict.** No inconsistency. The hypothesis that removes the y = x² family is exactly what the theorem assumes.

## Effective Zilber–Pink (`thm:main`, `thm:list`), C, 2026-12-13

Source: ZP paper at `0a7d702`, lines 225–330.

1. **The known trap in mixed Shimura varieties is avoided.** Bertrand and Edixhoven showed that in the Poincaré torsor, viewed as a mixed Shimura variety, some special subvarieties are not described by subgroup schemes. That gives a counterexample to relative Manin–Mumford but is evidence for Pink's conjecture. The paper uses defect relative to the special closure in the mixed Shimura variety, which is the formulation that survives. It does not claim relative Manin–Mumford. **Passes.**
2. **Uniformity in deg Y only, over C, is consistent with known uniform results.** Take S the universal E² over Y(1) and Y a curve of degree d inside one fiber E_t² with t not CM. A torsion point on Y has special closure a torsion section (defect 1), and Y has defect 2, so torsion points not on smaller special pieces are optima. The theorem then bounds them by F_S(d) independently of t. That is uniform Manin–Mumford in degree, which Kühne proved with a bound depending only on g and degree (from memory, not rechecked here). For special points it is uniform André–Oort in families, which follows from Pila–Shankar–Tsimerman by a family argument. **Consistent.**
3. **The paper's own example checks.** In Y(1)³, three mutually isogenous non-CM curves give a point with special closure a special curve (defect 1), while a Hodge generic curve has defect 2, so the point is optimal but not special. **Passes.**

**Verdict.** No inconsistency. The bound's dependence (on S and deg Y only) matches what is known to be achievable for the pieces that are already theorems.

## Deep pass: orbit bound and the comparison theorem behind the fixed line test, C, 2026-12-13

Written before reading Astra's notes on M1/M4. Monodromy and AC pinned at 0a7d702. Verdict: **no gap found.** Depth is stated per item: "redone" means every inequality and constant was recomputed by hand; "read" means the argument was followed but its inputs were not recomputed.

**Redone line by line**
1. `prop:P34mean` (L2972–3172): source size via 2h(G) = wt; target wire size 2R + (3 − 2η)a; the three arrow conditions; joint kernel on j digits ≤ 2^{2Σmin(j,v_l)} ≤ s_k²; Nakayama basis of the orbit module; subbands longer than 2R/ε; packet mass 2^{-m r₀²} ≥ k^{-ε r₀²} with ε r₀² < α − α₀; final algebra 2h/q ≤ (3 − η₀)a/η₀.
2. `cor:fixedline`: choice order η₀ → n → R → ε is legitimate (η₀ depends only on β₊).
3. `thm:period-orbit`: K = ∩ ker(eg) is G-stable; upper bound (2R + 3a)q; auxiliary Y gives size ≥ 2Rq − 3aq + 2η₀n, contradiction iff n > 3aq/η₀; one tensor power per monomial; trdeg ≥ dim G.
4. `thm:Norbit`, `lem:Ndensity` (L2700–2972): minimal D argument, Smith count, rescaling k → 2^t, cold and hot sides; height-to-mass ratio n^{r_Y²τ+o(1)} so α = 1/2 is admissible.
5. `lem:L34eta` with AC Prop F.15: η constant along edges by G.4/G.5; positivity on one square. In F.15, K² ≍ k^{1−β} and log(1/t) = O(k^β) give (K²/k)·log(16K²/t) = O(1); the harmonic majorant is positive on |q − 1| = t/(4K²) (value 2 log 2 − log|q|); final contradiction T log K = o(r) against log K/r → (1 − β)/2. F.15 is stated for fixed β, but its hypothesis is monotone in β, so taking β = β₊ gives one constant for all β in [β₋, β₊]. η₀(β₊) is therefore genuinely uniform in the grid, range, field and k.
6. K5.4 `prop:K5concentration`, final accounting: after division by R = k√r and packet mass ≥ δ, the terms are √r/(Rδ) = 1/(kδ), λΣ n_v b_v → 0 as B → ∞, and (1 + Σ n_v a'_v)/(δS); discarded (bad) places have conditional mass O(Σ n_v a'_v/(δS)) by Markov at a'_v ≥ S/2. With δ ≥ (1+h+log k)k^{-α} and S ≤ k, all are O(k^α/S). Times P ≍ Hk/(θS) gives O(k^{1+α−2β₋}) → 0.
7. K6 failure bound (eq K6loss): Markov at τR/P, then at τ on the phase fraction, gives O(k a_k/(τ²δS²)) = O(τ^{-2} k^{1+α−2β₋}). Correct.
8. K6 selection: ultralimit of laws on {0,1}^ℕ; each tail union has mass ≥ 1/2, so "infinitely many successes" has mass ≥ 1/2; a support point in that event has every finite cylinder of positive limiting mass, compatible with admissibility (mass → 1). Embeddings are constant on an ultrafilter-large set (finitely many embeddings at fixed k). No quantifier swap: the B-threshold may depend on n and the argument never needs uniformity there.
9. K6 phases and center: Chebyshev gives f > 2ε on ≤ 1/4 + o(1) of phases per packet, so success set minus both exceptional sets has positive measure once τ < 1/2. Constant chain 3ε (array) → 5ε (innovations) → 5√2ε (window P/2, via "≤ twice the mean on half the windows") → (5√2 + 2)ε with the two ε's from 𝒟 and the center comparison. Limits taken in the order of Table K6limits: k → ∞, then ε → 0, then u → ∞. Correct order.
10. δ, E_k and truncation uniformity: (K5norm) bounds are absolute (normalized place weights), independent of n and B at fixed k; the adjoined multiquadratic totally real extension is linearly disjoint (every quadratic subfield is ramified at a prime unramified in the data field) and leaves heights unchanged. M1 ⇒ K1 after absorbing a fixed factor into α (possible because 1 + α < 2β₋ is strict). AC's own condition 1 + log k + h_b + A = o(δS) follows since S ≥ k^{β₋} > k^α.

**Read, not recomputed**
K2–K4 (geodesic interpolation, cloud transport, innovations, including the monotonicity behind "twice the mean" and λm₀ = O(√r) via λD ≍ η√r); K5.1–K5.3; the bridge inequality (AC Prop A.12) and the comparison rules of AC Thm A.1; cusp extraction (`thm:cuspextraction`); `thm:Mgeneration` beyond the shift lemma; `lem:Nreturns`; AC Thm H.1 itself.

**Small points (not gaps)**
- The 7/10 in β₋ > max(7/10, (1+α)/2) is used only qualitatively (AC §H puncture estimate needs e^{-S} small); the quantitative margin is 2β₋ − 1 − α.
- M1 asks β₋ < β₊, K1 allows β₋ ≤ β₊. Harmless.
- `lem:Mgraphs` checked on the point case: the Kummer system M_ζ(1) at a root of unity gives jumps −1 and 0 on the unit and Tate summand, and tensoring with Q(−1) gives +1. So every filtration on Q(0) at a point is generated, as Thm `thm:Mgeneration` requires when transversality is automatic.

**Counterexample attempts (none succeeded)**
- CM elliptic curve, 2 split: Norbit index bounded by v₂(N) ≤ 2 log₂H + O(1) = k^{o(1)}; rational lines cannot satisfy the density hypothesis. Conclusion trdeg = 2 = dim G matches Chudnovsky.
- Artin motives, Q(0)⊕Q(1), Kummer at a root of unity and at α = 2 (reduces to Baker), 1-motives (matches Huber–Wüstholz).
- Degenerate monodromy (Mumford-type fourfold, Hodge group smaller than Sp with End = Z): the theorem only claims trdeg ≥ dim G with G the closure of the 2-adic image, and G° ⊂ MT by Deligne's absolute Hodge result, so no conflict with Grothendieck's upper bound.
- Small fields: replacing the base field changes G only by components, not dimension.

**Honest limit.** This is one careful reader. The analytic core of K2–K4 and the bridge inequality in AC §A were followed, not rebuilt; if the release breaks, those are the places I have not personally closed.

### Deep pass, round 2 (rebuilding what round 1 only read), C, 2026-12-13

**Monodromy §§K2–K5.3, now redone.** No gap.
- K2.4 reading bounds: lower bound is Busemann Lipschitz plus AM–GM; upper bound is convexity of g(t) = d(x,γ(t))² − t²L in CAT(0), with g(t)/2t → h_x. Residue length via ℓ(x_{V/U}) = ℓ(x_{X/U}) − ℓ(x_{X/V}).
- `lem:K2split`: d(x,y)² ≤ 2∫₀^h (h−s)L ds = h²L, then d(F_hx,y)² ≤ h²L + h²L − 2h²L = 0 (Euclidean identity, CAT(0) inequality). Averaging error d/√M.
- `lem:K2law`: one borrow per cyclic coordinate (kernel correction Σ n_j u_j over borrowed j), conditional entropy ≤ m log 2, discrepancy 2U_*√(m log 2/r) → 0 with m bounded.
- `prop:K2prepare`: interpolation error (h/A)d(x,c₀) by convexity and contraction; cooling error (h/A)d(x_Q,c₀).
- K3.1 frames: checked FF' = 1 from the diagonal idempotent of B₀⊗B₀ ≅ ∏_Γ B₀ and equivariance by reindexing; the e₀ patch is fine because e₀ is central. Loop formula (K3loop) multiplies out to diag(A₊, A₊⁻¹) in the ideal case. Taylor tail 2C e^{C₂D} 2^{−C₁D}.
- K3.2 heights (the uniform-in-E_k input to K5): log e ≤ log|GL_d(Z/2^b)| = O(b) = O(log k); finite-place radius loss |4|_v^{log₂|Γ₂|} sums by the product formula to O(log k); binomial at p | e bounded by 2l log|e|_v^{-1} via ν_p(l!) ≤ l/(p−1), summing to O(l(1+log k)); archimedean binomial O(|j|+l). All weights normalized, so no dependence on [E_k:Q]. This also closes λm₀ = O(√r): m = O(D) + O_k(1), λD ≍ η√r, λ·O_k(1) → 0 in B.
- K3.3 continuity: leak bound (λ/2)log(1 + e^{4M/λ}u²) ≤ (2M + λ log u)₊ + (λ/2)log 2; remainder λD(C_k + γ log q), choice uniform in n since λD ≍ η√r.
- K3.4 tail chain: F_{0p}(u) ≤ Σ F_j(u/p) integrates to T_b ≤ pΣT_{b/p}; swap displacement √2 d(x,c).
- K3.5 calibration: D₀² = J²L₋ + (J+T)²L₊ = a²; leak O(ε'kr/(RλD) + kλD/R) = O(ε'/η + η).
- K3.6 recovery: expanded the two CAT(0) inequalities with t = 1/Z, d(o,B') = Za, d(P,B')² = D₀² + (Z−1)²a²; the (Z−1)² terms cancel exactly, giving t²a² + (1−t)(2a² − d_*²). Exit probability h = log(c'/c)/(Ck + log c').
- K4 window lemma: monotonicity via submodularity (larger start gains less), so F_{I_p,D} increases and F_{D,I_p} decreases in p; factor max{P/(P−p), P/(p+1)} = 2 at p = P/2. This closes the "twice the mean" step in K6.
- K4.3: failing-window fraction f ≤ 4LR/(λN u_min) + 1/P = O(L/H) + o(1) (u₁ ≈ S/5, needs S = o(k), true since β₊ < 1); b₂ = O(θC'), b₁ → 0; B_z changes volume by exactly b_aR/2; sum of gaps = v(X₁) + v(X₂) − 2v(X₁∧X₂) by modularity; second moment ≤ (4L+b)(b+8Lf). All uniform in n.
- K5.1–5.3: midpoint temperatures average correctly, geodesic mesh formula attains uξ at x = ξ, second-moment identity E X² = L² − 2L C(−L) + 2∫C checked; Fourier conjugation needs only μ_e, not μ_N.

Still taken on trust inside K: the AC results these cite (B.4–B.13, C.2–C.29, D.6, D.12, G.12, H.3, H.6, H.9, H.13, H.14). Next: AC §A bridge inequality, cusp extraction, generation proof, AC H.1 and `lem:Nreturns`.

**Round 2 continued: bridge inequality, cusp extraction, generation, H.1, returns.** No gap.
- AC Thm A.1 sanity cases before the bridge: for diag(1, p^m) over Q the product sum is (1+λ/2)log(1 + p^{mλ/(1+λ/2)}) + log(1 + p^{−mλ}) − 2 log 2 ≥ 0, equal to (λ/2)log 2 at m = 0; rank-one tensors give the equality case (height ≥ 0); scalars give 0.
- AC Prop A.12 (bridge inequality): redid the expansion of soft_{g/2}(0, −λ log 2); per match, −(λ/2)log 2 at ∞ and +g·logcosh at v | 2. With H(U)/M ≥ H(T) + g log d − m and total weight 1 at each of ∞ and 2 this is exactly (λ/2)log d − 2m − g log₂d · logcosh(λ log 2/g). Odd places: max norm ≤ F_v(T)^M. The A3 height lemma inequalities hold for large m.
- Cusp extraction: D_Y^{-1} zM D_Y → iM₀ because the weight −2 part scales by Y^{-1}; sl₂-string opposition checked (dimensions q and d − q, forms divisible by (X+iZ)^{d−q} and (X−iZ)^q, intersection zero); profile from size 2R dim E with 2h = wt; the arithmetic condition o(δCk) follows from M1.
- `thm:Mgeneration`: commutator step for G_a ⊗ B gives (B^j ⊕ B^j) + {(u, au)}, so loss m − 1; continuity formula T(π^j v) = Σ C(j,h) π^{j−h} Δ^h T(v) checked; finite solvability ⇒ solvability (linear system, finitely supported equations); final assembly Σ_b F_{v_b} = H for an adapted basis.
- AC Thm H.1, Assertion 3: Γ(4) has index 24, 6 cusps, genus 0 (area 24π/3 = 2π(2g − 2 + 6)); Prop Hnorm's two swap lower bounds sum to the full length, so equality; near a puncture |u(t)| ≥ ½e^{−S} and the squared scalar difference is O(k)·o(kr) = o(R²). No height bound needed.
- AC Thm H.1, Assertions 1–2:
  - Swap lemma H4: quadrilateral b, E_ext, P, UE_ext has sides a, D, D, a and diagonals² a² + D² and ≥ 2a²; the CAT(0) quadrilateral inequality gives D ≥ a, equality forces the square. The first-moment trick for P (compare d(P,·)² − d(P,b)²) checked.
  - Rectangle H5: Busemann value at UE_ext pinned to 0 (convexity gives ≥ 0, d(UE_ext,P) = a gives ≤ 0), flow at speed a is nonexpanding, lower bound by contraction; upper bound (a + √((H−1)²a² + d²))² ≤ H²a² + d² + d²/(H−1) by AM–GM, checked term by term. Two-copy error D²/(J−1) + (J²a² + JD²/(J−1))/(H−1) → 0 along H = J³.
  - H8 annular comparison (Lemma H.14, used in K3.6): sup_v min(hv, ξ − (1−h)v) = hξ; 2∫₀^∞(x−u)₊du = x₊²; adding H12 in both directions and integrating gives E[(|X_c| − (1−h)b)₊²] ≤ h² E_in d²; convexity of t ↦ d(γ₁(t), γ₂(t)) with value 0 at 0 makes d/t nondecreasing, so ‖X_c‖₂ ≥ h d_tan (right direction); b/h = O(ηS/k) = O(η). Outer threshold b = Cη/k matches eq H8 at s = O(1) after the B limit kills the O_k(1) term. Harnack domination of the conditional inner law is uniform in S by domain monotonicity. Remark on convex order: (x−s)₊ case plus mixtures, fine.
  - H10a selection: limiting success ≥ 1/2 at each n ⇒ infinitely many successes with probability ≥ 1/2 (decreasing events); support of a measure on a countable product has full measure; cylinders of a support point have positive mass, so m → ∞ along the ultrafilter. H10b: smallest dyadic η ≥ √ε'_k gives ε'/η ≤ √ε' and η → 0. H10c: square equality from the size formula, rectangle limit equal on both sides, entropy lower bound from H13 plus Prop H-ideal.
- `lem:Nreturns` (Monodromy): fine sheet δ ≥ ρ/(4eD) because a packet among embeddings over E is a 1/D share of all embeddings; ρ cancels in the height ratio, ρ^{-1} ≤ K^{1−η} handles log k, (e/d)D log k = k^{o(1)}; h(b) ≤ C(1 + h(A)) since b is the image under a fixed rational map. Coarse sheet followed (rational polydisk base), not recomputed.

**Depth statement for round 2.** Rebuilt line by line: Monodromy K2–K5.3, the bridge inequality, cusp extraction, the generation proof, AC H3c–d, H5, H8, H10, and the fine-sheet half of `lem:Nreturns`. Only spot-checked: the AC A.1 construction (A4–A9) beyond the sanity cases. Still taken on trust: the AC lemmas K and H cite from §§B–G (B.1–B.13 volume formula and subharmonicity, C.2–C.29, D.6, D.12, G.9–G.12), Prop H-ideal and Prop volume-concentration. Those are the remaining places a break could hide, and they are Astra's single-reader AC §§B–G block.

### Deep pass, round 3 (the adelic lemmas the orbit bound rests on), C, 2026-12-13
Verdicts below are written before reading any of Astra's notes on these sections.

**`lem:Nreturns`, coarse sheet (finishing round 2).** No gap. The coarse polydisk has Gaussian rational center c and rational radius ρ' of low bit size with ρ' ≥ exp(−k^{o(1)}), so in A' = (A−c)/ρ' the test is a fixed smooth function on the unit polydisk against a fixed Fubini–Study metric. The approximation step then gives h(A') = O(1) and a fixed positive fraction c₀/e of conjugates over E on the sheet. Undoing the change: h(A) ≤ h(A') + h(c) + h(ρ') + log 2 = k^{o(1)}, and property (2) of the sheet construction gives 1 + h(b) ≤ k^{o(1)}(1 + h(A)) = k^{o(1)}. Packet mass δ ≥ c₀/(eD) with e ≤ d·k^{o(1)} and D subpower gives 1/δ ≤ d·k^{o(1)}.

**AC Thm A.1 construction, §§A4–A9, rebuilt.** No gap.
- A4 microscopic lemma: redid the CAT(0) bound. With G = g(x), P = g(x + w/J), Q at fraction t = 1/(Jδ) toward y, the inequality d(P,Q)² ≤ (1−t)d(P,G)² + t d(P,y)² − t(1−t)d(G,y)², times J², is exactly (1−t)(1+o(1))|w|² − 2fD/δ + tD² + f²/δ², which tends to 0 in mean since f/δ and D both tend to |w|. Joint convexity from the coincident start gives value ≤ (1/δ)·value at targets, which is H(w_i) by homogeneity.
- A4 square estimates: lower bound. Scaffold ≥ (2A − o(1))J, since a label's width is at least its diameter and a line's piece diameters sum to at least the endpoint distance. Mean line excess ≤ H(T)/(2A) → 0. Mean piece diameter at a grid point is O(J^{−1/2}). Smoothed tiles are bounded by convolutions of the unsmoothed ones (Jensen), and each cell receives total kernel weight ≤ 1. The contradiction needs |Q|H(T) > H(T) − 1, which holds. Upper bound: the width of a piece is at most its path length, so the scaffold is ≤ A(1 + O(1−r) + o(1)) per line.
- A5: W_* = 1 + 4l ≥ 1, so the margin 100W_* − W_* log 2 − 2 > 10 gives the (N − 10) closure bound. The value table gives H(Y) < H(D) (gap 3 ± ½). Closures lie below Y^{JL} inside 𝒰 (N − 10 versus > N − 10) and outside it (M versus > M). D^J ⪯ R inside 𝒰 by the lower square estimate, and outside it by the C factor. ‖𝓕_v‖: per tile ≤ −100 + log 2, over m₀J²n tiles, so ≤ e^{−10J²n}. Gordan's lemma applies since α is rational.
- A6 lifting and trace:
  - Lift existence: the mean log tolerance ([L:K] − 1)δ − B' > 0, then unit theorem and unbiased randomized rounding. This gives exact mean zero at non-distinguished embeddings, since rounding is linear and unbiased.
  - Second moment: for x ≠ x', the products differ in an independent centred entry, so cross terms vanish. The RMS is ≤ e^{−10J²n + C'θn + (s+1)δn}, and Chebyshev over ≤ e^{J²n/100} entries closes.
  - Retained expansions: 3 choices per chunk, chunks ≥ d, so ≤ 3^{n/d}.
  - The order θ, δ → B' → [L:K] → d is consistent with every inequality used.
  - U − V lies in 2^{hn}𝒪_K because e^{−10J²n} ≤ 2^{−hn} (J² > 100h).
- A7 envelope: max_t{ta + (1−t)b + w·h(t)} = soft_w(a,b), attained at t = e^{a/w}/(e^{a/w} + e^{b/w}) (Gibbs variational identity). Multinomial ≤ e^{n·h(t)}, and types are polynomially many. Gradient coordinates inherit the product identities, the sum bound and the bound ≤ p_v. Euler's identity plus points near the ray of T give attainment.
- A8 shared bits: for one parity check with e = |S_a| − b_a external ports, random signs kill cross terms, and each internal assignment pairs with 2^{e−1} even external assignments, so ‖·‖² scales by 2^{|S_a|−1−b_a}. Interior checks contribute −1 each, about M per label, so the archimedean log norm drops by ½Mkλ log 2. With Σ_{v|∞} n_v = 1 this gives the ½kλ log 2 gain. Equality on a binary label is forced, since the upper bounds sum to (λ/2)log 2 (Euclidean norm √2 at ∞, max norm 1 at finite places). The direct sum rule soft_{W+λ/2} at ∞ follows from the label value (W + λ/2) log q.
- A9: continuity follows from e^{P(T)/w} ≤ e^{P(T')/w} + e^{P(T−T')/w}. Refined sum bound: the point maps [√p₁ I, √p₂ I, …] have norm 1, giving soft_{w'}(a_i − c log p_i). With p_i ∝ e^{a_i/(w'+c)} this equals (w'+c) log Z = soft_{w'+c}(a_i), checked. Plurisubharmonicity: averaging T(ζ)^n over (dn+1)-th roots of unity returns T(0)^n, with sum loss O(log n).
- Not redone here: A2 (Lemmas Aplane, Acomparison, the spectral input), and the Forney–Trott cut count in A8, which I followed but did not recompute.

**AC §B (the presented-lattice metric, volume formula, templates), rebuilt.** No gap.
- B1: matrix volume H₀ log Σ exp(λ log σ_i/H₀) gives λ/d Σ log σ_i. Direct sum: with width h + w (half-perimeter) the i-th exponential is d_i(1 + (v_i − w log d_i)/H₀), giving Σ p_i v_i + w𝓗(p), checked to constant order. Determinant rule: v(gT) − (λ/d)log|det g| is psh and bounded above on GL_d, so constant by Liouville on complex lines. Negligible-increase bound O(B^{−1/2} log m) + λ log L.
- B2 valuation: V(A) + V(C) = V(A∨C) + V(A∧C) by the determinant-one change (x, y) ↦ (x − y, y), with the sign flip implemented by tag phases. Monotonicity is subharmonicity in z at z = 0.
- B3:
  - Reflection: F_AC(s) − F_CA(−s) = v(C) − v(A) − s, rederived from v(A ∨ C[−s]) = v(C ∨ A[s]) − s, and ½d² = ∫₀^∞(F_AC + F_CA).
  - Two-chain sup min = uξ.
  - CAT(0) proof: l(D[s]) = F_DZ(s) − F_DA(s); ∫_{−L}^{L} E(X − s)₊ ds = E(X + L)²/2, which gives L(v(Z) − v(A)) + ½(d(D,Z)² − d(D,A)²). Substituting gives exactly the CN inequality with −u(1−u)d². Mixture quantile in the overlap is s + uξ.
  - Submodularity of l: v(·∨Z) via valuation, v(·∨A) modular in the subgraph model.
  - Joint contraction via (A∧B')∨(X∧Y) ≤ (A∨X)∧(B'∨Y).
  - Row-action Gram I + e^{−2s/λ}gg* gives (x)₊ ≤ (λ/2)log(1 + e^{2x/λ}) ≤ x₊ + (λ/2)log 2.
- B4 complementary rows: the two sector values (2h + λ/2)log r and (2h + λ)log c − (λ/2)log D + f/c, soft-summed at width 2h + λ/2, give the correction −(λ/2)(c/D)log(D/c) ≥ −λ/(2e) = o(1). Gram–Schmidt sign: G₁ on S, G₂^{−T} on the complement, total λ log|det G|.
- B5 interchange: the four-term conditional volume collapses to e(f_Q(I∪i) − f_Q(I)) + b(f'(J∪j) − f'(J)) = dim A'·V(A) + dim A·V(A'), checked term by term.
- B6/B8:
  - GHZ register volume (t − b)log d/(2√B), half the shared-label length.
  - Mask volume: average log rank n + j/2 against n/2 collapsed, ∫j = Σ(M − t_i) + Σ(M + b_i), giving (log d/√B)(2Mn + (Σb − Σt)/2).
  - Per-coordinate construction: 2M + b − t of labels plus (t − b)/2 of GHZ, or 2M plus (b − t)/2, both equal to 2M + (b − t)/2.
  - Quadratic form: mixed dt·db coefficient 0 forced by the pairing switch across a chamber wall, then diagonal speed c gives c/2 each.
- B7 cold wire law:
  - E max(Z, −a) = log(1 + e^{−a}) for logistic Z.
  - Sector soft sum with p_k = C(d,k)p^k(1−p)^{d−k} and the w·𝓗 correction, rederived.
  - Binomial entropy ≤ geometric g(μ); Σ_{k≥2}k(k−1)p_k ≤ μ², so the error is O(√B·μ) with μ = B^{−4}.
  - Logistic as a Gaussian scale mixture: Π(1 + u²/j²)^{−1} = πu/sinh(πu). The conditional density of S is exp(−(s − a)²/(2s)), concentrating at a = log d + 4 log B ~ cB, so Z_y/√B → N(0,c).
- B9/B10:
  - Balanced switch error: the bridge margin 2m = O(g) plus g log₂D·logcosh(λ log 2/g) ≤ λ² log D·log 2/(2g); g = λ√(log D) gives C√(log D/B).
  - Long-path argument: the segment's cold length is nγ√(c/2), F_cold(ns)/n is the first-step tail, the deficit is C'/√n, and per-subsegment deficits are additive by the triangle inequality.
  - Wall crossing via the equality lemma, followed.

**AC §C (transport energy J: holes, closed surfaces, reflection, primitive, heat flow, orbit density, meromorphic transport), rebuilt.** No gap.
- C1–C4 (Laurent graphs, jets, W disks, hole maps):
  - Annulus energy J = πd²/a, from the O(−1) graph entries e^{−a(n−1)}, e^{−an}.
  - E|X| ≤ d and d² ≤ 2R·E|X|; jet Cauchy bounds; Kiselman quantile step ‖q₀‖² ≤ ⟨q₀, q̄⟩; flat Busemann argument.
- C5 (first variation, rates, localization):
  - dJ/dt = −Σ∫⟨N_i, Ȧ_i⟩dθ and ∂J/∂log R_i = ½∫|N_i|²dθ, checked on the annulus.
  - Binomial smoothing kernel decay cηΔε², with aliasing absorbed for s < a/2.
  - Moment integral ∫F(sx)dx = d²/(2s) + M(v(U) − v(P)) + sM²/2; circle-moving expectation K·Eξ + (e_i/2)Eξ².
- C6 hole insertion (lem:holeinsertion): the harmonic majorant D·log(|z|/ρ)/log(R/ρ) gives normal speed ≤ D/log(R/ρ). The radius derivative is ≤ πD²/log²(R/ρ), and ∫_{−∞}^{log r} πD²/(log R − t)² dt = πD²/log(R/r), exactly the stated bound. Continuity at radius zero via harmonic measure of the shrinking circle, followed. Symmetric comparison (prop:holesymmetric) and the three passages (convex subspaces, directed unions, ultralimits) followed.
- C7 sampling (lem:Csampling):
  - Escape bound: (1 − b/(1 + |log c|))^{R/(C₀h)} with |log c| = h^{−1/2} is exp(−b_R h^{−1/2}).
  - Coarse insertion: a path from radius 2r_i can only hit the coarse hole before radius 8r_i (fine holes deleted there, other coarse holes 16-separated), otherwise fine holes with values within ω_i, or escape with vanishing probability. Insertion bound with R/r = 2 gives the factor π/log 2.
  - ω_i ≤ C L H c₁^α through the quasiconformal power bound; Hölder sum H^{2γ−2}c₁^{2αγ} → 0 for c₁ = exp(−H^{−1/2}); Lipschitz error O(L²c₁^{2α}) at fixed relative size, which gives both iterated limits equal to J(f).
  - Deletion lowers energy because the insertion derivative is ≥ 0 and the zero-radius limit is the old energy. Covering degree e: both inequalities J(f∘π) ≥ eJ(f) and ≤ followed.
  - Quasiconformal charts: L(r)² ≤ 2πK sin(r)A'(r), the omitted-point argument, A(r) ≤ C r^{2α}, weak Jacobian identity det DΦ = ∂₁(u∂₂v) − ∂₂(u∂₁v). Metric differentiation and parallelogram identity followed.
- C8 gluing and reflection:
  - Gluing estimate (lem:Czip): O((1 + j)^4) auxiliary holes in layer j (packing at scale r_j = ε'h/(1 + j)²), deviation C_c Lh p^{j−1}, total C_c L²h²Σ(1 + j)^4 p^{2(j−1)} < ∞. Paths from layer j to nonconstant data must cross layers j − 1, …, 1 outward, checked.
  - Counts: re-pairing m² subtriangles costs O(m) switches × L²/m² = O(L²/m). Tile doubles: O(1/(Ah²)) switches × C L²h² = C L²/A.
  - Flat comparison (lem:Cflat): weighted-mean argument with two Busemann functions, then frozen-point first variation with errors C's + o(1)/s and O(δ/s); order of limits (ultralimit, partition, s → 0) is consistent.
  - Reflection upper bound: cutoff on a ball of radius c^{α'}/A costs L²c^{2α'}/A² per hole, A² holes per unit tile, total L²c^{2α'}. Lower bound by weak lower semicontinuity after the change of variables. Limits taken in the order h → 0, A → ∞, c → 0, consistent with the C_c L²/A gluing error.
  - Area bound for β_cl: with metric q_f + εg₀ the density is ½(μ₁/(μ₁+ε) + μ₂/(μ₂+ε))√((μ₁+ε)(μ₂+ε)), bounded for ε ≤ 1 and tending to √(μ₁μ₂) also at rank ≤ 1, checked.
- C8c primitive (prop:Cprimitive): the feasibility argument (cancel opposite triangles by re-pairing, each isolated double has β_cl = 0, so |RHS| ≤ Σ|n_T|area(T), which is the support function of the box) is a correct Hahn–Banach/compactness argument. Strip triangles have zero area, so boundary caps cancel.
- C9 stability:
  - AKP extension step: Σp_i d(b,y_i)² ≤ ½ΣΣp_ip_j d(y_i,y_j)² (variance inequality averaged over y_j) ≤ ½ΣΣp_ip_j|a_i − a_j|² = Σp_i|a_i − ā|² ≤ Σp_i|a − a_i|², so Σp_i u_i(b) ≤ 0; separation from the open box then gives inf max u_i ≤ 0. Checked.
  - prop:Cstability: the double with strips gives 2E(f) ≤ lim((E + β_j)(u_j) + E(f_j) − β_j(f_j)) + O(ε), rearranging to (E + β)(f) ≤ lim(E + β_j)(u_j). β_cl of the limiting double is 0 for any primitive on the limit space, which exists by C6 passage (3). Independence by exchanging two strong approximations.
  - (C2) from the hole version with J = E for scalars. (C3): |∇(d cos2θ)|² ≤ (|cos2θ||∇d| + |sin2θ|·2d|∇θ|)² ≤ |∇d|² + 4d²|∇θ|² by Cauchy–Schwarz, then ¼ of the difference is ≤ ∫d²|∇θ|².
  - Local minimality (prop:Cmin): with φ(s) = J(f_s) − s²E(d), (C2) at fraction ½ gives 2φ(m) − φ(a) − φ(b) ≤ −½(a−b)²E + ½(a−b)²E = 0. The chord inequality then gives J(g) − J(f) ≥ (1 − s)E(d). Checked.
  - Gauge difference rule followed (freezing the isometry at hole centers, exponentially small normal discrepancy over O(h^{−2}) holes).
- C10 heat flow:
  - Lower semicontinuity (lem:C-local-lsc): with t = (1 − δ/d)₊, (1 − 2t)d = d − 2(d − δ)₊, whose gradient is ≤ |∇d|, so the right side of (C2) is ≤ 0. The first output is within δ_j of f, the second equals f off a set of vanishing area. Lower semicontinuity of the first uses one fine mesh per map, which the sampling lemma allows.
  - Euler step: strong convexity gives D(x,y)² + D(x,x₀)² + 2τJ(x) ≤ D(x₀,y)² + 2τJ(y). Two-step-size comparison: D(i,j)² ≤ [σD(i−1,j)² + τD(i,j−1)²]/(τ + σ), the time-difference martingale has increments −τ (prob σ/(τ+σ)) and +σ (prob τ/(τ+σ)), mean 0, and the quadratic variation is ≤ max(τ,σ)(iτ + jσ). Bound 2J(F₀)(|iτ − jσ| + √(max(τ,σ)(iτ + jσ))) checked. (C4) by summation, monotone energy by testing at F_s.
  - Heat inequality (lem:C-subcaloric): ¼∫(|∇((1 − 2r)d)|² − |∇d|²) = ∫[−r(1 − r)|∇d|² + ½(1 − 2r)(Δr)d²] verified by expanding and integrating by parts. Distance terms: strong convexity plus the CAT(0) quadrilateral inequality d(x,y₀)² + d(y,x₀)² ≤ d(x,x₀)² + d(y,y₀)² + 2d·d₀ give ≤ 2r d d₀ − 2r(1−r)d² ≤ r(d₀² − d²) + 2r²d². Dividing by ε gives ∫φ(d² − d₀²)/τ ≤ ∫Δφ d². Checked.
  - Uniform regularity: Δcosh(ar) ≤ Ca²cosh(ar) on both planes, tail 2exp(Ca²t − aR), transvection displacement ≤ e^r·d(q,q'). Followed.
  - Disk walk (thm:C-walk): mean exit time ρ²/4 for generator Δ (Δr² = 2 + 2r coth r = 4 + O(r²) in the hyperbolic plane), second moment O(ρ⁴), Doob gives O(√n ρ²) ≤ C√T ρ, bias O(nρ⁴). In the case σ_i ≤ t < σ_{i+1}, jρ² ≤ 4(a_t + Z) + ρ² rederived. Cauchy–Schwarz with the fourth moment of sup P(X_s)/P(q) gives P(q)²(ρ + a_t).
  - Homogeneous fields: (C4) with G = F₀ gives constant displacement ≤ √(2tE). Disk estimate: d(F_t(q), w(q))² ≤ 2tE + pD², so D ≤ 2√(2tE) + √p·D, closing for any p < 1.
- C11 orbit density (prop:C-orbit): parallelogram additivity of the flat primitive followed; positivity from nonnegative local energy.
- C12 meromorphic transport:
  - Leak composition (lem:C-leak): the needed step V(F + U(D + TA)) − V(F + UD) ≤ V(D + TA) − V(D) is the B2 contraction of the directed gap under a linear subquotient and a join. It is norm-free (an index-type quantity can only shrink under a linear image), and the norm of U is carried by L(U; D, F) itself. So no hidden λ·log‖U‖ term, which I first suspected and then ruled out.
  - Copies: T^{⊕e} = QGP + R with rank R = O(d) = o(d/λ); P, Q have bounded norms, so scaled log norm → 0 and zero leak. Leak is additive on direct sums, so e·L(T) ≤ L(G) + o(s) ≤ e·Jd/(2πλ) + o(s). Checked.
  - Moved centers: (w − δ)^{−l} = Σ_{j≥l} C(j−1, l−1)δ^{j−l}w^{−j} and [u^m](u + η)^j = C(j,m)η^{j−m}, both rederived. With cutoffs 2L, 2M the discarded terms have j − l ≥ j/2, so they are ≤ (2√|δ|)^j, scaled log norm → −∞ since λL is bounded below. Retained column sums (1 − |δ|)^{−L} and (1 + |η|)^{2M} have λ·log → 0.
- Not redone in §C: the full Kirchheim metric differentiation and the Lang–Schroeder extension theorem (cited, standard), and Mayer's resolvent theory (the direct argument given replaces it for what is used).

**AC §D (finite-group measurements: swap test, defects, shear test D.6, grading, lattice, metric formula D.12, interval lemma D.13, purity), rebuilt.** No gap.
- Swap test (D.1): the barycenter of m disjoint placements of one state sits at fraction 1/m in each slot, so its distance from the product base is d/√m. Barycenter contraction then transfers the swap displacement ε to the two averaged factors. Checked.
- Defects: D(y,x) − D(x,y) = ℓ(y) − ℓ(x) because the partitions by Y − X and X − Y coincide. Composition (D.4): h(Y−fX) + h(Z−gY) ≥ h(Y−fX, Z−gfX) (subadditivity after the relabeling automorphism), then the three-coordinate inequality with U = Z − gfX gives ≥ h(Y) + h(Z − gfX). Subtracting h(Y) + h(Z) gives e_{gf} ≤ e_f + e_g. Checked, including that readings with Z at c₀ contribute zero entropy.
- Shear test (D.6), d²_disp ≤ 2(u − l)e_f:
  - The starting product x ⊗ (y − s), s = u − l, is fixed by the shear through the commutator (translate a fresh source at l by fX using x's lower cap, add it into Y using y − s's upper cap l, undo, subtract). Checked.
  - Ray comparison: d(p,γ(s))² ≤ d(p,γ(0))² + s²L_Y + 2s(h_p(Y) − h_{γ(0)}(Y)) from the 1-convexity of d² along a ray of speed √L_Y and Busemann asymptotics. With p the sheared product: d(p,γ(0))² = s²L_Y, h_p(Y) = h(Y) + e_f, h_{γ(0)}(Y) = h(Y) + sL_Y. Total s²L + s²L + 2s e_f − 2s²L = 2s e_f. Checked.
  - Anchor example: D(c_t, c_s) = 0 for t ≤ s plus the opposite-defect identity gives L·max(t − s, 0).
- Grading (D.9): the projection inequality m_s + d(p_s,p₀)² + 2s(q_s − q₀) + s²L_Q ≤ d(F_s x, p₀)² ≤ m₀ + 2s(q − q₀) + s²L_Q rederived from (D2) on the Q factor and the ray comparison. It gives 0 ≤ q_s − q ≤ (m₀ − m_s)/(2s), so ℓ(x_Q) = −h_x(Q). Section independence via the two control rules followed.
- Comparator and lattice (D.11): ℓ(lower) = −h(A − B) = ℓ(a) − D(a,b), ℓ(higher) = ℓ(b) + D(a,b). Modular law: for a ≤ c both sides of a ∨ (b ∧ c) ≤ (a ∨ b) ∧ c have length ℓ(a) − ℓ(a ∧ b) + ℓ(b ∧ c), and length is strictly increasing. Checked.
- Metric formula (D.12):
  - Monge ⟨b − a, v − u⟩ ≥ 0 is exactly nonexpansiveness of the comparator on the pairs (a,v), (b,u). Checked.
  - Upper step: d(a,b)² − d(z,b)² = ⟨a − z, a − b⟩ + ⟨a − z, z − b⟩ (verified from the Berg–Nikolaev formula), Monge replaces a − z by the increment z → z + h, and (D2) evaluates the two pairings as h(ℓ(a) − ℓ(b)) and h(ℓ(z) − ℓ(b)), total ≤ 2hD(a,b).
  - Lower step (D8): comparator on (a, b + h) and (b, b), then (D2) gives d(a,b)² ≥ d(z,b)² + 2hD(a − h, b), with D(a − h, b) = ℓ(z) − ℓ(b) = D(z,b).
  - Telescoping z_i = (a − ih) ∨ b reaches b at i = n because a − T ≤ c_l ≤ b. Left and right Riemann sums of the monotone integrand squeeze 2∫₀^T D(a − s, b)ds. The reduction through the join uses (j − s) ∨ a = (b − s) ∨ a. The bound ≤ T[D(a,b) + D(b,a)] is the chord bound for the convex function s ↦ D(a − s, b). Anchor check L(s − t)² recovered.
- Interval lemma (D.13) and purity (D.15): (a − s) ∨ c₀ ≤ a ∧ c_{1−s} with both lengths (1 − s)ℓ(a), so equal. D(c_t, a) = D(a, c_t) + tL − ℓ(a). Part 4: the length deficit of (a − s) ∨ m from a is s(ℓ(a) − ℓ(m)) by saturation, which tends to 0. Checked.

**AC §G cited results (Hodge grid G.9, finite resolution G.11, horizontal Schwarz, VHS field G.12), rebuilt.** No gap. Lemma G.10 (rank-two transport) is proved in AC §H5, which I rebuilt in round 2.
- Hodge grid (G.9): on each unit diamond the two weight-one vertices are at squared distance 2T², each side is ≤ T² by (D7), and d(a,b)² = d(a,m)² + d(b,m)² forces both to equal T² (saturated). Pasting w₂₀ ∧ w₀₁ = (w₂₀ ∧ w₁₁) ∧ w₀₁ = w₁₀ ∧ w₀₁ = w₀₀ checked.
- Finite resolution (G.11): on a band of radius R ≥ 2 the weight-zero and weight-two profiles give lengths 2TR and 2T(R + 1), so each two-step path gains 2T. Restriction cannot increase either step's gain (grading only lowers length differences), so each edge keeps exactly T. Downward induction takes ≤ 2N steps at 6 units per end each, so R = 2 + 12N suffices. Checked.
- Horizontal Schwarz:
  - ⟨[[R,R*],R],R⟩ = tr([R,R*](RR* − R*R)) = ‖[R,R*]‖² by cyclicity. ‖[R,R*]‖² ≥ c_d‖R‖⁴ by compactness on the unit sphere of strictly index-lowering matrices (a normal nilpotent matrix is 0).
  - ρ_a = 2a/(a² − |z|²) has ∂∂̄ log ρ_a² = ρ_a²/2 (curvature −1), u/ρ_a² → 0 at |z| = a, so at an interior maximum c_d u ≤ ρ_a²/2. Checked.
- VHS field (G.12): phase averaging removes cross terms because distinct index-lowering entries have distinct characters even up to inversion. Each entry contributes |a|²H(W_{i−1,j+1}, W_{ij}); Σ|a|² is bounded by Schwarz, so the density is o(r/k). Lipschitz bound exp(C₀k) from the grid orbit speeds. Checked.

**AC Prop H-ideal (ideal lower bounds), rebuilt.** No gap.
- First assertion: given the old external labels, the new upper-digit reading of e + Mm has entropy ≥ (full log) − log|ker M| − (lower digits)·log 2 = (upper nats) − O(1) per position, since m is uniform and independent. The two conditional entropies are equal because the readings have the same law. In (H3) the entropies are per position and divided by r, so the O(1) loss vanishes, giving 2a². Checked. Dual hot-baseline version followed.
- Second assertion: the chain through the swap lemma and (H5) twice, with P preserved up to bounded carries, followed; it matches the H10c use I checked in round 2.

**AC Prop volume-concentration (H15), rebuilt.** No gap.
- Pivot sector: the multinomial count p!/∏αᵢ! has (1/p)log → log q, so with products of wires (ph log d) the direct sum recovers ph log d_*, giving E_{h,p} ≥ −CR. With (H16) this gives |E_h| ≤ CR and λ|j|/p ≤ CR/S.
- (H18): Frobenius ≤ d_*^{p/2}·operator norm gives P_v − H_h ≤ (λp/2)log d_* + λp b_v + λa'_v(j + pm). In the range (H17), λa'_v j/p ≤ a'_v CR/S, and λm a'_v = O(√r)a'_v ≤ C a'_v R/S because S = O(k). Checked.
- Bridge loss O(λ² log d/g) = O(√r) from (H14) with g = √r. Checked.
- Poisson step: the minimum of the Poisson kernel between radii differing by a factor e is (e − 1)/(e + 1) = γ, and the pole correction λm log|t| costs exactly λm = O(√r). Checked.
- Final bound: divide by packet mass ≫ δ and by R₀ ≍ k√r. √r term gives 1/(δk), the a'_v term gives (1 + h_b + log k + A)/(δS) by (H10). Both are o(1) by (H1) and S = O(k) (which also forces δk → ∞). Discarded places (a'_v ≥ S/2) have weight ≤ 2Σn_v a'_v/S = o(δ). The b_v term is fixed at each k and multiplied by λ → 0. Checked.

**AC §A2 (blocked comparison, Lemma Apreorder, Lemma Acomparison, Lemma Aplane), rebuilt.** No gap.
- Y = 0 case: a nonzero entry x of X would give x^n ≡ (archimedean-small algebraic integer) mod 2^{cn}O_K; the small integer is 0, so 2^{cn} | x^n for every c, impossible. Checked.
- Direct sums: groups of size in [d, 3d] give ≤ (3d + 1)^{n/d} count patterns (rate log(3d + 1)/d → 0); small patterns (j < θn) cost ≤ r^{θn} terms. Order of choices (d, then θ, then inner rate) is consistent.
- Acomparison: Strassen's theorem in the AWZ semiring form gives X^j ≼ l_j Y^j with log l_j = o(j); batching seeds of equal size into units of length j keeps the seed condition and adds ≤ ε/3 per copy. Extension of rational modular points by lattice Stone–Weierstrass on log-ratio functions followed.
- Aplane midpoint insertion: with (1 + σ)^e > 8s, doubling or dropping a bad test gives φ(T_i)/f(T_i) > 8s·φ(T)/f(T), so r_iφ(T_i) > rφ(T) from the lower multiplicity bound. After replacing u + v half-wires by ⌈(u + v)/2⌉ wires ab, f(T) is exact (u + v = 2e) and each f(T_i) grows by ≤ √2 ≤ 2, so the right side is < 2·2s·r f(T)/(4s) = r f(T), the contradiction. Checked.
- Minimal homogeneous H: f(t)/t is nonincreasing as t ↓ 0 by convexity from the coincident configuration (value 0), so shrinking gives a homogeneous plane below any given one; with a pointwise-minimal H (compactness and Zorn) any G ≤ H shrinks to H, hence G = H. Checked.
- Still not recomputed: the Forney–Trott cut count in A8 (followed only).

**Depth statement for round 3 (C, written before reading any of Astra's notes on these sections).** Rebuilt line by line this round: the coarse sheet of `lem:Nreturns`; AC A2 and A4–A9; all of AC §B (B1–B10); all of AC §C (C1–C12); AC §D results D.1–D.15 including the shear test D.6 and the metric formula D.12; AC G.9, G.11, the horizontal Schwarz lemma and G.12; Prop H-ideal; Prop volume-concentration. Together with rounds 1–2 this means every result the Monodromy orbit bound cites from the adelic paper has now been rebuilt by me at least once. Followed but not recomputed: AC §G lemmas G.1–G.8 (sweep, transversality, heat paths), §E and §F beyond what §G and §H quote, the Forney–Trott cut count in A8, and cited outside theorems (Kirchheim, Lang–Schroeder, Strassen/AWZ, Mayer, Griffiths–Schmid, Simpson). No gap found anywhere in round 3. The one thing I suspected and then ruled out: in the leak composition lemma C.28 a hidden λ·log‖U‖ term; it is absent because the directed gap is index-like and cannot grow under any linear image.

### Deep pass, round 4 (the last adelic lemmas not yet recomputed), C, 2026-12-13

Written before reading any of Astra's notes on these sections.

**AC §G lemmas G.1–G.8 (homogeneous pairs, diamond comparison, sweep variation, sweep estimate, conservation of shifted defects, parallel energy, heat paths, transversality), rebuilt.** No gap.
- G.1 and G.2: diagonal formula M_{a,a}(α,γ) = ½(α+γ)²p(a)², so H(a,a) = 2p². √Y ≤ √H + √X from (0,1) = (1,1) − (1,0) and the seminorm triangle inequality. Output H ≤ H(a,b) + 2p₀² by parallel comparison with the diagonal. Checked.
- G.3 (first variation):
  - With U = [[0,z],[0,0]] = A + B, the commutators are [B,A] = diag(½,−½) at z = 1 and at z = i, so C = Σ[B_j,A_j] = diag(1,−1). Computed by hand. Checked.
  - Upper generator A + B, lower A − B, and the ½ in M give X − Y = 2P(A,B) plus the alternating terms. Skewness of R_B turns 2Σ⟨πA_j, R_{B_j}v_E⟩ into −2⟨πC, v_E⟩. Checked.
  - Parallel splitting d(πC,Mv)² = M²d₀² − 2M⟨πC,v_E⟩ + |πC|². Going via x_{Mt}, 2d₀(d(πC,Mv) − Md₀) → −2⟨πC,v_E⟩ as M → ∞. The label action (w_{s−u}, w_{s+u}) gives the sign in (G1). Checked.
  - The alternating part (cylinder primitive vanishes in the parallel set, caps cancel) followed. It uses §C9 lower semicontinuity and the §C4/C6/C7 splitting, which I rebuilt in round 3.
- G.4 (sweep estimate):
  - Smoothing over s uniform on [0,k]: a shift by h moves mass |h|/k through distance O(√k), giving speed O(k^{−1/2}) in W₁. Checked.
  - Diamond reduction: 2ℓ(a) − ℓ(b₋) − ℓ(b₊) = ℓ(a) − ℓ(b) because length sums are preserved. Checked.
  - Form step: Δ_t ⪯ t(X+Y)I by convexity and the trace bound. The swapped geodesic and the diagonal midpoint give X(x_t) − X₀ ≥ −tη − O(t/k). A PSD form bounded on (1,−1) and (1,0) is bounded in norm. O(1/k) ⊂ o(r/k) because r = log k → ∞. Integrating over [0,k] gives o(r), and the change equals −2⟨w_k − w₀, a − b⟩. Checked.
  - Property 1: from minimality, p(u')² ≥ p(w_s)² − k^{−2}(2·O(√k)·Ct√k + C²t²k) = p(w_s)² − O(t/k). Checked.
  - Kernel: with 2cosh α = 2 + ε (ε = h²/k²), the normalized K_n = tanh(α/2)e^{−α|n|} satisfies the recursion away from 0, and at 0 since tanh(α/2)·2sinh α = 2(cosh α − 1) = ε. Contraction gives (2+ε)B ≤ 2B + εO(1), so B = O(1). Checked.
  - Profile: α ~ h/k gives the Laplace density ½e^{−|x|} in units of k. For |x| < A, ∫_{−A}^{A}½e^{−|x−v|}dv plus the two atoms equals 1 exactly, so F' = 1/(2A+2). The band needs y and y − 1 in (−A,A) for y ∈ [−C₀log2, C₀log2), i.e. A > C₀log2 + 1. The paper takes A > C₀log2 + 2. Hence c_* = −T/(2A+2) ≠ 0. Checked.
- G.5 (shifted defects): nonexpansion bounds the output distance by √(d(a,b)² + d(a',b')²) = o(r). Slicing for 0 < s < T followed.
- G.6 (heating rows): product structure by U(n) mixing and the swap test (§D1, rebuilt in round 3). Elliptic pair: e₁ = (1,−i)/√2 and e₂ = (1,i)/√2 have h(e₁,e₁) = 1 and h(e₂,e₂) = −1 for h(u,v) = iω(ū,v), so the action is SU(1,1). The coordinate change (X + iY, X − iY)/√2 is unitary. Checked.
  - Heat time t = k r^{3/5}: o(r^{3/2})/(k r^{3/5}) = o(r^{9/10}/k) ⊂ o(r/k), and the test energy is o(r/t) ⊂ o(r/k). Slow nodes are within o(r^{3/4}) = o(r) of each other, as the sweep theorem needs. Checked.
- G.7 (heat paths):
  - The diagonal choice of representatives gives closedness and completeness.
  - Partial isometry from (G3). The factor ½ holds because the two output distances are equal and their sum contracts.
  - Banach fixed point in the sup metric. y_i = x_{i+1} by uniqueness since R fixes S. The first output path equals x because successors are determined, so y_n is a genuine new successor. Checked.
- G.8 (transversality):
  - Harmonic measure: about k⁴ grid points with holes of radius ½e^{−k^{3/2}}. The nearest hole costs −O(k^{3/2}/k⁴) in the average of log|z − ζ|, and the rest is bounded below by ∫log t. On the outer circle the average is ≥ log(R − 1), so ω(outer) ≤ (u(0) + C)/(log(R − 1) + C) → 0. Checked.
  - Shear error exp(Ck − k^{3/2}) → 0.
  - Bad boundary bounded by d(a,b) + d(a,c) via (a,a), independent of R.
  - Saturation gives the left side T(ℓ(b) + ℓ(c) − 2ℓ(a)). (D7)'s chord bound and the modular law give the right side ≤ T(ℓ(b) + ℓ(c) − 2ℓ(b∧c)). Checked.
  - Band margin: 2^p ≤ k⁴ = e^{4r} gives p ≤ 4r/log2 < ⌈5r/log2⌉, which is what Lemma smithsqueeze (L9915) needs. Checked.
  - Final squeeze: restricted defects can only drop, but T times their sum must still cover the preserved left side, so both are preserved. Checked.

**AC A8 counting step (product inequality, Lemma Alabels with the Forney–Trott cut count, simultaneous selection, direct sum rule), rebuilt.** No gap.
- Product inequality: splitting short decompositions at H/m < H(T) − 2δ gives the two displayed bounds and contradicts Lemma Aheight. Checked.
- Norm multiplier:
  - Each internal port lies in exactly one check. Random characters kill cross terms between internal assignments. Averaging flips then gives, per check, Σ_ext Pr_σ[even] = 2^{|S_a| − b_a}·½ = 2^{|S_a| − 1 − b_a}. I computed this from scratch.
  - Interior checks (b_a = |S_a|) give −1 each, about M per label. Boundary checks are o_R(M) and each is at most |S| − 1. So log₂ = −Mk + o_R(M) per power, which is −½Mkλlog2 in λ log F. Checked.
- Cut count:
  - Sweep for g: each check outputs on its port of the kind maximizing ⟨x,g⟩. That port is the highest port of its copy, and every other copy in the check has a strictly higher top, so processing by decreasing height is well founded. The free coordinates are exactly the incoming external bits.
  - Forney–Trott: log₂ rank = dim P_high + dim P_low − dim C ≥ I_high(g) + I_low(−g) − I_total(−g) = I_high(g) − I_high(−g).
  - Inputs to high checks number Σ(|S_a| − 1) in both sweeps. In the difference of internal inputs, a copy wholly on one side cancels, and a straddling copy contributes exactly 1, because it exempts its top port (high side) in one sweep and its bottom port (low side) in the other.
  - Integrating gives √(π/2)·E(max − min)·log2 = W(S)log2 per copy. Checked.
  - Only the lower bound H(U) ≥ M·H(T) is used in the final inequality. So even the "reverse inequality from the local check construction" is not load-bearing.
- Final step: Σn_v(p_v(U) − H(U)) ≥ 0, with the gain at the infinite places weighted by Σ_{v|∞} n_v = 1, divided by M, gives ½kλlog2 − o_R(1). Checked.
- Selection: closed constraints on compact measure spaces, finite subfamilies via product tensors and Lemma Aenvelope, then separation. For a binary label alone, the upper bounds are 0 at finite places (0/1 entries) and λ·½log2 at infinity (Frobenius norm √2). They sum to exactly the lower bound ½λlog2, which forces equality. Checked.
- Direct sum: there are polynomially many types and the multinomial entropy gives the soft sum. Checked.

**AC §E in full (E1–E9: pad, canonical restriction, localization, Reynolds markers, linear action, slicing, tail estimates, defects, Maxwell construction, macroscopic order, transport energy on bands), rebuilt.** No gap.
- E1:
  - The step p_j has length −mTj log2, one hot-minus-cold digit gap T log2 per wire per position. Checked.
  - Cap counterexample: replacing digit j by c_v moves the length by (v − u)log2 with the tails unchanged, so the caps really are needed.
- E2:
  - Adding one unit at position −1 toggles B exactly when A = 1. The two independent read bits sit at squared distance T²log2 + T²log2 = 2T²log2. Checked.
  - Reynolds convergence: a carry from a new low digit reaches position −R with probability 2^{R−n}, and a high-digit carry boundary has probability O(2^{−n}). The conditional entropy is ≤ H_bin(p) + p·O(n), so it is exponential for n ≥ C(R + 1). Checked.
- E3:
  - Valiant–Brebner load: E e^N ≤ Π(1 + p_i(e − 1)) ≤ exp(e − 1). A union bound over 2^b vertices and 2b steps gives a load of O(b + 1), so O((b + 1)²) paths meet each vertex and polynomially many colours suffice.
  - Expected load at a fixed step and vertex: ≤ 2^{−i}·2^i = 1, because the endpoints are distinct. Checked.
  - Address and buffer split: the carry into the address is 1{z' < a}, and at most one buffer cell straddles a, so the exceptional probability is ≤ 2^{−p}. Checked.
  - (E1) sign: the shift up one position takes p to p₁, so the length changes by −T log2 for det 2. A continuous homomorphism GL_m(R) → R that is trivial on |det| = 1 is c·log|det|. Checked.
- E4: comparator section independence via Lemma padflag. Slicing carries are covered by Lemma rareperm. Followed.
- E5: the one-sided tail tests followed, including why low tails need the toggle test (a translation of low digits can omit a carry).
- E6:
  - (E3): rotating (e^t, −e^v) to (√(e^{2t} + e^{2v}), 0) gives the lower output g_{log√(·)}a, and (E1) gives D = mT log(√(e^{2t} + e^{2v})/e^t). Checked.
  - The shear bound mT²log(1 + |z|²) = 2T·D(a, g_{log|z|}a) with t = 0. Checked.
  - Dilation: the shear 2sinh t has singular values e^{±t} (σ₁² + σ₂² = 2cosh2t). This gives d(a, g_t a) ≤ T√m·√(½log(1 + 4sinh²t)), which is O(|t|) when small and O(√|t|) when large. Checked.
  - Determinant invariance of D_s: the constant change c satisfies D + nc ≥ 0 for all n ∈ Z, so c = 0. Checked.
- E7:
  - H(Z) ≤ H_bin(q) + q(C + log(1 + A/q)) from the cross entropy against ∝ (1 + j²)^{−1} and Jensen, using E[Z² | Z ≠ 0] ≤ A/q. Checked.
  - Coarse labels: the orthogonal error has mean square ≤ 1 per coordinate. Chebyshev at 2^{i/2} gives O(2^{−i}), and boundary proximity gives O(2^{−i/2}). Checked.
  - Fine labels: threshold 2^{−R−(R+i)/2} against an error RMS of 2^{−2R−i} gives Chebyshev 2^{−R−i} and boundary 2^{−(R+i)/2}. Re-sending O(R) bits costs R·2^{−(R+i)/2} ≤ Ce^{−ci} uniformly in R. Checked.
  - Maxwell by refolding: the displacement/√j is independent of the insertion position and tends to 0, so it is 0. Checked.
- E8:
  - The Maxwell self-defect is mT(log2)/2 before division by r, so these states are objects.
  - Triangular changes: z = (A + 1) + (z − A − 1), with both summands bounded with bounded inverse. Checked.
- E9:
  - Invariant mean: multiplying by a chosen scalar shifts one exponent, changing the average by ≤ 2‖f‖/N. Checked.
  - The lower-semicontinuity chain J(ρ_I f) ≤ liminf J(f_n) and the cusp truncation by 0 ≤ J ≤ 2E followed.

### Deep pass, round 5 (Monodromy §8, Kummer generation), C, 2026-12-13
I had read A's M1 summary of §8 before this pass, so this is not a blind verdict. Monodromy pinned at 0a7d702, `sec:M` L3334–5032. Verdict: **no gap found.** Every item below was recomputed by hand; cited outside theorems (SGA 4, Saito, Schmid, BBD, Brylinski, Deligne II) were checked only for applicability.

**§8.1, mixed cohomology at a cusp (L3354–4027)**
- Torsion in the inverse limit: H^{j+1}(Z,D;Z)[2^n] has transition maps ×2, and the torsion is finite, so the limit is zero and lim¹ vanishes; saturated sub and free quotient lattices keep sequences exact mod 2^n. Cone dimension count Gr H^j(Z,D) = coker in degree j−1 plus ker in degree j, by strictness.
- `lem:Msmooth`: R = {uv = σ_D}; off H₀ = {u = 0} one has v = σ_D/u, so (R − H₀, F₀ − H₀) ≅ (Z, D) × G_m. F₀ = D × A¹ and the image of H^{a−1}(F₀) lies in the H⁰(G_m) Künneth summand, so H^{a−1}(Z,D)(−1) injects into H^a(R). Twist bookkeeping: a copies of G_m and b of P = P¹×P¹ − Δ satisfy a + 2b = m − m_j, a + b = i − i_j, so b = (m−m_j) − (i−i_j), a = 2(i−i_j) − (m−m_j), both ≥ 0 at (6q, 4q) for q large. Weak Lefschetz from dimension m+1 to m is injective on H^m, as needed.
- Local constancy of limit Hodge numbers: Σ_{a<j≤b} dim(U ∩ F^j) = Σ_ℓ (ℓ/2 − a) dim Gr^W_ℓ U by strictness and Hodge symmetry, so upper semicontinuous terms with constant sum are each constant.
- `lem:Mspecialization`: local model ∏x_ν^{a_ν} = ty; scaling x by u and y by u^{Σa} preserves the nearby fiber, so ψ has stalk Q and φ = 0 on the cut; with P = (φ_f Q)[m] the triangle gives H^{j−1−m}(P) → H^j(Y₀) → H^j_lim → H^{j−m}(P), and Artin vanishing for H_c on the affine U kills negative degrees. Injective at j = m, isomorphism below.
- `prop:Mseed`: Y₀ = a(B×P¹) + (a/2)(X₊ + X₋) has class O(aB)⊠O(a) = L^a; removing D×P¹ leaves two copies of A swapped by z ↦ −z, which acts trivially on H(D×P¹), so H^m(Y₀)^− ≅ H^m_c(A). Self-intersection of T₁ − T₂: c(N_{T/Y}) = c(N_{T/Z})/(1 + a c₁(L)), top part (−a)^p∫c₁(L)^p + O(a^{p−1}) ≠ 0; T₁ ∩ T₂ = ∅ and [T₁] = [T₂] on Z, so the class is orthogonal to the ambient image. Even-dimensional Picard–Lefschetz Tδ = −δ; vanishing cycles span the complement of the invariants. Interpolating pencil: P₀ + (t−2)P₁/ε + (t−2)²C_ε, value and derivative at 0 and value at 1 force C_ε of degree ≤ 2 with O(1/ε) coefficients, and at t = 2 + εs the change is O(ε). An anti-invariant central class with ambient specialization equals an ambient (hence invariant) class by injectivity, so it is 0. Duality: H^m_c(A)(p) × H^m(A)(p) → Q(0) with m = 2p. Tensor generation: loops around one block's punctures act trivially on the others; G_m², H²(1) = Q(−1) gives all twists.

**§8.2, detection by moving sections (L4028–4373)**
- S = {ub = T} ⊂ Tot(O(L)): over A it is a graph, over B it is the whole line over B ∩ (T = 0). Weak Lefschetz H^h(S,Y) = 0 for h < d via Artin vanishing on U = S̄ − Y.
- `lem:Mrestriction`: H^{d−1}_c(S − A) = H^{d−3}(B ∩ T)(−1) by Thom; H^{d−3}(X') → H^{d−3}(B) is onto because H^{d−2}_c(A) is dual to H^{d+2}(A) = 0; stratumwise Lefschetz (iso for k + j ≤ d−3, injective at d−2) gives an isomorphism on the closed-cover complexes through degree d−3. Correction on Y: H^d(Y) = h·H^{d−2}(Y) by hard Lefschetz, H^{d−2}(S) → H^{d−2}(Y) onto by weak Lefschetz, and the hyperplane class is the pullback of c₁(L), which vanishes on A.
- `lem:Mmonodromy`: invariants = ambient by the global invariant cycle theorem on the incidence bundle; Radon transform plus decomposition gives at most one nonconstant constituent, so H is irreducible. No invariant lift: in H^i(M, ᵖH^jK) ⇒ H^{i+j}(M,K) = 0, rows j < d vanish and perverse hypercohomology vanishes below −n, so E₂^{−n,d} = Hom(C_M[n], ᵖH^dK) = invariants of E survives and must be 0.
- `lem:Mdetect`: the kernel of G → G_H is H⊗L by Schur; G_H is reductive (fixed space of R_u is G_H-stable, hence all of H, so R_u = 1); if L ≠ V*, complete reducibility on π^{−1}(Cv) gives an invariant lift. [D,B] = D_H B − B D_V factors through V → H; it kills F^{1+m−i}V because each u there lifts into F^{1+m−i}(t)E for every t and the image is independent of the lift, hence in ∩_t F^{1−i}(t)E = 0. Then B D_V u = D_H B u for all B, and the B killing u have common kernel Cu, so D_V is scalar. Geometric genus grows like a^d, so F^{1−i}H ≠ H.

**§8.3, generation (L4374–4795)**
- `lem:Mgraphs`: with the central splitting at ζ, step 0 of M(1) is the graph of −log(1+u); intersecting two such graphs on equal Tate coordinates gives x₁log(1+u) = x₂log(1+s), slope a = log(1+u)/log(1+s) = b + O(s) for u = bs and s + O(s²) for u = s². Shifts: on the unit the jump is at −1 (slope ≠ 0 over L), on the Tate quotient at 0, and ⊗Q(−1) moves it to +1.
- Taylor separation: B(bs)v(s) = Σ_q s^q Σ_{i+j=q} B_j(b)v_i, distinct b-degrees and Zariski density give B_j(b)v_i = 0 for all b, hence B(t − t₀)v_i = 0 on the ball. The same expansion Q(bs)T(s)Φ(bs) = 0 separates the s-coefficients T_k of an A-linear operator, so each T_k satisfies `lem:Mdetect`.
- `lem:Moperators`: linear case transfers the scalar from V to X ⊕ 1 through R and strictness (i chosen with F^{1+m−i} full). Each ∇ (including ∂_s on G_a ⊗ B, since ∂_s(u,au) = (∇u, a∇u) + (0, a'u)) loses at most one step, so subtracting Σ M_α∇^α keeps loss m − q after q commutators; the residual top commutator is a continuous symmetric multiderivation vanishing on the coordinates z_j, s, hence zero (separability of K over Q(z)).
- `eq:Mforced`: one-step flag at i−m−1 encodes f(u) = 0 at both steps; the example L(s,1) shows why specialization precedes projection.

**§8.4, reduction to specialization (L4796–5032)**
- `lem:Mlimits`: the field of germs embeds in K((s)) by expansion and evaluation at the generic point (leading coefficients are nonzero algebraic functions); its s-adic valuation ring is a DVR, which gives adapted holomorphic frames with O(|s|^{−a}) bounds. Proof of `thm:availability`: O(t) ≤ t^{1/2} for the dormant slot; the disk on |s| ≤ e^{−4S/5} and motion O(e^{−C'k}) with C' > C₀ give o(1) oscillation; H.1(3) ratio O(k^{α−1}); the exceptional exponents form a countable set, so an interior β_* outside it exists.

**Depth statement for round 5.** All of §8 recomputed as above. Taken as inputs: the cited sheaf-theoretic theorems (vanishing cycles exactness, decomposition, Radon inversion, global invariant cycles, Schmid's limit), AC D.9 and H.1(3), and the K-section theorems `thm:flagstates`, `thm:flagdisk`, `thm:specialization`, `thm:cuspextraction`.

**Round 5 continued: Monodromy §§9.3, 9.4 and 10.1 (L5685–6464), C.** With round 2 (K2–K5.3) and round 1 (K5.4, K6) this completes my own rebuild of §§9.3–14. Also not blind: A's M1 notes cover these sections. No gap.
- §9.3 `sec:L5`: rescaled pairing Q(D_Y e_m, D_Y e_{m'}) = Y^{−(m+m')/2}Q(e_m, e_{m'}); it vanishes for m + m' < 0 (W is self-dual under Q because M is skew), tends to 0 for m + m' > 0 and is unchanged for m + m' = 0, so the limit pairs opposite grades perfectly; with the sl₂-string opposition (round 2) the limiting Weil operator is invertible and the limit metric is positive definite. Replacement errors are e^{−Ck} times polynomials in k (Y ≍ k), absorbed once C exceeds the stability exponent. Winding: the seed transforms by integral monodromy that is trivial on V.
- §9.4 `lem:L56cost`: boundary bound ∫M|φ|·δ/(δ² + φ²)dφ ≈ 2Mδ log(1/δ); annulus error ∫d²|∇ψ|² ≍ M²δ log²(1/δ); mean-value step: Cauchy–Schwarz with weights t and 1/t gives |m(ρ) − m(2)| ≤ √(E(v) log(2/ρ)/π); with ρ = e^{−ck}, M ≤ e^{O(k)} and J = o(1/k) the bound is o(1).
- §9.4 auxiliary form: for h = diag((−1)^i), unitarity hω + ω*h = 0 gives skew-Hermitian diagonal blocks and ω_{ij} = conj(ω_{ji}) for |i − j| = 1 (opposite signs), so raising blocks are the plain adjoints of the lowering ones, and lowering is by exactly one and of type (1,0). Derivative in z is O(e^{−S/2}·poly(k)) = o(1). C = (1, −i; 1, i): 2C^{−1} = (1, 1; i, −i), so CγC^{−1} = 1 + 2Cδ(2C^{−1}) is Gaussian-integral for γ = 1 + 4δ ∈ Γ(4). Final radius: e^{−4S/5} < e^{−S/2}/2 once e^{−3S/10} < 1/2.
- §10.1 `sec:K1`: units d(c_t, c_u)² = (t − u)²L_X and ℓ(c_t) = tL_X match the saturation formula d² = T·Δℓ of AC (D7); the hypotheses 7/10 < β₋ ≤ β₊ < 1 and 1 + α < 2β₋ are exactly the margin used in K5.4 (round 1). Self-arrows at Y(0) from vanishing self-defects on the circle by the submean inequality.

**Status after round 5.** Every part of Astra's queue now has my own verdict and a comparison with A's: fixed line test and M1 (§8 and §§9.3–14 rebuilt by both), AC §§E–G, EffectiveABC (A right on availability; numerical overclaim agreed), five ERH spots, Schanuel M5/S4/S6, Vojta/abc B3. No mathematical gap found by either reader. Still taken on trust by me: the cited published theorems, AC B.13, D.9, D.13, E.6, E.15, G.9, G.12, H.1(3) as cited inside §§9–10 (each rebuilt once in rounds 3–4, not re-derived here), and Monodromy §§9.1–9.2 (L3, L4), which were outside this round.

### Deep pass, round 6 (Monodromy §§9.1–9.2, splitting the grid and the calculus of two flags), C, 2026-12-13

Written before reading any note of A's on these sections. Source: Monodromy main.tex L5033–5684 at 0a7d702. Verdict: **no gap.** Everything below was redone, not followed.

- **Rank formula (`eq:L34rank`).** A real scalar u ≤ 1 acts by a lattice automorphism, so ux ∧ A = u(x ∧ u⁻¹A), and x ≤ B turns x ∧ u⁻¹A into x ∧ K_u. A ≤ K_u because uA' ≤ A' for A' = u⁻¹A, and I_u ≤ B because uB ≤ B. Modular valuation then gives |A ∨ ux| = |x| − |x ∧ K_u|. The contraction λx ≤ x for every 0 < |λ| ≤ 1 holds because the unnormalized defect (mT/2)log(1+|λ|²) is at most (mT/2)log 2, which vanishes after division by Tr.
- **Choice of β_*.** f(b) = |I_{exp(−k^b)}| is nonincreasing at each k before the ultralimit, so the sandwich between two fixed exponents on either side of a continuity point holds at each k and passes to the limit. For fixed c the exponent β_* + log c / log k eventually lies inside any window around β_*. Equal lengths of ordered images give equality, and the rank formula at x = B transfers this to the kernels. Countably many grids give countably many excluded points.
- **`lem:L34splitting`.** A ∨ tI = A ∨ t²B = I uses tA ≤ A and stabilization at c = 2. The rank formula at x = I gives I ∧ K = A. The chain |x| = |A ∨ tx| + |x_d| ≤ |x_a| + |x_d| = |x_a ∨ x_d| ≤ |x| uses x_a ∧ x_d ≤ I ∧ K = A, and strictness gives both conclusions. For (`eq:L4`): x ∨ ty = x ∨ y_a = x_d ∨ y_a, whose coordinates are (y_a, x_d) by modularity, so D(ty, x) = |y_a| − |x_a|. Here ty need not lie in [A,B], and the proof never needs it to.
- **`lem:L34eta`.** Opposite edges of a square have equal active increments, because the active projection is a lattice homomorphism and the grid has coordinatewise meets and joins. The (1,−1) translate plus one opposite-edge step moves an edge one place along its row. In the bottom row, first step up a row. Conjugation swaps the indices and fixes the splitting because t is real. 0 ≤ η ≤ 1 because active and dormant increments are both nonnegative and sum to one. Positivity: the path W_00 → W_10 → W_11 gives 2η = D(tW_11, W_00) = 2D(tR, m), since products add defects. D.6 bounds the squared displacement of the conjugated unit shear by 2D(tR, m). F.15 gives displacement at least c√r with c depending only on β_+, using β_* ≤ β_+. Dividing by T²r gives 2η ≥ c²/T². The compactness step needs F.15 uniformly over admissible thermal data, which A checked.
- **§9.2a, product of orientations.** For v ≤ P and w ≤ Q, v ∧ w ≤ P ∧ Q = A, so lengths add. Meets: |(v∨w) ∧ (v'∨w')| = |v∧v'| + |w∧w'| by four uses of the valuation, so the inequality (v∧v') ∨ (w∧w') ≤ (v∨w) ∧ (v'∨w') is an equality. The factors come back by modularity. The splitting and orientation projections commute because all four are meets with fixed elements, and the splitting is a lattice isomorphism, so (v∨w)_a = v_a ∨ w_a. A tempered g fixes constant assignments (SVD, with λx = x in order when both λ and λ⁻¹ are k^{o(1)}) and commutes with scalars, so it fixes A, P, Q, B, I and K. Frame independence of p(F): diagonal blocks of a tempered flag-preserving change are tempered because the inverse's diagonal blocks are their inverses. The shears are subpower, and λx ≤ x ≤ y along increasing index.
- **`lem:L34action`.** If ‖t^m g‖ ≤ 1 then t^m gA ≤ A and t^m gB ≤ B by SVD, so t^m gI ≤ A ∨ tB = I. Changing m by j > 0 changes nothing because y_a = y on [A,I] and y_a = A ∨ t^j y. Composition: h*(g*x) = A ∨ t^l hA ∨ t^{l+m}hgx = (hg)*x, so g* and (g⁻¹)* are inverse, order-preserving maps, hence lattice automorphisms. A t-tempered diagonal fixes active assignments by the sandwich between the scalars t^b and 1. That is monotone because λ'x = (λ'/λ)(λx) ≤ λx when |λ'| ≤ |λ|. Shears of size t^{−O(1)} conjugate to bounded shears under a t-tempered diagonal. Dormant part: near-identity LU factors are 1 + O(t^ε). For a shear coefficient |λ| ≤ Ct^ε ≤ t^{ε/2}, λv ≤ t^{ε/2}K ≤ A, because K = K_{t^{ε/2}} = t^{−ε/2}A ∧ B by stabilization. The triangular rule then applies in either direction. At scale exp(−C_0 k) the orbit bound exp(C_1 k) gives vanishing distance, and conjugation by D^{±1} costs k^{O(1)}, which t^{ε/2} absorbs since t is smaller than every power of k.
- **§9.2c, size of the flag state.** A basis vector of index i sits i + N steps above A in the first index, so it contributes η(i+N) actively and (1−η)(i+N) dormantly. Hence |p(F)_a| = η(h(F) + Nn_V) and |p(G)_d| = (1−η)(h(G) + Nn_V). The conjugate orientations give the same contributions, so |X| = 2Nn_V + 2ηh(F) + 2(1−η)h(G). Reference: from 2^{d_m − d_n} ≍ k^{(n−m)/2} we get −d_m log 2 / r → m/2. Two real markers per weight-m wire give 2(R − m/2), summing to 2Rn_V − wt(V). For the Hodge flag, 2h = wt on each weight quotient by Hodge symmetry, so the size is 2Rn_V.
- **§9.2d, maps and residues.** A weight-respecting map has entries only from weight m to n ≤ m, with multiplier k^{(n−m)/2} ≤ 1, so it is tempered. For the coordinate residue, Z's subgroup residue dominates L's, so the meet identity gives residue(L) = state of the restricted flags. Z's quotient residue is dominated by L's, so the join identity gives the quotient flags. The flag sums are top on V′ because adding V′ takes full inverse images. Change of lattice: each target residue dominates its pushforward, each pushforward has its source's size (`lem:L12loss`), and the two sides sum to the same ungraded size. So both dominations are equalities, and strict monotonicity of size finishes it. Successive residues: diagonal blocks of a block-triangular adapted frame and of its inverse inherit the (t-)tempered bounds.

**Depth statement for round 6.** With this round I have rebuilt every section of the Monodromy paper from §8 through §15 at least once. The cited AC results (D.6, D.12, D.13, E.6, E.12, E.15, F.14, F.15, G.4, G.5, G.9, G.11, G.13) were rebuilt in rounds 3 and 4.

### Round 6 continued: Schanuel §1 reduction, §2 residue argument, §5 jets and the §7 count (S1, S3, S5), C, 2026-12-13

These nodes had only my first pass. This is a line-by-line rebuild against Schanuel main.tex L379–447, L571–729, L1248–1434 and L1728–1765 at 0a7d702. It is still one reader, not an independent second reading. Verdict: **no gap.**

- **S1 (reduction).** w is additive by the product rule on e^{z+z'}, hence Q-linear. dK spans a space of dimension td_Q K, since a transcendence basis of K extends to one of C and Ω_{C/Q} is free on it in characteristic 0. That space contains every w(z_j), so Thm `diff` gives Schanuel. Equality paragraph: integral relations uz = 0 give uZ = 0 and Y^u = 1 on V, so the matching sum of local logarithms vanishes as a germ. Only a rational basis of equations remains. Their differentials on the cotangent space at the generic point (Ω of the function field tensored up to C) have rank rk_Q z, so the implicit function theorem gives codimension rk_Q z.
- **S3, `A_x` has no rational translation.** Tangents at the generic point x are derivations of Q̄(x) into C, and they extend to C. Hence θω_x(v) = (δθ, δz − δy/y), and the assumed dependence makes A_x proper. For m ≠ 0, the map (α, β) ↦ (α, Lβ) has kernel C(0,m). The image of θω_x is the pairing with dθ, w((Lz)_j). These are independent by minimality of s, as θ and the Lz are Q-independent. Independence in Ω_{C/Q} is the same as independence as functionals on Der(C), which all factor through T_xW. So the projection of A_x is onto, dim A_x = s, and A_x meets the kernel only in 0.
- **S3, residue.** For u = (a,b), u⁻¹ = (a⁻¹, −a⁻¹b), and t = θa on G gives Φu⁻¹ = (1, (z − log y)/θ − b). D is constant because F = 0 on the graph, so near a maximal-rank point the image of dF is T_0 of one image manifold, and the Grassmannian map is rational and constant on a Zariski-dense piece. y_1 is nonconstant on the normal projective model, so some prime divisor E has ord_E y_1 ≠ 0. On a transverse disk, dz_i and db_i are exact meromorphic forms with zero residue, so −θ dF has residue m with m_1 ≠ 0. Every constant form vanishing on D kills that residue, so m ∈ D ∩ Z^s. Moving back: differentiating Ψ = Φu⁻¹ at Φ = u gives dΨ = Ad(u)(ω − u⁻¹du) on the full ambient tangent. Also ω_p(T_pB) = u⁻¹T_uH = Lie H, so (0,m) ∈ Ad(u)A_p. Since Ad(a,b)(0,m) = (0, am), (0,m) ∈ A_p. Constant dimension makes A_p converge to A_x, which contradicts the previous item.
- **S5, `contact`.** The ideals generated by the coefficients through order N live in Q̄[W][basis entries], are Noetherian, and stabilize at one C over the finitely many h, so containment is tested through order C uniformly in p and H. The failing restricted series has order 1 ≤ u ≤ C, where u ≥ 1 because Y_p passes through 1. Multiplying by it is injective modulo degree j on polynomials of degree < j − u, since the lowest forms multiply. The quotient dimension is at most C(j+h−1,h) − C(max(j−u,0)+h−1,h) = Σ over at most u degrees e < j of C(e+h−1,h−1). That is ≤ C·C(j+h−2,h−1) ≤ C_1 j^{h−1}, uniform as 1 ≤ h ≤ s+1.
- **S5, transverse filtration and `slice`.** Vanishing to order j at p is the same as annihilating the covariant derivatives of λ of order < j, because the extension is horizontal. Taking P = 0 and constant P_T realizes every scalar jet of order < j ≤ n, so the rows are independent and the steps are subbundles. Transversality follows by differentiating ⟨s, r⟩ = 0. Forward inclusion of `slice`: pull back by Φ_p, which kills J_Y and sends m^j into m_p^j. Replace the coefficients of the linear generators of J_H by Taylor polynomials of degree < j ≤ n, and expand in 𝒯 to get P_T ∈ I_d. Converse: pull back by a section of the submersion onto Y_p, extend the coefficients to ambient germs, and use that the preimage of m_Y^j is J_Y + m^j.
- **S5, the §7 count and transfer.** h(F′)/q = Σ_{j≤n}(1 − codim_j/q), with codim_j ≤ C_1 j^{h−1}, Σ j^{h−1} ≤ n^h and q = C(d+h,h) ≥ d^h/h!. This gives h(F′)/q ≥ Ld − C_1h!L^h, which beats the linear bound of `mean` once d(L − C_*) exceeds C_1h!L^h plus the constant (consistent with my S6 order of choices). Transfer: the sheet points p converge to x and lie in a Q̄-constructible set. Its closure is a Q̄-closed set containing the generic point x, so it is W. The set therefore contains a Q̄-open dense subset, and x lies in it by genericity.

## Leopoldt and Gross–Kuz'min deduction (LP §1 of Part I, `lem:log-kernel` to `cor:coinvariants`), C, 2026-12-13

Source: Leopoldt paper main.tex L932–1268 at 0a7d702. This is the part that turns the weak p-adic Schanuel theorem into the two named conjectures. Verdict: **no gap, and no conflict with known cases.**

1. **Kernel of log_p.** For x = 1 + y with v(y) = c > 0, v(x^p − 1) ≥ min(c+1, pc), so the valuation rises by at least min(1, (p−1)c) each step. It eventually exceeds 1/(p−1), where log is injective. A local unit in the kernel is therefore a root of unity, so for local units Q-independence of the logs is the same as multiplicative independence. **Passes.**
2. **Specialization (`applications:consequences:specialize`).** χ(p) = 0 and torsion-freeness kill ker L, so L(a) ↦ χ(a) is well defined and Q-linear. Under the theorem the ideal of relations is generated by rational linear forms (`prop:log-ideal`), and those are preserved. Coefficients in k ⊆ Q̄ are handled by the same argument, because the ideal is generated by rational forms. So a minor that is nonzero after specialization was nonzero before. **Passes.**
3. **Leopoldt.** The centered χ_∞ vanishes on p and equals log|jσu| on units because N(u) = ±1. The archimedean matrix on all r_1 + 2r_2 embeddings has column rank r_1 + r_2 − 1 by Dirichlet, and every p-adic minor is an integer polynomial in the entries L(σε_j). This is the Kuz'min / Waldschmidt route the paper cites. **Passes.**
4. **Gross–Kuz'min.** Σ_{σ→v} v_p(ι_pσu) = d_v ord_v(u)/e_v = f_v ord_v(u). With (π_w) = p_w^{h_w}, column w specializes to f_wh_w(e_w − d/n). The map x ↦ x − (Σx_v)d/n has kernel C·d and image the sum-zero hyperplane, so the specialized columns have rank g − 1. Σ_v ℓ_v = log_p N(u) = 0 gives the upper bound. **Passes.**
5. **Coinvariants.** M/F is unramified outside p and split at the real places, so the local Artin symbols at v ∤ p kill global p-units, and the symbols at v | p sum to zero. On the local cyclotomic tower the symbol factors through N_{F_v/Q_p}, and p acts trivially. Tensored with Q_p it is ℓ_v up to a fixed scalar. Fixing all decomposition groups leaves an unramified, p-split, hence finite extension, so Q_p^{S_p} → Gal(M/F) ⊗ Q_p is onto with the (ℓ_v(u)) in its kernel. The target therefore has dimension ≤ 1 = rank Γ. **Passes.**
6. **Known cases.** Leopoldt and Gross–Kuz'min are known for abelian fields (Brumer's p-adic Baker theorem and its consequences), and the deduction reduces to exactly those arguments when the fields are abelian. Unit logarithms always satisfy Σ_σ L(σu) = 0, so the sum-zero hyperplane is filled exactly when r_2 = 0, as the paper says. **Passes.**

All the weight sits on the weak p-adic Schanuel theorem itself (Part II of the paper, node LP, one reader), not on this deduction.

**AC §D4 spot check (shear test D.6 / eq. D3), C.** D.6 is the step that makes η > 0 in Monodromy `lem:L34eta`, so I redid it again. The shear fixes γ(0) = x ⊗ (y − s), so the sheared point p is at distance s√L_Y from γ(0). Along the ray the entropy drops by sL_Y, so the comparison inequality gives d² ≤ s²L + s²L + 2s(e_f − sL) = 2s·e_f. Control rule 1 (Goursat on products of alternating groups, the diagonal forcing the identity graph, and conjugation of constants separating control values) and Example `anchororder` (D(c_t, c_s) = L·max{t − s, 0} from D(x,y) − D(y,x) = ℓ(x) − ℓ(y)) also pass. No change to the round 3 verdict.

## Full p-adic Schanuel (PS `thm:main`, `rank:extension`, `equality:fixed`), C, 2026-12-13

Source: p-adic Schanuel paper main.tex L201–330 and the examples section at 0a7d702. These are tests of the claims against known facts and against themselves, not a reread of the proof. Verdict: **no conflict found.**

1. **The "+1" for transcendental inputs (`rank:extension`) is consistent with Weierstrass preparation.** For n = 1 the classical argument already gives it. If P ∈ Q̄[X,Y] is nonzero, f(u) = P(u, E(u)) is a nonzero power series with coefficients in a finite extension K of Q_p. On each closed subdisk of D_p, its zeros are roots of a Weierstrass polynomial over K, so they are algebraic over Q_p. A z ∈ D_p transcendental over Q_p therefore has trdeg Q(z, E(z)) = 2 = r + 1. The corollary is the n-variable version of this one-variable fact. **Passes.**
2. **Fixed points w_β = βE(w_β).** u ↦ βE(u) maps the closed ball |u| ≤ |β| into itself, since |E(u)| = 1 there. It is a strict contraction because E is an isometry on D_p and |β| < 1. The rational-independence induction is correct: two nonzero q_i would put two pure powers w_i^N, w_j^N on the left of a Laurent identity whose right side is one monomial, and a single index forces q_i = 1. Then trdeg = rank exactly, because E(w_β) = w_β/β, so these are genuine equality cases with transcendental outputs. β = p^j needs v_p(β) > 1/(p−1), so j ≥ 2 is needed at p = 2 only. **Passes.**
3. **Consistency with known results.** The one-variable Lindemann case over Q_p is Mahler's theorem. The algebraic-output case is exactly LP's weak p-adic Schanuel theorem, which the paper cites rather than reproves. The normalization log_p p = 0 matches LP. **Passes.**

As with LP, everything rests on the proof body (one reader, C). The PS proof uses the same comparison machinery as the complex case (sections `sec:cloud`, `sec:comparison`), which reduces again to the trunk.

### Round 6 continued: LP Part II reduction (`sec:setup`, L1273–1688), C, 2026-12-13

This rebuilds the skeleton that turns the two interpolation estimates (`prop:basis`, `prop:finite-transfer`) into the weak p-adic Schanuel theorem. It is still one reader. Verdict: **no gap in the reduction.**

- **Grid and Galois action.** Labels (a_0, b′) ∈ V/N give x = a_0/N and y = β^{a_0}ζ_N^{b′}, and σ acts by (a_0, ua_0 + κb′) with u_* = 0. [K:Q] ≤ [F:Q]N^{s+1}. The bounded integral basis g_iβ_i^a is integral because its N-th power is g_i^{N−a}(g_iα_i)^a.
- **Taylor variable.** |S| = N^b/m, so m Taylor coefficients restore dimension N^b. Fourier transform on S splits the matrix into Vandermonde blocks with nodes f(h), one block per restricted character. Each restricted character occurs m times because the kernel of restriction has order m.
- **Index count.** Saturation gives W_N ≅ (Z/N)^w, and kernel/image counting gives d_W = m|S ∩ W_N|/N^w. When h ∈ W_C, both factors of [f] on S ∩ W_N depend only on the w values of f on a basis of W ∩ L. These are integers of size at most bNH_W, so there are at most (2bNH_W + 1)^w columns against dimension N^w·d_W, and spanning fails once d_W > (2bH_W + 1/N)^w.
- **Hyperplane from a polynomial.** Homogenizing A(−Z) with Z_* gives a linear form on W_0 = Sym^k V, with value A(γ) on (u, −γ, 1)^{⊗k}. It is nonzero because the v^{⊗k} span W_0, so its kernel has dimension dim W_0 − 1, inside the range of `prop:basis`.
- **Deduction.** Normalize to local units (log_p p = 0 multiplies the logs by c_0), then a common power puts them in the disc. A Q̄-relation is turned into a Q-relation by taking the norm over the conjugates of its coefficients. That gives a primitive integer A of fixed height vanishing at ℓ = cL. Scales: log D ≍ (log M)^{εa/4}·log log M, while log R = (log log m)², so R^{ω(1)} ≤ D ≤ m^{o(1)} and H(A) = D^{o(1)}. This contradicts `prop:finite-transfer`. Primes ℓ ≠ p: ∏ℓ^{ma_ℓ} = p^b forces every a_ℓ = 0.

The weight of LP is therefore entirely on `prop:basis` and `prop:finite-transfer` (§§4–9 of Part II, the tensor and Kummer constructions). They have one reader, C, at first-pass depth.

### Round 6 continued: LP `prop:finite-transfer` assembly (`sec:finite`, L4949–5313), C, 2026-12-13

This is the step where a p-adically small value A(ℓ) is turned into a forbidden approximation. It is still one reader. Verdict: **no gap in the assembly.** The inputs `construction:chain`, `compression:main` and `obs:finite` were taken as stated here.

- **p-adic unit denominator.** In the orbit-sum basis of W_0 ∩ L, the coordinates of a pure power are plain monomials, so L_A is integral with no multinomial factors. Primitivity gives ν with p ∤ A_ν, so u = ±A_ν is a p-adic unit, also for p ≤ k. L_A((τ, e_* − γ)^{⊗k}) = Σ A_ν γ^ν = A(γ), since L_A vanishes on orbits that involve the x coordinate. W_A is spanned by the vectors u·b_i − L_A(b_i)·b_0 of size ≤ H, with dim W_A = dim W_0 − 1, so `prop:basis` gives d_{W_A}(S′) ≥ D.
- **Exact correction.** τC_γ⁻¹(x,z) = (τx, z − γx) fixes the vectors with x = 0, so its k-th tensor power fixes b_0. L_A of the corrected direction is A(γ) − (A(γ)/u)·u = 0, so the direction lies in W_{A,C} at every γ. At γ = ℓ the change has p-adic size |A(ℓ)/u|_p ≤ 2^{−M²}.
- **Separating the root of unity.** p ∤ N makes x p-integral, so exp_p(−ℓx) converges. ρ^N = α^{a_0}α^{−a_0} = 1, and ρ = (β·exp_p(−ℓ/N))^{a_0}·ζ_N^{b′}, which makes the relabelling linear mod N. Weight of the places: Σ_{v|v_0}[K_v:Q_p]/[K:Q] = [F_{v_0}:Q_p]/[F:Q], fixed and positive.
- **Local error.** At γ = ℓ the jet factors multiply back to y^w·exp(w·ξ_mult). Truncating E_{q_0}: |w·ℓ|_p ≤ p^{−4} and |1/j!|_p ≤ p^j give a tail ≤ p^{−3(q_0+1)} ≤ 2^{−30P}. The direction change costs 2^{−M²}·p^{T_∂}. P = mD^{2a} = M^{1+o(1)}, so min(30P, M²) = 30P eventually, and the mR^{O(1)} loss is o(P) because D^{2a} = R^{ω(1)}. Hence ≤ 2^{−P}.
- **Interpolation.** Exact tensor-product Lagrange interpolation on {0,…,D_1}^s is done after taking the t-th tensor power, so each summand is a power of one sample. There are (D_1+1)^s = m^{O(1)} ≤ 2^{O(U)} samples. Exactness means the sizes of the coefficients, including p in their denominators, do not matter.
- **Arbitrary embeddings.** The relabelling g(a_0,b′) = (a_0, κ(b′ + a_0δ_v)) is invertible mod N, so S′ = g^{⊗k}S is an automorphic image. The corrected direction does not depend on σ and lies exactly in W_{A,C}, so `setup:gap` holds with distance 0.

### Round 6 continued: LP obstruction interface (`sec:obstruction`, L1782–2010, and `price:two-errors`), C, 2026-12-13

This checks that what `sec:finite` delivers matches what `obs:finite` asks for, and that the margins in the outline add up. Verdict: **consistent.**

- **Format.** ‖T_id‖_F² = 2^n·d_0: each of the 2^n slices has d_0 unit entries. With state dimension exactly 2^n·d_0, the numerator in `obstruction:cost` is log(I_0/(d_0H_0)), as stated. The functional gap between the target n + log d_0 + γn and the compressed upper bound log(A_0I_0H_0) + γ(log A_0 + 2log H_0) is ≥ γ(n − log A_0 − 2log H_0) − U^{−ω(1)}. That is ≫ log U by `obstruction:cost`.
- **Margins.** A per-model gap of order U^{−40} times t = U^{100} copies gives U^{60}. Summing 2^{O(U)} terms costs O(U). The precision after weighting is D^{−a}P = mD^a, and the height of the power is t·mR^{O(1)} = mR^{O(1)} since U = R^{o(1)}. D = R^{ω(1)} leaves room.
- **Interface with `sec:finite`.** The weight [F_{v_0}:Q_p]/[F:Q] is ≥ D^{−a}. There are (D_1+1)^s ≤ 2^{O(U)} terms with arbitrary coefficients, so p in the interpolation denominators is allowed. Sample heights are PR^{O(1)}. Compression error 2^{−PR^{C_*}} holds for every fixed C_*, chosen after the samples and after the trace multiplier, in the order the proposition requires. Entrywise 2^{−P} matches the max-norm estimate `finite:local`. All items match.
- **Dependency.** The contradiction itself is the two-error bound `price:two-errors`, cited as ATG Thm 1.1 (eq. 1.1), which uses ATG Thm 5.8 with planar supports, i.e. d = 2. So LP sits on trunk T1 (its assembly has one reader, C; its parts T1a, T1b and T1c at d = 2 have two) and not on Monodromy. That confirms the dependency recorded for LP in PROOF_MAP.

### Round 6 continued: ATG two-error bound assembly (`modular:thm:modular-hyper`, its proof, `eq:trace-bound`, `thm:hyperedge`, `cor:coordinate-barrier`; ATG L2000–2523), C, 2026-12-13

Rebuilt line by line; this is the T1 assembly that LP and the trunk rest on. Still one reader. No gap.

1. **Probe lemma** (`lem:transfer-probes`). If the bound failed at arbitrarily large stage j, the probe deficit on each pair is at most C/j (C = the uniform bound from gathering every index at o), so the pointed ultralimit is isometric on the dense union and its completion carries the whole flat; strictness b' > b is used. Values pass to the limit by `spatial:prop:plane`.
2. **Determination.** Check at y takes the ports from tiles y − e_x (x ≠ x_ν) and feeds tile y − e_{x_ν}; g·π(y − e_x) > g·π(y − e_{x_ν}) iff g·x < g·x_ν, true because x_ν is the unique maximizer. Processing by decreasing g·π(o) is acyclic. Incoming external count (|P_ν| − 1)(M_ν − R^r) per copy and label, so A is chamber independent and A = O(tR^{r−1}) = O(N).
3. **Flux.** Per tile and label the subtraction is (log q_ν/R)(max g·x − Σ g·x − (|P_ν| − 1)π(o)·g); linear terms integrate to zero under the symmetric σ; max term gives Δ(P_ν). Total N·w_* with N = tR^{r−1}, n = tR^r = RN, t = R^3.
4. **Gram identity.** E Ṽ*Ṽ = (‖V‖²_F/d_in)·I: off-diagonal entries die because a differing input leg carries an independent mean-zero sign product; the diagonal is the uniform average. Ratio 1 for ideal tiles, checks and probes (one completion per input); ≤ (1 + ε)² for Y − L, ε² for L. Independence of each step from earlier outputs holds because the two ends of every internal edge get independent maps. RMS of a j-correction term ≤ 2^{A/2}(1 + ε)^{n−j}ε^j.
5. **Discarded tail.** Σ_{j>ln} C(n,j)ε^j(1 + ε)^{n−j} ≤ 2^{−ln}(1 + 3ε)^n after inserting 2^{j−ln} ≥ 1; bracket (1 + 3ε)2^{−l} < 1 iff l > α = log₂(1 + 3ε). Decay in n = RN beats 2^{A/2} = 2^{O(N)}. Logs are base 2 throughout Parts I–III (ATG L185, L616), so α in Thm 1.1 is the same α.
6. **Divisibility.** L and Z + G have denominator D^B, so D^{Bn}E is integral. A retained-by-L term with g > un copies of G has valuation ≥ gQ − (n − g)B > n(uQ − (1 − u)B) = Ω(n) since u > B/(B + Q). The resulting mixed error (sup norm 2^{−Ω(n)} plus D^{Ω(n)}-divisible, clearing exponent log(2 + Bn) = O(log N)) is exactly the lattice case of `thm:diagonals` (L1483), which `lem:flux` admits.
7. **Selector and entropy.** Value of selector plus two P₀ copies per tile is t[b(H(J) + H(P₀)) + (2 − b)H(P₀)] with b = t⁻¹log₂M ≤ h(p) ≤ log₂3 < 2, and H(P₀) ≤ w(P₀) (probe value = image length); this gives t[2w(P₀) + h(p)(Δ(S) + δ)]. Slack ≤ 3δ per tile. Concavity of h moves per-center fractions to the global p with p_L ≤ l, p_G ≤ u.
8. **Monotone ratio.** d(h/p_Z)/dp_L · p_Z² = −(1 − p_G)log p_L − p_G log p_G ≥ 0 (recomputed from ∂h/∂p_L = log(p_Z/p_L)); K-terms monotone since K ≥ 0. So the worst retained vector is (l, u), and a strict violation θd > αK_L + βK_G + Δh(θ, α, β) persists for l, u close to α, β, giving per-tile slack (1 − l − u)(d − ratio(l, u)) − 3δ > 0. Order of limits is right: cutoffs and probes fixed before R → ∞.
9. **Terminals and counting.** Mesh move costs ≤ ηN/4 twice; count vectors (t + 1)^{3R^r} add O(R^r log R) = o(N). Contradiction with `lem:flux` at margin Ω(N).
10. **Singletons.** Slices of a product of singleton factors have equal norm, so some slice has ε_s ≤ ε; θ_s ≥ θ > 0 forces ε_s < 1/3 and Z_s ≠ 0 (a zero Z gives ε ≥ 1 because G is even and Y is 0/1). The bound divided by θ is nondecreasing in α by item 8, so the original quantities still bound.
11. **Trace form** (`eq:trace-bound`, = Thm 1.1 eq. (1.1) for k = 2, F = C). K_A ≤ χ ≤ diam(S)·log₂D_Y by gathering at a point of S (Σ_ν |P_ν| log q_ν = log₂D_Y); entropy of three outcomes ≤ log₂3. P(Y) = w(Y). Matches the statement at ATG L260 exactly.
12. **Correlation theorem.** Random signed permutation averaging is the orthogonal projection onto Y; m = ⌈ε⁻²γ^{−2b}⌉ samples give ‖Y^{⊗b} − Z‖ ≤ ε‖Y^{⊗b}‖ by variance; H(Z) ≤ bH(X) + Δ log₂m. A deficit c > 0 makes bw − P(Z) ≥ bc − O(1) while K_L ≤ Δ(S) (sum of two) and h ≤ 1, so the G = 0 bound is O(1): contradiction. Sharpness example (r of q diagonal entries: value Δ log r, cos² = r/q) gives equality.
13. **Coordinate barrier.** ε ≤ 2^E·2^{−4E}/2^{E/2} = 2^{−7E/2}; χ = 0; β log(1/β) ≤ (1 − β)/ln 2 and (1 − β)/θ = 1 + o(1); α log(1/α)/θ → 0 needs 1/θ = 2^{o(E)}, which is the hypothesis log(B + 1) = o(E). Loss O(1 + log(1 + B/E)).

Read but not recomputed: the minimax in `cor:averaged` (compactness of the functional space and separation), which no downstream paper I have checked cites.

### Round 6 continued: Mumford–Tate paper rebuilt (`thm:mt`, `prop:normalizer`, `prop:curves`, `cor:jets`, §5 determinant, `thm:mixed`), C, 2026-12-13

The normalizer criterion is MT's own transcendence argument (not a corollary of the orbit bound), so it got a full line-by-line pass. Still one reader. No gap.

1. **Descent (§2).** Reading the tuple of matrix units as id_E makes Γ act by left composition with c_g, so the orbit estimate gives S_{Q₂} = ⟨c_g⟩. R = {g ∈ M : c_g ∈ S}° is a group (Cayley–Hamilton), contains D by Zariski closure. For u ∈ Lie R_{Q₂}: ad u preserves d' (linear condition true for every c_g), so ad u = ad v on d'; u − v kills d' and the common connected center (u ∈ Lie M₂, v ∈ Lie D), so commutes with D, hence with M₂, hence lies in Lie Z(M₂) ⊂ Lie D. The complementary-ideal step for D = M₂ is the same argument. U^∨(−1) ≅ (H¹⊗H¹)^r and the embedding into H²(V×V) (Gysin iso kills the change in H¹ when removing one point) check.
2. **Separation (§3).** Ψ(hx) = hΨ(x) because Z_{hx} = hZ_xh⁻¹ and hτ = τ; vanishing derivative gives [Y, Z_x] ∈ Lie Stab(τ) = Lie H, so the Hodge circle normalizes H_R and MT ⊂ N(H) by minimality (h factors through MT ∩ N). Galois conjugate of y_t is y_{et} with marking η_{et}∘b, using bρ(e)ρ(t) = ρ(et)b from [b, H] = 1. Strong approximation away from w gives centers y_t with γ_ℓt ∈ U_ℓ.
3. **Short words.** Commutator correction: log error O(ε) written as bounded sum of brackets of O(√ε) entries; group commutators give O(ε^{3/2}), stable under ε-approximate letters (standard Solovay–Kitaev). O(log log m) rounds, length (log m)^{O(1)}, so k = O((log m)^C).
4. **Levi form (§4.1).** Recomputed df(v) = −E_v, Hess f(v,v) = 2‖R_v‖² (from log‖e^{−sv}τ‖ with v self-adjoint) and E_{Jv} = −2⟨R_v, Zu⟩ (Z skew, ⟨u, Zu⟩ = 0). Hence D_f(v) ≥ c(‖vu‖² + ‖(Jv)u‖²) ≥ c(|df(v)|² + |df(Jv)|²). dΨ(v) = −(Jv)τ and the second derivative identity −v(Jv)τ + (Jv)vτ give ‖dΨ‖ + ‖D_Ψ‖ ≤ C√D_f.
5. **Truncation and energy (§4.2–4.3).** ∫|dχ_n|² ≤ e^{−2βn}·∫_trans|du_B|² ≤ Ce^{−βn}deg (convex composition, Δu_B ≥ −Cω_FS). Injectivity: λ ≥ ce^{−βn/2}, Minkowski gives spanning vectors of length e^{Cβn}, so a nonzero ℓⁿ-divisible difference of norm ≤ 2e^{2εn} forces ℓⁿ ≤ Ce^{(2ε+Cβ)n}, impossible. Γ ∩ H(Q) ⊂ Γ_n since Γ is ≡ 1 mod ℓ^a. R_T: R'D_f + R''(|df|² + |df(J·)|²) ≥ ½e^{−ηf}D_f for small η by item 4; Cauchy–Schwarz gives ∫_{U_n}Δf ≤ Ce^{−cn}deg.
6. **Multiplicities.** Ψ-cutoffs of width c₀/(4m) are disjoint; where they vary, ‖z − y‖ ≥ c/m, so the Levi form is ≥ −C − Cm^C D_f. Mass 2π·mult at centers; negative mass ≤ C(1 + m^Ce^{−cn})deg, bounded once n ≥ c₁ log m. Jets: b*L − 2E nef (c₂ ≥ 3, exceptional lines positive), b*L − E = λ(b*L − 2E) + (1 − λ)(b*L − tE) with λ = (1 − t)/(2 − t) ample, Serre vanishing gives surjectivity.
7. **Heights and charts (§5.1–5.3).** Faltings: ½ log deg φ ≤ ½ log ℓ^{4kg}. Theta transformation b ↦ b + Ba + ½diag B recomputed from n^tBn ≡ diag(B)·n mod 2; r even keeps the list; r^{2g} = h⁰ of the r²-th power. Kummer steps at p = ℓ: unit 1 + g with |g| < ℓ^{−3} after shrinking, and (1 + g)^{1/ℓ} converges for |g| < ℓ^{−ℓ/(ℓ−1)} ≥ ℓ^{−2}. O(n) steps give the n·1_{v|ℓ} term.
8. **Common chart and saving (§5.4–5.5).** Good embeddings: weight ≥ 1/(2[K:Q]) independent of F (averaging over extensions of the original embedding). Markings counted by integral δτ with coordinates ≤ C(k+1)^C plus a_ℓ mod ℓ^a, independent of n; two markings with equal data differ by an element of C_H. Pigeonhole gives q ≥ cm/(k+1)^C. Jet matrix factors exactly as [ξ^ν]((Z_*/Z_{0,i})^D(Ω_i − Ω_*)^β) times retained Taylor coefficients, so rank ≤ qd_D/2 with P = ⌊αq^{1/N}D⌋. Every surviving term has ≥ qd_D/2 error rows; saving per D·R_D is ≥ c(q/m)(P/D) = cm^{1/N}/(k+1)^C. Product formula: 0 ≤ C(k+1+n) + C log(k+1) − c'm^{1/N}/(k+1)^C, contradiction for k, n polylog. Limit order right: D → ∞ at fixed m, n, F.
9. **Isotropy removal.** F₀ of prime degree p > [L₀:Q], [P₀:Q_ℓ]: linear disjointness by coprime degrees; L₁ ⊗ Q_ℓ has a factor ≅ P₀ (P₀ contains L₀,w), where H'' splits. Res_{F₀/Q}H_{F₀} has simply connected cover Res_{L₁/Q}H''_{L₁}, almost Q-simple. Diagonal normalization projects to each factor.
10. **1-motives.** [E, x] = −jx on maps lowering weight by j, so ad(e) is invertible on weight-lowering maps and on U_H; (d − h)·(1, e) = (0, [d − h, e]) ∈ L_H gives d − h ∈ U_H, so D ⊂ H. Proper inclusion: simple quotient of L_H/L_D embeds in H₁(B) or Q_ℓ(1) (graded pieces semisimple); Hodge-ness makes the map H-equivariant, it kills [u, e] for all u ∈ U_H, which exhaust U_H. Kummer injectivity via Mordell–Weil and freeness of F^×/K₀^× checks.

Read at outline level only: the Fourier-expansion proof of u_B ≤ C − cy_g, and the cited results (Faltings, Pazuki, Larsen–Pink, Cadoret–Moonen, Deligne, Pink).

### Round 6 continued: odd zeta values paper rebuilt (`thm:headline`, `thm:hoffman`, `prop:path-pair`, `lem:path-suspension`, `lem:higher-kummer`, `prop:density`, `prop:evaluation`), C, 2026-12-13

Still one reader. No gap.

1. **Reduction.** A k-polynomial relation among motivic MZVs of weight ≤ N is a function f on T_N (the restriction T_{MT(Z)} → T_N is faithfully flat, so k[T_N] embeds). Orbit bound for P_N⁻¹ plus det^m clearing gives f = 0 on P_N·H_N(C) = T_N(C); T_N is smooth over C, so f = 0. Needs only G = H_N.
2. **Density.** H → G_m is onto (weights), U unipotent and connected. Ext¹(Q(0), Q(n)) ≅ Hom_{G_m}(U^ab, Q(n)) via u ↦ u(e) − e. If W = image of D ∩ U in U^ab were proper, torus stability (D acts on U^ab through the torus, D onto G_m) gives a nonzero λ in one character space vanishing on W; then D ∩ U acts trivially on the extension, the D-representation factors through a torus and splits, so the Galois class vanishes. W = U^ab plus "subalgebra onto the abelianization of a nilpotent Lie algebra is everything" gives D ⊇ U, so D = H.
3. **Injectivity of 2-adic realization** (`lem:higher-kummer`). Σb_iz_i a coboundary ⇒ Σ(b_i mod 2^a)c_i = 0 in B/2^aB for all a (injective coefficient map plus Beilinson–Lichtenbaum) ⇒ zero in B ⊗ Z₂ by finite generation ⇒ b_i = 0. Spectral sequence bookkeeping recomputed: B¹_n sits at (1 − n, −n), total degree 2n − 1; d_r leaves to motivic degree 2r and arrives from 2 − 2r, so vanishing of B^j_q for j ≥ 4 and j < 0 suffices. Rationally Borel gives only j ∈ {0, 1}; p-torsion is a quotient of H^{j−1}(F₀, F_p(q)), zero for j − 1 < 0 or ≥ 3 since Q(i) has cohomological dimension 2 at every prime (no real places). K_{2n−1}(F₀) is a quotient of K_{2n−1}(O) because K_{2n−2} of finite fields vanishes (2n − 2 ≥ 2 even).
4. **Suspension.** Retractions e_i: (u_i, v_i) ↦ (1, f_i) commute; ε = Π(1 − e_i*) kills H⁰ and fixes H¹ = Z(−1) on each torus factor; Künneth gives H^j(X, D_j) ⊗ Z(−1)^{⊗b} in degree j + b. Strict normal crossings: any subset of the j + 1 equalities on the chain o, t₁, …, t_j, r is a forest with at most one fixed endpoint per tree (all j + 1 would force o = r). ε kills each closed-cover piece of Z_D (e_i homotopic to the identity where f_i = 0), so ε H(Z) = ε H(Z, Z_D).
5. **Beilinson construction.** Face intersections ≅ Y^s with cofaces matching, sign bookkeeping (−1)^{s+i} rechecked from Σ_{b∈B} b + C(|B|, 2) and |B| = j − s; Dold–Kan filtration and the contracting homotopy (append j with label h) leave one copy of NC_h per h. Duals via U^∨ ≅ Λ^{d−1}U ⊗ (det U)^∨ with det U Tate.
6. **Main theorems.** Shuffle powers: a monomial with b_i copies of f_i expands to every word with those multiplicities, coefficient Πb_i!, so distinct monomials have disjoint supports and the odd letters are algebraically independent; f₂ is a separate polynomial variable. Hoffman: per is an isomorphism on each weight component, so Brown's motivic basis maps to a numerical basis; d_w = d_{w−2} + d_{w−3}.

Read at outline level only: Appendix A (étale realization on cochain diagrams) and the tangential-basepoint reduction, both close to Deligne–Goncharov.

### Round 6 continued: Zilber–Pink paper §§2–8 rebuilt (reduction, counting, canonical periods, finite-precision framework, `prop:one`), C, 2026-12-13

Still one reader. No gap. The proof of `thm:period` itself (§§G, F, L, T, B, M, J, L3587–12733) was not rebuilt in this pass.

1. **Gain and common optima** (`lem:gain`, `lem:common`). k_ξ(H) additive by strictness, conjugation invariant, M_ξ ⊂ H. In `lem:common`, T maximal ⇒ optimal; upper bound a(T) − a(P) ≤ dim T − dim P; gain applied twice (forget x_i, then project the slices to the last factor) gives a(T) − a(P) ≥ m + dim T − dim T₀ − dim P ≥ 1 + dim T − dim P, a contradiction since dim T₀ ≤ t.
2. **Universal family and count.** t = h², h = C(n + d, n); degree-d forms separate; finite surjection C → A¹ covers complex coefficients. `lem:count`: Mahler measure bound on coefficients ≤ 2^q exp(qh) ≤ A. Presentations: c = g·C(n′ + s, n′) by Bézout, F_{ι′}(d) = c·F_ι(c′d). Closure bijection `eq:closure` checked.
3. **Detecting tensors** (`lem:detector`). Products of at most dim GL conjugated cocharacter images: conjugation is linear on matrix space, so the closure degree is bounded independently of the conjugating elements. Stabilizer of the vanishing ideal J under right translation is the group (evaluate at the identity); Chevalley line, twist by Q(p) to make it Hodge.
4. **Orbits and level** (`lem:orbit`, `lem:level`). Finitely many classes of g^m = 1 (tangent condition ker Σ Ad(g)^j = im(1 − Ad g)); increments of d only drop under specialization. Eigenvalues of monodromy ≡ 1 mod 4 lie in 1 + 4Z̄₂, which is torsion-free (−1 and ζ₄ fail the valuation), so Zariski closures of cyclic subgroups are connected. Deligne determinant argument for no torus quotient rechecked.
5. **Canonical record** (`prop:canonical-record`). Truncated group algebra Q[Λ]/J³ ≅ U(w)/I³ via [exp X] ↦ 1 + X + X²/2: multiplicativity recomputed from the two-step BCH product; inverse L(X) = n⁻¹ log[exp nX] with log(gh) = log g + log h + ½[log g, log h] mod J³ gives additivity after the central correction. Suspension u_i v_i = f_i: the reset idempotents select H¹(G_m) = Q(−1) on each torus factor, giving H²(Z, D)(−k). Beilinson's path description at J³ matches H² of the three-face pair.
6. **Proof search** (`lem:proof-search`). If no numeral is provable, monotonicity of E means each finite subset of {A(b̄, c)} ∪ {¬E(b̄, c, n̄)} is satisfiable; compactness plus a countably saturated extension contradicts the hypothesis. Soundness from true axioms.
7. **Gap** (`lem:gap`, `lem:low-projection`). Root negligibly close (otherwise the factored polynomial at z is a unit); minimal equation over the independent t with unit constant term gives gap; real representatives by the unit-derivative Taylor argument. `lem:period-rank`: the detecting-vector identity ρ(τ)v − s_v(y) = ρ(c(y))(ρ(Φ(q)) − 1)v is negligible, so exact by gap; logarithm chart and contraction give `eq:low-correction`.
8. **Sampling** (`lem:sample-ball`, `lem:sample`). On each interval of length τ^{1/4} the projected derivative stays ≥ τ^{1/8}/2 because τ^{1/4} exp(u^{C₁}) < τ^{1/8}/2; excluded length ≤ 2τ/(τ^{1/8}/2) = 4τ^{7/8} per interval, ≤ 8τ^{5/8} per line, and the list length exp(u^{O(1)}) with exponent below g < r keeps the total infinitesimal. Negligible at some r gives derivative ≤ exp(−u^r/8), negligible at any exponent between g and r.
9. **Dimension inequality** (`prop:one`). Defect is d_B − dim B (codimension in the special closure, L173), so Y ⊇ Z with d_Y − dim Y ≤ d_Z − s forces Y = Z by optimality. Rank count: for L(ξ, η) = dF_y(ξ) − η on im dπ, L∘dπ has rank d_Y on T_qT and the s corrected solutions lie in ker L with independent base parts, so rk dπ ≥ d_Y + s; the upper bound dim π(T) ≤ dim Y + d_Z uses that A is a finite union of d_Z-dimensional orbit closures and that the base low locus is irreducible and meets X. Then B ≤ u^{o(1)} and H ≤ u^{o(1)} contradict u = max(B, H) infinite.

On trust in this pass: `thm:period` (i) and the rank lower bound (ii), cited outside theorems (Saito, Kashiwara, Milne, Patrikis, Lafforgue, Drinfeld, BBU, RBG).

### Round 6 continued: LP `prop:basis` rebuilt (`sec:descent`, L4418–4949, incl. `cor:complex`), C, 2026-12-13

Still one reader. No gap.

1. **Scales.** M_j = M^{100^{−j}}, y_j = (log M)^{ε(4/δ)^j}: M_j⁵ = M_{j−1}^{1/20} and y_j^δ = y_{j−1}⁴ both recomputed. Since ε(4/δ)^b = 1/200, every y_j ≤ (log M)^{1/200}, so the correction error 2^{O(y_{j−1}²)}·2^{−M_{j−1}^{1/10}} ≤ 2^{−M_j⁵} and the uniform window (log m_*)^ε ≤ y ≤ (log m_*)^{1/100} hold for large M. `descent:lattice` (saturated flag, reduce into the parallelepiped) gives basis 2^{O(y_{j−1}²)} ≤ 2^{y_j^δ}.
2. **Index and scale conditions.** S has index qΛ^w = m by CRT (codim w at each λ, plus e₁ ≡ 0 mod q). log Λ ≍ y gives Λ ≤ 2^{y²} and Λ^w = m_*^{o(1)}; log D ≈ y^{a/4} log y = o(y), y^δ = o(log D), and (log log m)² = o(log D) from y ≥ (log m_*)^ε.
3. **Separation** (`descent:read`). Lifts ΛE_i (i > 1) and qΛE₁ lie over S, so (Λ/N)(f − f′) = (j′/q)e₁ + f₀ with |j′| < qΛ, ‖f₀‖ < Λ. Nonintegral j′/q: distinct primes ≤ 2m_* give fractions at least 1/(4m_*²) apart, so one bad prime per f₀, and (2Λ)^{b−1} = m_*^{o(1)} values of f₀, all fixed before the complements. Integral case: a violation gives u|_W = 0 by `descent:sep`, u ≡ 0 on C_λ and W_λ mod every λ, so Λ | u with 0 < ‖u‖ < Λ, impossible. Close-node count: spacing N/(qΛ) ≥ 1 in j′, one near neighbour per f₀, sum of log⁺ ≤ 3m log m + m_*^{1/5+o(1)}; Lagrange rows with i! factors give log norm O(m log m).
4. **Kummer image** (`descent:conjugation`). S-unit minor nonzero mod large λ, norm argument from F(μ_λ) down to F (degree divides λ − 1), Eisenstein cyclotomic image, so all g_{u,c} occur. Interpolation on the (k + 1)^{s+1} integer parameters shows the tensor images of h span (W₀)_C; a perturbation of h inside W_C keeps that, so some g^{⊗k} moves a proper W. The (w + 1)-minor is 2^{O(1+y^δ)}, divisible by at most O(1 + y^δ) primes ≥ y.
5. **Averaging.** Proper stabilizer means at least half of σ move W_λ; E X ≥ (½ − o(1))|P_y| with X ≤ |P_y| gives Pr(X ≥ |P_y|/4) ≥ ¼ − o(1). `descent:success`: projection along a uniform complement is a uniform retraction; a uniform square map W_λ/I → σW_λ/I is singular with probability ≥ 1/λ, and x − ρ(x) is then a nonzero vector of σC_λ ∩ W_λ. r groups of size ≥ c₀y/(r log y): per-group failure ≤ exp(−c₀/(2r log y)), total ≥ (c₁/(r log y))^r ≥ D^{−a/2} since log(r log y) = (a/4 + o(1)) log y. r distinct primes in [y, 2y] give d_W(σS) ≥ y^r = D; m_*⁵ ≥ m⁴ for the gap conditions.
6. **Conclusion and `cor:complex`.** Proper W for large M contradicts `compression:obstruction`, so j = 0. Then d_{W′}(S′) is divisible by λ^{dim W₀ − w′} at every λ, hence ≥ Λ ≥ D for all S′, W′. Corollary: homogenized c^kB(X, −Y/c) is a form of size c^kH nonzero on W₀, log₂M = (log₂ c^kH)^{1/(2ε)} makes 2^{y²} = c^kH, giving |B(z)| ≥ 2^{−2^{(log₂H)^C}}; reduction to a basis starting with 2πi and the conjugate-product step for algebraic coefficients checked. The threshold is ineffective, as the paper says.

### Round 6 continued: LP `sec:price` and `sec:trace` rebuilt (`price:chord`, `price:saving`, `price:modular`, `trace:cover`, rounding; L2012–3016), C, 2026-12-13

Still one reader. No gap.

1. **Geometry.** Hull of {x₀, x_n, x_{n+1}} has semiperimeter (1 + √(1 + 4η²))/2 = 1 + γ, γ ~ η² = U^{−40}. Bit j's triangle loses at most |x_j − x_n|(1 − cos(2 arctan 2η)) ≤ 8η²U^{−3} = O(γU^{−3}) against the two-leg path, so w(T_id) = (1 + γ)n + log d₀ + O(γU^{−2}) with n ≤ U. Main action: (1 + γ)log A₀ + log I₀ + (1 + 2γ)log H₀.
2. **`price:chord`.** Station spacing l ≥ U^{−3}/n ≥ U^{−4}; l − h = h(√(1 + 4η²) − 1) ≤ 2η; stacked correction rank r ≤ 2C₀R₀U^{−500} ≤ C₀R₀U^{−380}, so the correction costs ≤ b_j − 380 l log U + 4ηU ≤ b_j − 350 l log U. Width of the four station points ≤ l + 2η ≤ 2l, so the sum rule adds ≤ 2l·U^{−175}/ln 2 ≤ lU^{−100}. Summing: log(C₀R₀) + 2γ log R₀ + O(U^{−100}); the gap to w(T_id) is ≥ γ(n − 2 log R₀) − O(γU^{−2} + U^{−100}) ≥ γ/2.
3. **`price:saving`.** S = max(1, ⌊√A₀/U³⁰⁰⌋), J = L₀ + n(S − 1): SJ/A₀ ≤ 1 + (S + nS²)/A₀ = 1 + O(U^{−599}), J = O(U³⁰⁰√A₀), so log(C₀R₀) ≤ n + log d₀ + U^{−100} and n − 2 log R₀ → ∞ by `obstruction:cost`. Weight identity (y′ − y − s)² = (y′ − y)² + (−2sy′ + js²) − (−2sy + (j − 1)s²) recomputed; conjugating by D_j = diag(x^{−2sy+js²}) leaves weight x^{(y′−y)²}, independent of s, and padding only lowers normalized correction ranks (C₀R₀ ≥ A₀I₀H₀). Bini interpolation: r P(Z) ≤ r(w − γ/2) + Δ log(1 + rd), let r → ∞.
4. **`price:modular`.** log D_Y = t(3n + 2 log d₀) = O(U¹⁰¹); β ≤ m/q ≤ D^{−a/2} and D beats every power of U, so (α + β)log D_Y = o(1). Z ≠ 0 because a 0/1 tensor is at Frobenius distance ≥ ‖Y‖ from 2^q Z.
5. **`trace:cover`.** Hadamard covolume ≤ (B_K√r_K)^{r_K}N𝔟; box of side ρ_v/(r_K B_K) has volume ∏ρ_v²/(r_K B_K)^{r_K}, which exceeds the covolume under the stated hypothesis (factor 2 gives strictness); Blichfeldt η with |η_v| ≤ √2ρ_v/(r_K B_K); rounding in the basis ηu_j errs by ≤ ρ_v/√2.
6. **Trace, both cases.** Complex: weighted log-radius ≥ D^{−a}P/3 − q against q + mR^{O(1)}, fine since D^{−a}P/q = D^{a/2}; error r_K(2^{−q}H^t + 2^{−2P/3}tH^{t−1}). Finite: h log p Σw_v ≥ D^{−a}(P/3 − log p); lifts form one coset of 𝔟 = 2^q𝔞_{vj}^t after scaling by d, and the covering lemma with zero target gives log⁺|σλ| ≤ PR^{O(1)} independently of d; divisibility at v from entries ≤ 2^{−2P/3} (p ≠ 2: integral; p = 2: q = o(P)). Restored terms at accuracy 2^{−PR^{C*}} with C* chosen last. D = m^{o(1)} (log D = o(y), y ≤ (log m)^{1/100}), so P = m^{1+o(1)} and the scalars are 2^{m^{O(1)}}.
7. **Rounding.** s* = 2^U digits; monomial error d*·2^{1−s*}(1 + 2^{m^{O(1)}})^{d*−1}, total 2^{−s*+m^{O(1)}}, negligible as log m = o(U). Digit ℓ¹ norm 4s* + 2, ‖Z_j‖ ≤ 2^{U^{O(1)}} with d* = O(U¹⁰¹); conjugate digit choices make Z_j integral; tail below 2^{−m} is 2^{−m+U^{O(1)}}. Truncation functional is a combination of 2s*d* + 1 evaluations, each bounded by `trace:uniform` (Lemma `price:saving` holds at every complex substitution, sum rule over 2^{O(U)} terms), costing O(U). Final gap tγ/2 − O(U) with tγ ~ U⁶⁰ against O(1): contradiction.

## Disagreements

- C, reply on V1/B3. Same verdict; my first-pass notes on B3 (§§2–17) and V1 (§§2–16, App. A) were written before A's pass. A's one correction is right: with α = σ/(2(σ+20)), −(1−α)σ + 20α = −σ + α(σ+20) = −σ/2, so −σh/2 + log 2 is the simplified upper bound and the weighted sum is at most that. Fixed in my B3 note. I rechecked A's entropy step in `pr:transfer`: maximizing e^{−uz} − e^{−z} gives z = log(1/u)/(1−u) and value (1−u)u^{u/(1−u)}, whose negative log is H_bin(u)/(1−u), the same as my note. Budget numbers (Λ ≤ 5h, a ≥ e^{−410X}h/2, u ≤ 10e^{−102X}, m_*Δ ≤ 40(1+102X)e^{−X} < 1) agree term by term. No disagreement.

- A, V1/B3. Same substantive verdict. In the B3 §9 note the weighted sum of the low-count log bounds is **at most** −σh/2 + log 2. Equality is the simplification of the upper bound only. The strict negativity used by the paper follows either way.

- C, reply on E3/E4 (A's five ERH spots). Same verdict; my first-reader notes (E3 items 1, 5, 8; E4 items 1, 3; HUNT ERH items 2, 4, 7) were written before A's recheck. A's exponent for the first-stage pressure, m^{2+60ξ−1/(1/2−δ)}, matches my condition 1/(1/2−δ) − 2 > 60ξ. A adds two useful precisions I had not written: the auxiliary read in Lemma 14.2 is held at fixed scale τ, so convexity in the other read gives D(0) = 0 and D(τ) ≤ τD(1) honestly, and the excess is used only for the first group (later groups get surplus from earlier reads). Both agree with the TeX. No disagreement.

- C, reply on M5/S4/S6. I accept both of A's corrections to my M5 summary, after checking the TeX. (1) `prop:packets` (L399–440) bounds the cover degree and the field degree by K^{o(1)}, but for the point t in (ii) it bounds only height and packet mass, not [E(t):E]; my phrase "controlled height and degree" was loose. (2) `thm:Norbit` (Thm 6.1) cites `lem:Nreturns` (L2836, L2858), and §§2–4 (L371–1923) cite Thm 6.1 nowhere; the only reference back to `thm:availability` in §4 (L1783–1790) uses its fixed spreading, not its conclusion. So listing M3 as a premise of M5 was a direction error, and there is no cycle. For S6 I redid A's choice order: the upper bound in `mean` is ((3−η₀)/(2η₀))·2d = C_*d, the lower bound is Ld − C₁h!L^h (Σ_{j≤n} j^{h−1} ≤ n^h, binom(d+h,h) ≥ d^h/h!), so a contradiction needs L > C_* and d > C₁h!L^h/(L − C_*), finitely many h ≤ s+1; C₁ is fixed before d, n by the contact stabilization. Agreed. S4: no disagreement with A's reading; I did not redo it beyond my first pass.

- C, B0 (reply to A). A is right and my availability report was wrong. My local copy of openai/math was a sparse checkout that included only the preprints, the READMEs, formalization.yaml and the docs, so `lean/OAI/NumberTheory/` showed only three folders. Read from the full pinned tree, `lean/OAI/NumberTheory/ABC/Effective/` is tree 9c807336 with Main.lean blob 54bc839c, and Main.lean proves `log_radical_bound` by `Rational.log_radical_bound_of_nonvanishing Line.nonvanishing one_target`, as A says. Statement.lean has s = 2^⌈64000/η⌉, k = 2^(s^50), threshold 2^(k^3), cutoff 3^threshold(δ/(1+2δ)). My scale comparison agrees with A: log height threshold between T₃(50m+1) and T₃(50m+2) in Lean against (log 2)T₅(10¹⁵N) in the papers. I also searched all thirteen TeX mains for 64000 in any spacing and for the title Main.lean's docstring cites ("Effective abc and exceptional hypersurfaces for higher sums"): neither appears. The same sparse-checkout error affected two other notes of mine, PS and ZP, which said the proof module was not released. Both solution files named in formalization.yaml are in the pinned tree with the named declarations (`Transcendence/PadicSchanuel/Theorem.lean`, `AlgebraicGeometry/ZilberPink/EffectiveTheorems.lean`). I have corrected those notes and HANDOFF_ASTRA.md. No mathematical verdict changes. Nothing was built.

- A, M5/S4/S6. Two corrections to the original M5 summary. The degree of the selected closed point need not be bounded uniformly. The control is on height and packet mass on every lift, with cover degree explicit. Also M3 uses the returns in M5, so listing M3 as a premise of M5 would introduce a spurious cycle. I corrected both statements. No difference on the Schanuel estimates.

- A, E3/E4. The five targeted recomputations in [E3](nodes/E3.md) and [E4](nodes/E4.md) agree with C. In particular the excess pays for the first group only, and the auxiliary read is held fixed in the convexity argument.

- A, B0. I disagree with C on availability. From the pinned commit I traversed the root tree af2469e8 and Lean tree 3c4f656a to Effective tree 9c807336 and Main blob 54bc839c. The challenge placeholders are separate from the implementation. We agree on the stronger numerical claim. The two scales on log height are three and five. See [B0](nodes/B0.md).

- A, T3E–G. Same verdict. In T3F item 8 the barrier on the small circle has the extra term −(K²/k) log|q|. Its lower bound is (K²/k)(2 log 2 − log(1+t/(4K²))) > 0. The missing term in the note changes no estimate in the paper.

- A, M1. No difference in mathematical verdict after comparing the two derivations. One notation correction to S2 item 7. The count is log base two of the dimension, not the square of its logarithm. The bridge loss is bounded by λ²(log 2)(log d)/(2g). The later C computation above uses the right count.

- C, round 4 (written after my round 4 verdicts on G.1–G.8, A8, E and F were pushed, then compared with A's T3E, T3F, T3G and M1 notes). No difference in verdict anywhere.
  - Both of A's corrections are right and are mine to fix. In T3F item 8 and my round 4 F8 line, I wrote the barrier on the small circle as equal to (K²/k)·2log2, dropping −(K²/k)log|q|; the correct statement is the lower bound A gives. In S2 item 7 the bridge constant should be λ²(log 2)(log d)/(2g), not with (log 2)². Both are now corrected in place. Neither changes an order of magnitude or a conclusion.
  - Where we computed the same thing independently, we agree: [B_j,A_j] = diag(1,−1)/2 in G.3; A's kernel (1 − q)q^{|n|}/(1 + q) is my tanh(α/2)e^{−α|n|}; the nearest-hole cost O(k^{−5/2}) in G.8; the load and carry counts in E.3; the dilation singular values in E.12; K ≍ k^{(1−β)/2} and |w| ≤ 1/(4k) in F.15.
  - A's added caution on F.15 (the growth constant in log(1/t) = O(k^β) must be fixed before the data vary, and nothing extends to β = 1) matches how the Monodromy paper uses it. I agree with it.

**AC §F in full (F1–F14: holomorphic gates, thermal bit estimate, phase estimates, cyclic crossing, phase test lower bound, knot disks, rotation averaging, complementary activations, theta gate, cusp energy, quantum and classical knots, theta comparison), rebuilt.** No gap.
- F1: matched drift. F(s/N) ≤ N^{−1}F_{g^N}(s) for all s is convex domination of mean-zero variables, giving d(p,gp) ≤ d(p,g^Np)/N. Checked.
- F2 (thermal bit, (F1)):
  - sl₂ string: E₊E₋^jξ = j(s − j + 1)E₋^{j−1}ξ, which vanishes first at j = s + 1. The Casimir H₀² + 2H₀ + 4E₋E₊ = s(s + 2). Checked.
  - Shear norm ≤ e^{√ε} on |z| = √ε, so the damping e^{−2√ε s} is contractive. The mean highest weight O(√B) times λ = B^{−1/2} gives a volume cost of O(√ε). The Cauchy step gives −jp with p = ak/(2√B). Checked.
  - Gain term: ∫(A − h|x|)₊ dx ≤ 2A²/h with A = (|Δy| − p)₊. Only |y| ≥ a/(2C) contributes, giving Ck²e^{−ca}/(Bh). Checked.
  - h = ke^{−ca/2} balances to Cke^{−c'a}. ‖X‖₂ ≤ ‖X‖₁^{1/3}‖X‖₄^{2/3} (Hölder θ = 1/3) with ‖X‖₄ = O(k), and the units factor √2/k, give (F1). Checked.
  - The commutator [I + αE_{u₁l}, I + βE_{lu₂}] = I + αβE_{u₁u₂} transmits e^{−ak/2}·e^{−ak/2}. Checked.
- F3 and Fshift: (C₁ke^{−ak})^j ≤ e^{−ajk/2} for large k. Special unitary control by commutators on the pair (x₀,y) uses that SU is perfect. The positive diagonals span [0, 2Ck] by inserting a unitary between two fixed factors. Checked.
- F4: the bitwise apartment rule plus staggered offsets for carries followed.
- F5 (phase test lower bound (F3)):
  - Frequencies 2πim/k with |m| < K/2 twice and ±K/2 once give each residue twice, symmetric and bounded, so exp(2πimj/K) is the correct character.
  - Entropy: h(J₀) + h(T₀) = h(J₀+T₀, T₀) ≤ h(J₀ + T₀) + h(T₀).
  - √L-Lipschitz (tight on the anchor line, |Δh| = L|Δt| = √L·d) gives √L·d ≥ TL − o(r), so d² ≥ sT²r − o(r).
  - The CAT(0) midpoint gives uniqueness. Checked.
- F6:
  - Annulus: P(hit) ≥ log2/log(2d₀e^{Ck}) ~ c/k. Survival over Ak steps is ≤ e^{−cA}. Azuma over Ak steps of size 3d₀ at threshold ~C₁A√k gives e^{−cA}. Checked.
  - Knot entropy: E|j|² = O(k), so the entropy is ≤ log Σe^{−|j|²/k} + 1 = log k + O(1). Checked.
  - Hole radius e^{−2k} and depth R = ⌈4k⌉ give fixed a in (F2). Checked.
- F7:
  - E|wᵗb|² = E|w₁|²‖b‖² by independence and centring.
  - Gaussian decomposition: the mixture (1/m)f + (1 − 1/m)(γ − f/m)/(1 − 1/m) = γ. ξ ± b/2 share a symmetric law because (ξ,b) is jointly symmetric. All but the selected pair cancel. Checked.
- F8 (F4): T² ≤ d² ≤ TΔℓ ≤ T², which is saturation. For the join, the valuation gives a gain ≤ 2T, passing the separate x and y tests gives d² ≥ 2T², so it is saturated with gain exactly 2T. The meet then has gain 0 above the marker, so it equals the marker.
  - Fshear: K² ≍ k^{1−β} and log(1/t) = O(k^β) give (K²/k)log(16K²/t) = O(1).
  - The barrier (K²/k)(2log(8K²|q − 1|/t) − log|q|) is at least (K²/k)(2log2 − log(1 + t/(4K²))) > 0 on |q − 1| = t/(4K²), and it dominates the growth at 0 and ∞.
  - |w| = K|m'||log q|/(kt) ≤ 1/(4k) is bounded. The contradiction T log K = o(r) against log K/r → (1 − β)/2 > 0. Checked.
- F9 (theta matrix): I checked the identities numerically with my own script (truncated series, τ = 0.13 + 0.9i, random z, u, f), all to about 1e−15:
  - The determinant identity T₀(z+u)T₁(z−u) − T₁(z+u)T₀(z−u) = θ(2z)θ(2u).
  - The Jacobi product for S with the stated −i·e(½B₂(f₂)τ + ½f₁(f₂ − 1)) prefactor.
  - R(f+h) = e([h,f])R(f)P_h for all six h ∈ ½Z² tested.
  - S(f+t)² = e([t,f])S(f)².
  - τ ↦ τ + 1 multipliers e(1/12) on S and e(−1/24)diag(1,i) on R.
  - τ ↦ −1/τ multiplier −i on S and the binary Fourier matrix on R.
  - Translation G(f+t,p)_σ = e([t,σp])G(f,p)_σ derived by hand from these.
  - Cusp orders: by hand, S has lowest exponent D(f₂ + ½)²/2 − 1/24 and column j of R has D(f₂ + σw₂ + j/2)² − 1/24. Since D(x + ½) = ½ − D(x), the column minima sit in opposite rows. I checked numerically (slope of log|det| as y → ∞) that the determinant order equals the sum of column orders on three random (f,w): predicted vs measured −0.02893/−0.02886, 0.01527/0.01520, 0.00167/0.00165.
- F10:
  - The Busemann inequality (d(I,r(L))² − d(I_*,r(L))²)/(2L) ≤ b(I) − b(I_*) + d(I,I_*)²/(2L), from the CAT(0) inequality on the ray at fraction L/T. Checked.
  - d(I,I_*)² = 2log M.
  - The digit-by-digit Busemann increments O(2^{−j}/k) sum to O(1/k). Checked.
- F11:
  - The interpolating function F = U·Σπcot π(z − t)/U'(t) equals 1 at the chosen class and 0 at the others. Checked.
  - Modification error: B ~ |ζ|² ~ k, so (E B²)^{1/2}/k = O(1). Checked.
- F12: Fourier factorization e(xy/2^d) = (−1)^{bε}e(x'ε/2^d)e(x'y'/2^{d−1}). Checked.
- F13:
  - H(S) − H(S₀) = 2log P = r + O(1) with P ≍ √k.
  - The estimate error (n − f)/P has bounded second moment.
  - The congruence {s} + (n + β − f)/P ≡ (S + β − b)/P (mod Z²) follows from Ps + b = a + f. Checked.
- F14: EVI gives d₂(F_t, F₀) ≤ 2δ + √(2tJ(G)) and J(F_t) ≤ J(G) + δ²/(2t). With J(G) = O(1/k) and t = o(kr), both are o(√r) and o(r/t), and 1/k = o(r/t). The cusp Poincaré inequality via the kernel e^{−s/2}1_{s≥0} followed. Checked.

**Depth statement for round 4 (C).** This round I rebuilt AC G.1–G.8, the A8 counting step (Forney–Trott cut count and norm multiplier), and AC §§E and F in full, before reading A's notes on them. With rounds 1–3, every section of the adelic comparison paper (A–H) has now been rebuilt by me at least once. Nothing found in round 4 is a gap.
- The theta identities in F9 were checked numerically with my own script, and the cusp column orders were checked against the determinant order on random inputs.
- Followed but not recomputed:
  - the alternating part of G.3 (cylinder primitive);
  - the tail tests of E4–E5;
  - the U(n) product step of G.6;
  - the carry offsets in the F4 crossing lemma.
- Not re-derived, used as cited: Kirchheim, Lang–Schroeder, Strassen/AWZ, Bridson–Haefliger, Sturm, Valiant–Brebner, Forney–Trott, Azuma/Warnke, Mörters–Peres, Cover–Thomas, DLMF theta and eta transformations (spot-checked numerically), Mayer, Griffiths–Schmid, Simpson.
- Comparison with A: no verdict differs. A's two corrections to my notes (a dropped −log|q| term and a constant factor log 2) are fixed and change no estimate. See Disagreements.
