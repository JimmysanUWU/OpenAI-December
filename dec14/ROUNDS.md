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
