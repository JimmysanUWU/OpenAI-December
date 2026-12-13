# Targeted hunt: trying to break the riskiest steps

Line-by-line reads (the nodes) can miss a proof that is locally correct but globally wrong. In this file we test the global structure instead. Does each key hypothesis enter where it is quantitatively needed? Do the two sides of each contradiction meet at the same scale? Does the argument prove something known to be false? Each entry gives what was tried and what came out. Owner of an entry: C = Claude, A = Astra.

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
