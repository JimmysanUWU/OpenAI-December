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
