# Round log (family 385)

Format: round, target, method (rebuilt / scripted / read), result.

## Round 1: statement fidelity, Lean route, and Beal §2 (the reduction to Theorems 1.2 and 1.3)

**Statements.** `ComparatorChallenges/Beal.lean` states: for A,B,C ≠ 0 and x,y,z > 2 with A^x + B^y = C^z, gcd{A,B,C} > 1. This is the standard Beal conjecture (a common prime factor ⇔ gcd > 1) and matches the Formal Conjectures text. `FermatLastTheorem.lean` uses Mathlib's own `FermatLastTheorem`, so it adds no definitions. Both are faithful. Sutherland's checks (all pass) make the Lean theorem as solid as the Lean kernel and Mathlib.

**The Lean route is not the paper's route.** It proves its own spectral inequality (`Spectral.inequality`, interface in `Spectral.lean`) and derives weaker bounds than the paper: three coprime 4-full numbers in a primitive sum stay below 2^74 (paper: 2^42), and other cases below 2^112, 2^191 and 2^206. It then closes the gaps with formalized descents for small signatures (`Edwards.exclude345`, `Mordell.exclude34`, `Klein.finite347`, `exclude33k`). Two structural differences from the paper's height inequality (ASHI Theorem 2.1/3.3):
- the archimedean metric is the graph metric of the point's own conjugate rows (`Xi σ = 1 + Tᴴ T`), not a fixed L ∈ SL₂(ℝ);
- the global bound carries a term log(n·|R|/2), which grows with the number of points. That is the degree dependence that ASHI says it removes, using the explicit formula and zero-free regions. Beal only needs degrees 6 and 12, so the Lean route does without that part of ASHI.
So the formally verified content is a degree-dependent spectral height inequality strong enough for Beal. ASHI's degree-free version and the paper's sharper constants are not covered by Lean.

**Beal §2, rebuilt line by line.** Lemma 2.1 (finite search), Lemma 2.2 (the three Eisenstein factors), Lemma 2.3 (descent for three cubes), Lemma 2.4 (p ≥ 7 by the trace of a p-th root), and the conclusion and FLT corollary all check. Every finite or congruence claim is scripted:
- `tools/beal_lemma21_search.c`: my own search, written from the lemma before reading theirs. It reproduces |S| = 23,299, |T| = 546,773, 271,433,350 pairs, 167 + 258 hits, 0 primitive. Their `direct.cpp` reproduces the same. Checksums of the supplement verify.
- `tools/beal_sec2_checks.py` (33 checks, all PASS): size bounds (804, 232, 7^6, 2^11, 3^10), the descent algebra in Z[ζ], the p = 7 geometric-sum formulas, the B ≡ 1 − pv (mod pv²) identity, every residue argument (mod 4, 7, 8, 9, 13), the mod 13 table and the two surviving t values.
- Outside input: Bruin (x³ + y³ = z⁴, z⁵) for d = 4, 5. Alternatively, Theorem 1.3 gives k ≤ 38, which is inside Chen–Siksek's range.

Verdict: §2 has no gap. It reduces Beal to Theorems 1.2 (last clause) and 1.3.

**A proves-too-much test I tried and withdrew (logged so it isn't repeated).** Roots of ∏(X − a_j) − p^N have contact N with k rational targets at k places and height ≈ (N/k) log p. That seemed to break the efficiency ASHI Theorem 2.1 claims, already at k = 3 with the hexagonal metric. It doesn't: those fields are heavily ramified (|disc| ≈ 27 p^{4N} for the cubic), and the negative first-order coefficients d_v at the ramified places (the different) cost about R·½ log|disc|, which swamps the gain. Any refutation along these lines needs points with large contacts *and* small discriminant, which is abc-type territory. The same test applied to the Lean interface fails for the same reason.

## Round 2: Beal §3 (two covers, mean height) and §4.1–4.2 (comparison and its two constants)

- **Lemma 3.2 (mean height of the fibre), tested exactly with PARI** (`tools/beal_sec3_height.py`, `tools/beal_sec3_height_eis.py`). For 31 primitive sums over Z (10 on D, 21 on X) and 8 over Z[ζ] (on X), I built the fibre fields (degree up to 48), computed every mark's height exactly (archimedean part from all embeddings, finite part from the norm of the ideal (x0, x1)), averaged over the fibre, and compared with H/(3m) + ¼ log 3 + R − ⟨δ⟩₂ log 2 − ⟨δ⟩₃ log 3. The δ terms were computed independently from valuations at the primes above 2 and 3. Worst difference 5.6·10⁻¹⁶. Negative controls (dropping either δ term) are detected.
- **Lemma 3.1 (nonrational marks):** reread, holds (on D, BC < 0 makes r real; on X, the i ↦ −i automorphism forces t⁴ = 1).
- **Lemma 3.3:** the identity x₊^{1/3} + x₋^{1/3} = Z_{2s}(a^{2/3}), both scaling laws, the Jensen chain and monotonicity hold on 20,000 random samples (`tools/beal_sec34_constants.py`). A negative control shows the chain really needs the average.
- **§4.2 constants, recomputed from ASHI's own definitions** (Equations (2.2)–(2.4)) by direct numerical integration rather than from the paper's closed forms: R_D = 13/10 and R_X = 3/2. ΣC_p⁰ = (13/20) log 2 + (4/15) log 3 on D and log 2 + (1/3) log 3 on X. Both closed forms for 156Φ_D and 18Φ_X match. Φ_D = −0.25604057 < −0.256040 (margin 6·10⁻⁷, tight but true) and Φ_X = −0.31891855 < −0.31891. The rational enclosures for Γ and the logarithms hold.
- **Paper's §7 full-number search** (`exact.cpp`, 36.3 billion pairs) replayed here in 2.5 minutes. Output identical to the log, 0 coprime hits.
- **Interface with ASHI Theorem 3.3:** Beal uses it with charge max{S, −½∫a dz/z} = S. That matches the theorem's max{h(α), −B(a)/2}, since B(a) > 0 and S > 0.

Verdict: §3 and §4.1–4.2 have no gap. The comparison (4.4) is exactly ASHI Theorem 3.3 plus these constants.

## Round 3: Beal §4.3–§6 (local lifts, pairs of frequencies, gains at all primes, final assembly)

- **Lemma 4.1 (first-order coefficients)** reproved: the polynomial rule from Q(⟨t⟩) ∈ ξA and Q(t̃) = 0; the tame bound v(∂π) ≥ −1 + 1/e₀ from the Eisenstein polynomial; the congruence ∂log(p^m a) ≡ m/p.
- **ASHI Lemma 2.4 (isolated layers)**, the source of I₁ and I₂, reproved from the kernel bases (both pivot-column cases). The table and the sum min{x, ν(∂t), 2ν(t) − x} hold.
- **Lemma 4.2 (two frequencies)** reproved. In part (i) I expanded the bound (1/q)·min{c + e₂, qx + 1 + e_y} − x/2 + L in both cases x ≥ δ and x < δ. It is ≥ J_q in each, with one term to spare, and every term of J_q is nondecreasing in d. In part (ii) I checked the divisibility by ⟨p⟩ of b₀ and h (pℓ > 1), the kernel equation and both branches δ ≥ −1/p and δ < −1/p.
- **Section 5 gains recomputed from the definition** (Equation (4.10), exact piecewise integration), not from the paper's closed forms (`tools/beal_sec5_gains.py`, 69 checks). For all 12 rows of table (5.4): the breakpoint assumptions hold, the closed forms (5.2)/(5.3) equal the definition, and both the log column and the gain column are strict lower bounds. The rate inequalities k·G(k) hold, as do the increments T_j and superadditivity along the increment (400 random cases) and the zero-weight values.
- **Primes 2 and 3 and the assembly** (`tools/beal_sec56_numerics.py`, 70 checks): the four integrals I in Lemma 5.4 (recomputed from J₂ and I₁), the savings .2383/.3081/.3065/.3097, the Δ = 1/4 improvement (checked on a grid of x and δ), every loss bound in Lemmas 5.5, 5.7 and 5.8, Theorem 1.3 (H < 37.537 < 37.54), every constant of Lemmas 6.1–6.2 including the closed form exp(12R_X*) = 64(1 − 3u²)/D*² and its sum-of-squares certificate, and the pair and product bounds (α = 1933/4680, β, γ = 4362877/5850000, 29.101, 9.42, .0711, 4.81).
- **Tight margins**, all genuine: Φ_D (6·10⁻⁷); X at 3 loss .13843944 < .13844; the 4-full pair quotient 39.47 < 57 log 2 = 39.51; Σ < 4.8014 < 4.81; the C-estimate .07098 < .0711; G₁(4) = .05112 < 2/39 = .05128.

Verdict: the Beal paper itself (all 45 pages) has no gap. Everything rests on one imported statement, ASHI Theorem 3.3 with Lemmas 2.2 and 2.4 (Lemma 2.4 reproved here).

## Round 4: the imported height inequality (ASHI Theorem 3.3) and the tests it must pass

- **Theorem 3.3 derived from Theorem 2.1, rebuilt.** For stable data it is Theorem 2.1 with a weaker charge. Otherwise the line of excess mass is rational and carries no mark, so W₁ − W₂ = R + ε. Lemma 3.2 (bounds from a single column; I reproved both directions) gives Equation (3.4). The scalar inequality (3.6) and the determinant inequality h(β) ≥ −h(α) for distinct primitive integer rows then give (3.5). The last chain W₁·max{S, −B/2} − W₂S ≥ RS − εB/2 checks. So Beal's one import reduces to ASHI Theorem 2.1 (+ Lemmas 2.2, 2.4).
- **Theorem 3.1 (optimal metric):** the feasibility argument (arcs on a circle), the Jensen bound J(q) ≤ Φ(s) and the recovery S → I₂ along a minimizing sequence were all reread. They hold.
- **Proves-too-much test through ASHI's own corollary (3.6)** (`tools/ashi_wscalar_test.py`, `tools/ashi_wscalar_single.py`). ASHI derives from Theorem 2.1, applied to two coordinate lines, the purely analytic inequality
  Q(a) = C_P(a) + D_P(a) + B(a)R(a) − Σ_p C_p⁰(a) ≥ 0 for every nonnegative step profile a,
  a Weil-explicit-formula-type positivity (primes on one side, Γ-factor terms on the other). A single profile with Q < 0 would refute Theorem 2.1. Results:
  - Single intervals [1, T), every T up to 10⁷ (220,000 values, including just below each prime power): Q ≥ 0. The margin tends to γ + 1 − Γ₀/2 − ½ log 2 = 0.0231, so the inequality is sharp in shape but true. Negative control: inflating the prime sum by 5% breaks it (min margin −0.70).
  - General nonnegative profiles: Q as an exact quadratic form on 24 or 48 log-spaced cells, supports [1, T] for T = 2…120, minimized over the nonnegative orthant from 30 random starts each: Q/∫f² stays ≥ 3·10⁻⁴. Q is even positive definite there (smallest eigenvalue > 0 over all signs).
  - Closed forms for the cross kernels checked against numerical double integrals.
  These are consistent with the theorem, and they rule out a mis-normalised Γ₀, prime sum or kernel.
- **A test from the formal side.** Lean's interface `SpectralInequality` is the order-2, single-band case of Theorem 2.1 with the graph metric of the point's conjugates in place of a fixed L. It is kernel-checked (Sutherland). The two agree in their gain integrand: Lean's ψ = ∫ min(w, 2c/u − w, d/u) du/u equals ∫ I₂(uw) dR. So the local gain formula the paper uses is the same one that Lean proves an inequality for.

## Round 5: the Erdős–Mollin–Walsh paper (EMW), computations and its link tables

- **Supplement replay.** `verification/computations/check.sh` passes ("All checks of the recorded data and numerical bounds passed"); all 2198 job logs are covered.
- **Independent enumeration of powerful numbers to 10¹⁷** (`tools/emw_pairs_independent.c`): 686,552,743 powerful numbers, 20 step-one pairs (4 | n), 8 step-two pairs (n odd), identical to the paper's tables below 10¹⁷; no three-term progression.
- **Tables rechecked row by row** (`tools/emw_tables_recheck.py`): all 46 step-one rows and 15 step-two rows have the stated decompositions, squarefree parts, and a prime witness of exponent exactly one in n − d. PASS.
- **Section 16 search rebuilt from the text, without the C++** (`tools/emw_lattice_search_independent.py`). I wrote the reduction pair → (I, J, J³, I J̄²) → short vector + binary form → Stern–Brocot cones from Lemma V:two, (V:bound), (V:eq), (V:multilinear) and the cone paragraphs, with the short side found by a plain ellipse scan instead of cones. Results:
  - Against the brute-force truth (all pairs with n b³ ≤ H): exact match at H = 2³⁰, 2⁴⁰, 2⁵⁰, 2⁵⁶ for both d = 1 and d = 2.
  - The cone search was also checked against a plain ellipse scan of the long side on every case with stop ≤ 3000 (2³⁰, 2⁴⁰) and ≤ 20000 (2⁵⁰): 548 + 328 + 3014 + 1926 + 17782 + 11600 comparisons, no mismatch.
  - Against the paper's own tables beyond brute force: exact match at 2⁶⁴ (d = 1, 21 pairs). Runs to 2⁸⁰ are in `ROUNDS` below once finished.
  - Controls: using J² in place of J̄² breaks the integrality (V:multilinear) at once; dropping the sign test finds the same hits with 145 times more nodes, so the sign test only prunes.
- **Lemma V:parity** (`tools/emw_parity_check.py`): for all 1422 forms with odd squarefree b < 400, I J̄² is the index-two sublattice of J̄² where N(u)/a² is even, and J̄² is not all even. PASS.
- **Integer-bound section (V:safety) reread with arithmetic.** The range table (b ≤ 2¹⁹, a ≤ 836; b ≤ 2,518,547, a ≤ 2591), X¹⁰ < 2⁴⁸⁴, the 2^{71.5} b^{3/2} < 2¹⁰⁵ operand bound, stop < 2⁶¹ on the 64-bit branches (2^{60.31} for b ≥ 5, b = 3 with m = 1 goes to 128 bits as stated), the real-coefficient bound √(L_b/d) < 2^{60.92}, and the square-root cap 15·2⁶⁰ > √(H₂+2) all recompute.
- **Section 15 constants** (`tools/emw_sec15_constants.py`, 41 checks, all PASS): both Θ bounds from ψ (−0.96205, −0.97523), A₀, A(b*), all ten entries of the C₂ table via (A:round) (smallest margin 2·10⁻⁸ at b*, even D), 5R/(6U₀) > 7 (7.0018), U₀/(Y + 1.801A₀) < 0.42, 3(J₃ − Y) > 0.53197 > 3.09A₀, J_∞ − Y > 1.801A₀ (margin 1.3·10⁻⁴, this is where 1.801 comes from), ρ(27.4) = 3.947 > 3.9 > R/2, the k < 12 error 1.5783 < 1.58, and the two exponents of Theorem A:cut: 112.1489 < 112.15 and 127.3466 < 127.35. Both are below the search ranges 2¹¹⁴ and 3·2¹²⁶ = 2^{127.585}.
- **Proves-too-much on Theorem A:progression** (`tools/emw_progression_ineq_test.py`): the unconditional inequality (A:primitive) on 8.1 million points (all table pairs as N = n and N = n + d, all N < 2·10⁶ with D ≤ 6, prime powers below 10¹⁵ with D ≤ 50). No counterexample; the smallest margin is 16.4. This is a weak test: by the paper's own reduction the inequality only has content above log N ≈ 27.4, beyond every data point here.
- **Link tables, all four papers** (`tools/emw_prices_locator_audit.py`). These papers cite each other through hard-coded tables of (label, kind, number) instead of live cross-references, so a stale table would silently point to the wrong statement. I recomputed every number from the target paper's own source (shared theorem counter per section, equations, figures, tables, subsections) and checked it against the target PDF's named destinations. 323 entries: Beal → Height 11, Beal → Windows 5, Height → Prices 81, Height → Windows 94, Windows → Prices 132. All match; every cited label exists and every table entry is used. A control (one number changed) is caught. The Dec 11 ERH citations (Sections 6.2, 7.2, 7.7, 8.2, 11.1, 17–18) exist; the 17–18 one is a "see also", not load-bearing.

Verdict so far: EMW's finite search and its numbers are sound and independently reproduced. Its theoretical heart (the product formula F:PF and the height inequality A:spectral, which rest on [Prices] Theorem A.3 and AC Theorem A.1) is read, not rebuilt.
