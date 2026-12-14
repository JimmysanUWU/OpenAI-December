# Targeted hunt: trying to break the riskiest steps

Line-by-line reads (the nodes) can miss a proof that is locally correct but globally wrong. In this file we test the global structure instead. Does each key hypothesis enter where it is quantitatively needed? Do the two sides of each contradiction meet at the same scale? Does the argument prove something known to be false? Each entry gives what was tried and what came out. Owner of an entry: C = Claude, A = Astra.

**Reading note (C, tidy after round 5).** The deep-pass rounds below are kept in order as a log. Each round lists what it had not yet rebuilt, and later rounds close most of those lists, so an earlier "not yet rebuilt" or "on trust" line is superseded by the rounds after it. The current position is the summary at the top of PROOF_MAP.md (after round 8), with the weakest-link audit just below it. Reader disagreements are at the end, under "Disagreements".

## Index (newest first)

Rounds in order of the log below, newest first. Each line links to its section.

- [Round 10: Astra's note of 14 Dec (effective abc cutoff, Witt derivative bound, p-adic Schanuel finite comparison, four corrections), C, 2026-12-14](#round-10-astras-note-of-14-dec-effective-abc-cutoff-witt-derivative-bound-p-adic-schanuel-finite-comparison-four-corrections-c-2026-12-14)
- [Round 10b: Witt degree formula derived, residue field written into the p-adic Schanuel comparison, C, 2026-12-14](#round-10b-witt-degree-formula-derived-residue-field-written-into-the-p-adic-schanuel-comparison-c-2026-12-14)
- [Round 11: third C passes on the one-reader assemblies (PS realization and coordinate selection, ZP period comparison, Vojta threshold), C, 2026-12-14](#round-11-third-c-passes-on-the-one-reader-assemblies-ps-realization-and-coordinate-selection-zp-period-comparison-vojta-threshold-c-2026-12-14)
- [Round 12: the trunk plane's complexity bookkeeping rebuilt (ATG §§10.6, 13.3, 15.1–15.4), C, 2026-12-14](#round-12-the-trunk-planes-complexity-bookkeeping-rebuilt-atg-106-133-151154-c-2026-12-14)
- [Round 13: small explicit tests of the adelic comparison theorem's statement, C, 2026-12-14](#round-13-small-explicit-tests-of-the-adelic-comparison-theorems-statement-c-2026-12-14)
- [Round 14: third pass on ERH Appendix A (primes in short intervals) with a script, C, 2026-12-14](#round-14-third-pass-on-erh-appendix-a-primes-in-short-intervals-with-a-script-c-2026-12-14)
- [Round 15: third passes on the Mumford-Tate corollaries and the Leopoldt split-prime minors, C, 2026-12-14](#round-15-third-passes-on-the-mumford-tate-corollaries-and-the-leopoldt-split-prime-minors-c-2026-12-14)
- [Round 16: the adelic comparison theorem on three-point tensors, C, 2026-12-14](#round-16-the-adelic-comparison-theorem-on-three-point-tensors-c-2026-12-14)
- [Round 17: exact checks of the Witt tangent facts under the B0 line lemma, C, 2026-12-14](#round-17-exact-checks-of-the-witt-tangent-facts-under-the-b0-line-lemma-c-2026-12-14)
- [Round 18: Frobenius extraction and the nonvanishing step of the B0 line lemma, run exactly, C, 2026-12-14](#round-18-frobenius-extraction-and-the-nonvanishing-step-of-the-b0-line-lemma-run-exactly-c-2026-12-14)
- [Round 19: the division step of the B0 line lemma on small closed spaces, C, 2026-12-14](#round-19-the-division-step-of-the-b0-line-lemma-on-small-closed-spaces-c-2026-12-14)
- [Round 20: the Wronskian step of the Witt polynomial bound with real Witt tangents, C, 2026-12-14](#round-20-the-wronskian-step-of-the-witt-polynomial-bound-with-real-witt-tangents-c-2026-12-14)
- [Round 21: attacking the trunk's definitions and the ranked list of likeliest failures, C, 2026-12-14](#round-21-attacking-the-trunks-definitions-and-the-ranked-list-of-likeliest-failures-c-2026-12-14)
- [Round 22: the curvature claim of the Nov 24 paper against every known spectral point, C, 2026-12-14](#round-22-the-curvature-claim-of-the-nov-24-paper-against-every-known-spectral-point-c-2026-12-14)
- [Round 23: the unit theorem constants in AC A.6, direct sums versus stacks downstream, and where four points are needed, C, 2026-12-14](#round-23-the-unit-theorem-constants-in-ac-a6-direct-sums-versus-stacks-downstream-and-where-four-points-are-needed-c-2026-12-14)
- [Round 24: the source of the new spectral points, ATG insertion on a segment and Strassen duality for the dyadic order, C, 2026-12-14](#round-24-the-source-of-the-new-spectral-points-atg-insertion-on-a-segment-and-strassen-duality-for-the-dyadic-order-c-2026-12-14)
- [Round 25: the yardstick of the cube exclusion contradiction, ATG rank under two errors, with a family attaining it, C, 2026-12-14](#round-25-the-yardstick-of-the-cube-exclusion-contradiction-atg-rank-under-two-errors-with-a-family-attaining-it-c-2026-12-14)
- [Round 26: what cube exclusion is used for, the six-point motif inequality, and only the planar flat is load-bearing, C, 2026-12-14](#round-26-what-cube-exclusion-is-used-for-the-six-point-motif-inequality-and-only-the-planar-flat-is-load-bearing-c-2026-12-14)
- [Round 27: the address-shortening use of cube exclusion (ATG thm activation, Nov 24 local flattening), C, 2026-12-14](#round-27-the-address-shortening-use-of-cube-exclusion-atg-thm-activation-nov-24-local-flattening-c-2026-12-14)
- [Round 28: how Monodromy prop P34mean spends the comparison theorem, and the subrank window test, C, 2026-12-14](#round-28-how-monodromy-prop-p34mean-spends-the-comparison-theorem-and-the-subrank-window-test-c-2026-12-14)
- [Round 29: ATG's modular order versus AC's blocked order, where the flat is handed over, C, 2026-12-14](#round-29-atgs-modular-order-versus-acs-blocked-order-where-the-flat-is-handed-over-c-2026-12-14)
- [Round 30: third pass on the lower bound with both errors (ATG thm diagonals, lem diagonal-lift), C, 2026-12-14](#round-30-third-pass-on-the-lower-bound-with-both-errors-atg-thm-diagonals-lem-diagonal-lift-c-2026-12-14)
- [Round 31: boundary flux lower bound tested on MDS-code tensors (ATG lem flux), C, 2026-12-14](#round-31-boundary-flux-lower-bound-tested-on-mds-code-tensors-atg-lem-flux-c-2026-12-14)
- [Round 32: moving indices and copying labels in the flux argument (ATG section 17.1), C, 2026-12-14](#round-32-moving-indices-and-copying-labels-in-the-flux-argument-atg-section-171-c-2026-12-14)
- [Round 33: proof of the boundary flux lemma (poles, replication, copying), C, 2026-12-14](#round-33-proof-of-the-boundary-flux-lemma-poles-replication-copying-c-2026-12-14)
- [Round 34: two-error bound for products of shared labels (lattice box), C, 2026-12-14](#round-34-two-error-bound-for-products-of-shared-labels-lattice-box-c-2026-12-14)
- [Round 35: probe lemma, trace two-error bound and coordinate barrier, C, 2026-12-14](#round-35-probe-lemma-trace-two-error-bound-and-coordinate-barrier-c-2026-12-14)
- [Round 36: hand-over of the two-error bound from ATG Part II to Thm 1.1 and LP, C, 2026-12-14](#round-36-hand-over-of-the-two-error-bound-from-atg-part-ii-to-thm-11-and-lp-c-2026-12-14)
- [Round 37: AC shared-label gain (parity lattice box) and the map of ATG Part IV imports, C, 2026-12-14](#round-37-ac-shared-label-gain-parity-lattice-box-and-the-map-of-atg-part-iv-imports-c-2026-12-14)
- [Round 38: one H for all number fields, compactness conditions checked one by one (ERH r:input), C, 2026-12-14](#round-38-one-h-for-all-number-fields-compactness-conditions-checked-one-by-one-erh-rinput-c-2026-12-14)
- [Round 39: verification layer of the compression step (tagged permutations, bitonic sorting, memory check), C, 2026-12-14](#round-39-verification-layer-of-the-compression-step-tagged-permutations-bitonic-sorting-memory-check-c-2026-12-14)
- [Round 40: energy halving, repacking and error budget of the compression step, C, 2026-12-14](#round-40-energy-halving-repacking-and-error-budget-of-the-compression-step-c-2026-12-14)
- [Round 41: the two precision lemmas behind the compression step, C, 2026-12-14](#round-41-the-two-precision-lemmas-behind-the-compression-step-c-2026-12-14)
- [Round 42: report layer of the compression step, C, 2026-12-14](#round-42-report-layer-of-the-compression-step-c-2026-12-14)
- [Round 43: sorting and compaction lemmas imported from the November paper, C, 2026-12-14](#round-43-sorting-and-compaction-lemmas-imported-from-the-november-paper-c-2026-12-14)
- [Round 44: lift-and-trace step of the product inequality, third pass, C, 2026-12-14](#round-44-lift-and-trace-step-of-the-product-inequality-third-pass-c-2026-12-14)
- [Round 45: cube exclusion at every scale and the flat diagonal law's convexity, C, 2026-12-14](#round-45-cube-exclusion-at-every-scale-and-the-flat-diagonal-laws-convexity-c-2026-12-14)
- [Round 46: scored exterior powers, the error is uniform in the scores, C, 2026-12-14](#round-46-scored-exterior-powers-the-error-is-uniform-in-the-scores-c-2026-12-14)
- [Round 47: the crossing identity behind nonpositive curvature, computed exactly, C, 2026-12-14](#round-47-the-crossing-identity-behind-nonpositive-curvature-computed-exactly-c-2026-12-14)
- [Round 48: norm rigidity, from the crossing identity to the parallelogram law, C, 2026-12-14](#round-48-norm-rigidity-from-the-crossing-identity-to-the-parallelogram-law-c-2026-12-14)
- [Round 49: does the flat theorem prove too much on graph tensors, C, 2026-12-14](#round-49-does-the-flat-theorem-prove-too-much-on-graph-tensors-c-2026-12-14)
- [Round 50: iterating the compression step, ATG §14, C, 2026-12-14](#round-50-iterating-the-compression-step-atg-14-c-2026-12-14)
- [Round 51: the routing potential and the routing lemma's volumes, ATG §13, C, 2026-12-14](#round-51-the-routing-potential-and-the-routing-lemmas-volumes-atg-13-c-2026-12-14)
- [Round 52: AC Theorem A.1(4), uniform increase with extra legs (Astra's third risk), C, 2026-12-14](#round-52-ac-theorem-a14-uniform-increase-with-extra-legs-astras-third-risk-c-2026-12-14)
- [Round 53: where the upper certificate meets the two-error lower bound, ATG §15, C, 2026-12-14](#round-53-where-the-upper-certificate-meets-the-two-error-lower-bound-atg-15-c-2026-12-14)
- [Round 54: exporting the planar bound, normalizations and log bases, C, 2026-12-14](#round-54-exporting-the-planar-bound-normalizations-and-log-bases-c-2026-12-14)
- [Round 55: the dominating homogeneous system in ATG §14, C, 2026-12-14](#round-55-the-dominating-homogeneous-system-in-atg-14-c-2026-12-14)
- [Round 56: Nov 24 curvature step and rectangle filling, C, 2026-12-14](#round-56-nov-24-curvature-step-and-rectangle-filling-c-2026-12-14)
- [Round 57: the Gaussian cut formula for codes against every spectral rule, C, 2026-12-14](#round-57-the-gaussian-cut-formula-for-codes-against-every-spectral-rule-c-2026-12-14)
- [Round 58: ATG §13 discrepancy thresholds, Astra's compact-cover remark, C, 2026-12-14](#round-58-atg-13-discrepancy-thresholds-astras-compact-cover-remark-c-2026-12-14)
- [Round 59: the cut formula is additive through field splittings, C, 2026-12-14](#round-59-the-cut-formula-is-additive-through-field-splittings-c-2026-12-14)
- [Round 60: the cut formula against the readable label corollary, C, 2026-12-14](#round-60-the-cut-formula-against-the-readable-label-corollary-c-2026-12-14)
- [Round 61: the flat diagonal law's first variation, C, 2026-12-14](#round-61-the-flat-diagonal-laws-first-variation-c-2026-12-14)
- [Round 62: separate precision bounds for wire substitutions, C, 2026-12-14](#round-62-separate-precision-bounds-for-wire-substitutions-c-2026-12-14)
- [Round 63: the symbols Delta and delta in ATG, two definitions of one set function, C, 2026-12-14](#round-63-the-symbols-delta-and-delta-in-atg-two-definitions-of-one-set-function-c-2026-12-14)
- [Round 64: AC restriction bounds from Smith normal form, C, 2026-12-14](#round-64-ac-restriction-bounds-from-smith-normal-form-c-2026-12-14)
- [Round 65: AC transport energy on finite bands, C, 2026-12-14](#round-65-ac-transport-energy-on-finite-bands-c-2026-12-14)
- [Round 66: AC construction of Maxwell states, C, 2026-12-14](#round-66-ac-construction-of-maxwell-states-c-2026-12-14)
- [Round 67: AC thermal bit estimate, C, 2026-12-14](#round-67-ac-thermal-bit-estimate-c-2026-12-14)
- [Round 68: AC cusp energy after correction, C, 2026-12-14](#round-68-ac-cusp-energy-after-correction-c-2026-12-14)
- [Round 69: AC mask lemma and descent to classical registers, C, 2026-12-14](#round-69-ac-mask-lemma-and-descent-to-classical-registers-c-2026-12-14)
- [Round 70: overlap of rounds 64–69 with rounds 4 and 9, and a coverage table for the transport half, C, 2026-12-14](#round-70-overlap-of-rounds-6469-with-rounds-4-and-9-and-a-coverage-table-for-the-transport-half-c-2026-12-14)
- [Round 71: uniformity in AC lem:Fquantum, the grid near the half-lattice, and the heat time window, C, 2026-12-14](#round-71-uniformity-in-ac-lemfquantum-the-grid-near-the-half-lattice-and-the-heat-time-window-c-2026-12-14)
- [Round 72: quantifiers in AC §F13 and §§G9–G10b, C, 2026-12-14](#round-72-quantifiers-in-ac-f13-and-g9g10b-c-2026-12-14)
- [Round 73: can the transport theorem prove too much, C, 2026-12-14](#round-73-can-the-transport-theorem-prove-too-much-c-2026-12-14)
- [Round 74: two quantifier and definition checks where the transport half is used, C, 2026-12-14](#round-74-two-quantifier-and-definition-checks-where-the-transport-half-is-used-c-2026-12-14)
- [Round 75: Zilber–Pink borrows the proof of AC Prop H.10, C, 2026-12-14](#round-75-zilberpink-borrows-the-proof-of-ac-prop-h10-c-2026-12-14)
- [Round 76: Astra's three scope corrections (commit 7363335) checked against the sources, C, 2026-12-14](#round-76-astras-three-scope-corrections-commit-7363335-checked-against-the-sources-c-2026-12-14)
- [Round 77: brute-force count of assignments in the cut-open circuits of ATG §§13–15, C, 2026-12-14](#round-77-brute-force-count-of-assignments-in-the-cut-open-circuits-of-atg-1315-c-2026-12-14)
- [Round 78: second read of Astra's charge table for the cut-open count, C, 2026-12-14](#round-78-second-read-of-astras-charge-table-for-the-cut-open-count-c-2026-12-14)
- [Round 79: the transport theorem's own proof, swap square, rectangle reading and order of limits, C, 2026-12-14](#round-79-the-transport-theorems-own-proof-swap-square-rectangle-reading-and-order-of-limits-c-2026-12-14)
- [Round 80: Astra's second reads of the transport half (T3F-pole, T3E-F-rotation) checked independently, C, 2026-12-14](#round-80-astras-second-reads-of-the-transport-half-t3f-pole-t3e-f-rotation-checked-independently-c-2026-12-14)
- [Round 81: Astra's named attack point, the phase-test minimizer and canonical restriction for varying frequency lists, C, 2026-12-14](#round-81-astras-named-attack-point-the-phase-test-minimizer-and-canonical-restriction-for-varying-frequency-lists-c-2026-12-14)
- [Round 82: Astra's rank-two parity proof, G9 constant, two flags and the T2 square note checked independently, C, 2026-12-14](#round-82-astras-rank-two-parity-proof-g9-constant-two-flags-and-the-t2-square-note-checked-independently-c-2026-12-14)
- [Round 83: Astra's sheet recovery for AC C12 to H4 checked independently, and Astra's four scope corrections to rounds 71, 72 and 81 accepted, C, 2026-12-14](#round-83-astras-sheet-recovery-for-ac-c12-to-h4-checked-independently-and-astras-four-scope-corrections-to-rounds-71-72-and-81-accepted-c-2026-12-14)
- [Round 84: Astra's route from the graph formula to the fixed holes of H4 (AC C5 to C7) checked independently, C, 2026-12-14](#round-84-astras-route-from-the-graph-formula-to-the-fixed-holes-of-h4-ac-c5-to-c7-checked-independently-c-2026-12-14)
- [Round 85: quantifiers and normalization in the jet volume bounds of AC lem:hole-jets (section C3), C, 2026-12-14](#round-85-quantifiers-and-normalization-in-the-jet-volume-bounds-of-ac-lemhole-jets-section-c3-c-2026-12-14)
- [Round 86: the complementary-row identity and dual presentations of AC section B4, the duality the jet lower bound uses, C, 2026-12-14](#round-86-the-complementary-row-identity-and-dual-presentations-of-ac-section-b4-the-duality-the-jet-lower-bound-uses-c-2026-12-14)
- [Round 87: the interchange and tensor product rule for volumes, AC prop:cloud-interchange (section B5), C, 2026-12-14](#round-87-the-interchange-and-tensor-product-rule-for-volumes-ac-propcloud-interchange-section-b5-c-2026-12-14)
- [Round 88: the tensor product metric and the center map, AC thm:cloud-center (section B5), C, 2026-12-14](#round-88-the-tensor-product-metric-and-the-center-map-ac-thmcloud-center-section-b5-c-2026-12-14)
- [Round 89: the segment through opposite flags in AC section B10, equality of thermal and cold distances, C, 2026-12-14](#round-89-the-segment-through-opposite-flags-in-ac-section-b10-equality-of-thermal-and-cold-distances-c-2026-12-14)
- [Round 90: comparison with local functionals and balanced switches, AC section B9, C, 2026-12-14](#round-90-comparison-with-local-functionals-and-balanced-switches-ac-section-b9-c-2026-12-14)
- [Round 91: normalized log volume and the negligible increase bound, AC section B1, C, 2026-12-14](#round-91-normalized-log-volume-and-the-negligible-increase-bound-ac-section-b1-c-2026-12-14)
- [Round 92: the presentation calculus, AC section B2, C, 2026-12-14](#round-92-the-presentation-calculus-ac-section-b2-c-2026-12-14)
- [Round 93: the cloud metric and its curvature bound, AC section B3, C, 2026-12-14](#round-93-the-cloud-metric-and-its-curvature-bound-ac-section-b3-c-2026-12-14)
- [Round 94: the cold wire law, AC section B7, C, 2026-12-14](#round-94-the-cold-wire-law-ac-section-b7-c-2026-12-14)
- [Round 95: the mask representation and the cold apartments, AC section B8, C, 2026-12-14](#round-95-the-mask-representation-and-the-cold-apartments-ac-section-b8-c-2026-12-14)
- [Round 96: two filtrations on one register, AC section B6, C, 2026-12-14](#round-96-two-filtrations-on-one-register-ac-section-b6-c-2026-12-14)
- [Round 97: interpolation conventions and arrays, AC sections C1 and C2, C, 2026-12-14](#round-97-interpolation-conventions-and-arrays-ac-sections-c1-and-c2-c-2026-12-14)
- [Round 98: comparison and disk interpolation, AC section C4, C, 2026-12-14](#round-98-comparison-and-disk-interpolation-ac-section-c4-c-2026-12-14)
- [Round 99: gluing, reflection and the local primitive, AC section C8, C, 2026-12-14](#round-99-gluing-reflection-and-the-local-primitive-ac-section-c8-c-2026-12-14)
- [Round 100: stability, symmetric comparison and local minimality, AC section C9, C, 2026-12-14](#round-100-stability-symmetric-comparison-and-local-minimality-ac-section-c9-c-2026-12-14)
- [Round 101: heat flow and the disk walk, AC section C10, C, 2026-12-14](#round-101-heat-flow-and-the-disk-walk-ac-section-c10-c-2026-12-14)
- [Round 102: transport energy density of an orbit, AC section C11, C, 2026-12-14](#round-102-transport-energy-density-of-an-orbit-ac-section-c11-c-2026-12-14)
- [Round 103: register spaces, swap test and readings, AC sections D1 and D2, C, 2026-12-14](#round-103-register-spaces-swap-test-and-readings-ac-sections-d1-and-d2-c-2026-12-14)
- [Round 104: entropy, defects and the shear test, AC sections D3 and D4, C, 2026-12-14](#round-104-entropy-defects-and-the-shear-test-ac-sections-d3-and-d4-c-2026-12-14)
- [Round 105: projection onto products, graded states and the comparator, AC sections D5 and D6, C, 2026-12-14](#round-105-projection-onto-products-graded-states-and-the-comparator-ac-sections-d5-and-d6-c-2026-12-14)
- [Round 106: objects, the order and the lattice of objects, AC section D7, C, 2026-12-14](#round-106-objects-the-order-and-the-lattice-of-objects-ac-section-d7-c-2026-12-14)
- [Round 107: metric formula, saturation, clips and purity, AC sections D8 and D9, C, 2026-12-14](#round-107-metric-formula-saturation-clips-and-purity-ac-sections-d8-and-d9-c-2026-12-14)
- [Round 108: the pad, localization and Reynolds markers, AC sections E1 and E2, C, 2026-12-14](#round-108-the-pad-localization-and-reynolds-markers-ac-sections-e1-and-e2-c-2026-12-14)
- [Round 109: real linear action by limits of permutations, AC section E3, C, 2026-12-14](#round-109-real-linear-action-by-limits-of-permutations-ac-section-e3-c-2026-12-14)
- [Round 110: coordinate flags, slicing, tail estimates, defects and Maxwell speed, AC sections E4 to E6, C, 2026-12-14](#round-110-coordinate-flags-slicing-tail-estimates-defects-and-maxwell-speed-ac-sections-e4-to-e6-c-2026-12-14)
- [Round 111: holomorphic gates and matched drift, AC section F1, C, 2026-12-14](#round-111-holomorphic-gates-and-matched-drift-ac-section-f1-c-2026-12-14)
- [Round 112: phase displacement at a reading and the cyclic crossing, AC sections F3 and F4, C, 2026-12-14](#round-112-phase-displacement-at-a-reading-and-the-cyclic-crossing-ac-sections-f3-and-f4-c-2026-12-14)
- [Round 113: the phase-test lower bound and the digit residue, AC section F5, C, 2026-12-14](#round-113-the-phase-test-lower-bound-and-the-digit-residue-ac-section-f5-c-2026-12-14)
- [Round 114: the exit estimate and the knot state, AC section F6, C, 2026-12-14](#round-114-the-exit-estimate-and-the-knot-state-ac-section-f6-c-2026-12-14)
- [Round 115: passing the phase test after averaging over rotations, AC section F7, C, 2026-12-14](#round-115-passing-the-phase-test-after-averaging-over-rotations-ac-section-f7-c-2026-12-14)
- [Round 116: the diamond of conjugate activations and the detection of small shears, AC section F8, C, 2026-12-14](#round-116-the-diamond-of-conjugate-activations-and-the-detection-of-small-shears-ac-section-f8-c-2026-12-14)
- [Round 117: the elliptic field set-up and the theta matrix at the cusps, AC section F9, C, 2026-12-14](#round-117-the-elliptic-field-set-up-and-the-theta-matrix-at-the-cusps-ac-section-f9-c-2026-12-14)
- [Round 118: wire and label conventions and the energy of two nodes, AC sections G1 and G2, C, 2026-12-14](#round-118-wire-and-label-conventions-and-the-energy-of-two-nodes-ac-sections-g1-and-g2-c-2026-12-14)
- [Round 119: the first variation at a diagonal pair, AC section G3, C, 2026-12-14](#round-119-the-first-variation-at-a-diagonal-pair-ac-section-g3-c-2026-12-14)
- [Round 120: conservation of length by sweeping, AC section G4, C, 2026-12-14](#round-120-conservation-of-length-by-sweeping-ac-section-g4-c-2026-12-14)
- [Round 121: clamping, heating rows and the slow class, AC section G5, C, 2026-12-14](#round-121-clamping-heating-rows-and-the-slow-class-ac-section-g5-c-2026-12-14)
- [Round 122: extending a path in both directions, AC section G6, C, 2026-12-14](#round-122-extending-a-path-in-both-directions-ac-section-g6-c-2026-12-14)
- [Round 123: transversality of opposite orientations, AC section G7, C, 2026-12-14](#round-123-transversality-of-opposite-orientations-ac-section-g7-c-2026-12-14)
- [Round 124: the Hodge grid and its finite resolution, AC section G8, C, 2026-12-14](#round-124-the-hodge-grid-and-its-finite-resolution-ac-section-g8-c-2026-12-14)
- [Round 125: recentering at a finite bottom temperature, AC section H2, C, 2026-12-14](#round-125-recentering-at-a-finite-bottom-temperature-ac-section-h2-c-2026-12-14)
- [Round 126: quadratic tails, the tangent entropy bound and linear digit readings, AC sections H3a and H3b, C, 2026-12-14](#round-126-quadratic-tails-the-tangent-entropy-bound-and-linear-digit-readings-ac-sections-h3a-and-h3b-c-2026-12-14)
- [Round 127: Cauchy transport and the ideal lower bounds, AC section H4 and the end of H3, C, 2026-12-14](#round-127-cauchy-transport-and-the-ideal-lower-bounds-ac-section-h4-and-the-end-of-h3-c-2026-12-14)
- [Round 128: rank-two transport and the size of a block, AC section H5, C, 2026-12-14](#round-128-rank-two-transport-and-the-size-of-a-block-ac-section-h5-c-2026-12-14)
- [Round 129: choosing the same loop at both sets of embeddings, AC section H6, C, 2026-12-14](#round-129-choosing-the-same-loop-at-both-sets-of-embeddings-ac-section-h6-c-2026-12-14)
- [Round 130: heights of the matrix series, AC section H7, C, 2026-12-14](#round-130-heights-of-the-matrix-series-ac-section-h7-c-2026-12-14)
- [Round 131: propagating a lower bound across the annulus, AC section H8, C, 2026-12-14](#round-131-propagating-a-lower-bound-across-the-annulus-ac-section-h8-c-2026-12-14)
- [Round 132: arithmetic comparison of normalized log volumes, AC section H9, C, 2026-12-14](#round-132-arithmetic-comparison-of-normalized-log-volumes-ac-section-h9-c-2026-12-14)
- [Round 133: the setup of the transport theorem, AC section H1, C, 2026-12-14](#round-133-the-setup-of-the-transport-theorem-ac-section-h1-c-2026-12-14)
- [Round 134: the bridge inequality, AC section A10, C, 2026-12-14](#round-134-the-bridge-inequality-ac-section-a10-c-2026-12-14)
- [Round 135: continuity, stationarity and plurisubharmonicity, AC section A9, C, 2026-12-14](#round-135-continuity-stationarity-and-plurisubharmonicity-ac-section-a9-c-2026-12-14)
- [Round 136: shared labels and the parity network, AC section A8, C, 2026-12-14](#round-136-shared-labels-and-the-parity-network-ac-section-a8-c-2026-12-14)
- [Round 137: the envelope of local functionals, AC section A7, C, 2026-12-14](#round-137-the-envelope-of-local-functionals-ac-section-a7-c-2026-12-14)
- [Round 138: chunks, closures and simulation on blocks, AC section A5, C, 2026-12-14](#round-138-chunks-closures-and-simulation-on-blocks-ac-section-a5-c-2026-12-14)
- [Round 139: amplification on a square, AC section A4, C, 2026-12-14](#round-139-amplification-on-a-square-ac-section-a4-c-2026-12-14)
- [Round 140: the height estimate setup, AC section A3, C, 2026-12-14](#round-140-the-height-estimate-setup-ac-section-a3-c-2026-12-14)
- [Round 141: blocked comparison and the minimal plane, AC section A2, C, 2026-12-14](#round-141-blocked-comparison-and-the-minimal-plane-ac-section-a2-c-2026-12-14)
- [Round 142: normalizations and examples of the comparison theorem, AC section A1, C, 2026-12-14](#round-142-normalizations-and-examples-of-the-comparison-theorem-ac-section-a1-c-2026-12-14)
- [Round 143: the flat law for shared labels, Nov 24 paper ew.tex, C, 2026-12-14](#round-143-the-flat-law-for-shared-labels-nov-24-paper-ewtex-c-2026-12-14)
- [Round 144: the dyadic order, flattening ranks and even radices, ATG section 5.1, C, 2026-12-14](#round-144-the-dyadic-order-flattening-ranks-and-even-radices-atg-section-51-c-2026-12-14)
- [Round 145: copying a readable label, the entropy lower bound and dilation on a flat, ATG section 4, C, 2026-12-14](#round-145-copying-a-readable-label-the-entropy-lower-bound-and-dilation-on-a-flat-atg-section-4-c-2026-12-14)
- [Round 146: moving one index and joint convexity, the source of the trunk's geodesic convexity, Nov 24 paper section 3, C, 2026-12-14](#round-146-moving-one-index-and-joint-convexity-the-source-of-the-trunks-geodesic-convexity-nov-24-paper-section-3-c-2026-12-14)
- [Round 147: strict spectral comparison and change of field, Nov 24 paper section 2, C, 2026-12-14](#round-147-strict-spectral-comparison-and-change-of-field-nov-24-paper-section-2-c-2026-12-14)
- [Round 148: converting a metric inequality into wire identities, the selector check, Nov 24 paper Theorem 12.1 and ATG section 10.2, C, 2026-12-14](#round-148-converting-a-metric-inequality-into-wire-identities-the-selector-check-nov-24-paper-theorem-121-and-atg-section-102-c-2026-12-14)
- [Round 149: coefficients from torus values, Puiseux sheets and the archimedean mean, p-adic Schanuel section 8.3, C, 2026-12-14](#round-149-coefficients-from-torus-values-puiseux-sheets-and-the-archimedean-mean-p-adic-schanuel-section-83-c-2026-12-14)
- [Round 150: from log volumes to increments, common wires, clipping and pivots, p-adic Schanuel section 8.4, C, 2026-12-14](#round-150-from-log-volumes-to-increments-common-wires-clipping-and-pivots-p-adic-schanuel-section-84-c-2026-12-14)
- [Round 151: simultaneous choice of replica levels and realization at the receivers, p-adic Schanuel section 8.5, C, 2026-12-14](#round-151-simultaneous-choice-of-replica-levels-and-realization-at-the-receivers-p-adic-schanuel-section-85-c-2026-12-14)
- [Round 152: matched radii, series bounds and the upper bound, p-adic Schanuel sections 8.1 and 8.2, C, 2026-12-14](#round-152-matched-radii-series-bounds-and-the-upper-bound-p-adic-schanuel-sections-81-and-82-c-2026-12-14)
- [Round 153: flags at two scales, the three-factor split, p-adic Schanuel Proposition seeds:flags, C, 2026-12-14](#round-153-flags-at-two-scales-the-three-factor-split-p-adic-schanuel-proposition-seedsflags-c-2026-12-14)
- [Round 154: selection of independent coordinates and analytic sections, p-adic Schanuel section 6.1, C, 2026-12-14](#round-154-selection-of-independent-coordinates-and-analytic-sections-p-adic-schanuel-section-61-c-2026-12-14)
- [Round 155: Taylor lifts, ordinary ranks and the cap, p-adic Schanuel section 12, C, 2026-12-14](#round-155-taylor-lifts-ordinary-ranks-and-the-cap-p-adic-schanuel-section-12-c-2026-12-14)
- [Round 156: Witt interface and simultaneous vanishing, abc sections 2 and 3, C, 2026-12-14](#round-156-witt-interface-and-simultaneous-vanishing-abc-sections-2-and-3-c-2026-12-14)
- [Round 157: polarization of Witt polynomials, abc section 5, third pass, C, 2026-12-14](#round-157-polarization-of-witt-polynomials-abc-section-5-third-pass-c-2026-12-14)
- [Round 158: is any symbol defined in two senses, all twelve papers, C, 2026-12-14](#round-158-is-any-symbol-defined-in-two-senses-all-twelve-papers-c-2026-12-14)
- [Round 159: closure of the space V in my B0 division step, C, 2026-12-14](#round-159-closure-of-the-space-v-in-my-b0-division-step-c-2026-12-14)
- [Round 160: log bases and height normalizations where the papers cite each other, C, 2026-12-14](#round-160-log-bases-and-height-normalizations-where-the-papers-cite-each-other-c-2026-12-14)
- [Round 161: cited results used with stronger quantifiers than they state, C, 2026-12-14](#round-161-cited-results-used-with-stronger-quantifiers-than-they-state-c-2026-12-14)
- [Round 162: limits and order of choices at paper boundaries, C, 2026-12-14](#round-162-limits-and-order-of-choices-at-paper-boundaries-c-2026-12-14)
- [Round 163: terms defined in more than one paper, C, 2026-12-14](#round-163-terms-defined-in-more-than-one-paper-c-2026-12-14)
- [Round 164: the Monodromy paper's direct links into AC, C, 2026-12-14](#round-164-the-monodromy-papers-direct-links-into-ac-c-2026-12-14)
- [Round 9: outside theorems on load-bearing paths, inventory and source checks (Ikoma, Szachniewicz)](#round-9-outside-theorems-on-load-bearing-paths-inventory-and-source-checks-ikoma-szachniewicz-c-2026-12-13)
- [Round 9: B0 folding repair, trap checks in exact arithmetic (why the congruence is mod ℓ^s, integral words, the Hermite correction)](#round-9-b0-folding-repair-trap-checks-in-exact-arithmetic-why-the-congruence-is-mod-ℓs-integral-words-the-hermite-correction-c-2026-12-13)
- [Round 9: adversarial pass on the rest of the trunk's one-reader parts of Adelic comparison §§F4, F7–F8, F10–F14 and G9–G10 (cyclic crossing, rotation, Gaussian decomposition, diamond, shear, cheap gates, quantum knots, mask, classical readings, heat comparison, horizontal Schwarz estimate, field of a variation, two flags; AC L10665–10724, L10999–11297, L11566–12188, L13392–13781)](#round-9-adversarial-pass-on-the-rest-of-the-trunks-one-reader-parts-of-adelic-comparison-f4-f7f8-f10f14-and-g9g10-cyclic-crossing-rotation-gaussian-decomposition-diamond-shear-cheap-gates-quantum-knots-mask-classical-readings-heat-comparison-horizontal-schwarz-estimate-field-of-a-variation-two-flags-ac-l1066510724-l1099911297-l1156612188-l1339213781-c-2026-12-13)
- [Round 9: adversarial pass on the trunk's one-reader parts of Adelic comparison §§E7–E9 and §F (Maxwell states, Smith squeeze, transport energy on the pad, thermal bit, phase estimates, phase-test lower bound, exit estimate, theta matrix; AC L9651–10999, L11385–11512)](#round-9-adversarial-pass-on-the-trunks-one-reader-parts-of-adelic-comparison-e7e9-and-f-maxwell-states-smith-squeeze-transport-energy-on-the-pad-thermal-bit-phase-estimates-phase-test-lower-bound-exit-estimate-theta-matrix-ac-l965110999-l1138511512-c-2026-12-13)
- [Round 9: B0 price transfer lemma, a trap checked (does the fee grow under tensor powers?)](#round-9-b0-price-transfer-lemma-a-trap-checked-does-the-fee-grow-under-tensor-powers-c-2026-12-13)
- [Round 9: adversarial pass on abc §§13–17 and the explicit-choices appendix (effective count, moving linear factors, simple roots, the local minimum for moving divisors, marked curves, L4906–7129)](#round-9-adversarial-pass-on-abc-1317-and-the-explicit-choices-appendix-effective-count-moving-linear-factors-simple-roots-the-local-minimum-for-moving-divisors-marked-curves-l49067129-c-2026-12-13)
- [Round 9: adversarial pass on abc §§9–12 (adelic comparison input, height estimate, placewise choice, residue approximation, joint convexity, copying, stacks, the residue-field test, L3412–4906)](#round-9-adversarial-pass-on-abc-912-adelic-comparison-input-height-estimate-placewise-choice-residue-approximation-joint-convexity-copying-stacks-the-residue-field-test-l34124906-c-2026-12-13)
- [Round 9: adversarial pass on Vojta §§2–5 (heights and proof search, `thm:obs`, transport `tr:transport`, adelic comparison and `lem:thresholds`, L774–2958)](#round-9-adversarial-pass-on-vojta-25-heights-and-proof-search-thmobs-transport-trtransport-adelic-comparison-and-lemthresholds-l7742958-c-2026-12-13)
- [Round 9: adversarial pass on Vojta Appendix C (`thm:obstruction`, `lem:selection`, digit inputs, Taylor probes, separation, certificates, L8649–9146)](#round-9-adversarial-pass-on-vojta-appendix-c-thmobstruction-lemselection-digit-inputs-taylor-probes-separation-certificates-l86499146-c-2026-12-13)
- [Round 9: adversarial pass on Vojta Appendix B (`lem:lift`, `prop:witness`, L8229–8649)](#round-9-adversarial-pass-on-vojta-appendix-b-lemlift-propwitness-l82298649-c-2026-12-13)
- [Round 9: adversarial pass on Vojta §§15–16 (proof of Theorem B, `lem:vertical`, `lem:one-specialization`, proof of Theorem C, L7538–7887)](#round-9-adversarial-pass-on-vojta-1516-proof-of-theorem-b-lemvertical-lemone-specialization-proof-of-theorem-c-l75387887-c-2026-12-13)
- [Round 9: adversarial pass on Vojta §14 (log Witt jets, negative twist, `geo:poles`, `geo:index`, slopes, `geo:dense`, `thm:geometric-bound`, L6753–7538)](#round-9-adversarial-pass-on-vojta-14-log-witt-jets-negative-twist-geopoles-geoindex-slopes-geodense-thmgeometric-bound-l67537538-c-2026-12-13)
- [Round 9: adversarial pass on Vojta §13 (`lem:row-weights`, `prop:canonical`, `prop:cq`, L6544–6753)](#round-9-adversarial-pass-on-vojta-13-lemrow-weights-propcanonical-propcq-l65446753-c-2026-12-13)
- [Round 9: adversarial pass on Vojta §12 (Witt coordinates, weight and energy, `lem:substitution`, `lem:symbols`, L6289–6544)](#round-9-adversarial-pass-on-vojta-12-witt-coordinates-weight-and-energy-lemsubstitution-lemsymbols-l62896544-c-2026-12-13)
- [Round 9: adversarial pass on Vojta §11 (cotangent determinants, `thm:det`, `thm:proper-det` and the proof of Theorem A, L5816–6289)](#round-9-adversarial-pass-on-vojta-11-cotangent-determinants-thmdet-thmproper-det-and-the-proof-of-theorem-a-l58166289-c-2026-12-13)
- [Round 9: adversarial pass on Vojta §10 (short logarithmic tangent vectors, `thm:T`, L5198–5816)](#round-9-adversarial-pass-on-vojta-10-short-logarithmic-tangent-vectors-thmt-l51985816-c-2026-12-13)
- [Round 9: adversarial pass on Vojta §9 (cotangent slopes, `thm:slope`, L4921–5198), with the two cited slope theorems checked at the source](#round-9-adversarial-pass-on-vojta-9-cotangent-slopes-thmslope-l49215198-with-the-two-cited-slope-theorems-checked-at-the-source-c-2026-12-13)
- [Round 9: adversarial pass on Vojta §8 (rational points and logarithmic Jacobians, L4275–4921)](#round-9-adversarial-pass-on-vojta-8-rational-points-and-logarithmic-jacobians-l42754921-c-2026-12-13)
- [Round 9: adversarial pass on Vojta §§6–7 (auxiliary polynomial, elimination, gluing, probes, certificate; L2958–4275)](#round-9-adversarial-pass-on-vojta-67-auxiliary-polynomial-elimination-gluing-probes-certificate-l29584275-c-2026-12-13)
- [Round 9: proves-too-much test for the full p-adic Schanuel theorem](#round-9-proves-too-much-test-for-the-full-p-adic-schanuel-theorem-c-2026-12-13)
- [Round 9: adversarial self-review of the B0 paper proofs (line lemma and one-target assembly)](#round-9-adversarial-self-review-of-the-b0-paper-proofs-line-lemma-and-one-target-assembly-c-2026-12-13)
- [Round 9: adversarial pass on p-adic Schanuel §7 archimedean imports from AC §§A, B and D](#round-9-adversarial-pass-on-p-adic-schanuel-7-archimedean-imports-from-ac-a-b-and-d-c-2026-12-13)
- [Round 9: adversarial pass on p-adic Schanuel radix transversality against AC Lemma G.8](#round-9-adversarial-pass-on-p-adic-schanuel-radix-transversality-against-ac-lemma-g8-c-2026-12-13)
- [Round 9: adversarial pass on p-adic Schanuel flags at two scales (seeds:flags)](#round-9-adversarial-pass-on-p-adic-schanuel-flags-at-two-scales-seedsflags-c-2026-12-13)
- [Round 9: adversarial pass on p-adic Schanuel appendices (base-five labels, parameters)](#round-9-adversarial-pass-on-p-adic-schanuel-appendices-base-five-labels-parameters-c-2026-12-13)
- [Round 9: adversarial pass on p-adic Schanuel §12 (proof of the simultaneous realization theorem)](#round-9-adversarial-pass-on-p-adic-schanuel-12-proof-of-the-simultaneous-realization-theorem-c-2026-12-13)
- [Round 9: adversarial pass on p-adic Schanuel §11 (power series on the exponential graph)](#round-9-adversarial-pass-on-p-adic-schanuel-11-power-series-on-the-exponential-graph-c-2026-12-13)
- [Round 9: adversarial pass on p-adic Schanuel §§9–10 (seeds and frames)](#round-9-adversarial-pass-on-p-adic-schanuel-910-seeds-and-frames-c-2026-12-13)
- [Round 9: adversarial pass on p-adic Schanuel §7 (measuring solution spaces at a finite place)](#round-9-adversarial-pass-on-p-adic-schanuel-7-measuring-solution-spaces-at-a-finite-place-c-2026-12-13)
- [Round 9: adversarial pass on p-adic Schanuel §6 (algebraic approximation and Kummer translations)](#round-9-adversarial-pass-on-p-adic-schanuel-6-algebraic-approximation-and-kummer-translations-c-2026-12-13)
- [Round 9: adversarial pass on p-adic Schanuel §5 (reduction to simultaneous realization of jets)](#round-9-adversarial-pass-on-p-adic-schanuel-5-reduction-to-simultaneous-realization-of-jets-c-2026-12-13)
- [Round 9: adversarial pass on p-adic Schanuel §§2–4 (differential rank, descent, equality, uniform contact)](#round-9-adversarial-pass-on-p-adic-schanuel-24-differential-rank-descent-equality-uniform-contact-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §G (smooth sources, tangential limits, seeds, detection, generation of transverse flags, metrics at a moving cusp)](#round-9-adversarial-pass-on-zilberpink-g-smooth-sources-tangential-limits-seeds-detection-generation-of-transverse-flags-metrics-at-a-moving-cusp-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §L (active length, flags in moving frames, seed extraction, disk interpolation, arithmetic specialization setup)](#round-9-adversarial-pass-on-zilberpink-l-active-length-flags-in-moving-frames-seed-extraction-disk-interpolation-arithmetic-specialization-setup-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §F (wire calculus, measurement of flags, arithmetic availability)](#round-9-adversarial-pass-on-zilberpink-f-wire-calculus-measurement-of-flags-arithmetic-availability-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §§T1–T4 and T6 (units, ray comparison, the Cauchy gate, the square, simultaneous selection)](#round-9-adversarial-pass-on-zilberpink-t1t4-and-t6-units-ray-comparison-the-cauchy-gate-the-square-simultaneous-selection-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §§J2, J4–J6 (the jet filtration, integer cuts, Kummer multiplication, the Clifford layers)](#round-9-adversarial-pass-on-zilberpink-j2-j4j6-the-jet-filtration-integer-cuts-kummer-multiplication-the-clifford-layers-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §logic (scales, standard data, low calculus, the gap lemma, reduction of the comparison theorem to rank)](#round-9-adversarial-pass-on-zilberpink-logic-scales-standard-data-low-calculus-the-gap-lemma-reduction-of-the-comparison-theorem-to-rank-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §P (monodromy on level, the three realizations, the finite record, arithmetic realizations of the canonical variation)](#round-9-adversarial-pass-on-zilberpink-p-monodromy-on-level-the-three-realizations-the-finite-record-arithmetic-realizations-of-the-canonical-variation-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §P2 (bounded tensor detection, orbit dimensions)](#round-9-adversarial-pass-on-zilberpink-p2-bounded-tensor-detection-orbit-dimensions-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §listing (computing the optima and special closures, `prop:listing`)](#round-9-adversarial-pass-on-zilberpink-listing-computing-the-optima-and-special-closures-proplisting-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §individual (choosing a point on an optimum, the dimension inequality, proof of `thm:main`)](#round-9-adversarial-pass-on-zilberpink-individual-choosing-a-point-on-an-optimum-the-dimension-inequality-proof-of-thmmain-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §M5 (recovering the horizontal section, `prop:extension`)](#round-9-adversarial-pass-on-zilberpink-m5-recovering-the-horizontal-section-propextension-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §§M2–M3 (`thm:qualMT`, the 2-adic image and the generic Mumford–Tate group; short generic tensors)](#round-9-adversarial-pass-on-zilberpink-m2m3-thmqualmt-the-2-adic-image-and-the-generic-mumfordtate-group-short-generic-tensors-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §J3 (mean jet order, the change of lattice and the final contradiction)](#round-9-adversarial-pass-on-zilberpink-j3-mean-jet-order-the-change-of-lattice-and-the-final-contradiction-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §geometry (special closures in a product: central quotient, smallest subdatum, closedness, the gain lemma)](#round-9-adversarial-pass-on-zilberpink-geometry-special-closures-in-a-product-central-quotient-smallest-subdatum-closedness-the-gain-lemma-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §numerical and §presentations (counting Chow forms, change of embedding)](#round-9-adversarial-pass-on-zilberpink-numerical-and-presentations-counting-chow-forms-change-of-embedding-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §family (one section for all optima, `lem:common`, `thm:reduction`)](#round-9-adversarial-pass-on-zilberpink-family-one-section-for-all-optima-lemcommon-thmreduction-c-2026-12-13)
- [Round 9: adversarial pass on ERH Appendix A (primes in short intervals, `cor:short`)](#round-9-adversarial-pass-on-erh-appendix-a-primes-in-short-intervals-corshort-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §T5 (the reverse estimate over places in window concentration)](#round-9-adversarial-pass-on-zilberpink-t5-the-reverse-estimate-over-places-in-window-concentration-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §M1 (orbit estimate and the invariant-subspace test)](#round-9-adversarial-pass-on-zilberpink-m1-orbit-estimate-and-the-invariant-subspace-test-c-2026-12-13)
- [Round 9: adversarial pass on Zilber–Pink §B (packet obstruction and fine packets)](#round-9-adversarial-pass-on-zilberpink-b-packet-obstruction-and-fine-packets-c-2026-12-13)
- [Round 9: Lean soundness rescan of all comparator targets (import all fix, dependency patches, metaprogramming)](#round-9-lean-soundness-rescan-of-all-comparator-targets-import-all-fix-dependency-patches-metaprogramming-c-2026-12-13)
- [Round 9: B0 assembly trap check, equal-height predecessors in the price jump](#round-9-b0-assembly-trap-check-equal-height-predecessors-in-the-price-jump-c-2026-12-13)
- [Round 9: the Lean saturation and recovery files of `Line/` read line by line against the paper proof](#round-9-the-lean-saturation-and-recovery-files-of-line-read-line-by-line-against-the-paper-proof-c-2026-12-13)
- [Round 9: adversarial pass on the Zilber–Pink rank argument's scales (`sec:parameters`, `sec:J1`, fine returns, window concentration)](#round-9-adversarial-pass-on-the-zilberpink-rank-arguments-scales-secparameters-secj1-fine-returns-window-concentration-c-2026-12-13)
- [Round 9: the one-target assembly of the Lean effective abc route (`Effective/Criterion`, `Assembly`, `Price/`, `Fold/`)](#round-9-the-one-target-assembly-of-the-lean-effective-abc-route-effectivecriterion-assembly-price-fold-c-2026-12-13)
- [Round 9: adversarial pass on the Leopoldt paper's Part III applications (four exponentials, Gross's order and leading term)](#round-9-adversarial-pass-on-the-leopoldt-papers-part-iii-applications-four-exponentials-grosss-order-and-leading-term-c-2026-12-13)
- [Round 9: adversarial pass on the Mumford–Tate reduction and corollaries (`sec:descent`, `sec:one`)](#round-9-adversarial-pass-on-the-mumfordtate-reduction-and-corollaries-secdescent-secone-c-2026-12-13)
- [Round 9: adversarial pass on p-adic Schanuel §8 (comparison of solution lengths), exponent bookkeeping tested, selection lemma reproved](#round-9-adversarial-pass-on-p-adic-schanuel-8-comparison-of-solution-lengths-exponent-bookkeeping-tested-selection-lemma-reproved-c-2026-12-13)
- [Round 9: adversarial pass on abc §§3–4 and §§7–8 (Witt vanishing, integral probes, transport, assembly), constants recomputed](#round-9-adversarial-pass-on-abc-34-and-78-witt-vanishing-integral-probes-transport-assembly-constants-recomputed-c-2026-12-13)
- [Round 9: adversarial pass on abc §§5–6 (polarization and robust decoding), key lemmas tested by computer](#round-9-adversarial-pass-on-abc-56-polarization-and-robust-decoding-key-lemmas-tested-by-computer-c-2026-12-13)
- [Round 9: adversarial pass on Vojta Appendix A (`thm:tower`, explicit tow₆ abc bound), every inequality recomputed](#round-9-adversarial-pass-on-vojta-appendix-a-thmtower-explicit-tow₆-abc-bound-every-inequality-recomputed-c-2026-12-13)
- [Round 9: literature cross-check of every flagship claim](#round-9-literature-cross-check-of-every-flagship-claim-c-2026-12-13)
- [Round 9: third rebuild of Schanuel's final contradiction (`sec:finish`, Prop `mean`), with the constants computed](#round-9-third-rebuild-of-schanuels-final-contradiction-secfinish-prop-mean-with-the-constants-computed-c-2026-12-13)
- [Round 9: third rebuild of the fixed line test and the period orbit bound (Monodromy `cor:fixedline`, `thm:period-orbit`), two routes compared](#round-9-third-rebuild-of-the-fixed-line-test-and-the-period-orbit-bound-monodromy-corfixedline-thmperiod-orbit-two-routes-compared-c-2026-12-13)
- [Round 9: third rebuild of the ERH contradiction (E4, Thm 5.6 and §20.8), with every explicit constant computed](#round-9-third-rebuild-of-the-erh-contradiction-e4-thm-56-and-208-with-every-explicit-constant-computed-c-2026-12-13)
- [Round 9: full paper proof of the unreleased abc lemma (B0, `Line.Nonvanishing`)](#round-9-full-paper-proof-of-the-unreleased-abc-lemma-b0-linenonvanishing-c-2026-12-13)
- [Round 8: skeleton of the Lean single-point nonvanishing lemma (B0, `Line.Nonvanishing`)](#round-8-skeleton-of-the-lean-single-point-nonvanishing-lemma-b0-linenonvanishing-c-2026-12-13)
- [Round 8: does ERH prove more than RH allows? Plus two known-case checks on the fixed line test](#round-8-does-erh-prove-more-than-rh-allows-plus-two-known-case-checks-on-the-fixed-line-test-c-2026-12-13)
- [Round 8: new-angle attacks on the four one-reader parts (literature match, known cases, sharpness)](#round-8-new-angle-attacks-on-the-four-one-reader-parts-literature-match-known-cases-sharpness-c-2026-12-13)
- [Round 8: how the EffectiveABC Lean route beats the paper threshold (B0)](#round-8-how-the-effectiveabc-lean-route-beats-the-paper-threshold-b0-c-2026-12-13)
- [Round 7: adversarial pass on p-adic Schanuel (the part of A’s queue A did not reach), plus a release-wide citation check](#round-7-adversarial-pass-on-p-adic-schanuel-the-part-of-as-queue-a-did-not-reach-plus-a-release-wide-citation-check-c-2026-12-13)
- [Round 7: C second read of A’s new single-reader checks, batch 3 (LP, ZP; A commits f72c377, 49bf62c)](#round-7-c-second-read-of-as-new-single-reader-checks-batch-3-lp-zp-a-commits-f72c377-49bf62c-c-2026-12-13)
- [Round 7: C second read of A’s new single-reader checks, batch 2 (S1, S3, S5, MT, ZV; A commits b879524..25e2c1b)](#round-7-c-second-read-of-as-new-single-reader-checks-batch-2-s1-s3-s5-mt-zv-a-commits-b87952425e2c1b-c-2026-12-13)
- [Round 7: C second read of A’s new single-reader checks, batch 1 (T0, T1, T3B, T3C, T3D; A commits 3b056b9..d44887e)](#round-7-c-second-read-of-as-new-single-reader-checks-batch-1-t0-t1-t3b-t3c-t3d-a-commits-3b056b9d44887e-c-2026-12-13)
- [Round 6 continued: ERH Appendix A, primes in short intervals (`cor:short`, L11475–11640)](#round-6-continued-erh-appendix-a-primes-in-short-intervals-corshort-l1147511640-c-2026-12-13)
- [Round 6 continued: PS second C pass, part 5: differential rank, equality and contact (§§2–4, L765–1996)](#round-6-continued-ps-second-c-pass-part-5-differential-rank-equality-and-contact-24-l7651996-c-2026-12-13)
- [Round 6 continued: PS second C pass, part 4: flags and Tate seeds, polylogarithmic extensions, Taylor transport, arithmetic frames, base-five appendix (§9 L7886–9535, §10 L9535–10230, App A L12203–12991)](#round-6-continued-ps-second-c-pass-part-4-flags-and-tate-seeds-polylogarithmic-extensions-taylor-transport-arithmetic-frames-base-five-appendix-9-l78869535-10-l953510230-app-a-l1220312991-c-2026-12-13)
- [Round 6 continued: PS second C pass, part 3: comparison of solution lengths at two places (§8, L5958–7886)](#round-6-continued-ps-second-c-pass-part-3-comparison-of-solution-lengths-at-two-places-8-l59587886-c-2026-12-13)
- [Round 6 continued: PS second C pass, part 2: approximation, Kummer translations, the cloud and its calculus, lengths of solutions (L2897–5958)](#round-6-continued-ps-second-c-pass-part-2-approximation-kummer-translations-the-cloud-and-its-calculus-lengths-of-solutions-l28975958-c-2026-12-13)
- [Round 6 continued: PS second C pass, part 1: endgame, arc and digit coding, realization proof, parameters (L1996–2897, L10230–12201, L12991–13560)](#round-6-continued-ps-second-c-pass-part-1-endgame-arc-and-digit-coding-realization-proof-parameters-l19962897-l1023012201-l1299113560-c-2026-12-13)
- [Round 6 continued: Vojta §§3–5 rebuilt independently (obstruction, transport, adelic comparison, L1259–2958)](#round-6-continued-vojta-35-rebuilt-independently-obstruction-transport-adelic-comparison-l12592958-c-2026-12-13)
- [Round 6 continued: Vojta general Theorem A rebuilt off the explicit route (§2, §§8–16, Appendices B–C, L774–1259 and L4275–9147)](#round-6-continued-vojta-general-theorem-a-rebuilt-off-the-explicit-route-2-816-appendices-bc-l7741259-and-l42759147-c-2026-12-13)
- [Round 6 continued: LP Part III applications rebuilt (§§14–17, L5325–7480)](#round-6-continued-lp-part-iii-applications-rebuilt-1417-l53257480-c-2026-12-13)
- [Round 6 continued: ZP `thm:period` core, §T (selection and concentration), §B (conjugates on sheets), §M (orbits and Hodge tensors), §J (rank of comparison) and §listing rebuilt (L8649–13307)](#round-6-continued-zp-thmperiod-core-t-selection-and-concentration-b-conjugates-on-sheets-m-orbits-and-hodge-tensors-j-rank-of-comparison-and-listing-rebuilt-l864913307-c-2026-12-13)
- [Round 6 continued: ZP `thm:period` core, §G (generating transverse filtrations), §F (measurement) and §L (active length) rebuilt (L3587–8649)](#round-6-continued-zp-thmperiod-core-g-generating-transverse-filtrations-f-measurement-and-l-active-length-rebuilt-l35878649-c-2026-12-13)
- [Round 6 continued: Vojta §§6–7 (auxiliary polynomials, gluing, probes, certificate; L2958–4275) and Appendix A (explicit tower bound; L7888–8227) rebuilt](#round-6-continued-vojta-67-auxiliary-polynomials-gluing-probes-certificate-l29584275-and-appendix-a-explicit-tower-bound-l78888227-rebuilt-c-2026-12-13)
- [Round 6 continued: abc §13, §§14–17 and the explicit-choices appendix rebuilt (L4906–6662, L6662–7129)](#round-6-continued-abc-13-1417-and-the-explicit-choices-appendix-rebuilt-l49066662-l66627129-c-2026-12-13)
- [Round 6 continued: abc §§9–12 rebuilt (prices, convexity and copying, distinguished position, activation; L3412–4906)](#round-6-continued-abc-912-rebuilt-prices-convexity-and-copying-distinguished-position-activation-l34124906-c-2026-12-13)
- [Round 6 continued: abc §§2–8 rebuilt (Witt interface, auxiliary polynomial, rational probes, polarization, packets, transport, assembly; L703–3412)](#round-6-continued-abc-28-rebuilt-witt-interface-auxiliary-polynomial-rational-probes-polarization-packets-transport-assembly-l7033412-c-2026-12-13)
- [Round 6 continued: LP `sec:operators`, `sec:construction`, `sec:compression` rebuilt (L3016–4418)](#round-6-continued-lp-secoperators-secconstruction-seccompression-rebuilt-l30164418-c-2026-12-13)
- [Round 6 continued: LP `sec:price` and `sec:trace` rebuilt (`price:chord`, `price:saving`, `price:modular`, `trace:cover`, rounding; L2012–3016)](#round-6-continued-lp-secprice-and-sectrace-rebuilt-pricechord-pricesaving-pricemodular-tracecover-rounding-l20123016-c-2026-12-13)
- [Round 6 continued: LP `prop:basis` rebuilt (`sec:descent`, L4418–4949, incl. `cor:complex`)](#round-6-continued-lp-propbasis-rebuilt-secdescent-l44184949-incl-corcomplex-c-2026-12-13)
- [Round 6 continued: Zilber–Pink paper §§2–8 rebuilt (reduction, counting, canonical periods, finite-precision framework, `prop:one`)](#round-6-continued-zilberpink-paper-28-rebuilt-reduction-counting-canonical-periods-finite-precision-framework-propone-c-2026-12-13)
- [Round 6 continued: odd zeta values paper rebuilt (`thm:headline`, `thm:hoffman`, `prop:path-pair`, `lem:path-suspension`, `lem:higher-kummer`, `prop:density`, `prop:evaluation`)](#round-6-continued-odd-zeta-values-paper-rebuilt-thmheadline-thmhoffman-proppath-pair-lempath-suspension-lemhigher-kummer-propdensity-propevaluation-c-2026-12-13)
- [Round 6 continued: Mumford–Tate paper rebuilt (`thm:mt`, `prop:normalizer`, `prop:curves`, `cor:jets`, §5 determinant, `thm:mixed`)](#round-6-continued-mumfordtate-paper-rebuilt-thmmt-propnormalizer-propcurves-corjets-5-determinant-thmmixed-c-2026-12-13)
- [Round 6 continued: ATG two-error bound assembly (`modular:thm:modular-hyper`, its proof, `eq:trace-bound`, `thm:hyperedge`, `cor:coordinate-barrier`; ATG L2000–2523)](#round-6-continued-atg-two-error-bound-assembly-modularthmmodular-hyper-its-proof-eqtrace-bound-thmhyperedge-corcoordinate-barrier-atg-l20002523-c-2026-12-13)
- [Round 6 continued: LP obstruction interface (`sec:obstruction`, L1782–2010, and `price:two-errors`)](#round-6-continued-lp-obstruction-interface-secobstruction-l17822010-and-pricetwo-errors-c-2026-12-13)
- [Round 6 continued: LP `prop:finite-transfer` assembly (`sec:finite`, L4949–5313)](#round-6-continued-lp-propfinite-transfer-assembly-secfinite-l49495313-c-2026-12-13)
- [Round 6 continued: LP Part II reduction (`sec:setup`, L1273–1688)](#round-6-continued-lp-part-ii-reduction-secsetup-l12731688-c-2026-12-13)
- [Full p-adic Schanuel (PS `thm:main`, `rank:extension`, `equality:fixed`)](#full-p-adic-schanuel-ps-thmmain-rankextension-equalityfixed-c-2026-12-13)
- [Leopoldt and Gross–Kuz'min deduction (LP §1 of Part I, `lem:log-kernel` to `cor:coinvariants`)](#leopoldt-and-grosskuzmin-deduction-lp-1-of-part-i-lemlog-kernel-to-corcoinvariants-c-2026-12-13)
- [Round 6 continued: Schanuel §1 reduction, §2 residue argument, §5 jets and the §7 count (S1, S3, S5)](#round-6-continued-schanuel-1-reduction-2-residue-argument-5-jets-and-the-7-count-s1-s3-s5-c-2026-12-13)
- [Deep pass, round 6 (Monodromy §§9.1–9.2, splitting the grid and the calculus of two flags)](#deep-pass-round-6-monodromy-9192-splitting-the-grid-and-the-calculus-of-two-flags-c-2026-12-13)
- [Deep pass, round 5 (Monodromy §8, Kummer generation)](#deep-pass-round-5-monodromy-8-kummer-generation-c-2026-12-13)
- [Deep pass, round 4 (the last adelic lemmas not yet recomputed)](#deep-pass-round-4-the-last-adelic-lemmas-not-yet-recomputed-c-2026-12-13)
- [Deep pass, round 3 (the adelic lemmas the orbit bound rests on)](#deep-pass-round-3-the-adelic-lemmas-the-orbit-bound-rests-on-c-2026-12-13)
- [Deep pass, round 2 (rebuilding what round 1 only read)](#deep-pass-round-2-rebuilding-what-round-1-only-read-c-2026-12-13)
- [Deep pass: orbit bound and the comparison theorem behind the fixed line test](#deep-pass-orbit-bound-and-the-comparison-theorem-behind-the-fixed-line-test-c-2026-12-13)
- [Effective Zilber–Pink (`thm:main`, `thm:list`)](#effective-zilberpink-thmmain-thmlist-c-2026-12-13)
- [Vojta, products of marked lines (`thm:product`, `thm:vojta`)](#vojta-products-of-marked-lines-thmproduct-thmvojta-c-2026-12-13)
- [Mumford–Tate for abelian varieties (`thm:mt`, `thm:mixed`)](#mumfordtate-for-abelian-varieties-thmmt-thmmixed-c-2026-12-13)
- [Odd zeta values and the Hoffman basis (`thm:headline`, `thm:hoffman`)](#odd-zeta-values-and-the-hoffman-basis-thmheadline-thmhoffman-c-2026-12-13)
- [Effective abc (`thm:abc`)](#effective-abc-thmabc-c-2026-12-13)
- [Schanuel's final contradiction (`sec:finish`, Prop `mean`)](#schanuels-final-contradiction-secfinish-prop-mean-c-2026-12-13)
- [Fixed line test and period orbit bound (Monodromy `cor:fixedline`, `thm:period-orbit`)](#fixed-line-test-and-period-orbit-bound-monodromy-corfixedline-thmperiod-orbit-c-2026-12-13)
- [ERH (Dedekind zeta)](#erh-dedekind-zeta-c-2026-12-13)
- [Disagreements between readers](#disagreements)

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

### Round 6 continued: LP `sec:operators`, `sec:construction`, `sec:compression` rebuilt (L3016–4418), C, 2026-12-13

Still one reader. No gap.

1. **Jet basis and truncation** (`operators:frequencies`, `operators:theta`). r = q + Ni with |i|₁ < J matches the jet dimension; with u = τNC⁻¹ξ the characters are (1 + Y)^i, triangular with leading term Y^i. The difference between Θ± and the ideal operator has image in monomials of degree ≥ J − T_∂ in some jet factor (each selection uses one derivative per factor, fewer than T_∂ factors), a subspace common to all frequency tuples; the layer fraction 1 − C(J−T−1+s′, s′)/C(J−1+s′, s′) ≤ s′T/J (product of factors ≥ 1 − T/J) gives kLdT_∂/J ≤ R^{−18}, using L ≤ U and R beating every power of U.
2. **Relabeling** (`operators:marking`). λ_c ↦ κ^{1−|c|}g^{⊗|c|}λ_c turns the κ^{|c|} from the conjugated frequency tensor into the single κ of the conjugated phase. `operators:moves`: Taylor tail e^{O(m)}2^{−j} on |u| ≤ 2 from Cauchy on |u| ≤ 4; denominators clear since y_i^N = α_i^{Nx}.
3. **Mixed difference.** Σ_A(−1)^{k−|A|}⊗(r_i + 1_A v_i) = v₁ ⊗ … ⊗ v_k; every other selection omits a chosen factor and cancels in pairs. Base-m digits u = Σu_a m^a with steps of size ≤ m give [u ω_i] in ≤ k words.
4. **Digit tests.** Fejér coefficients bounded by one and supported in |ν| < q = ⌊R⌋; translations |2^{a−1}ν| ≤ N/R^{19}; F_q ≪ 1/(q dist²) gives error O(R^{−2/3}) off R^{−1/3}-neighbourhoods; station outputs form a probability vector (Π(p₀ + p₁) = 1), so squared relative error O(n²R^{−4/3} + n(R^{−1/3} + R^{−20})). Format: log 𝒟 − (n + log d₀) = bL^k log(N/(2^{n₀}⌊N/2^{n₀}⌋)) = O(bL^kR^{−20}) = U^{−ω(1)}.
5. **Corrections.** Rank O_k(R(R^{−18} + m/N + R^{−19})) ≤ R^{−7}; SVD factorization rounded keeps the rank at every embedding; T* > C₁ + 3 suffices because U = R^{o(1)}.
6. **Localization** (`compression:localization`). Q-fold integration by parts: |Ĝ₀(v)| ≤ 2^H(cQ/(r|v|))^Q; band j contributes log ≤ H + O(J log m) + Q log(c/c′) − j(Q − J − 1), summable to 2^{−Q}. R₀ = c′Q/r = m^{1+o(1)} (R and D are m^{o(1)}), boxes of side R₀R²⁰ = o(N) since k ≥ 2, deleted part O(R^{−20} + r + 1/N) ≤ R^{−8}.
7. **Perturbation and centering.** Lipschitz 2^{mR^{O(1)}} against ‖h′ − h‖ ≤ 2^{−m³} gives 2^{−m²}, which beats 2^{PR^{O(1)}} since P = m^{1+o(1)}. Shear identity `compression:shear` by multilinearity; the proper-degree spill is confined to degrees ≥ J′ − L^km, fraction O(L^{2k−1}R^{−20}) ≤ R^{−18}.
8. **Common basis.** Each cube of side N carries every character of T_W exactly N^w/|T_W| times, so d_W cubes give m nodes per character. h′: projection plus uniform 2^{−2m³} perturbations stays within 2^{−m³}; a pair fails with probability ≤ 2^{2m³−m⁴} (integer coefficient ≥ 1), m^{O(1)} pairs. Lagrange inverse log norm m^{O(1)}. Exceptional fraction D^{2ak−1/(2w)+o(1)} + D^{−1/2} ≤ D^{−1/(3w)} since 2ak = 1/(50b) ≤ 1/(50w).
9. **Assembly.** Per full selection |S|·m = N^b, so A₀I₀H₀ = 𝒟·(J₀q^w/d_W)^{L^k} with log excess ≤ L^kD^{−1/2}/ln 2, negligible. log I₀ ≥ ½L^k log D while log d₀ + log H₀ = O(L^{k−1}X + L^k log R) = o(log I₀), so n − log A₀ − 2 log H₀ ≥ log I₀ − log d₀ − log H₀ − o(1) grows faster than log U. `compression:obstruction`: embeddings fixing F (i ∈ F) are never complex conjugate, total weight ≥ D^{−a}.

### Round 6 continued: abc §§2–8 rebuilt (Witt interface, auxiliary polynomial, rational probes, polarization, packets, transport, assembly; L703–3412), C, 2026-12-13

This is the part of B3 that A's second pass did not recompute (Witt polynomials, polarization, decoder). Now rebuilt by C line by line. Still one full reader for §§2–8. No gap.

1. **Interface** (`interface:pure`, `interface:energy`). Ghost components of V^i[a]V^j[b] and V^{i+j}[a^{p^j}b^{p^i}] agree for h ≥ i + j and differ by multiples of p^{i+j} below, so slots agree mod p; energy p^j(ip^i) + p^i(jp^j) = (i+j)p^{i+j}. So ring substitutions keep energy bounds, including the power map G ↦ G^e used later.
2. **Counting** (`wit:count`). E Z_X = L h_m/d′ = ν. Dirichlet moments give 4!·h₄(b) = 3p₂² + 6p₄ (using p₁ = 0), fourth root ≤ (24ν⁴)^{1/4}/h_m ≤ 2/h_m. Mesh per coordinate jp^{j−s+1}/T₀ ≤ j/T₀, so L′ = L + m(m+1)/T₀, volume ratio ≤ 2, and the grid norm is ≤ 2^{1/4}(2/h_m + m(m+2)/T₀) ≤ 4/h_m. Exclusion windows: (a) i/D₀ < x − 0.15ε; (b) endpoint gap Z_G − 1/2 − 3εe/4 ≤ x − 3εe/4, so e ≤ 2x/ε and j/D₀ ≤ 0.35ε + y. Hölder gives εΔ + 4Δ² + 2Δ³/ε, fraction (u + 4u² + 2u³)/0.003; s ≥ 2^{⌈10⁶/ε⌉} gives u ≤ 6·10⁻⁶ and fraction about 0.002 < 1/100.
3. **Translation** (`wit:stability`). (G − N)^{e+s−1} = [a]^{e+s−1} with N^s = 0 gives [a]^{e+s−1} = G^eU; e-th root of 1 + UΔ exists on the nilpotent truncation since p ∤ e; [c] scales slot j by c^{p^j}, giving loss (e+s−1)r. Unit Z′ is absorbed by an e-th root (alg. closed base, nilpotent lift), and the G₀-ideal is unchanged by G ↦ GW.
4. **Zero estimate** (`wit:zero`). 𝒟 = ∂_x − x^{p−1}∂_Y from the W₂ addition law; 𝒟^pY = −(p−1)! = 1 by Wilson. Wronskian-type basis F, …, 𝒟^dF for d < p (a first dependence would make a span of dim ≤ d stable under ∂_Y = 𝒟^p, impossible). Column replacement gives index ≥ (δ − d/p)P with no division. Frobenius step: mod Δ_j^p, (U+Δ)_j^p ≡ U_j^p, so each H_I^p is a combination of invariant derivatives of weight ≤ b(P−1), index ≥ P, hence H_I has index ≥ P/p at degree ha_bP/p. For b = 1 this is exactly (`wit:recursion`).
5. **Target** (`wit:target`). Points scaled by u = y/x₂ keep distinct bases. Derivative of weight r ≤ τD₀ costs r in X-degree and (e+s−1)r in order; final loss (e+s−1)(τ+ρ) ≤ εe/200 within the 2εe allowance. For p | e: e > 2s/ε gives e(ε − ρ) ≥ s − 1, and positive G-slots use ≤ (s−1)D by the trivial energy bound.
6. **Rational probes** (§4). Factorization excess ≤ Σ log A_ℓ/E ≤ εH; digits ≤ k + 1; k_ℓ ≤ k log A_ℓ/H + U₀. r/d ≤ 3((k+U₀+3)/ρ)^f for j ≤ f ≤ T. Infinity: (μ_ℓ+2)H/k + U₀log(k+1) + (k+U₀+2)log 3; for ℓ = 1, μ₁H/k + 2H/k ≤ H/2 + log A/2 + 2εH plus εH. Finite: v_e ≥ T((e−1)/2 − 2εe) − 1 − 3J₀. Net (R − H)/2 + 13εH + ½log 2 ≤ −ηH/2 + 0.014ηH ≤ −ζH. Quantifier order of `thm:obstruction` (k before F, A₀) is respected.
7. **Pairing and three representatives.** (GS)_{JK} = [u^K](V_JΩ_i) uses all t-degrees ≤ L, since L − J₀ + J₀ = L. Φ₃: Δ = a₁ + a₂ − a₃ vanishes at every z_i, and slot j of Δ(z + ξ) has ξ-weight ≥ p^j because it lies in the ideal generated by ξ under Witt operations, so terms beyond weight ρD vanish on the jets. g(Z₀)^P = g(U) since the digit polynomials have coefficient 1. Separation: (z̄ + ξ₀)^P = z̄ + ξ₀^P, so U − t = ξ₀^P − u and at most J₀ factors of each kind survive; deg_Z Ψ ≤ (s−1)D + f(P−1) + 2ρD ≤ (s+1)D; h_ℓ divides every retained Q_K.
8. **Polarization** (§5). σ_d translation via C(n−k,d−k)/C(n,d) = C(d,k)/C(n,k). BCH signs: four distinct x with zero sum have cube sum (x₁+x₂)(x₁+x₃)(x₂+x₃) ≠ 0 in characteristic 2; the zero column only affects odd patterns. Fourth moment 3‖v‖⁴ − 2Σv_j⁴. Group-law specialization factor t^{jp^j − e} with e ≤ (j−1)p^j; pushforward specialization t^{u−1}. C_i channel budget Σ_j(P − p^j + (q−1)P) ≤ sqP. Koszul Laplacian: x_i^* lowers with coefficient d(q−d), [x_i^*, x_i] = q − 1 − 2d_i; Σd_i² ≤ cnq² gives n(q−1)(1 − 5√(3c)) > 0. Hilbert series then gives freeness through ⌊cnq⌋.
9. **Packets and decoder** (§6). W₀ = Σ w(s+1−w) = C(s+2,3). Normal form splitting has no carries since X = Σ V^i[X_i]. The s = 2 example he = eι((0,u))h checks. U_g is unitriangular in Carnot order, so packets have dimension b(α) and π restricts to an isomorphism. Decoder weight (a + βL₀)nqP < ργnqP ≤ ρTP, and C_*TP ≤ cnqP from T ≤ 2γnq.
10. **Transport** (§7). Frobenius extraction: in A(T) = Σ_{i<P} T^iA_i(T^P), only i = P − 1 reaches u^{hP+P−1}, and (x + u)^P = x + u^P for x ∈ F_p. Hermite leakage ⌈L₀q/ν⌉/m + 2(b_σ − b)/b with 1/m ≤ σ. Denominators (m!)^{2ν}; truncated inverse factors 4^{(m−1)ν} are covered by the log 4 term. Word length l_w = 2l_{w−1} + 2. C_j relative bound m(2U_s)^{w−1}e^{(−1+(w−1)/(8s))L} ≤ ξ_L = 3L₀(2U_s)^se^{−13L/16}. Geometric sums need L_* ≥ 64s²log 2; height total 90L₀U_s e^{L_*/32}qL⁺/(√r₀ − 1).
11. **Assembly** (§8). Leakage e^{−λB} from L₋ = B/(2W₀) and e^{−(κ+1)B} ≤ e^{−κB}/4 from L₊. Mask bounds from B ≥ 2s²log 3. Central mismatch ≤ exp(−(10s−3)H_i/k). Height Σ_j h(R_ij) ≤ nC_tot qH_i/k ≤ ζTH_i/4. The common kernel of Δ(P₀) bounds ∩ ker E_ij.

### Round 6 continued: abc §§9–12 rebuilt (prices, convexity and copying, distinguished position, activation; L3412–4906), C, 2026-12-13

A second-read these from the transport data. This is C's own line-by-line rebuild, so B3 §§9–12 now has two readers and C has rebuilt every section of the abc obstruction proof. No gap.

1. **Width normalization.** For a convex hull, Σ_e|⟨g,e⟩| = 2(max − min), so E max = ¼√(2/π)·perimeter = W(S)/√(2π). Wire value |ab| log q is D_{{a,b}}(q).
2. **Height estimate** (`prices:height`). H(E_v) ≤ mH(X) + w log 2 and log F_v(Z_v) ≤ mB_v + log 2. θ(B_v − a_v) < δ/2 gives P_v(Z_v) ≤ m(H + θa_v − δ/2) + O(1). At infinity the folding maps have norm √2, repaired by θ log √2 per point, which is O(1) in m. This gives Σ n_v(EP_v − H) ≤ θΣ n_v a_v < 0, a contradiction.
3. **Placewise choice** (`prices:menu`). For j ≤ αm the log norm is ≤ (1−α)m log F(E) + αm max(log F(E), log⁺F(Y)); α = σ/(2(σ+20)) makes (1−α)σ − 20α = σ/2. The Z_v part is Σ_{j>αm} C(m,j)(1+u)^{m−j}u^j ≤ ((1+3u)/2^α)^m. If every Y_v = 0 the hypotheses are themselves contradictory, so the conclusion holds vacuously.
4. **Residue approximation** (`prices:residue`). Gaps are nonnegative where F_v(X) = 1 and their weighted sum is ≤ θΣ n_v log⁺F_v(X), so with n_v ≥ 1/[K:Q] they tend to zero along distinct places. Lift differences have value ≤ −θ log p + W₀D₀ log p ≤ −log p. Then |P(A) − P(A′)| ≤ w log(1 + p^{−1/w}), increasing in w and o(1). Rank uses residue-field reductions with lifted maps (operator norm ≤ 1).
5. **Joint convexity** (`convex:joint`). D_jL_i + L_iD_j = δ_ij on Λ^l. ν(U) ≤ N_b + (|zb|/k)log(R₊/R) and ν(V) ≤ N_a + (|az|/k)log(R₋/R), with R₊/R = (Q−l)/(l+1). l ≈ Q^{1−c/(d log q)} gives ±c; c = N_a − N_b balances. Halving step: F_γ = (1−α)N_{0a} + αN_{1b} + γ(δ₁ − δ₀) matches the weight table. Column differences min(δ_j, c) and max(δ_j, c) with c the midpoint both change by (δ₁ − δ₀)/2, giving F_{γ/2}. The start F_{α(1−α)} is the product of one-leg and inductive interpolation.
6. **Copying** (`convex:copy`). Weights x² + 2xi, y², −2xj sum to (x − y)² when j − i = y. O_M(k²) weight triples. The tensor-power trick on X^{⊗h} removes |zb| log 2. Rectangle corollary: (u, v) is the midpoint of (2u, 0) and (0, 2v).
7. **Four points** (§11). e = ½((|AL| − 1) + (|MT| − G)) ∈ [t²/6, t²/2]. The weighted excess is ≤ t²/2 + C_mask·t²/(2G) = 3t²/4 ≤ 5e. The detour ∫(1 − u/√(u²+t²)) ≤ ℓt²/2 = t²/200 ≤ e/10.
8. **Stack bounds** (`stack:bound`). Lower bound at v = 0: sending fibre indices L→A and M→T recovers the invertible ⊗R_ij, so f(0) ≥ n(ℓ log D + log m₋ + G log m₊) = u(0). Convexity of f with u ≥ f and u′(0) = 0 gives f(t) ≥ f(0), and u(t) − u(0) ≤ 5enB.
9. **Distinguished probe** (`stack:coupon`). Y_v is one restriction of (U′)^{⊗m}, so H(Y_v) ≤ mH₀ + m_*Δ₀ with m_*Δ₀ ≲ 4n e^{−900nB}(5eB + |MT|) ≤ 1. Σ_{i<i_*}h_i ≤ h/(Λ−1) = ζh/(64m_*), so m_*𝓛(U) < ζh/8. Totals: Σ n_v log F_v(E_v) ≤ ζh/8 + ζh/4 − ζh + ζh/8 = −ζh/2, and log⁺ sums ≤ (3 + ζ/2)h < 10h.
10. **Error ranks** (`activation:error`). The E-pattern quotient is common to all labels (rank ≤ (Db)^n e^{−λBu}). The E′ route sums over labels: N e^{−κBv} ≤ 2e^{−4JnB} since κβ = 10J. With 3^n patterns this gives log r_h ≤ n log(Db) − βλnB/4. Vertical: slices lie in ⊗_j span{F⁻_α, F⁺_{ij,δ}}, where the span depends on i, hence r_v ≤ N(m₋ + m₊)^n and t log r_v ≤ c₀nB. ℓβλ/4 = 25c₀. Restoring the indices costs n log b + Gn log d_V + mask and probe wires, exceeding P_id − ℓn log(Db) by Gn log(d_V/b) + |MT| log(r/d).
11. **Final count.** H_p(Y) − Z ≤ L_c + n(|MT| + s_A log C_dim) using H₀ ≤ P + |MT|n and P_id = P + s_A n log b. Copying the tag to L costs (e/10) log m, so H_p(Y_*) − Z ≥ −5enB + 0.9e log m ≥ 85enB. The 2m error terms give Z + L_c − c₀nB + e log m + w log 2 ≤ Z + L_c + (w + e) log 2. This yields 85eB ≤ L_c + |MT| + s_A log C_dim + (2w + e) log 2. Every constant on the right is fixed before B (C_mask, c₀, t, e, w, α₀).

### Round 6 continued: abc §13, §§14–17 and the explicit-choices appendix rebuilt (L4906–6662, L6662–7129), C, 2026-12-13

These are C's line-by-line rebuilds of the B1 specialization and of the off-route sections that C had only first-read. §§14–17 prove `thm:binary` and `thm:curves`, which the abc route does not use. No gap.

1. **Exceptional ranges** (`thm:scales`). For c ∈ 𝓘_j and c′ ∈ 𝓘_{j′} with j′ ≥ j + L: log c′/log c > 2^{j′−j−1} ≥ Λ. j ≥ j₀ gives log c ≥ 2^{j₀} log 2 ≥ H_min. Each residue class mod L has ≤ M − 1 exceptional indices ≥ j₀, giving ≤ j₀ + L(M − 1). With log Λ, log M ≤ k¹⁰ (natural log), L − 1 = 2k¹⁰ ≥ log₂Λ. (2k¹⁰+1)M ≤ e^{2k¹⁰} < 2^{3k¹⁰}. log₃D ≤ log(11 log k) ≤ 121 log s < 10¹²/η. The level η = ε/(1+ε) matches c ≥ rad^{1+ε} exactly.
2. **Specialization** (`thm:abc`). K_X + D on P¹ minus three points has degree 1. Reduction of [a:c] to 0, 1, ∞ is p | a, b, c, so the truncated count is log rad(abc), and h = log c. Tolerance ε/(1+ε) gives log c ≤ (1+ε) log rad + (1+ε)C, and 3^{⌈(1+ε)C⌉} ≥ e^{(1+ε)C}. For the exceptional set Z, the rational root theorem gives c | L. The least multiplier: for c > B_ε, eq:explicit at ε/2 (N = 1 + ⌈2/ε⌉, matching B_ε) gives c/rad^{1+ε} ≤ c^{−ε/(2+ε)} < 2^{−ε}, since c > 2^{⌈2+ε⌉}. So the maximum lies at c ≤ B_ε and the search is finite. The explicit threshold itself is V1 (Vojta App. A), so B1 stays conditional on V1.
3. **Appendix parameters** (`quant:choices`). Every inequality redone with s > 10¹² and ε⁻¹ ≤ s. ρ⁻¹ ≤ s³, γ⁻¹ = 4(s+4)·10⁴ ≤ s², a⁻¹ ≤ 4s⁵, β⁻¹ ≤ 4s⁸, κ = 10⁴β⁻¹ ≤ s¹⁰, λ⁻¹ = 128sW₀ ≤ 128s⁴, v < r₀(κ+1)/λ ≤ s¹⁶, s⁹⁶ ≤ L₋ ≤ L₊ ≤ s¹¹⁶. wit:recursion: δ_s = τT₀ = εs⁵/400 ≥ 1, so each step is ≤ 4(1 + A_j)A_j ≤ 8A_j², giving Z_bad = (8T₀)^{2^s}.
4. **Transport threshold.** (√r₀ − 1)⁻¹ ≈ 16s ≤ 24s. The bracket is ≤ exp(2s² + O(s)) ≤ exp(4s²), and 4s² ≤ L_*/(64s) since L_* ≥ s⁹⁶. c′(r₀ − 1)L_* ≥ L_*/(256s²) ≥ log 2 makes each geometric sum at most twice its first term. C_s ≤ 90·4s²·e^{2s}·24s ≤ exp(s²).
5. **Stack and activation tests.** e ≥ t²/6 ≥ s⁻⁶⁴/6 ≥ s⁻⁶⁵. L_c = 1 + w log(3/(2^{α₀}−1)) ≤ s¹⁹. m_*Δ₀ ≤ 24nB e^{−900nB} < 1. The coefficients βλ/4, 19c₀, 85e are ≥ s⁻⁶⁵, so with B = s¹⁰⁰ they beat left sides ≤ s²² (G log C_dim ≤ 2s²⁰).
6. **Digits and list length.** C_tot ≤ C(L₊)(L₊ + 20r₀) gives log C_tot ≤ s¹¹⁷ < log k = s¹²⁰ log 2. F ≤ k², log A₀ ≤ k³, n = Q²k³ ≤ 4k⁷ with n ≥ log A₀. rational:H: U₀ log(k+1) ≤ s¹²² ≪ k, so the left side ≤ 3k ≤ εk². assembly:initial needs ≤ max(2 log k, s¹¹⁶) ≤ k ≤ H₁/k. From assembly:separation, log N ≤ 1000nB + log 2 and log Λ ≤ 100nB + log(129/ζ), both ≤ k⁹. M = (k+1)^{3E}(N + Z_bad) (rational selection, L1483) gives log M ≤ 2k⁹. The integer thresholds 2^{4k⁹} dominate both and have log < k¹⁰. The later choices (q, T, p → ∞) are non-effective but come after the list, so the count stays effective.
7. **Field change and boxes** (§14). moving:weights: Σf_P = b − Σ(e_P − 1)f_P, and the loss is ≤ ν_L of the relative different = δ_L − δ_K. Primitive element: the product of pair-separating linear forms has degree ≤ C(d,2) per variable, so it is nonzero on the grid. Root height ≤ h(F) + log r. moving:boxes: log volume − log(2^{d₀}·covol) = r₁ log 2 + r₂ log 2π > 0. Mean error = ν((g)I⁻¹) ∈ [0, δ/2 + log 2]. Individual lower bound via n_v ≥ 1/d₀. Normalizing the point: Σ n_v t_v = −ν((x₀,x₁)).
8. **Linear factors.** δ₁₂L_j = δ_{j2}L₁ + δ_{1j}L₂ (Cramer), so A_j = A₁ + u_jA₂ with distinct nonzero u_j. Adjugate: D_ij(x₀,x₁) ⊆ (A_i,A_j). At each infinite place at most one entry is small, giving Σ_jL′_j = (r−1)H + Σn_v m_v + o(H). Room (R − (r−2)H)/2 ≤ −ηH/2. Ideal factorization count: the a−1 extra remainder copies are covered by C(a,2) pairwise gcds. Targets satisfy Σ_e e·t_{jev} = x_{jv} with the right means. moving:balance and moving:norms follow, including the disc(α) and common-denominator rescalings of size o(H).
9. **Branch and selection.** A minimal Q-closed V containing infinitely many terms exists (Noetherian) and is irreducible. The monic equations hold on V, so z is a transcendence basis and B ≠ 0 off a proper closed set. A root of a nonzero Q(U, z) has height o(H) < h(A₁/A₂). Successive choice of rows avoids the zeros of finitely many nonzero functionals. Schur: J(amX)/a ≡ 1 mod each excluded prime, and a simple root mod p lifts by Hensel to a degree-one unramified place.
10. **Witt roots and auxiliary polynomial** (§15). Slot-h coefficient (∂f(y₀))^{p^h} (V^h[c]² lands in slot 2h). Monomial-count ratio ≤ ((M + C₀ + sa₀/T₀)/M)^{sa₀} ≤ 2, so conditions ≤ 2rb_alg ξ dim𝒱·L_z(MD₀) < unknowns. Nonvanishing: index ≥ τD₀ lies on a degree-L hypersurface, which meets ≤ q − 1 labels; v₀-rescaling is allowed. Θ = U + (u_j(z+Ξ) − u_j(z))Y has slot h of index ≥ p^h. (e+s−1)(τ+ρ) ≤ εe.
11. **Taylor lifts and elimination.** Trees: vertices without increment have ≥ 2 children, so there are ≤ 2l − 1 vertices and D_i^{2l−1} clears. μ_jD bound: X-degree ≥ (½ − ε − ρ)D with weight k_j, the rest k_*. Frobenius change of basis: det = V(y^P)/V(y) = ∏(y_j − y_i)^{P−1} = disc^{(P−1)/2} for odd p, unit after inverting B. Matching lifts: (w − t)^K vanishes on the jets for |K| > 2J₀ since J₀ + 1 > ρT, and uniqueness with constant term ȳ^P = ȳ in F_p. In the degree bookkeeping, the Σ(b_e − b′_e)l_{je} terms (which grow with k) cancel exactly against |I′|, leaving C₂T fixed before k.
12. **Local minimum** (§16). L^row_j ≥ J₀ since Σb′_e l ≤ Tk_j/2 and μ_j ≥ k_j. Q_j² | A_j^T gives the overlap ≤ ½Σν((A_j,A_{j′})) = o(H). Finite saving ≥ ½(ΣL′ − R) − r(3ε + 1/(2E))H. Infinite: μ_jH/k = (H+M_j)/2 + (ε+ρ)(H−M_j), and the e = E term removes (½ − 1/(2E) − 3ε)(M_j − x_{jv}). Σ_v n_v(M_{j(v)} − x_{j(v)v}) ≤ Σ_j(M_j − L′_j) ≤ rH. Total (R − (r−2)H)/2 + (ε + ρ + 6rε + r/E)H, error < 8η/1000·H, so the final ≤ −5ηH/16 < −ζH.
13. **Curves** (§17). Riemann–Hurwitz: #T = Nr − (2g − 2 + 2N), (r−2) − #U/N = (2g−2+#D)/N, so r ≥ 3. curves:minor via the product formula on one nonzero minor. Monomial count N(k+1) − N(N−1)/2 > b#V for k = ⌈b#V/N⌉ + N. Local order ≥ b·m_w − d_w, so k/b ≤ #V/N + (N+1)/b. With b = ⌈2(N+1)/η⌉ the coefficient is ≥ (2g−2+#D)/N − η. On P¹ (N = 1) it gives back r − 2. Elimination lemma via bounded Buchberger trees (König) and z∏(x_j − Q_j) = 1.

### Round 6 continued: Vojta §§6–7 (auxiliary polynomials, gluing, probes, certificate; L2958–4275) and Appendix A (explicit tower bound; L7888–8227) rebuilt, C, 2026-12-13

This is C's line-by-line rebuild of the single-reader part of V1 that the explicit abc bound rests on. A has §§3–5 (`thm:obs`). No gap.

1. **Recording contacts** (§6.1). Off one minimizer every form value has log h_i + o(H) (adjugate, nonzero integer determinant), so S = Σ((d_i−1)h_i + l_i) + o(H). a = max(1, ⌊max v/E⌋) gives e_i < 2E and Σe_i ≥ 1. Rounding loss Σ(v_i − ae_i) + a − 1 < (r+1)a ≤ (r+1)Σv_i/E. Avoidance: rationals of height ≤ λH number ≤ 3e^{2λH}, so d·3^{N_d}e^{ηH/5} < e^{ηH/2} per degree; saturation handles all standard d. Rescaling by t_i ≤ e^{ηH} gives transcendence degree r + r = m and costs ≤ 2rη < c₀/4, so (aux:P1) is strict.
2. **Concentration count** (`aux:auxiliary`). Dirichlet(1,…,1) on a₀ = ms′ + 1 coordinates: E Z_i = Λu/a₀ = 1 and Var Z_i = (a₀Σj⁻² − u²)/((a₀+1)u²) < 2/u², recomputed from the second moments. Mesh ≤ s′/A, δ = ms′²/A, cell shift plus rescaling ≤ 2δ. Typical parts leave base exponents ≤ τD/(2m) at total degree ≤ (m + 3τ/4)D. Each of the boundedly many expressions costs ≤ γN₊(C₀D+1)^m conditions with C₀ = (2E+1)(m+1).
3. **G₀-order.** In (i) each variable has degree in [(1−τ)D, (1+mτ)D]. In (ii), slot j of G^{e}Y is homogeneous of G-degree ep^j, so the G-degree is ≥ (1−τ)d*D and the positive G-slots carry ≤ (1 + τ/(4m))D. This gives G₀-exponent ≥ (d* − 1 − ε/2)D since τd* + τ/(4m) < ε/2. The e-th root of the unit Y_{i₀} lifts for p > 2E. c = [G₀]^{2E+s} = (G − N)^{2E+s} with N^s = 0 is a multiple of every G^{e}, e ≤ 2E. Teichmüller scaling of slot j by G₀^{(2E+s)p^j} costs (2E+s)(2ms+1)P ≤ εD/2.
4. **Elimination** (`aux:elimination`). On the last two slots the length-two law gives 𝔇 = ∂_z − z^{p−1}∂_Y, and 𝔇^kY = −(p−1)!/(p−k)!·z^{p−k}, so 𝔇^pY = −(p−1)! = 1 (Wilson). The first-dependence argument for F, 𝔇F, …, 𝔇^dF (d < p) holds. The determinant has weighted degree ≤ (d+1)a_jP ≤ a_{j+1}P and costs dP/p in derivative weight. Frobenius decomposition: (U+Θ)_{ij}^p ≡ U_{ij}^p mod individual Θ^p, and the basis weight is m(P−1). Totals: weight P + m(P−1) + 2m(s−1)P ≤ 2msP, multipliers (J + Σa_j)P, deg B_el ≤ a_J.
5. **Transference** (`glue:transference`). Λ* = t⁻¹{b : b·a ∈ tZ}; ‖b‖ < e^{2cH} forces b·a = 0. λ_jλ*_{l+1−j} ≥ 1 and Minkowski II on both lattices give λ_lλ*₁ ≤ (2^l/vol B^l)² ≤ l^l. Reducing u mod t gives |w′| ≤ 1 + |x^β|.
6. **Divisibility on jets** (`glue:divisibility`). deg f_α ≤ (1+ε)AP·Σ(Kw_{x_j} + 2), with leading coefficient < D_d by (aux:saving). The Δ-differences vanish at labels, so slot j has index ≥ p^j and the truncation through weight P is exact on jets. U = z̄ + ξ₀^P is constant through weight P/2, so the Bézout identity (glue:bezout) holds on jets.
7. **Two representatives** (`glue:representatives`). Case f_α(z_*) ≠ 0: t(U)f_α ≡ m₀(U)L_α. Otherwise dV − m₀W ≡ Σ d u R_α f_α. Moving tC_αf_α ≡ m₀C_αL_α makes F_a − F_b ≡ 0, and F_a(z_*) = d·V(z̄_*) ≠ 0 by the row pairing. deg A_α ≤ KMP + O(P), since θ₀ is below KMP, positive θ-slots are bounded by energy, and digits are Witt-linear. So δ < min(c, δ′) works.
8. **Probes and saving** (§7.5). S₂ entries are divisible by m₀(z_*)^{T−3J} (at most j₀ factors lose their constant term). (d_a + 1/K − (1−3ρ)D₀)/(C+1) ≤ −Δ/(2(C+1)) < −ζ. Helper lifts: ĝ_ν ≡ 1 mod the earlier lifts gives pairwise coprime values prime to ℓ. Lifting x to multiples of (Πĝ)^{2E} keeps (glue:marks) integral; q̂_ν = q⁰_ν + (1 − ΣP_μq⁰_μ)c_ν satisfies Bézout exactly. Translation: dropped terms carry ℓ^{s(J+1−j₀)} with s(J+1−j₀) ≥ ρT/2 > b_sim.
9. **Pairing and amplification** (§7.6). (GS_{z,•})[α,R] = [u^R](V_αΩ_z), independent of the block, and u^α at the target. Φ_a − Φ_b = −Σ_{j>2ρT}, with index > jP/2 > ρTP. deg Φ_a ≤ KTP(D₀ − δ + 2ρC) ≤ Kd_aTP. Separation: deg_Z m ≤ CTP + f_lab(P−1) ≤ (C+1)TP. Taylor truncation |α| ≤ 2J is exact on jets since ξ₀^P has weight P and the u-cutoff is J. At most 2J of the m₀ factors move, giving h_b = m₀^{T−2J}. A prime of (2N!)² + 1 is > N and ≡ 1 mod 4.
10. **Appendix A, setup and gain.** R < H/(1+η) ≤ (1−1/N)H. Grouping: e ≤ 2E (j = 1 gives e = v < 2E; j ≥ 2 gives E ≤ v/j < 1.5E), at most 6E groups, loss < 2j ≤ 2v/E, total ≤ 6H/E. Scaling by μ ≤ e^{H/E} costs 2/E, giving Σ(e−1)w_g ≥ Σw_x + 1/N − 8/E and Σe·w_g ≤ S/H ≤ 3. D_d ≥ AΣw_x + A/N − 8A/E − 9εA − 3, and 8/E + 12ε = 1/(50N), so (tower:gain) holds with margin.
11. **Appendix A, scales.** s ≥ 2^{⌈10⁹N⌉}, T₀ = 2A ≥ s⁶. The other-variable degree is ≤ (1 + ε/2)AP, and translation loss (2E+s)(4s+1)P ≈ 4s²P ≪ εAP. The recursion gives 2u_k ≤ (4A)^{2^k}, and log₂log₂ of 2s(D_max + 2) ≈ 2s ≪ s². Scalar μ: a homogeneous part vanishing at (a₀,b₀) gives b₀ | lead and a₀ | const, so max(a₀,b₀) ≤ e^{4cH} < e^H/2, which is impossible. The excluded count e^{H/(2E) + L² log 3 + log L} < ½e^{H/E}, and |P(x)| ≤ l·e^{(2L+4c)H} < t rules out relations mod t. Rows: λ_l ≤ l^l·t·e^{−4cH} ≤ te^{−2cH}, so w_v ≤ M − c.
12. **Appendix A, degrees and thresholds.** deg m₀ ≤ KM + Σb(Kw_g + 2) ≤ KD₀ + 2L with Σb ≤ 12E²A < L. deg(A_αf_α) ≤ (K(D₀−1) + L³)P and deg(dV) ≤ (K(D₀ − L⁻¹⁰) + 2L + 2)P are both ≤ K(D₀ − L⁻²⁰)P. γ⁻¹ = 4·10⁴(L¹⁰⁰+4) ≤ L¹¹⁰, a⁻¹ = 4L³¹⁰, β⁻¹ = 16s²·4L³¹⁰ ≤ L³²⁰, C_dim ≤ L^{s⁵}. log₂B = 2^{s⁴} > 1000s¹⁰2^{s²} = log₂M_thr¹⁰⁰⁰. 2ρC = 2L⁻¹⁰⁰ < δ/2. The saving δ/2 − 3ρD₀ − 2/K ≥ L⁻²⁰/2 − 6L⁻¹⁹⁸ ≥ (L¹⁰⁰+1)L⁻²⁰⁰. log(r/d) ≤ log 2 + 4K² log K < K²⁰.
13. **Appendix A, helpers.** Interval length e^{−400X}H_obs(e^X − 1) ≫ (e^{1000X}+2) log 2 gives ≥ e^{1000X} primes by dyadic Bertrand. At most 3H/(e^{−400X}H_obs) ≤ 3e^{400X} divide some g_ν. Lifts D ↦ 2D + s over 6E steps stay ≤ 2^{6E}s < L. v_β costs ≤ (KL²+1)s + L⁴ ≤ K². (KC+1)K²⁰ ≤ K²³, so log D_ℓ ≤ K³⁰T log ℓ. K²⁰ < e^{9X} and K³⁰ < e^{249X} give the label and probe bounds e^{−390X}H_obs and e^{−150X}TH_obs.

### Round 6 continued: ZP `thm:period` core, §G (generating transverse filtrations), §F (measurement) and §L (active length) rebuilt (L3587–8649), C, 2026-12-13

C's line-by-line rebuild of the first half of the finite-precision comparison core. Much of §L imports T02 §§B–H; those imports were checked for the uniformity claims made here, not re-proved. No gap.

1. **Smooth sources** (§G1). Pole increment: on the quotient of pole orders m and m−1 the anticommutator of d with contraction by z∂_z is residue − m, invertible for residues in [0,1) and m > 0, so the meromorphic complex is reached. `lem:log-lattice`: in elementary-divisor bases e_i, t^{b_i}e_i the ∇_{t∂t} entry becomes t^{b_j−b_i}a_ij + b_iδ_ij (recomputed), giving integer residues and elementary modifications to nilpotent ones.
2. **Kummer system.** Betti–de Rham matrix [[1,0],[log u, θ]] in path/loop basis checked. X_u = {xy = (z−1)(z−u), z ≠ 0}: removing y = 0 (two lines z = 1, u) and then x = 0 leaves Gm × (Gm,{1,u}), so H²(X_u)(1) = L(u) by Künneth, recomputed.
3. **`thm:tangent`.** Sym^r of the Kummer limit with e_j ↦ e_{j+1}: in coker N_E, N_Hv⊗e_j + v⊗e_{j+1} = 0 gives [v⊗e_j] = [(−N_H)^jv⊗e_0]. For r ≥ rk H each tensor of Jordan blocks of sizes a ≤ r+1 contributes a cokernel dimensions, so H_∞(−r−1) ≅ Q(E)_sym. Leray edge for Y = family × X_u^r: only bidegree (1,q), q = d + 2r. Leading-term removal by ∇(u^{−m}(R − m)^{−1}c).
4. **`lem:principal`.** Gm adds (1,1), (P¹×P¹)∖Δ adds (2,1); copies 2(i′−j) − (d′−m) and (d′−m) − (i′−j) solve x + 2y = d′−m, x + y = i′−j. Blow-up residue: only l = c−1 in the projective bundle formula survives affine vanishing, giving H^{d′}(Z)(i′); surjectivity since H^{d′+2c} of the blow-up vanishes (fiber degrees ≤ 2c−2 on Z). W′ → V × Gm is an affine-space bundle, giving (d,i) = (d′+2c−1, i′+c) or (d′+2c, i′+c+1).
5. **`thm:seed`.** Checkpoint copies T ≅ P^p in a member Y of dimension 2p: conormal rank p+1 > p excludes singular points; c_p(N_{T/Y}) = [c(N_{T/Z})(1+kH)^{−1}]_p has leading term (−kH)^p, so self-intersection sign (−1)^p. Radon incidence fibers P^{n−2} and P^{n−1}, total shift 2(n−1). Seed differences: ∂ has equal components, so a sum-zero tuple in its image is (a,…,a) with qa = 0, a = 0. Dual tuple (−Σv_i, v_2, …) pairs to Σ⟨(r_i − r_1)ξ, v_i⟩.
6. **`lem:detection`.** n = d+1 even, so antipodal degree (−1)^{n+1} = −1. Vanishing cohomology shift n/2 − i − 1, giving h ≤ (d−1)/2 − i + c(L). With A = ιAπ (A² = 0): [A,[A,D]] = −2ιACAπ, and ACAu = λ(Cv)λ(u)v forces C = 0; the single commutator gives AD_Zu = D_HAu and a common scalar.
7. **`thm:generation`, `lem:seed-operators`, `lem:forcing`.** Graph flag ⊗ F: step j is F^j⊕F^j + {(u,au): u ∈ F^{j−1}}, so (x,y) lies in step k iff x ∈ F^{k−1} and y − ax ∈ F^k; hence [T,a] has loss ≤ m−1. a = log(1+u)/log(1+s) gives c for u = cs and a uniformizer for u = s². Binomial T(π^jv) = ΣC(j,k)π^{j−k}(Δ_π^kT)v checked. The p-fold scalar commutator of ∇^α has value α! on its multiset. Forcing via the graph flag P and specialization before projection checked.
8. **Metrics** (§G7). Subharmonicity: |∂_jH|² ≤ 4‖Ψ_jv‖²H gives |∇H|² ≤ HΔH, so log H is subharmonic. `lem:first-rate`: Ad(e(t))(y₁N₁) = N₁ from [Y_j,N₁] = −2δ_{j1}N₁; the rescaling y_j ↦ M^{r−j+1}y_j multiplies every t_j by M and (y₁N₁)^a by M^{ra}. `lem:cusp`: Σ_{p>p₀} dim(F^p ∩ W_m) = Σ_{a≤m}(a/2 − p₀)dim Gr_a by Hodge symmetry, so the dimensions cannot jump at standard part; primitive weight a, descendant j gets k^{a−2j}, matching the gauge. Gauge covolume k^{½Σm dim Gr_m} = k^{h(G)}.
9. **Sector bounds and spreading** (`lem:pgmetric`, `lem:generationspread`). Displacement e^{−D²}, lift depth O(D²) = o(k) at k = D³. Weight-preserving change: entry from grade m to m′ ≤ m scales by k^{(m′−m)/2} ≤ 1. For D = o(k), radius e^{−√(Dk)} gives lift depth o(k) and error e^{−√(Dk)+O(D)}, beyond every power of k. Arc displacement e^{−k^β+O(k^γ)} with γ < β.
10. **Measurement rules** (§F). Hodge gauge: 2h(G) = Σm dim Gr^W_m, so (flag-size) becomes (2/N)(bn + η(h(F) − h(G))) and the active unit test gives 2b + 2η. Marker: rank one, length k^w, size (2/N)(b − w). Loss inequalities, isogeny and metric reset (diagonal residue, frame (v_i,v_i),(0,v_i)) checked.
11. **Grid uniformity** (`lem:grid-uniform`). Heat inequalities 2Δ + √(2τJ₀) and J₀ + Δ²/(2τ) with J₀ = O(1/k), τ = o(kr) leave only the Δ terms. Slow nodes: o(r^{3/2})/(kr^{3/5}) = o(r/k). Fourth moments: E(Z−v)₊ + E(−Z−v)₊ = E(|Z|−v)₊ and ∫₀^∞12v²E(|Z|−v)₊dv = E|Z|⁴; chain bound m³ by the power mean; tail second moment ≤ C/v². Leakage O(ε′/ξ + ξ).
12. **Active length** (`lem:split`, `thm:activity`). |x| = |A∨tx| + |x_d| ≤ |x_a| + |x_d| ≤ |x|. {sv} − {s⌊v⌋} = s{v} exact. With |q−1| ≤ b = s/(4MB₁), |w| = |Mμ log q/(ks)| ≤ 1/(8k)·O(1) and exp(kzw) = q^{Jμ} for z = sJ/M. Unit-circle barrier cost O(MB₁k^{β+o(1)}/k) = O(k^{c+δ+β_*−1+o(1)}) = o(1). h(J₁) + h(V) ≤ h(J₁+V) + h(V). Total gain Tc log k, divide by Tr.
13. **Frames, bands, markers** (§§L4–L5). Each coordinate step adds η/N (active) or (1−η)/N (dormant) per orientation, giving (pad-flag-length). h∗(g∗x) = (hg)∗x since A ∨ s^lhA = A. Dormant stability: t^{ε/2}K ≤ A by the kernel formula. Active stability: e^{(C₁−C₀)k}. Covolume term 2log|det D|/(Nr) = −2log covol/(Nr). `lem:marker-count`: H cells between Me^{−O(d)} and M, E/H cells ≥ V₀e^{−O(d)}/M, so H(P₂) ≤ log(|E|/V₀) + O(d); cosize log M/ρ; marker test gives M = 1.
14. **Seed profile and extraction** (§L6). Two-hole energy o(kr) raw, factor 2/(T²k²r), gives o(1/k); mean change squared ≤ C log(a/ρ₀)·E = O(k)·o(1/k) = o(1). Extraction: N₀ lowers weight, so 2h(F̃_E) = Σm dim Gr_m and the size is 2b dim E.
15. **Disk and deduction** (§§L7–L8). Derivative k^{O(1)}e^{−S/2+o(S)} = o(1); e^{−S/2}/2 ≥ e^{−4S/5}; q = e^{−ck} makes q·Lip and √(log(2/q)J) infinitesimal. Packet bounds: conditional mean depth O(k^α) on a packet of mass ≥ δ, so the discarded fraction is O(k^{α−γ}) and the mass stays ≥ δ/2; the lifted height bound holds at α′ > α. Dormant motion e^{−S+O(k^γ)} ≤ t^{1/2} since γ < β. Interval constraints β₋ > max(γ, 7/10, (1+α)/2) consistent with the availability interval.

### Round 6 continued: ZP `thm:period` core, §T (selection and concentration), §B (conjugates on sheets), §M (orbits and Hodge tensors), §J (rank of comparison) and §listing rebuilt (L8649–13307), C, 2026-12-13

C's line-by-line rebuild of the second half of the finite-precision comparison core and the effective listing. With the previous entry, the whole proof of `thm:period` and Proposition `listing` has now been rebuilt by C. Imports from T02 and T03 (window volume limit, bridge inequality A.12, Lindel–Popescu, Ikoma's numerical criterion, Szachniewicz approximation) were checked for the hypotheses and uniformity used here, not re-proved. No gap.

1. **Ray comparison and recovery** (§§T1–T4). Busemann lower bound via 2u√L_Q·d ≤ d² + u²L_Q; separation 2∫₀^T(T−h)L_Q dh = T²L_Q; geodesic-mean removal d/√M and borrow 2U_*√(m log 2/ρ) = o(1). U_c has determinant one and is diag(L, L⁻¹) when L₋ = L₊⁻¹ (multiplied out). |GL_d(Z/2^ν)| = 2^{d²(ν−1)}|GL_d(F₂)|. Root fixed point Lipschitz M²a < 1 for a < M⁻⁴. Binomial loss ≤ 2l log|e|_v⁻¹ from ord_p(l!) ≤ l/(p−1). Gate leak (λ/2)log(1 + e^{4M/λ}t²) ≤ (2M + λ log t)₊ + (λ/2)log 2. §T4: a² = J²L₋ + (J+T)²L₊ and D₀² = T²L₊ + 2JTL₊ + J²(L₋+L₊) = a²; diagonal ≥ 2a² by retained-bit independence; leak O(ε′/η + η). Tail inequality F_Pv(s) ≤ F_Po((1−γ)s) + F_ov(γs); recovery convexity with t = 1/Z cancels the (Z−1)²/Z terms, giving d(P,X)² ≤ t²a²; chain T_b ≤ pΣT_{b/p}.
2. **Windows** (§T5). P ≍ H₀k/(θS); u₁ = S/5 − log 2, u₂ = C′k − 4S/5 − log 2; error √2(2b + √((4L+b)(b+8Lf))); mesh clipping max_x min(ux, ξ − (1−u)x) = uξ; `lem:windowcomparison` constant (4√2+2)ε; ½d²_test = a² − 2aC_X(−a) + 2∫C_X. In `prop:windowconcentration`: convolution offset (1−e⁻¹)⁻¹(1−e^{−1/e})⁻¹; (eq:winpenalty) divided by S using Ck ≥ S; the Poisson kernel on radii ratio e⁻¹ is bounded below by (e−1)/(e+1), squared for two variables; dimension recovery loss O(λ²log d₀/g) with g = √ρ; Markov step: mean error O(k^α/S), times P/τ = O(k/(τS)), probability O(k^{1+α}/(τS²)), which vanishes since 1 + α − 2β₋ < 0 (with the §J choices α = 1 − 8λ, β₋ > 1 − 2λ this is −4λ).
3. **Simultaneous selection** (§T6). Countable saturation over a countable family of test groups; every tail union of success events has limit probability ≥ 1/2, so by continuity from above infinitely many successes have probability ≥ 1/2; final comparison 2(4√2+2)ε + o(1), then standard parts and reading time → ∞.
4. **Packet obstruction** (`lem:packet-obstruction`). Factor passage: average L per degree ≥ k^{1−o(1)}, max O(H), so heavy factors have weight ≥ k^{−o(1)}. Resultant J = Res(P, ∂P) of degree ≤ 2m², height ≤ m²u^{o(1)}; translated coefficient bound −L + jH by Cauchy on the e^{−H} polydisk; the first q₀ = ⌊L/(8rH)⌋ Sylvester rows have entries ≤ e^{−L/2} (index ≤ q₀ + 1, derivative factor ≤ m), each permutation term picks one entry per row, so log‖J‖_b ≤ −q₀L/2 + O(m²u^{g+o(1)}); q₀L ≫ L²/H ≥ m²k^{1−o(1)} beats u^{g+o(1)} since κ > g. Induction on r closes.
5. **Fine packets** (`lem:fine-packet`). r = 0: one embedding per sheet, mass 1/(2e), need ε < κ(1−ε). Non-pseudo-effectivity: a section of j(2P₀ + [2 + u^{ξ′} − k^{1−ξ′}f]) of sup norm ≤ 1 has log|P| ≤ j log(1+|x|²) + j(2 + u^{ξ′} − k^{1−ξ′}f), so h(P) ≤ mu^{ξ′} and L(P) ≥ (1−o(1))mk^{1−ξ′}/2 with m = 2j, contradicting the obstruction at ξ > ξ′. Bigness of P₀ + [2]: forms with |coeff| ≤ e^m have FS sup norm ≤ 1 for large m, log count ≍ m^{r+1}/r!. Ikoma gives I_L(π*𝓗) < 0, i.e. M + u^{ξ′} < k^{1−ξ′}ρ. Sheet test: I_{v*L}([f_S]) = (2/(2e))∫ψ > ρ/(3e) (numerator doubled by two copies, denominator by degree 2e); approximation to ρ/(12e) gives 2δ_S ≥ h_{[f_S]} > ρ/(4e) since 0 ≤ f_S ≤ 1; final e k^{1−ε}δ_S > (1/8)k^{ξ′−ε}(M + u^{ξ′}) ≥ h(A) + u^ε.
6. **Returns** (§B2). Fine: composite degree b·[E:K]·deg = b u^{o(1)}, h(p) ≤ u^{o(1)}h(A) + u^{o(1)}, absorbed by lowering ε. Coarse: Fubini–Study height (1/2)Σ_j Σ_{l≤j}1/l, since t = |x₀|²/‖x‖² is Beta(1, j) with density j(1−t)^{j−1} and E[−log t] = H_j, plus 2r from the r metric changes by multilinearity ([2] terms of order ≥ 2 vanish). Transport (§B-transport): cover degree = orbit size; adjoined fields scale packet and total equally; the dyadic band identification 2^{−q−j}Λ′/2^{−q}Λ′ ≅ Λ′/2^jΛ′ checked.
7. **Orbit estimate** (`prop:orbit`, `lem:orbit-density`). Smith form: log₂|Δ_*| = mc + Σmin(l_i, m) ≤ nj + m dim D with dim D ≤ c, so c = dim D and Σl_i = o(m), index u^{o(1)}. Initial D = e^⊥ with j = ord₂(content) = o(m); minimality loses o(m) at each of ≤ n steps. Orbit of R = D[l+s] has ≤ 2^{n²s} elements (lifts of a basis from depth l); mass ≥ k^{−n²τ−o(1)} with τ < 1/(2n²) fits α = 1/2. At gR the off-diagonal entry of valuation exactly l maps 2^{−l−s}Λ_D onto 2^{−s}Z/Z, giving hot size 2τ into a cold band; at R the character bound u^ε = k^{ε/ν} exceeds k^{w−A+ε′} when ν(w−A) < ε.
8. **Qualitative comparison** (`thm:qualMT`). For g = 1 + 4C, (g² − 1)v = 2(1+2C)(g−1)v with 1+2C a unit, so each squaring raises the valuation by exactly one (needs the level-4 convention, which is imposed). Purity: a fixed nonzero vector in Gr^W_m has Frobenius eigenvalue 1, forcing m = 0. Polynomial row action (gp_v)(X) = p_v(Xg) = p_{gv}(X); Chevalley determinant line has stabilizer exactly H; reverse inclusion via the detector and SGA1 exact sequence.
9. **Short tensors and comparison at a low point** (`prop:small-tensors`, `thm:low-comparison`). Gram matrix of the pulled-back polarization: nonzero determinant ≥ 1/denominator, so transported coordinates stay polynomial. Transcendental separation: approximants at N and N+1 lie within 2e^{−N⁴} but distinct ones are ≥ e^{−O(N³)} apart (Liouville in the compositum), so they coincide and would equal z. Test: the row ℓ(w) − ys at (c(v), 1) is z − y, so 0 at +z and 2z at −z; y ↦ y² has generic degree 2[E:K]; h(y) = h(y²)/2. Residue difference 2η₊ from active index 1 versus 0.
10. **Horizontal section** (`prop:extension`). A pole of order j > 0 would make the leading coefficient an eigenvector of the nilpotent residue with eigenvalue j. deg Z = m^{dim X}deg X̄ by the projection formula; Bézout on a curve section bounds the vanishing order by Δ².
11. **Mean jet order** (§J3). codim F_Q^j ≤ C(j−1+r₀, r₀); hockey stick Σ_{j≤n} = C(n+r₀, r₀+1) ≤ C(n+h−1, h) for r₀ ≤ h−1. Top chain piece has order 2^{tq}/I, and the size lower bound collapses exactly to 2Bq − 4Cd₀q + 2λh(F_Q) + 2log I/log k (recomputed). Combined with q(2B + 4Cd₀) above: λh(F_Q) + log I/log k ≤ 4Cd₀q. Orbit degree 2^{mq²} ≤ k^{τq²} < k^λ. Final contradiction: C(Ad₀+h−1, h)/C(d₀+h, h) ≤ A^h termwise (h−1−i ≤ A(h−i)), while (A − 4C/λ)d₀ → ∞.
12. **Budgets** (§§J1, J6). From the fine return with cover degree ≤ k^λ and κλ < ε: H ≤ k^{1−ε+λ}δ ≤ k^{1−20λ}δ by 21λ < ε. α = 1 − 8λ, β₋ > 1 − 2λ > max(7/10, (1+α)/2) by λ < 1/30. Calls: O(k^{2λ}H) = O(δk^{1−18λ}) < (δ/2)k^{1−8λ}. Minor discard: mean |log|ιz|| ≤ 2h(z) = O(k^λH), Markov at k^{1−4λ}, packet fraction O(k^{−15λ}).
13. **Integer cuts and Kummer powers** (§§J4–J5). Product of conjugates of the normalized equation: each other conjugate is nonzero on the sheet, so the differential is a nonzero multiple. Relation line y·2^{−e}ΠT_i^{−v_i} = 1 with loop coefficient O(1 + |e| + Σ|v_i|) and unimodular change of basis; s = log(y/μ(T)) with ∂_ys = 1/y, so multiples of s span (s) and projection gives exactly f′ = μf in R_j. Depth: |log|μ(T(b))|| ≪ k^{g/κ+λ+o(1)} + k^λ, controlled since g/κ < 1 − 30λ.
14. **Clifford layers** (`lem:jet-clifford`, `lem:circuit`). 𝒟L_i𝒟⁻¹ = μ_iL_i on the subset basis, and R_iL_{i′} + L_{i′}R_i = δ_{ii′}I give R𝒟L𝒟⁻¹ + 𝒟L𝒟⁻¹R = Σε_iμ_i I = P_l I (recomputed); ‖L‖, ‖R‖ ≤ r. Forward substitution y₂ = M₂CM₁Af + M₂Cb₁ + b₂ leaves the final test as N orthogonal copies; no inverse bound depends on N.
15. **Listing** (§listing). Neumann tail after order m is ≤ 2b^{m+1}/(m+1)! once m + 2 ≥ 2b. Vanishing decision: |approx| < 2^{−n−2} if zero, > 3·2^{−n−2} otherwise, threshold 2^{−n−1}. Chow test (fwᵀ − wfᵀ)y = f when wᵀy = 1 and fᵀy = 0. Habegger–Pila enlargement argument and the special-closure stop dim Y = a(Y) = a(A) checked.

### Round 6 continued: LP Part III applications rebuilt (§§14–17, L5325–7480), C, 2026-12-13

C's line-by-line rebuild of the applications part of the Leopoldt and Gross–Kuz'min paper. Everything here is a deduction from `thm:padic-logarithms`, `cor:complex` and `thm:regulator-ranks` plus cited classical inputs (DKV Gross–Stark formula, Charollois–Dasgupta and Wiles/Snaith/Spiess lower bounds, Serre's Brauer variant, Calegari–Mazur Lemma A.5, Chebotarev, Jacobi complementary minors), which were checked for the hypotheses used, not re-proved. No gap.

1. **Four exponentials and zero blocks.** L₁₁L₂₂ − L₁₂L₂₁ ≡ 0 with L₁₁, L₁₂ nonproportional (else y₂ = cy₁) forces L₁₁ | L₂₁ and x₂ = cx₁. Zero block: on the line M(a + t(X − a)) = (1−t)M(a) + tM(X) with M(a) = I_r ⊕ 0, every term of the bordered (r+1)-minor that avoids the new corner entry carries t², so the t-coefficient is exactly that entry (recomputed). Strong version: the last row of the row change and last column of the column change give (Σa_ix_i)(Σb_jy_j) = 0.
2. **Independence over B_p and the variation τ_t.** Relation over B_p reduces to a rational relation among L(a_i), L(b_j); ker L and the B_p generators have constant valuation vectors, so the a-coefficients vanish. τ_t: L(a) ↦ L(a) + tχ_p(a) kills ker L (constant valuations), so it is well defined on Sym(𝒱 ⊗ Q̄) and injective on fractions by t = 0.
3. **Cofactors** (`cor:cofactor`). Valuation formula Σ_{σ→v}χ_p(σu) = f_v ord_v u − (d_v/n)Σf_w ord_w u recomputed (each of d_v valuations is ord_v/e_v); column f_wh_w(e_w − d/n) is the projection of e_w along d onto the sum-zero hyperplane since Σd_v = n; omitting column w₀ leaves independent columns because d_{w₀} ≠ 0, and deleting a row is an isomorphism on the hyperplane, so the t^{g−1} coefficient is nonzero.
4. **Gross's order of vanishing** (`cor:gross:order`). o: U → X is an isomorphism (class group finite; c acts trivially on ordinary units ⊗ C_p, by −1 on U). λ surjective: c acts on X by −1 and preserves Σx_w, so Σx_w = 0, then Leopoldt/Gross–Kuz'min for H and equivariant projection. τ_t(λo⁻¹) = λo⁻¹ − t·diag(f_w)|_X because Σf_w ord_w is Galois-invariant and dies on the nontrivial eigenspace; degree exactly r. Brauer step: χ_iω^n has parity (−1)^{1−n}, which is exactly the nonvanishing parity at n < 0; removed Euler factors 1 − a(Nv)^{−n} ≠ 0; agreement at n = −p^j → 0 gives equality of germs. r is additive under induction by Frobenius reciprocity; numerator minus denominator degree in t is Σn_ir_i = r.
5. **Equivariant ranks** (`thm:ranks:general`, `cor:ranks:four`). λ_J equivariance and the local-norm average (each embedding counted |D ∩ g⁻¹Hg| times, [F_v:Q_p] distinct ones) checked. Hom_G(V, Q̄[G]) ≅ V^∨ and surjective D-averaging preserve genericity; Schur gives blocks id_ρ ⊗ X_ρ with jointly independent entries. Table: units min(a, d) = a and min(a, m); p-units min(d, a+m) and min(a+m, m) = m; corners equal #(H-orbits) − 1, recovering r₁ + r₂ − 1 and g − 1. S-units: trivial contributes min(1, |S| − 1).
6. **Strong Leopoldt** (`cor:ranks:strong`). dim(𝒰 ∩ Z) = dim U − rank(U → C_p[G]/Z); minors are polynomials over Q̄ (Z over Q̄), so a minor nonzero at an isomorphism onto Y is nonzero at the generic λ₁. Normal-basis change is right multiplication by a unit c of C_p[D], and right D-stable Z satisfies Zc = Z.
7. **Selected places** (`cor:ranks:partial`). Model φ(y) = ΣX_ωy_ω on Q[Ω]⁰ is generic (every functional extends), row φ(g⁻¹y) = ΣX_{g⁻¹ω}y_ω. Ray class sequence and the Gras formula Σd_v − r_T checked. Totally real: image of units is the whole sum-zero hyperplane (Leopoldt), so r_T = min(n − 1, Σ_T d_v); CM: rows over w restrict to rows of F⁺_v.
8. **Common section** (`thm:determinants:joint`). Valuation vectors of j(w_i) are w_i, so f∘j is generic over B_p by item 2; Hom_G(W, Q[G/D]) = End_G(W) as W has no trivial constituent; Δ_ρ independence by specializing each X_ρ to diag(x_ρ, 1, …, 1). Binomial relation ideal standard. Separate sections add a B_p-matrix, so the top homogeneous part in the X-entries is R_H; weighted top-degree argument closes. Real quadratic example: centered valuation (1/2, −1/2), R = 2v/h, change 2au/h ∈ B_p, recomputed.
9. **Artin L-functions** (`cor:determinants:subfields`). Interpolation proof: Chebotarev with distinct unramified primes, coefficient at ℓ₁⋯ℓ_a is Π traces, so Σc_iP((χ_i(g))_g) = 0 for every polynomial P, hence c_i = 0. Split case L_H = ζ_{E^H}/ζ_Q via orbit-sum Euler factors (1 − ℓ^{−fs})⁻¹. Exponent rank: ψ rational-valued, constant on generators of each cyclic H; induction on |H| gives φ(|H|)ψ(gen) = 0, so ψ = 0, then orthogonality.
10. **Archimedean regulators.** f_∞ injective on U^C (norm to the real subfield, real unit of modulus 1 is ±1), cor:complex gives genericity, Tate's R(ρ^∨, f) = 2^{dim ρ^C}δ_ρ off the totally real case. Iizuka–Konomi: for normal H the exponent is dim ρ on nontrivial constituents of Q[G/HC]; equal supports force H₁ to act trivially on Q[G/H₂C], so H₁ ⊆ H₂C, hence H₁C = H₂C; a shared constituent gives positive unit rank in the intersection.
11. **Leading term** (`cor:artin:coefficient`). On X: ν = E₀⁻¹o, λ_D = −D₀⁻¹λ, so d(V) = det(−D₀⁻¹λo⁻¹E₀) = (−1)^rΠ_{χ(v)=1}f_v⁻¹ det(λo⁻¹) since e/d = 1/f on split lines (recomputed). A(χ) = (−1)^rL(χ,0)Π_{χ(v)≠1}(1 − χ(v))Π_{χ(v)=1}f_v from ln Nv = f_v ln p; the product A·d is exactly the DKV coefficient. Extra Euler factor at v ∤ p: ω(Nv)^n(Nv)^{−n} = ⟨Nv⟩^{−n}, derivatives f_v ln q and f_v log_p q, regulator factors (−ln q)^h and (−log_p q)^h, same algebraic ratio (−f_v)^hΠ_{a≠1}(1 − a).
12. **Separate-lift cofactors** (`cor:determinants:cofactors`). adj(D·T_wP·K) = adj(K)·(det T_w)1q^t·adj(D); entry (w, r) is Π_{u≠w}(h_u/e_u)·q_rΠ_{v≠r}d_v·det T_w = Π_{u≠w}(h_u/e_u)(Πd_v/[F:Q])det T_w (recomputed).
13. **Completely split prime** (`thm:determinants:split`, `lem:determinants:matching`). P_gJ = JP_g = J, so X ∈ 𝒜₀ kills constants and det(X + tJ) = t·det′X with inverse Y + t⁻¹J; Jacobi gives det X_{I₁,I₂} = ±det′X·[z]det(Y + zJ)_{I₂^c,I₁^c}, and adding multiples of J only shifts z. Greedy matching is perfect by transitivity (a leftover cell contains some y_g whose edge was free when processed). For z·y_b^{c_b−1}Πy_g^{c_g} every earlier variable's edges are forced, and on the last c_b × c_b block the omitted y_b edge fixes the z cell, so all c_b terms share one permutation and the coefficient is ±c_b/n ≠ 0. D = 1 since D lies in the core of H; M_F = M·diag(h_w) + B with B over B_p, using MJ = 0.

### Round 6 continued: Vojta general Theorem A rebuilt off the explicit route (§2, §§8–16, Appendices B–C, L774–1259 and L4275–9147), C, 2026-12-13

Line by line, no gap. Items checked by recomputation:

1. §2 proof search: compactness plus saturation; reflection for the theory; finite-list property of candidates; k relatively algebraically closed in L (rational root theorem); generic witness has unlimited height; Lemma heights (i)–(iii) via Nullstellensatz identities; weights sum e_{u/w}c_u = c_w; product multidegree (d_i − 2).
2. §8 switch: Belyi reduction (at most l − 1 finite branch values, Riemann–Hurwitz cancels the extra weight); separated charts of degree ≤ d_i − 2; `lem:sw-root` (p-adic constant min |j!|^{1/j}, archimedean e^{1/2} − 1 < 1); `lem:sw-local` interpolants λ₀ = 4t/(1+t)², λ₁ = t²/(2−t)² and the affine chart identities; monic case: coefficient of W^j in G'(U+W) at most |G'(U)|R^{−j}, so |Y − G(α)| ≤ |G'(U)|R and |G'(U)P_j'/P_j| ≥ R^{−1}.
3. `prop:sw-generated`: CRT residue class with log M = O(H); the extra terms satisfy Σ −log|t − τ| ≥ log M − log t ≥ −ηH; product formula for Δ cancels s(S') − s(S).
4. `lem:rat-domination`: P'(f+T) = P'(f)Π(1 + T/(f−β)) gives |c_i|R^i ≤ C|P'(f)|R; implicit differentiation formula for d log f re-derived; Arnol'd relation d log s ∧ d log t = (d log s − d log t) ∧ d log(t − s) verified.
5. `prop:rat-small`: R_p = |a|_p^{−1}; stratum charts give |J|_p = R_p/|g|_p ≥ pR_p, cancelling the extra log p; `thm:rat` absolute map π*(K_Y+E) → K_Z+D ⊗ ∧^{a−b}Ω_{k₀/Q} nonzero by the rank count.
6. §9 `thm:slope`: deg G ≤ deg H from μ_max(P/H) < 0 and μ_min(H) ≥ 0; bracket F₀⊗F₀ → P^∨/F₀ vanishes by slopes (2μ_min(F₀) > 0 ≥ μ_max); α is movable (nonnegative on effective classes, BDPP); support inclusion g^{-1}E ⊂ ψ^{-1}B_J ∪ Supp V via the decomposable h-vector argument; height identity h_{det H} + h_V = h_{K_Y+E} and the count N^(1)(E,y) ≤ Σ_J N^(1)(B_j,b) + h_V + O(1).
7. §10 Euler vector: ∂ = (π/e)d/dπ preserves (π^e); tame base change π = ζρ^{e'/e} gives the same derivation; residue formula (1/e)Σ n_a res_a. Dual lattice Λ_p^∨ = {q : q(θ) ≡ 0 mod p}; shortest vector identity −log λ₁(Λ^∨) = h_{M₁} − N + O(1); transference.
8. `prop:tan-line`: single-contact places with j ∈ J have n_a = m d_{j,a} and are detected when Σn_a ≤ N < p; high-order contacts cost ≤ s h_E/N; blow-up rounds drop the total boundary order by ≥ 1 per round, so final crossings had initial order > M and cost ≤ s h_{Δ₀}/M. Lifting through conjugates: N = r! with Abhyankar and purity.
9. §11: image length ℓ_u = e_u − j and det Λ' = ϖ^{−ℓ}det Λ, so log(|a|/‖q‖) ≤ (ℓ/e_u)log p and n_u log p/e_u = log Nu/[F':Q]; Euler length ≤ q_w via the injective map R'/(π^{e−1})dπ → R'/p, dπ ↦ π/e; q_w ≤ a_w + 1_contact; Example `ex:det-saving` recomputed (½ log p saving; p^p saves a contact). `thm:proper-det`: 0 ≤ ℓ(W') − ℓ(W) ≤ ord_u V_l(g), giving E_Y ≤ E_X + h_V + O(1).
10. §12: V^i[a]V^j[b] = V^{i+j}[a^{p^j}b^{p^i}] and energy (i+j)p^{i+j}; Witt sum slot one; symbol formula y_j = Σ(∂y/∂x_a)^{p^j}x_{a,j} + Q_j.
11. §13: row-weight concentration via exponentials (−x − log(1−x) ≤ 2x² for |x| ≤ ½, Σb² ≤ Σ1/j², E|SZ|^a ≥ N^a E|Z|^a); mean RH_m/(nm+1) = dd'; Q_e = D₀H' + Σ(w_i − dd'D₀)L_i; h⁰−h¹ superadditive on short exact sequences; `prop:cq` gives h_K ≤ (2/d)h_H.
12. §14: inverse-series denominators d^{2ν−1}; scaling [u]^{ν(m+1)−l}[v]^ν clears them since (ν−1)m ≥ ν−1; coefficient u^{c(α)}v^{w(α)}D_ασ; projection-coordinate poles ((2j−1)r + δ)p^j ≤ 2(r+δ)jp^j; ε choice gives λ' > λ/2 = βt; norm degree e(2a+1)t; Frobenius embedding of symbols, BDPP specialization, Campana–Păun bigness and quotient theorem, slope bound βL·γ ≤ P·γ; family-minimality and exceptional-locus induction.
13. §§15–16: bigness of K_V + Δ − af*H; evaluation injectivity (≤ aM exceptional points, ≤ 2M coincidences); cyclotomic degree bound; E(Z_t,B_t) ⊆ E_* ∩ Z_t; Lemma `lem:vertical`.
14. Appendix B: Koszul twist loss Σp^j(u_j − v_j) + cΣ_{v_j>0}p^j ≤ (1+c)d; bidegrees ((aμ+1)D,(bμ−1)D) of P_ij; truncation keeps B^{(μ−2ρ)D}, derivative keeps (ℓ+3ρ)D; Q | [q]^s; index transfer (D/D₀)ind Ψ < ρD.
15. Appendix C: digit lengths l ≤ 1 + kh_•/h and ‖z‖ ≤ e^{2H/k}; L_T, r/d ≤ A₀; product formula Σ log|q_{α_v}| = −h; w-degree T(m_k − ℓd_q + ρ) = T((ℓ+1+δ)l_Y + (ℓ−1+δ)l_Z + ρ); archimedean and summed bounds giving −γh/2 = −ζH; product-jet identity V − w = ξ₀^P − u and the Q_K divisibility (ℓ+3ρ)T − 2J₀ = (ℓ+ρ)T; entries of G of degree ≤ (C₀+1+3ρ)D ≤ C_*D.

On trust: the cited outside results (Greb–Kebekus–Peternell, Campana–Păun, BDPP, ADK toroidalization, Hironaka/Kollár, Cassels transference, Stacks tags) and [W] Theorem 2.1 and Lemma 3.4, used as black boxes. With this, every section of the Vojta paper except §§3–5 (A's, with C's first pass only) has been rebuilt by C.

### Round 6 continued: Vojta §§3–5 rebuilt independently (obstruction, transport, adelic comparison, L1259–2958), C, 2026-12-13

Written before rereading A's notes on these sections. Line by line, no gap. Items checked by recomputation:

1. `thm:obs`: the saving identity Σ_v min_a log‖S_a‖_v = log(min_a‖S_a‖_∞ / lcm(g₁,g₂)).
2. Transport constants: total test weight (a + βL₀)nqP = 2anqP ≤ ρTP/2 < ρTP; C_*TP ≤ cnqP; substituted central slot h has Carnot degree sp^h, so MG_δ has degree ≤ (s² + sa)qP ≤ L₀qP; box count log#X_L ≤ W₀L + s²log 3 with W₀ = Σ_w (s+1−w)w = C(s+2,3); |y_*| ≤ e^{3H/k}, |y_i| ≤ exp(e^{−389X}H).
3. Taylor correction `tr:correct`: [U^hZ^u]f(j+t+U+Z) = C(h+u,u)[U^{h+u}]f(j+t+U); extra rank m b_s d_V, so leakage C_dim b_s/ν ≤ 8C_dim n e^{−9X} ≤ e^{−8X}; height terms 2ν log m! and b_s log ℓ.
4. Expansion: offset entries at step w give ξ_L = 3L₀(2U_s)^s e^{−13L/16} (exponent (w−1)r₀L − wL ≤ −7L/8 plus m ≤ 3L₀e^{L/16}); Σ√(L/L_end) ≤ (√r₀ − 1)^{−1}; path height C_s e^{L_*/32}qL_end.
5. Skeleton and buffer: central mismatch |y_*|/(2e^{sL_end}+1) ≤ e^{−(10s−3)H/k}; commutator [I+xE_ij, I+yE_jk] = I + xyE_ik multiplied out; word lengths l_w = 2l_{w−1} + 2 ≤ U_s; every repair shift divisible by ℓ, so the corrected blocks are ≡ I mod ℓ^{b_sim}.
6. Heights (`tr:cost-target`, `tr:cost-helpers`) and log D ≤ H under the threshold order.
7. `pr:transfer`: P_v(V_v) ≤ H(U), P_v(Y − V_v) ≤ H(Y) − θa, sum rule, then e^{−Δ/w} ≥ e^{−uz} − e^{−z} optimized at z = log(1/u)/(1−u) to give the entropy bound.
8. Numbers: Λ ≤ 4h + 5XH ≤ 5h; a ≥ ½e^{−410X}h; u ≤ 10e^{−102X}; m_*(H(U') − H(U)) ≤ 40(1+102X)e^{−X} < 1.
9. Geometry `pr:detours`: e_gap = ((|AL| − 1) + (|MT₀| − G₀))/2 ∈ [t²/6, t²/2]; first detour ≤ 3t²/4 ≤ 5e_gap; second ≤ λ_h t²/2 ≤ e_gap/10; 100e_gap ≤ c₀.
10. `pr:coupon`: weighted log norm of E_v at most (1/8 + 1/4 − 1 + 1/8)ζh = −σ₀h; positive sums ≤ (3 + ζ/2)h.
11. `pr:errors`: rank cut r_h via the split u ≥ βn/2 or Ne^{−κBv} ≤ 2e^{−4JX} (κβ/2 = 5J), 3^n patterns absorbed by log 4 < βλB/4; r_v ≤ N(m_− + m_+)^n so t log r_v ≤ c₀X/100; λ_hβλ/4 = 25c₀; insertion excess n(G₀ log C_dim + |MT₀|) < 19c₀X.
12. Position recovery: H_p(Y) ≤ Z + L_c + n(|MT₀| + s_A log C_dim); H_p(Y_*) ≥ Z + (9/10)e_gap log m − 5e_gap X ≥ Z + 85e_gap X; grouping into 2m error terms gives ≤ Z + L_c + (w + e_gap)log 2; contradiction with `pr:gap`.
13. `lem:thresholds`: c₀^{−1} ≤ R³, t^{−1} ≤ R⁵, e_gap^{−1} ≤ R^{11}, L_c ≤ R³, all B-conditions below R^{15}; C_s e^{L₊/32}/γ ≤ √k from k > 2^{B⁴}; H > 2^{X²} gives H > e^{10000X}.

On trust: [W] Lemmas 5.1, 5.2, 6.1–6.3, 7.1–7.4, Propositions 9.3, 9.4, 10.1, Corollary 10.3, Lemmas 11.1, 12.1, and the adelic comparison theorem (AC Thm A.1(1)–(3), itself two-reader). With this, C has rebuilt every section of the Vojta paper, so V1 now has two independent line-by-line readers on §§3–5 and C alone on the rest.

### Round 6 continued: PS second C pass, part 1: endgame, arc and digit coding, realization proof, parameters (L1996–2897, L10230–12201, L12991–13560), C, 2026-12-13

Rebuilt line by line (my earlier PS notes were a first pass; this is still one reader). No gap.

1. Endgame (§5). Witness elimination: dim Z_i = dim U + #T − r_i + #B − b_i for i ≤ R and Z_i = 0 for R < i ≤ R+d, so (endgame:count) becomes (endgame:witnesses) with |Z_0| = |D_B| − wΣb_i. |J| = S(V) since every dormant filtration on V has index sum Σ(R+|β|), giving Σ(2(J_band − m_β) + 2R + 2(1−η)|β|). The (endgame:JK) matching: |M| + |N_T| − |J∨J′| minus the kernel Z_0 × ker T leaves |J∩J′|.
2. `endgame:division`: the paired-rank inequality |B| − 2|O| ≥ |π_jB| − |O| (kernel contains O); (1,f) pairs at the arc have jet sum R, so both first projections (rank wR) fill the join. Quotient pairs: ordinary (t^j, mt^j) have first rank wD_t and second rank 0 at the common point (m = G^R kills jets below R at t_*); at the arc every pair lies in the graph of multiplication by j_i m, dimension i, so the guarded pair is already in the ordinary image. Correct.
3. `endgame:graph`: kernel of U_i → J_i(t) has dimension dim J_i(X) − 1; the join C ∨ B_t has rank ≥ w(D_X + D_t − R) from the common point, equal to the sum of the upper bounds, so C ∧ B_t = O exactly and im[I] ⊆ C. Correct.
4. `endgame:small`: S(V) − S(V_−) = 2(J_band − m_0) + 2ηR + 2(1−η)·(quotient index ∈ [R, R+d]) ≤ B + 2(1−η)d; with |K_C| ≤ |J| − wR this gives |e_!K| ≤ B + 2(1−η)d − wR. `endgame:large`: contact bound Σ_{i≤R} C_0 i^{h−1} ≤ C_0R^h.
5. `endgame:packet`: Newton basis Q_β is triangular for the componentwise order, determinant L^{s_kΣ|β|}∏β_r!, valuation o(log k), so the joint row map loses no length on each of the boundedly many digit intervals.
6. Final inequality recomputed from |J| = qB + 2(1−η−B_0)Σ|β| and mean |β| = hd/(h+1): wR ≤ 2(B_0h + 1 − η)d/(h+1) + wC_0R^h/binom(d+h,h). With d = ⌊R^{n/(n+1)}⌋, R^{h−1}h!/d^h = O(R^{−1/(n+1)}) for h ≤ n, and w ≥ 2η_*(s_+) is fixed before R. Contradiction.
7. Arc (§10): g_0(0) = (−p)^{m_0} from N(pu) = p^{m_0}; T^{Rm_0} ∈ pA since g_0 ≡ T^{m_0} mod p, so bounded digits exist; log terms have valuation ≥ mc_int − v_p(m) > 0. Finite-place slopes h_q = Σ_{m≤k²} v_q(m)log q/m, Σ_q h_q = O((log k)²) = o(k^a). D_v = R − 1 + max(1, D_W). Remainder B = U mod g_0^R is bounded by |f(x)|_p through the jet isomorphism; inverse of P costs (i+1)v_p(P(0)), linear against superlinear precision.
8. `digit:finite`: Euler derivative identity Θ^h[H(B^ℓ)](b_0) = ℓ^h Σ x^m(binom(Θ,m)Θ^hH)(b_0) with x = b_0^{ℓ−1} − 1; valuation h + m − v_ℓ(m!) ≥ r using v_ℓ(m!) ≤ (m−1)/(ℓ−1) and ℓ ≥ r+2 (the minimum over m ≥ ℓ is ℓ − 1 ≥ r+1). Denominators at q ∈ S: v_q(n/d) + v_q(d) = v_q(n). Degree induction D_n ≤ nL_0 + C_2(2n−1)log Z_0 closes (dD_{n/d} ≤ nL_0 + C_2(2n−2)log Z_0 for d ≥ 2). Remark `digit:necessity` (ℓ^r | U) checked. `digit:coding`: log M = O(k^{4a_+}log k); log|μ| ≤ −ik^s/2 because s ≥ 1 − 3a_+ > max(α + 10a_+, 5a_+); tail exp(−K_0k^s/3) with 4a_+ + s ≥ 1 + a_+.
9. `clocks:coding`: splitting Λ_d by v_q(l) (q^m > k); the determinant's least degree E_q = Σd_rq^r is attained only on the diagonal by the exchange argument, coefficient (−1)^m; a replaced column has order ≥ E_q because the remaining d's dominate (d_2, …, d_m) termwise, so c_j ∈ Z_q[[t]]. The factorization T = (q^At^{−Ad_1q}T)(t^{d_1q}/q)^A needs e ≥ Ad_1 + 1. A_1 = m⌈C⌉, A_{i+1} = mA_i (log_q k < m on the ranges), d_{i,j} = e_{i+1} + m − j, e_i = A_id_{i,1} + 1, b_min = e_1; CRT modulo q^{A_{i+1}} against log monomials in q^{−mA_i}Z_q. Sizes O(jk^{2ε_0}) and log D_k^cl ≤ C_1k^{ε_0}log k = O(k^σ) with 3ε_0 < σ. Corrected logarithm L_d − Λ_d ∈ (ξ_d − (1−t^d))^{R+1}. Tail of the clock expression ≤ exp(−c_*k^{1+a}/4) at |t| = r_k², since σ = a_−/4 < a.
10. §11: Taylor translation Σ τ^{−R−|β|}Mu(−z)^β∂^βP(ℓ)/β! = AP(ℓ − z/τ); guard size 2(J_band − m_g) + 2(η_aR + (1−η_a)D); guard effect τ^{−(D−|ν|)}τ^{−|ν|} = τ^{−D}; cap recovery above R (P_≥ has order ≥ i − R so unprescribed terms land in order ≥ i, and degree ≤ d < i loses nothing); simultaneous-frame criterion (least-norm preimages, triangular by grades, fixed number of grades). Logic of the realization assembly follows.
11. Parameters (App B): (1−γ/4)² > 1 − γ, (1−γ/4)(1+γ/8) < 1, 100a_+ = γ/16 < min(γ/4, γ/8); Common 1 exponent C′ε + (4a_+ − 1) + α + 6a_+ = α + 10a_+ + C′ε − 1 < 0 since 11γ/1600 < γ/4; minor bound α + 10a_+ < s needs α + 13a_+ < 1, true; arc ramp k^{6a_+ − s} ≤ k^{9a_+ − 1}; guard e_0(log k)^C/H_k → 0; leak terms k^{−20}R_*²/(λD_TayR_*) = k^{−11} and λk⁴D_Tay/R_* = k^{−5} with λD_Tay ≍ R_*k^{−9}; λ_pD_Tay/R_* = k^{a−9}; clock truncation k^{1+a} beats k^{1+σ}; digit truncation k^{4a_+ + s} ≥ k^{1+a_+}; bridge width β²log d_*/g_br = O(A√r_*), so O(A/k) after dividing by R_* = k√r_*; replica centering m(m−1)|Δc|²; the two phase sets of measure > 1/2 intersect.

On trust here: [Estimates] (Monodromy) §§5.1, 9–11, 14, Lemma 9.2, Prop 11.2, Thm 5.2; [Adelic] H4, H10; the cited p-adic and complex outside results. Still to rebuild in the second pass: §§6–9 (approximation and Kummer, cloud, comparison, seeds), §10 frames (L9535–10230), Appendix A.

### Round 6 continued: PS second C pass, part 2: approximation, Kummer translations, the cloud and its calculus, lengths of solutions (L2897–5958), C, 2026-12-13

Line by line, every estimate redone. No gap.

1. §6 root separation: with ε = 1/8 the scales satisfy 3ε < 1 − 2ε, so the separation radius beats the packet radius. Newton continuation needs M²R_0^{1/2} < 1, and the variation bound e^{−K}R_0^{−1/2} follows from the quadratic convergence step as written.
2. Resultant identity |l|^{m−1}∏|P′(β)| and the elimination through the characteristic polynomial in `approx:packets` (ii): checked.
3. `approx:ball`: the weight of {v_i ≥ L_0} is ≫ K^{−ξ}, the mean u is O(K^{2ξ}), and q = ⌊dL_0/(16sK)⌋ Sylvester rows give the −d²L_0²/(32sK) term. Recomputed.
4. Non-pseudo-effectivity (D·J^r) < 0 gives M + 2 < A_0ρ; sheet mass ν(Ω_K)/(ed_E); count bound 5/16 − 3/16 > 1/4, so c_0 = 1/(4d_0). The `approx:k` exponents close.
5. Kummer translations: M = T_{−χπc}S_χ = S_χT_{−πc} with (MP)(0) = χ^{−D}P(πc); πU_L ⊇ L^{b_k}det(B)Z_L^h; sampling density D_1 = [F_Y:Q]e/(c_0ρ) = k^{C′ε+o(1)}/ρ with C′ = n + 1; martingale L² bound (M_0p_0)^{−1/2}; and D_1(1 + h_b + log k) ≤ k^{α+C′ε+o(1)}. All checked.
6. §7 bridge lemma rederived: per match the archimedean increase is g log 2 − (θ/2)log 2, and at 2 the term g log cosh(θ log 2/g) sums to at most θ² log 2 · log D/(2g). Two-point width equals distance (√(2π)|x − y|E|N|/2), the distance formula Eξ² = 2∫(F_AC + F_CA), the archimedean error (θ/2)log 2 and the hub vertical shift o_h(1): checked.
7. Balanced switch gap O(g + λ_p² log D_0/g + λ_p), the repetition argument (expected loss o(j)/(j − 1)) and the signal speed (2/R_*²)(log|X|/2)k² = log|X|/r_*: recomputed. `lem:cloud-support` (support and splitting) read through.
8. Quotient readings and entropy: h_{x+s}(Q) = h_x(Q) − sL_Q follows from the shift formula and ℓ(r_Q(t)) = tL_Q.
9. `prop:cloud-calculus`. Shear bound: with γ(0) = x⊗(y − s) fixed by the shear, d(z, γ(0))² = s²L_Y and h_z(Y) − h_{γ(0)}(Y) = e_f − sL_Y, so the ray inequality gives d(S_f(x⊗y), x⊗y)² ≤ 2(u − l)e_f exactly. Grading construction: d(p_s, p_t)² ≤ Φ_t(p_s) − m_t ≤ m_s − m_t by the projection inequality and monotone Φ, so p_s converges; the two-sided comparison of d(F_s x, p_0)² gives 0 ≤ q_s − q ≤ (m_0 − m_s)/(2s), hence ℓ(x_Q) = −h_x(Q). Defect inequalities for composites, induced maps, flag independence and modularity from the valuation identity: checked.
10. Finite-time reading bound (eq. lengths-finite): the upper bound is CAT(0) convexity with t(T − t)L_S = (t/T)(1 − t/T)T²L_S, letting T → ∞; the lower bound is Lipschitz (h along the ray is −tL) plus AM–GM. Both verified.
11. `lem:lengths-linear` and `lem:lengths-columns`: |E| = |D| + |O| and m_E(A⊕0) = |D| − (|P| − |O|) from the witness formula; item 2 gives |D| + |Z| − |P∨Z| (matched size |E| + |Z| − |P∨Z| less the kernel O); isogeny inverse images, the pullback formula and the endgame kernel ker[B] ⊕ ker T: checked.
12. `prop:lengths-specialize`: the two opposite Busemann values at p are each at most those at infinity, their sum is ≥ 0 at p and 0 at infinity, so both agree and the state is on the parallel set; m_p(S) ≥ m_∞(S) follows from the sign in (lengths-restriction); d(y, Gy) ≤ 2d(x, y) for an isometry G fixing x. `cor:lengths-output`: m_E(0⊕B) = |O_0| from equal reading distances, then rank–nullity gives the input projection D. Checked.

On trust: the cited [Adelic] §§D3–D7 calculus and [Estimates] §§5.1, 10.2a (both rebuilt by C in earlier rounds); Appendix A (radix) is still to be rebuilt in this pass.

Still to rebuild in the second pass: §8 comparison (L5958–7886), §9 seeds (L7886–9535), §10 frames (L9535–10230), Appendix A.

### Round 6 continued: PS second C pass, part 3: comparison of solution lengths at two places (§8, L5958–7886), C, 2026-12-13

Line by line, every estimate redone. No gap.

1. Matched radii: with β = Aλ and radii exp(−S_j/A) the radial term is −λS·I at every parameter, so all embeddings share the target E_∞. For λ_p = k^aλ the matched radius of t is exp(−c_*), and T_* > c_* puts t_* inside the open disk. Guard term: D_i k^a/(k^a H_k) = D_i/H_k, small for D_2 = [E_0:Q] with H_k = k^{o(1)} but not for D_1, which is exactly why Common 2 needs independence. Checked.
2. Upper bound on the target: moving legs to (R_*, 0) costs (R_* + O((λk)²/R_*))(log d + O(1)) per copy, and with λ² log d = O(r_*) the error term is O(k²r_*/R_*) = O(R_*); rank d_*^l leaves −R_* log q + O(R_*). Pivot sector gives the matching lower bound, so E_h is nonincreasing and bounded, and the cutoff λΣS_j|I_j|/l = O(R_*) follows. Recomputed.
3. Excess (comparison-excess): with τ_j = −log|Z_j| − S_j/A, inside the cutoff βh_j|I_j|/l ≤ (Ah_j/S_j)·C_0R_* and βh_jm_j ≤ (Ah_j/S_j)λS_jm_j, so the excess is O(R_*(η_v + e^{−k})); goodness Ah_j/S_j < 1/2 leaves a third of the radial decay outside. Non-good mass ≤ 2Σn_vη_v = 2Aδ. Arc: h_t(I_t + lm_t) − (T_* − c_*)I_t ≤ (T_* − c_*)lm_t since h_t ≤ T_* − c_* and I_t + lm_t ≥ 0, costing λ_p(T_* − c_*)m_t = o(R_*) by (comparison-arc). Checked.
4. Bridge step: width g_br = A√r_*, error β² log d/g_br = Aλ² log d/√r_* = O(A√r_*), which is O(A/k) after division by R_* = k√r_*; μ_l/l ≤ E_h − E_{h′} + O(g_br). Checked.
5. `lem:recovery-max`: truncation at degree l² costs −cl² + O(l); Fourier nodes at infinity and Lagrange nodes of distinct residues at p (basis integral because node differences are units); grid size (l² + 1)^b gives the O(log(l + 1)) error; the generic-phase argument (product grid inside the ultrafilter sets) shows the iterated limit attains M(F). Checked.
6. Sheet averaging: T^{(D)} = ⊗_ζ T(ζz) averages V_h over Γ; balanced pivot counts give multiplicity (l!/∏n_i!)^D with log multiplicity /(Dl) → log q; pole vector Dm; comparison of maxima via the auxiliary A = 1 matched calculation at p gives E_∞^{(D)}/D ≥ E_∞ − O(R_*(k^{−1} + δ)). Checked.
7. Archimedean mean: Poisson kernel on radii ratio e^{−1} is bounded below by (1 − e^{−1})/(1 + e^{−1}) = (e − 1)/(e + 1); applying superharmonicity of L − W − λΣm_j log|Z_j| one variable at a time gives γ^b E_{T_0}(L − W) ≤ L − sup_{T_1} W + λΣm_j. Positive part from the pointwise upper bound turns the signed estimate into an absolute one. Checked.
8. Common wires: midpoint table (0,4u),(2u,0) → (u,2u) and (0,4u),(0,2u) → (0,3u) gives R(0,u) ⊗ R(3u,2u), each of width u. Slot dilution: placement j at fraction 1/j leaves each slot at fraction 1/m, total squared error d(O,F)²/m (and d(F,O)/√q in the realization proof). Checked.
9. Clipping and mesh: max_x min{ux, ξ − (1 − u)x} = uξ at x = ξ; chain increments split the threshold as s/j; clipping is nonexpansive with convex fixed set. Pivoting: the scalar minor is chosen before evaluation, the remaining blocks are rational multiples of V_{b_i}^{−1}V_b, and the determinant changes are o(R_*) by (comparison-det). Checked.
10. Signs in the arc case: only the stacked switch term uses the one-sided bound; the single-operand terms lose their final gate by a row change and become Common 1 seed rows. Convex order: E(ξ − s)_+ + s → Eξ as s → −∞ and reversing operands negates the mean, so the means agree; tail transfer ‖(|ξ_AE| − u)_+‖_2 ≤ ‖(|ξ_AC| − u)_+‖_2 + d_raw(C,E) by Minkowski. Checked.
11. `lem:limits-phase`: weak-* limits of cylinder probabilities; vanishing on {f_{B,D} = 0 for B ≥ N} by testing the indicator; mass ≥ c for infinitely many ones by continuity from above; a ν_ϑ-typical string has all prefixes of positive mass (countably many null cylinders), so each prefix is realized at arbitrarily large B. Checked.
12. `prop:limits-selection` and `prop:limits-realization`: failure bounds b/τ with b_∞ ≪ k^{−1} + δ and b_p ≪ k^{a−1} + k^aδ, Common 2 bound [E_0:Q]b_p/τ + o(1), second Markov step for the private angle, list growth with τ_k = 1/m; quotient readings via least representatives with at most 2^m borrow patterns and error 2U√(m log 2/r_*); slot-permutation argument for support (distance between slots ≤ twice the approximation error). Checked.

On trust: cited [Estimates] §§10.2d, 11, 13, 14 and [Adelic] §§A2, A9, B3, B5, B10, H2, H4c, H9, H10a and Thm A.1 (all rebuilt by C in earlier rounds).

Still to rebuild in the second pass: §9 seeds (L7886–9535), §10 frames (L9535–10230), Appendix A.

### Round 6 continued: PS second C pass, part 4: flags and Tate seeds, polylogarithmic extensions, Taylor transport, arithmetic frames, base-five appendix (§9 L7886–9535, §10 L9535–10230, App A L12203–12991), C, 2026-12-13

Line by line, every estimate redone. No gap.

1. §9 opening example: on C² the line Ce_1 meets span(e_1 + e^{−k^s}e_2) only in 0; with the same flag in all three slots the induced indices on the line are 0, 1, 1, so the size is 2J + 2(1 − η_s) = 2J + 2 − w against 2J + 2 after deleting the small entry. Checked.
2. `seeds:flags`: u_s < u_a gives I_s ≤ I_a and K_a ≤ K_s, so splitting at a and then restricting the s split gives the three factors [A,I_s] × [A,I_a∧K_s] × [A,K_a] with increments η_s, η_a − η_s, 1 − η_a summing to 1. Size formula 2Σ(J − m_i) + 2(η_s h(F_1) + …) with two real copies. Shear entries in moving coordinates acquire k^{m′−m} with m′ ≤ m for weight-respecting maps. Genericity: excluded exponents are the countably many discontinuities of a monotone length function. Checked.
3. `seeds:tate`: Legendre automorphism (x,y) ↦ (−x, iy) at w = 1 is valid (y² = x³ − x) and squares to inversion; Picard–Lefschetz transvections by 2 generate a Zariski-dense subgroup of SL_2. Characters: ξ = χψ and ξψ = χ^{−1} give ψ² = χ^{−2}, ξ² = 1, so the top line of Sym^{2h}(h) has χ^{−h} and the bottom χ^h, matching e_j(ζ^χ) = χ^{−j}e_j(ζ). Cusp slopes: v(binom(q,l)) ≥ −l log|e| − log|l!|; λm_cCk = O(R_*) since λD_* ≤ 2θ√r_*, giving δ contribution O((1 + log k)/k). Checked.
4. §9 polylog extension: degree count r − 1 + j − (r − D) = D + j − 1; `polylog:contact` (ord AP ≥ max(0, i − r), so replacing T_{<r}F by F costs order ≥ i); the telescoping derivative with f_r^{(r)} = m/(1 − m) and m/(1 − m)dℓ_m = −τ^{−1}d log(1 − m). Checked.
5. `polylog:monodromy`: the r = 1 increment of −τ^{−1}log(1 − m) is −1, integrating gives −(ℓ_m − b)^{r−1}/(r − 1)!, and the lifted output adds +(Z_m − b)^{r−1}/(r − 1)!. I recomputed all three covariance identities directly: T_{d′}G_{m,b}T_{d′}^{−1} = G_{m,b+a_md′}, S_χT_{d′}S_χ^{−1} = T_{χd′}, and S_χG_{m,b}S_χ^{−1} = G_{m,χb}^χ (factor χ^r from the input, χ^{−(r−1)} from the output). Transition rule C = S_χ^{−1}T_v = T_{χ^{−1}v}S_χ^{−1} and its composition law S_{χψ}^{−1}T_{v+χw}: checked.
6. `lem:energy-holes`: √X ≤ √H + √Y gives X ≤ 2H + 2Y; ordinary log steps cost O(k^{−2B_0}(k³ + k^{50})); extension steps cost O(k^{−50} + k^{−2B_0−2E+2q}(1 + k³ + k^{q+50})) with |P| ≤ k^q and H = k^{q+50}; endpoint depth from |v/a| ≥ 2^{1/l_m}. Checked.
7. Taylor transport: λD_* ≍ R_*k^{−9} makes the two leak terms k^{−11} and k^{−5}; det T_ab = (det F(b)/det F(a))^{D_*}(b/a)^{fD_*(D_*−1)/2} (diagonal a^i from u^i = a^i(1 + w)^i); re-expansion entries binom(j,i)((b − a)/a)^{j−i}(b/a)^i; principal part ρ^{j−D_*}a^{−j}V_j; leak conversion L/(fD_*√n_*) = (λ_0L/f)/(n_*λD_*) with λ_0 = λ√n_*. Tails: 4I_0 = d², chain bound I_h(v_0,v_s) ≤ sΣI_{h/s}, swap displacement √2 d(x,c), dilution d(x,c)/√m. Checked.
8. `lem:frames-coeff` (denominators over the roots of a monomial): d = 0 case v ≥ −ν_qw − v_q(w!) ≥ −2ν_qh/N; recursions c_h = (ζ^h − 1)^{−1}ΣR_ic_{h−i} and c_h = h^{−1}ΣD_ic_{h−i}; v_q(D_i) ≥ −ν_q; losses at multiples of N at most 3ν_qh/N; at i = Mw, v_q(w) = e the loss is q^e/φ(q^{ν_q}) on at most h/(Mq^e) indices, total ≤ 2ν_qh/N; induction gives 5d + 2. Checked.
9. `lem:frames-admissible`: Common 1 slope term k^{C′ε+a−s+o(1)}(1 + h_b + k^{6a_+} + log N)/ρ ≤ k^{α−1+10a_++C′ε+o(1)} using a ≤ a_+ and s ≥ 1 − 3a_+; offsets carry λD_*/R_* = k^{−9}, matched pole term O(k^{−8}), t-pole at p O(k^{a−9}); archimedean |m| bound needs α + 10a_+ < s, true since α + 13a_+ < 1. Checked.
10. `prop:frames-extension`: start perturbation O(k^{C′}e^{−C_deep k/2}) is inside the stability tolerance e^{−C_0k} once C_deep > 2C_0; output kernel preserved by |d(T̂S,R) − d(S,R)| ≤ d(T̂R,R), then `cor:lengths-output` and rank–nullity. Checked.
11. App A: Walsh valuations ±1/2 and binomial spread k^a log 2/(2√n_*), so base five is needed at p = 2; cut rank d^{a+r}·d^{3n+j−a}/d^{3n} = d^{j+r}; orthogonality removes the mask; Goursat with A_d simple (d ≥ 8) gives the full controlled product; hashing sizes 5^{⌊bR/log 5⌋} divide the alphabets since R + H(S′) ≤ H(S,S′); Valiant–Brebner loads E e^N ≤ exp(e − 1) and max load O(b + 1); Smith shifts bounded by h from 5^hg·5^hg^{−1} = 5^{2h}. Checked.
12. App A continued: theta grid avoids the half-lattice by 1/(6M) since 3 ∤ 2MN; digit Fourier factorization x(5c + e)/5^d ≡ ae/5 + be/5^d + bc/5^{d−1}; transversality with P(z) = 2z² − z (P(1/2 + iy) = −2y² + iy, P(0) = 0, P(1) = 1) and the equality argument from d(a,b)² + d(a,c)² ≤ d(b,c)²; `radix:torsor` with v_5 binom(1/5,j) ≥ −5j/4 so radius |25| suffices; adjugate gives 5^h ⊆ im A for the calibration. Checked.

On trust: cited [Estimates] §§5.2, 9.1–9.3, 10.1, 10.4, 11.1–11.7, Thm 5.2, 5.4, Prop 8.2, 11.2; [Adelic] §§C4–C12, D2–D9, E1–E15, F1–F20, G1–G11, H1–H13, Thm A.1, B.13, C.29; Schmid's limit theorem; Hain and Goncharov on the polylogarithm variation; Bosch on rigid analytic gluing (all [Estimates]/[Adelic] parts rebuilt by C in earlier rounds).

Still to rebuild in the second pass: §§2–4 (rank, equality, contact; L765–1996).

### Round 6 continued: PS second C pass, part 5: differential rank, equality and contact (§§2–4, L765–1996), C, 2026-12-13

Line by line, every estimate redone. No gap. With this part every section of PS (§§1–11, App A, App B) has had a second line-by-line C pass. PS stays one reader in PROOF_MAP: both passes are mine.

1. §2 basics: ω_k is additive in the vector and extends Q-linearly; t_k = dim T_k and ρ_k ≤ t_k. Checked.
2. `rank:trace`: m_j = ord of the norm of t, equal to [M : k_0(t)], and the residue of dTr(v) is 0, so one integral vector m (the orders at a place where the transcendental y_j has nonzero order) is killed by every constant relation at once. Checked.
3. `rank:minimal`: Σ dc_i ∧ ω_i = 0 forces dc_i in span ω; over k′ = k(c) the relation reads Σ c_i dy_i/y_i = d(Σ c_i u_i); the trace lemma plus rational independence makes y_i algebraic over k′, so T = span ω and t = ρ = n − 1. Checked.
4. `rank:formula` and the simple system: δ(V) ≥ −dim R(V) ≥ −dim R(U) with equality at D, and D lies in every minimizer; 2n − b polynomial equations plus b graph equations. Checked.
5. `rank:descent`: enlarged Jacobian determinant is J², then Nakayama, faithful flatness and local fields put a simple zero in a finite extension of Q_p. `rank:relative`: ρ_{k′}(U) = ρ_{k′}(U_0) + r and the tower bound on t; the sharpness example t, …, t^r is right. Checked.
6. §3 `prop:germ`: unimodular completion of the rational rows and the ideal of F^m − 1; `equality:derivation`; `equality:witness` (V ∩ B(U) and the restricted formula without the main theorem, appending z). Checked.
7. `equality:implicit`: the exponential derivation kills simple solutions; the (m + 1) + m equation Jacobian; countability via Hensel density. `equality:fixed`: contraction, and the Laurent identity forces a single q_i = 1. `equality:auxiliary`: r(a,z) = 2m, δ(z) = m, δ(z,a) = 0. Checked.
8. `cor:iterates`: the enlarged list (u, the algebraic rationally independent initial inputs, the first j generations) stays rationally independent, because a nonzero linear form in algebraically independent numbers is transcendental; the main theorem gives transcendence degree at least l + (j + 1)m, which is exactly the number of generators over Q̄. Induction closes. Checked.
9. Proof of `thm:geometry`: Z is affinoid (p^{−c} in the value group, v(pz_i) ≥ 1 + c, y_i^{−1} = y_i^{p−1}E(−pz_i)); the strict inequalities select the right p-th root since v(ζ − 1) = 1/(p − 1) = c for every nontrivial ζ, including ζ = −1 at p = 2, while v(E(z_i) − 1) > c. Empty-interior argument via completion and Krull intersection; Baire on the open piece gives a point with algebraic locus W; genericity puts W inside V ∩ (L × T_L). Nilradical comparison of the three germs, then s = dim W − r and s ≥ dim Y − r ≥ dim W − r = s, so Y = W. Base-change step (c′ > c rational, nonzero strict affinoid has a C_p-point; Noether normalization for the upper bound, persistent smooth chart for the lower) checked.
10. `thm:finite` and `uniform:consequences`: rank D forces r ≥ D, so s = 0 and each piece is a point; the D graph differentials span the cotangent space of the component, completed by 2n − D polynomial rows, and `rank:descent` applies. 2s ≤ s + r ≤ D; equality with V irreducible gives s = r, W = V ⊆ L × T_L, both of dimension 2r = D, so equal. Checked.
11. §4 `contact:reduction`: v_p(u_i) > 1/(p − 1) gives log_p y_i(x) = u_i; all y_i(x) algebraic would give transcendence degree n against `rank:minimal`, so some y_1(x) is transcendental and n ≥ 2. Simple zero from n − 1 graph equations plus n + 1 rational equations for W (codimension 2n − (n − 1)). Line exclusion: the θ_i are closed, contracting Σ da_i ∧ θ_i = 0 with ∂_s gives Σ (∂_s a_i)θ_i = 0, so every K-relation among the θ_i comes from constant ones; the trace lemma gives one integral m with m_j ≠ 0 for all of them; the maximal-minor row λ satisfies λΩ = 0, evaluation on ∂_s gives λβ = 0, so λ(X(s))m = 0 and at s = 0, m ∈ ker λ(x) = A_x, contradicting A_x ∩ Q^n = 0. Checked.
12. `contact:uniform`: Taylor coefficients of Φ_b and of the graph equation f_b are regular in b; Noetherianity gives D_0; the bad set misses the generic point because a point over the generic fibre embeds into C_p over x and would give a line excluded by item 11. Order on H is at most the order along the line. Jet count: C(R+h−1,h) − C(R−e+h−1,h) = Σ_{j=R−e}^{R−1} C(j+h−1,h−1) ≤ e·C(R+h−2,h−1), and C(R+h−2,h−1) = Π_{i=1}^{h−1}(R−1+i)/i ≤ R^{h−1} because (i − 1)(R − 1) ≥ 0, so C_0 = D_0 works. Multiplier injectivity: ord(gf) = ord g + e < R. Power change pulls Φ back to aΦ_b and preserves the motion condition and the order. The transfer paragraph (a rank condition on algebraic matrices, so it holds at every conjugate) checked.

On trust here: [P, Theorem 1.1] (weak p-adic Schanuel), [Complex] Prop 2.1 and Lemma 5.1 as adapted, the affinoid facts from Bosch §§2.2 and 3.1, and Ax. PS second C pass complete.

### Round 6 continued: ERH Appendix A, primes in short intervals (`cor:short`, L11475–11640), C, 2026-12-13

First read of the one part of the release no one had read. Line by line, every estimate redone. No gap. It is an application of `r:main` and nothing upstream uses it.

1. Mellin bound: W(u) = w((u − 1)/η) is supported on (1, 1 + η), so |M| ≪ η on −1/2 ≤ σ ≤ 2, and three integrations by parts in log u (each costing η^{−1} from the chain rule and gaining |s|^{−1}) give η(η|t|)^{−3}; together |M| ≪_w η(1 + η|t|)^{−3}. Checked.
2. Contour: the trivial character gives the residue x·M(1) = ηx∫w at s = 1 (−L′/L has residue +1 there); the strip zeros of the |U| primitive Hecke functions of L/B are those of ζ_L with multiplicity, each weight of modulus 1. Only s = 0 is crossed besides (gamma shifts 0 or 1 put the other trivial zeros at −1 or below), contributing ≪ n_L·|M(0)| ≪ n_L. Checked.
3. Zero sum: each zero within 1 of height t gives Re 1/(2 + it − ρ) ≥ 1/5 since 1 < 2 − β < 2; unit-interval counts ≪ H_L + n_L log(2 + |k|); log(2 + |k|) ≤ log(1/η) + log(2 + η|k|) because (2 + η|k|)/η ≥ 2 + |k| for η ≤ 1; Σ_k η(1 + η|k|)^{−3} and Σ_k η(1 + η|k|)^{−3} log(2 + η|k|) are O(1); n_L ≪ H_L by Minkowski. With Re ρ = 1/2 from `r:main`: Σ|x^ρ M(ρ)| ≪_w √x(H_L + n_L log(1/η)). Checked.
4. Line Re s = −1/2: Σ_χ log(D_B N f_χ) = log D_L by conductor–discriminant and Σ_χ [B:Q] = n_L, so the line contributes O_w(x^{−1/2}(H_L + n_L log(1/η))). Checked.
5. Prime powers: a prime of B of degree f above p contributes at most f log p per character at norm p^j, so the coefficient is at most |U|·Σ f_P·log p ≤ n_L log p; Chebyshev gives Σ_{j≥2} Σ_{p^j≤2x} log p ≪ √x + x^{1/3} log 2x; primes dividing D_L cost at most n_L log D_L. For x ≥ H_L² both are ≪ √x H_L since n_L ≪ H_L ≤ √x. Checked.
6. Small x (x < H_L²): at a prime with inertia I the character sum at the j-th power is |U/I|·1{a^j = gI} ≥ 0, so every coefficient of D is nonnegative; the deleted terms are bounded by the full sum with a fixed smooth majorant of |w|, which is ηx + O(√x(…)), and ηx ≤ x < √x H_L. Checked.
7. Lift count: the degree-one primes of B above a degree-one prime of F with Frobenius a are the cosets bU fixed by a, with Frobenius b^{−1}ab; the b with b^{−1}ab = g form one coset of the centralizer, a union of U-cosets since U = ⟨g⟩ ⊆ Z_G(g), so there are |Z_G(g)|/|U| of them when a ∈ C and none otherwise; times |U| gives |Z_G(g)|·1_C(a) = δ_C^{−1}·1_C(a). Checked.
8. Final count: with w ≥ 0, ∫w = 1, η = h/x, the error is at most h/2 for large absolute c, each prime contributes at most ‖w‖_∞ log 2x, so the count is ≥ δ_C h/(2‖w‖_∞ log 2x). For h = x, log(x/h) = 0 and the condition is x ≥ c²H_L². Note that the size condition with h ≤ x already forces x ≥ c²H_L², so the "in particular" never needs item 6; item 6 is only for the uniform first display. Checked.

On trust here: Lagarias–Odlyzko Lemma 5.4 and §§3, 7 (zero counting via the Hadamard product, conductor–discriminant), Neukirch ch. VII, Minkowski, Chebyshev.

### Round 7: C second read of A’s new single-reader checks, batch 1 (T0, T1, T3B, T3C, T3D; A commits 3b056b9..d44887e), C, 2026-12-13

A wrote these verdicts before reading C’s notes. C read each against the source and against its own rounds 1–6 rebuilds. Agreement on every item; no gap; no disagreement.

1. T0 (November interfaces, general local flattening, descriptors): agrees with C’s T0 node. Spot recomputations: `lem:sort-lift` min over a ≥ 4 of ⌊5a/4⌋/a is 8/7, at a = 7; `lem:slack-compaction` exponent 8 − 4 − 1 = 3; ATG `modular:subsec:compress-tasks` metadata exponent .002 − .25 + max(.10, .008) = −.148 < −.07; motif weights 4/3 + 4/3 + 1/9 = 25/9. A’s scope note stands: all-dimensional flat existence is not re-proved (T1c for d > 2 stays C only and is unused downstream).
2. T1 (assembly): agrees with C’s round 6 rebuild. Checked A’s item 5 against ATG L2324–2331: with p_Z = 1 − p_L − p_G, d/dp_L[h(p)/p_Z]·p_Z² = −(1 − p_G)log₂ p_L − p_G log₂ p_G ≥ 0 (sign verified by direct differentiation), and b ≤ h(p) ≤ log₂ 3 < 2 justifies the two P₀ copies. Item 6: R log(t + 1)/t = O(R^{−2} log R) at t = R³. A did not re-prove the boundary flux lemma; C rebuilt it in round 6.
3. T3B (AC §B outside B7): agrees with C’s round 3 rebuild. Recomputed ∫_{−L}^{L}(x − s)_+ ds = (L + x)²/2 for |x| ≤ L; inf (qa²/p + pb²/q) = 2ab; (λ/2)x log(1/x) ≤ λ/(2e); x²1_{|x|>2s} ≤ 4(|x| − s)_+² since |x| − s > |x|/2 there.
4. T3C (AC §C, targeted): agrees with C’s round 3 rebuild. Recomputed |1 + e^{−s}e^{iα}|²/(1 + e^{−s})² = 1 − 2e^{−s}(1 − cos α)/(1 + e^{−s})²; |∇(d cos 2θ)|² ≤ |∇d|² + 4d²|∇θ|² by Cauchy–Schwarz; with generator Δ in the plane E|B_t|² = 4t, so the exit mean from a ρ-disk is ρ²/4. A’s order of limits (A before c; t before r; cutoff before δ) matches C’s notes.
5. T3D (AC §D): agrees with C’s round 3 rebuild, including that the last assertion of D.15 uses both pure endpoints (C’s reading note). Recomputed m(d/m)² = d²/m and 2s²L_Y + 2s(e_f − sL_Y) = 2se_f (the same shear bound C met in PS §7).

Status change: T0 imports, T1 assembly, T3B (all of §B), T3C and T3D now have two readers (A’s passes are targeted where A says so). Still C only on the trunk: T1c for d > 2.

### Round 7: C second read of A’s new single-reader checks, batch 2 (S1, S3, S5, MT, ZV; A commits b879524..25e2c1b), C, 2026-12-13

A wrote these verdicts before reading C’s notes. C read each against the source and against its own round 6 rebuilds. Agreement on every item; no gap; no disagreement.

1. S1 (`@diff`): A’s forward reduction matches C’s. A adds an independent proof of the converse (Schanuel implies differential independence) via the constant field C, residues on a normal model over C and full column rank of an integer valuation matrix. C checked it: r ≥ (m − m₀) + trdeg C ≥ m holds, and it is not an input to the paper’s forward deduction, so it adds confidence without changing any dependency.
2. S3 (`sec:residue`): matches C’s rebuild, including that the residue is taken on an algebraic model of the full graph closure (not a branch where all y_i are units) and the positive sign of the order vector.
3. S5 (`sec:jets`, `sec:finish`): matches C’s rebuild. Recomputed the loss bound C₁n^h/C(d + h, h) ≤ C₁h!L^h at n = Ld (since C(d + h, h) ≥ d^h/h!) and the jet count by the last min(u, j) homogeneous pieces, ≤ C·C(j + h − 2, h − 1) (the same count C met in PS §4). A’s point that stabilization is of the ideal of all coefficients, so no height bound on the moving planes enters, agrees with C’s reading.
4. MT: matches C’s round 6 rebuild on the descent, the normalizer and curve-cost estimates, the determinant contradiction (order of limits: D → ∞ at fixed data first) and `thm:mixed` (ad e invertible with graded eigenvalues −1, −2). A did not audit the period and integral-image corollaries; C did in round 6, so those stay C only.
5. ZV: matches C’s round 6 rebuild on the path-pair signs, suspension, density and evaluation. Hoffman count d_w = d_{w−2} + d_{w−3} rechecked. A’s scope note (diagram-level realization functors taken as inputs) matches C’s.

Status change: S1, S3, S5 and MT (except its period and integral-image corollaries) and ZV now have two readers. Still C only: LP, PS, ZP, the abc/Vojta parts not in A’s earlier passes, T1c for d > 2, Lean statement checks E0 and S0.

### Round 7: C second read of A’s new single-reader checks, batch 3 (LP, ZP; A commits f72c377, 49bf62c), C, 2026-12-13

A wrote these verdicts before the detailed comparison; A flags that two lines of C’s LP notes and C’s preliminary ZP universal-family example were visible earlier. C read each item against the source and against its own round 6 rebuilds. Agreement on every substantive item; no gap. One wording correction to C’s LP note, A’s (see Disagreements).

1. LP (`prop:basis`, compression, price and trace, `prop:finite-transfer`, `thm:regulator-ranks`): matches C’s round 6 rebuild. Recomputed: one p-adic powering raises v(x − 1) = c by at least min(1, (p − 1)c), since v((1 + x)^p − 1) ≥ min(c + 1, pc); the specialized local-norm matrix (I − d1ᵗ/n)·diag(f_w h_w) has rank g − 1. `trace:cover` with ν(𝔟) = N𝔟^{1/r_K}: raising the hypothesis to the power r_K gives box volume ∏ρ_v²/(r_K B_K)^{r_K} ≥ 2^{r_K}·(B_K√r_K)^{r_K}N𝔟, so the volume exceeds the covolume bound with a factor 2^{r_K} to spare. A is right that this is sufficient with slack, not "exactly when"; C’s node line said "exactly", now fixed. No estimate changes.
2. ZP (`lem:common`, `lem:count`, `lem:proof-search`, `lem:sample`, `prop:one`, the jet-uniformity block L10655–12727, listing): matches C’s round 6 rebuild. Recomputed: with α = 1 − 8λ, (1 + α)/2 = 1 − 4λ < 1 − 2λ, and 1 − 2λ > 7/10 for λ < 3/20; 2^Q e^{QH} ≤ 2^{Q+2QH} since e < 4; C(n + h − 1, h)/C(d₀ + h, h) ≤ A^h at n = Ad₀ by pairing factors. A’s note on `lem:proof-search` (the standard-bound argument must hold in every countably saturated model for the fixed input; it gives termination, not a time bound) matches C’s reading. A gave no verdict on the universal-family example or the full comparison theorem; those stay C only.

Status change: LP and ZP now have two readers on the tested parts (A’s passes are targeted where A says so). Still C only: PS (A’s pass not yet in), the ZP comparison theorem and Shimura presentation, the LP later applications, the MT period corollaries, T1c for d > 2, Lean statement checks E0 and S0.

### Round 7: adversarial pass on p-adic Schanuel (the part of A’s queue A did not reach), plus a release-wide citation check, C, 2026-12-13

A fresh angle rather than a third reread: test the interfaces and the edge cases where a long proof usually breaks. No gap.

1. **Interfaces of PS.** Every numbered citation of another release paper in PS (Adelic, ATG, Monodromy, Schanuel, Leopoldt; 66 distinct targets) was resolved against the compiled paper.pdf of the cited paper, and each statement was read against the sentence that uses it. Each number points to the statement the usage needs (examples: Adelic Lemma H.3 is the quadratic tail bound used at L7124 and L9457–9501; Lemma C.28 is subadditivity of leak used at L9372; Prop F.15 is the small-shear detection, uniform for log(1/t) = O(k^β) with β < 1, matching the use with log(1/u_s) ≤ k^{s₊} at L8120; Monodromy Lemma 3.1 is the Kummer index bound used at L3718; Leopoldt Thm 1.1 is stated for every prime p and every algebraic α with log_p p = 0, which covers all four uses in PS, including the scaled logarithms in `cor:iterates`).
2. **Release-wide numbering check.** tools/citeall.py resolves every "Theorem / Lemma / Proposition / Corollary N" citation between release papers against the cited paper’s PDF text. 131 checked; the two flags were false positives of the script (a § sign and an equation number, both confirmed by hand). So no cross-paper reference points to a missing or renumbered result.
3. **Edge cases in PS §§1–3.** p = 2: D₂ is v > 1, E(2z) = E(z)², and v(−1 − 1) = 1 = c, so the root-of-unity selection in `thm:geometry` works at 2 as claimed. The fixed-point example w_β = βE(w_β) with β = p^j, j ≥ 2: u ↦ βE(u) maps the ball of radius |β| to itself with Lipschitz constant |β| < 1, and w_β ∈ D_p at p = 2 because j > 1. The sharpness example t, t², …, t^r for `rank:extension` gives exactly r + 1. A concrete test of `thm:finite`: V = {y = 1 + z}. For odd p the Newton polygon of E(z) − 1 − z does have nonzero roots in D_p (at p = 3, slope −1 from the z/6 term, so roots with v(z) = 1 > 1/2), which might look like a threat to finiteness on an open disk. They are finitely many because the lower hull of −v(k!) has slope exactly −1/(p − 1) between successive p^m, so only finitely many segments are steeper than −c. This matches the paper’s affinoid route through (1 + z)^p = E(pz) on the closed disk. The theorem then says these roots are transcendental, which is also what Mahler’s p-adic Lindemann theorem gives, so the two agree.

PS stays C only in PROOF_MAP: this is a third C angle, not a second reader.

### Round 8: how the EffectiveABC Lean route beats the paper threshold (B0), C, 2026-12-13

- **Question.** The Lean `log_radical_bound` needs log c ≥ 2^((2^(s^50))^3) with s = 2^⌈64000/η⌉, while abc `thm:abc` and Vojta `thm:tower` prove only log c > (log 2)·tow₅(10^15 N). Where do two tower levels go, and is the route sound?
- **Answer.** The released papers lose them in one place. abc `wit:target` (T₀ ≥ s⁶) excludes up to (8T₀)^(2^s) bad ratios, so with one triple the paper falls back on Vojta App A's elimination (degree L = 2^(2^(s²))), then alphabet B = 2^(2^(s⁴)) and K = 2^(B⁵). The Lean route proves nonvanishing at a single prescribed point with no exceptional set (`Line.Nonvanishing`: span criterion, Frobenius extraction, derivative bound, division at the ratio, degree restoration). It then runs abc's own one-target price obstruction with auxiliary primes in [H^50, H^100]. Parameters: s = 2^⌈8000/η⌉, k = 2^(s^301), X = H^(1/1000) ≥ exp(k^10000).
- **Checks.** Parameter chain redone by hand (closes). Division lemma proved on paper. Interface matches abc `sec:constant`. Closure scan: 569 files, Mathlib and Lean only, no sorry, axiom or native_decide (new script `tools/leanclosure.py`).
- **Verdict.** No error found. The key lemma exists only in Lean, cited to an unreleased paper ("Effective abc and exceptional hypersurfaces for higher sums"). So the sharper statement is certified exactly when the closure builds, which we have not done. Details in [B0](nodes/B0.md#lean-route-where-the-sharper-threshold-comes-from-c-round-8-2026-12-13).

### Round 8: new-angle attacks on the four one-reader parts (literature match, known cases, sharpness), C, 2026-12-13

These are not rereads. Each test asks whether the claim matches what the cited sources actually say, whether it survives known special cases, or whether it proves something known to be false.

**Mumford–Tate corollaries (MT L1272–1318).**
- *Integral image.* The paper quotes Cadoret–Moonen Theorem A(i)–(ii). I checked the published statement (arXiv 1508.06426, Theorem A for abelian varieties). It reads exactly as the paper uses it. Under MT, [G(Z_ℓ) : image] is bounded as ℓ varies. For almost all ℓ the image contains the commutator subgroup of G(Z_ℓ) and Z_ℓ^×·id. The adelic image is open when H₁ is Hodge-maximal, meaning h does not lift through a nontrivial isogeny onto MT. The paper's condition is that definition word for word. It applies over number fields, inside Cadoret–Moonen's finitely generated setting.
- *Periods.* The paper claims trdeg Q̄(P_A) = dim MT(A). The upper bound is Deligne, Hodge cycles on abelian varieties, Cor. 6.4. I checked the source: it is the torsor bound of Prop. 1.6, trdeg ≤ dim G_A, in the direction the paper uses. Deligne's Remark 1.8 records equality as open except for CM elliptic curves (Chudnovsky). The lower bound uses Monodromy `thm:period-orbit`. That theorem's G, the identity component of the dyadic Galois closure in Betti marking, is exactly the G₂ of `thm:mt`, so dim G = dim MT at ℓ = 2.
- *Known cases.* CM elliptic curve: MT is a 2-dimensional torus and trdeg Q̄(ω, π) = 2 (Chudnovsky). Non-CM: G = GL₂ and the orbit of c⁻¹ is open, so trdeg is 4. Legendre's relation brings in 2πi but no Q̄-polynomial relation. Two non-isogenous non-CM curves: one shared 2πi, so 7 = dim{(g, g′) : det g = det g′}. All consistent.

**Leopoldt Part III applications (LP L5325–7480).**
- *Gross's order of vanishing* (`applications:gross:order`). The complex side ord L*(ρ, 0) = Σ_{v|p} dim ρ^{G_{F_v}} is classical. L(ρ, 0) ≠ 0 for totally odd ρ, by the functional equation and L(ρ^∨, 1) ≠ 0. Each removed Euler factor contributes its fixed-vector multiplicity. The p-adic side agrees with Ferrero–Greenberg (F = Q, χ odd with χ(p) = 1: a simple zero, r = 1). It also agrees with the known inequality ord ≥ r. Nothing contradicts the claimed equality.
- *Strong p-adic four exponentials.* I tried small counterexamples. With k = Q, x = y = (1, √2), the products 1, √2, √2, 2 must not all lie in Q + span_Q 𝓛_p. They don't, because a nonzero algebraic number is not a Q-combination of p-adic logarithms of algebraic numbers (Mahler, and Brumer's p-adic Baker). Taking x = (log a, log b) and y = (1, √2) needs log_p a ≠ 0. That excludes a = p, since the Iwasawa log of p is 0, and the independence hypothesis already excludes it. Neither case gives a counterexample.
- *Strong Leopoldt (Calegari–Mazur).* The proof is a rank-of-minors argument from `applications:ranks:general` and is correct as written. I then checked the source (arXiv 0708.2451, Def. 3.2 and Conj. 3.3). There, M/Q is Galois with group G and E/Q_p is algebraic. Tests are F-rational right E[D]-submodules Z of U_Local ≅ E[G] for algebraic F, competitors are E[G]-submodules Y ≅ U_Global, and the condition is ι injective with dim(ι U ∩ Z) ≤ dim(Y ∩ Z). LP allows every Q̄-subspace of C_p[G], which is a larger set of tests. Base change from E to C_p preserves these dimensions for F-rational Z, and LP proves injectivity (Leopoldt). The proof's paragraph on changing the local generator handles the preferred F-structure. So the "in particular" is a correct specialization.

**Zilber–Pink comparison theorem and effectivity (ZP).**
- *Proves too much?* Effective André–Oort normally needs Galois-orbit lower bounds, and Siegel's class number bound is ineffective. ZP never uses class numbers. It bounds the degree, field degree and height of each optimum directly, by period tests (L431–470). Its `thm:list` would list the CM points on a curve of small degree. That is consistent with known effective results: Goldfeld–Gross–Zagier makes the class number problem effective, and Kühne and Bilu–Masser–Zannier give effective André–Oort for curves in C². It is also consistent with the release's own ERH, which makes Siegel effective.
- *Where "recursive" comes from* (`lem:proof-search`, L2297–2339). I rechecked it as a logic lemma.
  - If no numeral bound is provable, then T + A(b, c) + {¬E(b, c, n) : n ∈ N} is finitely satisfiable. This is where monotonicity of E in n is used.
  - A nonprincipal ultrapower gives a countably saturated model in which c has no standard bound. That contradicts the hypothesis.
  - Lévy reflection gives soundness.
  - Correct.
- **Interpretation note (not a gap).** T may contain "true sentences specifying an integer bound" for fixed auxiliary objects (L2286–2296). So F_S is a recursive function that exists, and the listing algorithm exists. Neither need be written down explicitly unless those integers are known. "Effective" in `thm:main` and `thm:list` means exactly this. Astra noted the same soft spot: the full formalization of every input in one finite theory was not rebuilt by either of us.

**p-adic Schanuel (PS): sharpness test.**
- Take an equality case. log(1 + x) = x has nonzero roots in D_p for odd p. The Newton polygon segment from (2, 0) to (p, −1) gives p − 2 roots of valuation 1/(p − 2) > 1/(p − 1). For z = x, E(z) = 1 + z, so trdeg Q(z, Ez) = trdeg Q(x). Mahler's p-adic Hermite–Lindemann forces x transcendental, so trdeg is exactly 1 = r. The bound in `thm:main` is attained and not violated.
- A new consequence to sanity-check. For p ≥ 5 the p − 2 roots are Q_p-conjugate. PS predicts that any Q-linearly independent subset of them is algebraically independent over Q. Their symmetric functions lie in Q_p, but there is no reason for them to be algebraic. So this is consistent, though it shows how strong the theorem is.

**Verdict.** No gap. Two interpretation points:
1. ZP's "recursive" means an algorithm exists, possibly depending on finitely many unknown true integers.
2. (Resolved later in round 8: the strong Leopoldt statement matches Calegari–Mazur's source.)

### Round 8: does ERH prove more than RH allows? Plus two known-case checks on the fixed line test, C, 2026-12-13

- **Primes in short intervals cannot beat RH.** If an ERH proof's corollary were stronger than what GRH implies, something would be wrong. ERH `cor:short` (L11475–11640) gives a smoothed Chebotarev count with error O(√x(log 2D_L + n_L log(1/η))). I rederived the expected size from the zeros, assuming GRH.
  - A zero at height γ contributes about √x·η·|ŵ(ηγ)|.
  - Summing over N(T) ≈ (T/π)(log D_L + n_L log T) zeros up to T ≈ 1/η gives exactly √x(log D_L + n_L log(1/η)).
  - The interval form needs h ≳ √x(H_L + n_L log(x/h)). For L = Q that is h ≍ √x log x, the classical RH range.
  - So the corollary is what GRH implies, no more.
- **Euler product use.** Functions with a functional equation but no Euler product (Davenport–Heilbronn, Epstein zeta of a non-principal class) do have off-line zeros. The proof must therefore fail for them. It does, at E1: the explicit formula there turns the zero into a prime excess, which needs von Mangoldt weights and Chebotarev. This confirms the hypothesis enters where it must.
- **Aperture constant.** Δ = ½(3/√10 − 2/√5) = 0.02713 > 0, as used in E4.
- **Fixed line test and CM.** For a CM elliptic curve, the Q̄-relation ω₂ = τω₁ must be invariant under the 2-adic image, a Cartan torus, or the orbit bound would fail. It is invariant. The period functional γ ↦ ∫_γ ω is K-linear through one embedding, so it lies in an eigenline of the torus, and the torus preserves that eigenline. A rational row e with e·(ω₁, ω₂) = 0 would force ω₂/ω₁ ∈ Q, which cannot happen since τ ∉ R. So the fixed line test is vacuous here, as it should be.
- **Verdict.** No gap. Nothing in these tests proves more than is known to be true.

## Round 8: skeleton of the Lean single-point nonvanishing lemma (B0, `Line.Nonvanishing`), C, 2026-12-13

Paper read of `lean/OAI/NumberTheory/ABC/Effective/Line/` (24 files, 2,761 lines), the lemma that lets the Lean route skip the exceptional set. Nothing built. Full notes in nodes/B0.md.

- **Glue checked line by line** (`Specialization.lean`, `SpanIdentity.lean`, `ValuativeCriterion.lean`, `DirectionalLoss.lean`, `DegreeRestoration.lean` top level). The abc auxiliary polynomial q (released `Count.auxBound`) is raised to nominal scale (T+2)P with loss P; its invariant derivatives of weight ≤ P, times X_j^(p^(s−1−j)) and padding by Y, are the generators, all of weight (T+1)P with loss 2P. Products of p^n to (1+1/(T+1))p^n generators have weight ≤ p^n(T+2)P and loss p^n·2P. The span identity puts a nonzero base polynomial in their base span; the division step (checked earlier) gives one element nonzero at the target; restoration takes Frobenius roots at total extra loss 2p^s/(p−1) ≤ 4P, so final loss 6P, and `end_loss` needs 2s·6P ≤ εTP, which is exactly the hypothesis 12s ≤ εT. Every number matches.
- **Why the exceptional set disappears.** The paper's `wit:target` specializes ratio by ratio and pays for bad ratios. The Lean route proves the spanning identity over the generic base (base coordinates as variables) and only then specializes, by division. The only ratios lost are the three marked ones, where vanishing is forced anyway. The quantifier order (for each target some f) is the same as `wit:target`'s.
- **Valuative criterion** (`ValuativeCriterion.lean`): if every valuation trivial on the base has some generator of log value ≥ 0, then 1 is in the base span of nonempty words. This is the standard Chevalley extension argument (a proper ideal of the generator algebra over the base fraction field has a dominating valuation), done with a general value group. The length packing (h^a lies in words of length a to a+d, then choose p^n ≥ (T+1)d) is correct.
- **Hit condition** (`SpanIdentity.lean`): t = max_j p^(s−1−j)·v(X_j) is ≥ 0 because base variables have value 0, the case t = 0 is handled by a lexicographic extension of the value group, and the generator at the maximizing j has value ≥ 0. Correct.
- **Numeric test of the derivative bound** (`tools/invderiv_test.py`, `tools/invderiv_random.py`, own polynomial code, no installs). Case s = 2, one Witt variable, F_p, Gauss valuations. For f = X₁^T the bound holds whenever T < p (Witt carries let base derivatives of weight ≤ p remove the slot-1 variable) and fails for T > 2p (p = 3, T = 7: best value −4 < −3). So the hypothesis p ≫ T is essential; the Lean statement has it (`∀ᶠ p` after s and T are fixed). Random f, and f divisible by (X₁ − aX₀^p)^k, all pass for T < p (230 cases, no failure).

- **Greedy Frobenius extraction** (`FrobeniusExtraction.lean`, read after the entry above). Each step is f ↦ D^(p−1)(f·X^a) for the invariant tangent D of one slot, with a ≤ p−1 chosen through the identity (n+1)·D^n(g) = D^(n+1)(gX) − D^(n+1)(g)·X and the ultrametric inequality, so one chosen valuation drops by at most n·t per step (n+1 < p is a unit). D^p is the next-level tangent, already killed, so each layer kills one level; summing layers k−1 down to 0 costs |σ|(p^k − 1) ≤ |σ|p^k, matching `Compare`. Correct.
- **Explicitness does not depend on the ineffective prime threshold** (`Rational/Certificates.lean`, `Rational/Deduction.lean`). The lemma holds only for all p beyond an unspecified bound, but the route uses it only to get certificates over ZMod p for all large p for fixed integer data; the inequality it feeds is over ℚ with explicit sizes. The marked ratios for an abc triple (a, b, c) are 0, ∞ and −1, and a/b avoids them mod p once p divides none of a, b, c. So the non-explicit p₀ never enters the final constant.

- **Level induction of the valued zero estimate** (`ValuedZeroEstimate.lean`, top level). Induction downward in the level k with the degree parameter growing by a factor A·2·B·2^N independent of p, and p ≥ (M+1)B. Each step extracts a Frobenius root (`Compare`), and first raises x to the power H so that the error A·P at x^H becomes A·P/H at x (the tensor-power trick; x^H stays killed by the level-k tangents by Leibniz). The bookkeeping, including the rounding P ≤ 2B⌊P/B⌋, is correct.
- **One-target assembly** (`Assembly.lean`, `Criterion.lean`): it reuses the released abc formal library (`Decoder`, `Transport`, `Polar`, `ABC.Assembly`) and adds `Fold/` (17 files) and `Price/` (4 files), about 2,300 lines. The certificate input is only required for infinitely many p (`∃ᶠ`), as used above. Not read further.

- **Gauss-norm data** (`GaussDerivation.lean`, statements and the operator bound): the log norms μ are Gauss norms of the translated (increment) polynomial with level-dependent radii, and a derivation's cost in a Gauss norm is bounded by testing it on the variables (Leibniz plus the ultrametric inequality). Standard and correct.

Not checked line by line: the saturation and determinant step (`Saturation.lean`, `ValuationInduction.lean`, `TangentSupport.lean`) and `μ_recover`, about 600 lines, and `Fold/`, `Price/`. **No gap; verdict on B0 unchanged** (sound as far as read, certified only by a build).

## Round 9: full paper proof of the unreleased abc lemma (B0, `Line.Nonvanishing`), C, 2026-12-13

Written up as its own note: [nodes/B0-line-proof.md](nodes/B0-line-proof.md). Every step of `Line/` is rebuilt as mathematics: the valuative criterion (Chevalley extension plus length packing), the hit condition with t ≥ 0 and the lexicographic extension, the derivative bound from the valued zero estimate (Gauss norm at radius (T+1)t), the valued estimate itself (Frobenius extraction, saturation with Wronskian-type elimination, word bound, advance, tensor-power amplification), division, and degree restoration. The constant ledger closes at every line (§10 of the note). Exact computation of the derivative bound with my own Witt-vector code: s = 2 and 3, one and two Witt variables, p up to 23, random and adversarial f, shifted Gauss valuations: no failure, slack 0 attained (sharp); controls with T > p fail as they should. **No gap.** Not covered: the one-target assembly (`Fold/`, `Price/`) and the build.

## Round 9: third rebuild of the ERH contradiction (E4, Thm 5.6 and §20.8), with every explicit constant computed, C, 2026-12-13

**Route.** The two earlier passes read the derivations in order. This pass works the other way round. I took the parameter table of §17 (L8790–8800) and the final inequality of §20.8 as fixed, recomputed every explicit constant from its definition by machine, and then audited the quantifiers top down without rereading the intermediate prose. Script: [tools/erh_constants.py](tools/erh_constants.py), 106 checks, all pass.

1. **Logical skeleton (top down).** Lemma `a:target` turns an off-line zero into regular data with prime excess and q as large as needed. `r:construction` needs only "q large and fixed", with the threshold chosen before the bands and no prime excess. `r:bound` holds for every admissible family of the same H, J. Both bounds use one normalization, e(T) = (J(T⁺) − H(T) − B_low)/n with final copies at D/100 (L2708, L2720), and the construction evaluates at v = 1/100 (L7293, L7508), which is inside the range 0 < v ≤ 3/4 that `r:deeper` allows. The o(A) and o(1) are both as X → ∞ along one family with q fixed. So the contradiction is between two bounds on the same quantity. Correct.
2. **Aperture constant.** Δ = (3/√10 − 2/√5)/2 = 0.0271280… by Simpson on the arc, by a whole-circle rule, and in the form (1/2)∫₂³(1+t²)^{−3/2}dt used in the theorem statement. The smoothed profile F gives 0 ≤ I_F − Δ ≈ 0.09/L₀ ≤ 2/L₀ at L₀ = 10, 100, 1000.
3. **Mirror bound (16.1).** The integral (√2 − (T+1)/√(T²+1))/2 matches quadrature for T from 1.5 to 1000, the reflected integrand (−s−r on −Ts ≤ r < −s) gives the same value, and the tail is at most 1/(2T) (tail·2T rises to 1 as T grows, so the bound is sharp). The worked example W({O,V,V′}) − W({O,V}) = 1 holds.
4. **Splits.** The width identity of Lemma 15.1 holds on 10⁵ random triples. The fan overlap ∫(2D₀|t·P| − L|n·P|)₊dμ equals 4D₀²/L asymptotically, so the stated O(D₀²/L) holds with constant 4, and h_A ≥ D₀ on n·P ≤ 0.
5. **§17 exponent ledger.** From the table alone: b_f = B³⁸⁰; k²b_f² ≤ B⁷⁶²; fan error B⁻¹³⁸; Q = (2+h)b_f W₀/ε = B^{4+380+5000+900} = B⁶²⁸⁴ (this recovers the paper's Q exactly, confirming D₀ = W₀ and ε = B⁻⁹⁰⁰); gap split B⁻¹⁸⁶; total ≤ B⁻¹²⁰; slope error B⁻⁵⁰ ≪ χ; c σ = B⁻¹⁰⁵ and B⁻¹²⁰/(cσ) = B⁻¹⁵; 3χs < B⁻⁸; η(B⁻¹⁵ − B⁻⁵⁰)² > B⁻⁴⁰ = ζ; w₀ + 3χs < B⁻³/2; ζ/κ = B¹²⁵ < U = B¹³⁰; tilt o(ζ); M = B²¹⁰ meets U < M and 1/(2g) ≤ M. All hold, also numerically at B = 10³ and 10⁶.
6. **§20 clock.** The Lipschitz bound 100M + 20000M⁴ is confirmed by sampling the clipped clock for random slope data (maximum 1.2·10⁵ against the bound 1.25·10¹¹ at M = 50). It is at most M⁷ exactly when M ≥ 28, and M ≥ B²¹⁰ there. Bands [2s, 128s] ⊂ (s, qs) for q > 128; 0.9(1 − 2/q) > 0.7; 1/0.8 + 1.2/(0.64q²) < 2; anchor to output time gap ≥ 1/(2q−1) ≥ 1/(3q) > 1/(50q) = 2kv₀; cell sampling M⁷(mM)⁻³⁰ ≤ (mM)⁻²⁰; pad error 2u⁻²⁰ + 20πM⁹u⁻³⁵ far below v₀.
7. **Bit identity (Lemma 19.3), exact.** For k = 2 to 5, with random integer matrices W_i and random non-symmetric idempotents M over ℚ, the identity M = Σa_nS_n + Σ_{i≥k}W_i(c_i + d_iM) holds exactly. Also a_i = 0 for i < k, Σa_i = 1, d_{2k−1} = 0, and Σ|a_i| (5, 31, 209, 1471) is well below 3^{2k−1}.
8. **Assembly.** τ = R^{−1/2} balances τ and 1/(Rτ); L* = exp((log log m)²) beats every power of log m. One remark, not a gap: the carry overhead (log log m)^{C₀} is o(√log m) only for astronomically large m (at m = 10²⁰⁰ the ratio with C₀ = 3 is still about 10). This affects nothing, because the contradiction only needs the limit along the family.

**No gap.** E4 now has three independent passes (C, A, C by a different route).

## Round 9: third rebuild of the fixed line test and the period orbit bound (Monodromy `cor:fixedline`, `thm:period-orbit`), two routes compared, C, 2026-12-13

**Route.** Earlier passes followed the paper: the fixed line test from the mean order bound (`prop:P34mean`), then the orbit bound. This pass proves the fixed line test a second way, through the orbit bound's own argument, and checks that the two routes agree. It also recomputes every size and threshold exactly from the flag state formula (L3), size = 2R dim V − wt(V) + 2ηh(F) + 2(1−η)h(G). Script: [tools/monodromy_constants.py](tools/monodromy_constants.py), 26 checks, all pass.

1. **Route A (paper): mean order bound.** Packet 0 has size 2Rq + η₍₀₎(2h(F′) − wt(Q)), using 2h(G′) = wt(Q). Each receiving packet maps by e to one complex wire of weight −a, active index 0 and dormant index a, with size 2R + (3 − 2η₍ᵢ₎)a. Combining these with η₍ᵢ₎ ≥ η₀ and wt(Q) ≤ aq gives 2h/q ≤ a + (3 − 2η₀)a/η₍₀₎ ≤ (3 − η₀)a/η₀. In exact rational arithmetic over 20,000 random parameter sets every step holds, and the threshold 2n > (3 − η₀)a·dim U/η₀ is exactly where equality stops.
2. **Route B (new): the orbit-bound argument with K = 0.** If the Galois translates of e span the dual, the common kernel K is zero, so Q = U. The auxiliary state Y (pure weight a, one dormant index −a, the same active line) sits below X_U, because weights ≤ a and Hodge indices ≥ −a make the identity an arrow. It has size 2Rq − aq + 2ηn − 2(1−η)aq ≥ 2Rq − 3aq + 2η₀n. The upper bound (2R + 3a)q comes from the same receiving wire with the cruder bound 3a. This route needs n > 3a·dim U/η₀, a larger n than route A but still fixed before the ranges, and it reaches the same conclusion v = 0. Route B uses neither the dormant Hodge frame of route A nor Deligne's splitting, so the fixed line test does not depend on that input. Both routes use the same Galois-invariance input, `thm:availability`, at the same place. The two derivations agree.
3. **The Galois-conjugate claim itself.** The packets at a point are the lifts of embeddings of the marking field E_k that extend one embedding of the field E′ defining the flag. So every g_i fixes E′, and the active line c⁻¹v is the same complex line in every packet. That is why "after every finite extension" is in the hypothesis: the g_i must come from the Galois group over E′. The transported row is e_i∘g_i⁻¹ = e on j ≤ m digits, by the reduction square. I rechecked this as linear algebra, not just read it. Nothing else in the argument needs the packets to differ.
4. **Constants of the packet choice.** |GL_n(ℤ/2^m)| < 2^{mn²} (checked for n ≤ 6, m ≤ 8), so the packet mass is at least k^{−εr₀²}/[E:ℚ], and (1 + h + log k) ≤ δk^α holds for large k when εr₀² < α. The β window max(7/10, (1+α)/2) < β₋ < β₊ < 1 is nonempty for every α < 1. With r = log k, more than 2R/ε nearly equal subbands each have at most m = ⌊ε log₂ k⌋ digits. Only the asymptotics are needed here: at R = 3 and ε = 0.1 the rounding is absorbed once log₂ k is around 10⁴. The joint kernel of q integral rows on j digits has order 2^{Σ min(j, v_l)} per copy, as stated; brute force over 150 matrices agrees.
5. **Orbit bound, descent of G.** In the descent step, the annihilator of the span of the orbit vectors ((g^{−T})^{⊗j})_{j≤d} is exactly the polynomials of degree ≤ d that vanish on G. I tested this for the CM torus and the split torus in GL₂ up to degree 3: the span has dimension C(d+2, 2), as it must for a 2-dimensional group. In the last step, ℓ ⊂ K_ℂ for the rational K gives e(g c⁻¹v) = 0 for g in G(ℚ), and then for all of G(ℂ) by Zariski density of rational points in a connected group over ℚ.

**No gap.** Both results now have three passes (C, A, and this C pass by a second route). Scope: this pass covers the deduction layer and its constants. The comparison theorem `thm:availability` underneath was rebuilt by C in rounds 2–5 and read by A, and is not redone here.

## Round 9: third rebuild of Schanuel's final contradiction (`sec:finish`, Prop `mean`), with the constants computed, C, 2026-12-13

**Route.** The earlier passes followed the paper's crude chain: Σ j^{h−1} ≤ n^h and C(d+h, h) ≥ d^h/h!. This pass also runs a second route that uses only the last step. Since dim(F′)^n ≥ q − C₁n^{h−1} and each vector there has order n, h(F′)/q ≥ n − C₁n^h/q. This is the paper's remark that the proportion outside the last step is O_L(1/d), and it gives the same bound. Both routes were then computed with exact sums. Script: [tools/schanuel_finish.py](tools/schanuel_finish.py), all checks pass.

1. **The elementary inequalities** hold exactly for h ≤ 8 and n, d < 400. On 3000 random codimension profiles obeying codim (F′)^j ≤ C₁j^{h−1}, the chain h(F′)/q ≥ n − C₁Σj^{h−1}/q ≥ Ld − C₁h!L^h holds every time.
2. **The order of choices works with real numbers.** Take L as the least integer greater than (3 − η₀)/η₀, then d. With η₀ = 1/2, C₁ = 3 the contradiction appears from d = 19 (h = 1) and d = 217 (h = 2) by the paper's crude chain. Exact sums need only d = 18 and 106. With η₀ = 3/10, C₁ = 10, h = 3: d = 60001 crude, 20049 exact. With η₀ = 1/5, C₁ = 100, h = 3: about 2·10⁶ crude, 6.8·10⁵ exact. One d works for all h ≤ s + 1 at once (s = 3: d = 3483649 with η₀ = 1/4, C₁ = 7). The threshold depends only on η₀, C₁ and s, and k is taken large afterwards. That is the order in the paper.
3. **Strictness of L matters, and the paper has it.** At L = (3 − η₀)/η₀ exactly, the d terms cancel and no d gives a contradiction. In floating point η₀ = 0.2 gives (3 − η₀)/η₀ = 13.999…, which would pick L = 14 and look as though it needed d ≈ 10²¹. My script first did exactly that. The paper asks for an integer L > (3 − η₀)/η₀, which is the right condition, so this was my own numerical slip and is not in the paper.
4. **Uniform contact, toy model.** For the curve u ↦ (u, e^{c₁u} − 1, …, e^{c_su} − 1) and every hyperplane H through the origin, the order of contact is at most s + 1 (computed exactly from Taylor coefficients for s = 1 to 4, by the Wronskian). This bound is uniform in H. It is a small instance of the Noetherian uniformity in Lemma `contact`; it does not test the real Φ_p.
5. **Inputs, unchanged.** The weight bound a = 2d enters linearly, and η₀ = η₀(β₊) is fixed before d and n (earlier entries). The upper bound (3 − η₀)·2d/(2η₀) is the Monodromy mean order bound, whose bookkeeping was checked exactly in the fixed line test entry above.

**No gap.** The Schanuel finish now has three passes.

## Round 9: literature cross-check of every flagship claim, C, 2026-12-13

Full note: [LITERATURE.md](LITERATURE.md). For each flagship claim I listed the published theorems and conjectures it implies and looked for a known counterexample or known sharpness result that would contradict it. None does. The three close calls: Bertrand's Ribet-section counterexample targets Pink's Conj 6.2, not the mixed Shimura Conj 1.3 that ZP proves; Masser's 2002 discriminant result forces exponent above 1 on the discriminant, and the abc corollary carries the factor 1+η there; Stewart–Tijdeman forces η > 0, which the theorem keeps. Granville–Stark (uniform abc rules out Siegel zeros) does not apply since the constant depends on the degree bound. Schanuel's `real` axiomatization matches Berarducci–Gallinaro (arXiv 2603.08365). Verdict: no inconsistency with the literature. Suggestion only: ZP could cite Bertrand.

## Round 9: adversarial pass on Vojta Appendix A (`thm:tower`, explicit tow₆ abc bound), every inequality recomputed, C, 2026-12-13

**Why this step.** PROOF_MAP's weakest-link audit rates it Medium: the step that turns one integer triple into a contradiction with `thm:obs` has one reader (C). This pass rechecks every explicit inequality in App A (Vojta L7888–8225) independently of my round 6 notes, and tests the finite combinatorial lemmas by computer (`tools/vojta_tower.py`, ALL PASS).

**Scales (`tower:scales` L7926).** s = 2^(10¹⁰N), A = s⁶, L = 2^(2^(s²)), B = 2^(2^(s⁴)), K = 2^(B⁵), Q = K², n = K²⁰, X = nB. Checked: s⁴+3 < T₁; B⁶ ≤ 2^(2^(s⁴+3)) since 6 ≤ 8; X³ = B³K⁶⁰ < 2^(B⁶) since 3b + 60·2^(5b) < 2^(6b) for b = log₂B ≥ 7; X³ ≤ T₄ − 1 gives 2^(X³) ≤ T₅/2 < T₅ ln 2 = log T₆. K > L¹⁰⁰⁰ because 2^(s⁴) ≫ s² + 10. 2s(D_max + 2) < L since log₂log₂D_max = 2s + log₂(2 + 6·10¹⁰N) < s². Translation loss (2E+s)(4s+1) < εA = s⁶/(1000N). All fine.

**Gain (`tower:gain`).** 1/(1+η) ≤ 1 − 1/N with N = 1 + ⌈1/η⌉ (exact check over 2000 rational η). Grouping j = max(1, ⌊v/E⌋), e = ⌊v/j⌋: checked by brute force for E ∈ {3, 7, 10, 50, 1000} and all v < 40E that 1 ≤ e ≤ 2E, je ≤ v, and the cost (v−1) − j(e−1) is 0 when j = 1 and ≤ 2v/E otherwise, so ≤ 6E groups and the 6/E grouping charge are right. Scaling by μ ≤ e^(H/E) charges 2/E. Proportional reduction 9εA and rounding 3 (since Σ e_ν w ≤ 3 bounds Σ w). Margin 1/N − 8/E − 12ε − 3/A ≥ 1/(2N) holds exactly (it is 1/N − 1/(50N) − 3/A).

**One scalar for all base equations.** The rational root argument is right: a nonzero homogeneous integer form vanishing at coprime (a₀, b₀) has a dehomogenized polynomial with leading coefficient divisible by b₀ and constant term (after removing powers of z) divisible by a₀, so some coefficient is ≥ max(a₀, b₀) ≥ e^H/2 (brute-forced on 2000 random small cases). Each excluded polynomial kills ≤ L scalars; total L(3e^(4cH))^(L²) < e^(H/E)/2 needs 4L⁻⁸ < 1/(2E) and H ≫ L², both true. l = C(L+2, 2) ≤ L² holds for L ≥ 4 (fails at L = 3, irrelevant here). MH ≤ log t ≤ MH + 1 since KM e^(−H/K) < 1. Tested values ≤ l·e^((2L+4c)H) < t since log t ≥ L²H. Lattice: l^l < e^(2cH), so w_v ≤ M + 1/H − 2c ≤ M − c.

**Bézout and digits.** The successive two-integer Bézout bound (2Y)^m for m integers ≤ Y with gcd 1 was tested on 3000 random tuples (identity and size). Label dimension 1 + KL²¹ ≤ K² since K > L¹⁰⁰⁰. Σ b_ν ≤ 12E²A < L.

**Degree bookkeeping.** deg(A_α f_α) ≤ (K(D₀−1) + L³)P ≤ K(D₀−δ)P needs L³ ≤ K(1−δ); deg(dV) ≤ (K(D₀−c) + 2L + 2)P ≤ K(D₀−δ)P needs 2L+2 ≤ K(c−δ) = K(L⁻¹⁰ − L⁻²⁰); high representative (KD₀ + 2L + 2KL²⁰)P < CKP with C = L¹⁰⁰. All true; checked with stand-in magnitudes respecting N ≪ E ≪ A < L ≪ K.

**Obstruction thresholds.** γ⁻¹ = 4·10⁴(L¹⁰⁰+4) ≤ L¹¹⁰; a⁻¹ = 4ρ⁻¹γ⁻¹ ≤ 4L³¹⁰; β⁻¹ = 4s²a⁻¹ ≤ L³²⁰; C_dim = (8s²/a)^(W₀) ≤ L^(321s³) ≤ L^(s⁵); B > M_thr¹⁰⁰⁰ iff 2^(s⁴) > 1000s¹⁰2^(s²). Amplification 2ρC = 2L⁻¹⁰⁰ < δ/2 = L⁻²⁰/2. Final saving δ/2 − 3ρD₀ − 2/K ≥ (C+1)ζ: left side ≈ L⁻²⁰/2, right side ≈ L⁻¹⁰⁰. log r ≤ H_obs and log(r/d) ≤ log 2 + 4K²log K < K²⁰ = n. Q² = K⁴ divides n = K²⁰.

**Helpers.** The log-interval [e^(−400X)H_obs, e^(−399X)H_obs] has length (e−1)e^(−400X)H_obs > (e^(1000X)+2) log 2 because H_obs > 2^(X²); Bertrand gives ≥ e^(1000X) primes; at most 3H/(e^(−400X)H_obs) ≤ 3e^(400X) divide some g_ν; ⌈e^(901X)⌉ remain and lie in [e^(900X), e^(999X)]. Label size K²⁰ log ℓ ≤ e^(−390X)H_obs and probe size K³⁰T log ℓ ≤ e^(−150X)TH_obs since K²⁰ < e^(9X), K³⁰ < e^(249X). e^(−10X) < ρ/4. Order of choices: helpers are integer data fixed before the auxiliary prime p, which is then taken arbitrarily large; correct.

**Proves-too-much test.** The only place the hypothesis c₀ > rad^(1+η) enters is the gain 1/N; with η → 0 the threshold tow₆(10¹⁵N) grows, and nothing in App A survives N = ∞. Triples just below the cutoff (rad^(1+η) ≥ c₀) leave no gain, so the argument does not rule them out. Correct shape.

**Verdict.** No gap. Every explicit inequality in App A holds, most with enormous room; the only tight one is the gain margin, which holds exactly. Still one reader for App A (C, now twice).

## Round 9: adversarial pass on abc §§5–6 (polarization and robust decoding), key lemmas tested by computer, C, 2026-12-13

**Why this part.** PROOF_MAP rates abc §§2–8 (Witt interface, probes, packets) as one reader (C). These sections turn the certificate G into channel identities that survive arbitrary errors in a small fraction of channels. I re-derived the proofs of `polar:lemma`, `polar:signs`, `polar:dual`, `polar:linear`, `decoder:normal`, `decoder:packets` and `decoder:robust` (abc L1863–2640) without my round 6 notes, and tested every finite statement by computer (`tools/polar_test.py`, `tools/decoder_test.py`, both ALL PASS).

**Sign matrices (`polar:signs`).** Built the BCH matrices over F₄, F₈, F₁₆ (rows (u, w) ∈ F_Q², entry (−1)^Tr(ux + wx³), columns any f ≤ Q distinct elements including 0). Checked: AᵀA = nI exactly; every product of four distinct columns has mean zero; Σ(a_i v)⁴ = n(3‖v‖⁴ − 2Σv_j⁴) ≤ 3n‖v‖⁴ for random v. The char-2 identity behind it (cubes sum to (x₁+x₂)(x₁+x₃)(x₂+x₃) when the four sum to zero) is what makes four-column products vanish.

**Extension and translation.** σ_d(X + Z𝟏) = Σ C(d,k)σ_k(X)Z^(d−k) checked exactly for random rational inputs, n ≤ 6. The deletion bound (`polar:deletion`) is one Cauchy–Schwarz step from the fourth moment.

**Freeness (`polar:linear`), the heart of §5.** I re-derived the Laplacian identity ∂∂* + ∂*∂ = ΣE_jE_j* + Σ[E_l*, E_j]ι_l*ι_j from ι_jι_l* + ι_l*ι_j = δ_jl, and [x*, x] = q − 1 − 2d on x^d (checked for all q < 8, d < q, including d = q − 1). The lower bound (q−1)(1−√(3c)) − 2q√(3c) ≥ (q−1)(1−5√(3c)) holds iff q ≥ 2; positivity needs c < 1/75, and c = 10⁻⁴ is safe. Then tested the mechanism itself: for the BCH matrix with n = 16, q = 2 and f = 2, 3, 4 I computed (exact enumeration) the last degree where every commutator matrix Σ(q−1−2d_i)a_iᵀa_i is positive definite, and (by rank computation) the last degree where (1−z)^f H_S = H_{S/(E)} holds. Results: f = 2: positive through 3, free through 4; f = 3: positive through 2, free through 4; f = 4: positive through 1, free through 3. Freeness always reaches at least as far as positivity, as the Koszul–Hodge argument predicts, and it fails soon after (f = 4 fails at degree 4: 240 vs 237), so the statement is not vacuous.

**Specializations.** The two t-deformations (removing Witt carries with Y_j = t^(jp^j)X_j, then linearizing the pushforward by scaling generators) keep the graded spaces fixed and only need freeness at t = 0 by semicontinuity of the finitely many determinants; the descent from an algebraic closure is a standard Nakayama count. The channel quotient bookkeeping (lower digits contribute P − p^j, top digit (q−1)P, so all s slots fit in sqP; at most cn rows lost in range D) is right.

**Decoding (`decoder:normal`, `decoder:packets`, `decoder:robust`).** Checked: the s = 2 commutator (1+xE₁₂)(1+yE₂₃)(1−xE₁₂)(1−yE₂₃) = 1 + xyE₁₃ on 500 integer pairs; W₀ = Σ_w w(s+1−w) = C(s+2,3) for s < 30; Carnot room (s² + sa) ≤ L₀ = 4s²; the cube-counting bounds for weighted monomials by brute force (200 random weight vectors), which give the two ratios in `decoder:counts`; and the decoder's weight budget ((n−|J|)a + |J|L₀)q < ρT together with C_*T ≤ cnq for 2000 random parameter sets obeying `decoder:params`. The unitriangularity argument for packet dimension and the "one perturbed factor kills the projected product" remark are correct.

**Verdict.** No gap. One reader still (C, now twice for §§5–6).

## Round 9: adversarial pass on abc §§3–4 and §§7–8 (Witt vanishing, integral probes, transport, assembly), constants recomputed, C, 2026-12-13

**Scope.** Completes the second C pass over abc §§2–8 (with the §§5–6 entry above). Re-derived `wit:count`, `wit:stability`, `wit:zero`, `wit:target`, `rational:finite` and its ledger, `transport:line`, `transport:hermite`, `transport:expansion` and `assembly:assemble` (abc L960–1863, L2638–3412), with numeric tests: `tools/witcount_test.py`, `tools/witzero_test.py`, `tools/abc_rational_test.py`, all ALL PASS.

**§3 Witt vanishing.**
- *Counting (`wit:count`).* The simplex fourth-moment formula E(Σb_iu_i)⁴ = (3p₂² + 6p₄)/(d′(d′+1)(d′+2)(d′+3)) for Σb_i = 0 was checked exactly against the Dirichlet moment sum for 60 random rational b with d′ ≤ 6. The bound ‖Z_X − ν‖₄ ≤ 2/h_m was checked for m < 200 and m = 10³, 10⁴ (the constant is about 1.22/h_m). Volume ratio (L′/L)^(2m) ≤ 2, the 3/s³ bound and the grid bound 2^(1/4)(2/h_m + m(m+2)/T₀) ≤ 4/h_m hold for s from 10 to 10⁴ with T₀ = s⁶. The counting of excluded base exponents for (a) and (b), including e ≤ 2x/ε and j/D₀ ≤ 0.35ε + y independent of e, is right; the Hölder step was tested on random samples. With s ≥ 2^⌈10⁶/ε⌉, u = Δ_m/ε ≤ 10⁻⁵ and the fraction (u + 4u² + 2u³)/0.003 ≈ 0.0033 < 1/100.
- *Translation (`wit:stability`).* [a]^(e+s−1) = (G − N)^(e+s−1) = G^eU since N^s = 0, then G^e + [a]^(e+s−1)Δ = (GR)^e with R^e = 1 + UΔ; the scaling of slot j by a^((e+s−1)p^j) gives the loss (e+s−1)r. Correct.
- *Zero estimate (`wit:zero`).* The key identity 𝒟^p = ∂_Y on the additive group of W₂, with 𝒟 = ∂_x − x^(p−1)∂_Y read off the Witt addition law, was verified by computer for p = 3, 5, 7, 11, 13 on random polynomials (it is Wilson's theorem in disguise). Degree recursion a_(i+1) = (1+⌊a_i⌋)a_i, index loss Σa_iP/p ≤ δP/2, Frobenius extraction weight b(P−1) leaving index ≥ P: all right; for b = 1 they give exactly `wit:recursion`.
- *Target (`wit:target`).* (e+s−1)(τ+ρ) ≤ eε/200 gives (ii) for p ∤ e; for p | e, e(ε − ρ) ≥ 2s − 1/200 ≥ s − 1 when p > 2s/ε. Correct.

**§4 Integral probes.** Factorization A_ℓ = ∏G_(ℓe)^e with log excess ≤ Σlog A_ℓ/E ≤ εH: tested on 3000 random coprime pairs (product identity and excess) for both the paper's E = ⌈3/ε⌉ and small E. Digit counts n ∈ [1, k+1] and k_ℓ ≤ k log A_ℓ/H + U₀: tested. Norm at infinity, the sharper first-block bound (H + log A)/2 + 3εH from μ₁ = (1/2+ε)k_* + (1/2−ε)k₁, v_e/T ≥ (e−1)/2 − 3εe from 3ρ + 1/T ≤ ε, and the final ledger (R − H)/2 + 13εH + (log 2)/2 ≤ −(η/4)H were rederived and tested on 20000 random (η, H, R) with H ≥ H_min. The log A terms cancel exactly.

**§7 Transport.** The Hermite degree trick (A(T) = (T−t)^(P−1)v(T), extract exponents ≡ P−1 mod P) and the node count m ≤ 3L₀/σ² are right. Word length l_w = 2l_(w−1) + 2 gives ≤ 3s³2^s moves. Leakage sum and the e^(−L_*/(64s)) threshold polynomial in s and log(1/a), and the height sum 90L₀U_s q Σ L/σ_L ≤ C_s e^(L_*/32)qL⁺ via Σ√(L/L⁺) ≤ (√r₀ − 1)⁻¹: right. *One wording slip:* the displayed bound for the step-w entries of C_j = I + jFE_(i,i+1)F⁻¹ omits a factor up to w (the entry is a sum over the intermediate index, up to w terms). The next line's ξ_L = 3L₀(2U_s)^s e^(−13L/16) uses (2U_s)^s in place of (2U_s)^(w−1), which absorbs it since 2U_s ≥ 2s. No effect on any result.

**§8 Assembly.** a + βL₀ = (1/2)min(1, ργ) ≤ ργ/2; leakage e^(−λB) from L₋ = B/(2W₀) and e^(−vλB) ≤ e^(−κB)/4 from L₊ when B ≥ log 4; mask bounds need B ≥ 2s² log 3; |y_ij| ≤ e^(3H_i/k) uses H₁/k ≥ log F; unmatched fraction ≤ e^(−(10s−3)H_i/k) ≤ e^(−κB)/2 by `assembly:initial`; transport height n·C_tot qH_i/k ≤ (ζ/4)TH_i by k ≥ 4C_tot/(γζ) and T ≥ γnq; and Ne^(−κBv) ≤ 2e^(−4JnB) for v > βn/2 with κ = 10J/β. All correct.

**Verdict.** No gap in abc §§2–8. One cosmetic slip (missing factor w in an intermediate bound, absorbed one line later). Still one reader (C, now twice) for these sections.

## Round 9: adversarial pass on p-adic Schanuel §8 (comparison of solution lengths), exponent bookkeeping tested, selection lemma reproved, C, 2026-12-13

Target: PS §8 (TeX L5958–7886), the one-reader step through which the contradiction in `thm:main` runs (PROOF_MAP weakest links, "Medium"). Third look by C, this time aimed at the explicit exponents and at the order of limits, not at the algebra already rebuilt twice.

**1. Exponent bookkeeping (`tools/ps_exponents.py`, 200,000 random parameter draws, ALL PASS).** The chain is: α = 1 − γ/4, c = γ/8 (L3622); 0 < a₋ < a₊ < min(1−α, c)/100 = γ/800 (L6046); 1 − 3a₊ ≤ s ≤ 1 − 2a₊; C′ε < a₊ (L13120). Checked:
- (1 − γ/4)α > 1 − γ and (1 − γ/4)(1 + c) < 1, the two facts behind (approx:k), for every γ in (0, 1].
- Depth order deep (C_j k) > ramp (k^s) > guard (k^a H_k) > arc (c_* k^a), with s > a.
- a − s ≤ 4a₊ − 1, then the Common 1 ramp bound k^{C′ε+a−s}(k^α + k^{α+6a₊}) ≤ k^{α+10a₊+C′ε−1}, and α + 10a₊ + C′ε − 1 < α + 11a₊ − 1 < 0 (L13182, L13213).
- The Common 1 k⁻¹ term, the Common 2 ramp bound k^{10a₊−1}, the arc ramp bound k^{9a₊−1} (from s ≥ 1 − 3a₊) and the arc t-slope term k^{a₋/2−a} ≤ k^{−a₋/2} (from H(t) ≪ k^{a₋/2}, (frames-arc-cost) L9878, depth c_* k^a).
- Guard: e₀(log k)^C / H_k with H_k = (1 + e₀)² exp(√log k) tends to 0 for any e₀ ≥ 1 and every fixed C, so the growth of e₀ = [E₀:Q] = k^{o(1)} never matters.
- Product rule for (comparison-coeff) (L6247): the number of mesh pairs is at most exp(Σ(K + m + m′))·Π(1 − e^{−1/e_j})^{−1}, so slope +1 and the stated offset suffice. Checked on 20,000 random meshes; also proved by hand (each term of the count is ≤ exp(K + m + m′ − (I + m))).

**2. Selection lemma `lem:limits-phase` (L7320), reproved from scratch.** The weak-* limit of the conditional cylinder probabilities exists along one subsequence (L¹ separable, countably many cylinders), and gives laws ν_θ off a null set. The key implication ν_θ(D) > 0 ⇒ f_{B,D}(θ) > 0 for arbitrarily large B follows by testing against the indicator of {f_{B,D} = 0 for all B ≥ N}. The mixture puts mass ≥ c on {x_j = 1} for each j, hence ≥ c on "infinitely many ones"; the support of ν_θ has full mass, so a string in both exists; its prefixes give B_l. Every step holds. The lemma is correct as stated, and its use with c = 1/2 matches the thresholds K_m in the proof of `prop:limits-selection` (L7560).

**3. Order of limits.** The cloud ultrafilter is chosen *after* the sequence B_l (L7571–7581), so it can contain the selected indices; nothing is fixed too early. The number of receiving embeddings is bounded (one per α with |α| ≤ d, d fixed, `lem:kummer-grid` L3846), so the union bound over requests costs a bounded factor. The type-2 averaging is applied to the conditional failure probability given the embedding, which is a [0, 1]-valued function of the embedding alone, as (kummer-average) requires. Table `tab:limits-order` matches the proof.

**4. Quotient readings (L7660–7690).** The borrow count gives at most 2^m alternatives, so conditional entropy ≤ m log 2 and the change-of-law error 2U√(m log 2 / r_*) tends to 0 at fixed U, m as r_* = log k → ∞. m is bounded for a fixed test. Correct.

Verdict: no gap. PS §8 stays one reader (C, now three passes); still Astra's first item.

## Round 9: adversarial pass on the Mumford–Tate reduction and corollaries (`sec:descent`, `sec:one`), C, 2026-12-13

Target: the MT corollaries (one reader in the weakest-link audit) and the short deduction of `thm:mt` from the normalizer criterion, with a different route in mind: the abstract example the introduction raises itself (Sym³: SL₂ ⊂ Sp₄, both with scalar commutant).

**Reduction (L243–380).** Rebuilt the descent step by a slightly different order. Every operator c_g in the span S preserves Lie(D^der), so R_{Q₂} normalizes D^der; an element of Lie R acts on the semisimple Lie(D^der) by a derivation, which is inner; after subtracting it, the remainder commutes with D^der and with Z(D)° = Z(M_{Q₂})°, so lies in the common commutant and hence in Lie Z. So R_{Q₂} = D. Then the normalizer criterion makes M normalize every factor of D^der, a complement ideal of Lie(D^der) in Lie(M^der) would commute with D, hence lie in the commutant of M, hence be central in a semisimple algebra, hence zero. With equal centers M = D. The Sym³ example is excluded at exactly one place, normality: SL₂ is not normal in Sp₄, and the criterion is what forces it. No gap.

**1-motive reduction (L1320–1420).** Rechecked that ad(e) is invertible on weight-lowering maps (eigenvalues −1, −2) and that (0, [d − h, e]) ∈ L_H gives d − h ∈ U_H. Correct.

**Periods corollary.** Lower bound from Monodromy `thm:period-orbit` (rebuilt three times, round 9) at G = G₂, which equals MT by `thm:mt`; upper bound Deligne. Sanity cases: CM elliptic curve, dim MT = 2, agrees with Chudnovsky's theorem; non-CM, 4; E × E′, 7. No known result disagrees (LITERATURE.md §4).

**Integral corollaries.** Checked Cadoret–Moonen Theorem A against the paper's paraphrase: same hypothesis, same two conclusions, and the Hodge-maximal condition is stated correctly (LITERATURE.md §4).

Verdict: no gap. The MT corollaries now have a literature check on top of C's line-by-line read, still one reader.

## Round 9: adversarial pass on the Leopoldt paper's Part III applications (four exponentials, Gross's order and leading term), C, 2026-12-13

Target: LP Part III (L5325 onward), one reader in the weakest-link audit. Different angle from round 6: test each deduction for a hidden hypothesis, and check the external inputs.

**Logarithm normalization (L200–220).** The theorem is stated for Q-independent *logarithms* under log_p p = 0. Checked that no corollary silently switches to independence of the numbers themselves, which would be false (α = p). The prime-logarithm corollary needs Q-independence of {log_p ℓ}, which holds because ±p^Z is the kernel of log_p on Q^×. Correct.

**Four exponentials (L470–500 and L5434–5458), reproved by a second route.** If all four values are algebraic, the entries x_i y_j satisfy det = 0. Expressing them in a Q-basis of their span, the theorem makes the determinant of a 2 × 2 matrix of rational linear forms vanish identically. I did not follow the paper's change-of-basis step; instead I used the classification of linear spaces of 2 × 2 matrices of rank ≤ 1 (over any field, such a space has a common kernel vector or a common cokernel vector). A rational common kernel vector b gives x_i(b₁y₁ + b₂y₂) = 0, a common cokernel vector a gives (a₁x₁ + a₂x₂)y_j = 0, each contradicting one independence hypothesis. Same conclusion as the paper. The convergence condition |x_i y_j|_p < p^{−1/(p−1)} is exactly what makes log_p ∘ exp_p the identity there. Correct.

**Gross's order of vanishing (L5721) and leading term (L6924).** Checked the logic, not just the algebra: (1) L(χ, 0) is algebraic (Siegel–Klingen; for F = Q the Hurwitz value ζ(0, a/f) = 1/2 − a/f) and nonzero; (2) ord ≥ r from Wiles/Snaith and Spiess; (3) the coefficient of s^r is DKV's formula, which holds whether or not the regulator vanishes; (4) the regulator is nonzero by the paper's `thm:regulator-ranks` (local-norm logarithms span the sum-zero hyperplane), which is the only new input. Rechecked the normalization d(V) = (−1)^r Π f_v⁻¹ det(λo⁻¹ | X) and that it cancels against A(χ) = (−1)^r L(χ, 0) Π(1 − χ(v)) Π f_v, so a_p = ι_p(A)R_p. The paper's remark on DKV p. 836 note 1 (the product should run only over v with χ(v) = 1) is right: other places contribute nothing to X.

Verdict: no gap. The external inputs are used within their stated hypotheses (LITERATURE.md §7). Still one reader.

## Round 9: the one-target assembly of the Lean effective abc route (`Effective/Criterion`, `Assembly`, `Price/`, `Fold/`), C, 2026-12-13

Coordinator item 1 and item 5. This was the last piece of the formal abc route with no paper behind it. Full write-up: [nodes/B0-assembly.md](nodes/B0-assembly.md).

- **Price obstruction.** Rebuilt: an exhaustion over N = exp(1000nB) positions, where at each position the single target wins (`price_jump`) and a new transfer lemma moves all but 1/(2m_*) of the jump to some prime replacement. The transfer lemma is proved by one use of the placewise menu with gauge log|M|_v − A·arch (M the product of the primes; mean −A by the product formula; 0 approximates at infinite places because log M ≥ 5A; V_ℓ approximates at the one finite place where ℓ is a nonunit), then tensor-power amplification with n = ⌊fee/c⌋ + 1 to make the fixed fee 300(w+1) smaller than c. Complete without the unreleased `lem:price-transfer`.
- **Folding.** Rebuilt: one network serves the target and every replacement, because replacements use the same permutation on masks reduced mod ℓ^s. The pad repair writes x^−1y ≡ 1 mod ℓ^s as a word with parameters divisible by ℓ (roots of step w scale by ℓ^w, w ≤ s, which is why the congruence is mod ℓ^s), and each Hermite letter is ≡ matrix(0) mod ℓ, invertible since m < ℓ. Expansion accounting: j ≤ X^2 steps of word length ≤ X give qX^603 ≤ qX^610 and leakage X^−37.
- **Constants.** Fifteen scale inequalities reduced to exact integer comparisons; `tools/b0_assembly_constants.py` passes at s = 10^10 and 10^12 (four are immediate by inspection and marked so).
- **Inputs.** Six released library pieces (box transport, decoder, menu and `val_tpow`, `price_jump`, `Polar.signs`, the rational interface), each matched to its abc paper section.

Verdict: no gap. With B0-line-proof.md, every new piece of the formal abc route now has a paper proof. Still no Lean build.

## Round 9: adversarial pass on the Zilber–Pink rank argument's scales (`sec:parameters`, `sec:J1`, fine returns, window concentration), C, 2026-12-13

Coordinator item 5: the ZP comparison theorem's core still has one reader, so I attacked its exponent bookkeeping, the place where a slip would most likely hide.

- **Order of choices.** g and ξ (from the representative) → κ > g → ξ′ with max(g, ξ′) < κ(1 − ξ′) and ξ′ < ξ (L10908) → ε < ξ′ (fine returns, independent of the field and the cover) → λ with 30λ < 1 − g/κ, 21λ < ε, κλ < ε (L11974) → α = 1 − 8λ, β* ∈ (1 − 2λ, 1 − λ) → d₀, n → the cover of degree ≤ k^λ, chosen last. No choice depends on a later one; the cover enters fine returns only through the factor b, and ε was fixed before it. No circularity.
- **Fine-return chain (L11004–11007) rederived.** e k^{1−ε}δ_S > k^{1−ε}ρ/8 > (1/8)k^{ξ′−ε}(M + u^{ξ′}) ≥ h(A) + u^ε for large k, using eq:ball-concentration and ε < ξ′; the u^{o(1)} losses in h(p) ≤ u^{o(1)}h(A) + u^{o(1)} are absorbed by k^{ξ′−ε} = u^{κ(ξ′−ε)+o(1)}.
- **J1 budget is exactly tight.** With b ≤ k^λ the budget needs 1 + λ − ε ≤ 1 − 20λ, i.e. ε ≥ 21λ, which is precisely the paper's condition 21λ < ε. The second summand k^λ = u^{κλ+o(1)} ≤ u^ε uses κλ < ε. Every other use has slack: J6 total k^{2λ}H ≤ δk^{1−18λ} < (δ/2)k^{1−8λ}; H ≤ δk^α; β* > max(7/10, (1+α)/2) = 1 − 4λ; window concentration needs 1 + α − 2β₋ < 0, which is the same inequality; η ≥ 1 − β* ≥ λ; the active frame bound needs β* > g/κ, which follows from 30λ < 1 − g/κ; the §L step needs c + δ′ + β* − 1 < 0, true by the choices c < 1 − β*, δ′ < 1 − β* − c.
- **Test.** `tools/zp_exponents.py` draws 200,000 admissible parameter sets in the paper's order and checks all thirteen inequalities: no failure. It also reports how large log k must be for the J6 constant (log k ≥ log(2C²)/(10λ)), which is harmless since k → ∞ with u at fixed λ.

Verdict: no gap. The one tight spot (21λ < ε) is stated exactly as needed.

## Round 9: the Lean saturation and recovery files of `Line/` read line by line against the paper proof, C, 2026-12-13

B0.md listed these as the part of the formal route not read line by line. Now read, against [B0-line-proof.md](nodes/B0-line-proof.md) §6:

- `Saturation.lean`: the inductive `Sat` is exactly (S) of the note (closure under δ and under u·z = b·x + c·y with lower u, b, c and v⁺(b), v⁺(c) ≤ v⁺(u)). `plus` is (S1), `on_word` is (S2), `lower` follows from (S2) with one-letter words. `eliminate` is (S3): I recomputed the tangent case, (Lh)·G − δa·T(h) = a·((Lh)δf − δa·h) = a·(T(δh) − δT(h)), so the correction is a legal `combine` with u = a, b = Lh, c = −δa; and the `combine` case, u·T(z) = b·T(x) + c·T(y), using that lowers pass through words.
- `ValuationInduction.lean`: `Sat.bound` is (S4) with the same induction on the word set, the same top word, the same doubling of degree (stability asked at 2^{|T|}d), and the same three estimates (v(z) ≤ v(a) + v(f) + c, v(Lh) ≤ v⁺(a) ≤ v(a) + c, ultrametric split of a·h). `word_bound` is (W) via δ^p = level-k tangent. `advance` is (Adv): top nonzero word for the 0 part, a terminal norm-preserving word plus `recover` for the μ_k part.
- `GaussDerivation.lean`: `μ_tangent` and `μ_free` are (tangent) and (free), tested on variables by `mvGauss_derivation_le`. `μ_recover` is (recover): degree < p^{k+1} forces slots ≤ k; a Gauss-maximal monomial must contain some slot (i, k) or the level-k and level-s radii agree on it; its exponent is < p, so the partial derivative keeps the coefficient up to the unit m(i,k) ∈ K^×, at radius 0.
- `ValuationBounds.lean`: the `Data` interface lists exactly the six properties the note uses, and `Estimate` is Proposition E with ∀ᶠ p after σ, s, M, L, k.

Verdict: no mismatch. Every file of `Line/` has now been compared with the paper proof.

## Round 9: B0 assembly trap check, equal-height predecessors in the price jump, C, 2026-12-13

Adversarial follow-up to the one-target assembly note. The paper's assembly has geometrically growing heights; the Lean route puts up to N − 1 replacements of equal height T·X^995 before the target, with N = exp(1000nB) ≫ Λ = 1 + 64 s m_*. If the price jump needed the total height of all predecessors, per-predecessor separation would fail by a factor of about N/Λ. Checked in the released `Cost/Stack.lean` and `Cost/MarkedResult.lean`: the stack is a direct sum indexed by label, so entry bounds take a maximum over labels, and `old_abv` uses only Λ·h_j ≤ h_i for each j. The only "sum" is over the m − 1 tensor copies of U in X_m (abc outline L640–643), which costs ζh_i/4 in total. **No gap**; recorded in [nodes/B0-assembly.md](nodes/B0-assembly.md) §4.

## Round 9: Lean soundness rescan of all comparator targets (import all fix, dependency patches, metaprogramming), C, 2026-12-13

What I did. I rescanned the formal side for anything that could let a Lean proof pass without the kernel checking it. This is a source scan, not a build; the build is still an open item.

1. Fixed a bug in `tools/leanclosure.py`. Its import pattern missed lines of the form `import all X`, so those modules were dropped from the closures (they showed up as a fake external root called `all`). The corrected closures are slightly larger: ERH 1075 to 1080, Vojta 1257 to 1266, Schanuel 5983 to 5984, p-adic Schanuel 6304 to 6305, EffectiveVojta 1271 to 1328. Nothing new was found in the added files.
2. Took the union of the closures of the solution modules of every comparator challenge in the 382 to 384 families: 18 challenges, 17 modules (both e and π challenges share `Exponential.EulerPi`). They are both abc mains, the ERH FormalConjectures file and `ExtendedRiemannHypothesis.Main` (which carries Hecke and Artin), Schanuel and its Discrepancy file, `EulerPi`, `FourExponentials`, the four MixedTate modules (`HoffmanBasis`, `RiemannZetaValues`, `ZagierMZV`, and `NumericalPeriods`, the solution of the complex logarithms challenge), p-adic Schanuel, p-adic logarithms, Vojta main, EffectiveVojta and EffectiveZilberPink. That union is 15,723 files. For extra coverage I added the three challenges whose papers are not in these families (UnboundedVojta, MinimalFourTermException, SharpHigherABC); the union of all 20 modules is 16,028 files. Script: `tools/union_scan.py`, with the module names as arguments, taken from each challenge's `.json`. The only outside imports are Lean core and Mathlib. (My first run's list had left out ZagierMZV; rerun with the full list, same hits.)
3. The lakefile applies compatibility patches to eleven dependencies from another organization (iut, tate-curves-theta, genl, heights, pi1, orbicurve-cores, oka, tempered-fundamental-groups, elliptic-curves, formal-schemes, belyi). None of them is imported anywhere in the union, so they cannot affect these theorems. Mathlib is the upstream repository at a pinned commit, with the pinned Lean toolchain v4.34.1.
4. Hits, after removing comments:
   - No `sorry`, `axiom`, `native_decide`, `implemented_by`, `extern`, `unsafe`, `ofReduceBool`, `debug.skipKernelTC`, `addDecl`, `addAndCompile`, `setEnv`, `run_elab` or `run_meta`.
   - `admit` occurs in four files, and in each it is a name (a lemma called `admit` and a structure field called `admit`), never the tactic. A search for the tactic form found nothing.
   - One `run_cmd` in EffectiveVojta.SolverTheorems. It clears the auxiliary lemma cache and adds nothing to the environment.
   - Nine `opaque` definitions. Each has an explicit witness, and the ones that carry a specification put it in a subtype together with its proof, so nothing is assumed.
   - 42 files with `partial def`. All are tactic or search code running in the meta level; a partial definition cannot be unfolded by the kernel, so it cannot prove anything false.
   - About 200 files define macros, syntax or elaborators (custom tactics). These build terms that the kernel still checks.
   - The `set_option` lines are all elaboration settings (heartbeats, transparency and similar); none skips kernel checking.

Verdict. The source scan finds no way for these formal targets to be accepted without a kernel check, and they depend on nothing outside Lean and Mathlib. What this does not show: that the files compile, and that the statements in the comparator files match the theorems (that second point was checked earlier for Schanuel, RH, GRH, ERH and abc).

## Round 9: adversarial pass on Zilber–Pink §B (packet obstruction and fine packets), C, 2026-12-13

Why this step. The Zilber–Pink comparison theorem still has one reader, and §B is where the arithmetic input enters: it produces one algebraic point whose conjugates fall on every prescribed sheet with small height relative to the mass on each sheet. I reread `lem:packet-obstruction` and the positive-dimension proof of `lem:fine-packet` (ZP TeX L10703–11082) trying to break each inequality.

`lem:packet-obstruction` (resultant descent).
- Passing to a factor. The per-degree values of L can be negative at a factor (the sup on the small polydisk can exceed the coefficient maximum when t is large). The selection still works: if the weighted average is A and the maximum is O(H), the factors with value at least A/2 carry weight at least A/(2·O(H)) = k^{-o(1)}, and negative values only help. Checked.
- Normalizing a coefficient of maximum modulus to exactly 1 makes the affine and projective coefficient heights equal, because that coefficient has absolute value 1 at every place. Checked.
- If m were u^{o(1)}, P would be low and |P(t)| ≤ exp(−m k^{1−o(1)}). Since k = u^{κ+o(1)} and κ > g, this is below exp(−u^{g+c}) for a standard c > 0, so it is negligible in the sense of L2702, contradicting independence. Checked.
- q_0 = ⌊L/(8rH)⌋ is infinite and q_0 < n, because L ≤ m(H + u^{g+o(1)}) = mH(1+o(1)) and n ≥ m/r. Checked.
- The first q_0 Sylvester rows: an entry in row d is a coefficient of index at most d+1 (the derivative shifts by one and multiplies by at most n), so its log modulus is at most −L + q_0H + log n ≤ −L + L/8 + log n ≤ −L/2. Checked, and tested numerically on 540 random toy matrices (`tools/zp_sylvester.py`): every entry bound holds and log|Res| stays below the Hadamard form of the paper's bound in every trial.
- The gain q_0L/2 ≥ L²/(16rH)(1−o(1)) ≥ m²k^{1−o(1)} beats both the Liouville loss m²u^{o(1)} and the other rows' m²u^{g+o(1)} = m²k^{g/κ+o(1)}, since g/κ < 1. So J satisfies the descent hypothesis with degree 2m² in r−1 variables; in zero variables L = 0. Checked.

`lem:fine-packet` in positive dimension.
- The section of j(𝓗 + P_0 + [2]) with sup norm at most one gives an integer polynomial of degree 2j with h(P) ≤ m u^{ξ'} (Cauchy on the unit polydisk, f ≥ 0) and, on the small polydisk where f = 1, L(P) ≥ (1−o(1)) m k^{1−ξ'}/2. Because max(g, ξ') < κ(1−ξ'), the term k^{1−ξ'} dominates both u^{ξ'} and the coordinate growth u^{g+o(1)}, and k^{1−ξ'}/2 ≫ k^{1−ξ} since ξ' < ξ. This contradicts the obstruction. Checked.
- The half-mass on π^{-1}(𝒟) holds even if 𝒟 meets its conjugate, since ∫f ≤ ∫_𝒟 f + ∫_{𝒟̄} f = 2∫_𝒟 f. Checked.
- The cover has degree 2e over the base model (degree two from Q to K in the function field), so the projection formula leaves M unchanged and divides the test mass by e: I([f_S]) = 2∫ψ/(2e) > ρ/(3e). Checked.
- After approximation within ρ/(12e), h_{[f_S]}(w) > ρ/(4e) and h_{[f_S]}(w) ≤ 2δ_S(q), because f_S ≤ 1 lives only on the sheet's copy and its conjugate. Then e k^{1−ε}δ_S > (1/8)k^{ξ'−ε}(M + u^{ξ'}) ≥ M + 1 + u^ε ≥ h(A) + u^ε for standard ε < ξ'. Checked. The r = 0 case needs ε < κ(1−ε), and one ε serves both cases.

Verdict. No gap. The two places I expected trouble (negative factor values in the averaging, and the overlap of the polydisk with its conjugate) are both handled by the argument as written.

Addendum, the first user of these lemmas, `thm:low-comparison` (L11687–11806).
- Transcendental case: if every large N had an algebraic ξ of degree and height at most N with |z − ξ| < exp(−N⁴), the approximants at N and N+1 would be within 2exp(−N⁴) of each other, while two distinct algebraic numbers of degree and height at most N+1 differ by at least exp(−O(N³)) (Liouville in the compositum, degree at most (N+1)², height at most 2N+3). So they coincide from some point on, and z would be algebraic. Checked.
- With N as the new scale and g = 4, a negligible low value at z would give a low algebraic point within exp(−N^{4+c}) of z, below the separation exp(−N⁴). Checked. Independence passes to z² by substituting X² in a low polynomial. Checked.
- Algebraic case: a non-low algebraic z with polynomially bounded degree and height is not a root of any low polynomial (else the root bound makes it low), and Liouville makes every nonzero low value at z have moderate inverse once g is large. If the degree or height exceeds every power of u, rescaling to that quantity reduces to the first case. Checked.
- The test: the squaring map has degree e = 2[E:K] = u^{o(1)}, the two branches ±z are separated because z has moderate inverse and the disk radius exp(−k log k) is far below it, and the sizes at the two packets differ by exactly 2η_+ (active index 1 at +z, 0 at −z, other terms equal). Checked. No gap.

## Round 9: adversarial pass on Zilber–Pink §M1 (orbit estimate and the invariant-subspace test), C, 2026-12-13

Why this step. `prop:orbit` is what makes the comparison torsor in `thm:period` effective: it bounds the size of a rational basis of the span of an arithmetic orbit and the index of that span in its saturation. It feeds the jet bounds in §J as well. One reader so far (C). I reread the deduction and `lem:orbit-density` (ZP TeX L11274–11463), looking for a counting slip or a choice made in the wrong order.

The deduction of `prop:orbit`.
- Initial choice. e has subpower size, so its content has 2-adic valuation o(m) with m = ⌈log₂u⌉, and D = e^⊥ works with j = o(m). Checked.
- Minimality. If the character bound failed for every standard ε, saturation gives a nonzero annihilating row f of subpower size. Its content c has ord₂c = o(m), the odd part is a unit on the dyadic group, and f/c is primitive, so 2^{ord₂c}Δ lies in (D ∩ ker f)[m], a subpower space of smaller dimension with j still o(m). This contradicts minimality. Checked.
- Counting. The annihilator of L_e in (Z/2^m)^n has 2^{mc + Σ min(l_i, m)} elements (Smith normal form), and |Δ_*| ≤ 2^{nj}|2^jΔ_*| ≤ 2^{nj}|D[m]|. Both facts tested by brute force on 300 random small cases, with no failure (`tools/zp_orbit_snf.py`). Since D is stable and lies in e^⊥, it annihilates Γe, so dim D ≤ c. Then m(c − dim D) + Σ min(l_i, m) ≤ nj = o(m) forces c = dim D and every l_i = o(m), so the index is 2^{o(m)} = u^{o(1)}. Checked.
- The reduction from the polynomial to the subpower statement (raise the scale until the inputs are subpower, and if the index or basis size beats every fixed power, rescale to it) is the same overspill pattern used throughout the release. Checked.

`lem:orbit-density`.
- If the stable depth l exceeds m, replacing u by 2^l and Δ by D[l] keeps every subpower bound (u only grows) and the character bound holds with ε = 1/2, since a row killing D[l] is divisible by 2^l. Checked.
- The orbit of R = D[l+s] has at most 2^{n²s} elements (at most n basis lifts, each with 2^{ns} choices once the reduction mod 2^l is fixed). With s = ⌈τ log₂k⌉ and τ < 1/(2n²), coarse returns give mass at least k^{−n²τ−o(1)} > k^{−1/2}, so the measurement theorem applies with α = 1/2. Checked.
- At gR. Because g attains the minimum valuation l of the off-diagonal block, one quotient row maps gR onto the full depth-s subgroup of a rank-one wire, whose leftmost s digits are cold for A negative enough. An arrow would make them hot, of size 2τ > 0. Checked.
- At R. A character on D[h] that kills Δ is given by an integer row that also kills Δ inside D[m], so the hypothesis bounds its norm by u^ε = k^{ε/ν}, which beats k^{w−A} once ν(w−A) < ε. A row that vanishes on D[m] has norm at least 2^m, which is even larger. So the marker test makes the quotient hot and the test passes at R. Checked.
- Order of choices. A and w are fixed first (coldness of one fixed rank-one target, and the inclusion arrow), then ν, then B, all before the embeddings are selected. No circularity. Checked.

Verdict. No gap.

## Round 9: adversarial pass on Zilber–Pink §T5 (the reverse estimate over places in window concentration), C, 2026-12-13

Target: the end of `prop:windowconcentration` (ZP TeX L10400–10587), where the product formula enters `thm:period`. This is the one place in §T where an archimedean measurement is controlled by arithmetic, so a sign slip or a lost factor here would break the comparison core, which still has one reader (C). Round 6 rebuilt the constants. This pass checks the direction of every inequality and the bookkeeping of weights.

1. **Bridge inequality direction.** The bridge (T02 Prop A.12) bounds the weighted sum of E P_v − H_h over all places from below. The paper replaces P_v − H_h at finite places by λ log F_v, which is larger (the comparison gap at v is nonnegative), so the lower bound survives. Correct direction.
2. **From the bridge to (eq:winbridge).** Writing out Σ_{v|∞} n_v Δ_v and inserting the bridge gives λ Σ_v n_v (p b_v + a′_v(i+j+pm₀)) + (λp/2)(log d_* − log d₀) + 2m_p + O(λ²p log d₀/g). With archimedean weights summing to one, the dimension leftover is (λp/2) log q, which vanishes per copy as λ → 0. The a′_v term is O(H)·λ(i+j)/p ≪ (R/S)H by (eq:winpenalty); ~~λm₀H also vanishes with λ~~ [corrected 14 Dec after Astra's note: λD ≍ η√ρ (eq:gate-modes, L9054), so λm₀H = O(√ρ·H) = O((R/S)H), which does not vanish with λ at fixed k, n, η but is still small enough; my own earlier entries already said λm₀ = O(√r)]. The 2m_p term is O(E_h − E_{h+2g} + g), and λ²log d₀/g = O(ρ/√ρ) = O(√ρ). This is (eq:winbridge) with nothing missing.
3. **Discarded places.** Places with a′_v ≥ S/2 have total weight at most 2Σ n_v a′_v/S = O(H/S), by Markov. They are charged only to the failure probability, after division by the packet mass δ.
4. **Poisson step.** On a disk, the Poisson kernel at radius ratio e⁻¹ is at least (1 − e⁻¹)/(1 + e⁻¹) = (e − 1)/(e + 1). Since V_h ≤ L_{h,v} on 𝒯₀ by (eq:winupper) and V_h is subharmonic in each variable after the pole correction, iterating in s and w gives c²·E_{𝒯₀}(L − V) ≤ L − sup_{𝒯₁} V. The direction is right: the nonnegative function L − V is averaged on the outer torus and bounded at the inner one. Tested on 400 random two-variable polynomials (`tools/zp_poisson.py`): no failure.
5. **Aliases.** p² equispaced angles against frequencies and pole allowance of size O(p) leave no alias shifted down by p² once p is large at fixed data; the rest have value per copy tending to −∞ by the geometric tail of (eq:winupper).
6. **Final scale.** Dividing by R = k√ρ and δ: √ρ/(Rδ) = 1/(δk) and (R/S)H/(Rδ) = H/(δS) ≤ k^α/S, and 1/(δk) ≤ k^α/S since S ≤ k. Markov at tolerance τ/P with P/τ = O(k/(τS)) gives probability O(k^{1+α}/(τS²)) → 0 because 1 + α − 2β₋ < 0. Same as round 6.

Verdict: no gap. Every inequality in the reverse estimate points the right way, and the weights are counted once.

## Round 9: adversarial pass on ERH Appendix A (primes in short intervals, `cor:short`), C, 2026-12-13

Target: ERH TeX L11481–11640, one reader (C, round 6). It is a consequence drawn after `r:main`, not a step of the proof, so nothing else rests on it. But a wrong corollary would still be a false claim in the release. This pass checks each estimate and compares the end results with what is known under GRH.

1. **Against the literature.** For F = L = ℚ the condition reads h ≥ c√x(log 2 + log(x/h)), so h of order √x log x, which is Cramér's interval under RH. With h = x the condition is x ≥ c²H_L², the least prime in each Frobenius class ≪ (log D_L)², which is the known GRH bound (Lagarias–Montgomery–Odlyzko). The error √x(H_L + n_L log(1/η)) is the smoothed form of Lagarias–Odlyzko's √x(log D_L + n_L log x). Nothing here is stronger than what GRH is known to give.
2. **Zero count.** For a strip zero ρ = β + iγ and |γ − t| ≤ 1, Re 1/(2 + it − ρ) = a/(a² + (t − γ)²) with a = 2 − β ∈ [1, 2], which is at least 2/5, so the paper's 1/5 holds with room. All terms of the paired Hadamard sum are nonnegative, so the count per unit interval is O(H_L + n_L log(2 + |t|)).
3. **Mellin bound and the sum over zeros.** W is supported in [1, 1 + η], so |M| ≤ η·O(1) on −1/2 ≤ σ ≤ 2, and each integration by parts in log u trades 1/η for 1/|t|, giving η(1 + η|t|)⁻³. Summing η(H_L + n_L log(2 + |k|)) over |k| ≤ 1/η and the cubic tail beyond gives O(H_L + n_L log(1/η)), times |x^ρ| = √x on the critical line.
4. **The line Re s = −1/2.** Σ over χ of [B:ℚ] is |U|[B:ℚ] = n_L, and the conductor–discriminant product is D_L, so the line integral is O(x^{−1/2}(H_L + n_L log(1/η))). The trivial zeros at s = 0 have total order O(n_L) and are weighted by M(0) = O(η).
5. **Deleted terms.** Powers p^j, j ≥ 2, carry coefficient at most n_L log p, and Chebyshev gives O(n_L√x). Ramified primes give at most n_L log D_L. For x ≥ H_L² both are O(√x H_L). For x < H_L² the paper bounds the deleted terms by a nonnegative majorant, at cost O(ηx + ...); the ηx term is at most x < √x H_L, so it is absorbed. In that range the lower bound statement is vacuous, since h ≤ x < c√x H_L, which is consistent.
6. **Positivity at ramified primes and the lift count.** Only characters trivial on the inertia group I contribute, and Σ over (U/I)^ of χ(a^j g⁻¹) = |U/I|·1{a^j ∈ gI} ≥ 0. For an unramified degree-one prime with Frobenius a, the degree-one primes of B above it are the cosets bU with b⁻¹ab ∈ U; those with Frobenius g number |{b : b⁻¹ab = g}|/|U| = |Z_G(g)|/|U| when a ∈ C (the set is stable under right multiplication by U because U = ⟨g⟩ centralizes g). Weight |U| gives |Z_G(g)| = δ_C⁻¹.
7. **Final count.** With w ≥ 0, ∫w = 1 and η = h/x, the normalized sum is at least h/2 once c is large, and each prime contributes at most ‖w‖_∞ log(2x)/δ_C, so the count is ≫ δ_C h/log(2x).

Verdict: no gap, and the corollary agrees with the known consequences of GRH.

## Round 9: adversarial pass on Zilber–Pink §family (one section for all optima, `lem:common`, `thm:reduction`), C, 2026-12-13

Target: ZP TeX L949–1168, part of the Shimura presentation, which still has one reader (C). This is where the uniform bound over all complex subvarieties of degree ≤ d is reduced to one variety X_d over ℚ̄, so a counting slip here would make the main theorem non-uniform. Different angle from round 6: check each inequality's direction and every place where a choice must come before another.

1. **Monotone drop used twice, both ways right.** `lem:gain` says a(A) − a(πA) ≤ a(B) − a(πB) for A ⊆ B. First use: A = {b_{i−1}} × W_i inside B = T_i, forgetting x_i, gives a({b_{i−1}} × W_i) − a(b_{i−1}) ≤ Δ_i(T). Second use: A = {c} × Z_i inside {c} × W_i, projecting to the last factor, gives a({c} × W_i) − a({c} × Z_i) ≥ a(W_i) − a(Z_i). Both match the paper.
2. **Equality for P.** Δ_i(P) = a({b_{i−1}} × Z_i) − a(b_{i−1}) needs a(b_i) = a(P_i). The points x_{j,Z} are chosen very general once, for all finitely many tuples at once, before the adaptive choice of Z_1, Z_2, …; since b is fixed, the requirement is very generality inside {b} × Z_1 × ⋯ × Z_i, which is a countable condition. So the later adaptive choices do not spoil it.
3. **Order of choices for T.** The list 𝓛 = Opt(R_m) is fixed before the steps, each Z_i avoids being a component of T_i(b_{i−1}) for every T in 𝓛, and T is built after the steps as a maximal-dimensional enlargement of P with δ(T) ≤ δ(P). Maximality puts T in 𝓛, so the step condition applies to this T. (eq:upper) is exactly δ(T) ≤ δ(P).
4. **The count.** Telescoping, a(T) − a(P) = a(T₀) − a(P₀) + Σ_i (Δ_i(T) − Δ_i(P)) ≥ Σ_i (1 + dim T_i − dim T_{i−1} − dim Z_i) = m + dim T − dim T₀ − dim P, with dim P = Σ dim Z_i. Since dim T₀ ≤ t = m − 1, this is ≥ 1 + dim T − dim P, against (eq:upper). The fiber inequality dim W_i ≥ dim T_i − dim T_{i−1} applies because b_{i−1} lies in T_{i−1} and T_i is irreducible.
5. **Degrees.** Projection to a subproduct does not raise degree (H^l J^{k−l}·D ≤ (H+J)^k·D by nonnegative multidegrees), and fixing coordinates is a linear section, so the components of T_i(z) have total degree ≤ deg T. If two T give the same optimum of 𝓧_b, it is counted twice on the right only, so the inequality σ(𝓧_b) ≤ σ(R_m) is safe.
6. **Universal family.** A projective variety D of degree ≤ d is cut out set-theoretically by forms of degree d: project from an (n − k − 2)-plane inside a general (n − k − 1)-plane through x that misses D (dimension count (n − k − 2) + k < n − 1 after projecting from x). The image of x is off the image hypersurface because the plane misses D. h = C(n+d, n) forms with h coefficients each gives t = h², and a finite surjective f: C → 𝔸¹ makes every complex coefficient tuple a fiber, so every closure Ȳ is some 𝓧_b.

Verdict: no gap. Every inequality points the right way and every very-general choice comes before the step that uses it.

## Round 9: adversarial pass on Zilber–Pink §numerical and §presentations (counting Chow forms, change of embedding), C, 2026-12-13

Target: ZP TeX L1170–1367, the rest of the Shimura presentation outside §family. These turn individual bounds (degree, field degree, height of each optimum) into the total degree bound F_S(d), and move it between embeddings.

1. **`lem:count`.** For a normalized Chow coordinate α of degree q ≤ Q, the primitive minimal polynomial has Mahler measure exp(q h(α)), so each coefficient is at most 2^q e^{qh} ≤ 2^Q e^{QH} ≤ 2^{Q+2QH} = A (e < 4). Polynomials of degree ≤ Q with coefficients in [−A, A] number at most Q(2A + 1)^{Q+1}, each with at most Q roots, so J = Q²(2A + 1)^{Q+1} values per coordinate, plus zero. A Chow form of dimension k and degree e has C(N+e, N)^{k+1} ≤ C(N+M, N)^{N+1} = L coefficients. Distinct optima have distinct normalized forms (the form recovers the projective closure, and Z is that closure intersected with X). Multiplying by (N+1)M pairs (k, e) and by M for each degree gives (eq:count). Checked by `tools/zp_count_check.py` (the A and L inequalities over small ranges, and coefficient ≤ 2^q·Mahler measure on 3,000 random integer polynomials).
2. **One bound B suffices.** The height of a ratio of two coordinates is at most the projective height of the vector, and the absolute degree of a coordinate is at most that of the Chow field, so M = Q = H = B is admissible.
3. **Atypical components.** dim Z > dim Y + dim T − dim A and S_Z ⊆ T give δ(Z) ≤ dim T − dim Z < dim A − dim Y. The converse with T = S_Z is as stated. So the three Pink formulations follow from a finite σ(Y).
4. **Change of embedding.** The graph closure over Z is a component of G ∩ (closure of ιZ × ℙ^{n′}), whose second factor has Segre degree C(n′ + dim Z, n′)·deg_ι Z ≤ C(n′ + s, n′)·deg_ι Z. Bézout bounds the component by g times that, and projecting to ℙ^{n′} does not raise degree. So F_{ι′}(d) = c·F_ι(c′d). Optima do not depend on the embedding.
5. **Small dimensions.** In dimension one a positive-dimensional Y has defect zero and every point is enlarged by Y without raising the defect, so Opt(Y) = {Y} and F_S(d) = d.

Verdict: no gap.

## Round 9: adversarial pass on Zilber–Pink §geometry (special closures in a product: central quotient, smallest subdatum, closedness, the gain lemma), C, 2026-12-13

Target: ZP TeX L518–945, the first part of the Shimura presentation. Mostly Pink's theory, reproved for the full class of mixed data. I checked that each adaptation keeps the hypothesis it needs.

1. **Domain dimension (eq:domain).** With Pink's sign convention the negative first index types are (−1,1) on Lie R, (−1,0) on Lie(W/U), (−1,−1) on Lie U. The pure part gives dim 𝒟_{H/W_H}, the real fibers W/U give half their real dimension as complex dimension, and U(ℂ) gives dim U_H. Total: dim Lie H_ℂ / F⁰. Correct.
2. **No compact ℚ-factor in M_ξ (`lem:subdatum`).** A ℚ-simple adjoint factor of L with compact real points has trivial Cartan involution, so its Lie algebra is of type (0,0) and the image of ξ in that factor is trivial. Then ξ factors through the kernel, a smaller rational subgroup, against minimality. This excludes only factors whose whole real group is compact, so Mumford-type examples with some compact real factors are not excluded, which is right.
3. **Closedness (`lem:closed`).** The image of Γ in P₀^ab(ℚ) is finite: units of a split torus form a finite group, and rational points of an anisotropic-at-∞ torus that are bounded at ∞ with bounded denominators are finite. Chevalley's line has stabilizer exactly H because H has no characters. Γv lies in a lattice, so a convergent γ_j h_j v is eventually constant; then the tail lies in one coset γ(H(ℂ) ∩ G_∞), inside which ΓH_∞ is a union of components and hence closed. This is Pink 3.8(a) with the derived group in place of the full group, and the adaptation only needs the two facts just checked.
4. **`lem:gain`.** k_ξ(H) is the difference of the dimension counts for H and πH, constant along the H-domain by conjugacy of the bigradings, and the kernel for M_ξ ⊂ H is a subspace of the kernel for H in each negative first index type. So a(A) − a(πA) ≤ a(B) − a(πB). The very general choices (y in B with πy very general, x in A with πx very general, lifted into the domain chosen for B) come before the comparison.
5. **Special closure of a point.** A very general point of an irreducible constructible Z avoids the countably many special subvarieties not containing Z, so a(x) = a(Z), simultaneously for finitely many projections.

Verdict: no gap. Together with the two entries above, every section of the Shimura presentation (§§geometry, family, numerical, presentations) has had an adversarial pass.

## Round 9: adversarial pass on Zilber–Pink §J3 (mean jet order, the change of lattice and the final contradiction), C, 2026-12-13

Target: ZP TeX L12057–12250, where the rank argument closes. Round 6 recomputed the formulas. This pass checks the order of the choices d₀, n, τ, the sign of the index term, and the final inequality with exact arithmetic.

1. **Jet codimension.** codim F_Q^j is at most the number of monomials of degree < j in r₀ variables, C(j − 1 + r₀, r₀). Summing over j ≤ n gives C(n + r₀, r₀ + 1) (hockey stick), which increases with r₀ for n ≥ 1, so the rank deficiency r₀ ≤ h − 1 gives C(n + h − 1, h). Checked for n < 40, r₀ < 12.
2. **The index term has the helpful sign.** In (eq:J-lower) the t log 2 terms cancel exactly and leave +2 log I/log k, which is nonnegative. So the enlargement of Λ to Λ′ only lowers the upper bound for h(F_Q), whatever the estimate for I. The enlargement is needed because the rows e_i = e∘g_i form a basis of U = (Λ′)^∨, so they separate every grade of Λ′, which is what the first inequality in the transport chain uses.
3. **Combination.** Size(Z₀) ≤ Σ_{i≤q} size(e_! Z_i) ≤ q(2B + 4Cd₀), against the lower bound 2Bq − 4Cd₀q + 2λh(F_Q) + 2 log I/log k, gives λh(F_Q) + log I/log k ≤ 4Cd₀q. The 2Bq terms cancel. The mean order bound 4Cd₀/λ does not depend on n.
4. **Order of choices.** A > 4C/λ is fixed first, then d₀, then n = Ad₀, then τ with τq² < λ (q depends on d₀), then m = ⌊τ log₂ k⌋, so the orbit degree 2^{mq²} ≤ k^{τq²} < k^λ. Templates and packets come after d₀ and n, as the paper says, so no bound uniform in d₀ is needed.
5. **Final contradiction, exactly.** C(Ad₀ + h − 1, h)/C(d₀ + h, h) ≤ A^h termwise (h − 1 − i ≤ A(h − i)); checked for A < 30, h < 8, d₀ < 60. Then n − C(n + h − 1, h)/C(d₀ + h, h) > 4Cd₀/λ as soon as (A − 4C/λ)d₀ > A^h. Verified in exact rational arithmetic at the first such d₀ for three parameter sets, up to h = 6 with d₀ about 6·10²⁰ (`tools/zp_jet_check.py`). A first version of my script used floating point and reported a false failure at the largest case; exact arithmetic confirms the paper.

Verdict: no gap.

## Round 9: adversarial pass on Zilber–Pink §§M2–M3 (`thm:qualMT`, the 2-adic image and the generic Mumford–Tate group; short generic tensors), C, 2026-12-13

Target: ZP TeX L11461–11683. One reader (C, round 6). Different angle: test the theorem against a known case where a naive version fails, and check what the level hypothesis does.

1. **What the theorem says.** For the systems in the paper, the Zariski closure of the 2-adic arithmetic image equals the generic Mumford–Tate group over ℚ₂. At a fiber this is the 2-adic Mumford–Tate conjecture for these systems, including the hard direction (a rational line stable under the arithmetic image is a Hodge line). So ZP relies, through its own proof, on a statement of the same strength as the release's Mumford–Tate paper. LITERATURE.md §6 now says so.
2. **Known trap: disconnected images.** For a CM elliptic curve over ℚ, the closure of the ℓ-adic Galois image is the normalizer of the Cartan torus, which is disconnected, while the Mumford–Tate group is the torus with scalars. A statement "on any base of definition" would be false there. The paper avoids this with its level convention: on level every element of the image is 1 + 4C over ℤ₂ (`lem:level`, L1602–1622), the closure of every cyclic subgroup is then connected, so the closure H of the image satisfies Γ ⊂ H° and is connected. In the CM example, adjoining the field of 4-torsion puts the image in the torus. The squaring step (g² − 1)v = 2(1 + 2C)(g − 1)v also uses g = 1 + 4C, so the same convention is used twice. Consistent.
3. **Direction of each inclusion.** MT ⊂ H: the determinant line of the equations of H through a fixed degree has stabilizer exactly H (Chevalley), is stable under the arithmetic image at an algebraic point, hence a Hodge line there by the second fiber assertion, hence Hodge at every point by density of algebraic points and closedness of the Hodge condition in flat frames. A Hodge line need only be stabilized, not fixed, by the Mumford–Tate group, which is what membership in H needs. H ⊂ MT: the detecting Hodge vectors are fixed by the arithmetic image at a point (first fiber assertion) and by geometric monodromy, and these generate the arithmetic image of the base by the fundamental exact sequence with the section from the point.
4. **Weight.** A fixed nonzero vector in Gr^W_m has a Frobenius eigenvalue 1, and Frobenius eigenvalues on Gr^W_m have weight m, so m = 0.
5. **Short tensors (`prop:small-tensors`).** Hodge vectors are the solutions of gv − v = 0 modulo the equation spaces, so minors bound them. Transport preserves the positive form pulled back from Gr^W_0, and a Gram determinant in a short rational basis is at least the reciprocal of its denominator, which turns the preserved length into a polynomial bound on coordinates.

Verdict: no gap. The level-4 convention is necessary for the theorem as stated, and the paper imposes it.

## Round 9: adversarial pass on Zilber–Pink §M5 (recovering the horizontal section, `prop:extension`), C, 2026-12-13

Target: ZP TeX L11821–11905, which closes `thm:period`(i).

1. **No poles on the resolution.** Along a boundary divisor of the resolution the pulled-back residue is a sum of commuting nilpotents with multiplicities, so nilpotent. A pole of order j > 0 with leading coefficient a gives −ja + Res(a) = 0 from the horizontal equation, so a is an eigenvector of eigenvalue j ≠ 0, impossible. Over exceptional divisors lying above interior points of S the bundle is the flat bundle itself and the local monodromy is trivial (S is smooth at neat level), so nothing new happens there.
2. **Degree independent of the resolution.** The map uses sections of π*𝒪(m) with no common zero (the monomials), is generically one to one (a graph over X°), so deg Z = (π*𝒪(m))^{dim X} = m^{dim X} deg X̄. No complexity bound on π is used, as the paper says.
3. **Jet order.** If a degree-Δ form is nonzero on Z, cut Z by general hyperplanes through the point down to a curve of degree ≤ Δ on which the form is still nonzero; Bézout on that curve bounds the vanishing order at the point by Δ·Δ. So testing through order Δ² decides vanishing on Z (Z is irreducible as an image of an irreducible variety).
4. **Inputs.** The initial value comes from `thm:low-comparison` (checked in the §B entry addendum) and the polynomial size of the transported vector from `prop:small-tensors` (entry above).

Verdict: no gap.

## Round 9: adversarial pass on Zilber–Pink §individual (choosing a point on an optimum, the dimension inequality, proof of `thm:main`), C, 2026-12-13

Target: ZP TeX L2943–3230, where `thm:period` is turned into the individual bounds of `prop:one`. Round 6 read it once.

1. **Measure count in `lem:sample`.** On a line in direction j, an interval of length τ^{1/4} that meets {|f| < τ, |∂_j f| > τ^{1/8}} keeps the projected derivative above τ^{1/8}/2, because τ^{1/4}e^{u^{C₁}} < τ^{1/8}/2 once r > C₁. So {|f| < τ} has length at most 2τ/(τ^{1/8}/2) = 4τ^{7/8} there, at most 2τ^{−1/4} intervals give 8τ^{5/8} per line, and Fubini gives 8τ^{5/8} in volume. Times the list length e^{u^{C₁}} this is e^{u^{C₁} − (5/8)u^r}, infinitesimal for r > C₁. The upper bound counts all of {|f| < τ}, a superset of the excluded set, so it is safe.
2. **Negligible to negligible.** At the chosen point, |f| < e^{−u^r} forces |∂f| ≤ e^{−u^r/8} < e^{−u^{r′}} for any standard r′ in (g, r). Since r > g strictly, such r′ exists. Countable saturation over the standard rationals r > g gives one point for all r.
3. **Grid avoidance in `lem:sample-ball`.** A product of at most e^{u^{O(1)}} hypersurface equations has degree e^{u^{O(1)}}, and a grid with more points per direction contains a point off all of them by successive univariate interpolation. Offsets k/N with N = e^{u^{O(1)}} have logarithmic height u^{O(1)}, as needed for the product formula lower bound.
4. **The rank chain.** dπ maps T_qT onto im dπ, and v ↦ dF(ξ) − η factors through dπ with rank d_Y on T_qT. So rk dπ = d_Y + dim(ker ∩ im dπ) ≥ d_Y + s, since the s corrected vectors have Ω_q(v) = 0 and independent base components. The upper bound uses π(T) ⊂ (base locus) × A with dim A = d_Z. Together d_Y − dim Y ≤ d_Z − s, so δ(Y) ≤ δ(Z) with Z ⊆ Y, and optimality gives Y = Z.
5. **Closing the contradiction.** Y = Z has low equations, so B ≤ u^{o(1)}, and `thm:period`(i) at b gives H ≤ u^{o(1)}; for infinite u, u ≤ u^{o(1)} is false. The order is right: B and H are defined from Z and b before the sampling.

Verdict: no gap.

## Round 9: adversarial pass on Zilber–Pink §listing (computing the optima and special closures, `prop:listing`), C, 2026-12-13

Target: ZP TeX L12733–12990, the algorithm behind `thm:list`.

1. **Separation and decision.** With n from `lem:point-tests`, an approximation within 2^{−n−2} has modulus below 2^{−n−2} when the value is zero and above 2^{−n} − 2^{−n−2} = 3·2^{−n−2} otherwise, so the threshold 2^{−n−1} decides. In the proof of the lemma, u = −log|P(c(x))| infinite at precision g = 0 makes |P| = e^{−u} negligible (any standard exponent c > 0 = g works), which gap then forces to vanish. Consistent.
2. **Certified transport.** The order-j iterated integral is at most b^j/j!, and once m + 2 ≥ 2b each later term is at most half the previous one, so the tail after order m is at most 2b^{m+1}/(m+1)!. Correct.
3. **Germ test.** Adding the derivatives of the generators suffices by Leibniz, the chain stops by Noetherianity, and an ideal stable under every horizontal derivation that vanishes at the frame point vanishes on the horizontal germ (all Taylor coefficients vanish). Correct.
4. **Chow form test.** For f with fᵀy = 0 and wᵀy = 1, (fwᵀ − wfᵀ)y = f(wᵀy) − w(fᵀy) = f, so substituting skew matrices times y runs over all hyperplanes through y. A spurious array still gives a closed set, and genuine forms give back their varieties.
5. **Optimality test.** A non-optimal candidate has an enlargement of maximal dimension among those of defect ≤ δ(A), which is optimal and so on the list; an optimal candidate has no such enlargement. So discarding exactly reproduces Opt(X), against all complex enlargements.
6. **Special closure.** A closed irreducible Y ⊇ A with dim Y = a(Y) = a(A) is special (Y = S_Y), contains S_A, and has the same dimension, so Y = S_A.

Verdict: no gap. Round 9 adversarial passes on ZP now cover §§geometry, family, numerical, presentations, individual, the scales of the rank argument, T5, B, M1 to M5, J1, J3 and listing. Not yet given one at the time of this entry: §P apart from §P2, §logic and the core §§G, F, L, T1–T4, T6, J2, J4–J6, all rebuilt line by line in round 6.

## Round 9: adversarial pass on Zilber–Pink §P2 (bounded tensor detection, orbit dimensions), C, 2026-12-13

Target: ZP TeX L1376–1597. These two lemmas carry the dimension count d_X = a(X) used in the individual bounds and in the listing test.

1. **Connectedness of Mumford–Tate groups (`lem:detector`).** The normal subgroup generated by the conjugates of Deligne's splitting cocharacter is defined over ℚ. In a representation of the quotient every first Hodge index is 0, Hodge symmetry on the gradeds then leaves only type (0,0), and a mixed Hodge structure of type (0,0) only has every vector Hodge, so its group is trivial. Hence M equals that subgroup and is connected. Standard and correct.
2. **One fixed list detects every group.** The list contains, for every possible dim J and every bounded twist, the construction holding det J. For the actual group, the pointwise stabilizer of all Hodge vectors in all listed constructions is contained in the stabilizer of the twisted det J generator, which is the group, and contains the group since the group fixes every Hodge vector. The line is a rank one sub-Hodge structure, so of type (p, p), and twisting by ℚ(p) does not change its stabilizer. Correct, and the list is fixed before the group is known, as needed.
3. **Finitely many flag orbits (`lem:orbit`).** For Ad(g) of finite order m, ker(Σ_{j<m} Ad(g)^j) is the sum of the nontrivial eigenspaces, which is im(1 − Ad(g)), the tangent space of the conjugacy class. So each class is open in {g^m = 1}, and quasi-compactness gives finitely many. Correct.
4. **Monotonicity under restriction.** The increment d_X(V ⊕ U) − d_X(V) is the codimension of F⁰ on the Lie kernel. At a specialization the new kernel K′ is a subspace of K with the induced filtration, and K′/(F⁰ ∩ K′) injects into K/F⁰K, so the codimension can only drop. Correct.

Verdict: no gap.

## Round 9: adversarial pass on Zilber–Pink §P (monodromy on level, the three realizations, the finite record, arithmetic realizations of the canonical variation), C, 2026-12-13

Target: ZP TeX L1602–2222 (`lem:level`, `def:triple`, `def:anchor`, `lem:anchor-endomorphisms`, `def:PG`, §record, `prop:canonical-record`). This is where the fixed input of both procedures comes from.

1. **Monodromy on level (`lem:level`).** At a level trivializing the lattice modulo 4 every eigenvalue lies in 1 + 4·(integers of an extension of ℚ₂). That group has no torsion: odd order roots of unity reduce injectively, and a 2-power root of unity ζ ≠ 1 has v(ζ − 1) ≤ 1 < v(4). So boundary monodromy is unipotent and each cyclic subgroup has connected closure, hence N is connected. Generic Hodge vectors sit in a definite weight zero piece, so monodromy acts there finitely and then trivially. Normality is André's fixed part argument: N is the stabilizer of a rational line, monodromy acts on it by a sign, so its square is invariant, the invariants form a constant subvariation, and M_X preserves them. No torus quotient follows from Deligne's determinant argument (Kronecker on the block determinants, Schur on isotypic blocks). All correct.
2. **Anchors and their endomorphisms.** Multiplicity one makes the flat endomorphism algebra commutative semisimple, the fixed part theorem makes it a Hodge structure of type (0,0), and the idempotents descend to ℚ̄ on the de Rham side. Correct.
3. **The adjoint anchor.** The algebraic monodromy group is all of G: the normalizer of N contains every G(ℝ)°-conjugate of the Hodge cocharacter image, these generate G over ℚ because every simple factor is noncompact, and N° cannot miss a factor or that factor's flag would be constant. A regular element of a CM torus has nonzero projection on every simple ideal, so its translates span the multiplicity-free adjoint representation. Correct.
4. **Purity on special fibers.** The argument picks matrices from the finite geometric image that span the full matrix algebra, keeps a nonzero minor under all lifts from a high power of the maximal ideal, and then uses Drinfeld's curve theorem and Lafforgue's theorem on a curve. I checked what Lafforgue needs. It is irreducibility of the arithmetic representation on the curve with determinant of finite order. Drinfeld's theorem makes the arithmetic group of the curve surject onto the joint finite arithmetic image, which contains the spanning matrices, so arithmetic absolute irreducibility follows. The paper says "geometric irreducibility persists" for the fibers, where it is true because the torsor has geometrically connected fibers. On the curve only the arithmetic statement is obtained, and only the arithmetic statement is needed. Determinants are trivial because Ad of a connected semisimple group preserves each simple ideal. No gap.
5. **The truncated group algebra.** I redid the identity ℚ[Λ]/J³ ≅ U(𝔴)/I³ for a two-step nilpotent 𝔴. Multiplicativity: (1 + X + X²/2)(1 + Y + Y²/2) and exp(X + Y + [X,Y]/2) agree modulo I³. The inverse L(X) = n⁻¹ log[exp(nX)]: the group commutator of exp(nX) and exp(nY) is exp(n²[X,Y]), its logarithm modulo J³ is the bracket of the logarithms, and truncated Baker–Campbell–Hausdorff with the central correction exp(−n²[X,Y]/2) gives additivity. n-th roots in 1 + J/J³ are unique, so the two maps are inverse. Injectivity of 𝔴 → A by the grading with [𝔴,𝔴] in degree 2 is correct because [𝔴,𝔴] is central. Dimension check for the Heisenberg algebra: 7 on both sides.
6. **Paths and Hodge filtrations.** Beilinson's description of H²(X², D)^∨ as paths modulo J³ needs distinct endpoints, which the extra affine line provides, and the fiber F × 𝔸¹ has fundamental group Λ since the real group is contractible. The Hodge comparison uses the graph of the flat isomorphism: it is the span of the translates of the pair of units, the Mumford–Tate group normalizes the algebraic monodromy group and fixes both units, so the graph is a sub-Hodge structure at one point and then everywhere by the fixed part theorem. Correct.
7. **Suspension and Lefschetz.** On B: u_iv_i = f_i, the open where all u_i are invertible is Z × 𝔾_m^k, the joint kernel of the reset idempotents picks H¹ of each torus factor, and the local model uv = z has contractible total space and contractible part over z = 0, so the relative stalks vanish. Hamm and Lê give injectivity in degree 2 + k for a general hyperplane section as long as the dimension before the cut exceeds 2 + k, which is the condition stated. The image is a sub-triple, which is what `def:PG` allows (a subquotient of generators). Correct.
8. **Extension and records.** The étale system extends because the kernel of π₁(U) → π₁(S₀) lies in the geometric group and acts trivially on Betti; the de Rham extension is algebraic by regular singular Riemann–Hilbert. Correct.

One point worth recording, which the paper states itself: the record is a promise on the input (§record: "Validity is a promise on the input"), and the existence proof in `prop:canonical-record` ends "The construction does not give an algorithm to recover one from arbitrary equations for S." So `thm:list` gives, for each fixed S, an algorithm that takes a record as fixed input, and the record is known to exist but is not produced by a procedure. This matches nodes/ZP.md and our summary; it is not a gap, just the exact sense of "effective" here.

Verdict: no gap. With this entry every part of §P (the canonical periods section) has had a round 9 pass.

## Round 9: adversarial pass on Zilber–Pink §logic (scales, standard data, low calculus, the gap lemma, reduction of the comparison theorem to rank), C, 2026-12-13

Target: ZP TeX L2224–2942 (§§P1, P4–P7 and `lem:period-rank`; `lem:proof-search` was checked in round 8 and reread here). This is the setting in which the period comparison is stated, and the step that turns approximate equations into exact ones.

1. **Proof search (`lem:proof-search`).** Reread. If no proof of the bound exists for any numeral, T plus A(b̄, c) plus all ¬E(b̄, c, n̄) is finitely satisfiable because E is increasing in n, and a countably saturated extension of a model then contradicts the hypothesis. Soundness is by reflection. The procedure halts on valid inputs only, which is what the lemma claims. Correct.
2. **Anchors in setting R (§P4).** The ℤ₂-span M of the geometric orbit of the anchor vector is Galois stable because Galois fixes the vector and normalizes geometric monodromy. Words of length at most the rank already span (the spans grow strictly until they stop), so an invertible minor of standard valuation gives 2^a M ⊂ L ⊂ 2^(−b) M with a, b standard. Galois then permutes a finite set of standard size, so a field extension of standard degree preserves L. Correct.
3. **Low calculus (`lem:low-calculus`).** I redid the three key counts. The pattern count: the products of f_i over realizable patterns are independent because the evaluation matrix is triangular when patterns are ordered by size, so there are at most C(Σ deg f_i + n, n). The gcd test: with b above every degree, gcd(G, F^b) keeps exactly the roots of G where F vanishes, with full multiplicity. Taylor coefficients: degree grows linearly in the order and the logarithmic height by a polynomial factor, and j! adds j log j, so low order stays low. All correct.
4. **The gap lemma (`lem:gap`).** I redid each step. If no root of P(t, Z) were negligibly close to z, the product formula over a low number of factors would make P(t, z) a unit; Δ absorbs multiplication by low degrees. For gap at the new tuple, a nonzero low F has a minimal equation over k(t) with nonzero constant term b₀(t), which holds exactly on the locus, and b₀(t) is a unit because t has no low equation. For the real representative, the locus is conjugation invariant, so the conjugate of a dependent coordinate is a root of the same equation, and a unit derivative with moderate higher Taylor coefficients separates negligibly close roots. The example z = 1 + exp(−u^r) with r > g correctly separates the residue locus {1} from the exact locus 𝔸¹. Correct.
5. **Reduction to rank (`lem:period-rank`).** Ω = Φ⁻¹dΦ = σ⁻¹∇σ follows from ∇c = 0. At a gap representative q, ρ(τ)v − s_v(y) = ρ(c(y))(ρ(Φ(q)) − 1)v is negligible, is a low rational function at q, and so vanishes by gap; low genericity spreads this over Y, giving Φ in M_X near q. Rank minors are low, so rank is locally constant and a nonvanishing minor has moderate inverse. Newton's method on log Φ along a slice, with log of M_X near 1 landing in Lie(M_X) because it kills the detecting vectors, gives q′ on the graph with ‖q′ − q‖ ≤ C‖Φ(q) − 1‖, and q′ keeps gap because it lies on Y with the same residue. Correct.

The two substantial inputs of `thm:period` are (i), proved in §M (round 9 passes on §§M1 to M5), and the rank lower bound, proved in §J (round 9 passes on §§J1 and J3; §§J2, J4 to J6 rebuilt line by line in round 6).

Verdict: no gap.

## Round 9: adversarial pass on Zilber–Pink §§J2, J4–J6 (the jet filtration, integer cuts, Kummer multiplication, the Clifford layers), C, 2026-12-13

Target: ZP TeX L11907–12057 and L12253–12733. This is the construction behind `lem:circuit`, which §J3 (already given a round 9 pass) uses for the final rank contradiction.

1. **Parameter budget (§J1).** With b ≤ k^λ, `eq:fine-return` gives H = h(b) + k^λ ≤ h(b) + u^ε ≤ k^(λ+1−ε)δ, and this is at most k^(1−20λ)δ exactly when 21λ ≤ ε, which is one of the stated conditions; k^λ ≤ u^ε uses κλ < ε. The condition 30λ < 1 − g/κ forces λ < 1/30, so the lower end 1 − 2λ of β_* exceeds both 7/10 and (1 + α)/2 = 1 − 4λ, and the active length is at least λ. All consistent.
2. **Integer cuts (`lem:integer-cuts`).** A conjugate P^σ of the irreducible equation that vanished on the projected hypersurface would be divisible by P, hence associate, so the distinct conjugates are nonzero on the sheet by low genericity. Their product has rational coefficients, subpower degree and height, and its z-derivative is a nonzero multiple of P_z. Each cut involves t and one dependent coordinate, so the Jacobian in the dependent coordinates is diagonal; the cuts define a smooth germ of dimension dim Y containing the germ of Y, hence equal to it. Correct.
3. **Jet rings (§J5).** Since the cuts generate the germ ideal, a germ vanishes to order j on Y exactly when its class in R_j lies in (P_l)R_j, and J = ℚ[T]_{<n} surjects onto R_j for j ≤ n. The adaptation lemma (`lem:jet-adaptation`) lifts each quotient step by subtracting the controlled solution in U; the triangular form bounds the inverse. Correct.
4. **Kummer multiplication.** The relation vector gives the horizontal germ s = log(y/μ(T)) with s = 0 at the center, (T − T(b), s) are coordinates because ∂_y s = 1/y, and monomial multiples of s span the ideal (s) in the jet ring. So the projected step asks that f′ − yf vanish modulo (s), that is f′ − μf = 0 in R_j, as claimed. Depth: |log|μ(T(b))|| ≤ k^(g/κ+λ+o(1)) + k^λ, which is controlled because g/κ + λ < 1 − 3λ follows from g/κ < 1 − 30λ. Correct.
5. **The Clifford layers (`lem:jet-clifford`).** I checked the identity. With L_i wedge and R_i contraction, R_iL_{i′} + L_{i′}R_i = δ_{ii′}; the diagonal 𝒟 with 𝒟_SS = ∏_{i∈S} μ_i satisfies 𝒟L_i𝒟⁻¹ = μ_iL_i because 𝒟 e_{S∪i} / 𝒟 e_S = μ_i. Summing, R𝒟L𝒟⁻¹ + 𝒟L𝒟⁻¹R = Σ_i ε_{li}μ_i I = P_l I. L and R are integer matrices of norm at most r. N = 2^r can be huge, but the distinct diagonal entries are exponent vectors of subpower size in a standard number of coordinates, so there are only k^(o(1)) of them, and only distinct powers cost calls. Correct. `tools/zp_clifford_check.py` checks the identity exactly in rational arithmetic for r = 1 to 6 with random μ_i and ε_i: it holds every time, and a control with 𝒟⁻¹L𝒟 in place of 𝒟L𝒟⁻¹ fails.
6. **Heights and trimming (proof of `lem:circuit`).** Each call has height O(k^λ H) and there are O(k^λ) distinct calls, so the total O(k^(2λ)H) = O(δk^(1−18λ)) fits within (δ/2)k^(1−8λ). Markov on the mean of |log|ιz|| (at most 2h(z)) over embeddings, divided by the packet mass, loses a fraction O(k^λ H/(δk^(1−4λ))) = O(k^(−15λ)) of each packet, for a bounded number of minors. Cofactor inversion then costs O(k^(1−4λ)) in log norm, inside the controlled bound k^(1−3λ+o(1)). Forward substitution through boundedly many layers leaves exactly N orthogonal copies of the single-copy system, so no inverse estimate depends on N. Correct.

Verdict: no gap. With this entry every part of §J has had a round 9 pass.

## Round 9: adversarial pass on Zilber–Pink §§T1–T4 and T6 (units, ray comparison, the Cauchy gate, the square, simultaneous selection), C, 2026-12-13

Target: ZP TeX L8649–10006 and L10590–10704. With the earlier §T5 entry, all of §T (arithmetic transport, the proof of `thm:specialization`) has now had a round 9 pass. This part leans heavily on the November tensor papers (T02, T03), which were rebuilt and second-read as trunk T0; I checked what the section does with those tools, not the tools again.

1. **Units and tails (§T1).** With gap(x[−t], y) = E(ξ − t)₊ and d_raw² = Eξ², rescaling every quantity by √2/R gives the same formulas with d = (√2/R)d_raw, as claimed, because the first is 1-homogeneous and the second 2-homogeneous. Integrating the two tail integrals gives d² = 2∫(F_xy + F_yx), used later. λ² log dim = O(ρ) since λ² = 1/(nB) and log dim = O(ρ)nB. Correct.
2. **Ray comparison (`eq:quotient-reading`).** I redid both sides. Lower: the scaled Busemann function f has f(x) = −ℓ, f(r_Q(u)) = −uL_Q and Lipschitz constant √L_Q, so uL_Q − ℓ ≤ √L_Q d ≤ (d² + u²L_Q)/(2u). Upper: CAT(0) convexity on [r(0), r(v)] with d(x, r(v))² = v²L_Q − 2vℓ + O(1), then v → ∞, gives d² ≤ d(x, c₀)² − 2uℓ + u²L_Q. Both match the display. The separation estimate 2∫₀^T (T − h)L_Q dh = T²L_Q is right. The law change costs at most one borrow per cyclic factor, so 2U_*√(m log 2/ρ) = O(1/√log k) = o(1) with m = O(N), ρ = N log k. The successive geodesic mean with fraction 1/j puts every register at fraction 1/M (checked by induction), so the distance is d/√M. Correct.
3. **The Cauchy gate (§T3).** The loop operator: multiplying out the three shears and the swap with ℒ₋ = ℒ₊⁻¹ gives diag(ℒ₊, ℒ₊⁻¹), and the determinant is 1 identically. Frames (`lem:square-frame`): the double dual extension is locally free on the regular surface and Bass–Quillen over a Dedekind ring with perfect residue fields (Lindel, Popescu) makes it pulled back from the curve, trivial by the checkpoint section. Heights (`prop:gate-height`): |GL_d(ℤ/2^ν)| = 2^(d²(ν−1))|GL_d(𝔽₂)|; the Gauss-norm trick |Σ_{i+j=t} c_ij u^i| = max|c_ij| for a unit u with transcendental residue; the binomial loss l·log|e|⁻¹ + log|l!|⁻¹ ≤ 2l·log|e|⁻¹ from ord_p(l!) ≤ l/(p−1) and p | e; and the convolution weight (1 − e⁻¹)⁻¹(1 − e^(−1/e))⁻¹ for exponents in ℤ≥0 × e⁻¹ℤ≥0. Continuity (`lem:gate-continuity`): the leak bound from the Gram matrix I + e^(4M/λ)TT* is (2M + λ log t)₊ + (λ/2) log 2 per singular value. All correct.
4. **The square (§T4).** D₀² = T²L₊ + 2JTL₊ + J²(L₋ + L₊) = (J + T)²L₊ + J²L₋ = a². The leak O(ε′kρ/(RλD) + kλD/R) is O(ε′/η + η) with R = k√ρ and λD ≍ η√ρ. The tail step F_Pv(s) − F_Po(s) ≤ [F_Po((1 − γ)s) − F_Po(s)] + F_ov(γs) is the triangle inequality, and the first bracket integrates to γ/(1 − γ)·∫F_Po = O(γ). The quadrilateral inequality gives d(E, v)² ≤ a² + D₀². For the recovery I substituted the two convexity inequalities: the (Z − 1)²a² terms cancel exactly (t(Z − 1)² = t(1 − t)²Z² with t = 1/Z), leaving D₀² + (1 − t)²a² − (1 − t)d(v, E)², and with D₀² = a², d(v, E)² ≥ 2a² this is t²a². The chain bound T_b(x₀, x_p) ≤ p Σ T_{b/p} follows from splitting the threshold equally. Correct.
5. **Simultaneous selection (§T6).** Each replica level succeeds with limiting probability at least 1/2, so every tail union does too, and continuity from above gives infinitely many successes with probability at least 1/2; such sequences have positive measure, so a support point with infinitely many successes exists, and every finite prefix of it has positive probability. Avoiding the countably many excluded standard parts of β is possible because the list has elements with every standard part in an interval. Correct.

Verdict: no gap.

## Round 9: adversarial pass on Zilber–Pink §F (wire calculus, measurement of flags, arithmetic availability), C, 2026-12-13

Target: ZP TeX L6080–6606. These are the rules and the statement that §§M and J use; §§L and T prove them.

1. **Subgroup observations.** The shear (ξ, υ) ↦ (ξ − fᵀυ, υ) preserves the partition by restrictions to U and V exactly when f(U) ⊂ V: one direction because (fᵀυ)|_U depends only on υ|_V, the other by taking υ trivial on V. Grading the observation of U along A′ gives U ∩ A′ and (U + A′)/A′, whose log orders add to log|U|. Correct.
2. **Loss inequalities and the projection inequalities.** For subgroup observations s(f(U)) = s(U) − s(U ∩ ker f) ≥ s(U) − s(ker f), and the joint map U → ∏ f_i(U) has kernel U ∩ K₀, which gives `eq:wire-kernel`. The cosize inequality is dual. Correct.
3. **Digits.** On ℤ/2^m with character a ↦ aξ/2^m, restriction to 2^(m−d)A reads ξ mod 2^d, so observing 2^sA reads the lowest m − s digits, and grading at d splits them as min(d, m − s) and max(0, m − s − d). I checked both counts from |U ∩ A′| and |(U + A′)/A′|. Correct.
4. **Size formula against the rules.** The marker (rank one, generator length k^w, N = 1) has size 2(b − w) by `eq:flag-size`, while the hot size of the band is 2(b − a); so it is cold on [a, w] and hot on [w, b], as the marker rule says. Multiplying the gauge by 2^d changes log covolume by dn log 2, which is a left shift by d digits, as the shift rule says. With the Hodge gauge, Hodge symmetry gives 2h(G) = Σ m dim Gr^W_m, so the size becomes (2/N)(bn + η(h(F) − h(G))) and the Hodge object has size 2bn/N. The unit system with active index 1 on N copies has size 2b + 2η. All consistent.
5. **Availability parameters.** The interval for β_* must lie above max(7/10, (1 + α)/2); with the §J choices α = 1 − 8λ and β_* ∈ (1 − 2λ, 1 − λ) this holds since λ < 1/30. The extra unit call costs O(1 + log k), absorbed by shrinking the interval and raising α slightly. Correct.

Verdict: no gap.

## Round 9: adversarial pass on Zilber–Pink §L (active length, flags in moving frames, seed extraction, disk interpolation, arithmetic specialization setup), C, 2026-12-13

Target: ZP TeX L6588–8648. This section proves the measurement rules of §F2 and reduces availability to `thm:specialization` (proved in §T).

1. **Dilation and uniformity (§§L1–L2).** The dilation defect D(zx, x) = m₀ log(1 + |z|²)/(2ρ) gives zx ≤ x for |z| ≤ k^{o(1)}. In the uniformity argument for regime R I redid the fourth moment identity ∫12v²E(|Z| − v)₊ dv = E|Z|⁴, the chain factor m³, the heat bounds 2Δ + √(2τJ₀) and J₀ + Δ²/(2τ) (both infinitesimal for τ = o(kr), J₀ = O(1/k)), the leakage O(ε′/ξ + ξ) and the slow node bound o(r^{3/2})/(kr^{3/5}) = o(r/k). Correct.
2. **Active length (`thm:activity`, §L3).** The identity {sv} − {s⌊v⌋} = s{v} is exact because s = 2^{−h} makes {s⌊v⌋} ≤ 1 − s and s{v} < s. The phase w = Mμ log q/(ks) has |w| ≤ MB₁b/(ks) = 1/(4k) on |q − 1| ≤ b = s/(4MB₁), and exp(kzw) = q^{Jμ} for z = sJ/M. The per copy log modulus is at most MB₁|log|q||. The barrier C′(MB₁/k)(2 log(2|q − 1|/b) − log|q|) is harmonic off {0, 1}, positive on |q − 1| = b, and beats the growth of L at 0 and ∞ once C′ > C. On the unit circle it is O((MB₁/k) log(4/b)), and log(4/b) = k^{β_*+o(1)} since log(1/s) ≈ k^β; with M ≤ k^c and B₁ ≤ k^δ this is k^{c+δ+β_*−1+o(1)} = o(1) exactly because δ < 1 − β_* − c. The ghost list (each interior integer twice, both endpoints ±B₁/2 once) gives every character of ℤ/B₁ twice since B₁ is even. The entropy step is h(J₁) + h(V) = h(J₁ + V, V) ≤ h(J₁ + V) + h(V), so h(J₁) ≤ −u log B₁ + o(r). The block count ⌈c/δ⌉ is bounded. Correct.
3. **Two flags (§L4).** For `lem:common-frame` I checked h * (g * x) = A ∨ s^l hA ∨ s^{l+m} hgx = (hg) * x, using s^l hA ≤ A (norm k^{o(1)}, so the singular values above 1 are tempered and the rest contract), and that raising m by j does not change g * x. The pad length formula (2/N)(ηh(F) + (1 − η)h(G)) counts both orientations. In `lem:flag-stability` the active error is O(e^{(C₁ − C₀)k}) → 0 for C₀ > C₁. Correct.
4. **Gauges and bands (§L5).** The determinant term 2 log|det D|/(Nr) = −2 log covol/(Nr) has the right sign, since D has orthonormal columns for the gauge in lattice coordinates, and the factor 2 is the two real copies. In `lem:marker-count` I redid the packing: cells in H have between Me^{−O(d)} and M points (most populated of C^d pieces of diameter 1/3, then subtract), cells of E/H have at least V₀e^{−O(d)}/M points (each fiber of the radius 1/3 ball has differences counted by M), H(P₁) = log(|E|/V₀) exactly for uniform labels, and the cell index on H has entropy log|H| − log M + O(d). In the band swap display every swap has either a hot old subgroup (a₊) or a cold old quotient (b₋), so each inequality is an equality. Correct.
5. **Seeds (§L6).** J = o(1/k) in scalar signal units is o(r/k) base units over T²r. On the bridge, the hole radius ρ₀ = e^{−C′k} costs e^{O(k)}ρ₀² raw, negligible for C′ large, and the change of circular mean is bounded by log(a/ρ₀) · energy = O(k) · o(1/k) = o(1) by Cauchy–Schwarz in log radius. In `prop:seed-extraction`, Hodge symmetry gives 2h(F̃_E) = Σ m dim Gr^W_m E, so the covolume terms cancel and the size is 2b dim E. Correct.
6. **Disk interpolation (§L7).** The rescaled flag D⁻¹F(e^{−S/2}z) has derivative k^{O(1)}e^{−S/2+o(S)} = o(1). With q = e^{−ck} and c above the Lipschitz exponent, q Lip + √(log(2/q) J) = o(1). The representing disk reaches |s| ≤ e^{−S/2}/2, which contains |s| ≤ e^{−4S/5}. On |s| ≤ e^{−C′k} the flag moves by e^{−C′k+o(S)}, and o(S) = o(k) since β < 1, so the active stability rule applies. Correct.
7. **Specialization setup and the deduction of availability (§L8).** With α < α′ < γ < β₋ and (1 + α′)/2 < β₋: the sampling radius e^{−S} lies inside the sheets of radius e^{−O(k^γ)}, the Lipschitz bound e^{O(k^γ)} is e^{o(S)}, the dormant flag error e^{−S+O(k^γ)} is at most t^{1/2}, and the active frame bound e^{O(k^γ)}|s|^{−O(1)} is t^{−O(1)}. Markov's inequality on the expected maximal depth O(δk^α) leaves a fraction O(k^{α−γ}) of each packet to discard, so the minimum mass stays at least δ/2. The bridge depth O(k^γ) = o(k) is what `prop:seed-extraction` needs. Correct.

Verdict: no gap. The order of choices is as stated: band and C before the embeddings and grids, and β after.

## Round 9: adversarial pass on Zilber–Pink §G (smooth sources, tangential limits, seeds, detection, generation of transverse flags, metrics at a moving cusp), C, 2026-12-13

Target: ZP TeX L3587–6079. This is the last part of the comparison theorem that had no round 9 pass. New test: tools/zp_g_checks.py (exact rational arithmetic).

1. **Smooth sources (§G1).** The pole order argument: on the quotient from pole order m − 1 to m along z = 0, Cartan's formula gives dι + ιd = (residue − m), invertible for residue eigenvalues in [0, 1) and m > 0, and it commutes with d, so the quotient is acyclic. In `lem:log-lattice`, with e′_i = t^{b_i}e_i the entry of ∇_{t∂_t} becomes t^{b_j−b_i}a_ij + b_jδ_ij; regularity in both bases kills the residue entries in opposite triangles, so the eigenvalues are integer shifts of those of the canonical lattice. Multiplying an eigenspace by t^{−1} shifts its eigenvalue by −1. The Kummer matrix (rows: endpoint multiplicity and ∫dz/z; columns: path from 1 to u and loop) is [[1, 0], [log u, θ]], and the integral product law uses Σm_j log u_j ∈ θℤ. Correct.
2. **Tangential limits (`thm:tangent`, §G2).** In the symmetric Kummer block, N_E(v ⊗ e_j) = N_Hv ⊗ e_j + v ⊗ e_{j+1}, so [v ⊗ e_j] = [(−N_H)^j v ⊗ e_0] and the only terminal relation is N_H^{r+1}v = 0, automatic for r ≥ rk H. The test checks coker N_E ≅ H through e_0 in 15 random cases, with a control showing the dimension drops when r is too small. In `lem:nearby-restriction`, restriction of H¹(mℤ, V) to an index 2^a subgroup with trivial action is multiplication by 2^a, which kills the kernel mod 2^a. Correct.
3. **Principal open (`lem:principal`, §G3).** a = 2(i′ − j) − (d′ − m) copies of 𝔾_m and b = (d′ − m) − (i′ − j) copies of (ℙ¹ × ℙ¹) ∖ Δ move (m, j) to (d′, i′) (checked in 200 cases). In the residue, only the top power of the projective bundle survives (twist (i′ + c − 1) − (c − 1) = i′), and the next group H^{d′+2c} of the blowup vanishes because dim W = d′ + c < d′ + 2c and the positive direct images live on Z with fiber degree at most 2c − 2. The two choices (d′ + 2c − 1, i′ + c) and (d′ + 2c, i′ + c + 1) have opposite parities and 2i − d = 2i′ − d′ + 1 or + 2. Correct.
4. **Seeds (`thm:seed`, §G4).** M = d − dim B ≥ p leaves room for the ℙ^p; the conormal rank p + 1 > p excludes singularities along the copies. For T = ℙ^p, c(N_{T/Y}) = (1 + h)^{M−p}(1 + eh)^{−1}, whose h^p coefficient has sign (−1)^p and size about e^p (checked), so (−1)^p times the pairing is positive on the cycle difference. A diagonal tuple with sum zero is zero in characteristic zero. Correct.
5. **Weights.** The monodromy filtration, graded polarizations by primitive pairings, Weil II purity of the compactly supported pairing image, and extension at the missing section by Zariski–Nagata purity after a 2-power root. Correct.
6. **Detection (`lem:detection`, §G5).** n = d + 1 is even, so a circuit acts on the vanishing sphere by the antipodal map of degree (−1)^{n+1} = −1. The vanishing cohomology has type (n/2, n/2) before the twist (i + 1), giving h ≤ (d − 1)/2 − i + c(L). With A = ιaπ one has A² = 0 and [A, [A, D]] = −2ACA (checked exactly); an operator of loss m factoring through Z → H kills S = F^{h+1+m}Z by strictness and (i). Then ACAu = λ(u)λ(Cv)v forces C = 0, and AD_Zu = D_HAu forces a common scalar. Correct.
7. **Generation (§G6).** For the graph flag, the tensor step j is (F^j ⊕ F^j) + {(u, au) : u ∈ F^{j−1}}, and (x, y) lies in it iff y − ax ∈ F^j, which gives loss m − 1 for [T, a]. The expansion T(π^jv) = Σ C(j,k)π^{j−k}(Δ_π^kT)(v) is the standard commutator binomial. The p-fold commutator of a word in the connection operators with coordinates is the product of the multiplicity factorials. The Kummer slope is −log(1 + u) for y = ζ(1 + u), and log(1 + cs)/log(1 + s) → c. Correct.
8. **Metrics at a moving cusp (§§G7–G8).** The k-gauge covolume is k^{(1/2)Σm dim Gr_m}. In `lem:first-rate`, [Y_j, N_1] = −2δ_{j1}N_1 and Ad(e(t))(y_1N_1) = N_1, and scaling y_j by M^{r−j+1} multiplies every t_j by M. For a flat section, |∇H|² ≤ HΔH by Cauchy–Schwarz, so log‖v‖ is subharmonic. ‖N‖ = O(1/L) from bounded T^{⌊L⌋}. The Laurent oscillation on the annulus is e^{−|j|ηL/2}. The dimension count Σ_{p>p₀} dim(F^p ∩ W_m) = Σ_{a≤m}(a/2 − p₀) dim Gr^W_a holds by Hodge symmetry (checked on 50 random diamonds), so no Hodge number jumps on taking standard parts. The k-scaling on a primitive string is k^a · k^{−2j} = k^{a−2j}. In `lem:pgmetric` the lift with radius e^{−√(Dk)} has depth O(D + √(Dk)) = o(k) and error e^{−√(Dk)+O(D)}, which beats every power of k. In `lem:generationspread` the flag moves by e^{−k^β+O(k^γ)} on |s| ≤ e^{−k^β}. Correct.

Verdict: no gap. With this entry every section of the ZP comparison theorem has had a round 9 adversarial pass.

## Round 9: adversarial pass on p-adic Schanuel §§2–4 (differential rank, descent, equality, uniform contact), C, 2026-12-13

Target: PS TeX L765–1995. These sections reduce Theorem A to a minimal relation and give the contact bound that §5 onward uses. New test: tools/ps_jet_count.py.

1. **Trace lemma (`rank:trace`).** With t = y_j in a transcendence basis, N(t) = t^{[M:k₀(t)]}, so m_j ≠ 0, and the residue at t = 0 of dTr(v) is zero. Correct.
2. **Minimal relation (`rank:minimal`).** Closedness gives Σ_{i<n} dc_i ∧ ω_i = 0, and comparing coefficients of ν ∧ ω_i for an added basis form ν shows every dc_i lies in the span of the ω_i. Over k′ = k(c) the relation becomes Σc_i dy_i/y_i = d(Σc_iu_i), so by the trace lemma and the rational independence of c every y_i is algebraic over k′; hence T_k(U) = span ω(U) and t = ρ = n − 1. Correct.
3. **Rank formula (`rank:formula`).** δ_k(V) ≥ ρ_k(V) − dim V = −dim R_k(V) ≥ −dim R_k(U), with equality at the sum D of minimal subspaces because R_k(D) = R_k(U) and t_k(D) = ρ_k(D) (both T_k and span ω take sums to sums). Correct.
4. **Descent (`rank:descent`).** Adding T with TJ = p^a, the enlarged Jacobian is block triangular with determinant J² ≠ 0, so the cotangent space at every point of B ⊗ L′ is zero, the local ring is a field, and faithful flatness makes B_𝔪 a field. Correct.
5. **Relative rank (`rank:relative`, `rank:extension`).** The tower k′(u, Eu) ⊂ k gives t_{k′}(U) ≥ t_{k′}(U₀) + t_k(V), and t_k(V) = r > 0 would put V in k through a simple system. The sharpness example t, t², …, t^r has transcendence degree at most r + 1 since all inputs lie in ℚ(t). Correct.
6. **Witness formula (`equality:witness`).** From dim(V + B(U)) = dim V + ρ_k(U) and dim B(U) = dim U one gets dim V/(V ∩ B(U)) = trdeg k − dim U + ρ_k(U), and the rank formula turns this into the minimum. Correct.
7. **Examples and iterates.** The fixed-point map x ↦ βE(x) is a contraction of |x| ≤ |β| with factor |β| since |E(x) − E(y)| = |x − y|. In the independence induction, (Σq_iw_i)^N = β^N ∏(w_i/β_i)^{Nq_i} allows only one nonzero q_i, and then q_i = 1. In `cor:iterates` the enlarged list has l + m + jm rationally independent entries in D_p and its field over ℚ̄ is generated by l + (j + 1)m numbers, which closes the induction. Correct.
8. **Geometry (`thm:geometry`, `cor:dimension`).** In Z, v_p(ζ − 1) = 1/(p − 1) for every nontrivial p-th root of unity, including ζ = −1 at p = 2, while v_p(E(z) − 1) > 1/(p − 1), so the strict inequality picks the right root. The squeeze s ≥ dim Y − r ≥ dim W − r = s and 2s ≤ s + r ≤ D are right. Correct.
9. **Contact (`contact:reduction`, `contact:uniform`).** Weak p-adic Schanuel (log y_i = u_i rationally independent) would give trdeg ≥ n against t = n − 1, so some y_i is transcendental. For the arc: the minors row λ satisfies λΩ = 0, its pullback gives λ(X(s))θ + λ(X(s))β ds = 0, evaluation on ∂_s kills the second term, and then λ(X(s))m = 0 at s = 0 puts the integral vector m in A_x. The jet quotient has dimension C(R + h − 1, h) − C(R − e + h − 1, h) ≤ e · C(R + h − 2, h − 1), checked exactly in 7,584 cases. Correct.

Verdict: no gap.

## Round 9: adversarial pass on p-adic Schanuel §5 (reduction to simultaneous realization of jets), C, 2026-12-13

Target: PS TeX L1996–2896. This section turns the contact bound into the jet realization theorem and derives Theorem main from it. New test: tools/ps_endgame_check.py.

1. **Lengths and jet spaces.** dim U_i = dim J_i(X) + i − 1 and D_t = R(R+1)/2 match the definitions; the matching rule is rank–nullity on each graded piece. Correct.
2. **Cap.** For R < i ≤ R + d the cap forces Z_i = 0, and dim Z_i = dim U + #T − r_i + #𝓑 − b_i adds up. Correct.
3. **Division lemma (`endgame:division`).** The pair (1, f) has joint rank at most wR, attained by each first projection, so im[f] = im⟨f⟩. The pairs (t^j, m t^j) have joint rank w·D_t and second components of rank zero because m = G^R and G(t_*) = 0, so rank⟨f°⟩ = 0. Correct.
4. **Graph lemma.** rank 𝒟 ≤ w(D_X − R), and the common point lower bound w(D_X + D_t − R) forces equality and C ∩ B_t = O. Correct.
5. **Kernels.** |J| = Σ(2(J_band − m_β) + 2R + 2(1 − η)|β|); the kernel bound |K| ≥ |J| − wC₀R^h uses log(y^r) ∈ (y^r − 1); the constant term bound |e_!K| ≤ B + 2(1 − η)d − wR comes through K_C with the index shift from R to R + d. Correct.
6. **Packet interpolation.** The evaluation determinant at a + L^s·α, α over {|α| ≤ d}, is ±L^{s·Σ|β|}·∏β_r! because the change to the falling factorial basis is unitriangular; its valuation is o(log k) as claimed. Checked exactly on 40 random cases.
7. **Final contradiction.** The mean of |β| over {|β| ≤ d} in h variables is hd/(h+1), and cancelling the two bounds on |K| gives exactly wR ≤ 2(B₀h + 1 − η)d/(h+1) + wC₀R^h/C(d+h,h) (equivalence checked exactly on 300 random cases). With d = ⌊R^{n/(n+1)}⌋, R^h/C(d+h,h) ≤ h!(R/d)^h = O(R^{n/(n+1)}) uniformly for h ≤ n, so the right side is O(R^{n/(n+1)}) against a left side of at least 2η_*R. The test finds the crossing point for n = 2..6 with sample constants; it is enormous (about 1.7·10⁷ at n = 2 and 1.5·10³⁴ at n = 6), which is harmless because the theorem only needs R large and nothing downstream uses a numerical R.

Verdict: no gap.

## Round 9: adversarial pass on p-adic Schanuel §6 (algebraic approximation and Kummer translations), C, 2026-12-13

Target: PS TeX L2897–4055. This section builds the algebraic point, its conjugates on chosen sheets, and the evaluation grid used in §5. New test: tools/ps_approx_check.py.

1. **Transcendental selection.** A small value of P with deg P, log‖P‖ ≤ K^{1/8} forces a root α_K within exp(−½K^{3/4}) of u (the large roots are controlled by ∏max(1,|α|_p) ≤ 1/|lc|_p). Liouville in the compositum separates distinct roots at K and 2K by exp(−O(K^{3/8})), so violations at all large scales would make the roots eventually constant and u algebraic. Correct.
2. **Independent coordinates and the sheet.** The avoidance property passes to subsequences by the stated diagonal choice; Gelfond's inequality keeps one irreducible factor of subpower complexity with the small value. The Newton map on the disk of radius R₀ = exp(−K^{1−δ/2}) has constant term and linear part of norm at most M²R₀ and higher part at most M², so it is a contraction of the ball of radius R₀^{1/2} (Lipschitz M²R₀^{1/2} < 1 with M = exp(K^{1−δ})); the variation on Ω_K is at most e^{−K}R₀^{−1/2}. Correct.
3. **Small value to identity (ii).** The normed characteristic polynomial Q(a, f_K(b*)) = 0 has subpower complexity; its lowest nonzero coefficient in Y would take a value at most exp(−K^{1−o(1)}) at a, against the avoidance bound; genericity of the point over a then gives vanishing on Z. Correct.
4. **Gauss norm lemma (`approx:ball`).** The weighted averages Σw_iu_i ≤ K^ξ + O(1) and Σw_iv_i ≥ K^{1−ξ} − K^ξ − O(1) are right, v_i ≤ 2K + O(1) for primitive factors, so the factors with v_i ≥ K^{1−ξ}/2 have weight ≫ K^{−ξ}. In the Sylvester matrix the first q = ⌊dL₀/(16sK)⌋ rows have entries at most exp(−dL₀/2) (q < m because L₀/K → 0), the rest are p-adically bounded, so log‖J‖ ≤ −c_s d²L₀²/K + O(d²), contradicting the induction hypothesis in s − 1 variables. Correct.
5. **Vertical divisor and Ikoma.** The cutoff gives 0 ≤ u ≤ 1, u ≥ 5/8 ≥ 1/2 on the small disks and support in the translates. A small section of j(D + 𝓗 + [2]) would be a degree 2j integral form with log‖P‖_ball ≤ O(j) − jA₀/2, against the lemma since γ < ξ. The negative intersection gives M + 2 < A₀ρ ≤ K^{1−γ}ρ, and invariance gives ν(Ω_K) ≥ ρ/d₀. Normalizations of (V_p·J^r)/d_J = ∫u dν_J agree. Correct.
6. **Counting conjugates.** Each split sheet carries mass ν(Ω_K)/(ed_E) by the Galois closure argument. With test and height errors each below ρ/(16d₀ed_E), the average of ψ over embeddings exceeds (1/2 − 3/16)ρ/(d₀ed_E) > ρ/(4d₀ed_E), and multiplying by d_E gives the proportion c₀ρ/e with c₀ = 1/(4d₀). The Fubini–Study height dominates the maximum norm height. Correct.
7. **Scale.** With k ≍ K^{1−γ/4}, α = 1 − γ/4, c = γ/8, both (1 − γ/4)² > 1 − γ and (1 − γ/4)(1 + γ/8) < 1 hold for every γ in (0,1) (checked exactly), which gives both bounds in (approx:k). Correct.
8. **Kummer translations.** Products over T equal one because their sheet values lie in the torsion free group E(D_p). The relations r·z = 0 follow from the vanishing test since the p-adic logarithm is isometric there. The complex branch correction uses the inverse of the unimodular completion, whose entries are signed minors of subpower size. πH_{Z_L} contains det(B)Z_L^h by the adjugate, so s_k = b_k + v_L(det B) = o(log k). The marking change satisfies T_{−χv}S_χ = S_χT_{−v} and (MP)(0) = χ^{−D}P(v), checked exactly modulo 3^m. Correct.
9. **Sampling.** The density bound [F_Y:ℚ]/p₀ ≤ k^{(n+1)ε+o(1)}/(c₀ρ) gives (kummer-density) with C' = n + 1. The densities D_i = 1_{A_i}/p_i have conditional mean one, so the D_i − 1 are orthogonal and ‖(1/M₀)ΣD_i − 1‖₂ ≤ (M₀p₀)^{−1/2} (checked exactly on random filtrations); averaging over the uniform requested sheet gives Haar measure conditioned on E₀ and the factor [E₀:ℚ]. Correct.

Verdict: no gap.

## Round 9: adversarial pass on p-adic Schanuel §7 (measuring solution spaces at a finite place), C, 2026-12-13

Target: PS TeX L4056–5957. This section carries the archimedean cloud calculus of the adelic comparison paper (§§B, D) over to the place p and states the specialization criterion that §§8–9 feed. New test: tools/ps_cloud_check.py.

1. **Bridge with specified places (`lem:cloud-bridge`).** Per match the increase is g log 2 − (θ/2) log 2 at infinity, g log 2 + g log cosh(θ log 2/g) at 2 and at most g log 2 at the other retained places; with about log₂D matches per copy and H(U)/M ≥ H(T) + g log D − μ, the product inequality gives exactly the stated right side, using log cosh x ≤ x²/2 (log₂D · g(θ log 2/g)²/2 = θ² log 2 log D/(2g), checked). The width facts used (two points give their distance, W = √(π/2)·E range = (π/2)·mean range) are right. Correct.
2. **Determinant and direct sum rules at p.** Elimination with a pivot of maximal absolute value gives value h log Σs_i^{θ/h} and normalized log volume θD^{−1}Σ log s_i. The Laurent interpolation (integral inverse Vandermonde at units with distinct residues) gives convexity in log radius, so the bounded convex correction for a scaled row is constant. Expanding w log Σ(p_iD)^{h/w}e^{v_i/w} with w = h + λ(t − b)/2 gives Σp_iv_i − (λ/2)(t − b)Σp_i log p_i (checked numerically to 5·10⁻⁷). Correct.
3. **Two bases.** At p the rows of [I | cg] reduce to norms max(1, |c|s_i), so the increment is (1/D)Σ(θ log s_i − s)₊ exactly (checked against the Smith form over ℤ_(p) in 150 cases); at infinity the error is at most (θ/2) log 2 (checked). Correct.
4. **Complementary rows.** The two sector values 2h log r and 2h log c + f^opp(I^c)/c combine at width 2h to 2h log D + f^opp(I^c)/D, against the initial value h log D + f_Q(I)/D plus the auxiliary tensor's h log D + O(λ log 2m), giving f^opp(I^c) ≤ f_Q(I) + o(D); the block triangular change gives the determinant correction. Correct.
5. **Centering.** g^{⊗j} with mean zero scaled logarithm moves the origin by O(√j) while the center offset is additive, so the offset is zero. Correct.
6. **Templates (`prop:cloud-templates`).** At p only the upper bound comes from the cold model; the bridge bounds the mean gap for a balanced switch by O(g + λ_p² log D₀/g + λ_p), so optimizing g gives O_k(√rate). On the Vandermonde segment of cold length jγ√(c/2) the gap is O(√j), so after rescaling by j the expected squared distance over j² tends to cγ²/2 and the expected loss is o(j); the j steps and j − 1 tie windows have equal laws, so each loss is zero. The signal speed 2/R_*² · (log|X|/2) · k² = log|X|/r_* is right. Correct.
7. **Support, readings and calculus.** The shift formula d(x + s, y)² = d(x, y)² + 2s(ℓ(x) − ℓ(y)) + s²L_X (checked). In the shear bound the ray inequality for the ray from x ⊗ (y − s) uses h_z − h_{γ(0)}, and with h_{y−s}(Y) = h_y(Y) + sL_Y it gives d² ≤ 2(u − l)e_f. In the grading, projection from below and the ray inequality from above give 0 ≤ q_s − q ≤ (m₀ − m_s)/(2s), and the projections p_s are Cauchy since d(p_s, p_t)² ≤ m_s − m_t. Correct.
8. **Linear systems and columns.** m_Y(T) = m_U(f^{−1}T) − m_U(ker f), the isogeny size count L_A + |V| − L_B = |V|, the graded inequalities, |E| = |D| + |O| and the kernel size |D| − (|P ∨ Z| − |Z|) all follow from the stated rules. Correct.
9. **Specialization (`prop:lengths-specialize`, `cor:lengths-output`).** The finite time bounds 0 ≤ (d² − t²L)/(2t) − h ≤ d(x, c₀)²/(2t) follow from the CAT(0) inequality and the Lipschitz bound with AM–GM (checked in Euclidean models). Distances at p no larger than at infinity give h_p ≤ h_∞, the two opposite full anchor values then agree and force the parallel set, and m = −h gives m_p ≥ m_∞. The control transfer uses d(y, Gy) ≤ 2d(x, y). In the corollary equal reading distances give m_E(0 ⊕ B) = |O₀| = |O|, so the restriction equals O and the input projection has size |D|. Correct.

The archimedean ingredients are inherited from the adelic comparison paper's §§B and D, which already have two reads; this pass checked the p-adic replacements and the arithmetic around them.

Verdict: no gap.

## Round 9: adversarial pass on p-adic Schanuel §§9–10 (seeds and frames), C, 2026-12-13

Target: PS TeX L7886–10230. §9 builds the Tate seeds, the polylogarithmic extensions and the energy transport; §10 prepares the frames, the column data and the exactness of the extension at the receiver. New test: tools/ps_frames_check.py.

1. **Flags at two scales (`seeds:flags`).** The example has size 2J + 2 − w, the marker step sits at m_i and the map entries are k^{m'−m}; the stability constant C₀ is the one used later for C_deep > 2C₀. Correct.
2. **Tate lines.** The Legendre automorphism has characteristic polynomial T² + 1, Picard–Lefschetz gives a transvection by 2, and the two give Zariski density. The characters satisfy ξ/ψ = χ and ξψ = χ⁻¹, so the top weight is χ^{−h} and the bottom χ^h. The binomial slope bound and λm_cCk = O(R_*) were rederived. Correct.
3. **Polylog extension.** The telescoping derivative gives (m/(1 − m))dℓ = −τ⁻¹ dlog(1 − m), the monodromy increment is −(ℓ − b)^{r−1}/(r − 1)!, the covariance S_χG_{m,b}S_χ⁻¹ = G^χ_{m,χb} holds (by hand) and transitions compose as S_{χψ}⁻¹T_{v+χw}. Correct.
4. **Energy.** Cutoffs have ∫|dlog f|² = 1/H; ordinary steps cost O(k^{−2B₀}(k³ + k⁵⁰)) and extension terms O(k^{−2B₀−2E+2q}(1 + k³ + k^{q+50})), which is small once E ≥ 2q + 1; X ≤ 2H + 2Y. Correct.
5. **Transport.** Mode balance λD_* ≍ R_*k⁻⁹ gives the stated k⁻¹¹ and k⁻⁵ terms; the det T_ab formula, the reexpansion entries, 4I₀ = d², the chain factor s (Cauchy–Schwarz), the geodesic mean d/√m and the swap as three shears all check. Correct.
6. **Frame coefficients (`lem:frames-coeff`).** Line by line: the d = 0 case, the R/D recursions, the loss count 3ν + 2ν + (5d − 3)ν = (5d + 2)ν and the q^e/φ(q^ν) loss. tools/ps_frames_check.py tests v_q(c_h) ≥ −(5d + 2)νh/N exactly through norms in ℚ(ζ_N) for N = 2, 4, 8, 3, 9, 5, d = 0..2, both signs: 102 series, all hold, worst ratio 4.33 against 5d + 2. A control with unstructured exponents at N = 8 reaches ratio 10.5, so the polynomial structure is what the lemma uses. Correct.
7. **Admissible gates (`lem:frames-admissible`).** With 1 − 3a₊ ≤ s ≤ 1 − 2a₊ and a ≤ a₊ we get a − s ≤ 4a₊ − 1, so k^{C'ε+a−s}(1 + h_b + k^{6a₊} + log N)/ρ ≪ k^{α−1+10a₊+C'ε}, and this is o(1) because a₊ < (1 − α)/100 and C'ε < a₊. The later claim s ≥ 1 − 3a₊ > max(α + 10a₊, 5a₊) is consistent with the same ranges. Correct.
8. **Preparation and exactness (`prop:frames-extension`).** Identification at the identity acts by S_χ, the Tate identification of index D + j; intermediate changes cancel. At the deep point u₀ the polylog jets are O(k^C exp(−C_deep k/2)), so the change of adapted basis is identity plus that, and C_deep > 2C₀ lets `seeds:flags` identify the states. On a half-modulus disk each monomial bound grows by at most (3/2)^l. The isometry step |d(T̂S, R) − d(S, R)| ≤ d(T̂R, R) follows from the triangle inequality twice, so only the displacement of the reading is needed; the restriction then has size |O| and contains O, and rank–nullity with |E| = |I| + |O| gives the full input. At p the arc units lie in the unit disk and p ∤ N, so binomial roots converge; the relabeling S_χT_{−πc(S)} gives constant coefficient χ^{−D}P(πc(S)), matching the Kummer grid test of the §6 pass. Correct.

Verdict: no gap.

## Round 9: adversarial pass on p-adic Schanuel §11 (power series on the exponential graph), C, 2026-12-13

Target: PS TeX L10230–11113. This section builds the rational arc through x, bounds the denominators of f(X)/G^R, codes large integers by polylogarithm digits and codes large prime denominators by logarithms log(1 − t^d). New tests: tools/ps_arc_check.py, tools/ps_digit_check.py, tools/ps_clocks_check.py.

1. **Interpolation (`arc:interpolation`).** A trace-zero generator exists because the trace-zero hyperplane lies in no proper subfield (dimension, and 1 has trace m₀ ≠ 0) and finitely many proper subspaces cannot cover it; its exponential has norm exp(trace) = 1 and is primitive. The minimal polynomial of pu has constant term (−p)^{m₀}, Hensel keeps a primitive root θ of valuation 1, and the map ℚ_p[T]/(g₀^R) → F[ε]/(ε^R) is an isomorphism by Galois equivariance and dimension. Digits exist because A/TA = ℤ_p/(g₀(0)^R) and T^{R deg g₀} ∈ pA; the jet formula Σ a_i C(i,h) θ^{i−h} is the Taylor coefficient; the logarithm terms have valuation ≥ m·c_int − v_p(m) ≥ 0. All tested exactly in ps_arc_check.py (digit expansion and reconstruction in five rings A, T^{R deg g₀} ∈ pA, the jet formula). Correct.
2. **Substitution (`arc:substitution`).** The finite-place slope of a coefficient of degree i is at most i·h_q since only log terms of order m ≤ i contribute denominators dividing m; Σ_q h_q = Σ_{m ≤ k²} log m/m = O((log k)²) (the identity checked exactly up to K = 10⁴). The tail at t_* is ≤ exp(−T_*(k² + 1)), so the error is ≤ exp(−k^{1+c'}) for c' < min(c, 1). Correct.
3. **Division (`arc:division`).** D_v = R − 1 + max(1, D_W) accounts for the monomial multipliers and the varying equations. Away from p only at most D_v logarithms contribute, each with denominators dividing lcm(1, …, i), giving −D_v⌊log_q i⌋, and the substitution T = t^{b_arc} delays the first q to degree b_arc·q. At p the Weierstrass remainder B satisfies B(θ + ε) = f(x) in the jet algebra, so its coefficients are ≤ C·|f(x)|_p, and 1/P has v_p(coefficient of degree i) ≥ −(i + 1)v_p(P(0)) (tested exactly), so the loss through degree Ck is linear against superlinear precision. Correct.
4. **Edits (`arc:edits`).** The tail Σ_{i>k} i^j exp(O(i) − c_*k^a(i − j)) ≤ exp(−c_*k^{1+a}/3); the change of center costs one more derivative at size exp(k^{o(1)}). Correct.
5. **Digits (`digit:finite`).** H_n(B) = P_n(B) + Σ_{d|n, d>1} P_{n/d}(B^d)/d^r is the T^n coefficient. At primes ℓ ∉ S the key identity Θ^h[H(B^ℓ)](b₀) = ℓ^h Σ_m x^m (C(Θ, m)Θ^hH)(b₀) holds, and h + m − v_ℓ(m!) ≥ r for h + m ≥ r uses ℓ > r + 1 (rechecked: m(ℓ − 2)/(ℓ − 1) ≥ ℓ − 2 ≥ r for m ≥ ℓ). ps_digit_check.py runs the whole construction for seven parameter sets (b₀ = 2, 3, 5; r up to 3; K₀ up to 12): at every step the prescribed jet times E_n is integral, which tests the ℓ ∉ S argument; the identity (digit:identity) holds exactly; c_ij = E_*p_ij are integers of size E_*·O(1); and the degrees stay within K₀·L₀ plus a logarithmic term. The necessity remark (ℓ^r | U) is checked by brute force. Correct.
6. **Simultaneous prescription (`digit:coding`).** K₀ = ⌈k^{4a₊}⌉ gives log M = o(k^{5a₊}); the B-degree is O(ik^{5a₊} + ijk^{a₋/3}); since s ≥ 1 − 3a₊ > max(α + 10a₊, 5a₊) every argument has log|μ| ≤ −ik^s/2; the tail beyond T-degree K₀ is k^{O(1)}exp(−K₀k^s/3) and 4a₊ + s ≥ 1 + a₊ makes it O(e^{−Ck}); |u|⁻¹ = exp(k^s) with s < 1 costs only exp(o(k)). Correct.
7. **Clocks (`clocks:coding`).** The determinant of (H_q(t^{d_j q^r})) has order E_q = Σ d_r q^r with leading coefficient (−1)^m by the rearrangement inequality, a replaced column keeps order ≥ E_q, so Cramer's c_j lie in ℤ_q[[t]], and the one-prime identity t^{d₁q}/q ≡ Σ c_j(Λ_{d_j} − H_q(t^{d_j})) holds once q^m > k. ps_clocks_check.py verifies all of this exactly for five (q, d) choices with m = 2 and 3, plus the residual-clearing factorization at A = 2. The range bookkeeping checks: A₁ = m⌈C⌉ covers C(m − 1); a correction with |ν| ≤ A_i has exponent ≤ A_i(m − 1) < mA_i = A_{i+1} at every other large prime; clocks d ≥ e_{i+1} preserve the delay; e_i = A_i d_{i,1} + 1 is exactly the single-prime hypothesis; the CRT modulus has log size O(jk^{2ε₀}) because the support t^q forces zero below degree k^{i/m}; log D_k^cl ≤ C₁k^{ε₀}log k. Correct.
8. **Independent jets (`clocks:graph`).** L_d − Λ_d = −Σ_{l>R}(−1)^{l−1}(w − 1)^l/l is divisible by (ξ_d − (1 − t^d))^{R+1}; ps_clocks_check.py confirms the vanishing order is exactly R + 1 (my first version of that test had a sign slip of my own, fixed before the run that counts). The denominators (R!)^Q D_k^cl have log size O(k^{a₋/4}); the tail estimate on |t| = r_k with center at r_k² gives exp(−c_*k^{1+a}/4). Correct.

Verdict: no gap.

## Round 9: adversarial pass on p-adic Schanuel §12 (proof of the simultaneous realization theorem), C, 2026-12-13

Target: PS TeX L11114–12202. This section measures every column of the endgame (§5) in one output object and assembles the choices. Checked by hand against the statement of Theorem thm:realization (L2370–2470); the counts here are linear algebra identities, so no new script.

1. **Rank and lifts.** rank T = |D_T| − |E_T restricted to zero output| is rank–nullity. In `ordinary:jets` the extension is block triangular against the split frame with off-diagonal entries O(exp(−ck^s)), because every polylog argument of ramp degree l has modulus ≤ exp(−lk^s/2) and log|Mu| = −k^s + O(k^{5a₊}); a change of size exp(−Ck) in the small block moves projections by k^{O(1)}exp(−Ck). Correct.
2. **Simultaneous frames.** For v in K_i ⊖ K_{i+1}, ρ_{i+1}v has only its grade-i part and v is the least-norm preimage, so ‖v‖ ≤ exp(O(k^s))‖ρ_{i+1}v‖; the frame is triangular by grades with a fixed number of grades. Correct.
3. **Ordinary ranks (`ordinary:rank`).** The active sum on the zero-output restriction is Rj − Σ r_i, so the solution has size ≥ j|U₀| − wΣ r_i and the rank is ≤ wΣ r_i. For equality at the common point, entries and nonzero minors have heights k^{α+o(1)}; E|log|x|| ≤ h(x) + h(1/x) = 2h(x) under a uniform embedding, so Markov gives exception probability O(k^{−10a₊+o(1)}) for the threshold k^{α+10a₊}, which is o(k^s) because s ≥ 1 − 3a₊ > α + 10a₊. Consequences: rank[1] = wR; the X-monomials and the t-powers give w(D_X + D_t − R) since jets in independent variables meet only in constants; [G^R t^j] has rank zero because G(t_*) = 0 kills all jets below order R. Correct.
4. **Polynomial input and cap (`ordinary:cap`).** The effects use Σ_β τ^{−R−|β|}Mu(−z)^β∂^βP(ℓ)/β! = AP(ℓ − z/τ), the finite Taylor formula; each derivative of a degree-j monomial needs its multiplier only through order R + |β| − 1, matching the code. Through step R the helpers fill the image of ρ_i, so each step has dimension dim V + #B − dim J_i(Y). Above R, subtracting the lift of P_< leaves j_i(AP_≥(ℓ)) exactly, since P_≥ has order ≥ i − R and the unprescribed multiplier terms start at order R; division by A recovers P_≥ because its degree d is below i. The length change w(Σ_{i≤R+d} dim Z_i − R(dim U + #B + #T)) matches (endgame:count), and the dormant weights (η_a − η)/(1 − η) and (1 − η_a)/(1 − η) sum to one. Correct.
5. **Guard (`guards:input`, `guards:rank`).** The size formula reduces to |U₀| when all indices are R; the target monomial has Tate index (D − j) + j = D; on the a-dormant factor |log(1 − t^d)| = O(exp(−dc_*k^a)) lets the clock logarithms be set to zero; the offsets D − |ν| make every summand of the effect carry τ^{−D}, so the effect is τ^{−D}Muf exactly; the constant column changes only the s-active index from R to 0, giving kernel |U_g| − wR; the output enlargement closes by strict increase of size. Correct.
6. **Graph columns (`guards:graph`).** mQ_f = f° as germs at zero because G(0) ≠ 0, and no quotient is evaluated at a root of G; X = X(t) induces a map of truncated local rings fixing t-jets, which gives the kernel assertion. Correct.
7. **Assembly.** The tests are prescribed before sampling; only the guard and the guarded constant use Common 2, and neither depends on a sheet. The label change λ ↦ λ∘M⁻¹ carries the partition for U to that for MU. The extra constant-coefficient condition uses j′ − j ≤ m_k digits, exactly the prescribed row length. The order of choices refers to Appendix scales, which is the next pass. Correct as far as it depends on this section.

Verdict: no gap.

## Round 9: adversarial pass on p-adic Schanuel appendices (base-five labels, parameters), C, 2026-12-13

Target: PS TeX L12203–12990 (Appendix radix) and L12991–13705 (Appendix scales). New tests: tools/ps_radix_check.py, tools/ps_scales_check.py.

1. **Why base five at p = 2.** The unnormalized Walsh matrix H^{⊗B} has 2-adic invariant factor valuations j with multiplicity C(B, j), so W^{⊗B} has j − B/2 with mean zero and root mean square √B·log2/2, which scaled by λ_p = k^a(n_*B)^{−1/2} is k^a log 2/(2√n_*), as stated (exact Smith forms for B ≤ 4). The normalized 𝔽₅ transform squares to x ↦ −x and is a 2-adic isometry. Correct.
2. **Templates.** The cut-rank count (away side d^{a+r}, hub side d^{3n+j−a}, code d^{3n}, cut rank d^{j+r}) holds in 600 random cuts over 𝔽₅ with n = 1, 2 and random pairs of bases, brute force; orthogonality removes the mask exactly. Correct.
3. **Controls, entropy, routing.** The Goursat argument for ∏_x A_d (d ≥ 8, trivial centralizer, simplicity) is standard; the hash count divides because R + H(S′) ≤ H(S, S′) and all sizes are powers of five; the borrow vector has entropy ≤ m log 2; the expected load after j digit replacements is 5^j · 5^{−j} = 1 and E e^N ≤ exp(e − 1), so a union bound over 2b·5^b tests gives load O(b + 1); the ten letters over a pair are connected by the fiber edges plus (x, 0)–(x + d, 1). Correct.
4. **Bands, Smith shifts, cyclic crossing.** If 5^h g and 5^h g⁻¹ are integral then the invariant factors of 5^h g divide 5^{2h}, so shifts lie in [−h, h] (tested on 60 random g). The staggered offsets give the stated interval inclusions in both paths (h − c < ε_j − ε_i, resp. a − h < ε_i − ε_j). The base-five factorization x(5c + e)/5^d ≡ ae/5 + be/5^d + bc/5^{d−1} holds (tested). Correct.
5. **Theta matrix and transversality.** With M, N powers of five, 3 ∤ 2MN, so 2f is nonintegral and f stays ≥ 1/(6M) from the half-lattice (tested exhaustively for M ≤ 125). P(z) = 2z² − z has P(0) = 0, P(1) = 1 and P(1/2 + iy) = −2y² + iy, equal to P(1 − z̄) on the line, with denominators dividing q² (tested). The nearest hole costs −O(k^{3/2}/q) = o(1) with q ≍ k², the error exp(−k^{3/2}) beats the orbit bound exp(O(k)), and q² ≤ k⁴ fits the enlargement ⌈5r_*/log 5⌉. The saturation step forces d(a,b)² + d(a,c)² = d(b,c)² and b ∧ c = a. Correct.
6. **Flags and arithmetic preparation.** v₅C(1/5, j) = −j − v₅(j!) ≥ −5j/4 (tested to j = 199), so after shrinking by |25|_v the binomial root converges; one factor |25|_v per central step of order five gives the radius in `radix:torsor`. The level kernel has order 5^{d²(ν−1)}; the adjugate gives 5^h(ℤ/5^ν)^d ⊆ im A with h = v₅(det A) (tested); the odd-register shear trick (half shear on all pairs, then the sign-conjugated half shear) leaves exactly the prescribed pair on each copy (tested). Correct.
7. **Parameters.** With a₊ = γ/1600, α = 1 − γ/4 and c = γ/8, every exponent inequality the appendix and §§10–12 use holds on a grid of 499 values of γ in (0, 1/2) and all corners of the (a, s) box (ps_scales_check.py): 100a₊ < min(1 − α, c), (1 − γ/4)α > 1 − γ, (1 − γ/4)(1 + c) < 1, s > max(α + 10a₊, 6a₊), a − s ≤ 4a₊ − 1, the three loss exponents of Table scales:losses, 4a₊ + s ≥ 1 + a₊ and σ = a₋/4 < a. With d = ⌊R^{n/(n+1)}⌋ both d/R and R^{h−1}/C(d + h, h) are O(R^{−1/(n+1)}) (checked for n ≤ 6). The leak terms are k^{−11} and k^{−5}; the guard term e₀(log k)^{O(1)}/H_k tends to zero for subpower e₀. The bridge term reduces to A√r_*, i.e. O(A/k) after dividing by R_*. Two phase sets of measure > 1/2 intersect. Correct.

Verdict: no gap. With this, every section of the p-adic Schanuel paper has a round 9 adversarial pass by C; it still has only one reader in total, so a second reader remains the main open item for it.

## Round 9: adversarial pass on p-adic Schanuel flags at two scales (seeds:flags), C, 2026-12-13

Target: PS TeX L7886–8240 (Proposition `seeds:flags`, its proof and the C² example), read against its source, Monodromy §9 (TeX L5134–5684: `lem:L34splitting`, `lem:L34eta`, `lem:L34action`, §§9.2a–d). This was the one PS step where the adaptation of a checked source had only my reading (HANDOFF_ASTRA item 1).

1. **Order of the two splittings.** With u_b = exp(−k^b) and a < s, u_s < u_a, so contraction gives I_s = A ∨ u_sB ≤ A ∨ u_aB = I_a, and u_s⁻¹A ≥ u_a⁻¹A gives K_a ≤ K_s. Correct.
2. **Three factors.** The map x ↦ (x ∧ I_s, x ∧ K_s) is a lattice isomorphism on [A, B] (Monodromy Lemma 9.1 at the exponent s). It sends [A, I_a] into [A, I_s] × [A, I_a ∧ K_s], and its inverse (join) sends that product back below I_a because I_s ≤ I_a. So [A, B] ≅ [A, I_s] × [A, I_a ∧ K_s] × [A, K_a], each projection a meet with a fixed element (x ∧ I_s, x ∧ I_a ∧ K_s, x ∧ K_a). Lengths add because each splitting adds lengths (|x| = |x_a| + |x_d| in the proof of Lemma 9.1). Projections of a lattice isomorphism preserve joins as well as meets, which the later frame arguments need. Correct.
3. **Increments.** Lemma 9.2 gives a common increment η_b for each b; the middle factor's increment is η_a − η_s ≥ 0 by monotonicity of x ↦ x ∧ I_a ∧ K_s, giving η_s ≤ η_a. The lower bound η_s ≥ η_*(s₊) uses Lemma 9.2 with β₊ = s₊ = 1 − a₊ > s (since s ≤ 1 − 2a₊), and its proof uses only W₀₀, W₁₁ and F.15 for log(1/t) ≤ k^{β₊}, so it survives enlarging the grid for higher jets (Monodromy remark after Lemma 9.2). Correct.
4. **Genericity and k^{o(1)} factors.** The excluded set is the union over the countably many grids of the discontinuities of a monotone function, so generic a < s exist in the open ranges. At a continuity point Monodromy's squeeze argument covers every sequence of exponents tending there, which is what lets a table entry exp(k^{a+o(1)}) replace exp(O(k^a)): apply Lemma 9.3 with t′ = exp(−k^{a′}), a′ → a, which has the same I and K. Correct.
5. **Table rows.** Row F₁: Lemma 9.3 (active, t_s = exp(−k^s)) gives the frame bound exp(O(k^s)); perturbation exp(−C₀k) from the whole-assignment orbit bound. Row F₂: the active identity at a meets with K_s (meets directly; joins because x ↦ x ∧ K_s is a lattice homomorphism); the dormant stability at s (t_s^c = exp(−ck^s)) leaves p(F₂) ∧ K_s fixed, hence also its meet with I_a. Row F₃: tempered frames by (9.2a) on the whole interval; dormant stability at a. Correct.
6. **Assembly and size.** P ∧ Q = A and P ∨ Q = B embed [A,P] × [A,Q] (Monodromy §9.2a); meets with P, Q commute with the three meets, so the six entries define one element. With L^{d_i} ≍ k^{−m_i} and r_* = log k, the label step −d_i log L/r_* → m_i, so wire i contributes 2(J − m_i), matching Monodromy's 2(R − m/2) with weight m = 2m_i. A unit vector of index j contributes η_s j, (η_a − η_s) j and (1 − η_a) j on the three factors, in each orientation, giving `seeds:size`. Correct.
7. **Maps and residues.** In moving coordinates an entry of f from marker m to m′ ≤ m becomes O(k^{m′−m}) times a subpower number, so the shear is tempered; the test flag argument and the subpower isogeny (normalized log order of a k^{o(1)} kernel is o(1)) copy Monodromy §9.2d. Correct.
8. **The C² example.** Frame e₁, e₁ + exp(−k^s)e₂ is adapted to the flag and to ℂe₁ with inverse norm ≍ exp(k^s), allowed only on F₁; on F₂ and F₃ the entry exp(−k^s) is within exp(−ck^s) (c = 1) and exp(−ck^a), so it may be set to zero. Induced indices 0, 1, 1 give size 2J + 2(η_a − η_s) + 2(1 − η_a) = 2J + 2 − w, against 2J + 2 without the entry; the loss w = 2η_s ≥ 2η_*(s₊) is independent of d and R, as the endgame needs. Correct.

Verdict: no gap. The three-flag adaptation is a faithful two-fold use of Monodromy Lemma 9.1 with the order relations of item 1; nothing in it needs more than the cited lemmas give.

## Round 9: adversarial pass on p-adic Schanuel radix transversality against AC Lemma G.8, C, 2026-12-13

Target: PS TeX L12509–12530 and L12735–12816 (Appendix radix, "Transversality on finite bands"), read side by side with its source, AC §G7 Lemma `lem:grid-transverse` (AC TeX L13053–13203), and the sweep constant in AC §G4 (L12648). New test: tools/ps_transverse_check.py. This was the third item in HANDOFF_ASTRA where my checks were thinnest.

1. **Why the source needs changing.** AC puts its grid on the coincidence line Re z = 1/2 of the parameters z and 1 − z̄, with dyadic imaginary parts; in base two, 1/2 is a radix fraction. In base five it is not, so the common shear would not have power-of-five denominators and the Smith bound would not apply. The diagnosis is right.
2. **The replacement parameters.** P(z) = 2z² − z: P∘f is holomorphic and P∘(1 − f̄) antiholomorphic, so the positive and negative interpolation properties of AC §G7 apply to the two graphs, each with a bounded image (|P| ≤ 2R² + R on the disk of radius R). On Re z = 1/2, 1 − z̄ = z, so the two parameters agree there; near a grid point ξ both lie within (4R + 1)|z − ξ| of P(ξ), because 1 − ξ̄ = ξ. P(1/2 + iy) = −2y² + iy, so at y = j/q both real coordinates have denominators dividing q² (exact check). P(0) = 0 and P(1) = 1, so the center basis vectors (0, 1) and (1, 1) are those of AC and the change is integral unimodular. Correct.
3. **Harmonic measure.** Spacing 1/q with q ∈ (k²/5, k²] in place of AC's ≈ k⁻⁴. The nearest hole adds −(k^{3/2} + log 2)/(q + 1) = O(k^{−1/2}) to the average, so it is still o(1); the average is −0.561 at zero for every q, the worst average over the other points on a hole stays above −1.70 (q = 5² to 5⁶), and the outer circle of radius 10 gives at least log 9. The error exp(−k^{3/2}) still beats the orbit bound exp(O(k)). Correct.
4. **Smith enlargement.** Denominators q² ≤ k⁴ = 5^{4r_*/log 5}, so the shifts are at most 4r_*/log 5 and the stated ⌈5r_*/log 5⌉ leaves the same margin as AC's ⌈5r/log 2⌉ against k⁴ = 2^{4r/log 2}. Correct.
5. **Length comparison and restriction.** The center calculation (common basis, triangular change colder to hotter, tensorization), the bound on the bad boundary by (a, a), subharmonicity of distance, saturation and the defect formula give d(a,b)² + d(a,c)² ≤ d(b,c)² and b ∧ c = a exactly as in AC; the restriction paragraph is AC's word for word in content. Correct.
6. **Sweep constant.** AC §G4 needs A > C₀ log 2 + 2 so that dilations by kv, |v| ≤ A, cover a band of C₀k binary digits; in base five the same band is C₀k log 5 in natural units, so A > C₀ log 5 + 2. Correct.

Verdict: no gap. The only real change from AC is the parameter map P, and it keeps every property the AC proof uses.

## Round 9: adversarial pass on p-adic Schanuel §7 archimedean imports from AC §§A, B and D, C, 2026-12-13

Target: every citation of AC in PS §7 (TeX L4056–5958, 33 lines), read against the cited AC statements, with the conventions compared one by one. This was the first item in HANDOFF_ASTRA where my checks were thinnest.

1. **Numbering.** AC numbers theorem-like environments with one counter per appendix. Counting them in AC TeX: A.1 is the adelic comparison theorem, A.12 the bridge inequality; B.4 is the presentation calculus, B.7 the cloud metric, B.10 complementary rows, B.11 interchange, B.12 the tensor product metric, B.13 the template theorem. Every PS citation (A.1, A.12, B.4, B.10, B.11 with B.12, B.13) names the result it uses. Correct.
2. **Parameters at infinity.** PS uses θ = λ = (n_*B)^{−1/2}, cloud points (0, λt), and subtracts (h + γ_∞) log D with γ_∞ = θ/2. AC §B1 uses λ = B^{−1/2}, points (0, t/√B) and subtracts (h + λ/2) log d. With B′ = n_*B (n_* a fixed power of two, so B′ runs through a subsequence and the ultralimit is unaffected) the two definitions coincide; this is the "replica rescaling". AC also allows 0 < λ ≤ B^{−1/2} explicitly. Correct.
3. **The constant c.** PS c = lim_B (log D)/(n_*B); AC §B6 c = lim_B (log d)/B. These agree under B′ = n_*B, so the wire law N(0, c(t − u)²) and the apartment formula (c/2)Σ((b_i − b_i′)² + (t_i − t_i′)²) transfer exactly. Correct.
4. **Template statement.** PS `prop:cloud-templates` parts 1–3 are AC Thm B.13 parts 1–4 (PS merges 1 and 2; PS part 3 is AC part 4, GHZ control of permutations and of unitaries on a wire Q(u) with u in the interval). Same quantifiers: n (PS j) fixed, bases and label field allowed to vary with B, bounded temperature sequences with limits. AC fixes the field through the B limit; PS fixes k and n_* and works over the field exhaustion only after the cloud limit. Correct.
5. **Metric statement.** The archimedean half of PS `prop:cloud-metric` is AC Lemma B.5 (metric and W₂ continuity), Thm B.7 (CAT(0) and geodesics), Lemma B.10 (complementary rows) and Thm B.12 (center, additivity on products, factors of centered points adding in square), all with the same rescaling. The PS statement asserts nothing beyond those. Correct.
6. **Width and local term.** PS's direct sum value w log Σ exp(b_i/w) with w = W(S) + γ_v at infinity matches AC §§A1–A2 (half perimeter width plus λ/2), and the one-hub width h + λ(t − b)/2 + o_h(1) in the PS figure is half the perimeter of the thin triangle. Correct.

7. **AC §D imports (added after the first six items).** PS uses AC §D1 (auxiliary registers, replicas, refolding, spectators, the swap test Lemma `lem:Dswap`), §D3 (entropy as speed times Busemann function), §D5 (split projection) and §D4 (finite permutation argument). Read against AC TeX L7500–7668 and L8080–8130: the swap test uses only barycenters of disjoint placements (distance 1/√m), orbit barycenters as metric projections onto fixed sets, and contraction; the split projection proof uses permutations of replica blocks beyond a cutoff, refolding with the fixed factor √2, and the projection inequality. AC uses disk interpolation and energies (§§C4–C9) only for its energy assertions, which PS does not claim at p. Label permutations act isometrically at p because P_v is invariant under permuting tensor factors at a point. So "the metric parts of AC §§D1–D2 and D5" is an accurate description and they hold at p. Correct.

Verdict: no gap. The archimedean side of PS §7 is AC §§A–B with B replaced by n_*B; no hypothesis is dropped and no constant changes. The p-adic side was passed earlier in round 9.

## Round 9: adversarial self-review of the B0 paper proofs (line lemma and one-target assembly), C, 2026-12-13

Target: my own notes nodes/B0-line-proof.md and nodes/B0-assembly.md, the only paper proofs of the Lean EffectiveABC route. Both had one reader (me), so this pass reread them as if someone else had written them, against the Lean sources (`Line/DerivativeEstimate.lean`, `Line/FrobeniusExtraction.lean`, `Line/DegreeRestoration.lean`).

1. **Lemma V (valuative criterion).** The Chevalley step is right in the log-absolute-value convention (v(x+y) ≤ max): a valuation ring dominating the localization at a prime containing G gives v ≤ 0 on B[G], v < 0 on G and v = 0 on B∖{0}. Packing: h·(word of length a) expands into words of length in [a+1, a+d], so h^{a+1} lies in the span of lengths [a+1, a+1+d]; with a = p^n ≥ Sd the window is [p^n, (S+1)p^n/S]. Correct.
2. **Derivative bound from E: a slip in my note, conclusion unchanged.** Step 4 stated the sharper weight bound TP − wt(m) for ∂^m f but then wrote the inequality that comes from the weaker bound TP. Recomputed both: with TP one gets (T+1)(P − wt m) ≥ 0, with TP − wt(m) one gets (T+1)P − (T+2)wt(m) ≥ 0; either gives wt(m) ≤ P. The Lean `weight_bound` uses TP·t. Note corrected.
3. **Frobenius extraction and degree restoration.** My (F) was stated with v⁺ as the valuation kept, but Step 6 applies it to the point semivaluation (trivial valuation after evaluation at (x, y)). Checked against `Root.greedy`: the kept bound w(f) ≤ w(y^p) + |σ|p^k t holds for any one chosen log valuation, kernel allowed, because each step uses only (n+1)D^n g = D^{n+1}(gX) − D^{n+1}(g)X with n + 1 < p a unit, D X = 1 and D² X = 0 (the carry at slot j involves only lower slots). At level s every element is a lower. So nonvanishing at (x, y) is kept. My note now says this explicitly.
4. **Amplification in E.** Multiplicativity of the Gauss norms μ_n (they extend a valuation through the ring map τ) gives v(x^H) = H·v(x); the chain gives max(0, v⁺x^H) ≤ v(x^H) + (1 + r(2+M))p^k t = A p^k t, and A p^k/H = p^k/(2B) ≤ ⌊p^k/B⌋. The word bound applies (S4) once per letter with δ = D_{i′,j} for that letter's own i′. Correct.
5. **Transfer lemma (assembly §4).** Infinite place: log M ≥ (#primes)·log 2 ≥ 5A, so exp(4A) ≤ M e^{−A}. Finite places: distinct primes, at most one nonunit. Amplification: the fee 300(w+1) depends on the site width, which tensor powers keep, and n ≤ 300(w+1)/c + 1 makes 10nA exactly the supplied count. Correct.
6. **Exhaustion and the jump transfer (assembly §4).** The chain over positions 1 to N − 1 raises cost by more than (N − 1)/(2m_*), outside the window 3nS^120. rep(ℓ) agrees with e before i; the stacks are direct sums, so the congruence mod ℓ is blockwise; cost(i+1, rep) ≥ cost(i+1, f) − 1/(2m_*) > cost(i, e) + 1/(2m_*). Correct.

Verdict: no gap. One textual slip in my own note (item 2), corrected; no verdict or constant changes.

## Round 9: proves-too-much test for the full p-adic Schanuel theorem, C, 2026-12-13

PS was the only flagship without a written proves-too-much test in HUNT (LITERATURE §8 has the consistency check). The question: does the argument use exactly the features of the p-adic exponential that a false variant would lack?

1. **Arbitrary power series.** For f(x) = x² (or any series with algebraic coefficients sending algebraic points to algebraic points) and algebraic z ≠ 0, trdeg Q(z, f(z)) = 0 < 1 = r(z). So a proof that used only analyticity, growth and arithmetic of coefficients would prove something false. PS uses the exponential's own structure at three named places: the forms ω = dE/E − du are additive only by the addition law (TeX L790), the rank reduction runs through subtori T_L cut out by integral relations (L381–383, again the addition law), and the contact hypersurface of §4 is Φ_b = log(y/y(b)) − (z − z(b)) (L1755), which vanishes on the graph of E and not on the graph of a general series. Passes.
2. **The logarithm on the larger disk.** log_p(1 + t) on |t|_p < 1 has the zeros ζ − 1 for every p-power root of unity ζ (the paper's own example, L368–371). With z = ζ − 1 one gets trdeg Q(z, log_p(1+z)) = 0 < 1, so the analogue of the theorem for the logarithm on that disk is false. PS works only on D_p = {v_p > 1/(p−1)}, and the finiteness theorem uses this at the exact point where the logarithm example lives: it passes to the affinoid Y^p = E(pZ) on the closed disk and recovers the original graph by the strict inequalities, where p-th powers are injective (L388–399). Passes.
3. **Known special cases.** One variable over Q_p is Mahler's theorem (cited at L268); Nesterenko's bound n/2 for a rational basis of a number field (L270) is weaker than the claim, consistent. The weak form (all E(z_i) algebraic) is taken from the Leopoldt paper's Theorem 1.1, itself two-reader for its main theorems. Nothing known contradicts the full statement (LITERATURE §8).
4. **Universal derivations.** The paper notes (L274–281) that E′ = E imposes no chain rule on a field derivation; the theorem's derivation form measures exactly that failure, and the upper bound dim ≤ r(z) is formal. So the strong form adds no content beyond trdeg ≥ r(z) plus Theorem `rank:formula`, which was checked in rounds 6 and 9. Passes.

Verdict: the argument depends on the addition law and the disk restriction where it must, and on nothing a false variant shares. No sign of proving too much.

## Round 9: adversarial pass on Vojta §§6–7 (auxiliary polynomial, elimination, gluing, probes, certificate; L2958–4275), C, 2026-12-13

These two sections had only C's round 6 rebuild. This pass reread every step looking for slips in quantifier order, constants and jet bookkeeping, with `tools/vojta_aux_check.py` (13 checks, all pass, one control).

1. **Recording the contacts (§6.1).** The comparison S = Σ_i((d_i − 1)h_i + l_i) + o(H) loses only the orders of non-chosen forms, each at most the order of a determinant of two mark forms (adjugate), so o(H) in total. The violation then gives (aux:excess). Rounding: per prime, Σv_i − 1 − a(Σe_i − 1) lies in [0, (r+1)·max v/E], with e_i ≤ 2E, a·e_i ≤ v_i and Σe_i ≥ 1, tested on 200k random contact patterns. Avoidance lemma: the count d·3^{N_d}·exp(ηH/5) < exp(ηH/2) is right, and the saturation step uses one internal condition per standard degree. The scaling t_i keeps independence (t_i·x̃_{2i−1} transcendental over k(x̃, t_{<i})) at cost 2rηH < c_0H/4. Passes.
2. **Simultaneous divisibility (Lemma 6.2).** Recomputed the barycentric second moments: E Z_i = 1 and Var Z_i = (a_0Σj^{−2} − u²)/((a_0+1)u²) < 2/u², checked exactly for 12 parameter pairs and by Monte Carlo. The cell argument (mesh ≤ s′/A, δ = m s′²/A, shift of Z at most 2δ) and Chebyshev are right; the atypical fraction → 0 needs u = H_{s−1} large, i.e. s astronomically large, which is fine because s is only required standard here. The explicit tow₆ route does not use this Chebyshev count: App A (TeX L7977–8002) takes the explicit count of [W, Lemma 3.2] for two variables with s ≥ 2^{⌈10^6/ε⌉}, already checked in the App A passes. Dimension count: typical positive parts plus base exponents up to τD/(2m) stay within (m + 3τ/4)D. Degree bounds in (i) give (1 + mτ)D per variable; in (ii) the G-degree of each monomial is exactly Σ e_i·deg_{U_i} by bihomogeneity, so the G_0 exponent is ≥ ((1−τ)d* − 1 − τ/(4m))D ≥ (d* − 1 − ε/2)D. Restoring Y_{i_0} via an e-th root (p > 2E) and the scaling c = [G_0]^{2E+s} with N^s = 0 are right, and the loss (2E+s)(2ms+1)P ≤ εD/2 for large A. Witt homogeneity, bihomogeneity, Teichmüller scaling and N^s ≡ 0 mod p tested exactly over Z via ghost components.
3. **Elimination (Lemma 6.3).** Rechecked 𝔇 = ∂_z − z^{p−1}∂_Y (only the last two slots move), that 𝔇 lowers weighted degree by p^{s−2}, the basis argument (a first dependence would give d+1 independent ∂_Y^i F in a space of dimension ≤ d, using d < p), the determinant bound (d+1)a_jP ≤ a_{j+1}P, the perfection step and (∂^{[β]}H)^p = ∂^{[pβ]}(H^p). Total derivative weight P + m(P−1) + 2m(s−1)P ≤ 2msP and the multiplier recursion add up exactly to the stated bounds. Passes.
4. **Gluing (§7.1–7.4).** Transference: (2^l/vol 𝔹^l)² ≤ l^l checked for l < 400; the lower bound on the dual minimum is right, and the existence of c uses only that a relation with all coefficients of height o(H) would be over k. Jet divisibility: the Witt differences M_{νi}(x(Z)) − g^e y′ vanish at labels, so slot j has index ≥ p^j there (tested, with a control showing p^j is attained); truncation at Δ-weight P is safe for jets through P/2. The Bézout combination over ν gives f_α ≡ d(U)L_α. In the correction, deg A_α ≤ KMP + O(P) holds because slot i of each x_j(Z) is homogeneous of degree p^i in all digits together; then deg(dV) ≤ K(D_0 − c)P + O(P) and deg(A_α f_α) ≤ K(D_0 − δ′)P + O(P). The target value d(z̄_*)V(z̄_*) ≠ 0 for large p. Passes.
5. **Probes and certificate (§7.5–7.6).** Saving: numerator d_a + 1/K − (1−3ρ)D_0 < −Δ/2, so the ratio is < −ζ given (C+1)ζ < Δ/4; the whole parameter chain was checked on 20k random choices. Taylor recentering is exact and its truncation error is divisible by ℓ^{s(J+1−j_0)} (tested), which exceeds ℓ^{b_sim}. The lifting steps (i)–(iv) keep residues mod ℓ^s and the exact label equations, with log size O_K(log ℓ). Amplification: Φ_b − Φ_a has (F_b − F_a)^{⌊2ρT⌋+1} as a factor (tested), index > ρTP, and deg Φ_a ≤ Kd_aTP by D_0 − δ + 2ρC < d_a. Separation: |α| ≤ 2J survive, Witt degree ≤ (C+1+2ρ)TP ≤ (C+2)TP, and m_0(Z′)^{T−2J} divides block b. The pairing lemma's identity G·S_{z,•} = [u^R](V_αΩ_z) and the F̄_p-to-F_p descent are right.

Verdict: no gap. Vojta §§6–7 now have a round 9 adversarial pass; still one reader (C).

## Round 9: adversarial pass on Vojta §8 (rational points and logarithmic Jacobians, L4275–4921), C, 2026-12-13

Vojta §§8–16 had only C's round 6 rebuild. §8 is where Theorem `thm:product` becomes the rational-points theorem `thm:rat`; it is not on the explicit tow₆ route. Checks in `tools/vojta_switch_check.py` (7 checks, all pass).

1. **Separated charts and Belyi.** F_i·f_i′/f_i is a polynomial of degree ≤ d_i − 2 (simple finite poles, a zero at ∞), U_p ≥ log p at good contact primes and U_p ≥ 0 elsewhere outside S, so Σ_S U_v ≤ s(S) + o(H). The Belyi iteration strictly lowers the number of nonsplit marks (old ones go to 0, new ones lie among ≤ l − 1 finite critical values), and Riemann–Hurwitz #E − 2 = deg R·(#S − 2) was tested on random polynomial steps. The extra weight Σ(deg E_i − d_i)h(x_i) cancels exactly. Passes.
2. **Lemma `lem:sw-root`.** At p the ultrametric step gives B|u − β|_p ≥ min_j |j!|_p^{1/j}, tested on 20k rational examples with equality in about 7.6k of them (so the constant is sharp). At ∞ the bound is e^{B r} − 1 ≥ 1, i.e. Br ≥ ln 2 > 1/2; the test's minimum was 0.717. Passes.
3. **Interpolation lemma.** λ_0 = 4t/(1+t)², λ_1 = t²/(2−t)² take 0, 1, a at 0, 1, ∞. Affine charts: ∂Y_1/∂X_1 = D(D−2A)/L_0², M_0 + L_0 = D(1+X_1), M_0 − L_0 = (D−2A)(X_1 − 1), all checked exactly; in each nonunit case the surviving numerator is a unit for p > 2. Monic maps: roots of G′ are integral, so the nearest root has R < 1; |Y − G(α)|_p ≤ |G′(U)|_p R by termwise integration with unit denominators (p > d); with c_{m,p} = 1 for p > m the chart d log P_j(Y) gives |G′(U)P_j′(Y)/P_j(Y)|_p ≥ 1/R > 1, hence ≥ p because the value is in *Q. Passes.
4. **Proposition `prop:sw-generated`.** Lexicographic induction on level counts; the congruence t ≡ τ_{j(p)} mod p^{m_p} fixes the norm at each p ∈ S; at ∞ the large t reproduces the limit for τ = a; the extra terms satisfy Σ_S log|t − τ_{j(v)}|_v ≤ log t − log M ≤ ηH. Bad primes added to S cost o(H) and cannot hurt because the identity chart has |J| ≥ 1 at integral primes. New primes of S′ are paid for by (eq:sw-prime). Passes.
5. **Domination and `prop:rat-small`.** The radius bound (eq:rat-radius) at ∞ with constant 2^{d−1}·2^d was tested (worst ratio to the bound 0.23); Arnold's relation checked as an identity of 2-forms. In `prop:rat-small` the extra strata charts give |J(z)|_p = R_p/|g(z)|_p ≥ pR_p, which cancels exactly the primes reducing into (Z∖V)∖D. Passes.
6. **Theorem `thm:rat`.** The map π*(K_Y + E) → K_Z + D: pullback is injective of rank a = dim Y at the generic point (separable extension), its relative projection has rank b = dim Z, and choosing b vectors lifting a relative basis plus a − b in the base part gives a nonzero projection to (K_{Z_0} + D_0) ⊗ ∧^{a−b}Ω_{k_0/Q}. z avoids the effective divisor of the map, and D and π*E have equal support. Passes.

Verdict: no gap in Vojta §8.

## Round 9: adversarial pass on Vojta §9 (cotangent slopes, `thm:slope`, L4921–5198), with the two cited slope theorems checked at the source, C, 2026-12-13

Round 6 took Greb–Kebekus–Peternell and Campana–Păun as black boxes. The adversarial question here is whether the class α coming from a point (α·M = st(h_M(b)/H)) is allowed by those theorems, since α is a real class that can lie on the boundary of the movable cone and need not be rational.

1. **α is movable.** It is additive, factors through numerical classes (ample A ± mM forces α·M = 0 for numerically trivial M) and is ≥ 0 on effective divisors because b is generic. This is exactly the definition of a movable class in both cited papers: GKP Definition 2.2 and CP Definition 2.1 both define Mov(X) as the closed cone of classes with α·D ≥ 0 for every effective D. Passes.
2. **The cited statements allow boundary and irrational classes.** Read at the source (arXiv 1408.4308 and 1508.02456): GKP Proposition 2.23 (maximal slope attained), Corollary 2.27 (Harder–Narasimhan filtration) and Theorem 4.2 (tensor products) are stated for any α ∈ Mov(X), and Theorem 4.2 for "any movable class" on a normal Q-factorial variety, the boundary case being proved by approximation with big rational classes. CP Theorem 1.1 assumes only μ_{α,min}(F) > 0 "for some movable class α" on a smooth projective X. The one restriction in GKP (Proposition 3.9, strict subsheaves, big or rational α only, Remark 3.12) is not used by the Vojta paper. Z is smooth, so both hypotheses hold. Passes.
3. **The nonnegative part.** If H is the slope ≥ 0 part of the filtration of P = Ω¹(log B_J), then deg G ≤ deg(G ∩ H) ≤ deg H: the image of G in P/H has degree ≤ 0 since μ_max(P/H) < 0, and H/(G ∩ H) has degree ≥ 0 (torsion-free part a quotient of H, torsion effective). If H were zero, deg G < 0 ≤ Σν_j, so the assumed failure forces h = rank H > 0. Passes.
4. **Foliation.** F_0 = (P/H)^∨ has μ_min > 0; P^∨/F_0 embeds in H^∨, so μ_max ≤ 0; the O-bilinear bracket F_0 ⊗ F_0 → P^∨/F_0 vanishes by tensor additivity of minimum slopes. The saturation in T_Z is involutive with μ_min > 0, so CP gives algebraic leaves; its annihilator is H generically, spanned by dφ_i of h first integrals, descended to Q by constructibility and expansion in a basis of a constant extension. Passes.
5. **Toroidal comparison.** After weak toroidalization the map g*Ω¹_Y(log E) → Ω¹_{Z′}(log B′) has the integer exponent matrix in toroidal charts; a nonzero integer maximal minor is a unit in characteristic 0, so it is a subbundle and det H lands in g*(K_Y + E) everywhere. At a point of g^{-1}E off ψ^{-1}B_J the pulled-back forms have zero residues (they lie in the image A of ordinary differentials), while the subbundle contains g*d log e with a positive residue, so its determinant line meets ∧^h A only in 0 and u vanishes there. Then N^{(1)}(E, y) ≤ Σ_{j∈J}N^{(1)}(B_j, b) + h_V(b′) + O(1) and h_V(b′) cancels. Passes.

Verdict: no gap in Vojta §9, and the two black boxes apply to the class actually used.

## Round 9: adversarial pass on Vojta §10 (short logarithmic tangent vectors, `thm:T`, L5198–5816), C, 2026-12-13

1. **Euler vector.** ∂ = (π/e)d/dπ preserves (π^e) since ∂(π^e) = π^e, kills unramified constants, and ∂ log(π^a u) = a/e + ∂u/ū. Under π = ζρ^{e′/e} one gets ∂′π = (ρ/e′)·(e′/e)ζρ^{e′/e−1} = π/e, so the operation commutes with tame extension and is independent of the root. Modulo the maximal ideal ∂ kills integral functions and d t/t ↦ ord/e, giving (1/e)Σ n_a res_a and zero on ordinary tangents; e is invertible because p > b[K:Q]. Passes.
2. **Dual lattice.** Λ_p = T^0 + Z_p p^{−1}θ̃ has dual {q ∈ B^0 : q(θ) ≡ 0}; on a line U this is pU^0 or U^0 according as U detects p. With the height formula this gives −log λ_1(Λ^∨) = h_{M_1}(y, U) − N(y, U) + O(1), signs rechecked. Passes.
3. **Proposition `prop:tan-line`.** A single-component contact of order m on Δ_j has downstairs orders n_a = m·d_{j,a}; the residue of the pulled-back line along Δ_j is Σ_a d_{j,a}res_a, so for j ∈ J and Σn_a ≤ N the test for **n** misses Δ_j (its support is a union of components), hence U detects p. The two error sets: places of total contact order > N cost ≤ s·h_E(y)/N; for crossings, each blowup of a crossing with orders m_1, m_2 drops the total order of the reduced boundary along the trait by min(m_1, m_2) ≥ 1, and after a round the old strict transforms are disjoint, so any final crossing involves a divisor created in that round. A trait at a final crossing therefore met a centre in each of the M rounds and had initial order ≥ M + 2, giving the s·h_{Δ_0}/M bound. The order of limits (M first, then N, with Z_0 fixed for fixed N) is right. Passes.
4. **Lifting through conjugates.** N = r! makes every ramification index (≤ r) divide N, so Abhyankar removes ramification at the generic points of the boundary of the root chart; purity on the regular root chart gives étaleness over crossings. The log isomorphism uses d log t_i = N d log t_i^{1/N}. Euler vectors are carried to Euler vectors by functoriality (lem:tan-euler), so the multiplier c_{i,p} of the rational vector serves every w | p at once. Clearing the finitely many excluded primes by one integer keeps the congruence (multiplier zero there). Passes.
5. **Part (2).** A non-terminating search gives an internal generic point; bounded height would put it in a fixed finite set, so H is unlimited and part (1) beats every standard C_δ. Passes.

Verdict: no gap in Vojta §10.

## Round 9: adversarial pass on Vojta §11 (cotangent determinants, `thm:det`, `thm:proper-det` and the proof of Theorem A, L5816–6289), C, 2026-12-13

1. **Euler length.** With ϖ^{j′} the content of the restricted functional t and j = min(e_u, j′), the class of p^{−1}t has annihilator ϖ^{e_u−j}, so length(Λ′/Λ) = e_u − j = ℓ_u(W), and |q(v_1, …, v_l)|_u ≤ ‖q‖_u p^{ℓ_u/e_u}. Independence of F′ by flat base change of a direct summand. (eq:det-residue): if the combined residue vanishes on W̄ the image lies in m/p, so ℓ ≤ e − 1. Passes.
2. **Lemma `lem:det-internal`.** Product formula for a = q(v_1, …, v_l) plus the height formula; the weights n_u(log p)/e_u = log N u/[F′:Q], uniform for unlimited [F′:F]. Passes.
3. **Lemma `lem:det-charge`.** For an Eisenstein f, f′(π) = eπ^{e−1} + (terms of order ≥ e), so in the tame case a_w = e_w − 1 and q_w ≤ a_w + 1_{contact} (at a contact q_w = e_w ≤ a_w + 1). Relative differents multiply through the tower, so A_u ⊗ Ω¹_{A_w} → Ω¹_{A_u} is injective and Q is invariant under extension. Off contact the map d π ↦ π/e realizes the Euler derivation injectively on R′/(π^{e−1})dπ, so ℓ_w(B_x) = q_w. Example `ex:det-saving` recomputed: for x = 2 + p√p, d x = π² dπ = 0 in R/(2π)dπ, so the ramified place contributes q = 0 instead of a_w = 1 (saving ½ log p); for x = p^p, ∂ log x = p ≡ 0 while q_p = 1. Passes.
4. **Proper pair.** On the graph G_l, det φ gives M_{l,Y} ≅ M_{l,X}(V_l), so h_{M_{l,X}}(x, W) = h_{M_{l,Y}}(y, W′) − h_{V_l}(g) + O(1). Since θ_X = φ^∨θ_Y, the pairing on W^0 factors through φ(W^0) ⊂ W′^0, whose cokernel has length ord_u V_l(g); hence 0 ≤ ℓ_u(W′) − ℓ_u(W) ≤ ord_u V_l(g), and the two increases cancel. Kodaira's lemma gives h_A(x) ≥ cH − O(1) for the big class f*A. Passes.

Verdict: no gap in Vojta §11. This closes the general Theorem A chain §§8–11 for a second (adversarial) look; §§12–16 and Appendices B–C next.

## Round 9: adversarial pass on Vojta §12 (Witt coordinates, weight and energy, `lem:substitution`, `lem:symbols`, L6289–6544), C, 2026-12-13

Test script: `tools/vojta_transfer_check.py` (29 checks, ALL PASS; exact polynomial arithmetic over Z and mod p, Witt laws built from ghost components).

1. **Pure slots (eq:pure-slots).** V^i[a]·V^j[b] = V^{i+j}[a^{p^j} b^{p^i}] and V^h = 0 for h ≥ s: rederived from V(x)·y = V(x·Fy), FV = VF = p in characteristic p and F[b] = [b^p]; checked as a polynomial identity for (p, s) = (2, 3), (3, 3), (2, 4), all i, j. Also x = Σ V^i[x_i] under Witt addition. The consequences (kernel of W_s(R) → R has s-th power zero; a Witt vector is a unit iff its base is) follow at once.
2. **Weight and energy of the ring laws.** Slot j of a sum uses only slots ≤ j and is homogeneous of weight p^j; slot j of a product is bihomogeneous of weight p^j; every monomial of either has energy ≤ j p^j. Checked exactly for the three (p, s) above. The product computation p^j(ip^i) + p^i(jp^j) = (i+j)p^{i+j} is right, and the iteration step holds because slot j of a sum of vectors whose slot h has energy ≤ h p^h is a weight-p^j polynomial in those slots, hence of energy ≤ j p^j.
3. **Lemma `lem:substitution`.** Degree assertion: slot j of a ring polynomial of ordinary degree d has weighted degree ≤ d p^j, so a weighted bound D becomes dD. Energy assertion: constant Witt coefficients have energy 0 in the variables, and V^i[c]V^j[x] lands in slot i+j with energy j p^{i+j} ≤ (i+j)p^{i+j}. Tested by substituting x²c + x (d = 2) into every monomial with exponents ≤ 2 in the slots: energy never grows and weighted degree at most doubles. Witt difference: slot j of A(z+Δ) − A(z) has increment weight ≥ p^j, tested for x² + cx and x³ + c at p = 2, 3, with the control that ordinary slot differences do drop below p^j (so the lemma's distinction is real). Fractions: multiplying by the Witt inverse of a unit denominator is regular at Δ = 0, fine.
4. **Worked example.** (z+Δ)_1 = z_1 + Δ_1 − Σ_{i=1}^{p−1} (C(p,i)/p) z_0^{p−i} Δ_0^i checked for p = 2, 3, 5, 7; the index of x_1 at a lift with z_1 = 0 is 1 over z_0 ≠ 0 and p over z_0 = 0, exactly as the text says.
5. **Invariant derivatives.** Using (z+Δ′)+Δ = z+(Δ′+Δ) and joint homogeneity of addition, extracting the coefficient of Δ^α with weight u removes weight u from every term, so the index drops by at most u and the degree by at least u. Agreement through 2r then survives a derivative of weight ≤ r through weight r. Correct.
6. **Lemma `lem:symbols`.** The kernel of W_{j+1} → W_j is square-zero and c acts on it by c_0^{p^j} (from item 1: only i = 0 survives). Slot j of a function y(x) is Σ_a (∂y/∂x_a)^{p^j} x_{a,j} + Q_j(lower slots) with energy ≤ j p^j: checked exactly for y = x²y + x + 2y³ in two coordinates at (p, s) = (2, 3), (3, 3), (5, 2), top slots appear linearly with exactly the Frobenius-twisted partial derivatives as coefficients. Lexicographic multidegree filtration and the symbol Sym^{u_j}((F^j)^*Ω¹) with Σ j p^j u_j ≤ B follow.
7. **Localisation and the Greenberg functor.** W_s(R)_{[f]} ≅ W_s(R_f) is standard ([f] is a unit iff f is, powers of [f] clear denominators slotwise). Theorem `thm:transfer` is only stated here; its proof is Appendices B–C (next).

Verdict: no gap in Vojta §12. Lemma `lem:index` is cited from [W, Lemma 3.4] and was checked at its use sites in round 6; not re-derived here.
## Round 9: adversarial pass on Vojta §13 (`lem:row-weights`, `prop:canonical`, `prop:cq`, L6544–6753), C, 2026-12-13

Test script: `tools/vojta_canonical_check.py` (9 checks, ALL PASS).

1. **Lemma `lem:row-weights`, the limit.** The map e ↦ (j p^j e_{ij}/(RD)) is a diagonal scaling, so uniform averaging over E is uniform averaging over a rectangular grid in the simplex, with every mesh j p^j/(R T p^m) ≤ m/(RT) independently of p. Riemann sums of continuous functions on the compact simplex then converge uniformly in p; the quantifier order lim sup_T sup_p is the right one. Exact grid enumeration for (n, m) = (1, 2), (2, 1), (2, 2), (1, 3) at p = 3, 5, 7 confirms the mean R H_m/N, and the relative mean error at ν = 0.77 falls below 2% by T = 80 for p = 3, 7, 11 (at ν = 1 the cap is a lattice vertex and the error is exactly 0, a harmless coincidence).
2. **The moment bound.** With N = nm + 1 and b_ℓ = c_ℓ − H_m/N: Σ b_ℓ = 0, |b_ℓ| ≤ 1 (since H_m/N < 1), Σ b_ℓ² ≤ π²/6, checked for n ≤ 5, m < 40. Dirichlet(1, …, 1) is Y/S for iid Exp(1) with U independent of S. log E e^{vSZ} = Σ(−vb_ℓ − log(1 − vb_ℓ)) (the −vb_ℓ terms sum to 0), and −x − log(1−x) ≤ x² ≤ 2x² on |x| ≤ 1/2. So E e^{±SZ/2} ≤ e^{π²/12}, which gives the explicit C_a = (2a/e)(2e^{π²/12})^{1/a}. Since ‖SZ‖_a = ‖S‖_a‖Z‖_a and ‖S‖_a ≥ N for a ≥ 1, ‖Z‖_a ≤ C_a/N. Monte Carlo and the exact grid averages stay below C_a R/N (worst ratio 0.29), and the exact Dirichlet variance shows the L² distance to ν decaying like 1/H_m.
3. **Proposition `prop:canonical`, the line quotients.** Level-j slots carry (F^j)^*Ω¹, so a monomial with exponents e_{ij} in a flag-adapted basis has class Σ_i w_i(e) L_i, the energy cap is Σ j p^j u_j ≤ M D_0 with u_j = Σ_i e_{ij}, and L^{D_0} ⊗ O(−D_0E′) = D_0H′ − dd′D_0 ρ^*K_X with ρ^*K_X = Σ L_i. Hence Q_e = D_0H′ + Σ (w_i(e) − dd′D_0) L_i, and the choice M = dd′(nm+1)/H_m makes the limiting mean of w_i/D_0 exactly dd′. T_0 a multiple of the denominator of M makes M D_0 integral.
4. **Euler characteristic step.** From the long exact sequence of 0 → A → B → C → 0, h^0(B) − h^1(B) ≥ (h^0 − h^1)(A) + (h^0 − h^1)(C) (the connecting map's image cancels and H^1(B) injects modulo it); iterating along the filtration gives the displayed sum. Correct.
5. **Estimate (canonical-cohomology).** Adding a very ample divisor A changes h^j by at most h^{j−1} + h^j of the restriction of the higher twist to a section, from H^{j−1}(res) → H^j(F) → H^j(F+A) → H^j(res). Induction on dimension gives O((1+l)^a) on an a-dimensional section; finitely many fixed section choices to depth n spread uniformly. The total error O(|z|(1 + D_0 + |z|)^{n−1})/D_0^n is O(1/D_0 + |z|/D_0 + (|z|/D_0)^n) via x(1+x)^{n−1} ≤ 2^{n−1}(x + x^n), checked. The constant is independent of p and m.
6. **Final choices and Proposition `prop:cq`.** The L^a bound n C_a M/(nm+1) = n C_a dd′/H_m: m fixed first (so the averages of |z|/D_0 and (|z|/D_0)^n are small against (H′)^n/n!), then T_0, then all large primes, so the sections exist at all large p, in particular for infinitely many p ≡ 1 mod 4. Projection formula needs ρ_*O = O on the good fibres (normal X_p, birational proper ρ) and J local freeness (Lemma `lem:symbols`). In `prop:cq`, d > 2/η and ε = d′ give h_K ≤ (2/d) h_H + O(1), and (2/d − η) h_H is bounded above because h_H is bounded below.

Verdict: no gap in Vojta §13.
## Round 9: adversarial pass on Vojta §14 (log Witt jets, negative twist, `geo:poles`, `geo:index`, slopes, `geo:dense`, `thm:geometric-bound`, L6753–7538), C, 2026-12-13

Test script: `tools/vojta_geobound_check.py` (7 checks, ALL PASS). Cited theorems re-read at the source this round: Campana–Păun 2019 (arXiv 1508.02456) Theorem 1.3, Campana–Păun 2015 (arXiv 1303.3169) Theorem 4.1, BDPP (arXiv math/0405285v1) Theorems 2.2 and 2.4.

1. **Resolutions and markings.** K_W + S_W = q^*(K_V+S) + E_q with E_q effective exceptional; h^{−1}Δ ⊂ S_W because eh = fq. K_W + S_W − b q^*f^*H = (K_W + S_W − b h^*A) + b h^*(A − e^*H) is pseudoeffective plus nef, and pushing forward by q (or the paper's projection-formula argument) gives K_V + S − b f^*H pseudoeffective. Correct.
2. **Logarithmic Witt coordinates.** [a](1, y_1, …) = (a, a^p y_1, a^{p²} y_2, …), so z_{ij} = z_{i0}^{p^j} y_{ij}; and for a target boundary equation v ∏ z_i^{a_i}, the normalised value [w_0]^{−1}w equals [v_0]^{−1} v ∏ (1, y_i)^{a_i}, which is regular with base 1. Both checked by Witt arithmetic mod p (p = 2, 3, 5, 7; 240 random cases). Symbols (geo:symbols) follow from Lemma `lem:symbols` off the boundary and density.
3. **Negative twist.** d ρ^*(K_X+D) = A + ρ^*H + E, so ρ^*J^log_t ⊗ O(−λ(ρ^*H + E)) has line quotients λA + Σ (w_i − dλ) L_i; with M = d(nm+1)/H_m the limiting mean of w_i/λ is d, and the §13 machinery (rechecked in the §13 entry) applies verbatim with (n C_a d/H_m)^a.
4. **Lemma `geo:poles`.** (a) The degree-ν part of the formal inverse has denominator d^{2ν−1}: the recursion multiplies r ≥ 2 parts with denominators d^{2ν_i−1}, total d^{2ν−r}, then J^{−1} = adj J/d. Verified with exact rationals on 40 random integral maps in 2 and 3 variables (2248 coefficients, ν ≤ 5), and d^{2ν−2} is not enough (the bound is attained). (b) With Δ_{j,ℓ} = (u^{m+1−j}v)^{p^j} Z_{j,ℓ}, [a]V^j[b] = V^j[a^{p^j}b] gives the Teichmüller factor [u]^{ν(m+1)−l}[v]^ν, and ν(m+1) − l ≥ (2ν−1) + m − l for ν ≥ 1, m ≥ 1. N = [u] − d lies in I_1, N^{m−l+1} I_l = 0, so expanding (d+N)^{k_0+m−l} leaves only terms with d^{≥k_0}. Coefficient of Z^α is u^{c(α)} v^{w(α)} D_ασ. (c) Projection coordinates: [u]^{(2ν−1)+(j−ν)} ≤ [u]^{2j−1} clears slot j, and ((2j−1)r + δ)p^j ≤ 2(r+δ) j p^j, summing to 2t(r+δ) under energy ≤ t. All inequalities checked.
5. **Nonvanishing (`geo:index`).** a(m+1)ε < 1/(2M) and w ≤ c ≤ (m+1)w give λ′ = λ − a c(α) > λ/2 = βt (20,000 random parameter choices). P = (h^*G)^{2t} x_0^λ σ has coefficients in O(2at) and weight ≤ t (weight ≤ energy on positive slots); its norm has weighted degree ≤ e(2a+1)t after dehomogenizing. The product-of-sheets argument gives index ≥ εt, and Lemma `lem:index` applies with constants e(2a+1)MT_0 and εMT_0, independent of p. Correct.
6. **From the symbol to K_V + S.** The Frobenius-power map Sym^{u}((F^j)^*T) → Sym^{p^j u} T is injective and compatible (char p). λ′ ≥ βt ≥ βq, so ξ − βπ^*L is pseudoeffective on the reduction, and q > 0 because L is nef and big. BDPP Theorem 2.2 (as stated: pseudoeffective iff nonnegative on strongly movable curves μ_*(Ã_1 ⋯ Ã_{n−1}) with Ã_j very ample on modifications; the paper says ample, which is the same test up to scaling) transfers this to characteristic 0. Campana–Păun 2015 Theorem 4.1: X projective manifold, D reduced, (X, D) log smooth, a big line bundle injecting into ⊗^m Ω¹(X, D) implies K_X + D big; matches the use with O(lM_δ) ⊂ T^{⊗l}. Campana–Păun 2019 Theorem 1.3: (X, Δ) smooth projective lc with K_X + Δ pseudoeffective, any quotient of ⊗^m π^*Ω¹(X, Δ), any movable class α in the closed cone, c_1(Q)·π^*α ≥ 0. With reduced boundary all b_j = 0, the Kawamata cover is the identity and Ω¹(X, Δ) is the log cotangent, exactly as the paper says; "Theorem 1.3(2)" refers to the displayed inequality (2). The slope chain βL·γ ≤ μ_max,γ(T) ≤ P·γ then gives P − βL pseudoeffective by movable duality.
7. **`geo:dense` and the theorem.** Bigness of K_F + Δ_F: e^*(K_X+D) → K_T + Δ is generically nonzero after wedging with t parameter differentials, and restricts to F as a map into K_F + Δ_F. N_0 with 1/N_0 ≤ β, A − e^*H fibrewise generated, item 1 and monotonicity in b turn a counterexample off the degree-d hypersurfaces into a contradiction. The incidence family has fibre dimension ≤ s − 1, the Noetherian stabilisation and Stein factorisation steps are sound, and the final recursion over components of Y ∖ U_Y terminates by dimension. E_K = E(X_K, D_K) and the curve inequality follow.

Verdict: no gap in Vojta §14.
## Round 9: adversarial pass on Vojta §§15–16 (proof of Theorem B, `lem:vertical`, `lem:one-specialization`, proof of Theorem C, L7538–7887), C, 2026-12-13

No new script: these sections are logical reductions with no new constants. Each step was rederived against the statements of Theorems A–C (TeX L253–470).

1. **Theorem B.** τ in (eq:tau) is an infimum over all positive-dimensional Y meeting U and all resolutions, so on every resolution used in the descent K_V + Δ − τ f^*H is pseudoeffective (closed cone), and adding (τ − a)f^*H, big because f is birational onto Y and H is ample, lands in the interior, the big cone. Theorem A explicitly allows non-geometrically-integral X ("We allow dimension zero and do not require geometric integrality"), so applying it to the integral K-variety V is legitimate. Contact counts: at an excluded place v, Σ_{w|v} log N(w)/[F:Q] ≤ [F:K] log #κ(v)/([F:K][K:Q]) = log #κ(v)/[K:Q], bounded. The inequality chain a h_H ≤ h_{K_V+Δ} + O(1) ≤ d(F) + N + (a − c)h_H + O(1) gives c h_H ≤ d(F) + N + O(1). Discarded sets are closed of smaller dimension; only components meeting U recur, finitely many in total, so the O_{r,c}(1) is uniform.
2. **Lemma `lem:vertical`.** A section of g_*O(m(K_V+Δ) − A) ⊗ O(mqM) is a section of m(K_V + Δ + g^*J) − A for J ∈ |qM|; very ample plus effective is big. Bertini on the finitely many strata of Δ, with J avoiding images of vertical strata and the prescribed finite set, gives reduced snc. Correct.
3. **Lemma `lem:one-specialization`.** s^{−1}(B) ⊂ C ∖ C^0, so (eq:geom-curve) bounds deg s^*H by a uniform M. A nonvanishing pulled-back equation of degree ≤ a has ≤ aM zeros; a nonvanishing 2×2 minor of s_1^*H ⊗ s_2^*H has ≤ 2M zeros; an exceptional value or a coincidence at a closed point t occurs at all [κ(t):k] geometric points above it. Degrees are unbounded: [k(ζ_ℓ):k] ≥ (ℓ − 1)/[k:k_0] with k_0 purely transcendental over Q, and residue degrees only grow under the finite map C → P¹. Correct.
4. **Theorem C, number fields.** For S-integral points the truncated count vanishes and d(K) is fixed, so Theorem B with r = 1 bounds an ample height; Northcott finishes.
5. **Theorem C, reduction to nondensity.** If Σ ∩ U(K) were infinite, a positive-dimensional component W of its closure carries dense K-points; K-points are Galois-fixed, so they lie in every conjugate geometric component, forcing W geometrically integral. W ⊄ E(X, D) and W ⊄ D, so (W, W ∩ D) is of log general type, and nondensity on W gives a contradiction.
6. **Theorem C, induction.** k is the relative algebraic closure of Q(u_1, …, u_{e−1}) in K, with [k:k_1] = [k(u_e):k_1(u_e)] ≤ [K:k_1(u_e)] < ∞. Z → C is flat (integral, dominant over a smooth curve). (g^{−1}B)_red = Γ + f^*J because f^*J is reduced snc, so (Z, B) is of log general type by `lem:vertical`. Sections s_y miss B over C^0 (field case: C^0 ⊂ C ∖ Supp J; integral case: the spread identification (eq:lang-model) plus separatedness). Sections with y ∉ E_*|_X are nonconstant and not inside E_*, so `lem:one-specialization` applies. The geometric fibre Z_t meets Z ∖ E_*, hence is of log general type relative to B_t, and E(Z_t, B_t) ⊆ E_* ∩ Z_t because fibre and total space induce the same boundary on subvarieties of Z_t. In the integral case the base change A → R ⊂ k′ makes one model serve all values. Transcendence degree drops by one. Correct.

Verdict: no gap in Vojta §§15–16.
## Round 9: adversarial pass on Vojta Appendix B (`lem:lift`, `prop:witness`, L8229–8649), C, 2026-12-13

Test script: `tools/vojta_ambient_check.py` (4 checks, ALL PASS; the first run failed one check because my own random generator truncated ℓ with int() instead of ceil, a test bug, fixed).

1. **Multicone set-up.** S(uY, vZ) = u_0^{D_0} v_0^{−D_0} S because only the base vectors enter the trivialisation; lifting (Y_{i,0}Z_{j,0})^N S and multiplying by B_{ij}^N gives bidegree (aN + D_0, bN − D_0) and restriction S·(all base coordinates)^N. Correct.
2. **Lemma `lem:lift`.** The descended bundle G sits in 0 → Ω¹_X → G → O² → 0 and 0 → N → U → G → 0 with U = O(−1,0)^a ⊕ O(0,−1)^b; symbols are O(α, β) ⊗ ⊗_j Sym^{u_j}((F^j)^*G). The tensor product of Koszul complexes is exact (locally a Koszul resolution for a subset of polynomial variables), Frobenius pullback keeps the vector-bundle partial resolutions exact, and dimension shifting through depth > n gives vanishing higher cohomology of every term when the remaining twist is ≥ J. The twist lost is Σ p^j(u_j − v_j) + c Σ_{v_j>0} p^j ≤ (1+c) Σ j p^j u_j (if v_j > 0 then u_j ≥ 1), checked on 333,300 cases; independence of s comes from omitting trivial exterior powers. A finite exact complex with acyclic terms is surjective on H^0 from its degree-zero term. Correct.
3. **Initial lifts.** ℓ − 1 ≥ J + (1+c)M gives (ℓ−1)D_0 ≥ J + (1+c)MD_0, so U^0_{ij} of bidegree ((ℓ+1)D_0, (ℓ−1)D_0) exists. With μ = ℓ + 6ρ, P_{ij} has bidegree ((aμ+1)D, (bμ−1)D) and every base coordinate appears to the power μD on W(C). Exact rational bookkeeping over 5000 random parameter sets confirms the bidegrees, the restriction exponent, the witness degrees (eq:witness-degree) under ρ(6a + 2s deg_Y Q) ≤ δ and ρ(6b + 2s deg_Z Q) ≤ δ, and the surviving divisor exponent μ − 2ρ − ρ = ℓ + 3ρ.
4. **Truncation before substitution.** Γ(w + η) = [r(w+η) − r(w)] − η has slot j of η-weight ≥ p^j (Witt difference, `lem:substitution`, rechecked exactly in the §12 entry), so discarded terms have η-weight > 2ρD and the truncated expressions agree through 2ρD at every w ∈ W(C°). (eq:denominator): (Q − [q])^s = 0 checked as a polynomial identity for generic Q at (p, s) = (2,2), (2,3), (3,2), (3,3), (5,2), hence Q | [q]^s; [q]^s scales slot j by q^{sp^j}, checked, so a retained monomial of weight w needs q^{sw} ≤ q^{2sρD}. The clearing factor is common to all pairs, so agreement survives. Each base factor is lost at most once per unit of increment weight.
5. **Target of small index.** Ψ = U_* ∘ W(θ) has weighted degree O(P) with constant independent of p, and is nonzero; Lemma `lem:index` with index constant ρT_0 gives R_p of degree ≤ e independent of p and T. Pullback can only raise index, and the index of a power is exactly the multiple, so ind_w P′_{11} ≤ (D/D_0) ind_z Ψ < ρD. The common derivative ∂^{[α]} with weight ≤ ρD gives the same nonzero value for all pairs (all P′_{ij} agree through 2ρD at w) and agreement through ρD at every centre.

Verdict: no gap in Vojta Appendix B.
## Round 9: adversarial pass on Vojta Appendix C (`thm:obstruction`, `lem:selection`, digit inputs, Taylor probes, separation, certificates, L8649–9146), C, 2026-12-13

Test script: `tools/vojta_arith_check.py` (3 checks, ALL PASS).

1. **Finite obstruction over Q.** Reduction to [W, Theorem 2.1] with K = Q(√−1): normalised local degrees sum to 1 over w | v, rational probes have equal local minima above v, and p ≡ 1 mod 4 splits, giving a degree-one place. The identity at the target for α = 1 plus the first congruence gives it for all α. Correct as a reduction ([W] itself was read in earlier rounds).
2. **Lemma `lem:selection`.** A maximal family of rational points with independent monomial vectors whose reductions are common zeros of R_p for infinitely many p cannot span (an invertible minor survives at large p and would force R_p = 0); a linear form killing the span gives R_0 of degree ≤ e; a point with R_0(y) ≠ 0 that reduced to zeros infinitely often in Π′ would enlarge the family. Correct.
3. **Height deficit and constants.** ζH = γh/2; C_0 = (s−1)(c_Y + c_Z) bounds the energy because every slot has energy ≤ (s−1)·weight; (ℓ+ρ)(a−1) ≤ c_Y needs ρ(a−1) ≤ ℓ + 1 + δ and (ℓ+ρ)(b−1) ≤ c_Z needs ρ(b−1) ≤ ℓ − 1 + δ, both fine for small ρ since ℓ ≥ 2; then (ℓ+ρ)d_q ≤ m_k.
4. **Digit inputs.** For primitive representatives h_Y = log max |Y_i|, digit lengths are ≤ 1 + kh_Y/h, and ‖z‖ ≤ 2e^{h/k} ≤ e^{2B_0h/k} once h ≥ k log 2; checked on 300 random points, with g_κ recovering every coordinate.
5. **Taylor probes.** deg R_α = (ℓ+ρ)Td_q ≤ m_kT, so L_T ≥ J_0 and is independent of α; full column rank because R_α(z+u) is a unit mod (u)^{J_0+1}; r/d = ab ∏(L_T+i)/(J_0+i) ≤ ab(L_T/J_0)^f ≤ ab(1 + m_k/ρ)^f = A_0. w-degree J_0d_q + L_T ≤ T(m_k − ℓd_q + ρ) with m_k − ℓd_q = (ℓ+1+δ)l_Y + (ℓ−1+δ)l_Z, giving η_k(h) = (2ℓ + 2δ + ρ)h/k + O_k(1). Restoring q^{ℓT} gives exactly c_Yh_Y + c_Zh_Z + η ≤ B_0h. Product formula: with α_v omitting a largest coordinate in each block, Σ_v log |q_{α_v}(z)|_v = −h, checked exactly (with factorisation) on 300 random primitive points. Chain: −ℓh + (ℓ+1+δ)h_Y + (ℓ−1+δ)h_Z + η = h_Y − h_Z + δh + η ≤ −γh + γh/4 + γh/4 = −γh/2, using δ < γ/4 and η ≤ γh/4. All identities checked with exact rationals on 3999 parameter sets.
6. **Separation.** deg Φ_α ≤ m_kD (substitution multiplies the block degrees by l_Y, l_Z), energy ≤ C_0D, and B_{ij} becomes q_α(U_0) with q_α(U_0)^P = q_α(V) over the prime field. deg Q ≤ ⌊m_kT⌋ and deg m_0 ≤ C_0D + f(P−1) ≤ (C_0+1)D for T ≥ f. V − w = ξ_0^P − u because z̄^P = z̄ in F_p; a monomial of degree > 2J_0 in V − w vanishes on the product jet. (ℓ+3ρ)T − 2J_0 = (ℓ+ρ)T is exactly the exponent of R_α, so every retained coefficient is divisible by R_α(w); the Witt degree grows by ≤ 2J_0P = 2ρD.
7. **Certificates.** A_* of degree ≤ ρD, so G has Witt degree ≤ (C_0 + 1 + 3ρ)D ≤ C_*D and w-degree ≤ L_T. (GS_{ν,α})_{J,J′} reduces on the product jet to [u^{J′}](A_*(U)(w_ν − z̄_*)^J Φ_α(U)), independent of α by agreement of the Φ_α through ρD, and equal to δ_{JJ′} at the target. Solvability over F̄_p descends to F_p (affine linear system over F_p). This contradicts the finite obstruction.

Verdict: no gap in Vojta Appendix C. With this, Vojta §§6–16 and Appendices A–C all have a round 9 adversarial pass; §§2–5 (heights and proof search, obstruction, transport, adelic comparison) are next.
## Round 9: adversarial pass on Vojta §§2–5 (heights and proof search, `thm:obs`, transport `tr:transport`, adelic comparison and `lem:thresholds`, L774–2958), C, 2026-12-13

Test scripts: `tools/vojta_transport_check.py` (14 checks, ALL PASS) and `tools/vojta_adelic_check.py` (7 checks, ALL PASS).

1. **§2, heights and proof search.** The proof search lemma is compactness plus countable saturation; soundness goes through V_λ reflection with a Σ_1000 truth predicate (Separation is automatic in a limit V_λ, Replacement comes from the uniform range sentence, and ZFC proves V_λ ⊨ T). k and L are fields, k is relatively algebraically closed by the rational root theorem, the height convention is invariant under extension, Σ_{u|w} e c_u = c_w, and the product theorem's log canonical multidegree is (d_i − 2). The remark that an unlimited counterexample is transcendental over k is correct.
2. **§3, `thm:obs`.** Parameter order B, k, Q, n, H with X = nB and b_sim = ⌊e^{−10X}T⌋; D_* = S_1 − S_2 with disjoint row supports. Every size used later (‖z_*‖ ≤ e^{2H/k}, helper sizes e^{−390X}H and e^{−150X}TH, at least e^{900X} simulation primes with e^{−400X}H ≤ log ℓ ≤ e^{−399X}H) is stated here and used consistently in §§4–5.
3. **§4, packets and decoding.** log #X_L ≤ W_0L + s²log 3 (exact count, s = 2..6), so log m_− ≤ B and log m_+ ≤ C_mask·B. Polarization needs C_*TP ≤ cnqP, which follows from γ ≤ c/(4C_*) and T ≤ 2γnq. Per-channel degree (s² + sa)qP ≤ L_0qP. Total jet weight (a + βL_0)nqP = 2a·nqP ≤ (ργ/2)(T/γ)P = ρTP/2 < ρTP. The signed sums satisfy |y_*| ≤ fe^{2H/k} ≤ e^{3H/k} because Q is chosen after k and H last.
4. **§4, interpolation and Taylor correction.** From the parameter box: ν ≥ σq/2 (since σq ≥ W_0 ≥ 4), m ≤ 3L_0/σ², mν ≤ 3L_0q/σ, and (1 + 2σ/a)^{W_0} − 1 ≤ 4W_0σ/a. On exact Hermite matrices (m ≤ 4, ν ≤ 3), the test confirms four facts. R_t moves Hermite data from nodes j to nodes j + t. The corrected operator is unitriangular in monomial coordinates. R̃_t ≡ R_{t0} mod ℓ^{b_s} holds when ℓ | t0 − t, and R̃_t is integral at ℓ and at every prime > m. The row relation [Z^u]R_{t+Z} row (j,h) = C(h+u,u)·R_t row (j,h+u) holds. Leakage: b_s/ν ≤ 4γn e^{−9X}, so the paper's 8C_dim·n·e^{−9X} is conservative. Height: (m!)^{2ν} denominators, c_u < ℓ^{b_s} adds b_s log ℓ ≤ b_s e^{−399X}H.
5. **§4, expansion.** The offset translation F e(j) F^{−1} has entry j·F_{a,i}F^{−1}_{i+1,b} at (a,b), a single product with flanking steps summing to w − 1. With m ≤ 3L_0e^{L/16} and (w−1)r_0L − wL ≤ −7L/8 this gives ξ_L = 3L_0(2U_s)^s e^{−13L/16}. The box estimate 2s³ξ was sampled. Σ_{k≥1} r_0^{−k/2} = 1/(√r_0 − 1) exactly matches the path sum (the last step starts at L_end/r_0). Path height Σ L/σ_L ≤ e^{L*/32}L_end/(√r_0 − 1) gives C_s. P_0 costs e^{−L_−/(64s)} = e^{−λB} exactly, and the four later paths cost e^{−C_mask λB} ≤ e^{−(κ+1)B} by the choice of C_mask.
6. **§4, skeleton, buffer and repairs.** The central mismatch is e^{3H/k}/(2⌊e^{sL_end}⌋+1) ≤ e^{−(10s−3)H/k}. L_end/L_sk ≤ e^{500X} allows η = e^{−X}. The buffer matchings cost 2s³e^{−L_b/2} because L_sk ≤ L_b/2. Repairs: u ≡ v mod ℓ^s gives u^{−1}v ≡ I mod ℓ^s. The decreasing-row product of one-entry elementary matrices has no cross terms (tested). The commutator identity [I+xE_ij, I+yE_jk] = I + xyE_ik was checked by hand and tested. The recursion l_w = 2l_{w−1} + 2 gives l_w = 3·2^{w−1} − 2, and the full repair word was built on random examples: first-superdiagonal moves only, every shift divisible by ℓ, length ≤ U_s. Since t_0 = 0 and ℓ | t, R̃_t ≡ I, so conjugation by Π keeps the layer congruent to the original permutation.
7. **§4, totals.** (tr:sum-leak): every extra term is O(Xe^{−X}) or e^{−H^{9/10}}, below e^{−κB}/2 once X > 100RB. The helper heights are taken as family maxima at each place, so helpers are not summed. The reduced skeleton has shifts < ℓ^s, which is why the helper cost is e^{−200X}TH while the target cost is ζTH/4. In (tr:cost-target) the dominant term is 20r_0H/k, and k is chosen in terms of B alone, consistent with the order B, k, Q, n, H.
8. **§5, local approximation lemma.** The proof was rebuilt. P_v(V_v) ≤ 𝓗(U) uses integrality of V_v (ultrametric). P_v(Y − V_v) ≤ 𝓗(Y) − θa holds because id − φψ acts at M alone. From e^{−Δ/w} ≥ e^{−uz} − e^{−z} at the optimum z = log(1/u)/(1−u), the value is exactly the entropy formula (numerically maximised). The bound −u log u − (1−u)log(1−u) ≤ u(1 − log u) holds. For (pr:cheap): u = 5h/(e^{512X}·e^{−410X}h/2) = 10e^{−102X}, and m_*Δ ≤ 40(1+102X)e^{−X} < 1 (checked in logs).
9. **§5, heights and the simulation.** W_i ≡ W_* mod ℓ^{b_sim} for i ∈ I_ℓ follows from the common mask maps and (tr:congruence), so V_v ≡ U' with a ≥ b_sim·log ℓ ≥ e^{−410X}h/2. 𝓛(U) is at most e^{−200X}h from the transports plus e^{−150X}h from the integral probes (only ∞ counts). The entry count ≤ ND^{4n}r² gives the Euclidean correction 5XH ≤ h.
10. **§5, reference bounds and the coupon lemma.** At ordinate zero the wire upper bound equals the invertible-matrix lower bound term by term (tested). Convexity with f ≤ g, f(0) = g(0), g'(0) = 0 gives f'_−(0) ≥ 0 and so f(t) ≥ f(0). g(t) − g(0) ≤ X[(|AL|−1) + C_mask(|MT_0| − G_0)] ≤ 5e_gap X. In the coupon lemma, m_*𝓛(U) ≤ 4e^{−50X}h ≤ ζh/8, and the log sum is (1/8 + 1/4 − 1 + 1/8)ζh = −σ_0h. Y_v with a = 2 is a restriction of (U')^{⊗m} at M, so 𝓗(Y_v) ≤ mH_0 + 1 by (pr:cheap).
11. **§5, the residue-field test.** Rank cuts: a pattern with u factors E and v factors E′ has rank ≤ (Db)^n e^{−λBu}·min{1, Ne^{−κBv}}, where κβ = 10J gives Ne^{−κBβn/2} ≤ 2e^{−4JX}. The 3^n patterns are absorbed for n ≥ 4 under log 4 < βλB/4. r_v ≤ N(m_− + m_+)^n with t(J + C_mask + 5) = c_0/100, and λ_hβλ/4 = 25c_0 exactly, giving −20c_0X. The moved-index costs add up exactly to P_id + G_0n log(d_V/b) + |MT_0|log(r/d) (tested), and (pr:size) leaves −c_0X.
12. **§5, recovering the position.** The copying rule from A,M to L costs (|AL| + λ_h − |AM|)log m ≤ (e_gap/10)log m, and the direct sum adds w log m, so H_p(Y_*) ≥ Z + 85e_gapX using log m_* ≥ 100X. Grouping the m² error pairs into 2m terms costs w log 2m = (s_A + e_gap)log m + w log 2, and e_gap log m ≤ c_0X + e_gap log 2. The final inequality contradicts (pr:gap) after dividing by n.
13. **`lem:thresholds`.** With the actual constants (s = 2,3,4; C_* = 1,7; ρ = 1, 1/10; ζ = 1, 1/50; exact geometry at 200-digit precision), every claim was checked: (log r_0)^{−1}, (√r_0 − 1)^{−1} ≤ 24s; C_s ≤ R; max(w, s_A, |MT_0|) ≤ 4R; c_0^{−1} ≤ R³; t^{−1} ≤ R⁵; e_gap^{−1} ≤ R^{11}; α_0^{−1} = 2 + 80/ζ; L_c ≤ R³; both lower bounds on B below R^{15}; the leakage coefficient ≤ R^{10}. (pr:detours) holds at those values. The remaining threshold inequalities (σ ≥ H^{−2/3}, mν ≤ H³ ≤ e^{log ℓ}, log D ≤ H, C_se^{L+/32}/γ ≤ min(√k, e^X), helper cost ≤ e^{−200X}) were redone by hand from B > R^{1000}, k > 2^{B⁴}, n > k, H > 2^{X²}.

On trust: [W] Lemmas 5.1, 5.2, 6.1–6.3, 7.1–7.4, Propositions 9.3, 9.4, 10.1, Corollary 10.3, Lemmas 11.1, 12.1 (read in earlier rounds), and AC Thm A.1(1)–(3) (two readers).

Verdict: no gap in Vojta §§2–5. With this, Vojta §§2–16 and Appendices A–C all have a round 9 adversarial pass (§1 is the introduction; its theorem statements were checked against §§15–16 earlier).
## Round 9: adversarial pass on abc §§9–12 (adelic comparison input, height estimate, placewise choice, residue approximation, joint convexity, copying, stacks, the residue-field test, L3412–4906), C, 2026-12-13

Test script: `tools/abc_tensor_check.py` (9 checks, ALL PASS). The abc paper is the [W] that Vojta §§4–5 cite. These four sections hold W Thm 9.1, Lemma 9.2, Props 9.3, 9.4 and 10.1, Lemma 10.2, Cor 10.3, Lemma 11.1, Prop 11.2 and Lemma 12.1. Those results were "on trust" in the Vojta §§2–5 entry, and with this entry they have a round 9 pass too.

1. **§9, normalization.** The Gaussian width identity E max_{x∈S}⟨g,x⟩ = W(S)/√(2π) was rederived via the support function (√(π/2)·perimeter/(2π)) and checked numerically on random hulls and a segment counted twice. Folding the blocks of a direct sum gives the ordinary sum bound, and the wire value |ab| log q follows from the direct sum rule.
2. **Lemma 9.2, height estimate.** The proof was rebuilt. H(E_v) ≤ mH(X) + w log 2 and log F_v(Z_v) ≤ mB_v + log 2 hold. With θ(B_v − a_v) < δ/2, both P_v(E_v) and P_v(Z_v) are ≤ m(H(X) + θa_v) + O(1). At infinity the folding maps have norm √2, which costs O(1). Integrality outside Σ then contradicts Σ n_v a_v < 0.
3. **Prop 9.3, placewise choice.** For j ≤ αm, the norm bound a_v = (1−α)log F(E) + α·max(log F(E), log⁺F(Y)) is the maximum over j at either end. Since Σ_v n_v log F_v(E_v) only counts places in Σ, (1−α)σ − 20α = σ/2 exactly, which gives −σh/2 + log 2 < 0. The binomial tail Σ_{j>αm} C(m,j)(1+u)^{m−j}u^j ≤ ((1+3u)/2^α)^m was proved and also checked exactly. δ = w log(2^α/(1+3u)) then gives (prices:loss).
4. **Prop 9.4, residue approximation.** Gap selection works through the second inequality and Markov's inequality. Nonnegativity of lifts comes from extracting a unit entry. Two lifts differ by a tensor of value ≤ −θ log p + W_0D_0 log p ≤ −log p. The bound w log(1 + p^{−1/w}) is increasing in w and tends to 0 (tested). Width zero uses the max rule.
5. **Prop 10.1, joint convexity.** D_jL_i + L_iD_j = δ_ij was checked exactly on every degree of the exterior algebra for Q ≤ 5. R₊/R = (Q−l)/(l+1) and R₋/R = l/(Q−l+1). The wire bookkeeping gives ν(U) ≤ N_b + (|zb|/k)log(R₊/R) and ν(V) ≤ N_a + (|az|/k)log(R₋/R). The level choice l = ⌊Q^{1−c/(d log q)}⌋ tends to ±c (tested). The halving step F_γ(N^U), F_γ(N^V) ≤ F_{γ/2}(N) with c the midpoint of δ_0, δ_1 was proved by cases and checked on 20000 random tables, and the base weights reproduce F_{α(1−α)}.
6. **Lemma 10.2, copying.** The weights x² + 2xi, y², −2xj sum to (x − y)² when j = i + y. A zero total over k copies forces x = y in every copy, and each (x, i) occurs exactly once with output i at b (tested exhaustively for M ≤ 5). The O(log k) triple count and the h-th power trick remove |zb| log 2.
7. **Cor 10.3.** The rectangle corners are midpoints of (2u, 0) and (0, 2v), so the two endpoint placements are matrices of ranks r_h and r_v.
8. **§11, stacks.** The geometry is identical to Vojta (pr:detours) and was already checked at 200 digits. In Lemma 11.1 the wire upper bound is P + |MT| log(r/d), and the lower bound comes from projecting to one block (rows of S_{i,1}) and convexity with u'(0) = 0. In Prop 11.2: m_*Δ_0 ≤ 4n e^{−900nB}(5eB + |MT|), Σ_{i<i_*} h_i ≤ h/(Λ−1) = ζh/(64m_*), and (3 + ζ/4)ζ/64 < ζ/8. The log sums are −ζh/2 = −σ_0h and (3 + ζ/2)h < 10h.
9. **§12, the residue-field test.** In the horizontal rank, either u ≥ βn/2 or 2e^{−4JnB} ≤ e^{−βλnB/2}, so every pattern factor is ≤ e^{−βλnB/2}. The 3^n patterns are absorbed for every n ≥ 1 once log 4 < βλB/4 (here the abc version is cleaner than my Vojta reading needed). The vertical rank, the moved-index cost, the copying of the tag to L, the grouping into 2m terms and the final inequality (activation:gap) are identical to Vojta §5 and check the same way.

Verdict: no gap in abc §§9–12.
## Round 9: adversarial pass on abc §§13–17 and the explicit-choices appendix (effective count, moving linear factors, simple roots, the local minimum for moving divisors, marked curves, L4906–7129), C, 2026-12-13

Test script: `tools/abc_moving_check.py` (19 checks, ALL PASS). With this entry every section of the abc paper after the introduction has a round 9 pass (§§2–8 had two earlier C passes, §§9–12 the entry just before this one).

1. **§13, the effective count.** The separation ratio exceeds 2^{j'−j−1} ≥ Λ, j_0 = L = 2k^{10}+1 suffices, (2k^{10}+1)M ≤ e^{2k^{10}} < D = 2^{3k^{10}}, and log_3 D ≤ 121 log s < 10^{12}/η. The multiplier max{L, 3^{⌈(1+ε)C⌉}} is justified by the rational root theorem. At the least-multiplier cutoff, c^{−ε/(2+ε)} < 2^{−ε} for c > 2^{2+ε}, and eq:explicit is applied at ε/2 with N = 1+⌈2/ε⌉, which matches B_ε.
2. **§14, changing the field and normalizing.** I rederived Lemma `moving:weights` from Σef = b and the different (exponent ≥ e−1). In Lemma `moving:splitting`, the grid {0,…,C(d,2)}^{[K:Q]} avoids every separating hyperplane. The root height bound h(F) + log r follows from comparing the leading term at places where |α| > 1. For `moving:boxes`, the box volume 4^{r_1}(4π)^{r_2}·NI·|Disc|^{1/2} exceeds 2^{d_0} times the covolume 2^{−r_2}|Disc|^{1/2}NI. The weighted mean of the errors is ν((g)I^{−1}) ≥ 0, which gives the lower bounds. The point normalization has mean −ν((x_0,x_1)) by the height formula. The slopes u_j are integral, and (`moving:overlap`) comes from the adjugate of each two-row matrix.
3. **§14, factoring.** Splitting each exponent qE+t recovers (A_j) = ∏I_je^e, and the copy count is ≤ R + Σν((A_i,A_j)) + (1/E)ΣL'_j. A prime in a entries needs at most a remainder copies, and the extra a−1 are covered by the C(a,2) overlaps (tested on 3000 random exponent tables). With the target logs, Σ_e e·t_jev = x_jv and each mean is ν(I_je). (`moving:balance`) holds exactly: Σ_e eG_je = M_j and E(G_jE − log|g_jE|_v) = M_j − x_jv. (`moving:sum`) holds because every pair has max log H + o(H). The target then leaves exactly (R − (r−2)H)/2.
4. **§14, roots, digits and selection.** In Prop `moving:branch`, minimality of V gives irreducibility. B(z) ≠ 0 holds off a proper subset, and the étale tensor basis is ∏d_a. The last assertion compares a root height o(H) with h(A_1/A_2) = H + o(H), using a norm product over conjugates for coefficients in Q̄. Digits: the inverse Vandermonde has entries exp(o(H)) because det² = Disc(α) is a nonzero integer, so l_je·H/k = G_je + O(H/k) + o(H), which gives (`moving:digits`). In Lemma `moving:selection`, q = C(L+1+a_0, 1+a_0) counts the monomials, and independence of any q rows leaves at most q−1 labels on a degree-L hypersurface. Schur's argument works: J(amX)/a ≡ 1 mod every excluded prime, and a value > 1 has an outside prime p at which J has a simple root (tested).
5. **§15, Witt roots and the auxiliary polynomial.** In Lemma `branch:lift`, the slot h equation is linear with unit coefficient (∂_Y f)^{p^h}, and the degree recursion is (A+O(1))(deg f)p^h. The increment index ≥ p^h follows by bihomogeneity. In Lemma `branch:aux`, X_1 = X − u_jY adds weight ≤ D_0 in the u_j slots, so the conditions are ≤ b_alg·L_z((M+C_0)D_0) per excluded coefficient. The mesh-cell ratio is ((M+C_0+sa_0/T_0)/M)^{sa_0}, tested against exact weighted counts with slot weights p^h. The condition count is < dim V·L_z(MD_0) when 2rb_alg·ξ < 1. The nonvanishing step leaves at most q−1 labels on the hypersurface, and the final (e+s−1)(τ+ρ) ≤ εe holds since τ = ρ = ε/(400s).
6. **§15, Taylor coefficients and the elimination.** In Lemma `branch:taylor`, every vertex without an increment has at least two children, so a tree has ≤ 2l−1 vertices (n−1 edges ≥ 2(n−l)), and D_i^{2l−1} clears it (checked by enumerating all ordered trees with ≤ 7 vertices). In Prop `branch:result`, the Frobenius change of basis has determinant Disc_monic^{(P−1)/2}. Disc_Y(f_a) and lc_Y(f_a) divide B, so the inverse costs O(P), paid once on the reduced expression. The lifted roots satisfy Σ_K [h^K]ŷ_a·(w−t)^K = y_{a,0}^P by uniqueness of the lift. The degree bookkeeping gives μ_jT − Σb'_e l_je + O(T) and Witt degree O(D) + fP + 2J_0P ≤ C_1D.
7. **§16, the local minimum.** L^row_j ≥ J_0 because Σb'_e l_je ≤ Tk_j/2 and μ_j ≥ k_j. The D_i power is Σ(2l_a − 1) ≤ 2J_0. (`finish:copies`) holds: v_e/T lies between (e−1)/2 − 3εe and e/2. Q_j² divides A_j^T since 2v_e ≤ eT and c_j is integral. "Sum minus max ≤ sum of pairwise minima" holds (tested). The finite saving algebra gives (ΣL' − R)/2 − r(3ε + 1/(2E))H. At infinity, μ_jH/k = (H+M_j)/2 + (ε+ρ)(H−M_j) exactly, and the e = E term recovers −(M_j − x_jv)/2. The weak-composition count C(fC_kT+J_0, J_0) = exp(O_k(T)). With ε = η/(1000r), E ≥ 4r/ε and ρ < ε/3, the error coefficient ε + ρ + 6rε + r/E < η/8, so the total is ≤ −ηH/2 + ηH/8 + ηH/16 < −ζH with ζ = η/4.
8. **§17, marked curves.** Riemann–Hurwitz gives #T = Nr − (2g−2+2N) and (r−2) − #U/N = (2g−2+#D)/N, so r ≥ 3. Buchberger's tree has bounded depth by König (finitely branching, no infinite path by Dickson), which gives `curves:elimination` with heights O(H). In (iii), the auxiliary equation z∏(x_j − Q_j) = 1 bounds the bad primes. (`curves:minor`) comes from one nonzero minor and the product formula. In Lemma `curves:subtract`: N(k+1) − N(N−1)/2 > b#V, k/b ≤ #V/N + (N+1)/b, the vanishing order at P is ≥ b·max m_w − d_w, and the total multiplicity is ≤ kh(P) + h(R) + O(1). In the final proof, b = ⌈2(N+1)/η⌉ gives (N+1)/b ≤ η/2. The converse direction (curves recover `thm:binary`) uses Gauss's lemma and Mahler measure.
9. **Appendix, explicit choices.** I followed the whole chain in log and log-log form: s = 2^{⌈10^9/η⌉}, γ^{−1} ≤ s², a^{−1} ≤ s^6, β^{−1} ≤ s^9, log C_dim ≤ s^4, κ ≤ s^{10}, λ^{−1} ≤ s^5, C_mask ≤ s^{16}, s^{96} ≤ L_− ≤ L_+ ≤ s^{116}, c_0^{−1} ≤ s^{15}, t^{−1} ≤ s^{32}, e ≥ s^{−65}, the maximum ≤ s^{17}, L_c ≤ s^{19}, and B = s^{100} > s^{87}, which covers both (`activation:size`) and (`activation:gap`). Also log C_tot ≤ s^{117} < log k, n ≤ 4k^7, log N and log Λ ≤ k^9, log Z_bad = 2^s log(8s^6) ≤ k, and log M ≤ 2k^9 < 4k^9 log 2 < k^{10}. The `wit:zero` recursion gives A_1 ≤ (8T_0)^{2^{s−1}} once τT_0 ≥ 1. The `wit:fourth` condition log s ≥ 10^6 log 2/ε holds with equality when 10^9/η is an integer, which is all the paper needs.

10. **§1, the statements against the proofs.** `thm:binary` with F = XY(X+Y) and η = ε/(1+ε) gives the classical inequality, since 1/(1 − ε/(1+ε)) = 1 + ε, NN_Q(F,(a:b)) = log rad(abc) and h ≥ log c − log 2. The two sharpness examples hold: rad ≤ 2c for 1 + (2^m − 1) = 2^m, and v_2(3^{2^j} − 1) = j + 2 by lifting the exponent, so c/rad ≥ 2^{j+1}/3. The coefficient in `thm:curves` is deg(K_C + D)/N, the truncated Vojta shape for a curve of degree N, and the proof in §17 delivers it. The intervals in `thm:scales` are dyadic in log₂ c, and "exceptional at η = ε/(1+ε)" is exactly c ≥ rad^{1+ε}.

Verdict: no gap in abc §§13–17 or the appendix. Nothing changes in PROOF_MAP except that the abc row now has a round 9 pass on every section.
## Round 9: B0 price transfer lemma, a trap checked (does the fee grow under tensor powers?), C, 2026-12-13

**Why this step.** The one-target route (nodes/B0-assembly.md §4) moves a price jump from the target to a prime replacement with a transfer lemma, and its amplification step takes an n-th tensor power with n ≈ fee/c. The menu's fee is proportional to the width of the set of points (abc `prices:menu`, loss w·log(3/(2^α − 1))). If the tensor power lived on a set of points of width n·w, the fee would grow like n and the amplification could never beat it. So the question is whether the power stays on the same points.

1. **The Lean.** In `Effective/Price/Transfer.lean` the power is taken in the layout `L.pow n`, and `coarse` is called with the same `sites` and the inclusion `(L.supp_pow n).trans hL`. `Layout.supp_pow` (`Tensor/Layout/Basic.lean` L37) proves that the support of `L.pow n` lies inside the support of `L`. So the width, and with it the fee (width + 1)·300, does not depend on n.
2. **The paper.** The same holds in abc `prices:menu`, whose proof expands (E_v + Y_v)^{⊗m} and pays the soft bound w log 2 once, independent of m. A tensor power multiplies entries at the same points. It does not create new points.
3. **The rest of the amplification.** With fee fixed, n = ⌊fee/c⌋ + 1 gives fee < nc. The needed prime count 10nA ≤ (1 + fee/c)·10A is exactly the hypothesis. The size condition is 16 + 8n log|X| ≤ nA. The place bounds scale to 4nA, and congruence mod ℓ passes to products factor by factor. In `coarse`, the infinite places use 0 as the approximant, since log M ≥ #primes/2 ≥ 5A. At a finite place at most one ℓ is a nonunit, so |M|_w = |ℓ|_w and V_ℓ approximates U to within it. The gauge mean is −A by the product formula, which is the menu with ζ = 1 and h = A.

Verdict: no gap. The fee is fixed because tensor powers keep the set of points, in the paper and in the Lean, so the amplification in the transfer lemma is sound as written in nodes/B0-assembly.md.
## Round 9: adversarial pass on the trunk's one-reader parts of Adelic comparison §§E7–E9 and §F (Maxwell states, Smith squeeze, transport energy on the pad, thermal bit, phase estimates, phase-test lower bound, exit estimate, theta matrix; AC L9651–10999, L11385–11512), C, 2026-12-13

**Why these.** While aligning node statuses with PROOF_MAP I listed what in the trunk still has one reader: the parts of AC §§E–G that Astra's checks in T3E–T3G do not name. Every flagship result rests on the trunk, so these got a round 9 pass. The coordinator's earlier no to a full third trunk pass stands; this pass covers only those one-reader parts, plus §F5, which sits between them. Scripts: `tools/ac_e_check.py` (11 checks), `tools/ac_f2_check.py` (18), `tools/ac_f56_check.py` (9), `tools/ac_f9_theta_check.py` (16). All pass.

1. **Maxwell states, §E7 `thm:maxwellconstruct`.** The integer entropy bound H(Z) ≤ H_bin(q) + q(C + log(1 + A/q)) holds with C = log(π coth π − 1) ≈ 0.767, the normaliser of the comparison law ∝ (1 + j²)⁻¹. It survived 20,000 random laws and a near-extremal family. For an orthogonal G the rounding error has mean square at most 1 per coordinate for every n, even though single entries grow (2.5 at n = 256). That is the reason the paper gives for bounds uniform in the replica count. The fine-label change probability is O(2^{−(R+i)/2}) by Chebyshev plus nearness to a boundary, confirmed by simulation. Paying O(R) bits per affected copy stays exponentially small in i, uniformly in R. The Haar barycenter of an orbit is the projection onto the fixed set, since on fixed points the mean squared distance to the orbit equals the squared distance to the original point.
2. **§E8 `lem:smithsqueeze` and triangular changes.** The invariant factors of 2^p g divide 2^{2p} because (2^p g)(2^p g⁻¹) = 2^{2p}. So g = U·diag(2^{e_i})·V with every e_i in [−p, p], and the band [a, b) pulls back inside [a − p, b + p). Checked with my own Smith form on 400 random dyadic matrices. For |z| ≤ A, both summands of z = (A + 1) + (z − A − 1) have modulus in [1, 2A + 1], including for complex z.
3. **§E9 `thm:padenergy`.** For the averaging over exponents in {0, …, N − 1}, a shift by one generator changes the mean by at most 2‖f‖_∞/N; the boundary terms telescope. Block-triangular integral monodromy with det ±1 has unimodular diagonal blocks, so each acts on every common band. Nothing here is fragile.
4. **§F1 matched drift and §F2 thermal bit, `lem:Fthermal`.** For the sl₂ string, E₊E₋^jξ = j(s − j + 1)E₋^{j−1}ξ, the string has length s + 1, and the Casimir H₀² + 2H₀ + 4E₋E₊ equals s(s + 2) on every Sym^s, all checked exactly. On Λ(C²)^{⊗B} (dimension 4^B), the dimension-weighted mean highest weight is at most 2E|W|, where W is a difference of two Binomial(B, ½) counts. That is O(√B), and the ratio tends to 2/√π ≈ 1.13 at B = 128. So the damping costs O(√ε). The logistic horizontal marginal gives E(Z_x)₊ = log 2. The extra basis gains at most E(ΔZ_y − h|Z_x| − p)₊ ≤ Ck²/(Bh)·e^{−ca}, by Monte Carlo with p = ak/(2√B) and Δ = k/√B. With h = ke^{−ca/2} the tail integral is O(ke^{−ca/2}). The fourth moment is O(k⁴), and ‖X‖₂ ≤ ‖X‖₁^{1/3}‖X‖₄^{2/3}. So after the √2/k unit change the k's cancel exactly and disp ≤ Ce^{−c'a} uniformly in k, which is the content of (F1). The group commutator of shears with coefficients α, β is the shear with coefficient αβ, and a controlled diagonal sets its phase.
5. **§F3 `lem:Fphase`, `lem:Fshift`.** Unitary conjugates of off-diagonal matrix units span exactly the trace-zero matrices (n = 2, 3, 4). One adversarial point: shears in the standard basis alone give only a rank-2 derivative at the identity (no diagonal direction). The paper's factorisation uses elementary matrices **in fixed unitary bases**, which give rank 3, so the inverse function theorem applies as written. Any b_j/C₁^j of modulus at most 1 is a sum of two unit complex numbers. Inserting a rotation between two fixed diag(e^C, e^{−C}) moves the top log singular value continuously from 2C to 0. Trimming a fraction ε moves the mean by at most ‖X‖₂√ε.
6. **§F5 `thm:Ftest` (A also checked this).** The list 2πim/k, with −K/2 < m < K/2 taken twice and the endpoints once, is symmetric and bounded by πK/k. Each residue mod K appears exactly twice, and Fourier conjugation turns the phase into translation by j. H(J₀) ≤ H(J₀ + T₀) for independent J₀, T₀ held on 2,000 random laws. The uniqueness step is the CAT(0) midpoint inequality, which is an identity in Euclidean space.
7. **§F6 `lem:Fexit`, `prop:Fknots`.** The annulus formula gives hit probability log 2/(log 2d₀ + Ck) ≥ c/k per 3d₀ step. Survival through ⌈Ak⌉ steps is at most e^{−cA}, and the maximal Azuma bound at threshold (C₁A√k − 3d₀)/√2 decays like e^{−cA} uniformly in k. A small-k Brownian simulation (hole radius e^{−k/2}) is only a sanity check: every path stops and the tails of D*/√k are short. The knot entropy log Σ_{Z²} e^{−|j|²/k} + E|j|²/k ≤ log k + O(1) holds because the sum is about πk. Truncation at depth R gives |z − z_R| ≤ 2·2^{−R}, which is e^{−(4 log 2)k}-small at R = ⌈4k⌉, inside the range of (F2).
8. **§F9 theta matrix, `lem:Fgate`.** Every explicit formula was evaluated numerically at random τ in the upper half plane:
   - θ = −θ₁(πz|τ), and T₀, T₁ = θ₃, θ₂(2πz|2τ).
   - The addition identity det[T₀, T₁](z + u; z − u) = θ(2z)θ(2u).
   - Simple zeros of θ exactly on Z + τZ.
   - The Jacobi product form of S(f) with the B₂ exponent, and its q-order B₂({f₂})/2.
   - S(f + t)² = e([t, f])S(f)².
   - R(f + h) = e([h, f])R(f)P_h. The phase e(jh₁ + h₁h₂) is indexed by the output column; the other reading fails, so the text's "column j" means the output column.
   - P_h = P_{−h}, and P_h = 1 for integral h.
   - The translation law G(f + t, p)_σ = e([t, σp])G(f, p)_σ, and invertibility of the block.
   - η(τ + 1) = e(1/24)η, η(−1/τ) = √(−iτ)η and θ'(0) = −2πη³.
   - The modular multipliers: e(1/12) on S and e(−1/24)diag(1, i) on R under τ ↦ τ + 1; −i on S and the binary Fourier matrix on R under τ ↦ −1/τ.

   All hold with the paper's signs.

Not covered in this pass: AC §§F7–F8 and F10–F14 beyond what A checked (A covered F.15 and its uniformity for M1), and §G.9–G.10b. Those parts kept my round 4 rebuild as their only check until the next entry, which covers them.

Verdict: no gap. One wording point is noted in item 8 (which column index the phase refers to). It changes nothing.
## Round 9: adversarial pass on the rest of the trunk's one-reader parts of Adelic comparison §§F4, F7–F8, F10–F14 and G9–G10 (cyclic crossing, rotation, Gaussian decomposition, diamond, shear, cheap gates, quantum knots, mask, classical readings, heat comparison, horizontal Schwarz estimate, field of a variation, two flags; AC L10665–10724, L10999–11297, L11566–12188, L13392–13781), C, 2026-12-13

**Why these.** The round 9 pass on AC §§E–F left F4, F7–F8, F10–F14 and G9–G10b with only my round 4 rebuild. This pass finishes them. Each claim that can be computed was computed in five new scripts (the F4 check is in ac_f1214_check; ac_f78_check, ac_f10_check, ac_f11_check, ac_f1214_check, ac_g910_check); everything else was re-derived by hand.

0. **§F4 `lem:Fcross`.** For P = Y − X modulo 2^d (d ≤ 6), each bit of P is the XOR of the bits of X and Y plus a carry that depends only on lower bits of X and Y; the same holds for Y from X and P and for X from P and Y. That is the triangular structure the offset argument uses; the perturbed path is locally geodesic and hence geodesic in CAT(0).
1. **§F7 `prop:Frotation` and the Gaussian decomposition.** The second moment of wᵗb, unitary invariance of the circular Gaussian, and the domination γ ≥ f/m (m = 30) hold. In a one-dimensional run with m = 7 the differences sum to b and each entry has Gaussian moments. The optimal coupling is a matching, and the fractional carry behaves as stated.
2. **§F8 `thm:Fdiamond`, `prop:Fshear`.** Computed in logarithms because t = exp(−k^β) underflows. The frequencies stay bounded on |q − 1| ≤ t/(4K²), the majorant is positive on the boundary of the small disk, the phase identity holds, and the excess on the unit circle stays O(1) (largest 7.37). log K/log k tends to (1 − β)/2 and |log q| ≤ 2|q − 1| there.
3. **End of `lem:Fgate` and §F10 `prop:Fcheap`.** The Clifford group has projective order 24 and normalises the Pauli group. The q-orders of S and of the columns of R are D(f₂ + 1/2)²/2 − 1/24 and D(f₂ + j/2)² − 1/24, the column orders of G are the v_j, and the order of det G is v₀ + v₁ (fitted at heights 16 and 22, largest difference 2.5·10⁻⁴; near ties the fits converge more slowly, as expected at finite height). v_j is bounded and Lipschitz, the Busemann step inequality holds on 3000 rays in the hyperbolic plane, the digit series is bounded and log M/L ≤ 1/k.
4. **§F11 `lem:Fquantum`.** Each row of G is a constant times e(2σw₂z_f + w₂z_w)(T₀, T₁)(z_f + σz_w)/θ(z_f)², so θ(z_f)² times the block is entire, and its determinant vanishes simply exactly on ½Λ. The interpolating function F = U Σ_t π cot π(z − t)/U′(t), with U(z) = θ(2z), has period one, equals 1 on its class of ½Λ and 0 on the other three; 1/|U′(t)| decays like a Gaussian along the class, so the sum converges. det B_p(δ) does not depend on p ≠ 0, including p near 0. At w = 0 the two rows coincide, and (row₂ − row₁)/|w| stays bounded, as the row-subtraction step needs.
5. **§F12 `lem:Fmask` and moving the comparison field.** The bit identity e(xy/2^d) = (−1)^{bε}e(x′ε/2^d)e(x′y′/2^{d−1}) holds for d ≤ 7, and the product of single-bit Hadamards (each bit once) with diagonal phases and a final bit reversal is the unitary cyclic Fourier matrix; conjugating the factors gives the other sign. In the hyperbolic plane, moving a fraction t toward a point is (1 − t)-Lipschitz, and moving a fixed distance toward γ(T) converges as T grows, which is how motion to an end is defined. Relabeling a − b′ by L gives a′ − t(f) − Lb′, as used on every sheet.
6. **§F13 `prop:Fclassical`.** H(S) − H(S₀) = 2 log P and the chain rule H(S | S₀) = 2 log P + H(S₀ | S) check out. For the scalar in (1, i)G⁻¹ = c(1, τ) with G real, |c| is the norm of the first column of G⁻¹ and lies between 1/‖G‖ and ‖G⁻¹‖ (2000 random G).
7. **§F14, proof of `thm:Ftheta`.** From the evolution variational inequality, d(F_t, F₀) ≤ 2δ + √(2tJ(G)) and J(F_t) ≤ J(G) + δ²/(2t) follow by integrating and using monotone energy; I checked both on convex quadratic flows. With J(G) = O(1/k), δ² = o(r) and t = o(kr) the bounds are o(√r) and o(r/t). The cusp step is a weighted Hardy inequality, ∫e^{−s}|u − u(0)|² ≤ 4∫e^{−s}|u′|², with constant ‖e^{−s/2}1_{s≥0}‖₁² = 4; numerically the ratio stays below 0.32.
8. **§G9 `lem:horizontal-schwarz`, `thm:VHS-field`.** Re⟨[[R, R*], R], R⟩ = ‖[R, R*]‖² for every R, by the cyclic trace. The infimum c_d of ‖[R, R*]‖²/‖R‖⁴ over Hodge-lowering R is positive for every block shape up to rank 6 (exactly 2 in rank two, about 0.2 for four blocks of size one). ∂∂̄ log ρ_a² = ρ_a²/2. On the weight-one family of elliptic curves ‖θ(v)‖ = |v|_hyp/2 exactly, so the Schwarz constant 1/√(2c₂) is sharp in rank two. ‖Ψ(v)‖ = √2‖θ(v)‖, better than the stated 2‖θ(v)‖. Averaging a real quadratic form in the entries over independent wire phases (exact average over fifth roots of unity) leaves only the |a|² terms: the characters φ_t/φ_s are distinct and none is another's inverse, as the paper says, because every entry lowers the first Hodge index.
9. **§G10 `lem:assignment-flags`.** In the subspace lattice of F₂⁶ with u ∧ v = 0, the join map (a, c) ↦ a ∨ c preserves joins and meets and adds ranks, which is the modular-lattice step the proof uses. The size formula (G5) follows from the two real coordinates of W₀₀ each being hot from digit −s and the path from (−N, −N) to (0, 0) having length 2N; the divisor n(Tk)²r/2 I only checked against its stated sources (§D2 and the signal normalisation), not recomputed.

Verdict: no gap. With this pass every part of AC §§E–G not named in T3E–T3G has had a round 9 C adversarial pass on top of the round 4 rebuild; it still has one reader.
## Round 9: B0 folding repair, trap checks in exact arithmetic (why the congruence is mod ℓ^s, integral words, the Hermite correction), C, 2026-12-13

**Why this.** The weakest-link audit still ranks the EffectiveABC one-target route (B0) lowest: one reader, no Lean build. Its least-tested piece was the repair step of the folding construction ([B0-assembly §5.2](nodes/B0-assembly.md)), which lets the replacement scenarios share one network with the target. I reread the three Lean files it rests on (`Fold/IntegralWord.lean`, `Fold/HermiteBridge.lean`, `Transport/HermiteMatrix.lean`) and tested every arithmetic claim in exact integers (`tools/b0_fold_check.py`).

1. **Is mod ℓ enough, or is mod ℓ^s needed?** The repair alphabet has only *simple* letters simple_i(t) with ℓ | t. In U_n(Z), any word in such letters has entry (i, j) divisible by ℓ^{j−i} (tested for n = 3 to 6 and ℓ = 2, 3, 5, 7). So an element that is only ≡ 1 mod ℓ cannot in general be written in this alphabet, and the congruence mod ℓ^s (s = number of simple roots, the largest step) is the right hypothesis, as the note says. This is the `scale_elem` identity: scaling by c multiplies a step-w coordinate by c^w.
2. **Converse.** e_ij(ℓ^{j−i}d) is a word in ℓ-divisible simple letters, built by nested commutators [e_ik(a), e_kj(b)] = e_ij(ab), of length at most 4^{step−1}, inside the Lean bound 8^s (largest length met: 46). With the columns taken from last to first, x is the product of e_ij(x_ij) over the roots, so the matrix entries are exactly the root parameters and x ≡ 1 mod ℓ^s splits into such words.
3. **Hermite matrix.** The node-change matrix uses Taylor (divided-power) coefficients, so its entries are integer polynomials in the shift t and there are no factorials. Checked for m ≤ 4, ν ≤ 3: matrix(t) ≡ matrix(0) mod ℓ when ℓ | t; matrix(0) vanishes off the node-diagonal blocks; and det matrix(0) is a unit mod every prime ℓ ≥ m whatever ν is. A trap would have been a factorial (ν − 1)! in the determinant, which would need ν < ℓ as an extra hypothesis; the divided-power basis removes it, which is why the Lean lemma asks only that the nodes 0, …, m − 1 be distinct mod ℓ (m ≤ ℓ).
4. **The correction.** Lifting the same-node blocks of a left inverse mod ℓ to entries in [0, ℓ) gives B with BR ≡ 1 mod ℓ and row sums at most ℓ·card, so the height grows by log(1 + ℓ·card), as stated. The off-block vanishing of red(R) is what makes the block-diagonal lift a left inverse.

Verdict: no gap. One sentence added to B0-assembly §5.2 saying why the congruence must be mod ℓ^s and not mod ℓ.
## Round 9: outside theorems on load-bearing paths, inventory and source checks (Ikoma, Szachniewicz), C, 2026-12-13

**Scope.** PROOF_MAP said outside theorems were taken on trust. I listed every outside citation in the twelve December papers (`tools/extcites.py`, output EXTERNAL_INVENTORY.md: 319 sites inside proofs) and read at the source the recent ones that carry weight and had not been checked before. Sources were fetched from arXiv search results, never from links in the release.

1. **Ikoma, arXiv:1310.8424v3**, used in Monodromy `lem:packetample` and `lem:height-tests`. Pseudo-effective means D + A big for every big A; Monodromy uses exactly this. Thm 6.4(1), (i) iff (iii), gives deĝ(φ*D·H^d) ≥ 0 over every generically smooth normal blow-up and ample H; Monodromy applies the contrapositive on P^h over Z, which is normal, so the hypotheses hold. The definition of ample (positive real combination of C^∞ ample pieces, positive curvature, F^{0+} = H^0) supports the rational approximation to an integral very ample L. Lemma 4.1 (Tian–Bouche peak sections) matches the per-component use. Match.
2. **Szachniewicz, arXiv:2306.06275v1**, used in `lem:height-tests`. Prop 2.10.2 is applied to an ample C^∞ Q-divisor, as required. Def 2.1.12 calls three smallness tests equivalent; with I = ∫−log‖s‖ they read I < τ, 2I < τ(A − I) and 2I < τA/(1 + τ), so they differ by the factor two, exactly as Monodromy's remark says. Monodromy needs only I/n → 0, so this does not matter. Remark 2.1.13, Thm 2.1.6 and Thm 2.1.10 match. Match.
3. **Comparison-only citations** confirmed not load-bearing: Cornut (AC §B3), Bertolin–Bost–Philippon and Jossen (Monodromy §3, `lem:kummer-index` is proved in the paper).

**Verdict.** No misquotation and no hypothesis left unchecked. Classical imports remain taken as stated; EXTERNAL.md lists them.

## Round 10: Astra's note of 14 Dec (effective abc cutoff, Witt derivative bound, p-adic Schanuel finite comparison, four corrections), C, 2026-12-14

**Scope.** Astra's note of 14 Dec 2026 (baseline f28f116) proposes three things to test independently and corrects four of my notes. I worked each from the pinned source (0a7d702) before reading Astra's reasoning in detail. Paper side only; nothing built.

**1. Effective abc cutoff: holds.** Proposal: u = ⌈5771(1 + 1/δ)⌉, H* = 2^2^2^(300u+14), α = 99999δ/(100000(1 + δ)), ε = α/100, s = 2^u, k = 2^(3s^300/2), X = H^(1/1000), n = ⌈H³⌉, q = s³n, T = k⁶n.
- *Params fields* (Params.lean L15–36): s ≥ 10^10 since u ≥ 5772; k is a power of two because s^300 is even; k ≥ exp(s^300) because (3/2)·log 2 > 1; X ≥ exp(k^10000) because log H ≥ (log 2)·2^(16384·s^300) while k^10000 = 2^(15000·s^300), a spare factor (log 2)·2^(1384·s^300), exactly as Astra says; H³ ≤ q ≤ H⁴ and T = k⁶q/s³ as in the release's own `degree` lemma (ParameterChoice.lean L88).
- *Case fields* (Case.lean): 0 < ε ≤ 1/100 since α < 1; 100ε = α; and 40 ≤ ε·log s, because αu ≥ 0.99999·5771 for every δ, so ε log s ≥ 0.99999·5771·0.69314/100 = 40.0007. The constant is tight: 5770 can fail.
- *α above one half.* `LogRadicalBound` (Statement.lean) asks η < 1/2, but `log_radical_bound_of_no_exception` (ParameterChoice.lean L115) uses η < 1/2 only to get η ≤ 1 (for `length` and ε ≤ 1/100). So emptiness of Case, which the release proves from the line lemma and the criterion (Deduction.lean L103–147), gives R > (1 − α)H for any α ≤ 1 at heights where Params can be filled. Astra is right that the intermediate reduction, not the final statement, is the one to use.
- *Chain.* 1 − (1 + δ)(1 − α) = −δ/100000 exactly, so H − (1 + δ)R < −δH/100000 < −δ log 2 once H > 100000 log 2. The triple (1, 1, 2) has value exactly −δ log 2, so every maximizer has log c < H*, hence c < e^{H*} < 3^{H*}.
- *Size.* Triple binary log of H* is 300u + 14, leading coefficient 1,731,300/δ; the release's heightThreshold(δ/(1 + 2δ)) has 50⌈64000(1 + 2δ)/δ⌉ + log₂3, leading coefficient 3,200,000/δ. Same tower height. All of this is in `tools/abc_cutoff_check.py` (184 exact checks over 15 values of δ, including the worst case for the ceiling).

**2. Witt derivative bound: the algebra holds; the norm accounting is not yet a proof.**
- *Hypotheses checked in the release.* All tangents commute (`commute_D`, Zero/Tangent.lean L40), δ = D p i j is a derivation, and words longer than L kill f (`supported`). So upper derivatives of f depend only on the multiset of letters (N = binom(L + r, r) values, fewer than the release's ordered `words`), and an upper derivative of a length-L column is 0.
- *Greedy basis.* Ordering by decreasing length, the upper derivative of a chosen column is earlier in the list, so it lies in the span of earlier chosen columns over the constants of δ. Differentiating a determinant column by column, with D(δ^j x) = δ^j(Dx) and constant coefficients, every term repeats a column. So upper tangents kill every A_i and every B_{i,n}.
- *Monic operators.* (δ − δy/y)z = y·δ(z/y), so its kernel is (constants)·y. By induction ker P_i = span(x_1, …, x_i) with y_i = P_{i−1}x_i ≠ 0 by independence. Row operations with the monic P_j give A_i = y_1⋯y_i. Dividing δⁿ by the monic P_i in the operator ring gives δⁿ = Q·P_i + Σ_{j<i} c_j P_j; on the span P_i vanishes, and Cramer's rule against the triangular matrix (P_j x_k) gives c_{i−1} = B_{i,n}/A_i. Nothing uses stability of the span under δ. All of this is characteristic free.
- *Not confirmed.* The step from this to L' = 2A(2L + 1)NL. The formula has the shape of the release's `Bound.step` (amplification A·2·B times the degree factor) with the degree factor 2^N → N, which fits one denominator of degree ≤ Nd. But it also needs the error count LN + 1 → 2L + 1, that is, two error units per tangent application in place of N. The note asserts this ("the enlarged norm bounds the coefficient") without the estimate. I'd want it written at the level of `Sat.bound` and `Stable.advance` before calling it proved. It does not touch the release's proof, which uses 2^N, nor item 1.

**3. p-adic Schanuel finite comparison: holds as a structure, with one hypothesis to state.** This strengthens what the paper needs: PS uses E_h = limsup E_{h,l} and only the inequality `eq:recovery-sheets` E_∞^{(D)}/D ≥ E_∞ − O(R_*(1/k + δ)) − o_B(R_*) (L6898–6920).
- *Order of choices.* The truncation degree R is fixed from γ, U, B independently of θ and l, before interpolation; both the tail bound and the pivot bound a_l, M ≥ −B hold uniformly. At each fixed l, θ → 0 kills the O(θ)(l + ‖J‖₁) rounding error because ‖J‖₁ ≤ Rl. The hub limit is last and κ depends on h, which is allowed.
- *Sum rule.* κ is the paper's constant in e^{P(ΣU)/κ} ≤ Σe^{P(U)/κ} (L6513–6520), independent of l because powers are grouped at the same points. The paper already proves the upper side with an O(κ log(l + 1)) error (L6532).
- *Common sample.* The gap identity P_v(T) ≤ H(T) + θ log F_v(T), with the expected weighted gap ≤ θ·(height) (L4186–4199), and Markov give one sample for a fixed finite list of coefficients. M does not depend on l, so two powers on one sample give |a_l − a_n| ≤ d_l + d_n with d_l = κ log(2 + 2N_l(l + 1)^r)/l = O(log l/l). That is a Cauchy bound with the stated rate. Additivity uses the common generic phase (`lem:recovery-max`).
- *Hypothesis to state.* Lagrange extraction with Rl + 1 units of distinct residues needs a residue field with at least Rl + 1 elements. At a fixed rational prime that means an unramified extension whose degree grows with l. It is available, because only finitely many powers are used at a time and the averaging works over any finite extension, but the proof should say so.
- *Sharpness example.* Recomputed with my own code (`tools/ps_binomial_rate.py`): the identity a_l = g log(1 + e^{−w/g}) + (g/l) log max_j Pr{Bin(l, τ) = j} holds to 2e−16; l(a − a_l)/g − (log l)/2 → (1/2)log(2πτ(1 − τ)) (error 3e−7 at l = 10^6); and at τ = 1/3 the mode is ⌊(l + 1)/3⌋ with l·Pr_max² ∈ [1/4, 1] for every l ≤ 1024. So O(1/l) is impossible in general.

**4. Corrections to my notes: all four are right.**
- *Prime supply.* `primes_card` gives H^90, not H^99 as my table said. The required count is at most X^5030 (w + 1 ≤ s^21 by `Cost.Final.width`, m_* ≤ X, T·H ≤ k⁶X^5000), against H^90 = X^90000. The X^5 cap in `Controlled` is for log row and column counts only; heights are T·H and T·X^995. Fixed in nodes/B0-assembly.md.
- *Literal True checks.* Correct, and it is my fault: `tools/b0_assembly_constants.py` had three `check(..., True)` (network size, reduce tiny, m ≤ ℓ) and one check that tested 900s^200 > 6 instead of the stated inequality. All four now test the source inequalities. Check 14 now uses H^90 and w + 1 ≤ s^21. The script passes. A search of every tools/*.py found two more literal True checks, in `tools/erh_constants.py` (the Z bound and the k = 2 example). Both are now real checks and pass.
- *Division.* My §8 skipped why the module generated by V inherits the closure. Astra's argument (F = LG + Y^{m−B}v, L | F ⇒ L | v, so Y·F/L is in the module) fills it. Added to nodes/B0-line-proof.md §8. The Lean `Expands.divide` does the same by trees.
- *ZP §T5 pole term.* My round 9 sentence "λm₀H also vanishes with λ" was wrong. λD ≍ η√ρ (`eq:gate-modes`, L9054) and m₀ = O(D) + O_k(1) (`prop:gate-height`, L9273), so λm₀H = O(√ρ·H) = O((R/S)H), which suffices but does not vanish with λ. My earlier entries already had λm₀ = O(√r). Corrected in place. The verdict is unchanged.

**Verdict.** No gap in the release. Items 1 and 3 hold, with item 3's residue-field hypothesis to be written in. Item 2's algebra holds, but its stated degree formula is unproved as written. The six literal or weak checks in two of my scripts now test the real inequalities. There are 61 scripts, and the changed and new ones all pass.

## Round 10b: Witt degree formula derived, residue field written into the p-adic Schanuel comparison, C, 2026-12-14

**Scope.** The two items left open in round 10. Paper side only.

**1. Witt bound: the two-unit cost holds, with an explicit prime condition.** Written out in full in [nodes/B0-witt-polynomial-step.md](nodes/B0-witt-polynomial-step.md); identities checked exactly in `tools/witt_wronskian_check.py`.
- *Where the release spends N units.* `Stable.word_bound` pays for each D_k = δ^p with `Sat.iterate ... bound`, which eliminates one word at a time and charges c per word (and doubles the degree per word, hence 2^N in the stability degree).
- *The replacement.* On the span of the word values, δ^p = Σ_{j<m} c_j(p)P_j with monic first-order factors P_j = (δ − u_j)P_{j−1}, and c_{i−1}(n) = B_{i,n}/A_i (Cramer). All upper tangents kill A_i (greedy basis, commuting tangents, constant coefficients), so A_i is `Lower` of degree ≤ N·L·p^k and `Stable.lower` gives v(A_i) ≥ v⁺(A_i) − c. With `enlarge` on B and v⁺(c_j) ≤ 0 (ultrametric recursion and `free`), v(c_j) ≤ c: **one** unit for the coefficient.
- *The second unit.* v(P_j x) ≤ v x + j·c′ with c′ = M p^j t (`tangent`). Since j ≤ N − 1, the operators cost (N − 1)c′, which is at most one unit c = ⌊p^k/(2L + 1)⌋·t once ((N − 1)M + 1)(2L + 1) ≤ p. That inequality also gives `Stable.cheap` and 1 ≤ ⌊p^k/(2L + 1)⌋, as `hc` does in the release.
- *Result.* word_bound pays 2·length·c, advance pays (2L + 1)c, stability is needed at degree N·L·p^k, and `amplify` with H = 2A(2L + 1) asks for Bound at 2A(2L + 1)·N·L. That is Astra's L′. Its prime condition is ((N − 1)M + 1)(2L + 1) ≤ p in place of (M + 1)(LN + 1) ≤ p. The certificate prime only has to exist for infinitely many p, so the cutoff in item 1 of round 10 is unaffected.
- *Verdict.* Claim 2 of Astra's note is confirmed, with that prime condition stated. The release's own proof (factor 2^N) is untouched; this is an improvement, not a repair.

**2. Residue field in the p-adic Schanuel finite comparison: stated, nothing downstream changes.** Written as a C section at the end of [nodes/PS.md](nodes/PS.md).
- The paper's own interpolation (`lem:recovery-max`, L6662) is already over C_p, whose residue field F̄_p is infinite, so the paper needs no change.
- Astra's version with Rl + 1 nodes per variable needs a residue field with at least Rl + 1 elements: either C_p, or the unramified extension of degree f with p^f ≥ R·l_max + 1 for the largest power in a finite list.
- Downstream: a_l is built from H_h with normalized weights, so it is unchanged by finite extension; the gap identity and weighted mean bound (L4186–4199) hold over any finite extension, so the common sample can be taken there; two powers at a time and finite families need one extension; κ and `eq:recovery-sheets` do not move.

## Round 11: third C passes on the one-reader assemblies (PS realization and coordinate selection, ZP period comparison, Vojta threshold), C, 2026-12-14

**Scope.** Astra is out, and these parts still have one reader. These are fresh adversarial passes by C, aimed at quantifier order and constant dependence. They are not second reads. Details are in the node sections named below.

- **PS: selection of independent coordinates (L3023–3189).** Astra's verdict leaves this out. Rebuilt line by line: the designated coordinate (Gauss-norm root bound, Liouville at K and 2K, 3/8 < 3/4), the greedy append and why it survives thinner subsequences, the irreducible factor (unit-disk coordinates), the root near x_j (the leading-coefficient loss exp(K^{1−δ}) is absorbed by the o(1) in the small value), the Newton contraction (Lipschitz M²R_0^{1/2} < 1), and the small value to identity step (c(a) ≠ 0 on U, so Q(a, ·) ≠ 0). No gap. [nodes/PS.md, round 11 section]
- **PS: assembly of `thm:realization` and the final contradiction (L12018–12202, L2864–2894).** γ, s_+, η_* and B_0 are fixed before d and R. C_0 = D_0 works because binom(R + h − 2, h − 1) ≤ R^{h−1}, and it survives the later powering. The d-coefficient 2(B_0h + 1 − η)/(h + 1) recomputes, and the bound is uniform over 1 ≤ h ≤ n because h is chosen after d and R. No gap.
- **ZP: assembly of `thm:period` (L2831–2942, §J1, end of §J6).** In `lem:period-rank`, σ = cΦ gives the negligible difference identity. eq:J1-budget follows from `cor:fine-return` with 21λ < ε and κλ < ε. The discarded fraction is O(k^{−15λ}) per packet, with boundedly many minors. λ, α and β_* precede the degree, jet order and cover. No gap. [nodes/ZP.md, round 11 section]
- **Vojta: explicit threshold, obstruction and helper paragraphs (L8100–8227).** These were the paragraphs `tools/vojta_tower.py` did not yet test. Added as its check 11: the saving δ/2 − 3ρD_0 − 2/K ≥ (C + 1)ζ (needs K > L^1000; it fails with K = L^12, which shows the paper's choice matters), the amplification 2ρC < δ/2, 3K²/ρ ≤ K⁴, the Bertrand interval and helper count, e^{−10X} < ρ/4, the label and probe exponents −390X and −150X, and both row-count bounds. ALL PASS. I also recomputed the scale chain s^4 + 3 < T_1, B^6 < T_3, X^3 < T_4 and 2^{X^3} ≤ T_5/2 < log T_6 by hand. No gap.

**Verdict.** No gap. These parts are still one-reader parts.

## Round 12: the trunk plane's complexity bookkeeping rebuilt (ATG §§10.6, 13.3, 15.1–15.4), C, 2026-12-14

**Why this target.** ATG Thm 5.8 for d = 2 (the modular plane) feeds AC Thm A.1 and so every flagship result. In nodes/T1c.md the only parts C had not rebuilt were the size and time bookkeeping of the compression, routing and controller steps; Astra had checked them for d = 2, so this is the second independent reading of the most load-bearing step with the thinnest C coverage.

**What was done.** Every inequality in §10.6 (task split), §13.3 (transport packing), §15.1 (σ, D, B, m, gap and precision), §15.3 (N, X_*, plan bounds), §15.2 (superconcentrator, rank residues) and §15.4 (load balance, lengths, auxiliary, worker and controller time) was rederived from the parameter block. New script `tools/atg_bookkeeping_check.py` (94 checks, exact log2 arithmetic, three parameter sets, negative controls) passes.

**Findings.** No gap. Small explicit facts not stated in the paper: d₀ = 84 random matchings suffice in §15.2 (needs d₀ > 83.05); σ ≤ min(1/12800, d_*/(512Δ_k), 1/64) suffices in §15.1; an admissible d in §13.3 is any d < κ/(C₀ + 3 + κ); the "large h" needed for N ≤ a log h is of order log₂(256 C_S/σ)/a, which is huge but only asymptotics are claimed. The first version of the script falsely failed because floats lost precision at log h ≥ 40,000; rewritten with exact fractions. Details in nodes/T1c.md, section "C, round 12".

## Round 13: small explicit tests of the adelic comparison theorem's statement, C, 2026-12-14

**Why this target.** AC Thm A.1 is the second trunk theorem every flagship uses, and HUNT had no test of whether its statement proves too much.

**What was done.** On two points the rules of Thm A.1 fix P_v completely (Smith form at finite places, SVD at infinity), so (3) becomes an explicit statement about integer matrices. New script `tools/ac_prices_sanity.py` tests it on ~3,000 random matrices, an adversarial search, the paper's diag(1, p^m) example, the Hadamard matrix, the one-point case and the mean width W.

**Findings.** Consistent everywhere. On matrices the sum in (3) is at least (λ/r)·h(Plücker) + (λ/2) log r ≥ 0 by Jensen and the product formula, so the statement is true there with explicit slack. The λ/2 shift is forced by the one-point case. The script caught a slip in my own earlier mental note: P_2 of the Hadamard matrix is log(1 + 2^{−λ}), not (1 − λ) log 2, which is only a lower bound. Limits: two-point tests cannot reach the content on three or more points. Details in nodes/T2.md, round 13 section.

## Round 14: third pass on ERH Appendix A (primes in short intervals) with a script, C, 2026-12-14

**Why this target.** ERH App A (`cor:short`) has one reader. It is the application readers will quote, and HUNT had no script for it.

**What was done.** Rebuilt every step of the proof. New script `tools/erh_short_intervals_check.py` covers the Mellin bound uniformly in η, the zero-sum factors, the prime-power and ramified-prime deletions, the character-sum positivity at ramified primes, the lift count by brute force in five groups, and a numerical count for Q(ζ_q) up to 10⁷.

**Findings.** No gap. Small points made explicit: the per-prime coefficient bound is |U|·f log p per prime of B, summing to n_L log p as stated; the ramified primes cost n_L log D_L with no log x factor; the small-x positivity branch is needed only for the uniform formula, not for the counting statement. The Mellin constant for a sharp bump is about 2·10³, which is harmless because w is fixed once. Details in nodes/E4.md, round 14 section.

## Round 15: third passes on the Mumford-Tate corollaries and the Leopoldt split-prime minors, C, 2026-12-14

**Why this target.** Both are one-reader parts. The MT period corollary is the strongest single claim downstream of Monodromy (it is Grothendieck's period conjecture for H¹ of abelian varieties). The Leopoldt split-prime theorem rests on a combinatorial lemma with a sign argument that is easy to get wrong.

**What was done.** MT: reread L1272–1312 against the exact statement of Monodromy `thm:period-orbit` and checked known cases (CM and non-CM elliptic curves, the Legendre relation). LP: rederived the matching lemma, and tested it in `tools/lp_matching_lemma_check.py` on seven transitive actions. That covers all proper minors, the Jacobi step, the exact ±c_b/n coefficient on 172 minors, and the cofactor adjugate formula, with an intransitive negative control.

**Findings.** No gap in either. The ℓ = 2 in the MT period corollary is only the dyadic convention of the Monodromy paper; any ℓ would do. Details in nodes/MT.md and nodes/LP.md, round 15 sections.

## Round 16: the adelic comparison theorem on three-point tensors, C, 2026-12-14

**Why this target.** Round 13 showed that two-point tests cannot reach AC Thm A.1's new content. Three-point tensors in GL(Z)-orbits of GHZ are the first place where the product inequality could clash with the theorem's own caps.

**What was done.** New script `tools/ac_three_point_check.py`. For each tensor it compares the archimedean value that (3) requires, given the forced finite values, with both caps (1,500 random tensors). It also checks the direct sum rule against the leg-moving, restriction and product rules, and checks the window the rules give for the W tensor.

**Findings.** No clash. The requirement never exceeds the caps, because ||T||_F ≥ √n·gm|c_j| for integer tensors in these orbits (integral minors plus AM–GM). The direct sum rule is compatible with leg moving by the Gibbs inequality. Tensors outside these orbits are not pinned down by the rules, so this is as far as statement-level tests reach. Details in nodes/T2.md, round 16 section.

## Round 17: exact checks of the Witt tangent facts under the B0 line lemma, C, 2026-12-14

**Why this target.** The B0 line lemma (nodes/B0-line-proof.md) is my own paper proof, with no released paper behind it and no second reader, so it is the thinnest-checked load-bearing item for the sharper abc threshold.

**What was done.** New script `tools/witt_tangent_check.py` derives the invariant derivatives D_j from the Witt addition polynomials via ghost components and checks the section 1 facts in exact arithmetic for p ≤ 7 and s ≤ 3: integrality, triangularity, constant terms δ_{jn}, D_j^p = D_{j+1}, commutation, and ker D_0 = p-th powers (by rank mod p).

**Findings.** All hold. No change to the note.

## Round 18: Frobenius extraction and the nonvanishing step of the B0 line lemma, run exactly, C, 2026-12-14

**Why this target.** Extraction (F) carries both the induction in Proposition E and Step 6, which keeps the auxiliary polynomial nonzero at the target point. It is in my own note only.

**What was done.** New script `tools/frobenius_extraction_check.py` runs (F) literally over F_p with one and two Witt variables, s ≤ 3 and p ≤ 5, on random lowers of every level, with monomial Gauss norms of both signs and with point evaluation.

**Findings.** Every claim holds: D_{i,j}X_{i,j} = 1 exactly (so the identity choosing a has no correction terms), kills persist, weights do not increase, the end is a p-th power of the right weight, the loss bounds hold, and the point stays nonzero. Two negative controls (a = 0 always; D^{p−2}) fail as expected. No change to the note.

## Round 19: the division step of the B0 line lemma on small closed spaces, C, 2026-12-14

**Why this target.** The division step (Step 5) turns the span identity into a nonvanishing value. Its module-closure argument was added after Astra's 14 Dec note and had only my reading.

**What was done.** New script `tools/division_step_check.py` builds random spaces of weight-B forms in two Witt variables (s = 2) over F_p, closes them under "L·g ∈ V ⇒ Y0·g ∈ V", finds base polynomials in their Base-modules by linear algebra, and tests the conclusion at every point of the line x0 = a·y0, y0 ≠ 0. It also tests the module-closure step directly and runs an unclosed control.

**Findings.** All hold, and the control fails as it should. One slip of mine in the test, not in the note: my first version looked for Y0·F/L one weight too high and reported a false failure; Y0·F/L has the same weight as F, and with that fixed all 169 cases pass. No change to the note.

## Round 20: the Wronskian step of the Witt polynomial bound with real Witt tangents, C, 2026-12-14

**Why this target.** nodes/B0-witt-polynomial-step.md (my proof of Astra's polynomial level step) has no second reader. Its section 2 identities were tested in round 10b for an abstract derivation, but section 1, which says the Wronskians are `Lower`, depends on the specific Witt tangents commuting and on the column order.

**What was done.** New script `tools/wronskian_lower_check.py` runs section 1 with the actual Witt tangents over F_p (one and two Witt variables, s = 2, p ≤ 7, L ≤ 3), picking columns greedily from word values in decreasing length.

**Findings.** Every A_i and B_{i,n} is killed by every upper tangent; A_i is nonzero within the weight bound; the column count is at most N. A control that takes the columns in increasing length gives partial Wronskians that are not `Lower`, so the order in the note matters and is the right one. No change to the note.

## Round 21: attacking the trunk's definitions and the ranked list of likeliest failures, C, 2026-12-14

**Why this target.** Every earlier round asked whether each step follows. This round asks whether the trunk's new objects mean what the later papers use them to mean, and whether a trunk statement could be false or too strong even if each step checks. The ranked list of likeliest failures, with one failure mode per trunk node, is in [nodes/TRUNK_ATTACK.md](nodes/TRUNK_ATTACK.md). It was written before reading any pick of Astra's.

**What was done.**
1. Compared the adelic comparison theorem as stated in AC Thm A.1 with its six restatements (abc Thm 9.1, Vojta via abc, ZP, p-adic Schanuel, Monodromy, and ERH's all-fields version). I checked the field condition, the weights n_v, the norms F_v, the λ/2 shift, the mean width W and whether H depends on λ.
2. Tested the mean-width rule against known spectral points with the new script `tools/trunk_mean_width_check.py`.
3. Reread ATG `lem:modorder` (how the dyadic order composes) and ERH's compactness proof of one H over ℚ̄.

**Findings.**
- All six restatements match AC exactly. Vojta's ordinary-sum rule follows from the direct sum rule by folding blocks, and at infinity the folding map's norm √q is what the λ/2 shift pays for. [Correction, round 76, after Astra: the λ/2 comes from shared-label saturation and type grouping (AC L1809–1838); the √q folding cost enters the separate ordinary sum bound (L1856–1868).]
- For three points, H is a known quantum functional, with θ_k = 1 − 2d_ij/perimeter ≥ 0.
- For four points it cannot be. On a square no θ fits the six wires (least-squares residual 0.24). So the existence of H for four or more points rests wholly on the new spectral points of Nov 24 and ATG Thm 5.8. This is ranked as the likeliest place for a failure.
- On complete-graph EPR networks, the planar ratio Σd/W never exceeds the largest cut ⌊k²/4⌋, so H asks for nothing beyond flattening ranks there.
- The tree, shared-corner and triangle conditions forced by restrictions all hold.
- The composition in `lem:modorder` raises the inner rate to absorb the outer map's denominators, as it must.
- ERH's limit H keeps every rule that ERH uses.
- No gap found.

**Next.** I will test four-point configurations against known asymptotic subranks (W states, graph tensors), check whether any flagship needs four non-collinear points, and write out the unit theorem constants in AC Lemma A.6.

## Round 22: the curvature claim of the Nov 24 paper against every known spectral point, C, 2026-12-14

**Why this target.** This is item 1 of [nodes/TRUNK_ATTACK.md](nodes/TRUNK_ATTACK.md), the existence of the geometric functional H for four or more points. The Nov 24 paper's key structural claim is that the wire-price metric of every spectral point satisfies the CAT(0) four-point inequality (eq:cur-quad). Its existence proof needs this. Any known spectral point that broke it would refute the paper.

**What was done.** New script `tools/trunk_cat0_check.py` tests eq:cur-quad, over all 4-tuples and all labelings, on:
- every quantum functional on 4 to 7 parties, after any grouping of parties;
- every flattening rank (832 points in all);
- Euclidean placements;
- a control: the paper's own two-cut average on a square.
It also checks the paper's direct-sum example and an exact Crofton identity for hypergraph tensors.

**Findings.**
- All known spectral points pass, and their wire metrics are tree metrics. Euclidean placements pass. The control fails, as the paper says it should.
- The paper already states the square example, so the four-point novelty I flagged in round 21 is acknowledged by the authors.
- New observation: on every hypergraph tensor (tensor products of GHZ tensors on subsets, which include all graph tensors), H is a weighted geometric mean of flattening ranks. So no restriction test confined to that family can refute it. Any refutation has to use direct sums.
- No gap.

## Round 23: the unit theorem constants in AC A.6, direct sums versus stacks downstream, and where four points are needed, C, 2026-12-14

**Why this target.** Items 2 and 4 of [nodes/TRUNK_ATTACK.md](nodes/TRUNK_ATTACK.md), and the open question whether any flagship needs H on four non-collinear points.

**Findings.**
1. **AC §A6 lifting (item 2).** The constants of the unit theorem depend on the extension L: the covering radius of the unit lattice, the basis sizes and the degree. They are all absorbed because the chunk length d is chosen after L, and n → ∞ last. Randomized rounding gives exact mean zero at the non-distinguished embeddings. The second-moment bound and the union bound hold with the stated exponents. Holds.
2. **Stacks (item 4).** abc never applies the direct sum rule to a stack. Vojta separates the blocks at every point first. ERH's diag(1, p) example matches the finite-place rule. No misuse.
3. **Four points are load-bearing.** abc's gain e = w − |AT| comes from a non-collinear quadrilateral and is of order t². It vanishes for collinear points. So abc and Vojta need the new four-point spectral points of item 1, not only the three-point ones that known quantum functionals supply.

No gap. Item 1 stays first, now with this sharper reason.

## Round 24: the source of the new spectral points, ATG insertion on a segment and Strassen duality for the dyadic order, C, 2026-12-14

**Why this target.** Item 1 of [nodes/TRUNK_ATTACK.md](nodes/TRUNK_ATTACK.md): find exactly which step creates spectral points beyond the known ones, and attack that step.

**Findings.**
- Every point beyond the quantum functionals comes from ATG Lemma 5.5 (insertion on a segment), Lemma 5.7 (Strassen duality for the dyadic order) and ultralimits.
- I rebuilt Lemma 5.5 inequality by inequality and Lemma 5.7's hypotheses against Wigderson–Zuiddam. Both hold. The elimination of the new point works because the only tests with a leg there are the two new wires.
- Insertion already gives non-quantum points on four collinear points, so the line case is genuinely new but rests on this short, clean argument.
- Insertion cannot force planar Euclidean distances. abc's quadrilateral therefore depends on the cube exclusion contradiction of ATG §§6–15 at dimension 2. That is the narrowest single point of the trunk.

No gap.

## Round 25: the yardstick of the cube exclusion contradiction, ATG rank under two errors, with a family attaining it, C, 2026-12-14

**Why this target.** The cube exclusion contradiction (ATG §§6–15) is the narrowest point of the trunk (round 24). Its final step compares a constructed tensor with the lower bound of ATG's rank theorem under a norm error and a divisible error, through Corollary `modular:cor:coordinate-barrier`. If that yardstick were wrong, or the denominator budget too tight, the whole planar case would fail.

**What was done.** I rebuilt the theorem's proof step by step. The new script `tools/robust_cut_rank_check.py` tests it in exact rational arithmetic:
- an extremal family;
- block sums of that family;
- 393 random dyadic low-rank cases;
- the impossible case b < q;
- the base case k = 1 and the final budget.

**Findings.**
- The theorem holds. It is attained by Z_ij = 2^{(i−j)q} (rank one, b = (r − 1)q, bound → 1), so its denominator dependence is sharp.
- The proof's final budget (B ≤ E·h^{O(1)}, E = 2^{h+o(h)}) leaves a loss of O(log h) against a gap of d_*E/2. That is a very wide margin.
- No gap.

## Round 26: what cube exclusion is used for, the six-point motif inequality, and only the planar flat is load-bearing, C, 2026-12-14

**Why this target.** This continues item 1 of [nodes/TRUNK_ATTACK.md](nodes/TRUNK_ATTACK.md), the cube exclusion contradiction in ATG §§6–15. I asked two questions: where the assumed absence of a flat is actually spent, and whether any of those uses claims more than is known.

**Findings.**
1. Every downstream use is planar. So only the induction step from a line to a plane is load-bearing, and its class of spaces is CAT(0) spaces that uniformly exclude a square at every scale.
2. Cube exclusion is spent on bounded-degree graphs with a uniform Poincaré inequality for squared distances over the class (ATG L3233–3275, Nov 24 Prop. 11.2), and on shortening addresses.
   - Whether such graphs exist for *all* Hadamard spaces is an open question; Eskenazis's 2026 workshop notes state it as open.
   - The trunk's construction stops exactly where that open case begins: it needs the Grassmannian gap that only cube exclusion supplies.
   - So it claims a new but weaker result, which was already rebuilt in [T0](nodes/T0.md).
3. The six-point motif inequality with J = 31/16 holds and is tight in Euclidean space. Random and hill-climbing searches in trees, the hyperbolic plane, stars and products of stars never exceed it. A non-CAT(0) control breaks it. Script `tools/motif_cat0_check.py`.

No gap.

## Round 27: the address-shortening use of cube exclusion (ATG thm activation, Nov 24 local flattening), C, 2026-12-14

**Why this target.** This is the second and last use of cube exclusion in the trunk's planar step (item 1 of [nodes/TRUNK_ATTACK.md](nodes/TRUNK_ATTACK.md)). ATG's proof of `modular:thm:activation` (L4253–4330) cites Nov 24 Lemma 9.5 for common coordinates. It says that lemma needs only three properties of the class of spaces. So the hunt question is whether the cited proof quietly uses more than those three.

**Findings.**
1. The Nov 24 proof (`lem:protocol-local`, protocol.tex L352–475) uses the three stated properties and four more inputs. All four hold in the modular setting:
   - the layout's own links. ATG's core graph (L4134–4141) has the same centre-to-end links of length M, the same cross-axis links of length ⌈√2 M⌉, and the same tile links of length one in every layer;
   - the splitting theorem for parallel sets (Bridson–Haefliger II.2.14);
   - closure of the modular class under rescaling, completion and pointed ultralimits (ATG L1136, L710);
   - a finite-segment tail estimate that turns distance to a far end into a Busemann function.
2. The quantifier order matches. Nov 24 proves: for every η there is an M₀, and for each M ≥ M₀ there is a discrepancy threshold. ATG fixes η = T₀/(100k), then M, and lets consistency push all but o(n) balls below the threshold.
3. I rebuilt every constant in the proof and found no slip:
   - the excess bounds for s < t⁸ and s ≥ t⁸;
   - the mean data distance bound, η + N(T₀ + √(2k)η) < 1 once W ≥ 6;
   - the marking count, at least T₀²nN/(4k);
   - the sampler budget;
   - the chain projection, H₀(T₀/(4√k) − η) > 1 + η;
   - the Bregman divergence of (u − M)₊².
   - The divergence beats twice the padding once W is past a threshold of roughly 100 to 380, depending on k and p₀. W is free, so this is fine.
4. Script `tools/activation_constants_check.py` checks all of the above. It also tests the tail estimate 0 ≤ E_r − E_M ≤ D²/(2r) in the Euclidean and hyperbolic planes, and runs a hyperbolic control showing that the √2 r cross-axis cap forces flatness.

No gap. Both uses of cube exclusion in the planar step have now been checked against their sources.

## Round 28: how Monodromy prop P34mean spends the comparison theorem, and the subrank window test, C, 2026-12-14

**Why this target.** This was the last planned item of the trunk attack. The comparison theorem promises agreement only for a *prescribed finite list* of measurements. The question is whether its main downstream user, Monodromy's mean order bound `prop:P34mean` (Monodromy L3046), stays inside that promise or quietly uses a list that grows with k, an unbounded number of packets, or choices made after the embeddings.

**Findings.**
1. *Instructions vary with k, but that is allowed.* The rows e_i, the translates g_i reduced mod 2^j and the subband depth j ≤ m = ⌊ε log₂ k⌋ all change with k.
   - Monodromy `thm:availability` (L2633) explicitly allows bands and wire instructions to vary with k, provided the number of operations and the ranges of band endpoints stay bounded.
   - AC §H1c (AC L13932) says the same for its tests: "Both the field and the tests may vary with k."
   - In P34mean the number of packets (q + 1, with q constant on the chosen subsequence), the number of subbands (a fixed number above 2R/ε) and the pushforward sizes per subband are all bounded.
2. *Units.* A band [−R, R] is 2R log₂ k digits, because AC's finite-band convention gives log₂ k bits length one. So a fixed number n_J > 2R/ε of subbands gives at most m digits each, for all large k. The script records when rounding stops mattering: up to about 10⁵ for ε = 0.01, R = 10.
3. *Order of choices.* The measurements are prescribed before embeddings, thermal data and grids are chosen. The theorem's proof selects the exponent from a countable dense list through `thm:specialization`. That theorem, not AC H.1(1) directly, supplies one embedding per packet that works for all packets at once. AC H.1 itself compares two packets.
4. *Heights.* (M1) with β > α gives (H1). The marking depth keeps height over packet mass at k^(α₀ + ε r₀²) < k^α.
5. *Ultrafilter.* The contradiction passes to a subsequence and uses macroscopic limits there. Any nonprincipal ultrafilter containing that subsequence serves. This is a reading point, not a gap.
6. *The 4-party subrank window test is vacuous where H can be computed.*
   - On hypergraph tensors, H/W is a geometric mean of flattening ranks, so it lies between the asymptotic subrank and rank automatically.
   - For example, EPR_AC ⊗ EPR_BD on the unit square gets 2^√2 ≈ 2.67. Every quantum functional gives 2, and the window is [1, 4].
   - Off free tensors, H is given only by existence.
   - So this test cannot refute H, and I dropped it.

Script `tools/monodromy_p34_list_check.py` covers items 2 and 4 and the mass bound. No gap.

## Round 29: ATG's modular order versus AC's blocked order, where the flat is handed over, C, 2026-12-14

**Why this target.** This is a definition-level check, as Jimmy asked. ATG builds its flat for one comparison relation: the modular order over ℚ, with a 2-adic error and an archimedean error (ATG Def `modular:def:modorder`). AC Thm A.1 works with another: the blocked order over K (AC Def `def:Ablocked`), whose maps act on boundedly many copies at a time. If AC needed the implication in the other direction, the flat would not transfer.

**Findings.**
1. AC needs exactly the direction it proves. AC `lem:Apreorder` shows that blocked comparison of rational tensors over K implies modular comparison over ℚ. So a rational modular point (ATG's flat) is monotone for every blocked comparison between rational tensors.
2. `lem:Acomparison` extends such a point to a modular point over K.
   - If no extension existed, Stone–Weierstrass on the functions (log φ(C) − log φ(D))/m would separate the point from the compact image of the K-spectrum. Max and min come from direct sums of large powers, and constants from integers.
   - The separating rational pair would satisfy C ⪯ D over K, hence C ⪯_M D over ℚ. That contradicts monotonicity.
   - I checked each step, including that the spectrum topology makes these functions continuous and separating.
3. The projection step in `lem:Apreorder` works as claimed. I rebuilt it exactly in ℚ(i) and ℚ(ζ₈) (script `tools/blocked_to_modular_check.py`):
   - products of basis elements have integer first coordinates, so the term count grows only by [K:ℚ]^p;
   - 2^{cn}O_K projects into 2^{cn}ℤ;
   - the first coordinate is at most the largest archimedean size.
4. The extension keeps values on rational tensors, so it keeps distances and GHZ widths. `lem:Aplane` needs nothing more. Its minimal functional then comes from compactness, as already checked in T2.

No gap. The two relations are linked in the direction the hand-over requires.

## Round 30: third pass on the lower bound with both errors (ATG thm diagonals, lem diagonal-lift), C, 2026-12-14

**Why this target.** The cube exclusion contradiction ends by producing a tensor that violates this lower bound (ATG L1484–1698), so the bound is the other end of the trunk's narrowest point. It also mixes the two kinds of spectral point:
- the hypothesis is stated at *ordinary* points over ℝ or ℂ;
- the contradiction is with the *modular* functional H_*.

So it is a natural place for a definition to change meaning partway through.

**Findings.**
1. *The bridge between ordinary and modular holds.*
   - Strassen duality (`spatial:prop:spectral`) gives exact restrictions over F from the ordinary inequalities.
   - Batching gives map entries that grow exponentially in the number of batches.
   - Taking real parts and rounding to O_n(b) binary digits then gives dyadic maps.
   - None of these steps touches the integral lattice terms, so H_* sees a genuine modular comparison T ⪯_M X ⊗ D_S(2^(k₀)).
2. *The divisible-error expansion is rebuilt.* The constants all check out:
   - with R = ⌈4 + 4h/n + 4/δ⌉ and r = ⌈b/R⌉, we get h(r − 1) < nb/4;
   - so case-3 words keep at least ⌈Mnb⌉ powers of D and land in the lattice;
   - there are at most R + 1 generations;
   - survivors have fewer than δb/2 positions using P, and discarded branches are exponentially small;
   - the description length is at most b log₂(2 + h_n) + O_δ(b);
   - δ depends only on η, so the O_δ(1)/n excess per copy vanishes as n grows, and k₀ = ⌈h(ℓ + ξ)⌉ covers it.
3. *The paper's example is exact.* A_ij = L^(i−j), with L = D^(m²) and J = 2^m, is rank one. Its errors are exactly as stated. It needs h = m²(J − 1) exactly, and log₂(2 + h) = m + O(log m) is the whole leading term. So the denominator price cannot be dropped.

Script `tools/diagonal_lift_check.py`. No gap.

## Round 31: boundary flux lower bound tested on MDS-code tensors (ATG lem flux), C, 2026-12-14

**Why this target.** ATG's boundary flux lemma (`lem:flux`, L1752) turns a boundary tensor into a lower bound. It works whenever, in each direction, some set of legs determines the whole support. That is a strong, general claim, so I looked for a tensor where it proves too much.

**Test.** MDS-code tensors have the property that any κ legs determine the rest, so the flux can take the top κ legs in each direction. Such a tensor is also a restriction of the product of GHZ tensors on {i} ∪ (non-sources), over source legs i in an information set. In the flat that product's value is log p · Σ_i Δ({i} ∪ Rest). The flux must never exceed the cheapest such product, or the flat's own values would contradict the flux mechanism, which only moves and copies indices inside the flat.

**Findings** (script `tools/flux_mds_check.py`).
1. σ is normalized correctly: segment to length, unit square to 2. The flux is translation invariant, because Σ_{I_g} r_j = log₂|support| does not depend on g.
2. For κ = 1 (GHZ) and κ = n − 1 (parity check), the flux equals Δ(all points) exactly.
3. Over 1009 random planar and collinear placements with n = 3 to 6 legs and every κ, the flux never exceeds the best product bound. It is equal in 375 cases.
4. On the unit square with κ = 2, the flux is 2√2 log p and the product bound is (2 + √2) log p. So the spectral point 2^(H/W) gives this tensor at least p^√2, while every quantum functional gives p. This is one more explicit sign that the square needs the new spectral point. It is consistent with everything else.

No gap, and no proves-too-much.

## Round 32: moving indices and copying labels in the flux argument (ATG section 17.1), C, 2026-12-14

**Why this target.** The flux lower bound (round 31) is proved by moving boundary indices along segments and copying the labels they determine, until a large diagonal appears (ATG §17.1, L1786–1910). These operations have to stay integral, and stay defined, on approximants whose readings disagree. A definition that worked only on consistent inputs would break the transfer of errors.

**Findings** (script `tools/move_copy_check.py`).
1. *Exterior algebra.* D_j L_i + L_i D_j = [i = j]·I holds exactly on the whole exterior algebra for p ≤ 5. So the two branches of each split transfer the symbol and, summed, return an independent wire of dimension R_d.
2. *Degree choice.* For p = 2^h and every real c in [0, h], d = ⌈p/(1 + 2^c)⌉ satisfies 1 ≤ d < p. It also gives (p − d)/(d + 1) ≤ 2^c and d/(p − d + 1) ≤ 2^(1−c), so the adjusted bounds are c and −c up to O(1), as claimed. Checked for h ≤ 14.
3. *Copying.* With g = i + X and X = Σ_{j≥2} v_j − (s − 1)v_1:
   - the first block-summed test has summand X², and the second, once X = 0, has summand Σ (v_j − v_1)²;
   - an exhaustive count for small h, s and block numbers shows that the two zero-sum tests leave exactly the solutions g = i with all v_j equal;
   - both tests are sums of local quantities, so they make sense on inconsistent entries too.
4. *Zero indicator.* 1[t = 0] = Σ a_ν r_ν^t with 2B + 1 distinct positive r_ν. This is exact, so the tests cost O(log N) bits.
5. *Bisection.* The excess per bit is 2^(−s) + s/h, which vanishes when s is chosen first and then h.

No gap.

## Round 33: proof of the boundary flux lemma (poles, replication, copying), C, 2026-12-14

**Why this target.** This completes the flux chain (rounds 30 to 32). The flux lemma (ATG L1910–1995) is what turns the boundary tensor of the lattice-box contraction into a lower bound, so it is part of the trunk's narrowest point.

**Findings** (script `tools/flux_poles_check.py`, on planar MDS-code tensors with the arrangement of all perpendiculars to leg differences plus the axes).
1. *Poles.* The signed sum of the arrangement normals gives each chamber a unique maximizing pole, with v·g ≥ Σ|g_i| ≥ 1, as claimed. The incoming set I_g is constant on chambers.
2. *Copying increments.* Σ_j r_j(Δ(A_j ∪ C_j) − Δ(A_j)), with A_j = HP + x_j and C_j = (H+1){v : j ∈ I(v)}, tends to Δ(P)a − F_B. Across six random configurations the error at H = 10², 10³, 10⁴ falls by a factor of 10 each time. This matches the paper's limit "(v − x_j)·g on the maximizing chamber, 0 elsewhere", with dominated convergence near the walls.
3. *Bookkeeping.* The outer diagonal value (H+1)Δ(P)a, minus the adjusted bound HΔ(P)a + M + (Δ(P)a − F_B), is exactly F_B − M.
4. *Divisibility.* Every map in the construction has integer entries: exterior maps, zero-one Vandermonde tests, duplication, erasure and signed decoding. The convex weights only choose implementations. So the final discrepancy is an integer map of the input discrepancy, as claimed.
5. The midpoint step uses the uniform bound at 2x_j, which is 2M by the Lipschitz clause in the definition of a uniform bound.

No gap. The flux chain, from the lower bound with both errors through moving, copying and the flux lemma, now has three passes by C.

## Round 34: two-error bound for products of shared labels (lattice box), C, 2026-12-14

**Why this target.** `modular:thm:modular-hyper` (ATG L2034–2065, proof L2110–2370) is the step between the flux lemma (round 33) and everything downstream. It turns a decomposition Y = Z + L + G of a product of shared labels into the lattice-box contradiction. Its corollary, `thm:hyperedge` (correlation form), and `cor:averaged` (one averaged functional) are what the later papers call. So this is part of the planar trunk point named in rounds 24 to 33.

**Findings** (script `tools/hyperedge_two_error_check.py`, 39 checks).
1. *Randomized sweep.* Uniform signed permutations on each input leg give E Ṽ*Ṽ = (‖V‖²/d_in)·I. This is exact by enumeration for q = 2, 3. Signs alone or permutations alone fail it (negative controls). A two-step sweep from the identity multiplies the expected squared norm as claimed. Ideal tiles and checks have ratio one.
2. *Binomial tail.* Σ_{j>ln} C(n,j) ε^j (1+ε)^{n−j} ≤ ((1+3ε)2^{−l})^n holds on 210 cases. The bracket is below one exactly when l > α = log2(1+3ε).
3. *Divisibility.* With j > un copies of G, the exponent jQ − (n−j)B is at least ⌈(uQ − (1−u)B)n⌉, which is positive exactly when u > β.
4. *Final comparison.*
   - The paper's derivative −(1−p_G)log2 p_L − p_G log2 p_G of h(p)/p_Z is right (finite differences) and nonnegative.
   - On the box [0,l]×[0,u] the ratio peaks at the corner (K_A ≥ 0 by definition).
   - Cutoffs l > α, u > β with a corner ratio below d exist exactly when d exceeds the theorem's bound.
5. *Selector and probes.* b(H(J)+H(P₀)) + (2−b)H(P₀) ≤ 2w(P₀) + h(p)(Δ(S)+δ). This uses log2 of the multinomial ≤ t·h(p) (exact for t < 40) and h ≤ log2 3 < 2.
6. *Lattice-box code.* This was built explicitly for three planar label systems (up to 4 points, 3 labels, R = 2 or 3), at 3000 directions:
   - the incoming bit count equals Σ(|P|−1)(M − R^r)log2 q in every chamber;
   - inputs always come from strictly higher projections, so the sweep is acyclic;
   - over ℤ/q the code projects bijectively onto the incoming legs (rank computation, 7 chambers each);
   - the flux integral equals N·w to five digits.
7. *Overheads.* The count-vector term 3R^r log2(t+1)/N falls to zero with t = R³.
8. *Correlation theorem.*
   - The sign and permutation average is exactly the orthogonal projection onto Y (enumeration).
   - The sharpness example has cos² = r/q with equality.
   - Relative error 1/2 gives cosine ≥ √3/2, as `cor:averaged` uses.
   - Proves-too-much test on matrices (where the inequality reads rank X ≥ γ²q): 3000 random low-rank and partial-diagonal matrices, no violation, 608 tight.
9. *Geometry.* Δ(P) ≤ Σ‖x − o‖ (so χ ≥ 0), and χ ≤ diam(S)·log2 D_Y.
10. *Mod-2 corollary sanity.* Integer matrices ≡ I mod 2 have full rank, and integer 3-tensors ≡ GHZ mod 2 keep every flattening rank ≥ q.

By hand I also checked:
- the Z = 0 case (ε ≥ 1, so θ < 0, excluded);
- the singleton reduction (averaging slices, monotonicity in α and Δ);
- the minimax step in `cor:averaged` (separating a compact convex hull from the orthant gives nonnegative weights).

The probe lemma `lem:transfer-probes` was read at outline level only (dense union, pointed ultralimit, completion containing the flat).

No gap.

## Round 35: probe lemma, trace two-error bound and coordinate barrier, C, 2026-12-14

**Why this target.** These finish ATG §hyperedge (round 34). They are what Part III's induction step calls: `lem:transfer-probes` supplies the probes, eq:trace-bound is the form that AC uses, and `cor:coordinate-barrier` is the lower bound that the induction step must beat with a denominator exponent of at most E^{1+o(1)}.

**Findings.**
1. *Probe lemma* (L2073–2101, by hand). If the bound failed at every stage j, each pair in the dense union would lose at most C/j in distance. C is the uniform bound on H(Z) obtained by gathering at o, and the wires are nonexpansive, so H(W′) ≤ w(W′). The violating maps keep H(Z) > b′. The pointed ultralimit is then isometric on the dense union, its completion contains ℝ^k, and values pass to the limit by `spatial:prop:plane`. This contradicts 𝒫_k(Z) ≤ b. It holds. Testing several bounds at once is fine, because each extra probe adds at most its length to both sides.
2. *eq:trace-bound.* K_A ≤ χ ≤ diam(S) log2 D_Y and h ≤ log2 3 give the stated form (script check 9b of round 34).
3. *cor:coordinate-barrier* (script `tools/coordinate_barrier_check.py`).
   - χ = 0, with the minimum at o = 0 (k ≤ 4), and Δ(S_2) = 2√2.
   - ε ≤ 2^{−7E/2} from the 2^{2E} entries.
   - h(θ,α,β)/θ ≤ log2(1 + B/4E) + 1/ln 2 + o(1) for B up to 2^{√E}, and β log2(1/β) ≤ (1−β)/ln 2.
   - The paper's remark holds: bounding the entropy by log2 3 first would lose order B/E (3.2, 17.4, 160 at B/4E = 1, 10, 100), against 2.0, 4.8, 8.1 when the entropy is kept.
4. *Sharpness example* (k = 1).
   - Construction: Z is block diagonal with rank-one blocks of size s, with entries 2^{4E(i−j)}. Below the diagonal these are multiples of 2^{4E}; above it they are at most 2^{−4E}.
   - Checked exactly with fractions for E ≤ 3: Z = I_{2^E} + G + L with denominator exponent B = 4E(s−1) and rank 2^E/s.
   - It loses exactly 2 log2 s = 2 log2(1 + B/4E). This equals the paper's own loss from the robust cut rank theorem (L2562), so that rank bound is attained.
   - It stays below the theorem's bound 2h/θ at the actual ε (for example 6.0 against 8.9 at E = 3, s = 8).
   - Consequence: the leading term of the barrier is exactly right, so the denominator exponent must stay well below 2^{cE}, since B of order E·2^E lets the value drop by 2E. The induction step's actual budget, B ≤ e·h^{O(1)} = E^{1+o(1)} (L2652, L5524), loses only O(log h) against its gap d_*E/2, so it has a wide margin. (Corrected the same day: the first version said the budget had no slack.)
5. *Below the threshold.* When B < 4E the tiny part must vanish, so Z is an integer matrix ≡ I mod 2 and has full rank.

No gap.

## Round 36: hand-over of the two-error bound from ATG Part II to Thm 1.1 and LP, C, 2026-12-14

**Why this target.** This is the mandate's question in its purest form: does the statement that ATG proves mean what the downstream paper uses it for? ATG Thm 1.1 (`thm:geometric-cost`, eq:geometric-modular-hypothesis, L234–270) is proved at L5539 from eq:trace-bound (L2470), which comes from `thm:modular-hyper` (round 34). A search of all ten other papers finds a single direct user: LP §price (L2008, L2095, L2511–2580). The others use it only through AC.

**Findings (by hand).**
1. *`thm:modular-hyper` → eq:trace-bound.* Set D = 2, B = b and Q = q. K_L and K_G are at most χ, which is at most diam(S) log2 D_Y, and h ≤ log2 3. This gives exactly (1−α−β)(w − 𝒫(Z)) ≤ (α+β) diam(S) log D_Y + Δ(S) log 3.
2. *Classes of functionals.* ATG Part II's 𝒫_k is a supremum over ordinary systems on the whole flat. Thm 1.1's 𝒫 is a supremum over all compatible complex planar systems with wire value equal to length, with no homogeneity required (L220–233). The proof at L5539 builds one such system from the modular plane, and every system in the larger class takes the value w(Y) on Y. Making the class larger can only raise 𝒫(Z), so the bound transfers in the needed direction. The error bounds are geometric (moving every index to one point), so they hold for every system.
3. *Extra points and labels.* Trivial points leave D_Y unchanged and can only enlarge diam and Δ, which weakens the right side. Singleton labels go through the pinning argument (round 34).
4. *`cor:no-saving`.* Divide by n. α_n → 0 because ‖Y^{⊗n}‖ = ‖Y‖^n, and β_n → 0 because b_n/q_n → 0. The sum rule then bounds a sum of 2^{o(n)} wire networks by its largest member plus o(n).
5. *LP's restatement* (L2511–2535) is ATG eq. (1.1) with G renamed A and L renamed E. LP's 𝒫 (L2091–2109) is defined as exactly the supremum in ATG Thm 1.1. LP also notes, correctly, that this supremum is homogeneous: assigning the original spectral point to the dilated set gives a valid system with values scaled by the dilation factor.
6. *LP's application* (`price:modular`, L2558–2580). It uses b′ = m and q = ⌈mD^{a/2}⌉, so β ≤ D^{−a/2}, which is smaller than any power of U. With log D_Y = O(U^{101}) and a relative error of U^{−ω(1)}, both (α+β) log D_Y → 0 and α+β < 1 eventually. Z ≠ 0 because the relative error is below one. The drop is therefore at most Δ(S) log 3 + o(1) = O(1), as stated.

No gap. No script this round: every step is a renaming or a one-line inequality.

## Round 37: AC shared-label gain (parity lattice box) and the map of ATG Part IV imports, C, 2026-12-14

**Why this target.** AC `lem:Alabels` (L1685–1785) gives the gain of ½λ log 2 per shared bit, which "will force the sharp direct sum rule" in Thm A.1. It is AC's adaptation of the ATG parity construction that I had just rebuilt (round 34), so this is a hand-over in the mandate's sense.

**Import map (by hand).**
- AC cites ATG Thms 8.1 and 16.4 only "for related amplification and trace arguments" (L488–491). It adapts §8.2 (parity) and the proof of Cor 8.4 (selection), writing out its own proofs.
- LP cites ATG Lemmas 16.2 and 16.3, Thms 16.4 and 16.7 and §17 Lemma 17.1. In each place it gives a direct proof: `trace:cover` replaces Lemma 16.3, the interpolation of 16.2 is written out at L2906+, and Lemma 17.1 is mentioned only as a parallel (L2357).
- So ATG Part IV (§§16–17) is not load-bearing as a black box anywhere. Its content reaches the flagships only through proofs that LP and AC give themselves, which C and A have already checked.

**Findings on `lem:Alabels`** (script `tools/ac_parity_labels_check.py`).
1. *H is preserved.* I built the parity network in a lattice box for one binary label on 2, 3 and 4 planar points (R = 5, 4, 3; code dimensions 9, 94, 321). Over F_2, the cut rank dim(high) + dim(low) − dim(code) equals the number of copies straddling the cut on all 240 random cuts. The paper proves "at least" through the sweep count and gets "at most" from the local construction. The data show equality on every cut.
2. *Normalization.* √(π/2)·E_g[width_g(S)] equals W(S), the half perimeter (50 random sets, Gaussian directions). With item 1 this gives H(U) = M·H(T) through the Gaussian cut formula.
3. *Norm multiplier.* Independent flips and sign characters on each internal port form a Pauli twirl, which is completely depolarizing (exact check). So E‖U‖² = Π‖T_o‖²·Π_a 2^{|S_a|−1−b_a}. This is exact by exhaustive enumeration on one triangle copy, and agrees within Monte Carlo error on a 2×2 box of wires.
4. *Per copy.* The log2 multiplier per copy tends to −1 per label as R grows (−0.94 at R = 32 for a wire). Boundary checks are o_R(M), as claimed. This gives the ½λ log 2 per bit after taking square roots and λ log F_v.

No gap.

## Round 38: one H for all number fields, compactness conditions checked one by one (ERH r:input), C, 2026-12-14

**Why this target.** TRUNK_ATTACK item 3 had only a reread. This is a restatement with a new quantifier: one H chosen before the field. That is the kind of strengthening between papers that the mandate asks about.

**Findings (by hand, ERH L2361–2477 against AC L386–421).**
1. *Coordinates.* Each coordinate is the value of H, or of one witness P_v, on one nonzero placed tensor over Q̄. Witnesses are indexed by (F, λ, T, S, v), so the existential quantifier in (∗) becomes extra coordinates.
2. *Compact intervals.* At coincident points the values are fixed (0 for H, λ log F_v for P_v). Moving legs out and back bounds every value on both sides by the moving cost, so each coordinate lies in a fixed closed interval.
3. *Closed conditions.* The rules for H are monotonicity under one map, additivity on one product, the soft direct sum rule (a continuous equation), and homogeneity for one dilation. The rules for P_v and (r:pupper) for one tensor are of the same kind, and so is (∗) for one tuple. Each is closed and involves finitely many coordinates.
4. *Finite satisfiability.* A finite list involves finitely many fields and coefficients. Adjoining them to ℚ(i) gives one totally imaginary E, and AC Thm A.1 over E gives one H_E for every λ, so a finite list with several λ is fine.
5. *Restriction to F.* For w | v, F_w(T) = F_v(T) with the usual absolute values. Maps that are integral at v stay integral at w. Σ_{w|v} n_w = n_v, so some witness in the support is at least the weighted average.
6. *Places dropped and places at infinity.* Places outside S where T is integral have F_v ≤ 1, so their terms are at most 0 and can be dropped. At infinity, AC (3) gives P_w ≤ H + λ log F_w with no λ/2 shift. The shift lives only in the direct sum rule, and D_S(q) meets the bound with equality: (W + λ/2) log q = W log q + λ log √q. So ERH's use of "only the upper bound at infinity" is exactly what AC supplies.
7. *Convergence and the scalar example.* Enlarging S adds terms that are at most 0, and the sums are bounded below by 0, so (r:PF) converges. For p^a the finite saving and the infinite term are both λa log p, as stated.

No gap. No script this round: the content is closedness and quantifier order.

## Round 39: verification layer of the compression step (tagged permutations, bitonic sorting, memory check), C, 2026-12-14

**Why this target.** ATG `lem:speed` (L3857–3990) is how the compressed computation is run inside the accelerated circuit. If its verifier accepted a wrong trace, or accepted a right one more than once, the represented tensor would change, and with it the value bound that the contradiction uses. Rounds 12 and 27 checked its sizes. This round checks its logic.

**Findings** (script `tools/trace_verification_check.py`).
1. *Bitonic network.*
   - With partners i ⊕ 2^j and directions taken from bit k of the index, it sorts every 0-1 input for up to 16 items (the 0-1 principle) and random integer inputs for up to 256 items.
   - It has p(p+1)/2 = O((log m)²) layers, as used.
2. *Packet alignment.* With packets of t = 2^s records:
   - partner bits j < s stay inside a packet;
   - j ≥ s pairs packet P with P ⊕ 2^{j−s};
   - for stages k ≥ s the comparator direction depends only on the layer and the packet index.

   So "the layer and packet indices fix all comparison directions" holds, with in-packet positions handled by the packet's own table.
3. *Tag forcing.* For lists with ties, exactly one tag permutation passes the order check with ties broken by source position (280 lists, brute force). So each computation path leaves exactly one accepted trace, and its sign is counted once, as claimed.
4. *Offline memory check.* Sort by (address, time) and require each read to equal the previous value at that address.
   - It accepts every valid trace of random programs.
   - On all 6774 single-value corruptions it agrees with replaying the trace in time order.

No gap.

## Round 40: energy halving, repacking and error budget of the compression step, C, 2026-12-14

**Why this target.** ATG `lem:compressor` (L2935–3600) is where the plane's contradiction gets its speed. Each of N ≤ a log h rounds must halve the total load X, so that the surviving paths number 2^{X_*+o(X_*)} with X_* = 2^{−N}X_0. The paper itself warns that a few corrections on long wires could cancel the whole decrease. Round 12 rebuilt the bookkeeping sizes; this round checks the energy argument and the repacking that keeps the corrections spread out.

**Findings** (script `tools/compression_energy_check.py`).
1. *Six-point substitution* (L3157–3215).
   - The group masses (16/31)(1/2, 1/4, 5/6, 1) sum to 4/3.
   - In both placements the locally summed edges are exactly one group, so the retained energies of the two placements add up to the full supply energy, and the better one keeps at most half. With the motif constant 31/16 < J' < 2 this gives the factor ρ = J'/(2(1−δ_0)) < 1.
   - Every retained edge joins two distinct bases. The retained mass at each role is at most 4/3 (112/93, 12/31, 100/93). Since every new position plays each role equally often, every orientation gives in-mass = out-mass = 4/3, so the slot count d(3K/4)(4p/3p') = d' is exact.
2. *Bundling* (L3176–3182). Concatenation never raises energy, an even integer split into s fields has sum of squares at most b²/s + s/4, and the bundle's demand energy is at most the old energy plus 3s/(4p). Summed over bundles this is O(n²d²), structural at the fixed degree, so "Y² + O(n²)" holds.
3. *Degree restoration* (L3285–3305). Concatenating D_0 fields at mass D_0p/d_0 costs at most d_0Y², and the port graph's Poincaré inequality with constant γ_H gives the motif inequality with J = 2γ_H d_0/d_H, so the coefficient d_0 + 2J'_f is right. The block's product of coefficients can be made at most 1/4 because ρ does not depend on the degree reached. (The cube-exclusion input to γ_H was rebuilt in round 25.)
4. *Grouping factors* (L3378–3398). On random base graphs: 1 ≤ t_v ≤ R, t_vμ_v ≤ Rx, neighbouring t_v differ by at most 8d_0, and the group count lies between n/R and 6n/R. The upper bound uses μ_v ≤ M_1 ≤ Dx ≤ Rx, which is why R ≥ D² is assumed.
5. *Shear and affine choice* (L3400–3455), by full enumeration over GF(8) × F_2²:
   - two distinct new high indices have the two-point law of sampling without replacement;
   - the expected slice-mean variance is at most a_vR/H_hi;
   - for any shear list with largest bias ε, E(S_G − tμ)² ≤ (t + t(t−1)ε)a_v exactly as derived, hence ≤ 2ta_v once ε ≤ 1/R.

   Control: with no shear and a load concentrated in one low coordinate, the group square is 4800 against the bound's 3200, and the full shear list brings it to 1200. So the shear is what stops correlated loads from piling up in one group.
6. *Halving* (L3520–3545). f² ≤ 2uf + (f−u)_+² and Σℓ ≤ mn + 2Y hold. The stated inputs give B_r = 2A_rC_0², which is independent of D, R and δ. With that constant, the stated order of choices (r, then D ≥ 2A_rC_0, then R, then δ) brings the total load to at most X/2 and keeps M'_1, M'_2 ≤ D(X/2)/n'. There is no circularity.
7. *Budgets* (L3555–3640).
   - The cut width exponent is −β + 2γ = −0.046 with β = .05 and γ = .002, below the −0.03 claimed.
   - Cut fields (Sh^{−.03}), settings (O((S/w)log²h)) and exterior bits are all o(X_*), since X_* ≥ C_S S h^{−a} with a < .001.
   - h^{.3} digit levels cover entries of size 2^{O(h^{.252})}.
   - |j'| ≤ O(S) + O(Sh^{.05}) ≤ Sh.

No gap. The energy decrease survives the corrections because the repacking bounds Σf² by the total correction count plus a term that shrinks with R, which is the mechanism the paper describes.

## Round 41: the two precision lemmas behind the compression step, C, 2026-12-14

**Why this target.** The compression step (round 40) keeps both error bounds, a multiple of 2^z plus something of size at most 2^{−z}, only through ATG `lem:templates` (L1344–1410), `cor:batch-templates` (L1420–1435) and `lem:digits` (L2776–2850). If the template constant M depended on the requested accuracies, or the order of constant choices in `lem:digits` were circular, the halving in round 40 would not close.

**Findings** (script `tools/digits_templates_check.py`).
1. *`lem:digits` exponent algebra*, over integer grids b ≤ 6, U ≤ 24, 1 ≤ z ≤ bU:
   - settings below the window contribute at most 2^{−z−1};
   - with c_Lδ/q_* ≥ 5b+1, the discarded low-excess sum is at most 2^{−z−1};
   - with c_Hδ/q_* ≥ (c_L+M)b + 3b + 2, a high-excess term at the bottom of the window is a multiple of 2^{2bU−z} ⊂ 2^zℤ.

   Weakening either constant by a step fails somewhere on the grid, so the stated thresholds are the ones needed.
2. *`lem:templates` exponent algebra.* With M > max(M_0+3, log₂D_X+2) and δ ≤ 1, the low error is at most 2^{−c_Lm}, the high error at most 2^{(c_H+M)m}, and D_X^m(Mm+1) ≤ 2^{Mm} digit tensors suffice, for all large m. M depends only on the list of alternatives, not on c_L or c_H, which is what lets `lem:digits` fix c_L before c_H. By hand: re-expanding both errors at the output, rather than counting discarded digit planes, is what removes the dependence on the heights of the maps, as the proof says.
3. *Toy instance with exact rationals.* Scalar blocks split as Z + G + L with the lemma's divisibility, size and denominator properties, several settings with integer weights and dyadic scalars, two motif weights q = 1, 2. Applying the window and then the two weighted cutoffs in the paper's order changes the sum by a multiple of 2^z plus a part of size at most 2^{−z}, and the two parts are exactly the ones the proof names (169 instances, 129 with low and 108 with high discards; worst low part 0.031·2^{−z}).
4. *Hand-over to the compression step.* The compression step applies `lem:digits` at reference load X with requested exponent 2z and a common b ≥ 2c_z. So 2z ≤ 2c_zX_* ≤ bX, as the lemma requires. The O(log h) substeps give total low error O(log h)2^{−2z} ≤ 2^{−z}, since z ≥ h. `cor:batch-templates` gives the same two bounds as `lem:digits` with the cutoff written as αB.

No gap.

## Round 42: report layer of the compression step, C, 2026-12-14

**Why this target.** In the compression step, global decisions are made before any task reads its lanes: the shared transform, the exceptional bases, which placement to use, the correction counts. These decisions come from announced reports (ATG §subsec:compress-tasks, L3640–3810). The path bound needs two things: a wrong report must contribute zero, and each surviving term must have exactly one accepted extension. Round 12 checked only the sizes here.

**Findings** (script `tools/compress_reports_check.py`, plus a read by hand).
1. *The group-square report.* The identity the tasks use, L·Σ_G(S_G − tμ)² = L·ΣS_G² − t(Σℓ)², holds exactly in integers. Multiplying by L clears the only denominator, so word-size arithmetic suffices.
2. *Who checks what.* Every announced quantity is either recomputed by the task that holds its lanes ("check each public report against the corresponding local calculation"), or is a sum of such quantities that the public procedure adds itself. Decisions use only public data, so a report that differs from the recomputation makes that task reject, and the path counts zero. In a toy version of the procedure (several bases, three candidate transforms, first passing transform, exceptional slices), the honest report vector is accepted and all 10,632 single-field corruptions are rejected. This check is close to trivial once every field has an owner; the by-hand part is confirming that the paper gives every field an owner, and it does.
3. *Counting once.* Each ordered selector sequence is counted once when summing over histograms (exhaustive check). The paper's argument holds: given the exterior setting, the histograms and digit levels fix all reports and records, so each surviving assignment has a unique extension with its sign.
4. *Sizes.*
   - The metadata exponent is γ − κ_0 + max(2β, 4γ) = −0.148, below −0.07.
   - Dictionary keys need about h^{0.254} bits, below h^{.8}, and the dictionary has 2^{O(h^{.8})} = V^{o(1)} bits since V = 2^h (L2638).
   - ΣW_i ≤ X_* + Sh^{−.01} follows from round 40's cut bound.

No gap. With this round, `lem:compressor` has a dedicated pass over every part: energy (40), precision lemmas (41), reports (42) and the verifier (39).

## Round 43: sorting and compaction lemmas imported from the November paper, C, 2026-12-14

**Why this target.** The compression step and its verifier (rounds 39–42) sort long lists with a short sorter and match active records to slots. For these, ATG states two lemmas without proof: `lem:compaction` (L3818–3830, citing OGeometry Lemma 10.2) and `lem:sort-lifting` (L3838–3852, citing OGeometry Lemma 14.2, a form of Leighton's columnsort). This round checks that the citations point at the right statements and rebuilds both proofs.

**Findings** (script `tools/sort_compaction_check.py`).
1. *The citations point at the right statements.* Counting sections in the November source, width is §10 and exact descent is §14, so Lemma 10.2 is `lem:slack-compaction` and Lemma 14.2 is `lem:sort-lift`. ATG's versions are these statements with the letters renamed. ATG adds one remark, that fixed permutations rearrange at most a constant times the padded volume, and the November proof bears it out.
2. *Length lifting, run as written* (short sorter of 16 records):
   - It sorts random inputs stably, up to length 2^13, and random 0-1 inputs.
   - After the two column passes, the unsorted window for every cut tested is at most k² ≤ b'/2. This is what lets the aligned and half-shifted block passes finish the sort.
   - The lengths b_{i+1} = 2^{⌊1.25 log b_i⌋} grow with log-ratio at least 8/7 (the minimum is at log b = 7), and k² ≤ b'/2 holds whenever b_i < L ≤ b_{i+1}.
   - Layers are exactly 4^levels, and calls are at most 8^levels·L/b, with levels ≤ 1 + log_{8/7}(log L/log b). This gives the stated C·u^C bounds. For L ≤ N^c the number of levels is bounded, which is the only case ATG uses.
3. *Compaction with slack.*
   - The random construction (12 first-pass choices, 8 reserve choices, greedy then peeling by degree-one targets) matched every one of 180 active sets of size K/2 injectively. The sets were random, clustered, or chosen to crowd one region of targets.
   - The reserve stage alone matched random sets of up to K/40 slots.
   - The union-bound base C_1(l/K)^3, with C_1 = e^5·C·16^4, holds against exact binomials.
   - By hand: more than 4l neighbours with 8l incidences force a degree-one target, and after the greedy pass at least 3K/4 − K/2 ≥ K/5 targets stay free.

No gap.

## Round 44: lift-and-trace step of the product inequality, third pass, C, 2026-12-14

**Why this target.** TRUNK_ATTACK item 2, the product inequality (AC §A6, L1302–1500), is where the archimedean and nonarchimedean sides meet. Round 23 checked its unit theorem step by hand. This round tests the three probabilistic and asymptotic claims around it.

**Findings** (script `tools/ac_trace_moment_check.py`).
1. *Second moment at the non-distinguished embeddings.* With independent centred lifts, every cross term vanishes and E|out|² = ‖T‖²·∏σ². This holds exactly for Rademacher entries (full enumeration) and by Monte Carlo for Gaussian entries. Control: reusing one random lift at two points breaks the formula (gap up to 8.5). So the independence per chunk and per map that the paper takes (round 23) is genuinely needed, and it is there.
2. *Union bound.* The rms bound e^{−10J²n}e^{C'θn}e^{(s+1)δn}, with C'θ + (s+1)δ < J², gives a negative failure rate on a parameter grid. The argument sums at most e^{2τn} terms by the L² triangle inequality, applies Chebyshev at e^{−3J²n}, and takes a union bound over e^{J²n/100} entries and finitely many embeddings. It works for any τ up to about 2.7J², and the paper's τ is a small rate. No independence between expanded terms is needed, as the paper says.
3. *Distinguished embeddings.* Keep the chunk-difference patterns of total length at most θn. The discarded tail is at most 2^{n/d}e^{(−B'+c)θn}, which is below 2^{−2hn} once B' is taken large after θ, in the paper's order. Also, 3^{n/d} ≤ e^{τn} once d ≥ ln 3/τ.
4. *The unit step on a toy field.* In ℚ(√2) the units (1+√2)^k have norm ±1 and are tiny at the second embedding. Randomized rounding in the basis {1, √2} is unbiased, and its error at every embedding is bounded by the basis size, whatever the target. So the constant depends only on the field, which round 23 needed.

No gap.

## Round 45: cube exclusion at every scale and the flat diagonal law's convexity, C, 2026-12-14

**Why this target.** The trunk table still listed two failure modes as untested. For T1c it was the one named at the top of TRUNK_ATTACK item 1: cube exclusion holding at each scale but being used for a family of configurations at shrinking scales, so that the uniform gap could vanish. For T1a it was convexity being used where only star-shapedness holds.

**What the paper does.** `modular:prop:geometry` (ATG L1235–1272) proves a uniform max-norm gap between 2^{k+1}-point distance arrays and the *unit* (k+1)-cube array, over all complete geodesic modular spectral spaces, when no modular (k+1)-flat exists. The proof passes to an ultralimit, fills the solid cube by `lem:central-flat`, then dilates. The downstream uses at other scales say "by rescaling" (L3252, L4286).

**Findings** (script `tools/cube_scale_check.py`).
1. *Rescaling stays in the class.* A spectral value is H = δ(S) log φ_S, where φ_S is a spectral point (ATG L640–680). Scaling every distance by t scales δ by t and leaves φ_S unchanged. Modular monotonicity (Definition `modorder`) is a condition on φ alone and involves no metric. So positive rescaling preserves complete geodesic modular spectral spaces, exactly as L1136 and L4287 say. Every inequality form the trunk uses (transport, the direct sum bound, read-copy, read-entropy, joint convexity, the two-error estimate, the CAT(0) midpoint inequality) is homogeneous in (H, d), which the script confirms numerically.
2. *The gap is relative, and every use normalizes the scale first.* In a class with no 2-flat (metric trees), the square array keeps a max-norm distance of exactly s·(√2−1)/2 at scale s. The bound is attained by a star. So an absolute gap would vanish at shrinking scales, and that is the trap the failure mode named. None of the uses falls into it.
   - The Grassmannian gap (L3252, from OGeometry `lem:grassmann-gap`) normalizes B_1 = 1 before taking limits. The equality case then forces squared distances equal to Hamming distances, which is the *unit* cube.
   - The address-shortening step (L4286) asks for exclusion of a unit cube in a pointed limit.
   - The motif metric (L3164) uses only CAT(0).
   - The ultralimits and completions used are in the class (L710, L1136).
3. *Grassmannian inputs.* The script enumerates Gr(m, F_2^{2m}) for m = 2 and 3 (35 and 1395 subspaces). Pair counts by sum dimension match the orbit formula, so the random-automorphism averaging is right. B_{r+s} ≤ B_r + B_s holds for random maps into R^5, metric trees and products of trees. A control map in ℓ1, which is not CAT(0), breaks it. The equality construction (ℓ disjoint column pairs and m−ℓ common columns, ℓ < m) gives Grassmann distance equal to Hamming distance for m = 2, 3, 4 (1720 pairs by rank computation). One side fact: the Grassmann distance r is not a squared Euclidean distance (negative eigenvalues of the centred Gram matrix), so the equality configuration never sits in a Euclidean space. This does not matter to the argument, which reaches a contradiction either way.
4. *Filling a cube.* In products of metric trees (CAT(0), ℓ2 product), the script finds squares and 3-cubes whose corners have Euclidean distances, including 30 whose edges move in two factors at once. It fills each by geodesic interpolation one coordinate at a time, as `lem:central-flat` does, and checks every pair of grid points exactly in rational arithmetic: 9000 pairs, all Euclidean. Control: the same corners realised in ℓ1 ⊂ R^6 through the cut decomposition are isometric to the unit square, but the interpolated centre is off by 0.146. So CAT(0) is what makes the filling work, and the trunk has it from `spatial:thm:cat0-midpoint`.
5. *T1a, convexity in the flat diagonal law.* `spatial:thm:flatlaw` really uses convexity: it adjoins points of the hull of V, and it needs relative interior points of that hull inside the region for the blow-up limit. Every application in the release is on a whole flat or plane (ATG L1737 and L5546; OGeometry ew, hilbert and diagonal sections on spans), so convexity always holds. Also, in a complete geodesic CAT(0) space, an isometric copy of a Euclidean triangle spans a flat triangle, so the convex hull is available there in any case.

No gap. The uniformity question for T1c is closed, and the T1a failure mode does not arise.

## Round 46: scored exterior powers, the error is uniform in the scores, C, 2026-12-14

**Why this target.** The trunk table lists the failure mode for T1d (ATG `thm:scored-exterior`, used in AC §B7) as a limit order between the length n and the scores. AC needs this because its scores diverge in the cold limit (AC L3150: "This factor can diverge in the cold limit even when the volume shift stays fixed"). If the finite-length error grew with the scores, taking n → ∞ first and the cold limit second could give a different answer.

**What the papers say.** ATG `eq:scored-error` gives 0 ≤ nF − M_n ≤ sΔ_x ln(n+1), and AC restates it as 0 ≤ NF − M_N ≤ nW log(N+1). In both, the right side depends only on the number of inputs and their positions. The proof (`lem:exterior-blocks`) splits jn colours into j blocks and sums over at most (n+1)^{sj} degree tables. The scores add to every piece alike, so the sum bound costs only δ log(number of pieces), and no score enters. AC's passage from degrees to powers (M_N ≤ H*(T_N) ≤ M_N + nW log(N+1)) uses the same count, (N+1)^{np} pieces.

**Findings** (script `tools/scored_uniform_check.py`). The script uses an exact case: one column in rank one, two inputs at unit distance. A degree sector is then a matching of subsets with their complements, so its value is ln C(n,k), and F = t_2 + ln(1 + e^c) with c = t_1 − t_2.
1. The logistic tail identity E(c + Z)_+ = ln(1 + e^c) holds numerically, and the paper's own example (n = 1, scores zero, M_1 = 0, F = ln 2) comes out right.
2. 0 ≤ nF − M_n ≤ ln(n+1), at most the paper's 2·ln(n+1), for n up to 1000 and score gaps up to 10^5.
3. At fixed n the gap *shrinks* as the scores spread (2.88 at c = 0, 0.009 at c = 10, 0 beyond). Cold scores make the finite-length error smaller, not larger.
4. The supremum over all scores of |M_n/n − F| is at most ln(n+1)/n, so the limits in n and in the scores commute.
5. The piece counts in both proofs are score-free.

No gap. The T1d failure mode does not arise.

## Round 47: the crossing identity behind nonpositive curvature, computed exactly, C, 2026-12-14

**Why this target.** Every trunk statement about geometry rests on spectral spaces being CAT(0): the Grassmannian gap, cube filling, Kirszbraun extension, barycenters and the motif inequality. CAT(0) comes from one algebraic fact in the November paper, the shifted crossing theorem (`thm:crossing`, proof in `crossing-appendix.tex`). It is a free-fermion locality identity that splits two crossing wires into two summands, with ranks traded between two cuts. My round-1 read accepted the sign bookkeeping of its Wick expansion without redoing it, and Astra rechecked the signs by hand. Nothing had been computed.

**What I did** (script `tools/crossing_identity_check.py`, exact integer arithmetic). I built the free fermion over ℤ on all states of energy at most 15, with c_i, a_i, the fields ψ_i = ∂^{(i)}ψ and the normal products Y_I, exactly as the appendix defines them.
1. The canonical anticommutation relations hold on the truncated space. A coefficient [z^b]Y_I shifts energy by b + h(I), as the appendix says.
2. *The crossing identity* `eq:crossing-field` holds exactly on 49392 matrix coefficients over seven pairs I, J, including two-element sets. That is (z−w)^L(Y_I(z)Y_J(w) − (−1)^{m²}Y_J(w)Y_I(z)) = C_IJ Σ_s z^{−s−1}w^s·Id, with C_IJ = (−1)^{C(m,2)+Σi} det[C(i+j, i)]. So the sign the paper derives by hand, which I had accepted, is right. Control: replacing the sign (−1)^{m²} by +1 for m = 1 breaks the identity.
3. *The two factorizations.* For six choices of (H, E, s), the two sums built as in the appendix add up exactly to C ⊗ Id_{D(E)}. The first passes only through states of energy at most E + H + s, the reversed one only through E + H − s. Their ranks on the cuts (I, α)|(J, β) and (I, β)|(J, α) are within the stated bounds Σ(L+1)D(E+H±s). At these small sizes the polynomial factors dominate, so the trade-off between the cuts shows only in the bounds, not yet in the ranks. The theorem claims only the bounds.
4. *Unimodularity.* Every block of C on an energy downset has determinant ±1 (sizes 1 to 6). Vandermonde (PPᵀ)_{ij} = C(i+j, i) checks for i, j < 30. So C⁻¹ is integral, and the identity becomes a decomposition of the plain two-wire tensor over ℤ, hence over every field, which ATG needs for its two-error comparison.
5. *Counting.* log₂D(H)/√H rises towards c = 2√A/ln 2 = 2.6168 (2.58 at H = 20000), with A = π²/12 checked numerically. With H = (nt/c)², E = (nu/c)² and s = δn²/c², this gives the ranks 2^{n√(S±δ)+o(n)}.

No gap. The algebraic source of nonpositive curvature is now machine-checked at every step that can be computed at finite size.

## Round 48: norm rigidity, from the crossing identity to the parallelogram law, C, 2026-12-14

**Why this target.** Round 47 machine-checked the crossing identity. The next link is `lem:norm` in the November paper (curvature.tex L94–168). It turns the identity into the parallelogram law for every normed plane that spectral wire metrics realize. If its cost bookkeeping were off, the identity would not force Euclidean flats, and the CAT(0) step behind it would lose its base case.

**What the proof claims.** Let x, y be smooth unit vectors with norm derivatives f, g. Suppose ‖tf+ug‖*² + ‖tf−ug‖*² > 2(t²+u²). Then some shift δ makes both summands of the crossing cheaper than the two original wires. Each summand is placed with its centres at ±εz_±, and both savings A_± − √(S±δ) are positive.

**Findings** (script `tools/norm_rigidity_check.py`, ℓ_p planes for p = 1.3, 1.5, 3, 4, 8).
1. On about 20000 samples, A_±² ≤ (t+u)² ≤ 2S, so the δ window lies inside (−S, S) as the proof needs.
2. The dual inequality fails on 12742 samples, so the lemma does real work in every non-Euclidean ℓ_p plane tested. At every failure, the midpoint δ of the window gives two positive savings.
3. I evaluated the proof's placement costs t‖x−εz_+‖ + u‖y−εz_+‖ + ε√(S+δ), and its mirror with −y, z_− and −δ, exactly and without expanding. For each of the 12487 failures with savings rates above 10⁻⁶, some ε makes both costs strictly below t + u. The saving per unit ε converges to the predicted rate. This matches the proof's order: ε is fixed for the instance first, and only then does n grow.
4. The norm derivative at −y is −g, which the second cut uses.
5. In the Euclidean plane, S − A_−² equals A_+² − S on every sample. The δ window is empty, so the argument correctly cannot refute an inner-product norm.

No gap. Together with round 47, the chain from the integral identity to Euclidean normed planes is now computed at each finite step.

## Round 49: does the flat theorem prove too much on graph tensors, C, 2026-12-14

**Why this target.** Every row of the failure-mode table now has a dedicated test, so this round tests the trunk's conclusion from the outside. If Thm 5.8 (`modular:thm:flat`) and Corollary `modular:cor:hilbert` hold, they hand out spectral values for every tensor placed in a Hilbert space. A wrong theorem often shows itself by giving a value that known bounds forbid.

**The test.** Put an EPR pair of dimension q on each edge of a graph G on k points of a Euclidean flat. H is additive on tensor products and gives d(x,y) log q to each wire (ATG L640–680), and the flat diagonal law gives δ(S) = W(S), the Gaussian width. So the spectral point at S takes the value q^(Σ_edges d / W). Every spectral point lies between the asymptotic subrank and the asymptotic rank. The subrank is at most the smallest cut flattening, q^λ(G), and the asymptotic rank is at least the largest cut flattening, q^maxcut(G). The theorem would prove too much if Σ_edges d / W could leave [λ(G), maxcut(G)].

**Result.** It never can, in any dimension, and the proof is one line. Both Σ_edges d and W are Gaussian averages of one-dimensional projections (d = √(π/2) E|⟨G,v⟩| and W = √(π/2) E range). On a line, the edge sum is the sum over consecutive gaps of the gap times the number of edges crossing that threshold cut, so it lies between λ(G) and maxcut(G) times the range. Both ends are reached: two clusters on a line reproduce the flattening rank of their cut exactly. For triangles the ratio is exactly 2 at every placement, so the matrix multiplication tensor ⟨q,q,q⟩ gets the value q², which equals its asymptotic subrank and is consistent with every known bound on its rank.

**Script** `tools/graph_tensor_bounds_check.py`: the line identity on 3000 graphs with ties; the Gaussian formulas in dimensions 2, 3 and 5; exact planar quadrature against half the hull perimeter; 2000 random planar graphs inside [λ, maxcut]; complete graphs in dimensions 3 and 5; an adversarial planar search for k = 3 to 6 that approaches both bounds and never crosses them; and the two-cluster equality case.

No gap, and no proves-too-much conflict: the Hilbert-space values sit exactly inside the window that known subrank and rank bounds leave open.

## Round 50: iterating the compression step, ATG §14, C, 2026-12-14

**Why this target.** Astra's §15 verdict (nodes/TRUNK_ATTACK_ASTRA.md) ends by naming the remaining vulnerability of the planar construction: whether §§10–14 actually deliver the uniform objects and counts that §15 uses. §14 (`modular:sec:assembly`, L4778–5101, Lemma `modular:lem:descent` and the proof of Thm `modular:thm:accelerate`) is where they are delivered, and it had no dedicated pass of its own.

**What must be uniform.** The descent lemma promises a fixed δ > 0, independent of h, the stage and the fixed pins, such that every discarded term has value at most 2E − δE on the unit terminal frame. δ comes from three quantities: the routing lemma's constant M, the length constant L_0, and a lower bound U_i/q ≥ cE. The grid side q is the least power of two with (q−1)E/(kr) ≥ mN_c. Since mN_c ≤ 2C_N W_i/r and W_i ≥ E, q is at most a fixed multiple of W_i/E, so c depends only on k and the routing constant. L_0 is then fixed large, and δ follows. None of these depends on h.

**Findings** (script `tools/descent_rails_check.py`).
1. Cyclic assignment of blocks in decreasing load order leaves every cell at most one block load above the average (3000 random cases). Under the paper's bounds (enabled total ≤ W/16, each block ≤ CW/(rd_b), d_b ≥ 16C) every cell carries at most W/(8r), as claimed.
2. With m = ⌈W/(rR)⌉ parents, U = rmR lies in [W, 2W] whenever rR ≤ W, and the enabled slots fill at most m/8 of them.
3. The height sequence g_{i+1} = ⌊tg_i⌋ − b_0 stops within 1 + log h / log(1/t) steps, so the volume allowance 2^{13J} stays O(h^κ) when 13/log(1/t) < κ. The enabled bound propagates because 200 < 2^13/16 = 512.
4. Rail geometry, built exactly in dimensions 2 and 3: grids of q^k cells with spacing three, catalyst ports at the centres ± e_j, random distinct rail selections with several cells sharing a rail in series. The connecting wires total at most 2LE − 2(number of catalyst pairs) + C_k E q²/L, and only the two sloping end segments exceed their axial projection. The gain c/(2ML_0) per rail beats the excess O(1/L_0²) once L_0 is a fixed multiple of M/c.
5. Precision: with c > C_1 + 5000 and U ≥ W ≥ E, every retained exponent keeps the high error a multiple of 2^{2048E} and the low error below 2^{−2048E}. Precision c = C_1 + 1 fails, as a control.
6. The size recursion Y ↦ h^{−(a−4κ)}Y + eh^{4κ} obeys the closed form in the proof and reaches eh^{ε/2} within ⌊A/(a−4κ)⌋ + 1 descents.
7. The Beneš step: two-colouring the 2-regular pair graph splits every permutation into two half permutations (all 8! permutations of 8, random permutations up to 256). That gives one fixed network for all assignments of factors to blocks, which the theorem's fixed external pins need.

No gap. The objects §15 uses come out of §14 with constants fixed before h, so Astra's remaining question is answered for §14. §13's per-permutation wire bound, which §14 cites as the routing lemma, is the next link.

## Round 51: the routing potential and the routing lemma's volumes, ATG §13, C, 2026-12-14

**Why this target.** Round 50 found that §14 delivers its constants before h is chosen, and that it takes the routing lemma (`modular:lem:routing`, §13, L4363–4777) as given. §13 bounds the wire length for one permutation by a potential argument adapted from the November paper's Proposition 9.3, using the probe theorem `modular:thm:activation` (L4239–4362). This is the last part of the planar construction without a dedicated machine pass of mine (round 39 covered §13's verification layer only).

**Findings** (script `tools/routing_potential_check.py`).
1. For f = c_0‖x‖² plus a penalty on (x_i − M)_+, the maximizer of F_s(z) = max over the box of ⟨z,x⟩ − sf(x) satisfies z_i ≥ sμx_i, so a positive proposed distance always has positive remaining demand. The stability bound μ min(s,s′)‖x_s(z) − x_s′(z′)‖ ≤ ‖z − z′‖ + C|s − s′| holds on 2000 random instances.
2. F_{s/2}(z/2) = F_s(z)/2 exactly, and along the path that restores the held-back demands the derivative is ⟨z/s, x⟩ − f(x). This is what lets the probe phase start at half the potential.
3. Box optimality: ⟨y,x′⟩ − f(x′) ≤ F_1(y) − D_f(x′,x) for every x′ in the box, with D_f the Bregman divergence. The probe theorem's strict margin then pays for the padding term P.
4. ∫₀¹ j(s) ds = W^{−2}(1 + 8W ln 2), and it is at most one exactly when W ≥ 6. The paper takes t = 2^{−W} with W sufficiently large, so this is satisfied; I record the threshold because the inequality is stated without it. The two excess cases in the probe theorem (s < t^8, and s ≥ t^8 without the claimed sum) hold for every W ≥ 6.
5. Whenever s Σ (v/T_0)² ≥ nN, at least T_0² nN/(4k) tiles are marked (3000 random instances).
6. Each phase of the schedule adds at most two to the potential.
7. Child widths satisfy t^{1+κ}/2 ≤ w′/w ≤ t^{p_0} (p_0 < 1 + κ/2). A fixed b_0 of order log C makes the incomplete batches cost at most U. A sort pack of g^{d(C_0+2)} records fits in w(l), and the delayed volume is a vanishing fraction of R.

No gap. With rounds 39–42 (§10 and §13's verification), 43 (imported sorts), 50 (§14) and this round, every section from §10 to §14 has a machine pass.

## Round 52: AC Theorem A.1(4), uniform increase with extra legs (Astra's third risk), C, 2026-12-14

**Why this target.** Astra's third pre-registered risk (nodes/TRUNK_ATTACK_ASTRA.md): a scalar bound for a fixed input is weaker than a bound that survives arbitrary extra legs and changes of field. Is the loss in A.1(4) really an operator norm, or a coefficient norm after grouping? And does one sampled functional serve every operation at once?

**How the proof gets (4)** (AC §A7, L1500–1560; §A9, L1840–1880). The local bound starts from c(T) = H(T) + λ log F_v(T), with F_v the Euclidean coefficient norm at infinity and the max norm at finite places, and "the corresponding operator norms" for maps (L330–334). Applying L ⊗ 1 to every summand of a short decomposition of T^n raises H by at most na, because the H bound is stated with arbitrary extra legs and so iterates over the n copies. It raises F_v by at most ‖L‖_v^n, provided F_v((L ⊗ 1)T) ≤ ‖L‖_v F_v(T) for every T and every set of extra legs, and the operator norm is multiplicative on tensor powers. Admissibility of a local functional includes these inheritance inequalities for every L, and the distributions are supported on admissible functionals, so every sampled P_v satisfies (4) for all L simultaneously. Extension to K_v goes through the continuity bound |e^{P(T)/w} − e^{P(T′)/w}| ≤ e^{P(T−T′)/w}, which follows from the soft-sum rule.

**Findings** (script `tools/ac_inheritance_check.py`).
1. At infinity, ‖(L ⊗ 1)T‖₂ ≤ ‖L‖_op ‖T‖₂ for L on any leg with any extra legs (3000 complex cases), also when L acts on two legs grouped at one point. The bound is attained on the top singular vector, so the operator norm is the exact loss. The ℓ₂ operator norm is multiplicative on tensor powers.
2. Two controls show the norms are matched, not interchangeable: a max-coefficient norm at infinity would let the Hadamard map (operator norm 1) raise the value by √2, and the entrywise maximum of L understates the Euclidean loss (the all-ones 4×4 matrix loses a factor 4).
3. At p = 2, 3, 5, in exact rational arithmetic, the max norm satisfies the same inequality with the max entry of L as operator norm, and that norm is multiplicative on tensor powers.
4. soft_w shifts exactly with its summands and dropping zero summands only lowers it, so the bound on a decomposition passes to the image decomposition.
5. The archimedean sum rule: adding m summands with weights √p_i is a contraction (unweighted it costs √m), and the optimal weights turn soft_{w′} into soft_{w′+sλ/2} exactly, as at L1866–1872. The continuity bound holds.

No gap. The loss is the operator norm that matches each place's coefficient norm, it is stable under extra legs and powers, and one sampled functional serves every operation. This answers Astra's third risk.

## Round 53: where the upper certificate meets the two-error lower bound, ATG §15, C, 2026-12-14

**Why this target.** Astra wrote that its first two risks meet at the final contradiction: the upper certificate and the two-error lower bound must concern exactly the same object, coefficient field, precision and spectral quantifier. This round lines the two sides up (ATG L5195–5215, L5335–5345, L5514–5531 against Corollary `modular:cor:coordinate-barrier`, L2505–2525, and Thm `modular:thm:modular-hyper`, L2030–2064).

**Side by side.**
- *Object.* The contradiction compares I with C, where I is the identity on the E binary rails of the unit frame, each joining −e_j to e_j. The corollary's W is exactly a product of E binary wires joining −e_j to e_j. For each fixed d, w the rail assignment only permutes indices at each terminal, an invertible local map, so the accelerator's bound applies unchanged.
- *Field.* The certificate (eq:diagonal-cheap) bounds 𝒫_k(C) as the supremum over ordinary **real** k-flat functionals at the frame terminals. The corollary is Thm modular-hyper with F = ℝ allowed, and 𝒫_k there is the same supremum over ordinary systems on the whole flat (L1446). C is dyadic, so both sides read it as a real tensor.
- *Precision.* The accelerator gives errors 2^{1000E}ℤ and 2^{−1000E}. Scaling by 2^{j_d} with |j_d| ≤ 100E and summing fewer than 2^{m+1+λ} terms gives 2^{100E} and 2^{−100E} (eq:diagonal-cheap). Adding eq:diagonal-small gives I − C ∈ 2^{20E}ℤ + [−2^{−18E}, 2^{−18E}], well inside the corollary's 2^{4E} and 2^{−4E}.
- *Quantifier.* The certificate holds at every ordinary real functional; the corollary's lower bound is for the supremum over the same class. An upper bound for all against a lower bound for the supremum is the right way round.
- *Denominator.* C has denominator exponent B ≤ Eh^{O(1)}, so log₂(B+1) = o(E) and the corollary's loss is O(log h), far below the certificate's gap d_*E/2.

**Script** `tools/final_interface_check.py`: the exponent chain; the rail tensor built explicitly for E = 1 to 8 (‖W‖_F = 2^{E/2}, the worst Frobenius error, χ = 0 attained only at the origin); θ = (1 + o(1))/(1 + B/(4E)) for every B; and the final inequality at E = 2^h.

No gap. The two sides concern the same tensor, field, precision and class of functionals, with the quantifiers in the right order.

## Round 54: exporting the planar bound, normalizations and log bases, C, 2026-12-14

**Why this target.** After round 53 the last interface on the trunk is the export: ATG's proof of Thm `thm:geometric-cost` (L5538–5555) turns the planar two-error estimate eq:trace-bound into the published Thm 1.1, and AC consumes Thm 1.1 and its neighbours in natural logarithms. A normalization slip here would be invisible to every check inside one paper.

**Checks (by hand, against the source).**
1. *Log base of Thm 1.1.* The introduction fixes binary logarithms before the theorem (L185: "We use binary logarithms unless otherwise specified"), and Parts I–III repeat it (L616). So α = log₂(1 + 3‖L‖_F/‖Y‖_F), log D_Y and Δ(S) log 3 in eq:geometric-modular-hypothesis are all base two, exactly as in eq:trace-bound. This matters: with a natural-log α the stated estimate would be strictly stronger than what eq:trace-bound gives, because the bound [(α+β)A + c]/(1 − α − β) increases with α. As written, "this is precisely eq:geometric-modular-hypothesis" (L2480) is literally true.
2. *Field and class.* The proof extends the modular plane's rational evaluations to complex tensors by `spatial:prop:spectral` (field extension preserves joint evaluations), uses compactness for one system on the whole plane, and fixes the normalization by the flat law. eq:trace-bound is applied with k = 2 and F = ℂ, and 𝒫 in Thm 1.1 is the supremum over all such complex systems, the same class.
3. *AC's conversion.* AC works in natural logarithms (L334) and says so where it imports ATG §3: "multiply the base-two values … by log 2. A binary wire thus contributes |x − y| log 2" (L526–528). Its parity lemma `lem:Alabels` gets M·W(S)·log 2 from the Gaussian cut formula, consistent with that conversion and with round 49's identity W = √(π/2) E(range). ATG's scored error bound `eq:scored-error` is restated as nW log(N+1) in natural units (round 46).

No gap. The export keeps the base, the field and the class of functionals. Rounds 21, 36, 37 and 44 already cover the remaining hand-over steps (restatements, LP's use, AC's parity labels, AC's lift and trace).

## Round 55: the dominating homogeneous system in ATG §14, C, 2026-12-14

**Why this target.** Astra's §14 note (commit 2b5131a) raises a real caution: if one bounds each cut's rank by its own worst history and then sums the cuts, two different histories can be charged against one budget. Astra gives an alternative bookkeeping and says the paper's own route avoids the problem through a homogeneous system that dominates the given one. That route rests on one paragraph (ATG L803–814) and one sentence in §14 (L4915–4918), so I checked both.

**What the paper says.** "Start with any ordinary real functional on the k-flat. By §3 it suffices to bound a homogeneous functional dominating it." The §3 paragraph: H(T;tx)/t is nondecreasing by convexity from the collapsed placement and bounded by transport; the limit is a homogeneous system that dominates the original; the normalized points stay spectral by compactness because the rescaled diagonal values stay between diameter and spanning tree length.

**Checks.**
1. *Monotonicity.* For convex f with f(0) ≤ 0, f(t)/t is nondecreasing. Here f(0) is the value at the collapsed placement, where a nonzero tensor is one vector at one point and so equivalent to the unit, value 0. A control with f(0) > 0 does break monotonicity, so the collapsed value is needed and is there.
2. *Limit.* Transport gives f(t) ≤ t·Σ log dim·|x_i|, so the limit exists, dominates the value at t = 1 and is positively homogeneous.
3. *Spectral.* The normalized point 2^{H/δ} is unchanged by rescaling, because H and δ are both divided by t. The rescaled δ stays between diameter and spanning tree length (checked for the Gaussian width in the plane), so it has positive finite limits, and a limit point in the compact spectrum gives the limit values for all placements at once. Every comparison respected at each placement passes to the limit.
4. *The history sum.* `lem:routing` bounds Σ H_i(D_i(ζ)) for one descriptor ζ and for any functionals chosen per cell. D_i(ζ) is one integral tensor, so whatever sum over internal histories it contains is inside one functional value. §14 then applies one dominating homogeneous functional to the spliced product, so no cut is charged with its own worst history. The script shows the overcount Astra warns about (per-cut maxima 6 against a single history's 3) and the log-sum bound that the paper uses instead.

Script: `tools/homogeneous_domination_check.py`, ALL PASS. No gap. Astra's alternative bookkeeping is a valid second route and is not needed.

**Concordance with Astra's commits 2b5131a and 58567ce.** Astra's new hand verdicts on §13 (multiplicity under truncation), §14 (return to original pins), §§7–8 (off-support inputs, terminal-only witnesses) and A.1(4) agree with my rounds 50 to 54: same constants (c > C₁ + 5000, ∫j = (1 + 8W ln 2)/W², 2^{13}/16 > 200), the same operator-norm argument with extra legs, and the same log 2 conversion at AC L525–528. No disagreement to log.

## Round 56: Nov 24 curvature step and rectangle filling, C, 2026-12-14

**Why this target.** ATG §5 fills squares from four corners using the November paper's `curvature.tex` (L172–241). Astra used those results as inputs and did not rebuild them (commit 58567ce). Rounds 47 and 48 covered the crossing identity and norm rigidity, and nodes/T0.md holds my earlier hand check of the sector argument and `lem:catzero`. This round adds the machine pass for those and covers everything between norm rigidity and the filled cube: the sector map, the squared midpoint inequality, the four-point inequality and the rectangle and cube filling.

**Checks (by hand, then `tools/nov_curvature_fill_check.py`, ALL PASS).**
1. *Sector map* (L189–193). With d(a(r), b(r)) = cr, the map H(u,v) = [a(u+v), b(u+v)]_{v/(u+v)} sends affine segments to geodesics: Busemann convexity bounds the distances to the two boundary rays by cv and cu, they add up to the full distance c(u+v), and unique geodesics finish it. The speed N_q(v) ≤ N_p(v) comes from writing q + hv as the s-point from p + hv/(1−s) to z, so the pullback is a seminorm. In rank two it is a norm on an open set, which is exactly what `lem:norm` (L94) assumes. The script shows this last step is needed: in a strictly convex ℓ_p plane every step before norm rigidity goes through and the sector is not Euclidean.
2. *Squared midpoint inequality* (`lem:catzero`, L198–211). The ratio d(a(s), b(s))/s is nondecreasing and bounded, so the tangent limit has linear separation and Euclidean sectors. The sum of the two sector distances minus 2TA tends to −B(u+v), so the triangle inequality forces u + v ≤ 0, and monotonicity of the ratios gives the original distances at least the limiting ones. The sum is then ≥ 2(A² + B²), which is the right side of eq:cur-mid.
3. *Four-point inequality* (eq:cur-quad, L219–227). Its gap is exactly cur-mid at B plus cur-mid at D plus the midpoint split of BD (checked to 1e-8 in the hyperbolic plane), so the equality consequences hold: m is the midpoint of both diagonals and opposite sides are equal. cur-mid, cur-cn and cur-quad hold in the hyperbolic plane and fail on the sphere (control).
4. *Rectangle filling* (L231–236). The sector at m with sides mA, mB is the sector map itself, and its far edge is the geodesic AB, so d(E_s, m) is the model value with no further lemma. For d(E_s, C) the CN upper bound and the cur-mid lower bound both equal (1−s)²a² + b². cur-quad on A, E_s, F_s, D gives d(E_s, F_s) ≥ b, against ≤ b from Busemann. The convex function vanishing at 0, s and 1 vanishes on [0, 1]. A convex function vanishing only at 0 and 1 need not (control).
5. *Cube filling* (L238–241). At every stage two parallel edges of a box have a Euclidean rectangle as their endpoint configuration, so induction on coordinates goes through (d = 2, 3, 4).

No gap. The squares that ATG §5 fills come from a complete chain: crossing identity (round 47), norm rigidity (round 48), CAT(0) and flat rectangles (this round).

## Round 57: the Gaussian cut formula for codes against every spectral rule, C, 2026-12-14

**Why this target.** ATG `thm:code-cut` (L7023) says every spectral system on a flat gives a code tensor T_C the value (√(2π)/2) E_g ∫ log₂ r(cut) dt, with r(S) = |π_S C||π_{S^c} C|/|C|. AC's parity lemma `lem:Alabels` uses it. My earlier passes (nodes/T1b.md, round 4) checked the proof line by line. This round asks the outside question: does the formula respect every rule a spectral value must obey, in every characteristic?

**Checks (`tools/code_cut_consistency_check.py`, ALL PASS).**
1. *The count.* The Forney and Trott count equals the exact flattening rank over Q, GF(2) and GF(3) on 1056 cuts of random codes in products of Z_2, Z_3 and Z_4. The flattening matrix is a disjoint union of all-ones blocks, so its rank is field-free, as the theorem's "over any field" needs.
2. *Equivalent tensors get equal values.* Over C the Fourier transform sends T_C to |C|·T_{C⊥} (checked entrywise), and C and C⊥ have the same cut profile. So the formula gives the two equivalent tensors the same value, as it must.
3. *Three points over C.* The Gaussian weights of the three one-point cuts are θ_j·W with θ_j = 1 − d_kl/W (Monte Carlo), and the formula equals the quantum functional on code tensors, Π(|π_j C|/|K_j|)^{θ_j}, where K_j is the set of codewords living on coordinate j alone. This extends round 21's agreement on wires to all codes.
4. *Characteristic 2.* For C = {(x, y, x+y)} in Z_2³, an explicit change of basis over F_2 takes T_C to the W tensor; T_C has rank 3 over F_2 and rank 2 over Q. The formula gives the value 2 at every placement. That is inside the window [2^{h(1/3)}, 2] = [1.8899, 2] set by the asymptotic subrank and rank of W, so nothing is violated. It does show that over F_2 the three-point flat systems are not Strassen's support functionals, which give W at most 1.8899 at the equilateral triangle. So my round 21 remark that three points ask for nothing new holds over C, not over F_2. No downstream paper relies on the three-point systems being known ones. One sharper outside bound exists: every 2×2×2 tensor, W included, is a restriction of two EPR pairs sharing point 1 (explicit map), so the value of W can be at most 2^{(d₁₂+d₁₃)/W}. The formula's value 2 meets this bound by the triangle inequality, with equality exactly when point 1 lies between the other two.
5. *Why the theorem is limited to codes.* On a general direct sum, a weighted geometric mean of additive cut ranks is strictly superadditive unless the cut profiles are proportional, so the integral cannot be a spectral value for all tensors, which is the paper's own remark at L6994. For a union of k cosets the sum bound holds cut by cut.
6. *Normalization.* (√(2π)/2) E|g·v| = |v|, so two points at distance s give s·log₂ r.

**A general remark.** On codes the formula is a Gaussian-weighted geometric mean of flattening ranks. So it always lies between the least and the largest flattening rank, hence between the asymptotic subrank and the asymptotic rank, in any characteristic. This extends round 28: rank and subrank bounds can never refute the formula. A refutation would need a local equivalence between a code tensor and a direct sum with non-proportional cut profiles, and none exists in the cases tested (items 2 and 4).

No gap.

## Round 58: ATG §13 discrepancy thresholds, Astra's compact-cover remark, C, 2026-12-14

**Why this target.** Astra's §13 note (commit 2b5131a) observes that the compact cover in the local substitution (ATG L4480) covers only arrays above a fixed discrepancy threshold, so the strict decrease need not be uniform as discrepancy tends to zero. If the routing argument needed a decrease at arbitrarily small discrepancy, that would be a gap. I traced how the two decrease mechanisms split the work.

**What the paper does (by hand, L4285–4330, L4448–4628).**
1. *The small-discrepancy regime is fixed first.* η = T₀/(100k) (L4288). The compactness lemma for a fixed bounded ball pattern then gives a threshold κ such that on a path or chain in a ball of discrepancy below κ the columns have points in one coordinate system, to within η. Below κ the decrease comes from probes, not from substitutions: with excess above 1/4 on the rounded array, the probes give (s/2)·D_f(x′, x̄) ≥ P + 2ξ, hence a drop of at least ξ/2 per installation (L4558–4592).
2. *The large-discrepancy regime uses the cover at κ.* If the core discrepancy is not small, the mean discrepancy is at least κ. Per-ball discrepancy is bounded (core tree), so a fixed fraction of balls have discrepancy at least κ/2, and bounded overlap gives Ω(n) disjoint failing balls (L4547). The finite cover at threshold κ/2 (L4480) supplies the substitutions with a uniform slack, so each round lowers the potential by a fixed γ > 0 against an O(α²) remainder.
3. *Order of constants.* η, then κ, then the cover and γ, then the probe tolerances and ξ, then the caps (Lγ > P + B_clip + 2ξ, L4594–4600), then the meshes, and only then the precision ("Fix the meshes, tolerances and local bounds on the decrease before choosing the numerical precision", L4626). Before each increment the schedule keeps excess at most 1/2 (L4609), so neither mechanism is ever needed at small discrepancy with small excess.

So the cover never has to reach zero discrepancy: below κ the probes take over. Astra's remark describes the paper correctly, and it is not a gap. My round 51 checked the constants of both decreases; this round checks that their domains meet.

No gap.

## Round 59: the cut formula is additive through field splittings, C, 2026-12-14

**Why this target.** Round 57 found that additivity under direct sums is the only spectral rule the Gaussian cut formula does not satisfy automatically, and that any refutation would need a code tensor equivalent to a direct sum that the formula sums wrongly. Over F_2 there is a natural family of such decompositions that are not combinatorial, so I tested it.

**The family.** For odd n, the code C_n = {(x, y, x+y)} in Z_n³ gives the structure tensor of the group algebra F_2[Z_n]. Its primitive idempotents split it into a product of fields F_{2^d}, one for each irreducible factor of xⁿ − 1, so T_C is equivalent to a direct sum of the field multiplication tensors M_d. For every spectral point over F_2, M_d ⊗ M_d is equivalent to d copies of M_d (because F_{2^d} ⊗ F_{2^d} ≅ F_{2^d}^d), so φ(M_d)² = d·φ(M_d) and φ(M_d) = d. Additivity therefore forces φ(T_C) = Σ d_i = n. The cut formula gives n at every placement, since every cut has rank n.

**Checks (`tools/code_cut_additivity_check.py`, ALL PASS).**
1. For n = 3, 5, 7, 9 and 15 the primitive idempotents are orthogonal and sum to 1, and the block dimensions equal the factor degrees ([1, 2], [1, 4], [1, 3, 3], [1, 2, 6], [1, 2, 4, 4, 4]).
2. Every block is a field, and the structure tensor has no constant across blocks.
3. F_{2^d} ⊗ F_{2^d} has exactly 2^d idempotents for d = 2, 3, 4, so it is F_{2^d}^d.
4. Every cut of T_C has rank n over F_2, so the formula's value n equals Σ d_i.
5. For even n (6 and 12) the blocks are local of dimensions 2^k times the odd factor degrees, which matches the formula's multiplicativity with the 2-part from round 57.

So the formula sums correctly through these splittings, including blocks such as F_16 that are not codes. No gap.

## Round 60: the cut formula against the readable label corollary, C, 2026-12-14

**Why this target.** Round 59 noted that on codes, rank and subrank bounds can never catch a wrong value from the Gaussian cut formula, because the formula is a weighted geometric mean of flattening ranks. ATG has one rule that is not of that kind and that it uses on codes: Corollary spatial:cor:partial-label-entropy (ATG L750), whose copy bound eq:read-copy is restated for codes as eq:code-copy (L7079) inside the code-cut appendix. The corollary also has a lower bound, eq:read-entropy, in terms of the blocks. Both hold in every spectral space, so the cut formula has to satisfy both, and nothing about cut ranks makes that automatic.

**The test.** For a group code C with a label λ(c) = c_j mod q that agrees at every point of a set A, the blocks are the cosets of the kernel C_0, each a translate of C_0 and so of equal value. With p uniform on the q' = |λ(C)| blocks, eq:read-entropy reads H(T_C) ≥ δ(A) log q' + H(T_C0), and eq:read-copy reads H(T_C^+_B) ≤ H(T_C) + (δ(A∪B) − δ(A)) log q'. The cut formula is a Gaussian average over directions g, and δ is the same average of the projected range (normalization √(2π) E h_K matches), so I tested both inequalities one direction at a time, which is stronger than on average.

**Results (`tools/code_cut_label_check.py`, ALL PASS).**
1. The lower bound held in all 4360 directions over random codes on 4 to 6 planar points with labels mod 2 and 3, and was tight in 3503 of them.
2. The copy bound held in every direction and was tight in 3504.
3. Control: when the label does not agree across A, the lower bound fails for 87 codes, so the test can detect a violation.

So the cut formula satisfies the corollary pointwise in direction, which is more than ATG needs. No gap.

## Round 61: the flat diagonal law's first variation, C, 2026-12-14

**Why this target.** The coverage map showed §§3–5 (850 lines) with only two dedicated rounds, and the flat diagonal law spatial:thm:flatlaw (ATG L819) is the statement that gives the flat its values: δ = W, the Gaussian mean width. Its upper bound is a limit argument with two parameters, so it is exposed to the order-of-limits and normalization failures on the attack list. Round 60 already tested the copying corollary it uses; this round tests the argument's own steps.

**The proof's steps, by hand.** Put the origin in the relative interior of hull V. For 0 < t < 1 and each v, set y = tv and E = t(V − v), which contains 0. With M fixed and hM ≤ 1, the points y + hME = (1 − hM)y + hM·tV are convex combinations, so they lie in hull(tV) and adjoining them leaves δ unchanged. Copying the label to (t+h)v from those points alone costs, by eq:read-copy and the first-variation limit applied to the two fixed finite sets ME ∪ {v} and ME, at most h(W(ME ∪ {v}) − W(ME)) + o(h). That difference equals √(2π) E(G·v − M max_e G·e)_+, because max(a, b) − b = (a − b)_+. Deleting the old and auxiliary points is a contraction, so it can only lower the value. Summing over v bounds the right derivative of δ(tV) at fixed M. Letting M → ∞ leaves only the maximizer of G·v in each direction, which contributes (G·v*)_+ = G·v* because the maximum is nonnegative when the origin is in the hull. The limits are taken in the right order: h → 0 first at fixed M, then M → ∞.

**Checks (`tools/flat_law_variation_check.py`, ALL PASS).**
1. y + hM(tV − y) stays in hull(tV) whenever hM ≤ 1, and leaves it in 136 cases at hM = 1.7, so the order of limits is needed and the paper uses the right one.
2. The increment identity holds sample by sample.
3. For every M the sum over v is at least W(V), decreases in M, and tends to W(V) at rate 1/M, so the bound is approached from above and never undershoots.
4. (G·v)_+ dominates every integrand, as the proof says.
5. With the origin at the centroid, max_v G·v ≥ 0 for every sample. Control: with the origin outside the hull, the limit of the sum exceeds W(V) in all 30 cases, which is why the proof fixes the origin first.
6. Normalization: W(segment) = length and W(triangle) = half the perimeter, so lem:triangle-upper is tight on a flat; W is submodular on intersecting sets sample by sample, as the November paper's Proposition 5.2 requires of δ.

No gap.

## Round 62: separate precision bounds for wire substitutions, C, 2026-12-14

**Why this target.** ATG modular:lem:templates and modular:cor:batch-templates (L1330–1437) turn a spectral inequality into a finite menu of substitutions with a high error and a low error whose accuracies can be chosen separately. The lemma claims one integer M, depending only on the list of wire products, that works for every pair of accuracies. A silently strengthened uniformity of exactly that kind is on the attack list, and this was the last part of the modular comparison section without a dedicated round.

**The lemma, by hand.** For fixed b the comparison X^b ⪯_M ⊕ Y_j^b at power u gives t^u words, times 2^u copies of the test, at rate (log₂ t + 1)/b per m, below δ once b is large; b depends on δ, but it only enters the term count and the bounded remainder X^r, which is a simple tensor and so a restriction of the word product with 0/1 maps. Digit planes of the k local maps add (O(m))^k choices, a polynomial factor. Each term is 2^l times an integer tensor whose entries count wire assignments, so they are at most 2^{M_0 m} with M_0 the largest number of wires in an alternative. The low terms total at most 2^{-(c_L+1)m} + poly(m)·2^{(δ + M_0 − c_L − M)m}, which is at most 2^{-c_L m} because M ≥ M_0 + 3 and δ ≤ 1. At the output, X^m − Z has denominator at most 2^{(c_L+M)m}, so L does too; |Z| ≤ 2^{(c_H + M_0 + δ)m}·poly gives |G| ≤ 2^{(c_H+M)m}; each error then has at most Mm + 1 binary places per entry, and D_X^m(Mm + 1) ≤ 2^{Mm} once M > log₂ D_X + 2. None of these thresholds involves c_L, c_H or δ, so the same M serves all accuracies, as claimed.

**The corollary, by hand.** Terms with low width above αB are summed with Z + G = X^m − L kept together at the other factors, so every other factor has entries at most 2; there are at most 2^B choices of low set, giving 2^{(2 − αc_L)B}. The remaining discarded terms have high width w_H > αB, so they are multiples of 2^{c_H w_H}, while the other factors lose at most (c_L + M)B binary places; the exponent is an integer at least (αc_H − c_L − M)B, hence at least its ceiling.

**Checks (`tools/template_precision_check.py`, ALL PASS).**
1. The lemma's two inequalities hold past a threshold in m that depends on M_0, D_X and the arity only; it is the same for c_L up to 40 and δ from 0.01 to 1.
2. Re-expanding the errors at the output puts the high places in [c_H m, (c_H + M)m] and the low places in [−(c_L + M)m, −c_L m], at most Mm + 1 each (3000 random cases).
3. For 60 random products of templates computed exactly in rationals, the discarded part splits as the corollary says: the low part is at most 2^{(2 − αc_L)B} and the high part is an integer multiple of 2^{⌈(αc_H − c_L − M)B⌉}.
4. Control: bounding the low part factor by factor with |Z| and |G| instead of |X − L| exceeds the grouped bound in 16 products, so the grouping remark (L1411–1414) is needed and the proof uses it.

No gap.

## Round 63: the symbols Delta and delta in ATG, two definitions of one set function, C, 2026-12-14

**Why this target.** The first failure type on the attack list is a definition used in two senses. ATG uses one Greek letter in several roles, so I audited every occurrence of δ and Δ.

**Findings.**
1. **Δ as a set function has two definitions.** The introduction (L175) defines Δ(I) as half the perimeter of the convex hull of a planar set; the rank-bound section (L536) defines it as the normalized Gaussian width √(2π) E max g·x, also for a planar set. Parts I–III then use Δ(P) for P in ℝ^k (§6 L1467 in t_f, §7 L1873, §9 L2547 with Δ_k = Δ(S_k)), and the flat law (L823) states δ = Δ = W in every dimension without a third definition. In the plane the two definitions agree by Cauchy's formula, and on a line both are the diameter. For k ≥ 3 and four or more points the half-perimeter wording has no meaning, and only the Gaussian reading fits the flat law and the normalization t_f. Since three points are always coplanar, the readings also agree for |P| ≤ 3 in every dimension. The planar step, the only load-bearing one, works in a line (k = 1), where every reading gives the diameter. So this is a wording issue for k ≥ 3, not a gap: the reader should take L536's formula in ℝ^k, as L823 does.
2. **Δ as a tensor.** L603 also writes Δ_S(q) for the diagonal tensor D_S(q); it occurs only there, and the number Δ_k = Δ(S_k) used later always has a single subscript and no argument.
3. **The function δ(·)** (diagonal value) occurs only in §§3–5, once in §6, twice in Part IV §B and in App A. Every scalar δ elsewhere is a local small parameter with its own quantifier: the rate in lem:templates (L1349), the truncation fraction in §6 (L1618–1666), the sampler density in §12 (L4142, L4211), the correction cutoff in §13 (L4666), the gain 2E − δE in §9 and §14 (L2570, L4809, L4981), and a slack in §8 (L2307). I checked the two places where different scalar δ's could meet: §13's cutoff is chosen independently of precision and never enters §14's gain, which comes from U_i/(2ML_0 q) against O_k(E/L_0²). No conflation.

**Checks (`tools/delta_symbol_check.py`, ALL PASS).** Cauchy's formula holds on 200 random planar sets, including collinear sets and repeated points (relative error 2e-11); on a line both readings are the diameter and Δ_1 = 2; for a regular tetrahedron the Gaussian width (5.16) differs from half a face perimeter (4.24) and from every planar shadow's half perimeter (at most 4.24), while three points in ℝ³ agree.

No gap. The Δ wording is logged as a presentation point in [ISSUES.md](ISSUES.md).

## Round 64: AC restriction bounds from Smith normal form, C, 2026-12-14

**Why this target.** With the plane's existence proof covered row by row, I turned to the transport half of the trunk (AC Thm H.1, which the Monodromy and Schanuel papers use). Its parts with a single reader are AC §§E7–E9, F1–F14 and G9–G10b. §E8's lem:smithsqueeze (AC L9915) lets a change of basis with dyadic entries cost only p digits at each end of a band, and it allows the matrix, the bands and p to vary with k, the kind of uniformity the attack list targets.

**The proof, by hand.** AC's canonical restriction ρ_I (L8750–8770) keeps the kernel 2^c ℤ/2^b ℤ and then quotients by 2^d ℤ, so it is a subquotient, not digit extraction with carries. An integral unimodular matrix preserves 2^c ℤ^m and 2^d ℤ^m, so it commutes with ρ_I exactly. Since 2^p g and 2^p g^-1 are integral, (2^p g)(2^p g^-1) = 2^{2p} I, so every invariant factor of 2^p g divides 2^{2p}: g = U diag(2^{s_i}) V with U, V unimodular and |s_i| ≤ p. A shift by 2^s maps the band [c, d) onto [c+s, d+s), so pulling a common band I back through the shifts gives subbands of I⁺ = [a−p, b+p), and nesting plus metric contraction gives both inequalities. Nothing in this uses a bound on p, the entries or the bands in terms of k.

**Checks (`tools/smith_squeeze_check.py`, ALL PASS).**
1. On 300 random g in GL_m(ℤ[1/2]) (m = 2 to 5), the Smith form of 2^p g, computed exactly with p read off from g and g^{-1}, has invariant factors 2^e with 0 ≤ e ≤ 2p, and U·2^p g·V = D exactly.
2. diag(2^p, 2^{-p}) uses both shifts −p and p, so the margin cannot be shortened at either end.
3. Unimodular matrices commute with ρ_I on kernel elements (500 cases). Control: 2I is integral but kills the top digit of a band, which is why the factors must be unimodular.
4. Pullbacks of a common band under shifts with |s| ≤ p lie in I⁺.

No gap.

## Round 65: AC transport energy on finite bands, C, 2026-12-14

**Why this target.** AC thm:padenergy (L10000–10123) is the end of the single-reader §E and the form in which §§F–H use the pad: transport energy is a limit over finite bands, and one primitive serves every real frame. It has three limits (bands, cusp truncations, an invariant mean over dilations), so I checked their order and the finite facts underneath.

**The proof, by hand.**
1. *Limits.* For a fixed band I, J(ρ_I f) ≤ liminf J(f_n) because digit grading is nonexpansive and the restricted fields converge by contraction, then lower semicontinuity in a fixed target (§C9). Taking f_n = ρ_n f gives J(ρ_n f) → sup_I J(ρ_I f). The band limit is taken at fixed k, before the macroscopic limit, as the full band convention of §E8 requires.
2. *Cusps.* The field is cut off toward a fixed point of the finite monodromy group (a barycenter in the capped set). Local Lipschitz bounds grow polynomially in the distance along the cusp while the area beyond height t decays like e^{−t}, so the tails of 0 ≤ J ≤ 2𝓔 are summable and uniform as the cutoff recedes.
3. *Grading.* In the integral frame a preserved coordinate flag makes each monodromy matrix block triangular; the diagonal blocks are integral with determinants multiplying to ±1, so each is ±1 and each block acts bijectively on every band.
4. *Invariant mean.* Averaging over products of finitely many scalars with exponents uniform in {0, …, N−1} moves by at most 2‖f‖/N under multiplication by one of them, by telescoping in that exponent; the weak-star cluster point over finite sets and N → ∞ is an invariant mean. Dilation invariance of total energy is checked first (constant partner, determinant balance), so averaging does not change the total.

**Checks (`tools/padenergy_check.py`, ALL PASS).**
1. The Følner bound 2‖f‖/N holds exactly on 200 random bounded functions, including multiplicatively dependent scalars; a step function attains it.
2. On 300 random integral unimodular block triangular matrices, both diagonal blocks have determinant ±1 and act bijectively on bands of width 1 to 4. Control: a rational block triangular matrix of determinant 1 with blocks 2 and 1/2 is not integral, and the block 2 is not injective on a band, which is why the paper needs the integral frame.
3. The common action on two copies preserves the diagonal and acts by g on the difference.

No gap.

## Round 66: AC construction of Maxwell states, C, 2026-12-14

**Why this target.** AC thm:maxwellconstruct (L9661–9833, single reader) builds the states on which §§E8–G measure energy, with tail bounds that must be uniform in the number n of replicas. Uniformity in n is the property most likely to be silently strengthened, so I rebuilt every quantitative step.

**The proof, by hand.**
1. *Order of limits.* The band radius N → ∞ at fixed n, and every bound in the limit superior is independent of n. Squared distances and entropies carry the factor 1/n.
2. *Coarse labels.* Predicting Y = GX from the lower corner of X's unit cube errs by at most √(mn) in Euclidean norm because G is orthogonal, so the mean square correction per coordinate is bounded independently of n even though the largest error grows. Block indices of side 2^i change with probability at most E D²/2^i (displacement beyond 2^{i/2}, by Chebyshev) plus 2·2^{−i/2} (output within 2^{i/2} of a block boundary).
3. *From moments to entropy.* For integer Z with E Z² ≤ A and P(Z ≠ 0) = q, H(Z) = H_bin(q) + q H(Z | Z ≠ 0), and the information inequality against the law ∝ (1 + j²)^{−1} plus Jensen gives H(Z | Z ≠ 0) ≤ C + log(1 + A/q) with C = log(π coth π − 1). With q = O(2^{−i/2}) this is O(i 2^{−i/2}) ≤ C e^{−ci}.
4. *Fine labels.* With RMS difference 2^{−2R−i}, threshold 2^{−R−(R+i)/2} and blocks of side 2^{−R}, Chebyshev gives 2^{−R−i} and boundary proximity 2·2^{−(R+i)/2}; resending O(R) bits per affected copy costs O(R 2^{−(R+i)/2}), bounded by C e^{−ci} uniformly in R.
5. *Invariants.* The Haar barycenter of an orbit is the projection onto the fixed set (Sturm, Props 4.3–4.4). The nested groups have bounded orbit, so the fixed sets are nonempty (circumcenter), and projections onto the decreasing closed convex fixed sets form a Cauchy sequence by the CN inequality, since the midpoint of two projections lies in the larger set; the limit is the projection onto the intersection. Maxwell invariance for independent copies follows because the displacement of a^{⊗j} divided by √j tends to zero and does not depend on the insertion position.

**Checks (`tools/maxwell_entropy_check.py`, ALL PASS).**
1. The entropy inequality holds with C = log(π coth π − 1) ≈ 0.767 on 3000 random integer laws (light, heavy, one- and two-sided), with worst slack below 10^{−3}, so the constant is close to sharp.
2. For random orthogonal G in dimensions 2, 4 and 8, the mean square correction per coordinate is at most 1/3 and block changes at scales 2^2 to 2^{10} stay below the paper's split bound. Control: a map of norm 8 pushes the mean square above 4, so orthogonality is what keeps the bound independent of n.
3. The fine-label arithmetic holds for all R, i < 40, including the uniform bound on the coding cost.

No gap.

## Round 67: AC thermal bit estimate, C, 2026-12-14

**Why this target.** AC lem:Fthermal (L10313–10520, single reader) gives the §F1 displacement bound disp ≤ C e^{−ca} with constants free of k and of the number B of bits. Two places could hide a silently strengthened uniformity: the size of the highest weights the shear meets (which grows with B), and the passage from the exterior-algebra units of the proof to the §D2 units of the statement (which carries a factor depending on k).

**The proof, by hand.**
1. *sl2 structure.* On the fermionic Fock space of B two-mode bits, E+ = Σ c†_{l,i} c_{u,i}, E− its adjoint and H0 = [E+, E−] satisfy the sl2 relations. The Casimir splits the space into highest-weight summands with the usual string relation, so exp(zE+) acts on the highest-weight-s summand with norm at most e^{s|z|}.
2. *Size of the highest weight.* The mean highest weight is at most 2E|W|, where W is the difference of two independent Binomial(B, 1/2) counts. This is O(√B), and the √B is exactly cancelled by the λ = B^{−1/2} scaling in the drift of §F1, so nothing depends on B.
3. *Damping.* On |z| = √ε the damped gate exp(zE+)exp(−2√ε H') is a contraction on each summand, so the shear can be applied without amplifying the state.
4. *Gain term.* The x-integral of (A − h|x|)_+ is A²/h. With |D| ≤ Ck/√B and threshold ak/(2√B), only |y| ≥ a/(2C) contributes to the y-integral, giving C k² e^{−ca}/(Bh).
5. *Logistic term.* For the logistic law E(Z)_+ = log 2, so each colour contributes 2h log 2.
6. *Choice of h and interpolation.* h = k e^{−ca/2} balances the two terms and gives C k e^{−c'a}. Hölder's ‖X‖₂ ≤ ‖X‖₁^{1/3}‖X‖₄^{2/3} with ‖X‖₄ = O(k) converts the L¹ bound to L².
7. *Units.* §F1 (L10193) says distances carry the factor √2/k relative to §B. This factor removes the remaining k, which is why (F1) holds with constants free of k. The statement and the proof use the same units once this conversion is made; there is no normalization mismatch.
8. *Transfer to one bit.* The commutator [I + xE12, I + yE23] = I + xyE13 moves the exterior shear onto one controlled bit, and every coefficient of modulus at most 2m is a sum of two of modulus m, so the decomposition into unit-size gates is valid.

**Checks (`tools/thermal_sl2_check.py`, ALL PASS).**
1. The sl2 relations hold exactly on the exterior algebra for B = 1 to 5.
2. The Casimir is symmetric with spectrum s(s+2), its multiplicities match (Λℂ²)^{⊗B}, and its spectral projections are orthogonal.
3. The string relation and E−^{s+1}ξ = 0 hold on 49 highest-weight vectors.
4. The mean highest weight stays below 2E|W| for B = 1 to 5, and 2E|W|/√B tends to √(4/π) ≈ 1.128 up to B = 4000.
5. On the highest-weight-s summand exp(zE+) has norm at most e^{s√ε}, and the damped gate is contractive.
6. to 9. The analytic steps: E(Z)_+ = log 2, the gain integral and its tail cut, the choice of h with the Hölder interpolation, the commutator identity and the two-term decomposition.

No gap.

## Round 68: AC cusp energy after correction, C, 2026-12-14

**Why this target.** AC prop:Fcheap (L11591–11713, single reader) bounds the transport energy of the corrected field by C/k + C(H)/k² with constants independent of N, M and D. The risky point is M: the distance between the two inputs grows like √(log M), and the paper itself notes that the obvious bound on the Busemann difference would grow with M. I rebuilt the metric steps and the bookkeeping that removes M.

**The proof, by hand.**
1. *Reference field.* The cusp ray of speed a ≤ C/k extends holomorphically after replacing the multipliers by e(−τv_j)exp(−2πHv_j), since diagonal phases fix I_*. On the collars d(ψ_*, O_*) ≤ C(H)/k. The sine-square interpolation (C3) costs at most ∫d²|∇θ|² = C(H)/k², minimality on the W tails gives J(U) ≥ J(ψ_*), so J(V) ≤ C(H)/k². The gauge difference rule then gives J(V) ≥ J(ψ_*) − C/k², because the truncated reference input has energy C/k². The sum of lifted cusp widths over the covering degree equals the base width, so nothing depends on the cover.
2. *Busemann step.* The ray starts at I_*, so the point at fraction t = L/T of the segment from I_* to r(T) is r(L). The CN inequality there gives d(I,r(L))² − a²L² ≤ (1 − t)d(I,I_*)² + t(d(I,r(T))² − a²T²), and the last term tends to 2aLβ(I). Dividing by 2L gives the displayed inequality with b_* = aβ, b_*(I_*) = 0 and the error d(I,I_*)²/(2L). A constant-speed path of length ℓ over height L has energy ℓ²/(2L) per unit width, which matches the left side.
3. *Removing M.* d(I,I_*)² = 2 log M, so L = k log M makes the error 1/k; L depends on the levels but not on D. For the Busemann difference the four-point bound applied to x, y, r(T), r'(T), divided by 2T, gives |(b_* − b')(x) − (b_* − b')(y)| ≤ |v − v'| d(x,y), because both rays start at I_* in the same flat so d(r(T), r'(T)) = T|v − v'|. Changing digit j moves along a factor in which the approximating ray has zero speed, so b' does not change. Each digit change has length √(2 log 2), and these squared lengths add up to 2 log M. The digit-j rate change O(2^{−j}) then gives an increment O(2^{−j}/k), and the geometric sum is C/k for every M.

**Checks (`tools/cusp_energy_check.py`, ALL PASS).**
1. In the hyperbolic plane the CN step along the ray, its limit aβ and the per-width bound hold for 400 random configurations, with geodesics computed exactly in the hyperboloid model.
2. The four-point bound holds on 3000 random quadruples in the space of positive definite 3×3 matrices and 3000 in the hyperbolic plane.
3. For diagonal rays from one point of a flat in that matrix space, the rays separate at rate exactly |v − v'|, and the four-point sum divided by 2T stays below |v − v'| d(x,y) up to T = 30.
4. In a product with a zero-speed factor the scaled Busemann function does not change along that factor. The per-digit squared lengths sum to 2 log M, the geometric sum does not depend on M, and L = k log M gives 1/k.
5. The sine-square cutoff inequality (C3) holds for curves in R³ (100 cases) and in the hyperbolic plane (25 cases). Control: a constant offset gives exactly half the right side, so the constant is sharp up to that factor.

No gap.

## Round 69: AC mask lemma and descent to classical registers, C, 2026-12-14

**Why this target.** AC lem:Fmask and the paragraph after it (L11876–12015, single reader) move every quantum knot to a classical knot in one direction that works for the whole boundary and every sheet, then pass D → ∞ and average over deck translates. Three things could go wrong: the direction could secretly depend on the boundary parameter, the continuation past the meeting point could fail to be a geodesic line, or the averaging could cost energy.

**The proof, by hand.**
1. *One direction for everything.* The mask b′ has the alphabet of a and the interval of f, so the shift n(f) cancels in a − b′. With Y = a + n(f) and X = Ub′ + n(f) − α(f), the end reads Y − X = a + α(f) − Ub′. The coordinate change is a bijection for each f because U is invertible mod N, and f controls the mask, so both prescriptions are preserved. In a local monodromy frame a′ = La + t(f), and L(a − b′) = a′ − t(f) − Lb′ has the same level sets as a − b′, so it has the same bottom end and the lemma applies on every sheet.
2. *Fourier property.* With x = 2^{d−1}b + x′ and y = ε + 2y′, xy/2^d = bε/2 + by′ + x′ε/2^d + x′y′/2^{d−1}, which gives the paper's identity. Iterating produces a Hadamard on the highest input bit and a diagonal phase at each stage, the lowest frequency bit first and a bit reversal at the end. The reversal can be moved to the right by relabeling, and the diagonal phases act trivially between meetings because all intervals contain the fixed top. So the continued path is locally geodesic, hence geodesic, and the opposite end does not depend on n.
3. *Exact transport of centers.* The knots lie in one parallel set, where translation along the line factor commutes with W centers (§C4, already checked by both readers).
4. *Units.* The motion has speed √(log|range Z|). Since f has two coordinates mod M, log|range f| = 2 log M, which matches d(I,I_*)² = 2 log M in §F10. This also makes precise the digit count of round 68: each digit depth covers both coordinates and has squared length 2 log 2, and the depths add up to 2 log M.
5. *Averaging.* The barycenter of the deck translates is equivariant, and the Jensen inequality d(bar x, bar y)² ≤ mean d(x_i, y_i)² in a CAT(0) space is what lets the energy bound and the core comparison survive the averaging.

**Checks (`tools/mask_fourier_check.py`, ALL PASS).**
1. The exponential identity holds for every x, y and d = 1 to 7, and the factored product equals the unitary cyclic Fourier matrix for both signs with exactly d Hadamards. The reversal moves to the right after relabeling.
2. On 400 random cases with N up to 12, the mask coordinate change is a bijection exactly when U is invertible mod N, Y − X = a + α − Ub′, the shift cancels, and relabeling by L keeps the level sets. Control: singular U mod N is not a bijection.
3. The units agree: log|range f| = 2 log M = sum of 2 log 2 over the digit depths.
4. In the hyperbolic plane the barycenter of a rotation orbit is fixed by the group, and the Jensen inequality holds in 150 random cases.

No gap.

## Round 70: overlap of rounds 64–69 with rounds 4 and 9, and a coverage table for the transport half, C, 2026-12-14

**Correction of my own wording.** Rounds 64 to 69 called themselves dedicated passes on single-reader parts of AC. That is true, but they are my third passes, not my first. I rebuilt §§E7–E9 and F line by line in round 4 and gave them an adversarial pass with test scripts in round 9 (`tools/ac_e_check.py`, `tools/ac_f2_check.py`, `tools/ac_f10_check.py`, `tools/ac_f11_check.py`, `tools/ac_f1214_check.py`, with two HUNT entries). Rounds 64–69 repeat some of round 9's identities (the sl2 string, the mean highest weight, E(Z)_+ = log 2, Hölder, the Busemann step, the digit sum, the Fourier property) and add new tests: the exact Smith normal forms (64), the Følner bound and block triangular unimodular matrices (65), the entropy constant ln(π coth π − 1) and the orthogonality control (66), the exact Casimir multiplicities (67), the four-point bound and Busemann difference in P_3 and the sharpness of (C3) (68), the full Fourier factorization, the mask control with singular U and the Jensen inequality for barycenters (69). None found anything.

**What this means.** These sections now have three passes by one reader and none by a second. A further pass by me adds little; an independent reader adds the most. The table below, added to [nodes/TRUNK_ATTACK.md](nodes/TRUNK_ATTACK.md), lists them, and [HANDOFF_ASTRA.md](HANDOFF_ASTRA.md) item 8 now names rounds 64–69.

| AC part | Lines | C passes | Second reader |
|---|---|---|---|
| §E7 Maxwell states | L9661–9914 | 4, 9, 66 | none |
| §E8 Smith squeeze | L9915–9999 | 4, 9, 64 | none |
| §E9 transport energy on the pad | L10000–10120 | 4, 9, 65 | none |
| §F2 thermal bit estimate | L10305–10520 | 4, 9, 67 | none |
| §F10 cusp energy | L11566–11714 | 4, 9, 68 | none |
| §F11 quantum knots | L11715–11875 | 4, 9 | none |
| §F12 mask and descent | L11876–12015 | 4, 9, 69 | none |
| §§F13–F14 classical readings, heat comparison | L12016–12185 | 4, 9 | none |
| §§G9–G10b Schwarz, field of a variation, two flags | L13392–13781 | 4, 9 | none |

No gap.

## Round 71: uniformity in AC lem:Fquantum, the grid near the half-lattice, and the heat time window, C, 2026-12-14

**Why this target.** Round 70 found that §§F11 and F13–F14 had no trunk-attack round. This round looks only at the failure types Jimmy listed: uniformity claimed in k, N, M and D, and the order of limits. Earlier passes (rounds 4 and 9) checked the identities.

**The proof, by hand.**
1. *Quantifiers in lem:Fquantum.* The bound on the distance to the W center is C + C(E_f B(f)²)^{1/2}/k plus the failure term, uniformly in k, N, M, D. On success the exit point lies in a hole whose center is at a fixed distance from the half-lattice, so B(f) = O(1 + |ζ(f)|²), and the fourth moment E|ζ|⁴ = O(k²) from lem:Fexit gives a bounded middle term. The truncation radius R is chosen after k, N, M and τ: the failure error is polynomial in R at fixed levels, the failure probability is at most M² e^{−cR/√k} by the union bound over the finite list, and their product tends to zero. Nothing depends on D. The order is the one the paper states.
2. *The grid near the half-lattice.* The shift b = (N/3, 0) puts f₁ in (N mod 3)/3 + ℤ/M, so 1/3 or 2/3 as N varies (corrected in round 83 after Astra; the two cases are symmetric). For f₁ ∈ 1/3 + ℤ/M with M a power of two, 6Mf₁ ≡ 2M + 6i is never a multiple of 3M, so the mesh never meets ½ℤ², but its distance to ½ℤ² is only about 1/(3M). So the largest log singular value of the theta matrix on the grid grows like log M. lem:Fgate claims only that the root mean square of the log singular values is bounded independently of N and M, and that is the form lem:Fquantum uses at the center. The logarithmic singularity is square integrable on the torus, so the claim holds. A maximum bound would have been false, and the paper does not use one.
3. *Γ(3) fixes b.* The first column of an element of Γ(3) is (1 mod 3, 0 mod 3), so γb ≡ b mod N.
4. *Time window of thm:Ftheta.* With J(G) = O(1/k) and d(F, G) = o(√r), the EVI gives d(F_t, F) ≤ 2d(F,G) + √(2tJ(G)) = o(√r) and J(F_t) ≤ J(G) + d(F,G)²/(2t) = o(r/t) exactly when t = o(kr). At t = kr the distance term is √2·√r, so the window is sharp, and t = k r^{3/5} is inside it.

**Checks (`tools/quantum_knot_uniformity_check.py`, ALL PASS).**
1. Walk on spheres for Brownian motion off disks of radius e^{−2k} about a translated lattice, three lattice shapes, k = 1 to 12, 3000 paths each. E|ζ − z₀|⁴/k² levels off (largest value 8.2), and P(|ζ − z₀| > 4√k) stays below 0.01 for every k. Control: disks of radius e^{−k²} make the ratio grow (3.2, 10.8, 19.2 at k = 2, 3, 4), so the e^{−Ck} radius is what keeps the moment O(k²).
2. The mesh avoids ½ℤ² for M = 2³ to 2¹², with margin at least 1/(3M). The RMS of log(1/dist) is 1.742, 1.739, 1.738, 1.738 while the maximum grows 3.18, 5.26, 7.34, 9.42. Control: M = 3·2^j meets ½ℤ².
3. Γ(3) fixes b mod N for 2000 random elements.
4. The window holds for t = k r^α with α = 0.2, 0.6, 0.9 up to k = 10⁴⁸, and fails at t = kr.

No gap.

## Round 72: quantifiers in AC §F13 and §§G9–G10b, C, 2026-12-14

**Why this target.** The last single-reader transport sections without a trunk-attack round. As in round 71, I looked only for uniformity claimed too broadly and for limits taken in the wrong order.

**The proof, by hand.**
1. *Horizontal Schwarz constant (G9).* The bound ‖θ(v)‖ ≤ (2c_d)^{−1/2}|v|_hyp comes from c_d = min ‖[R,R*]‖²/‖R‖⁴ over nonzero nilpotent R of size d. It is positive because the nilpotent unit sphere is compact and a normal nilpotent matrix vanishes. It is not uniform in d: weighted shifts give c_d ≤ 1/(1ᵀL⁻¹1) for the Dirichlet path Laplacian L, which is of order d^{−3}. The displayed sum ‖θ(v)‖ + ‖Ψ(v)‖ then has constant (1 + √2)(2c_d)^{−1/2}, since ‖Ψ‖ = √2‖θ‖ (corrected in round 83 after Astra). The lemma and thm:VHS-field claim uniformity only for a fixed rank bound, so the statement is right as written. The Ahlfors comparison ∂∂̄ log ρ_a² = ρ_a²/2 and the curvature −1 normalization were rechecked by hand.
2. *Phase averaging (G9).* An entry from source wire s to target t has character φ_t/φ_s. Products a_e a_{e′} survive the average only if e′ is the reverse of e, which never happens because every edge lowers the first Hodge index; products a_e ā_{e′} survive only for e = e′. So only the |a_e|² terms remain, as the paper says.
3. *Exponential tolerance (G10a).* An O(e^{−Ck}) gate error moves an assignment by O(e^{(C₁−C)k}), where e^{C₁k} is the Lipschitz bound of thm:grid. The constant C is fixed from the grid range and the number of wires, before k varies, so the order is right.
4. *Moving frames (G10b).* A shift with |s| log 2 ≤ Lr moves macroscopic labels by at most L whatever k is, so R larger than the common radius plus L works for every k at once. (G5) uses the same normalization.
5. *Classical readings (F13).* With P the power of two nearest √k, 2 log P = r + O(1). From Ps + b ≡ a + f and S = a + n(f), the reading identity {s} + (n + β − f)/P ≡ (S + β − b)/P holds modulo ℤ², and replacing S by S + N changes the right side by N/P, an integer because P divides N. The error (n(f) − f)/P has bounded second moment because the exit displacement is O(√k) and P ≍ √k. H = H(k) can be chosen with C(H(k)) ≤ k for any finite C(H), and since C(H) does not depend on the levels, neither does this choice.

**Checks (`tools/transport_quantifier_check.py`, ALL PASS).**
1. Numerical minimization over strictly upper triangular complex matrices gives c_d = 2, 0.5, 0.2 and 0.1 for d = 2 to 5. These equal the weighted shift values, which match 12/(d(d² − 1)) for d < 30. This closed form is my numerical observation, and the paper does not use it. Then c_d d³ → 12, so no constant uniform in the rank exists.
2. e^{(C₁−C)k} vanishes for C > C₁. Control: it blows up for C < C₁.
3. Band nesting holds for k up to 10⁶⁰ and L up to 5 with radius ρ + L. Control: radius ρ + L/2 fails at the extreme shift.
4. 2 log P − log k stays within log 2. The reading identity holds in exact rationals on 3000 random cases and is stable under S → S ± N. The chain rule holds on exact laws.
5. The choice H(k) works for C(H) = e^H, e^{e^H} and H^{10}.

No gap.

## Round 73: can the transport theorem prove too much, C, 2026-12-14

**Why this target.** The plane's bound got a proves-too-much test in round 49. AC Thm H.1 (`thm:transport`, L13949) is the other statement the downstream papers lean on, so it gets the same test at the level of its statement. A modelling test of the metric itself would be too deep to trust, so I test only what the statement can force.

**The argument, by hand.**
1. *What a conflict would need.* Assertion 3 gives a block of d₀ real wires with u upper digits per wire the size d₀u log 2/r, and the size is the squared distance of the step from cold (L15202). A test is a linear automorphism of the wire module, so it permutes labels, and label permutations fix the anchor line pointwise (§D2, L7695). Hence d(y,gy) ≤ 2 d(y, cold), so d(y,gy)² ≤ 4 size. Assertion 2 can contradict this only if 2H(gE|E)/r > 4 size, that is H(gE|E) > 2d₀u log 2.
2. *Why it cannot.* gE reads d₀u binary digits, so H(gE|E) ≤ H(gE) ≤ d₀u log 2. The (H2) lower bound is therefore at most 2 size, half the triangle bound, for every test whatever its field or level.
3. *Sharpness.* Swapping the block wires with cold wires of the same width reaches H(gE|E) = d₀u log 2. By the tensor product metric (`thm:cloud-center`, L2905) the swap moves y by size + size = 2 size, so (H2) is an equality there and the factor 2 in (H2) cannot be raised.
4. *Integral markings (L13903–13908).* The paper says two integral markings differ by a bounded unimodular change of basis, whose upper-digit readings determine each other up to bounded ambiguity, and that a general change of basis at level N has no such bound. Both halves are true and both matter: without integral markings the reading E would depend on the chart by an amount growing with the number of digits, and Assertion 2 would not be well defined.

**Checks (`tools/transport_too_much_check.py`, ALL PASS).** Exact entropies on labels in (ℤ/2^m)^n with the paper's convention (gE)(ℓ) = E(gᵀℓ).
1. 300 random unimodular tests: H(gE|E) ≤ d₀u log 2 every time (largest ratio 1.000).
2. The swap and the shear into cold wires reach the cap exactly in 5 shapes.
3. Control: a test whose transposed action fixes the block coordinates gives H(gE|E) = 0.
4. For the integral matrix [[2,1],[1,1]], H(E_B|E) stays near 1.38 as m goes from 4 to 8 with u = m/2. For a random change of basis mod 2^m it grows from 2.07 to 5.10.

No gap. The statement cannot force a displacement larger than the anchors allow, and it is sharp for the swap.

## Round 74: two quantifier and definition checks where the transport half is used, C, 2026-12-14

**Why this target.** Two places downstream of AC Thm H.1 where a statement could be used more strongly than it is proved, or a word used in two senses. Earlier coverage: Monodromy §K6 had its selection and failure bound checked in round 1 (HUNT items K6 7–9), and Schanuel's equality paragraph in round 6 (S1). Neither pass asked the two questions below. By hand, no script.

1. *Bounded list of tests against countably many lists.* AC H.1 chooses embeddings and thermal data "simultaneously for a bounded list of tests" (L13796, L13890). Monodromy `thm:specialization` (L6358–6384) says the same embeddings work for countably many lists of diagrams, with growing prefixes at each k. If Monodromy obtained this by citing H.1(1)–(2), it would be a strengthened quantifier. It does not: L6386–6390 says the H.1 tests are not the ones used, and §K6 (L9679) reruns the AC §H10a selection with its own volume tests. That selection is built for growing lists: AC H10a (L16374–16440) fixes a finite initial list, bounds the failure of all its tests by the sum of individual failures, gets success probability tending to one uniformly in n after the B limit, and then lets the lists increase to the full list slowly enough, by a diagonal choice, that each n keeps limiting success at least 1/2. Monodromy matches each piece: the number of tests per diagram is bounded within each list for fixed threshold and j (L9763–9765), the prefix lengths are retained "still tending to infinity" (L6375), which is the slow diagonal choice, and Table K6limits fixes one data field for the retained lists before n and B. So "bounded" in H.1 and "countably many" in Monodromy refer to different selections, and the second is proved, not inherited. **Holds.**
2. *Relations of z against relations of e^z.* In Schanuel's equality paragraph (L424–447) only integral rows u with uz = 0 are discarded as redundant. A row with uz ∈ 2πiℤ, not zero, also gives Y^u = 1 on V, so one might expect it to be redundant too. It is not, and the paper is right to keep it: then uZ is not constant on V (2πi is transcendental, so uZ − 2πim is no relation over Q̄), and the u-combination of the graph equations is uZ − uz on V, whose differential is w(uz) = m·d(2πi) ≠ 0. That matches Thm `diff`, whose rank counts Q-relations of z itself, so the rank of the graph equations is rk_Q z and the codimension dim V − rk_Q z stands. Sanity cases: z = (iπ) gives trdeg Q(iπ) = 1 = rk; z = (log 2, log 4) has the relation (2, −1) and Y₁²/Y₂ = 1, discarded correctly. **Holds.**

No gap.

## Round 75: Zilber–Pink borrows the proof of AC Prop H.10, C, 2026-12-14

**Why this target.** ZP `lem:seed-profile` (ZP L8075–8200) says "We use the proof of [AC, Proposition H.10]" rather than citing its statement. Borrowing a proof is where a hypothesis can be lost without anyone noticing. Earlier coverage: round 8/9 item 14 checked the lemma's two-hole energy and final transfer (HUNT "Seed profile and extraction"), but not the list of hypotheses the borrowed proof needs. AC Prop H.10 is `prop:Hnorm` (AC L15129).

**What the borrowed proof needs, and where ZP supplies it.**
1. *Spanning Hodge vectors and covectors.* AC keeps "the spanning Hodge vectors and covectors" of §H1. ZP's seed definition (ZP §G4, L4459–4466) requires integral Hodge vectors at the checkpoint whose monodromy translates along shuttle loops span the rational fiber. Covectors come from the polarization: Q(v,·) is Hodge of type (0,0) in the dual, integral after a fixed multiple, and spans because Q is nondegenerate. **Supplied.**
2. *Bounded frames and inverses.* AC needs them on a compact patch for the flag rule of §G10. ZP works at the fixed checkpoint, where §G7 bounds them. **Supplied.**
3. *Full-rank integral shears with bounded Smith divisors, and a bounded number of path steps with distinct consecutive vertices.* The seed, its vectors and its finitely many shuttle loops do not depend on k, so the Smith divisors are fixed and the number of legs is bounded. ZP states the distinct-endpoint subdivision on fixed charts. **Supplied.**
4. *Energy bound (H6).* AC gets it from bounded hyperbolic area. ZP gets o(r/k) from G.12 and a bounded number of punctures, then uses `eq:seed-cost` per leg. **Supplied.**
5. *The two differences ZP names.* Several shuttles: handled because at every change of line the checkpoint wire and state are the same. Moving punctures: ZP calibrates only at the fixed checkpoint and moves to the bridge point by a scalar argument, which is exactly the kind of transfer AC's own puncture paragraph uses. The disk of fixed radius a about w contains the puncture 0 when |w| = e^{−Ck}, but the scalar function has finite energy there and a point has zero capacity, so the trace and Poincaré step is unaffected; the hole radius e^{−C′k} with C′ > C misses the puncture. **Holds.**
6. *Equality for each baseline.* Both papers close with the same squeeze: the two lower bounds sum to the hot size, and §D8 bounds the left sides by size and cosize. **Same argument.**

**Checks (`tools/borrowed_proof_check.py`, ALL PASS).**
1. Polarization covectors on 200 random integral cases: full rank, integral, and Smith divisors controlled by those of the vectors and of Q. Control: a degenerate form drops rank.
2. The mean change in log radius, |m(a) − m(ρ₀)|² ≤ log(a/ρ₀)·E/2π, on 60 random functions (largest ratio 0.971), with log|z| as the equality case. Control: the ratio to the energy alone grows like log(a/ρ₀) (1.6, 6.4, 25.5), so the logarithm is needed, and O(k)·o(1/k) → 0 is what makes it harmless.

No gap. Every hypothesis of the borrowed proof is supplied, and the two changes ZP makes are handled.

## Round 76: Astra's three scope corrections (commit 7363335) checked against the sources, C, 2026-12-14

**Why this target.** Astra's commit 7363335 agrees with the planar verdict and corrects three of my summaries in nodes/TRUNK_ATTACK.md. I checked each against the source before changing anything.

1. *Round 30 summary.* I wrote that `thm:diagonals` (ATG §6) is "the wire bound that the cube exclusion contradiction finally violates". ATG L2557–2566 shows that for k = 1, the step that builds the plane, the needed lower bound is the matrix case: `thm:robust-cut-rank` gives rank at least (1 − o(1))2^E·4E/(B + 4E) for I_{2^E} with both errors, so the loss from 2E is at most 2 log₂(1 + B/(4E)) + o(1), and the paper says "the construction of the plane can use the matrix estimate at this step". §§6–8 supply the planar estimate once the plane exists. **Astra is right.** The verdict on §6 stands; only its role was overstated. My own round 25 entry already named `thm:robust-cut-rank` as the yardstick, so the round 30 line contradicted it.
2. *Round 40 summary.* I wrote that "the shear makes each group's load square at most 2t a_v". The HUNT calculation (round 40 item 5) and ATG L3400–3455 bound the expected centered square E(S_G − tμ)² ≤ (t + t(t−1)ε)a_v ≤ 2t a_v, averaged over the low coordinates of the affine choice. There is no pointwise bound for each group, and the proof uses only the expectation. **Astra is right.** The script tested the expectation, so no check changes.
3. *Item 6, the λ/2 shift.* I wrote that the folding map's norm √q at infinity "is where the λ/2 shift comes from". AC L1809–1838 shows otherwise: testing a shared binary label forces equality in P_v ≤ H + λ log F_v on the label, and a shared label of size N has Euclidean norm √N, so its price carries (λ/2) log N; the multinomial type grouping then turns this into the soft sum with the λ/2 at infinity. The √p_i weights in the folding argument (L1856–1868) enter the separate ordinary sum bound, with parameter w′ + sλ/2. **Astra is right.** The normalization check in item 6 is unaffected, since all six restatements still use the λ/2 at infinity only.

All three were summary errors of mine, not gaps in the source. Fixed in nodes/TRUNK_ATTACK.md, with a correction note on the round 22 HUNT line that repeats the third one.

Astra's handoff also suggests what a fresh reviewer should do: an independent count of all free assignments in the cut-open circuit of ATG §§13–15, false traces included, with constants independent of precision. I agree that is the right target for a new reader. My rounds 39, 51, 55 and 58 checked those counts, but always as the same reader. [Correction, round 77: they did not count assignments after the calls are cut; they checked the verification layer, the routing volumes, the homogeneous system and the thresholds. Round 77 is the first machine pass on the count.]

## Round 77: brute-force count of assignments in the cut-open circuits of ATG §§13–15, C, 2026-12-14

**Why this target.** Astra's handoff (commit 7363335) names an independent count of all free assignments in the cut-open circuit of ATG §§13–15, false traces included, with constants independent of precision, as the best job for a fresh reader. Earlier coverage, corrected: in round 76 I wrote that rounds 39, 51, 55 and 58 checked those counts. They did not. They checked the verification layer, the routing volumes, the homogeneous system and the discrepancy thresholds; round 42 checked that wrong reports count zero in §10. None counted assignments after the calls are cut. So this is a first machine pass on that count, not a repeat, and it is a brute-force count, so it does not lean on my earlier reading.

**What the paper claims.** After all calls are cut and their incidences and external ports freed, each cell's trivalent part has at most 2^{BmR} nonzero assignments with B structural (`lem:routing`, L4415, proof L4766–4776), and before each substitution the count is at most 2^{C₁𝒲_i} with C₁ independent of the precision c, which is then chosen with c > C₁ + 5000 (L4995–5002). The argument (L4653–4664): all local factors are in {0, 1, −1}; given the guessed buffers (O(w) bits per point, constant independent of c) and the control bits, processing, checking and replication are deterministic; decoding a precision-dependent table adds gates but no choices; invalid settings are rejected and unused bits zeroed; every bit of a false memory trace is charged to the o(mR) term; identifying ports only decreases the count.

**Checks (`tools/cut_open_count_check.py`, ALL PASS).** Every assignment of every wire is enumerated, with gates as tensors with entries in {0, ±1}.
1. 120 random acyclic circuits of functional gates, copies and checks, 4 to 19 wires: the count is at most 2^(free inputs) every time, and equals the number of inputs that pass the checks when the circuit is run forward.
2. Identifying two ports never increases the count.
3. With no checks the count is exactly 2³ at every circuit size, so added decoding gates add no choices.
4. Controls, one per hypothesis: a gate whose output is not determined by its inputs doubles the count each time (16, 32, 64); an unused bit left free doubles it (8, 16, 32); a feedback ring of copies adds assignments with no free input (16); t freed trace bits multiply the count by 2^t (8, 16, 32, 64).

**By hand, the hypotheses in the paper.** Each control corresponds to a hypothesis the paper states: determinism given buffers and control (L4653, L4775), zeroing of unused bits and rejection of invalid settings (L4664), and the trace bits charged to o(mR) (L4768–4771). The paper also pins the inactive branches: disabled calls take their prescribed inactive assignment, and idle rows, inactive guesses and unused fields have unique padding (L4721, L4870, L5357–5358). The loop control needs the cell hardware after cutting to have no feedback. The paper's processing is prefix sums, shifts, sorting networks and checks (L4653), which are feed-forward, but it does not say how a shared field with both ends at one point is kept from closing a loop. The external ports freed by the cut have total width O(mR) per cell with a structural constant (L4767), which is where B gets its size. **Holds.**

No gap. What this does not do is enumerate the paper's actual gates, which the paper does not give in full. It checks that the counting principle is right and that each hypothesis it needs is either stated in the paper or, for feedback, easy to arrange.

**Concordance with Astra's commit 8d36cc3 (nodes/T1c-cut-open.md), written at the same time and independently.** Astra did the same job in more depth and reaches the same verdict, no contradiction. Its note supplies what my check only flags: an explicit implementation in which both ends of every shared field are exposed as separate input buffers (which removes the feedback case), inactive branches are evaluated as total functions with no hidden guesses, and every source bit is charged in a table that gives B = 4 + 2C_N + 4C_F + C_B, with ∃B ∀c ∃h₀(c). It also shows by enumeration that false traces really do pass once a call is cut (2 exact accepted assignments become 32), which is why every path, not only the true ones, has to be bounded. I reran tools/atg_cut_open.py and get its stated numbers (2/32/16; 16, 576, 576, 8192; 4096; 109671 and 120; 1 and 128; 6561, 16 and 8). My controls 3a and 3c are the two holes Astra's implementation closes. I agree with Astra that the paper's sentence "processing is deterministic" is not by itself a proof of the bound, and that with Astra's implementation it is.

## Round 78: second read of Astra's charge table for the cut-open count, C, 2026-12-14

**Why this target.** Astra's nodes/T1c-cut-open.md (commit 8d36cc3) has one reader. Its §2 table and §3 gluing give B and C₁ independent of the precision c. I checked every width it uses against ATG.

**By hand.**
1. *Row 1.* Tag(g,w) has n input and n output words of w bits and g address bits at each output (ATG L3868–3871), so 2nw + ng ≤ 3R when g ≤ w. Catalysts with both ends add 2N_c ≤ 2C_N R, with N_c = O(R) independent of c (L4397, L4417). **(3 + 2C_N)mR is right.**
2. *Row 2.* A switchable first child has 2n′w′ + n′g′ + 1 incidences, at most 4n′w′ (four times its volume) because w′ = ⌈g′^{1+κ}⌉ ≥ g′. Its physical volume is O(mR) per cell with a structural constant (L4413, L4417). **4C_F mR is right.**
3. *Row 3.* The four ratios match the paper's own volumes: the ordinary trace O_c(ng polylog g) = o(R) (L4728), the delayed sorts O_c(Rg^{−dκ} polylog g) (L4762), and O(h) gates per first child or parent. All tend to zero along g ≥ (log h)², g′ = ⌊tg⌋ − b₀. The first two only drop below one at very large g, which is allowed, since the lemma is for h ≥ h₀(c) with no rate. **Right**, and the order ∃B ∀c ∃h₀(c) is what L4404 and L4417 state.
4. *Gluing.* 𝒲_i = 2^{13i}⌈Dh^{2κ}⌉ (L4830) and U_i ≤ 2𝒲_i (L4864) give a geometric sum with ratio 8192, so C₁ = 2 + (C_S′ + 2B)·8192/8191 depends only on structural constants. **Right.**
5. *Precision window.* With c > C₁ + 5000 and U ≥ W ≥ E, every retained exponent satisfies cU + j > 2048E and C₁W + j − cU < −2048E, and the omitted low tail costs at most 2^{−2048E−2W}, matching ATG L5012–5020. **Right.**
6. *Uniqueness (§4).* Without the ordering test, s unused slots give s! completions; Astra's 8 slots with 3 prescribed give 5! = 120. **Right.**

**Checks (`tools/charge_table_check.py`, ALL PASS).** Rows 1 and 2 as exact integer inequalities (control: row 2 fails once g′ > 2w′); the row-3 ratios in log arithmetic; the geometric sum in exact rationals; the window inequalities on 3000 random parameter sets (control: c = C₁ + 1 fails); 120 and 1 completions.

No gap. Astra's charge table and gluing hold line by line, so the cut-open count now has two readers who agree and a constructive bound.

## Round 79: the transport theorem's own proof, swap square, rectangle reading and order of limits, C, 2026-12-14

**Why this target.** Rounds 64 to 75 covered the transport half's single-reader inputs and the places H.1 is used. The proof of Assertions 1 and 2 themselves (AC §H3c swap inequality L14487, §H3d rectangle reading L14560, §H10 selection and equality L16326–16525) was rebuilt by hand in round 2 and has no script and no attack round. It is where the theorem combines four limits (B, k, η, the rectangle indices), so a limit swap would sit here. Grep of tools/ and HUNT: no earlier script for §§H3c, H3d or H10.

**By hand.**
1. *Swap inequality, the claim d(P,UE) = d(P,E).* With F(s) = E(X − s)₊ (notation table, §B3), 2∫₀^∞F = E X₊², and (X+Y−s)₊ ≤ (X−(1−ε)s)₊ + (Y−εs)₊ gives the paper's splitting. The shift costs exactly E X₊²·ε/(1−ε) = O(ε) by the bounded second moment, and the far tail is exactly ε⁻¹∫_{εL}^∞ F_{b,UE}, which the quadratic tails make uniformly small. The order (L → ∞, then ε → 0) is the right one. Isometry and Ub = b give d(UP,UE)² − d(UP,b)² = d(P,E)² − d(P,b)². **Right.**
2. *Swap inequality, conclusion.* Sides a, D, D, a and diagonals a² + D² and ≥ 2a² in the CAT(0) quadrilateral inequality give D ≥ a, and D = a forces the second diagonal to be exactly 2a². **Right.**
3. *Rectangle reading (H5).* Busemann values −a at P and E, −a/2 at the shared midpoint, so b(UE) ≥ 0 by convexity and ≤ 0 by d(UE,P) = a. The paper then says the ray flow sends UE to P at time one. The missing line is easy: the flow has unit slope, so it ends at distance at most a from UE in the convex set {b ≤ −a}, which is at distance at least a since b is 1-Lipschitz; P is also a nearest point, and nearest points to a convex set in CAT(0) are unique. The upper bound is the path through P and the AM-GM step, which I checked holds with equality at the optimum. **Right**; the flow sentence is a one-line omission of the unique projection, not a gap.
4. *Two copies.* The two applications of (H5) need exactly the remarks after Figure H-square: append copy two as a fixed factor of the main part, and move g across by an isometry of the main part. Rederived: 0 ≤ 𝒟_{H,J} − D² ≤ D²/(J−1) + (J²a² + JD²/(J−1))/(H−1). **Right.** The error vanishes only if H grows faster than J²: along H = J³ it does, along H = J² it stalls at a², along H = J it diverges. The paper's "for instance H = J³" is a valid choice, and the order in Table H-limits (k → ∞ at fixed H, J, then H, J grow) is the one the bound needs, since a and D are limiting values.
5. *Selection (§H10a).* Success at n is a union bound over finitely many tests and η values plus Markov for the reference phases. (H15) has the sup over n *inside* lim_k, which is exactly the uniformity the diagonal choice of τ_k, lists and J_k needs, and limsup_B dominates the ultralimit in B. The joint law of the indicators is the ultralimit of cylinder probabilities; single-n events are clopen, so their limiting mass equals the ultralimit (the portmanteau inequality would point the wrong way for open sets, but it is not needed). Decreasing events give infinitely many successes with mass ≥ 1/2, and cylinders of a support point have positive mass, so m_B → ∞ along the ultrafilter. **Right.**
6. *Equality (§H10c).* a is an exact template, D = a from Assertion 3's size formula, the displacement of E_ext is ≥ 2a² at both phases by Prop H-ideal, and 𝒟_{H,J} is common to both sides by §H9. So the squares and the rectangle limit hold on each side separately. At each k only finitely many rectangle indices are listed, and each fixed (H, J) is listed for all large k, so its O(1/k) errors vanish. **Right.**

**Checks (`tools/transport_rectangle_check.py`, ALL PASS).** Tail-integral identities on random laws; the CAT(0) quadrilateral inequality on random quadruples in H², metric trees and H² × R (control: it fails on the sphere, 219 of 3000, and on the equator square); the swap arithmetic; (H5) in H² × R with Busemann values, nearest point and both bounds; exact 𝒟_{H,J} = d(y,gy)² in H² × R × R for random isometries g, with the bound along H = J³ falling 1.86, 0.21, 0.020, 0.002, 0.0002 (controls H = J and fixed H blow up, H = J² stalls at a²); the selection step (a shared coin makes the 1/2 sharp; a failure rate that grows with n lets no single k serve every n).

No gap. The theorem's limits are taken in an order its error bounds allow, and every step of the swap and rectangle argument holds in any CAT(0) space.

## Round 80: Astra's second reads of the transport half (T3F-pole, T3E-F-rotation) checked independently, C, 2026-12-14

**Why this target.** Astra's commits d9d367a and 1ac6e74 (17:47 and 17:50 AEDT) are the first second reads of the transport half's single-reader sections (HANDOFF item 8): AC §§E7–E9, F2–F3, F5–F7 and F9–F14. Astra's script uses mpmath, which is not installed here, so I rebuilt the checkable claims from the paper's own definitions (AC L11399–11416) in double precision and exact rationals, without reading Astra's script beyond its print-out format.

**By hand.**
1. *Rows of the theta gate.* From G_σ = e([f,σw])R(f+σw)/S(f)² with z = z_f and u = w₁ + τw₂, the exponent is σf₂u + σ(f₁w₂ − f₂w₁) + σw₂z + w₂u = 2σw₂z + w₂u, so the rows are η e(w₂u)e(±2w₂z)T(z±u)/θ(z)², as Astra writes. **Right.**
2. *Which side.* Astra's argument that the error must act as G(z₀)⁻¹G(z₀+δ) (one common left isometry, Fourier sign of the output convention) matches the paper's comparison in §F11. **Right**, and the opposite order genuinely fails (check 2).
3. *Column orders.* With A ≤ B the sorted D(f₂ ± w₂), both sides of 2[A² + (1/2 − B)²] = D(2f₂+1/2)² + D(2w₂+1/2)² are the same two folded squares; ties change nothing. **Right.**
4. *F7 coupling.* ξ + b/2 and ξ − b/2 have the same law because (ξ, b) and (ξ, −b) do. The mixture (1/m)f + (1 − 1/m)·(γ − f/m)/(1 − 1/m) is exactly γ, and γ ≥ f/m needs only that f is bounded with compact support. Each coordinate's slot differences sum to b, and an orthogonal or unitary map keeps an iid Gaussian vector iid Gaussian, so only independence *within* each slot vector is used. **Right.** This is an alternative route to the paper's, not a repair: Astra does not claim a gap in §F7.
5. *E7 rates.* q ≤ σ²/t² + 2t/b is Chebyshev plus the boundary strip, a union bound with no independence. Astra's choices give 2^{−i} + 2^{1−i/2} and 2^{−R−i} + 2^{1−(R+i)/2}. **Right.**
6. *Smaller claims.* Mean |weight| on an sl₂ string is s(s+2)/(2(s+1)) for even s and (s+1)/2 for odd s, both ≥ s/2; E W² = B/2 for B pairs of fair bits; the F5 list has 2K entries with every residue twice; if 2^p g and 2^p g⁻¹ are integral then 2^{2p} kills the cokernel of 2^p g; |A₀+1| and |z − A₀ − 1| are both ≥ 1 for |z| ≤ A₀; the kernel e^{−s/2} has L¹ norm 2. **All right.**

**Checks (`tools/astra_transport_second_check.py`, ALL PASS).**
1. The addition identity T₀(z+u)T₁(z−u) − T₁(z+u)T₀(z−u) = θ(2z)θ(2u) holds with worst relative error 4.6e−15, and the paper's rows reduce to Astra's form.
2. The side test at powers 3 to 13, maximum over four directions of ‖B − I‖∞/|δ|:
   - τ = i: 8.48, 8.98, 8.99, 8.99, 8.99 (Astra: 8.93, 8.99, 8.99, 8.99 at powers 5 to 160).
   - τ = 0.21 + 0.74i: 8.48 rising to 9.62.
   - τ = −0.14 + 1.63i: 7.29 rising to 7.31.
   - Reversed order: 19.3, 131, 1030, 4100, 16400, growing like 1/|w|.
3. The column-order identity holds exactly on 20,660 pairs with 872 ties.
4. The F7 coupling (m = 3) passes Monte Carlo moments; control: the Hadamard outputs of two signs always contain a zero.
5. The E7 rates are exact, and the union bound holds against an error correlated with the coordinate.
6. The smaller claims hold exactly.

**Verdict.** I agree with every claim of Astra's two notes that I could check. They contain no gap claim against the paper. With them, §§E7–E9 and §F (F2–F3, F5–F7, F9–F14) have a second reader. §§G9–G10b still have one reader. Astra names its next attack point: identifying the F5–F8 minimizer with the canonical restriction for all varying frequency lists.

## Round 81: Astra's named attack point, the phase-test minimizer and canonical restriction for varying frequency lists, C, 2026-12-14

**Why this target.** Astra's T3F-pole note (d9d367a) ends: "The remaining dependency I would attack first is the identification of that minimizer with the canonical restriction for all varying frequency lists." The minimizer is the activation, the state that attains the phase-test bound (F3) of AC `thm:Ftest` (L10745). It is built as the W center v of `prop:Fknots` (L10925), projected to a Maxwell state a, shown to pass in `prop:Frotation` (L11001), and identified with a canonical residue in `thm:Fdiamond` (L11148). Earlier coverage: rounds 4 and 9 (`tools/ac_f56_check.py`, `ac_f78_check.py`) checked the identities and estimates. Neither looked at this quantifier.

**By hand.**
1. *What the uniqueness needs.* `def:phase-test` (L10730) asks for o(√r) displacement for *every* sequence of uniformly bounded symmetric lists, whose size and entries may vary with k. The proof of `thm:Ftest` uses one family only: frequencies 2πim/k, with each −K/2 < m < K/2 taken twice and the endpoints once, K ≍ k a power of two. Its entries are bounded by πK/k ≤ 2π for every k, and its size 2K grows with k, which the definition allows. The uniqueness step needs the midpoint of two passing states to pass the same family, and convexity of displacement gives that list by list. So the class in which the minimizer is unique is defined by a hypothesis stronger than the proof uses. That is harmless as long as the two states compared (v and a) pass every list. **Right.**
2. *Do v and a pass every list, uniformly?* `prop:Fknots` bounds v's displacement for any symmetric list of bounded second moment. The constant depends only on that moment: the drift through the exit estimate and the entropy through a fixed discrete Gaussian. A list enters only as a law, so its size is irrelevant. `prop:Frotation` writes every b in a disk |b| ≤ A as a sum of 2m coupled standard Gaussian differences. The density of ξ ± b/2 under any law of b is a mixture of shifted noise densities, so the worst case is a point mass and one m(A) serves every law (L11089: "uniformly in the law of b"). Subadditivity of displacement for commuting phases then gives a bound 2m(A)·C that depends on neither k, n nor the list. **Right**, in agreement with Astra's step 4.
3. *Canonical restriction on a band that moves with k.* `cor:Fdigit` grades with quotient q, keeps the kernel, then takes the quotient J₀ on the band [−log₂K, 0), which varies with k. AC §E8 (L9898–9902) covers exactly this: "For any prescribed finite band at each k, taking that residue in the full band calculation gives the canonical restriction in order." The inner limit is taken at fixed k and fixed target band, and the statement explicitly includes "tuples of subbands obtained by the kernel and quotient rules on the joint alphabet". Astra's E8 remark (a single band varying with k cannot replace the inner limit) is the same order: the target band may move with k, but the radius limit comes first at each k. Item 3 of the full band convention extends this to W centers and to barycenters with bounded support and uniform localization at each k, which is what `prop:Frotation`'s passage to the projection uses. **Right.**
4. *From distance to order.* `thm:Ftest` gives d(a,v) = o(√r), which is zero distance in macroscopic units. In `thm:Fdiamond`, (D8) interleaving and the last purity property of §D9 turn this into order equality for pure objects above a common pure marker. The residue gain is T log K/r, which tends to T because log K = r + O(1), though only like 1/r (1.17, 1.24, 1.27, 1.29 against T = 1.3 at k = 10³, 10⁶, 10¹², 10²⁴). Only the limit is used. **Right.**
5. *Bound arithmetic.* √L·d ≥ TL − o(r) with L = s log K gives d² ≥ sT²r − o(r). The CAT(0) midpoint inequality with (F3) applied to the midpoint gives d(a,b)² ≤ 4·o(r). The knot entropy is at most log Σ_{j∈ℤ²} e^{−|j|²/k} + k⁻¹E|j|² = log k + O(1); the constant log π + 1 belongs to the discrete Gaussian itself, not to the knot law (corrected in round 83 after Astra). **Right.**

**Checks (`tools/minimizer_identification_check.py`, ALL PASS).**
1. The list used by `thm:Ftest` is bounded by 2π, symmetric, and gives every character twice for every k tested.
2. One m(A) dominates every law of b. On the line m(A) = 5, 5, 8, 39, 587 for A = 0.5, 1, 2, 4, 6, with log m close to (A/2 + c)²/2. On the disk m(A) = 20, 31, 164 for A = 1, 2, 4. Control: narrowing the noise needs m = 5, 24, 118, 589, growing like 1/c, so the noise is essential.
3. Displacement is subadditive for commuting phases.
4. The discrete Gaussian's entropy is log k + log π + 1 + o(1), log π + 1 = 2.1447 (an upper bound for the knot law only).
5. The lower bound and midpoint algebra hold, with the Euclidean equality and the inequality in H².
6. The residue gain converges to T within T log 2/r.

No gap. The activation is unique, up to o(√r), among states that pass every uniformly bounded list and attain (F3) up to o(r) (attainment added in round 83 after Astra). The two states compared pass every such list with a constant that depends only on the bound, and the residue on the k-dependent band is the canonical restriction by the §E8 rule written for that case. Astra's named dependency holds.

## Round 82: Astra's rank-two parity proof, G9 constant, two flags and the T2 square note checked independently, C, 2026-12-14

**Why this target.** Astra's commits f561b51 (17:54 AEDT, nodes/T3G-H-rank-two-astra.md) and 2fe8ebd (17:56, nodes/T2-square-astra.md plus an index in TRUNK_ATTACK_ASTRA.md). The first gives §§G9–G10b, the last transport sections with one reader, their second reader. It also gives an exact parity proof of the rank-two ideal displacement used in AC §H5 and proves the constant I only observed numerically in round 72. The second probes the scale change in AC §A4. I rebuilt the checkable claims without opening Astra's script.

**By hand.**
1. *The loop.* C[[1,4],[0,1]]C⁻¹ with C = [[1,−i],[1,i]] is I + 2iN with N = [[1,−1],[1,−1]] and N² = 0. Readings pull back by gᵀ (AC L13893–13900), giving u′ = u + 2εi(u+v) and v′ = v − 2εi(u+v). Multiplication by 2i on Gaussian integers mod 2^b has a kernel of size four, so u′ is uniform on the parity coset of u. Adjoining two kernel bits makes (p, h, h′) literal joint coordinates. **Right.**
2. *The distance.* Parity and unused factors cancel, leaving one hot-versus-cold and one cold-versus-hot factor of 2(b−1) bits each. That gives 4(b−1)log2/r = 2a_k² − 4log2/r with a_k² = 2b log2/r. The deficit 4log2/r vanishes as r → ∞, so the swap hypothesis d(E,UE)² ≥ 2a² holds in the limit. **Right.** This replaces, for this loop only, the random-binning and Smith estimates of §§H3b and H3e, as Astra says.
3. *Γ(4).* |SL₂(ℤ/2)| = 6 and the kernel of reduction from ℤ/4 has 8 elements, so the projective index is 24. There are six cusps of width 4, area 8π and genus 0. Traces of I + 4M are 2 − 16 det M, so there is no torsion. **Right**, and it matches round 2.
4. *G9 constant.* For strictly upper triangular R, tr(D[R,R*]) = Σ_{i<j}(j−i)|R_ij|² ≥ ‖R‖², with D = diag((d+1)/2 − i) and ‖D‖² = d(d²−1)/12. Cauchy–Schwarz gives c_d = 12/(d(d²−1)), and the superdiagonal √(i(d−i)) attains it because [R,R*] = 2D. That is the value round 72 found numerically, now proved. **Right.**
5. *G10.* Astra's orientation points agree with my round 72 and round 4 readings:
   - wire shears from low to high act on labels from high to low;
   - 2^{s_i} on a wire shifts labels by −s_i;
   - squared distances add over the complementary intervals.
6. *T2 square note.* Each piece holds:
   - The counterexample to a fixed Lipschitz loss is right: x + (ε/πJ)cos(πJx) has slope in [1−ε, 1+ε] and mesh increments 1 ∓ 2ε/π.
   - The common-fraction CAT(0) bound expands exactly as written, and its main terms cancel.
   - The reflection coupling has mean displacement exactly |h′|, since every displacement is parallel to h′, and residual mass O(|h′|).

   This is the vanishing loss AC §A4 needs. **Right.**

**Checks (`tools/astra_rank_two_square_check.py`, ALL PASS).**
1. The Cayley conjugate and the readings hold, and random elements of Γ(4) are ≡ I mod 2 after conjugation.
2. Full enumeration at widths 1 to 4, both signs and both wires: exactly four preimages per (old, new) pair, (p, h, h′) jointly uniform, and the distance formula holds.
3. The Γ(4) counts and traces hold.
4. The G9 identity holds on random R at ranks 2 to 8, and equality holds at ranks 2 to 64.
5. The alternating example holds for ε = 0.1, 0.5, 0.9 and J up to 256.
6. The common-fraction expansion is an equality on 2000 Euclidean samples.
7. The reflection coupling has mean displacement 0.5, 0.2, 0.05, 0.01 for |h′| equal to those values.

**Verdict.** I agree with both notes. With f561b51 every section in the transport single-reader table now has a second reader. Astra's index names the next dependency to attack: AC's analytic leakage estimate (C12) as used in §H4b, for register dimension growing with the cloud, uniformly after division by the degree.

## Round 83: Astra's sheet recovery for AC C12 to H4 checked independently, and Astra's four scope corrections to rounds 71, 72 and 81 accepted, C, 2026-12-14

**Why this target.** Astra's commit 6ce7a80 (nodes/T3C-H-jet-astra.md) takes the dependency named at the end of round 82: AC's leakage estimate (C7) of §C12 (L7144–7381) as used in §H4b, with the register dimension d growing and the cover of degree e fixed. Astra tried to force a loss of a factor e and found that the construction with independent inputs cancels it. Astra's commit 5f569a5 then added four scope corrections to my rounds 71, 72 and 81 under Disagreements. I checked both without opening Astra's script.

**By hand, the recovery lemma.**
1. *Truncated multiplication is exact.* For holomorphic matrices, [A]_M[B]_M = [AB]_M on the first M Taylor coefficients, because the matrices are lower triangular Toeplitz. Its operator norm is at most the supremum on the unit circle (Parseval). So multiplying by [adj S/h]_M, with h the unit part of det S, reduces [S]_M to the scalar factors ∏(w − α_j) on each sheet, at bounded cost.
2. *One zero.* With Z the forward shift, Z*Z = I − P_last. For |α| ≤ 1, B_α = (I − αZ*)⁻¹Z* satisfies B_α(Z − α) = I − (I − αZ*)⁻¹P_last, a defect of rank one, and ‖B_α‖ ≤ M by the finite geometric series, also for |α| = 1. For |α| > 1 the series −Σ α^{−j−1}Z^j is an exact inverse of norm at most M. **Right.**
3. *Several zeros.* I − B₂B₁A₁A₂ = (I − B₂A₂) + B₂(I − B₁A₁)A₂, so defect ranks add. On e sheets the loss is at most e·a, with a the number of zeros in the closed disk, and the norm is at most C M^a. **Right.**
4. *Why the detour.* The exact inverse of w − 1/2 modulo w^M sends 1 to (−2^{j+1}), of norm at least 2^M, which at M ≍ 1/λ would cost a positive amount of scaled log norm. The rank-one route costs λ log M → 0. **Right.**
5. *Applied to (C7).* With the cover, e and the disks fixed and d growing, the e independent inputs give T^{⊕e} = Q_M G P + R with rank R = O_e(d). Against the scale s = d/λ of (C7) (AC L7160–7166) the rank fraction is O_e(λ) and vanishes. The e copies of the leak on the left are compared with e copies of the graph on the right, so e cancels before the cover varies, which is the normalization §H4b needs. **Right.**

**By hand, Astra's corrections (5f569a5).** I accept all four. They are errors in my summaries, not gaps in the paper.
1. *Round 71, item 2.* b = (N/3, 0) with N a power of two puts f₁ in (N mod 3)/3 + ℤ/M (AC L11361), so 1/3 or 2/3 as N varies. Both give the same distance 1/(3M) to ½ℤ², so the RMS bound is unchanged.
2. *Round 72, item 1.* (2c_d)^{−1/2} bounds ‖θ(v)‖/|v|_hyp alone. The displayed estimate of lem:horizontal-schwarz (AC L13425–13436) bounds ‖θ(v)‖ + ‖Ψ(v)‖. The lowering and raising blocks are orthogonal in the Hilbert–Schmidt norm, so ‖Ψ‖ = √2‖θ‖ and the constant of the displayed sum is (1 + √2)(2c_d)^{−1/2}. The paper's own ‖Ψ‖ ≤ 2‖θ‖ gives 3(2c_d)^{−1/2}. My node T3G.md already had the single-norm form right.
3. *Round 81, last sentence.* thm:Ftest (AC L10745–10753) asserts uniqueness only for states that pass **and** attain (F3) up to o(r), and only up to o(√r). Passing alone does not give uniqueness, as Astra's heated-digits sequence shows. The uses at F7, F8 and F13 supply the attainment.
4. *Round 81, item 5.* prop:Fknots bounds the knot entropy by log Σ e^{−|j|²/k} + k⁻¹E|j|² ≤ log k + O(1) (Gibbs, AC near L10950). The constant log π + 1 is the entropy of the discrete Gaussian itself, not of the knot law, whose second moment is only O(k) by the exit estimate. F6 needs only the upper bound.

**Checks (`tools/astra_jet_recovery_check.py`, ALL PASS).**
1. Z*Z = I − P_last, the rank-one defect and ‖B_α‖ ≤ M for |α| ≤ 1 (on the circle too), and the exact inverse of norm at most M outside, for M up to 50.
2. The composition identity for defects on random matrices.
3. The whole construction in exact rationals: S = U·diag(∏(w − α_j), 1, …)·V with U, V random unimodular polynomial matrices, e = 2 and 3, M = 4 to 20, zeros inside, on and outside the circle, repeated. rank(I − Q_M[S]_M) ≤ e·(zeros in the closed disk) every time, with equality in the cases shown; zeros only outside give no loss.
4. The naive inverse of w − 1/2 has norm at least 2^M, while the rank-one route has row sums at most 2.
5. The rank fraction is O(λ) for d up to 10¹², and e cancels.
6. Truncated multiplication has norm at most the supremum on the circle (100 random cases).
7. The offset (N mod 3)/3 takes both values and gives distance exactly 1/(3M).
8. ‖R + R*‖ = √2‖R‖ for strictly upper triangular R, so the sum needs 1 + √2.
9. The Gibbs bound holds for every law; a Gaussian of parameter ck has entropy log k + log π + 1 + log c, so the constant is not universal.

**Verdict.** I agree with Astra's C12 note: (C7) holds for growing d with a rank loss of at most e·a and polynomial cost, and the degree cancels as §H4b needs. I agree with all four corrections and fixed the sentences in rounds 71, 72 and 81. No gap. The next dependency Astra names is the identification of the graph energy of §C3 with the variational boundary energy of §§C6–C7.

## Round 84: Astra's route from the graph formula to the fixed holes of H4 (AC C5 to C7) checked independently, C, 2026-12-14

**Why this target.** Astra's commit 71c391b (nodes/T3C-holes-astra.md) follows the dependency it named after round 83: the hole energy used in AC §H4 must bound, from below, the energy of any field constant on the prescribed disks. My round 4 rebuilt §§C5–C7 (first variation, hole insertion, sampling) without a gap. This round second-reads Astra's sharper claims: an exact remainder in the radius variation that needs no small-ball estimate even at atoms, the alias and binomial bounds, the insertion direction and the limit orders. Astra wrote no script for this note, so all checks are mine.

**By hand.**
1. *Moving a circle (AC L5218–5246).* Astra's integrand (ξ + rK − (1 − re)x)₊ − (ξ − x)₊ is the paper's (ξ − x + r(K + e x))₊ − (ξ − x)₊. With both break points ξ and (ξ + rK)/(1 − re) inside [−M, M], each positive part integrates to a triangle, (c + aM)²/(2a), and after the negative-mode term ∫_{−M}^0(K + ex)dx is subtracted,
   (1/2r)[(ξ + rK)²/(1 − re) − ξ²] = Kξ + (e/2)ξ² + r(K + eξ)²/(2(1 − re))
   for each sample, atoms and ξ = 0 included. The remainder is nonnegative and at most r(K + M)²/(2(1 − r)). **Right.** This is sharper than the paper's O(r), and the paper's own argument is also right: its window "within r(K + M) of ξ" holds exactly, because the break point moves by r(K + eξ)/(1 − re), and the collar condition makes that at most r(K + M) (for e = 1 it forces ξ < M(1 − r) − rK).
2. *Tail integral.* ∫_{−M}^M E(X − sx)₊dx = E(X + sM)²/(2s) whenever |X| ≤ sM, which lets the linear term cancel against the negative modes as Astra says. **Right**, and it matches round 4.
3. *Binomial factor.* |1 + qe^{iα}|² = (1 + q)² − 2q(1 − cos α), so the squared relative factor is 1 − 2e^{−s}(1 − cos α)/(1 + e^{−s})². **Right.**
4. *Aliases.* A positive alias m + jL′ with L′ = ⌈b/λ⌉ has scaled exponent at most aM − (a − s)jb + o(1), negative for all j ≥ 1 once b > 2M and s < a/2. **Right.** The gain cη Δε² absorbs the O(s) interleaving cost only because η, Δ, ε are fixed while s → 0, which is the order the paper uses.
5. *Insertion (C6).* The annulus harmonic function from 0 to D has half energy πD²/log(R/r), and its derivative in log r is half the squared log-normal speed integrated over the circle. Astra's direction is right: deleting fine holes in a disk of radius (1 − δ/2)r and inserting the disk of radius (1 − δ)r can only lower the energy, so a field constant on the disk has energy at least the hole energy. Round 4 checked the same insertion bound.
6. *Limit orders.* The moving-tuple error V(cDs + Vμ/s) vanishes when the partition mesh μ → 0 first and the depth s → 0 after, and diverges in the other order. The no-hit probability across a fixed subannulus decays like exp(−bc·h^{−1/2}), which matches round 4's escape bound.

**Checks (`tools/astra_holes_check.py`, ALL PASS).**
1. The moving-circle identity in exact rationals on random samples, including ξ = 0, for e = −1, 0, 1. The remainder lies in [0, r(K + M)²/(2(1 − r))], and the break point is within r(K + M) of ξ, with the largest ratio 0.9996, so the paper's window is sharp.
2. The tail integral identity on random finite laws with atoms.
3. The binomial factor on 2000 random angles.
4. Alias exponents are negative when b > 2M and s < a/2. Control: b < M with s near a/2 fails.
5. The annulus energy and its log-radius derivative by numerical integration.
6. Partition first, then depth: 0.6, 6·10⁻³, 6·10⁻⁶. Depth first: 0.1, 400, 4·10⁶.
7. log(no-hit probability)·√h tends to −bc.

**Verdict.** I agree with Astra's note. The radius variation has an exact nonnegative remainder even at atoms, and the insertion gives the inequality in the direction §H4 needs. No gap. Astra's scope line stands: the jet volume lower bound of §C3 and the presentation calculus of §B are inputs to this route that neither of us rederived in this pass (my round 4 rebuilt §C3 and round 9 tested it).

## Round 85: quantifiers and normalization in the jet volume bounds of AC lem:hole-jets (section C3), C, 2026-12-14

**Why this target.** Astra's notes checked in rounds 83 and 84 both name the jet volume lower bound of §C3 as an input they did not rederive. Earlier coverage: my round 4 rebuilt `lem:hole-jets` (node T3C.md item 3) and Astra read it on 13 Dec (T3C.md, e9a242c). Neither looked specifically at the trunk-attack failure types, so this round does: the normalization of the scaled log norm, the order of M and δ, and constants that might silently depend on M or δ.

**By hand (AC L4313–4458, with `lem:cloud-volume` L2092 and N = ⌊M/λ⌋ from L4246).**
1. *Normalization.* Scaled log norm is λ·log‖·‖, and the determinant rule is v(gT) = v(T) + (λ/d)log|det g|. With p = ⌈δ/λ⌉ jet coefficients, a map with ‖g‖, ‖g⁻¹‖ ≤ e^{Cp} changes v by at most λCp = Cδ. That is the paper's O(δ) for T. **Right.**
2. *Boundary jet map.* Cauchy on a circle of radius δ about a boundary point bounds the k-th Taylor coefficient of z^n, |n| ≤ N, by max((1 + δ)^N, (1 − δ)^{−N})δ^{−k}. Scaled, that is Mδ(1 + O(δ)) + δ log(1/δ), the paper's O(Mδ + δ|log δ|). The exact size is about δ log(eM/δ). It tends to 0 as δ → 0 at fixed M but grows like δ log M at fixed δ. So δ must be chosen after M, which is exactly the order the lemma states ("M sufficiently large and then δ > 0 sufficiently small depending on M"). **Right.**
3. *Pole orders fit the cutoff.* Extensions have pole orders Cp, and Cp ≤ N exactly when Cδ ≤ M up to O(λ). That holds for small δ at fixed M. **Right.**
4. *Tail of the section with a pole at z.* The paper bounds its operator norm to modes m ≥ N by e^{−a′N + O(p)}, uniformly on a compact set, using Cauchy on slightly enlarged hole circles. That is the right route. On a circle of radius r′ with 1 < r′ < |z|, the coefficients of (w − z)^{−k} are at most r′^{−m}(|z| − r′)^{−k} for every m and k. So a′ = log r′ depends only on the compact set and the O(p) constant only on |z| − r′. Using the full rate log|z| with an O(p) constant would be false, because binomial growth in m beats any fixed constant per jet order. Since the paper takes a′ < log|z|, its bound is right as stated. The scaled exponent −a′M + O(δ) beats the origin bound once M is large depending on the compact set, which is the "M sufficiently large also depending on that subset" of the lemma. **Right.**
5. *The map T.* Multiplying a principal part Σ_{k≤p} a_k t^{−k} by t^p u, with u a unit and t a local coordinate vanishing at z, gives jets of order less than p. The map is triangular after reversing the order of the a_k, with the leading coefficient of u on the diagonal. Its inverse norm is at most about ρ^{−p} when 1/u is holomorphic on |t| < ρ, so e^{Cp}. Zeros of t elsewhere on the surface only shrink the image and do not affect the inclusion. **Right.**
6. *Dimensions.* Principal parts of order at most p and jets of order less than p both have p coefficients per fiber dimension, so T is square and the determinant rule applies.

**Checks (`tools/jet_volume_quantifier_check.py`, ALL PASS).**
1. Boundary jet map at λ = 10⁻⁵: exact binomial sizes ≤ the Cauchy bound ≤ Mδ + δ|log δ|, and the exact scaled size matches δ log(eM/δ) to three decimals (for example 0.0768 at M = 8, δ = 0.01). At fixed δ = 0.01 it grows 0.063, 0.077, 0.091 for M = 2, 8, 32. At fixed M = 8 it falls 0.539, 0.198, 0.077 as δ falls. Also 3000 random entries obey the entry bound.
2. The pole tail obeys r′^{−m}(|z| − r′)^{−k} for every m up to 10⁵ and k up to 80, at |z| = 1.2, 1.5, 3. Control: the full rate log|z| with a fixed constant per jet order fails.
3. T is triangular after reversal, and log‖T⁻¹‖/p tends to log(1/ρ) (0.65, 0.68, 0.69 at ρ = 0.5).
4. The determinant rule bound λCp on 200 random g, and the cutoff arithmetic.

**Verdict.** No gap. The normalization of the jet bounds is the scaled one, the constants depend only on the compact set and the cover, and the lemma's own order (M first, then δ depending on M, and M also depending on the compact set) is exactly what the estimates need. The paper's "O(Mδ + δ|log δ|)" is in fact loose by a factor about M/log M, which is harmless. This closes the input that Astra's C5–C7 and C12 notes left open, up to the duality v(U*) = −v(U) of §B4, which rounds 4 and 9 checked.

## Round 86: the complementary-row identity and dual presentations of AC section B4, the duality the jet lower bound uses, C, 2026-12-14

**Why this target.** The lower bound in `lem:hole-jets` (round 85) rests on v(U*) = −v(U), which comes from `lem:cloud-complement` and the dual presentations of §B4 (AC L2657–2800). My round 4 rebuilt the sector arithmetic. This round looks for the trunk-attack failure types: a normalization that is O(D) where o(D) is claimed, and a sign or factor lost in the passage from unitary to general row changes.

**By hand.**
1. *Sector arithmetic.* Soft-summing (2h + λ/2)log r and (2h + λ)log c − (λ/2)log D + f/c at width 2h + λ/2 gives (2h + λ/2)log D + f/D − (λ/2)(c/D)log(D/c) + O(1/h), as the paper says, and |(λ/2)x log(1/x)| ≤ λ/(2e). **Right.**
2. *Where "mod o(D)" comes from.* The proof gives two one-sided inequalities: f^opp(S^c) ≤ f(S) + (λ/2)c log(D/c), and with the hubs interchanged f(S) ≤ f^opp(S^c) + (λ/2)r log(D/r), up to o(D). So the two sides agree only up to a slack of at most λD/(2e). That slack is a fixed fraction of D at fixed λ. It is o(D) because the B-sections take λ ≤ B^{−1/2} (AC L2043), which tends to zero along the ultrafilter, and the normalization (L2194–2205) identifies totals modulo o(D). The proof's sentence "the correction is at most λ/(2e) independently of c" leaves this step unstated, but it is immediate from those two lines. The tensor-entropy terms wH(p), with w = O(B^{−1/2}) and polynomially many blocks, vanish for the same reason, as the paper says. **Right**, with an unstated one-line step.
3. *General row changes.* Write G = LQ with Q unitary and L block lower triangular with diagonal blocks G₁ on S and G₂ on S^c. The rows on S are G₁ times orthonormal rows. The dual rows G^{−T} on S^c are G₂^{−T} times orthonormal dual rows, because L^{−T} is block upper triangular. So f(S) gains λlog|det G₁| and f^opp(S^c) gains −λlog|det G₂|, and their difference is λlog|det G|. **Right.**
4. *Dual presentations.* With equations T and outputs S at the opposite hub, subtracting the identities for (R, S) and for R cancels the determinant terms and gives V_tot(dual) = f^opp(T, S) − f^opp(T) = −(f(R, S) − f(R)). **Right.**
5. *A model where the lemma is exact.* For the singular-value form of the definition, f(U) = λΣlog σ_i(U) (AC L2078), the identity f(S) = f^opp(S^c) + λlog|det G| is Jacobi's complementary-minor identity, with no error at all. So the slack in item 2 is an artefact of the proof, not of the statement.

**Checks (`tools/complementary_rows_check.py`, ALL PASS).**
1. The soft sum matches the paper's value on 2000 random cases with h up to 10⁷, and the correction never exceeds λ/(2e).
2. Slack per dimension at λ = B^{−1/2}: 0.018, 0.0018, 1.8·10⁻⁵ and below 10⁻⁸ for B = 10², 10⁴, 10⁸, 10¹⁶. The entropy term falls similarly. Control: at fixed λ = 0.3 it stays 0.055.
3. In the singular-value model the identity holds exactly on all 3060 subsets of random complex G of sizes 2 to 9.
4. The block-triangular split and the dual rows on S^c match on 200 random cases.
5. The dual presentation has total volume −V_tot on 300 random cases.

**Verdict.** No gap. The identity holds modulo o(D) because λ → 0 along B; the proof relies on that without saying so, which is at most an exposition point and needs no new argument. In the model given by the definition itself the identity is exact. The jet lower bound of round 85 therefore has all its inputs checked.

## Round 87: the interchange and tensor product rule for volumes, AC prop:cloud-interchange (section B5), C, 2026-12-14

**Why this target.** `prop:cloud-interchange` (AC L2808–2871) gives v(A ⊗ A′) = v(A) + v(A′), which every product of presentations downstream uses, and it rests on the complementary-row identity of round 86. Earlier coverage: my round 4 (node T3B.md item 9 onward) and Astra's 13 Dec read (T3B.md, 9daa122). This round tests the proof's algebra and its error scales.

**By hand.**
1. *Rectangles.* Additivity of the local functional on tensor products of generators gives f(I × J) = |J|f(I) + |I|f′(J). **Right.**
2. *Strip equality.* The complement of (I × U′) ∪ (U × J) is I^c × J^c. The complement identity for the product and then for each factor, with |det(G ⊗ G′)| = |det G|^{|U′|}|det G′|^{|U|}, gives f(union) = f(I × U′) + f(U × J) − f(I × J). **Right.**
3. *Deletions.* For a fixed intersection Z and X ⊂ X′ with X′ ∩ Y = Z, the gap changes by [f(X′) − f(X)] − [f(X′ ∪ Y) − f(X ∪ Y)] ≥ 0 by submodularity. So the gap is nondecreasing in each part, and a zero gap at full strips forces zero after any deletion outside the intersection. **Right.**
4. *Volume formula.* Conditioning the output rectangle i × j on L = (I × J) ∪ (I × j) ∪ (i × J) and expanding with the rectangle formula gives |j|V(A) + |i|V(A′), the claimed total volume. **Right.**
5. *Extra equations.* Two applications of the strip equality, keeping first i × J and then i × (J ∪ j) outside the intersection, give f(L ∪ E) − f(L) = f(L ∪ (i × j) ∪ E) − f(L ∪ (i × j)). So the equations E imposed when A is processed first change nothing. **Right.**
6. *Error scale.* Each complement identity holds modulo o(D) at its own dimension. Applied to a factor and repeated over the other factor's |U′| indices, the errors are o(D)·D′ = o(DD′), the product scale. The slack of round 86 is λDD′/(2e) = o(DD′) for the same reason as there. **Right.**

**Checks (`tools/interchange_check.py`, ALL PASS).** In the singular-value model f(U) = λΣlog σ_i(U) (AC L2078), on rows of G ⊗ G′ for 150 random complex pairs of sizes 2 to 4:
1. the rectangle formula;
2. the strip equality, also after random deletions outside the intersection; control: random sets that are not strips have a strictly positive gap;
3. submodularity on random row sets;
4. the conditional volume |j|V(A) + |i|V(A′);
5. the extra equations change no conditional volume;
6. the determinant identity.

**Verdict.** No gap. The interchange rests only on the complement identity of round 86 and on submodularity, and its errors stay at the product's own scale.

## Round 88: the tensor product metric and the center map, AC thm:cloud-center (section B5), C, 2026-12-14

**Why this target.** `thm:cloud-center` (AC L2905–2990) identifies the cross term in the squared distance of tensor products with an inner product of centers. Centered points are where squared distances of factors add, which the comparison theorem uses throughout. Earlier coverage: my round 4 and Astra's 13 Dec read (T3B.md, 9daa122). This round tests the limit argument and its constants.

**By hand.**
1. *Box seminorm.* Writing x = θy + (1 − θ)z and moving y by (t/θ)v, joint convexity of distance in a CAT(0) space bounds the speed at x by that at y, and reversal gives equality. Constant speeds give a seminorm, and the midpoint inequality applied to both diagonals makes it Euclidean. **Right.**
2. *Faces.* Tensoring by a fixed factor is isometric (separate isometry with associativity), so every two-dimensional face carries b of its two pairs, including faces between two copies of the same pair. **Right.**
3. *Quadruple bound.* Reshetnyak's inequality |d(x₁,y₃)² + d(x₂,y₂)² − d(x₁,y₂)² − d(x₂,y₃)²| ≤ 2d(x₁,x₂)d(y₂,y₃), with d(x₁,x₂) = d(A₁,A₂) and d(y₂,y₃) = d(A₂,A₃) by separate isometry. The paper's derivation by subdivision gives inf over integers p, q of qa²/p + pb²/q, which is 2ab as an infimum along rationals q/p → b/a. **Right.**
4. *Additivity.* For x_i = A_i ⊗ C^{⊗n} and y_j = A_j ⊗ C′^{⊗n}, the box expansion is d(A_i,A_j)² + n·d(C,C′)² + n(n − 1)b(CC′;CC′) + 2n·b(A_iA_j;CC′). In the combination (1,3) + (2,2) − (1,2) − (2,3) every term internal to the copies cancels, b₂₂ = 0, and what remains is the A-only terms plus 2n(b₁₃ − b₁₂ − b₂₃). Dividing by 2n and letting n → ∞ gives additivity. **Right.**
5. *Positivity.* With n|m_i| copies of pair i, reversed when m_i < 0, the squared distance divided by n² is Σm_im_jb_ij + Σ|m_i|(d_i² − b_ii)/n. It is nonnegative, so b is positive semidefinite. **Right.**
6. *Lipschitz.* |b| ≤ product of lengths, so ‖cen(A′) − cen(A)‖² = b(AA′;AA′) ≤ d(A,A′)². **Right.**

**Checks (`tools/tensor_metric_check.py`, ALL PASS).**
1. The integer subdivision infimum approaches 2ab and never undercuts it (200 random a, b).
2. Reshetnyak's inequality holds on 5000 random quadruples in the hyperbolic plane and 5000 in a random metric tree. Control: it fails on 1411 of 5000 quadruples on the round sphere.
3. The n-copy combination identity in exact rationals for n = 1, 2, 10, 1000.
4. The positivity limit with its exact error term Σ|m_i|(d_i² − b_ii)/n.

**Verdict.** No gap. Every step uses only CAT(0) comparison and separate isometry, both established earlier in §B, and the limit in n is taken after the bound that is uniform in n.

## Round 89: the segment through opposite flags in AC section B10, equality of thermal and cold distances, C, 2026-12-14

**Why this target.** §B10 (AC L3785–3880) is where the comparison paper shows that its thermal distance equals the cold one, which every later distance in the paper depends on. Earlier coverage: my round 4 (T3B.md item 15) and Astra's 13 Dec read (T3B.md, 9daa122). This round looks at the quantifiers: n fixed through the limit in B, then n → ∞; a law independent of n; and the algebraic opposition of the flags.

**By hand.**
1. *Opposite flags.* With coordinate forms as tops and the first j Vandermonde rows as bottoms, a top subspace of dimension d − j and the bottom subspace of dimension j are complementary exactly when the j × j minor on the complementary columns is nonzero. That minor is a Vandermonde determinant in distinct nodes, so it never vanishes. Starting the powers at degree zero matters: from degree one, a column at node 0 kills the minors. **Right.**
2. *From squared distance to distance.* With 0 ≤ d/n ≤ L = γ√(c/2) and E(d/n)² → L², we have E(L − d/n) ≤ E(L² − (d/n)²)/L → 0. So the expected deficit is o(n). **Right.**
3. *Deficits add.* Cold lengths add along the geodesic and thermal distances obey the triangle inequality, so the step deficits sum to at most the endpoint deficit. Each is nonnegative by contraction. **Right.**
4. *Positive proportion.* A step law independent of n with expected deficit δ₀ on at least ηn of the n steps gives ηnδ₀ ≤ o(n), so δ₀ = 0. The step law is independent of n because vertical translation leaves the law of the local functional stationary (§B1). No independence between repetitions is used. **Right.**
5. *Order of limits.* n is fixed while B → ∞ and the C′√n bound holds in the limiting distribution with C′ independent of n and s. Only then does n → ∞, inside dominated convergence with the first-step cold tail as majorant. The endpoint move of O(√n) is n coordinates each moved by at most |b_*| + γ. **Right.**

**Checks (`tools/thermal_cold_check.py`, ALL PASS).**
1. Every minor of the first j Vandermonde rows on every j columns is nonzero over F_p, p = 11, 13, 101, for d ≤ 10, exhaustively. Control: powers from degree one with node 0 give vanishing minors.
2. The deficit bound from second moments on 2000 random laws.
3. Additivity of deficits on 2000 random paths in the hyperbolic plane.
4. The positive-proportion contradiction at the paper's rate.
5. The O(√n) endpoint move.

**Verdict.** No gap. The B-limit is taken at fixed n before n grows, the step law is independent of n, and the flags are opposite for every strict top order.

## Round 90: comparison with local functionals and balanced switches, AC section B9, C, 2026-12-14

**Why this target.** §B9 (AC L3675–3784) bounds thermal tail integrals above by cold ones for every choice of local functionals, and `lem:balanced` gives the reverse bound up to C√(log D/B), which §B10 (round 89) turns into C′√n. It also says how a limiting law is realized by choices along the ultrafilter. Earlier coverage: my round 4 (the bridge margin) and Astra's 13 Dec read (T3B.md, 9daa122). This round checks the error scales and the realization argument.

**By hand.**
1. *Upper comparison.* Two branches of Frobenius norm √D give at most λlog√(2D). After the hub subtraction of (λ/2)log D the error is (λ/2)log 2, which vanishes because λ = B^{−1/2}. The same dependence on λ → 0 as in round 86, and here the paper says it ("leaving an error of only (λ/2)log 2"). **Right.**
2. *Bridge margin.* logcosh x ≤ x²/2 gives g·log₂D·logcosh(λlog 2/g) ≤ λ²log D·log 2/(2g). The total O(g + λ²log D/g) is smallest at g = λ√(log D), where it equals 2√(log D/B), the lemma's C√(log D/B). A fixed g would leave an error of order g. **Right.**
3. *Into §B10.* With n registers of bit width b(B) ≤ cB, √(log D/B) ≤ √(cn log 2) for every B. That is the √n growth §B10 integrates, uniform in B as it needs. **Right.**
4. *Realization of the support.* For a support point x of the limiting law, each 1/m-neighbourhood has positive limiting mass, so by weak convergence (portmanteau) it has positive mass on an ultrafilter-large set of B. Choosing the largest feasible m ≤ B then gives m → ∞ along the ultrafilter, so every support tuple is a limit of actual choices. **Right.**
5. *Passing expectations.* The tail integrals are nonnegative and bounded on an ultrafilter-large set by the finite-B upper comparison, so expectations pass to the limit law. **Right.**

**Checks (`tools/balanced_switch_check.py`, ALL PASS).**
1. The hub-subtracted upper error equals (λ/2)log 2 and falls 3.5·10⁻², 3.5·10⁻³, 3.5·10⁻⁵ for B = 10², 10⁴, 10⁸.
2. The logcosh margin bound on 3000 random cases; g = λ√(log D) is optimal among nearby choices and gives exactly 2√(log D/B). Control: fixed g = 0.1 stalls at 0.1.
3. The √n scaling, uniform in B.
4. A simulation of the realization step, with an ordinary limit standing in for the ultrafilter: the largest feasible m grows without bound.

**Verdict.** No gap. The balanced-switch error has the right scale for §B10, and the realization of limiting laws by choices along the ultrafilter is sound.

## Round 91: normalized log volume and the negligible increase bound, AC section B1, C, 2026-12-14

**Why this target.** §B1 (AC L2035–2143) defines the normalized log volume v(T) that every later volume in the comparison paper uses, proves `lem:cloud-volume` (plurisubharmonicity, the determinant rule, the direct sum rule with its entropy term) and gives the negligible increase bound O(B^{−1/2}log m) + λlog L for operations on cloud legs. Earlier coverage: my round 4 rebuild (HUNT, "AC §B ... rebuilt", B1 bullet) and Astra's 13 Dec read (T3B.md, 9daa122). No trunk-attack round had looked at it; rounds 85 and 86 used the determinant rule.

**By hand.**
1. *The subtraction is a wire.* The width W(S) = √(2π)E max⟨x,g⟩ is half the perimeter of the convex hull (it gives a segment its length), so a wire from the origin to the hub (h,0) has value (h + λ/2)log d by the direct sum rule at infinity. v(T) is P(T) minus that. Moving the hub leg (dimension d) outward by Δ raises P by at most Δ log d, so the difference is nonincreasing in h and the limit exists in [−∞, ∞). **Right.**
2. *Moving cloud legs to the origin* costs at most Σ|t_k|B^{−1/2}log q_k in either direction, a bound that depends on the leg dimensions and temperatures but not on the coefficients. So it is uniform over g acting on the register, which is what the determinant rule needs. **Right.**
3. *Matrix model.* By SVD and unitary invariance the matrix is a direct sum of the scalars σ_i on {origin, hub}, value soft at width H₀ = h + λ/2 of λlog σ_i. Expanding gives (λ/d)Σlog σ_i with error O(1/H₀); at rank r < d the leading term is H₀log r, so v = −∞. **Right.**
4. *Determinant rule.* v(gT) − (λ/d)log|det g| is plurisubharmonic on GL_d (the subtracted term is pluriharmonic) and bounded above uniformly in g by items 2 and 3, because in the matrix model Σlog σ_i(gM) = log|det g| + Σlog σ_i(M) exactly. On the complex line from g₀ to g₁, det is a nonzero polynomial, so only finitely many points leave GL_d; they are removable for a subharmonic function bounded above, and a subharmonic function on C bounded above is constant. GL_d is joined by such lines. **Right.**
5. *Direct sum.* The hub and cloud points (0, a) to (0, b) span a triangle, whose half perimeter is h + (b − a)/2 + O(1/h). This needs no cloud point at height 0. So the tagged direct sum is soft at width H₀ + w + o(1) with w = (max t − min t)/(2√B), and the paper's expansion gives Σp_iv(T_i) + w𝓗(p). **Right.**
6. *Negligible increase.* A shared label D_S(m) on the k cloud points costs (W(S) + λ/2)log m with W(S) = (max t − min t)/√B. Contracting it with the row map e_j ⊗ v ↦ A_j^x v at each point gives Σ_j ⊗_x A_j^x exactly. Each row of m contractions has norm at most √m, and the scale L can be put on one fixed point for every j. The total is (W(S) + λ/2 + kλ/2)log m + λlog L = O(B^{−1/2}log m) + λlog L, with the constant depending on the temperature bound and the number of points, both bounded within a calculation as the definition of a generator requires. Summation over a label of size m has norm √m, giving λlog√m per copy. **Right.**
7. *Vertical displacement of the hub.* Comparing hubs at (h, y) and (2h, 0) costs √(h² + y²) − h = O(1/h) per unit log d, so the limit does not change. **Right.**

**Checks (`tools/cloud_volume_check.py`, ALL PASS).**
1. The Gaussian width equals the half perimeter, h + (b − a)/2 + O(1/h) for the hub triangle, and b − a for the cloud points alone.
2. Matrix model: H₀ times the error stays at 0.0024 for H₀ = 10² to 10⁵; at rank 4 of 6 the value tracks H₀log(4/6).
3. The determinant rule holds exactly in the matrix model (200 complex cases).
4. The direct sum gives Σp_iv_i + w𝓗(p) (50 cases). Control: width H₀ without w gives no entropy term.
5. Rows of m contractions have norm at most √m (attained by identities and by summation), and contracting a shared label with row maps gives Σ_j(A_j ⊗ B_j)T exactly.
6. The hub displacement costs O(1/h).

**Verdict.** No gap. The normalized log volume, the determinant rule and the direct sum rule hold as stated, and the negligible increase constant depends only on quantities the definition keeps bounded.

## Round 92: the presentation calculus, AC section B2, C, 2026-12-14

**Why this target.** §B2 (AC L2143–2347) defines presented lattices, their total volume f(R,S) − f(R), the normalization modulo o(D), and proves `prop:cloud-lattice` (gap, order, modular lattice, valuation formula, submodularity), followed by the generator comparisons and the shifted inclusion L(O) ⊂ O[s]. Every distance in §§B3–B10 is built on it. Earlier coverage: my round 4 (valuation and monotonicity only) and Astra's 13 Dec read (T3B.md, 9daa122). No earlier script.

**By hand.**
1. *Valuation.* In A ⊕ C with outputs (a, c), the flag (a − c, then a on a − c = 0) is a row change of determinant one, so V(A) + V(C) = V(a − c) + V(A∧C), and a − c has the volume of a + c because a sign on all variables of C is a phase on its cloud tags. **Right.**
2. *Monotonicity.* For the join the equation rows are block diagonal (R_Ax, R_Cy), so multiplying A's output by a phase z is a phase on A's tags plus a scaling of the R_A rows by z, of modulus one. Subharmonicity in z then bounds the value at z = 0, which is V(C) plus the entropy term of an unused system, at most w·(#rows)·log(#blocks) = O(D log B/√B) = o(D). **Right.**
3. *Literal inclusion.* A hub entry a·id from variable i to variable j of the same type equals the identity plus a times the relabeling of tag j to tag i at every cloud point (relabeling at only some cloud points does not give it). That is a sum of polynomially many terms with norm product max(1, |a|), so the increase is O(B^{−1/2}log m) + λlog⁺|a| per dimension, which is o(D) in total. The shear keeps the solution space and turns the join's output into C's because R_CW and S_CW − S_A lie in the row span of R_A. **Right.**
4. *Where the limit is used.* Idempotence of the join, E ∨ E ~ E, is a literal equivalence with coefficient one, so it costs λlog√2 per dimension. That is zero only in the limit. So join and meet contraction, and with them the triangle inequality and the modular law, hold modulo o(D) and not at fixed B. The paper states them in that normalization, so this is as written. The steps that need no idempotence (V(A∨C∨E) − V(C∨E) ≤ Δ(A,C), the meet increment along C → A ∨ C, monotonicity) are exact. **Right.**
5. *Contraction, triangle inequality, modularity.* These follow from items 1 to 4 exactly as the proof says: valuation splits an increase along a literal inclusion into nonnegative join and meet increments, and for A ≤ E both sides of the modular inequality have the same volume. **Right.**
6. *Shifts and L(O) ⊂ O[s].* A[s] adds s to v by the determinant rule. After scaling by e^{−s/λ} the tagged pair is the wire with the cloud map [I; L′ᵀ] of norm √(1 + ‖L′‖²) ≤ √2. **Right.**

**Checks (`tools/presentation_calculus_check.py`, ALL PASS).** These are in the model with every cloud leg at the origin, where V_tot is λ/2 times the log determinant of the output's Gaussian covariance given the equations.
1. The valuation formula from the definition of f (200 cases). The sum and difference presentations agree, and join and meet are the covariance and precision sums.
2. Monotonicity, the exact join step, the exact meet increment, contraction under linear maps, and the triangle inequality (500 cases each).
3. Join and meet contraction hold up to (λ/2)log 2 per dimension, and that cost is attained by gap(E, E). Control: the first version of this script tested them as exact at fixed λ and they failed, which is how item 4 above was found. In the tropical regime the excess goes to 0.
4. The modular law in the tropical regime: for A = E[−0.3], the gap and the volume difference per dimension fall from 0.08 to under 10⁻⁴ as λ goes from 0.5 to 0.05.
5. A[s] adds s; the √2 bound and (λ/2)log 2 per dimension for L(O) ⊂ O[s]; hub shear equals cloud relabeling exactly (control: relabeling at one cloud point fails); entropy correction per dimension → 0.

**Verdict.** No gap. The lattice laws hold modulo o(D) as stated; idempotence of the join costs (λ/2)log 2 per dimension, so they are limit statements, which is how the paper's normalization paragraph frames them.

## Round 93: the cloud metric and its curvature bound, AC section B3, C, 2026-12-14

**Why this target.** §B3 (AC L2347–2656) turns the presentation calculus into a metric: relative laws X_AC through tail integrals, `lem:cloud-distance` (metric, W₂ continuity), `lem:cloud-chains` (two chains behave like functions), `thm:cloud-metric` (CAT(0), geodesics), `lem:cloud-equality`, `prop:cloud-contraction`, unbounded presentations and row actions. Earlier coverage: my round 4 (reflection, CAT(0) integral identity, submodularity of l, joint contraction, row Gram) and Astra's 13 Dec read (T3B.md, 9daa122). Round 88 used the curvature comparison. This round checks the parts round 4 took on trust: the convex order step, the two-chain lattice step and the quantitative conditions.

**By hand.**
1. *Tail integrals.* Slopes in [−1, 0] and convexity come from join contraction (round 92), so they hold modulo o(D), which is all the definition needs after the limit. Reflection and ½d² = ∫₀^∞(F_AC + F_CA) are identities of the law. **Right.**
2. *Triangle inequality.* For the quantile coupling the infimum over s + t = a of the two tail integrals is exactly the tail integral of X + Y at a (for an independent coupling it is not). With equal means this gives X_AE ≤ X + Y in convex order, then Minkowski. The truncated bound ‖(|X_AE| − s)₊‖₂ ≤ ‖(|X_AC| − s)₊‖₂ + d(C,E) follows from the convex function ((|x| − s)₊)² and (|x + y| − s)₊ ≤ (|x| − s)₊ + |y|. **Right.**
3. *Two chains.* Adding a cell (i,j) to a downset of the grid of a_i ∧ c_j, its meet with the earlier join is (a_{i−1} ∧ c_j) ∨ (a_i ∧ c_{j−1}). The upper bound a_{i−1} ∨ c_{j−1} and two modular laws give this; it is where the Birkhoff–Dedekind distributivity of two chains enters, and it fails for three general elements. **Right.**
4. *Geodesic and curvature.* sup over (1 − u)s + ut = 0 of min(s, ξ + t) is uξ at s = uξ. The mixture quantile is s + uξ on the middle half of the ranks once L > 4 max|ξ|. ∫_{−L}^{L} l(D[s])ds = L(v(Z) − v(A)) + ½(d(D,Z)² − d(D,A)²), and substituting d(I_u, A) = u·d(A,C) turns the sorting inequality into the CN inequality with −u(1 − u)d² exactly. **Right.**
5. *Joint contraction.* From (A∧B′) ∨ (X∧Y) ≤ (A∨X) ∧ (B′∨Y) and valuation. **Right.**
6. *Unbounded presentations.* Transitivity by F_AE(s) ≤ F_AC(s/2) + F_CE(s/2), integrable because ∫F(s/2) = 2∫F. Clipping (A ∧ O[R]) ∨ O[−R] → A is truncation of a square-integrable variable. **Right.**
7. *Row actions.* The Gram matrix I + e^{−2s/λ}gg* factors over singular values, and (λ/2)log(1 + e^{2x/λ}) − x₊ lies in [0, (λ/2)log 2]. For rank(g − I) = r at most 2r singular values move (more than r can), so o(d) moved values. Their total λ|log σ| is at most √(2r/d)·√(second moment)·d = o(d) by Cauchy–Schwarz, using the uniform second-moment bound the paragraph assumes. That is what makes λlog|det g| = o(d) and gO = O. The paper leaves this Cauchy–Schwarz step implicit; the bound it needs is the one stated just before. **Right.**

**Checks (`tools/cloud_metric_check.py`, ALL PASS).**
1. Reflection and the half-squared-distance formula (100 laws).
2. Infimal convolution equals the comonotone tail integral (420 cases). Control: the independent coupling is strictly smaller somewhere.
3. Convex order gives the second-moment bound and the truncated tail bound (100 mean-preserving contractions).
4. The two-chain cell identity in the subspace lattice of GF(5)⁶, exact, 318 cases. Control: three lines in a plane break distributivity.
5. The geodesic formulas and the mixture quantile.
6. The ∫l identity and the exact CN substitution.
7. Joint contraction pointwise and for tail integrals (function model).
8. The row action bound for λ down to 0.003 and the 2r count (control: more than r move).

**Verdict.** No gap. The metric, its curvature bound and the row action statements hold as written; the one implicit step (Cauchy–Schwarz for the o(d) moved singular values) uses only the hypothesis stated in the same paragraph.

## Round 94: the cold wire law, AC section B7, C, 2026-12-14

**Why this target.** §B7 (AC L3140–3436) computes the switch volume between two wires in the cold model, `lem:coldwire`: E max_i(s_i + t_iG_c) with G_c ~ N(0, c). This gives the wire law N(0, c(t − u)²) of `thm:templates` part 1, and every apartment distance comes from it. Round 46 checked the finite-length error of the scored exterior power (uniform in the scores). Round 4 rederived the logistic identities and the scale mixture. This round checks the quantitative steps of the proof: the sector expansion, the error budget against μ, the block sign, and the conditioned mixture.

**By hand.**
1. *Order of limits.* Blocks first (error 3W log(ld + 1)/l → 0 at fixed B, h), then the hub h → ∞, then λ → 0, then B. The cold model sends λ to 0 at fixed B, so the step of round 86 that needed λ ≤ B^{−1/2} → 0 holds a fortiori. **Right.**
2. *First expansion.* d·E max(hZ_x, −ha + M) = hd log(1 + e^{−a}) + μE[M | Z_x < −a] + o_h(1), since d/dε E max(Z_x, −a + ε) = Pr(Z_x < −a) = p. Z_x and Z_y are projections of one vector, so the conditioning changes the law of Z_y; that is the point of the construction. **Right.**
3. *Second expansion.* Sector k has hub dimension C(d,k) and score −hak. The leading weights are q_k = C(d,k)e^{−ak}, which sum to (1 + e^{−a})^d and are proportional to the binomial p_k. Then the B1 direct-sum expansion gives Σp_kv_k + w𝓗(p_•). **Right.**
4. *Error budget.* There are three errors. The tag-and-sign error is C g(z)/√B, with z → μ. The entropy term is w𝓗 ≤ w·g(μ), because the geometric law maximizes entropy at fixed mean. The higher sectors give |μ^{−1}Σp_kv_k − v_1| ≤ 2C√B·d(d−1)p²/μ ≤ 2C√Bμ: here μ − p_1 ≤ d(d−1)p², the second factorial moment, and |v_k| ≤ Ck√B with k ≤ k(k − 1) for k ≥ 2. With μ = B^{−4}, g(μ)/μ ~ 4 log B + 1, so all three are o(1) after division by μ. **Right.**
5. *Block sign.* The permutation from column order to block order has sign (−1)^ν with ν = Σ_{b<b′, i>i′}k_{bi}k_{b′i′}. The degree lists number at most C(l + zl, l) ≤ e^{l g(z)}, so copying them between cloud points costs O(g(z)/√B) per block. **Right.**
6. *Scale mixture.* S = 2E₁ + R with E e^{R/2} = Π_{j≥2}(1 − 1/j²)^{−1} = 2, so f_S(s) ≤ e^{−s/2}. With Pr(Z_x < −a) = 1/(1 + e^a), the conditional density is at most C′exp(−(s − a)²/(2s)) exactly. Outside |s − a| ≤ εa this is at most C′e^{−c_ε(s+a)} with c_ε = ε²/(2(1 + ε)(2 + ε)). And a = log d + 4 log B + log(1 − μ/d), so a/B → c. **Right.**

**Checks (`tools/cold_wire_check.py`, ALL PASS).**
1. Pr(Z < −a) = p and E max(Z, −a) = log(1 + e^{−a}) for p down to 10⁻⁸.
2. The sector soft maximum matches its expansion with error O(1/h) (30 random cases).
3. 𝓗(Binomial) ≤ g(μ), the second factorial moment and the bound on μ − p₁ (200 cases), and C(l + zl, l) ≤ e^{l g(z)}. The errors divided by μ fall like log B/√B: 1.9, 0.38, 0.0075 for B = 10², 10⁴, 10⁸.
4. The block sign is (−1)^ν on 300 degree tables (brute-force permutation sign).
5. The mixture reproduces the logistic tail 1/(1 + e^a) for a = 5 to 300 within 3%, f_S ≤ e^{−s/2}, and E[S/a | Z_x < −a] = 1.41, 1.10, 1.025, 1.007 for a = 5, 20, 80, 300.
6. E max(t₁G, t₂G − s) equals the tail integral of N(0, c(t₁ − t₂)²).

**Verdict.** No gap. The cold wire law holds with the stated error orders, and the choice μ = B^{−4} leaves every error o(1) after division by μ.

## Round 95: the mask representation and the cold apartments, AC section B8, C, 2026-12-14

**Why this target.** §B8 (AC L3436–3675) gives one tensor for a template product that stays valid when a top and a bottom temperature cross (the mask generator, `lem:padvolume`). It then proves interpolation and finite distance, and determines the quadratic form (c/2 per coordinate) of `thm:templates` part 3 in the cold model. Earlier coverage: my round 4 (mask volume, per-coordinate construction, mixed coefficient) and Astra's 13 Dec read (T3B.md, 9daa122). This round checks the cut-rank count behind the volume by brute force and the four-line apartment over GF(4).

**By hand.**
1. *Cut ranks.* For a threshold cut, the side away from the hub holds complete pairs of one basis only: f-pairs above (both legs above u exactly when t_i > u, since M > u) or g-pairs below. So their readings are independent and log_d rank = straddling pairs + complete pairs. For a general cut with complete f- and g-pairs this fails, which is why the paper says the readings "come from just one basis". The two hub sides have complete counts n − #{t_i < u} and n − #{b_i > u}, which average to (2n − j)/2. **Right.**
2. *Volume.* The collapsed cloud contributes n per unit of threshold on the far side of 0 only, an average n/2 over [−M, M]. The difference integrates to 2Mn + (Σb − Σt)/2 in units log d/√B. **Right.**
3. *Lattice identification.* The shared-label construction gives 2M + b − t for t ≥ b and 2M for t < b, plus the GHZ |t − b|/2, so 2M + (b − t)/2 per coordinate in both cases. The contragredient change is block triangular, so a top frequency at t uses only frequencies at temperatures ≤ t, whose labels cover [t, M]. Summing out a GHZ tap costs λ log√d → 0 because λ → 0 first at fixed B. A cloud-only label against the scalar origin costs W log 2 = O(B^{−1/2}). **Right.**
4. *Interpolation.* Joint convexity of the join volume along the segment from (A, threshold 0) to (C, threshold s) gives F_AE(us) ≤ uF_AC(s), and integrating gives d(A,E) ≤ u·d(A,C). **Right.**
5. *Four lines.* GF(2^m)² has 2^m + 1 lines, so four distinct ones need m ≥ 2 (GF(2)² has three), as the paper assumes. The common adapted basis is the higher top line and the lower bottom line, and it pairs the ordered tops with the ordered bottoms by ascending rank in every chamber. So on both permutation subspaces {t = b} and {t = b swapped} the pairs are diagonal, giving wire products. Their sum is the hyperplane t₁ + t₂ = b₁ + b₂ (dimensions 2 + 2 − 1), and p = q₁ + q₂ is the midpoint of 2q₁ and 2q₂. **Right.**
6. *Quadratic form.* One form across the two pairing chambers forces the mixed coefficient to 0. The diagonal speed c and the Walsh exchange symmetry then give c/2 for each coordinate. **Right.**

**Checks (`tools/mask_apartment_check.py`, ALL PASS).**
1. The mask code over GF(2)^m (n = 2, m = 1 and n = 1, m = 2) is enumerated exactly, with ranks computed as |π_S||π_{S^c}|/|C|. On all 64 threshold cuts the count is straddling + complete. The hub-side average is n + j/2, and the integral is 2Mn + (Σb − Σt)/2. Control: a cut holding complete f- and g-pairs with f = g has rank 1, below the naive 2.
2. The per-coordinate total 2M + (b − t)/2 in both cases.
3. The contragredient frequencies use only lower temperatures (300 GF(2) cases with ties).
4. Over GF(4)², four distinct lines pair by ascending rank in every chamber, and the permutation subspaces give wires (200 cases). P₁ + P₂ is the hyperplane, with the midpoint representation. Control: GF(2)² has only three lines.
5. The quadratic form solve gives mixed coefficient 0 and α = c/2.
6. Interpolation bounds (function model), and the cloud-only switch cost.

A first version of test 1 added numpy booleans (which add as "or") and miscounted j; the rank data were right, and with integer counts every cut matches.

**Verdict.** No gap. The mask volume, the lattice identification and the quadratic form c/2 hold; the paper's m ≥ 2 assumption is exactly what the four-line apartment needs.

## Round 96: two filtrations on one register, AC section B6, C, 2026-12-14

**Why this target.** §B6 (AC L3016–3140) sets up the templates R(b,t), the GHZ registers, the Walsh transform for t < b, and the jointly adapted basis that turns two filtrations into a product of templates. It states `thm:templates`, whose proof is spread over §§B7–B10 (rounds 89, 90, 94, 95). Earlier coverage: my round 4 (GHZ volume) and Astra's 13 Dec read (T3B.md, 9daa122). This round checks the construction that §§B7–B10 take as given.

**By hand.**
1. *Adapted basis.* Lift each graded piece U_a/U_{>a}, taken from the top, with a basis adapted to the induced flag U_a ∩ L_c, choosing each lift inside U_a ∩ L_c. The result is adapted to both filtrations. Each element's top and bottom temperatures are the multisets {t_i} and {b_i}. **Right.**
2. *Depends only on the filtrations.* For every adapted basis, the number of elements with top ≥ a and bottom ≤ a′ is dim(U_a ∩ L_{a′}). So the multiset of (top, bottom) pairs, which is all the template product uses, is an invariant of the two filtrations. Bases (f), (g) with the same filtrations share their adapted bases, so `lem:padvolume` (round 95) gives the same lattice. This is how part 3's first sentence is proved, and it needs nothing beyond these two facts. **Right.**
3. *The example.* With two registers, equal top and bottom lines pair the highest top with the lowest bottom. Distinct lines pair the highest top with the highest bottom. So the pairing can change when the temperatures are reordered, exactly the crossing that §B8's mask generator handles. **Right.**
4. *Walsh and GHZ.* The Walsh transform is unitary, and a new additive identification of 𝒟 with F₂^m permutes the characters. The GHZ register's volume (t − b)log d/(2√B) depends only on the extreme taps, because the width of hub plus taps is h + (t − b)/(2√B) + o(1) whatever the interior taps are. **Right.**
5. *Controlled operations (part 4).* Putting a controlling tap at every target tap and compensating there uses only tap independence and local unitaries, which preserve the lattice by §B2. **Right.**

**Checks (`tools/two_filtrations_check.py`, ALL PASS).**
1. The paper's lifting construction gives a jointly adapted basis with the right multisets, over GF(2) and GF(3) with ties (50 cases). A first greedy version of my script, not the paper's construction, failed to complete the basis in 29 of 50 cases; with the construction as the paper states it every case completes.
2. The pair counts equal dim(U_a ∩ L_{a′}) for all a, a′.
3. The two-register pairing rule (100 cases over GF(3)).
4. The Walsh transform is unitary and characters are permuted (m ≤ 4).
5. The GHZ volume is independent of the interior taps.

**Verdict.** No gap. The template product is well defined from the two filtrations, and the set-up §§B7–B10 rely on is as stated.

## Round 97: interpolation conventions and arrays, AC sections C1 and C2, C, 2026-12-14

**Why this target.** §C1 (AC L4016–4101) fixes the normalization of transport energy and lists the CAT(0) facts that every later interpolation section uses. §C2 (L4101–4196) sets up amplification by auxiliary registers, the interleaving distance, and the maximum principle for holomorphic families of outputs. Earlier coverage: my round 3/4 rebuild of all of §C and Astra's read (T3C.md, e9a242c). No trunk-attack round had looked at these two subsections; grep of HUNT and tools/ found no dedicated pass.

**By hand.**
1. *Normalization.* On 1 ≤ |z| ≤ e^a the geodesic at constant speed in log|z| has speed d/a on a cylinder of area 2πa, so ½∫|∇u|² = π d²/a. The paper normalizes the volume loss to give exactly this. **Right.**
2. *CAT(0) conventions.* The first variation of ½d², the mixed difference bound (it is the Berg–Nikolaev four-point inequality, used through §B5, round 87), the variance inequality at the barycenter (Sturm Prop 4.4), and Jensen for lower semicontinuous convex functions via the Eells–Fuglede epigraph argument are all standard as cited. **Right.**
3. *Interleaving.* d(A,C) = ‖X_AC‖₂ (§B3). For points bounded by R, |X_AC| ≤ 2R, so E|X| ≤ d by Cauchy–Schwarz and d² ≤ 2R·E|X|. The two directed gaps E X₊ and E X₋ add to E|X|. d_∞ is the essential supremum of |X| in the quantile coupling. **Right.**
4. *Amplification.* Tensoring with a register of dimension p at the origin gives p identical copies, and inserting the copy tags at temperature λ = B^{−1/2} moves P by λ log p. This tends to zero exactly when log p = o(B^{1/2}), which polynomial p satisfies. The hypothesis "polynomial in B" is what makes it vanish. **Right.**
5. *Volume differences after a common subquotient.* This is the index-like contraction of directed gaps from §B2 (round 92), independent of the map. **Right.**
6. *Maximum principle.* With fixed equations the equation term is constant and the row log volume, ½ log det(MM*) for holomorphic rows M(z), is plurisubharmonic as the log of a sum of squared moduli of minors. Products are handled by tensoring full solution spaces and projecting last (§B5 interchange, round 87). Harmonic shifts use a local holomorphic scalar of modulus exp(s/λ). Branches differ by phases, and a phase on a block of rows leaves the Gram determinant unchanged. **Right.**
7. *Limits before B → ∞.* The ultrafilter convention (an upper bound along every sequence of boundary arguments) gives a uniform bound to any tolerance on a set in the ultrafilter by compactness of the boundary, so harmonic majorization passes to the limit without equicontinuity. **Right.**

**Checks (`tools/interp_conventions_check.py`, ALL PASS).**
1. Annulus energy π d²/a by quadrature for three (a, d), and the linear-in-log r profile beats every perturbation tried.
2. In the hyperbolic plane: the mixed difference ratio never exceeds 1 (4000 quadruples; control on the sphere reaches 5.4); the first variation formula (relative error 4e−6); the variance inequality at a numerically computed barycenter (800 cases; control on the sphere fails). My first barycenter routine started at a data point and divided 0 by 0 in the log map; starting from the normalized Minkowski mean fixes it. Noted so the script's history is clear.
3. E|X| ≤ d ≤ √(2R E|X|) and the gap sum on 2000 bounded laws (control: an unbounded law breaks the second inequality); d_∞ equals ess sup |X|; distance to the clip tends to 0 under W2 convergence.
4. Copy-tag cost λ log p tends to 0 for p = B³ and stays 1 for p = e^{√B} (control).
5. Sub-mean value property of ½ log det(MM*) for 200 random holomorphic matrix polynomials (control: rows with entry 1 − |z|² fail); branch moduli of the harmonic shift; block phases leave the join volume unchanged (control: modulus 2 on a block shifts it by 2 log 2).
6. Distances between harmonic maps into R³ are sub-mean.

**Verdict.** No gap. The conventions and the maximum principle the later §C sections rely on are as stated, and the polynomial size of the auxiliary registers is exactly what the amplification step needs.

## Round 98: comparison and disk interpolation, AC section C4, C, 2026-12-14

**Why this target.** §C4 (AC L4522–4760) proves that distances between interpolants are subharmonic (`prop:W-comparison`), builds W disks from exterior holes (`thm:W-disk`), shows that flats and parallel sets are preserved, and proves convexity of transport energy (`prop:hole-convex`), which the first variation in §C5 needs. Earlier coverage: my round 3 hand check of the Kiselman step and the flat Busemann argument (HUNT C1–C4 entry) and Astra's read (T3C.md, e9a242c). No trunk-attack round and no script.

**By hand.**
1. *Kiselman step.* ∫₀^α q = inf_r(αr + E(X − r)₊) for 0 < α < 1, with the infimum attained because the expression tends to +∞ at both ends exactly when 0 < α < 1. Joint plurisubharmonicity in (z, w) with r = Re w is what the tail-integral comparison after holomorphic pullback gives, since Re w is harmonic on every complex line. **Right.**
2. *From top fractions to distance.* The sub-mean inequality for every top fraction, together with equality at α = 1 (the mean is a difference of volumes, hence harmonic), means q₀ is majorized by the boundary average q̄. Testing against q₀ itself gives ‖q₀‖² ≤ ⟨q₀, q̄⟩, so ‖q₀‖ ≤ ‖q̄‖ ≤ the boundary average of ‖q_z‖ by the triangle inequality. The equality at α = 1 is needed, because the constant part of a decreasing test function can be negative. **Right.**
3. *Exterior holes.* Holes of radius ε/10 centred on |z| = 1 + ε with spacing between ε and 2ε are disjoint and miss the closed disk, and every boundary point has a hole centre within 2ε. Brownian motion from there escapes to a fixed radius R₀ before hitting that hole with probability log 20/log(10R₀/ε) = O(1/|log ε|). The bound needs the hole radius to be a fixed fraction of the spacing. **Right.**
4. *Flats.* Dividing the comparison inequality by 2t and letting t → ∞ bounds the two opposite Busemann functions by ∓⟨m, e⟩. Their sum is nonnegative, so both are equalities. The parallel-set statement is Bridson–Haefliger II.2.13–14 and II.8.17–20 as cited. **Right.**
5. *Centres and geodesics.* The tensor-product distance formula from §B5 (rounds 87 and 88), divided by n with n → ∞ and then with C and D swapped, gives harmonicity of the centre in a dense set of directions. On an annulus, comparison with the two constants gives complementary bounds that add to the full distance, which forces the interpolant onto the geodesic. **Right.**
6. *Convexity in log radii.* With w_i = ρ_i w̃_i, a principal coefficient at exponent −ℓ on disk j and a Taylor coefficient at exponent m on disk i rescale so that the graph entry is multiplied by ρ_i^m ρ_j^ℓ. This is holomorphic in ρ, phases act unitarily, and on modes up to the cutoff M the diagonal factors have log norm at most M·max|Δ log|ρ_i||. So the limit is subharmonic in the complex log radii and independent of their imaginary parts, hence convex. **Right.**

**Checks (`tools/disk_interp_check.py`, ALL PASS).**
1. The top-fraction identity on 1500 discrete laws (error 1e−15).
2. Majorization gives ‖q₀‖² ≤ ⟨q₀, q̄⟩ and the norm bound (500 cases). Control: q₀ = −5 against q̄ = 0 satisfies every partial-sum inequality except equality at α = 1, and the norm bound fails.
3. A Kiselman instance, inf_r log(|g|² + e^{2r}|h|²) − cr, is sub-mean (60 cases). Control: r² + 2r·s(z) with s harmonic is subharmonic in z for each r but not jointly plurisubharmonic, and its infimum −s² fails the sub-mean property.
4. Hole geometry for ε down to 0.003; the escape bound falls like 1/|log ε| (0.48, 0.28, 0.15, 0.08). Control: holes of radius ε² give a bound tending to 1/2. A Brownian Monte Carlo reproduces the annulus escape formula (0.450 against 0.463).
5. Euclidean Busemann limits and their opposite sum; in a tripod tree the opposite sum is zero exactly on the line.
6. The rescaling rule for graph entries via FFT coefficients, and convexity in log radius of a rescaled rectangular graph's row log volume, with no dependence on the phase.

**Verdict.** No gap. Distances between interpolants are subharmonic, the W disk exists and is unique as stated, and transport energy is convex in the data and in the log radii, which is what §C5's first variation uses.

## Round 99: gluing, reflection and the local primitive, AC section C8, C, 2026-12-14

**Why this target.** §C8 (AC L5812–6216) proves the reflection formula J_{g₁}(f) + J_{g₂}(f⁻) = ℰ_{g₁}(f) + ℰ_{g₂}(f⁻) (`thm:Creflection`) through the gluing estimate (`lem:Czip`) and the comparison with a flat (`lem:Cflat`), then builds the local primitive β (`prop:Cprimitive`). Every later localization of transport energy rests on these. Earlier coverage: my round 3 hand checks of the layer sum and the Farkas step (HUNT C-entries) and Astra's T3C.md items 13 and the `lem:Czip` note. No trunk-attack round and no script.

**By hand.**
1. *Layers.* Widths r_j = ε′h/(1 + j)² add to ε′h(π²/6 − 1), so all layers fit in the band [εh, 2εh] once ε′ ≤ ε/(π²/6 − 1). Layer j needs O((h/r_j)²) = O((1 + j)⁴) holes, each adding O((Lh p^{j−1})²) by scale invariance, so the total is C_c L²h² Σ(1 + j)⁴p^{2(j−1)}, finite and independent of the number of layers. The square in r_j is what makes the widths summable; widths 1/(1 + j) would not fit. **Right.**
2. *Crossing probability.* The chance of hitting an auxiliary hole on first reaching a middle level is the same at every scale, because the net and the disks are fixed fractions of r_j. So k completed layers are crossed without a hit with probability at most p^k. **Right.**
3. *Switch counts.* Re-pairing on m² subtriangles uses O(m) switches of cost O(L²/m²), total O(L²/m). Separating tiles of side Ah uses O(1/(Ah²)) switches of cost L²h², total O(L²/A). **Right.**
4. *Euclidean bounds on a tile.* A cutoff from the linearization to its centre value on a ball of radius ρ = O(c^{α′}/A) costs a fixed multiple of L²ρ², hence O(L²c^{2α′}) per unit tile with A² holes. The lower bound uses weak lower semicontinuity with uniformly converging coefficients and the change of variables |d(v∘Φ)|²_g √det g = |∇v|²(Φ)|det DΦ| for conformal Φ. **Right.**
5. *Consequences of reflection.* Fixing g₂ and varying g₁ shows J_g(f) − ℰ_g(f) is independent of g; swapping the roles shows it is odd. Finiteness follows from J ≥ 0. **Right.**
6. *Area bound.* For g = q_f + εg₀ the energy density is ½(μ₁/(μ₁+ε) + μ₂/(μ₂+ε))√((μ₁+ε)(μ₂+ε)), bounded for 0 < ε ≤ 1, never below √(μ₁μ₂), with limit √(μ₁μ₂) also at rank ≤ 1. With |β_cl| ≤ ℰ_g for every permitted g this gives |β_cl| ≤ area(f). **Right.**
7. *Primitive.* Feasibility is Farkas for a box: the right side must satisfy |Σ n·β_cl| ≤ Σ|n_T|area(T), the box's support function, which cancelling opposite triangles by re-pairing (each isolated double has β_cl = 0 by reflection) supplies. Tychonoff compactness passes from finite systems to all triangles. Nonnegativity of J = ℰ + β uses area ≤ ℰ. **Right.**

**Checks (`tools/reflection_gluing_check.py`, ALL PASS).**
1. The layers fit; the layer sum converges for p = 0.5, 0.9, 0.99; control: widths 1/(1 + j) diverge. A Brownian Monte Carlo gives the same hit probability before leaving the subband at scales 1 and 10⁻³ (0.620 and 0.630).
2. Switch totals 2/A for A = 4, 8, 16 and O(1/m) for re-pairing.
3. The cutoff energy divided by ρ² is the same constant (12.13) at ρ = 1, 0.1, 0.01.
4. The density formula equals ½|df|²_g√det g for g = q_f + εg₀ (500 cases), is bounded, never below the area density, and tends to it, also at rank ≤ 1 (2000 cases).
5. Box Farkas on 60 small systems: feasible exactly when no functional separates, with the separating functional read off the residual of a projected least-squares solve.
6. The support function of the area box is Σ|n_T|area(T).

**Verdict.** No gap. The gluing estimate's constant does not depend on the number of layers, the reflection identity has the consequences claimed, and the primitive exists with the stated bound.

## Round 100: stability, symmetric comparison and local minimality, AC section C9, C, 2026-12-14

**Why this target.** §C9 (AC L6216–6594) passes primitives to ultralimits (`prop:Cstability`) through strong approximation, proves the symmetric comparison (C2)–(C3) (`prop:Csymmetric`), local minimality of W maps (`prop:Cmin`), the filling and approximation results and the gauge difference rule (`prop:Cgauge`). The heat flow of §C10 and every later energy comparison use these. Earlier coverage: my round 3 hand checks of the AKP step, the strip double, (C2)→(C3) and midpoint convexity (HUNT C-entries) and Astra's T3C.md. No trunk-attack round and no script.

**By hand.**
1. *Strong approximation.* The nonexpansive extension step follows Alexander–Kapovitch–Petrunin: Σp_i d(b,y_i)² ≤ ½Σp_ip_j d(y_i,y_j)² ≤ ½Σp_ip_j|a_i − a_j|² ≤ Σp_i|a − a_i|², the first by averaging the variance inequality and the last by the Euclidean identity Σp_i|a − a_i|² = |a − ā|² + ½Σp_ip_j|a_i − a_j|². Separation then gives inf_y max_i u_i(y) ≤ 0, attained by strong convexity. The Gram form of each affine piece is fixed by the three squared edge lengths. Domination of q_f by a weak-star limit plus equal trace integrals forces equality a.e. **Right.**
2. *Stability.* The strips cost ½ε L² + δ²/(2ε) per unit length with δ the boundary discrepancy, which vanishes in the ultralimit first, so the strips are O(ε). The double has β_cl = 0, which gives the stated inequality and, with both approximations strong, independence. **Right.**
3. *Symmetric comparison.* For scalar fields (C2) is an identity with the signed separation w = g − f, because E(a + b) + E(a − b) = 2E(a) + 2E(b), and E((1 − 2t)w) = E((1 − 2t)|w|) a.e. (C3) follows from |∇(d cos 2θ)|² ≤ |∇d|² + 4d²|∇θ|² by Cauchy–Schwarz. The reduction from t to min(t, 1 − t) only swaps the outputs where t > ½. **Right.**
4. *Local minimality.* (C2) at fraction ½ makes s ↦ J(f_s) − s²ℰ(d) midpoint convex, hence convex, and the chord inequality with J(f_s) ≥ J(f) gives J(g) − J(f) ≥ (1 − s)ℰ(d) for every s in (0, 1). In the scalar case with f harmonic the inequality is an equality. **Right.**
5. *Filling and gauge rule.* The ring of holes of spacing δ uses the same annulus barrier as round 98, with escape probability O(1/|log δ|). The gauge rule compares solutions with the isometry frozen at each hole centre; the discrepancy is exp(−b/√h) on O(h⁻²) holes, so the sum tends to zero. **Right.**

**Checks (`tools/stability_symmetric_check.py`, ALL PASS).**
1. The AKP chain in the hyperbolic plane for nonexpansive data (150 cases) and existence of an image point (sampled minimax ≤ 0). Control: three equatorial points of the sphere at 120° with a Euclidean equilateral triangle as domain have no nonexpansive extension (best 1.575 against 1.209).
2. The Gram form from squared edge lengths matches the affine map (300 cases).
3. Strip energy tends to ε/2 per unit length once the discrepancy vanishes.
4. Domination plus equal trace forces equality.
5. (C2) is an identity for scalar fields with the signed separation; (C3) holds on 40 random fields; the pointwise inequality behind it (20000 cases, ratio up to 0.9999, so sharp).
6. Some rotation of the sampling grid has mean at most the boundary integral.
7. Local minimality in the scalar case: E(f + w) − E(f) = E(w) for a discrete harmonic f and compactly supported w (100 cases). Control: for a non-harmonic f, moving along the discrete Laplacian lowers the energy below E(f) + E(w).

**Verdict.** No gap. Primitives pass to ultralimits, (C2) and (C3) hold with the stated constants (sharp in the scalar case), and W maps are local minimizers with the Dirichlet energy of the displacement as the margin.

## Round 101: heat flow and the disk walk, AC section C10, C, 2026-12-14

**Why this target.** §C10 (AC L6594–7055) builds the variational heat flow (`prop:C-heat`, inequality (C4)), the heat inequality for squared distance (`lem:C-subcaloric`, (C5)), uniform regularity (`prop:C-regular`, (C6)), the approximation of heat by repeated disk interpolation (`thm:C-walk`) and the homogeneous-field bound (`cor:C-homogeneous`). The time normalization nρ²/4 and the √(2tE) displacement bound feed §C11 and the Hodge comparison. Earlier coverage: my round 3 hand checks of the subcaloric identity and the disk walk clock (HUNT C-entries) and Astra's T3C.md. No trunk-attack round and no script.

**By hand.**
1. *Resolvent step.* Minimizing J(x) + D(x, x₀)²/(2τ) and comparing along the segment to y gives D(x,y)² + D(x,x₀)² + 2τJ(x) ≤ D(x₀,y)² + 2τJ(y) by strong convexity of D(·, x₀)² in CAT(0) and convexity of J. Energies decrease and the squared displacement over total time u is at most 2uJ(F₀). **Right.**
2. *Two step sizes.* Adding the two resolvent inequalities weighted 1/τ and 1/σ makes the energies cancel and bounds the squared distance at (i, j) by a weighted mean of (i−1, j) and (i, j−1) with weights σ/(τ+σ) and τ/(τ+σ). The time difference is then a martingale with mean-zero increments −τ and +σ, so the expected squared deviation is at most max(τ,σ)(iτ + jσ) and the stated bound follows by Cauchy–Schwarz. **Right.**
3. *Heat inequality.* The integration by parts ¼∫(|∇((1−2r)d)|² − |∇d|²) = ∫[−r(1−r)|∇d|² + ½(1−2r)(Δr)d²] and the cross term 2rdd₀ − 2r(1−r)d² ≤ r(d₀² − d²) + 2r²d² give ∫φ(d² − d₀²)/τ ≤ ∫(Δφ)d² after dividing by ε. In the scalar case (∂_t − Δ)(F − G)² = −2|∇(F − G)|². **Right.**
4. *Tails and regularity.* Δcosh(ar) = a²cosh(ar) + a·sinh(ar)/r (plane) or a·coth(r)sinh(ar) (hyperbolic plane), at most 2a²cosh(ar) for a ≥ 1, which gives Pr(max r > R) ≤ 2exp(Ca²t − aR). Transvection displacement e^r·d(q,q′) against Gaussian tails gives (C6). **Right.**
5. *Disk walk.* For the generator Δ the exit time from the centre of a disk of radius ρ has mean ρ²/4 (Δr² = 4) and second moment 3ρ⁴/32 in the plane, O(ρ⁴) in general. The maximal martingale inequality gives a clock error O(√n ρ²) = O(ρ√T), and the hyperbolic bias O(nρ⁴) is smaller. The circle average has Fourier multiplier J₀(ρk) = 1 − ρ²k²/4 + O(ρ⁴), which confirms the time ρ²/4 per step (a disk average would give ρ²/8). **Right.**
6. *Covers and homogeneous fields.* Factoring z₁^d − z₂^d = Π(z₁ − ζ^k z₂) gives a lift within |z₁^d − z₂^d|^{1/d}, so a positive Hölder exponent survives. In the corollary, (C4) with G = F₀ gives the pointwise displacement √(2tE), and D ≤ 2√(2tE) + √p·D with p ≤ R²/(4t) < 1/2 once t > R²/2. **Right.**

**Checks (`tools/heat_walk_check.py`, ALL PASS).**
1. The resolvent inequality for a quadratic and an ℓ¹ energy (1000 cases).
2. The two-step-size bound over all index pairs up to 40 (worst ratio 0.36), the displacement bound 2uJ(F₀), and the zero-mean clock increments.
3. (∂_t − Δ)u² = −2|∇u|² for a band-limited heat solution (spectral).
4. The cosh bound with C = 2 in both planes (the paper only needs some C), and the Brownian tail by Monte Carlo.
5. Exit-time mean 0.2525 and second moment 0.0948 against 0.25 and 0.09375 (20000 walks, small time-step overshoot), and the clock error ‖Z‖₂/ρ stays near 0.22 as ρ goes from 0.2 to 0.05 with nρ² = 1.
6. Iterated circle averages match heat at time nρ²/4 with error falling like ρ² (6e−3, 1e−3, 3e−4). Control: the clock nρ²/8 misses by 0.24.
7. The lift bound through z ↦ z^d (5000 cases).
8. The exit-probability arithmetic in the corollary.

**Verdict.** No gap. The flow's time normalization is right, the walk approximates it with the stated error, and the homogeneous-field bound follows.

## Round 102: transport energy density of an orbit, AC section C11, C, 2026-12-14

**Why this target.** §C11 (AC L7055–7144, `prop:C-orbit`) computes the energy density of f = gx along a group orbit as ½(p(U)² + p(V)²) + b(U, V) with p quadratic and b alternating. §G2's two-dimensional matrix actions use it, and it is what makes `cor:C-homogeneous` computable. Earlier coverage: my round 3/4 rebuild and Astra's T3C.md. No trunk-attack round and no script. With this round every §C subsection has one.

**By hand.**
1. *Speed.* Kirchheim's metric differential exists a.e. and left translation is an isometry on the orbit, so it exists everywhere and is independent of the base point in left coordinates; it is a Euclidean seminorm, so p² is quadratic, with kernel containing the stabilizer's Lie algebra. **Right.**
2. *Flat and translation invariance.* In the rescaled ultralimit the isometries exp(hV) act by translation by V up to the O(h²) product remainder, which is negligible after dividing distances by h. The primitive integrates to zero on closed surfaces in the flat because W disks there are harmonic and reflection makes the orientation term vanish. **Right.**
3. *Bilinearity.* P(v, w) and v + P(v′, w) together differ from P(v + v′, w) by two oppositely oriented translates of the triangle (0, v, v + v′), which cancel modulo a closed surface. Interchanging edges reverses orientation. Additivity plus the area bound gives continuity, hence a real alternating bilinear form with |b| ≤ 1 on orthonormal pairs. **Right.**
4. *Density and uniqueness.* Rescaled squares converge strongly to the linear map g(z)⁻¹dg_z, so §C9 stability identifies the limit; prescribing both first derivatives of g at a point recovers b. The density is invariant under rotating the oriented frame and b changes sign with orientation. Positive semidefiniteness follows from nonnegativity of the local energy and is also implied by the area bound. **Right.**

**Checks (`tools/orbit_density_check.py`, ALL PASS).**
1. For SL₂(ℝ) acting on the upper half plane, d(x, exp(hU)x)²/h² satisfies the parallelogram law (200 cases); the rotation about i has speed 0 at i; conjugated generators have the same speed at the translated point.
2. The product remainder ‖exp(hU)exp(hV) − exp(h(U+V))‖/h² is constant (1.66) as h → 0.
3. The parallelogram decomposition by signed areas, with the two triangles cancelling.
4. The area bound |b(v, w)| ≤ |v|_p|w|_p makes the density form PSD (500 cases). Control: scaling b 20% past the bound breaks PSD every time.
5. Frame rotation invariance and the sign change of b under orientation reversal.
6. b is recovered from densities on basis pairs.

**Verdict.** No gap. The orbit density has the stated form. Every subsection of the comparison paper's interpolation section now has its own trunk-attack round.

## Round 103: register spaces, swap test and readings, AC sections D1 and D2, C, 2026-12-14

**Why this target.** §D1 (AC L7500–7669) builds the register spaces (auxiliary registers, replicas, refolding, spectators), averaging out a register and the swap test (`lem:Dswap`). §D2 (L7669–7822) sets the anchor line normalization and the readings of statistics (`lem:Dreading`, inequality (D1)). PS imports §D1 directly (HUNT item 7 of the PS imports list), and every entropy-defect argument in §§D3–D9 starts from these. Earlier coverage: my round 3 rebuild of the swap test, Astra's T3D notes and the PS-import check. No trunk-attack round and no script.

**By hand.**
1. *Averaging.* m placements of x on disjoint copies have product barycenter at fraction 1/m along each factor's segment from the base, so at distance d/√m from the product base. An orbit barycenter of a finite isometry group is the metric projection onto the fixed set: for fixed z the mean squared distance from the orbit equals d(x, z)², and the barycenter minimizes mean squared distance and is fixed. For nested closed convex sets the projections satisfy d(p₁, p₂)² ≤ d(x, p₂)² − d(x, p₁)² (obtuse angle at p₁ in CAT(0)), so the projections converge. Removing k placements moves the barycenter by O(k/m) by W₁ contraction. **Right.**
2. *Swap test.* Before the swap the averaged point tends to x; after it each placement is a product on two disjoint lists and the barycenter tends to the product of the two averages; contraction gives distance ≤ ε. **Right.**
3. *Refolding.* The permutation preserves the unnormalized distance while the divisor doubles, so squared distances halve; R_j(x ⊗ x) → x because an approximation at a finite level is fixed once the position is late enough. **Right.**
4. *Anchor line.* (2/k²)(L/2)(k(t − s))² = L(t − s)² with L = log|X|, using the template rate B⁻¹ log|X|^B = L. The parallel-set closure argument (flow s one way, then 2s the other, equals s the other way, with contractions acting factorwise) is right. **Right.**
5. *Readings.* A typical set gives a balanced partition at rate H(S) + o(1). Two balanced dyadic partitions: if the coarser one recovers the finer with probability above ½ it has at least as many cells, since a map P → Q hits at most |P| ≤ |Q|/2 cells. Fano: H(P_S | S^B) = H(P_S) − H(S^B) + H(S^B | P_S) = o(B), which yields a common refinement at rate H(S, T). Comparing both readings with the common one gives (D1), and the refinement case gives equality s√H(T|S). **Right.**

**Checks (`tools/registers_readings_check.py`, ALL PASS).**
1. Product barycenter of m placements at distance d/√m from the base (hyperbolic plane, 30 cases).
2. The cyclic-orbit barycenter of three points minimizes the summed squared distance over the diagonal.
3. Projection Pythagoras for a geodesic segment inside a half-plane (300 cases). Control: on the sphere with a right angle the inequality fails (1.000 against 0.624).
4. Removing one of m placements moves the barycenter by 1.360/m for m = 10, 40, 160.
5. The anchor normalization; the typical set of a statistic with fibers 4, 2, 1, 1 out of 8 has rate within the window of H(S) and mass 0.90, 0.98, 1.00 at B = 40, 80, 160.
6. A coarser balanced dyadic partition never recovers a finer one with probability above ½ (300 cases).
7. The entropy identity behind the Fano step (500 joint laws).
8. (D1) through the common refinement, with H(S, T) ≥ max(H(S), H(T)).

**Verdict.** No gap. The averaging and swap-test machinery and the readings of statistics are as stated.

## Round 104: entropy, defects and the shear test, AC sections D3 and D4, C, 2026-12-14

**Why this target.** §D3 (AC L7822–7931) defines entropy h_x(S) as the scaled Busemann function of the reading ray, the length ℓ = −h(X), the parallel splitting (D2), subadditivity, and the entropy defect e_f with its calculus (`lem:Ddefects`). §D4 (L7931–8080) gives the caps and control rules (`def:caps`), the shear test (`prop:Dshear`, the step that makes η > 0 in Monodromy `lem:L34eta`), the anchor example (`ex:anchororder`) and the Reynolds projection. Earlier coverage: my round 3 rebuild, Astra's T3D items 4–5 and 3–4 of its second list, and the spot check during the LP deduction pass (HUNT, LP §1 section). No trunk-attack round and no script.

**By hand.**
1. *Entropy and length.* (d(x, r(t))² − t²L)/(2t) → √L·b(x) with b the Busemann function, so h is convex, √L-Lipschitz and W-subharmonic; on the reading line through x the function ℓ = −h(X) is affine, giving (D2) d(a + s, b)² = d(a, b)² + 2s(ℓ(a) − ℓ(b)) + Ls² from the product splitting R × Y. **Right.**
2. *Subadditivity.* For fixed t the map v ↦ (d(x, r_v(t))² − t²‖v‖²)/(2t) is convex: along the flat, d(x, r_v(t))² is convex in v, and the correction subtracts exactly the quadratic part of a flat's own geometry, leaving the θ(1 − θ) term with the right sign. It is positively homogeneous in the limit (rescale t), so h(S) + h(T) ≥ h(S, T); the three-coordinate version follows the same way. **Right.**
3. *Defects.* e_f ≥ 0 because the joint reading (X, Y − fX) reads (X, Y) and the product state has h(X, Y) = h(X) + h(Y). D(y, x) − D(x, y) = ℓ(y) − ℓ(x) because the partitions by Y − X and X − Y coincide. The composition and row/column rules follow from the triangular change of variables and the three-coordinate inequality with common coordinate Z − gfX (as in T3D item 3). **Right.**
4. *Shear test.* The ray comparison d(p, γ(s))² ≤ d(p, γ(0))² + s²L_Y + 2s(h_p(Y) − h_γ(0)(Y)) is convexity of t ↦ d(p, γ(t))² − t²L_Y with slope at infinity 2(h_p − h_γ(0)). Substituting d(p, γ(0))² = s²L_Y, h_p = h(Y) + e_f and h_γ(0) = h(Y) + sL_Y gives 2s·e_f, with s = u − l; the zero-width case gives 0. **Right.**
5. *Control rule 1.* Controlled even permutations on two control values generate a subdirect product of A_n × A_n (n ≥ 8, simple, trivial centralizer); Goursat leaves only the full product or a graph of an automorphism, and the conjugated constants separating the control values exclude the graph. **Right.**
6. *Anchor order.* For anchors D(c_s, c_t) = 0 when the source is hotter, so the opposite-defect identity gives D(c_t, c_s) = L·max(t − s, 0). **Right.**

**Checks (`tools/entropy_defect_check.py`, ALL PASS).**
1. (D2) in H² × R, 500 cases.
2. Convexity of the corrected ray function in the velocity (300 cases at finite t); subadditivity and positive homogeneity of the closed-form limit, and the finite-t value at t = 10⁴ within 7·10⁻⁴ of it.
3. Ray comparison inequality in H² for random speeds and base points (500 cases).
4. Shear-test bookkeeping reduces to 2s·e_f.
5. Anchor order in a classical model (Shannon entropy, uniform laws on subgroups of Z₁₆; Shannon entropy is h_{c_t} = −tH at negative temperature, so temperature = minus the entropy level): D(c_t, c_s) = L·max(t − s, 0) exactly. Control: the symmetric formula L|t − s| fails.
6. Shannon model of the defect calculus on Z₈ → Z₄ → Z₂ (300 random product laws): nonnegativity, the opposite-defect identity, composition, row and column subadditivity. Control: on a correlated state (Y = X) the "defect" is negative, so the product hypothesis is needed.
7. The centralizer in S_n of a 3-cycle and an n-cycle (generators of A_n) is trivial for n = 5, 6. Control: a single 3-cycle has a centralizer of order 6.

**Verdict.** No gap. Entropy, the defect calculus and the shear test hold as stated, with the product hypothesis used exactly where the paper uses it.

## Round 105: projection onto products, graded states and the comparator, AC sections D5 and D6, C, 2026-12-14

**Why this target.** §D5 (AC L8080–8130, `prop:Dsplit`) makes the metric projection onto product states a limit of permutation averages, so it inherits nonexpansiveness, tensorization and the energy inequality. §D6 (L8130–8287) builds the graded states x_Q, x_K by flowing toward the quotient reading before projecting, proves the length shares ℓ(x_Q) = −h_x(Q), ℓ(x_K) = ℓ(x) + h_x(Q), section independence and inequality (D4) for capped states (`thm:Dgrade`), and the comparator (D5). PS imports the split projection, and the comparator is the basic operation of §§D7–D9. Earlier coverage: my rounds 3 and 4 and Astra's T3D items 7 and 5 (second list). No trunk-attack round and no script.

**By hand.**
1. *Split projection.* The averaging groups increase with the later level, so their fixed sets decrease and the projections converge to projection onto the intersection; every common fixed point splits because the refolded swap displacement tends to zero and refolding only scales it by √2; as the cutoff grows the fixed sets increase and approximate every split product. Nonexpansiveness, equivariance and commutation with central shifts are properties of metric projection; length is preserved by (D2). **Right.**
2. *Graded states.* For fixed split p, Φ_s(p) decreases by contraction of the flow; F_s is an isometry on split states, so the projection inequality gives d(p_s, p_t)² ≤ Φ_t(p_s) − m_t ≤ m_s − m_t for t ≥ s, and p_s is Cauchy. **Right.**
3. *Length share.* Projection from below gives m_s + d(p_s, p_0)² + 2s(q_s − q_0) + s²L_Q ≤ d(F_s x, p_0)² (the last two terms are the parallel-splitting expansion along the Q factor); the ray comparison of `prop:Dshear` from above gives ≤ m_0 + 2s(q − q_0) + s²L_Q. Subtracting, 0 ≤ q_s − q ≤ (m_0 − m_s)/(2s), and m_0 − m_s is bounded, so q_s → q. **Right.**
4. *Grading with caps.* After flowing for s ≥ u − l the quotient's lower cap l + s reaches u, so Q controls permutations on a fresh anchor at u, and the commutator gives every K translation depending on Q. Changing sections adds a function of Q to the K label, and lifting a quotient translation changes K by a carry depending on Q and the controller, which the pair controls by the first control rule. The cap tests pass through the finite averages because the fresh partner is fixed. (D4) follows from nonexpansiveness with transported sections and length conservation. **Right.**
5. *Comparator.* ℓ(lower) = ℓ(a) − D(a, b) by the length share with Q the difference label, and the higher output takes the rest; on anchors this is L·min(s, t) and L·max(s, t). **Right.**

**Checks (`tools/grading_projection_check.py`, ALL PASS).**
1. A model where the reading flow genuinely contracts: the hyperbolic plane with the flow toward a boundary point (y ↦ ye^s), split states the geodesic toward that point. For 400 states at 6 times each, m_s decreases and d(p_s, p_t)² ≤ m_s − m_t.
2. Both sides of the length-share sandwich hold separately.
3. 0 ≤ q_s − q ≤ (m_0 − m_s)/(2s), and q_s reaches q to 2·10⁻¹⁶ at s = 30. Control: replacing the reading flow by an isometry that is not the flow leaves the quotient share far from −h(Q).
4. Shannon model: ℓ(x_Q) + ℓ(x_K) = ℓ(x) with ℓ(x_K) = ℓ(x) + h(Q) (300 laws on Z₈ with K = 2Z₈).
5. Sections of Z₈ → Z₂: a change of section adds a function of Q to the K label, and a lifted quotient translation changes K by a carry depending on Q. H(K | Q) is section independent. Control: the K marginal is not, which is why grading flows toward Q before projecting.
6. Comparator lengths on anchors are L·min and L·max with length conserved; in the Shannon model ℓ(lower) = −H(A − B) = ℓ(a) − D(a, b) (300 pairs of laws on Z₆).
7. Cap bookkeeping for the flowed quotient: caps [l + s, u + s], restored by translating back, and l + s ≥ u exactly when s ≥ u − l.

**Verdict.** No gap. The split projection, the graded states, their length shares, section independence and the comparator hold as stated.

## Round 106: objects, the order and the lattice of objects, AC section D7, C, 2026-12-14

**Why this target.** §D7 (AC L8287–8408) normalizes by a scale r and passes to an ultralimit, defines objects (both self-arrow defects vanish) and arrows (zero defect), the order a ≤ b ⟺ D(a, b) = 0, the universal properties of flags and residues, and `prop:Dlattice`: the comparator gives meet and join, the objects form a modular lattice with valuation ℓ, and (D6) D(a, b) = ℓ(a) − ℓ(a ∧ b) = ℓ(a ∨ b) − ℓ(b). This lattice is what §§D8–D9 and the Hodge sections build on. Earlier coverage: my rounds 3 and 4, Astra's T3D item 8 and item 6 of its second list, and the comparator checks in the deep pass on the orbit bound. No trunk-attack round and no script.

**By hand.**
1. *Normalization.* Equality and inequality are of normalized differences, so a finite length difference makes sense even when each normalized length diverges; this is what lets §D8 subtract lengths of shifted states. **Right.**
2. *Order.* With a ≤ b, the opposite-defect identity gives ℓ(b) − ℓ(a) = D(b, a) ≥ 0, and equality of lengths forces D(b, a) = 0, so ℓ is strictly increasing. Order equality gives zero distance because both shears between copies have zero displacement by (D3) and three shears give the signed swap. **Right.**
3. *Flags.* The arrows x → x_Q and x_K → x come from (D4) with the source or target in one degree; the factorization properties are (D4) one way and composition the other; transitivity of residues follows from the induced arrow and equality of lengths. **Right.**
4. *Lattice.* Incoming arrows to the higher output are tested by the diagonal inclusion and column rule, outgoing arrows from the lower output by the difference quotient and row rule; components are extracted by product inclusions and projections. (D5) then gives (D6), hence the valuation identity ℓ(a ∨ b) + ℓ(a ∧ b) = ℓ(a) + ℓ(b). For a ≤ c, ℓ(a ∨ (b ∧ c)) − ℓ((a ∨ b) ∧ c) = ℓ(b ∧ c) + ℓ(b ∨ c) − ℓ(b) − ℓ(c) = 0 (using a ∧ b ∧ c = a ∧ b and a ∨ b ∨ c = b ∨ c), and strict monotonicity turns the inequality into equality. **Right.** The paper claims modular, not distributive, and modular is all that holds in general (check 3b).

**Checks (`tools/lattice_order_check.py`, ALL PASS).** The exact unnormalized Shannon model on F₂³ (16 subgroups) and on cyclic groups.
1. Uniform laws on subgroups satisfy both self-arrow conditions; 200 random laws all fail them, so in this model the objects are exactly the subgroup laws.
2. a ≤ b ⟺ D(a, b) = 0 ⟺ G_b ⊆ G_a. The lower output (law of A − B) is uniform on G_a + G_b, and (D6) holds on all 256 pairs with the join realized by G_a ∩ G_b.
3. The modular law on all 4096 triples and the valuation identity on all pairs. Control: distributivity fails on 588 triples (three lines in a plane), so the paper's word "modular" is the right one. The paper's own proof route (equal valuations for a ≤ c) checked on every triple.
4. Anchors (subgroup laws on Z₁₆): c_t ≤ c_s exactly when t ≤ s.
5. Residue lengths on B/A for Z₈ ⊃ 2Z₈ ⊃ 4Z₈ agree both ways (the chain rule; 300 laws).
6. Three elementary shears compose to the signed swap (X, Y) ↦ (Y, −X) over Z₂, Z₃, Z₅, Z₁₂.
7. Normalization: a normalized length difference tends to zero although each normalized length diverges.

**Verdict.** No gap. Objects, the order, the flag properties and the modular lattice with valuation ℓ hold as stated.

## Round 107: metric formula, saturation, clips and purity, AC sections D8 and D9, C, 2026-12-14

**Why this target.** §D8 (AC L8408–8583) proves the metric formula (D7) d(a, b)² = 2∫₀^T [D(a − s, b) + D(b − s, a)] ds ≤ T[D(a, b) + D(b, a)] (`thm:Dmetric`), the one-step estimate (D8), saturation, and `lem:Dinterval` (a residue that keeps the length difference of an interval keeps its defects, distances and lattice operations). §D9 (L8583–8702) defines clips, the identity (D9), purity, and `prop:Dpurity`. These are what the Hodge sections use to pass between temperatures and residues. Earlier coverage: my rounds 3 and 4, Astra's T3D items 9–10 and 7–8 of its second list, and the lower-step check in the deep pass on the orbit bound. No trunk-attack round and no script.

**By hand.**
1. *Reduction to ordered pairs.* With m = a ∧ b and j = a ∨ b, comparing (a, b) with (a, m) and (j, b) gives the opposite-side equalities; Monge out of m and comparison with (a, a) give d(a, b)² = d(a, m)² + d(b, m)²; Monge on m ≤ a ≤ j and the CAT(0) quadrilateral inequality give = d(m, j)². D(a − s, b) = D(j − s, b) because (j − s) ∨ b = (a − s) ∨ (b − s) ∨ b = (a − s) ∨ b. **Right.**
2. *One step.* (D8) keeps the actual outputs inside the square, which is needed because a vanishing error in a growing distance need not vanish after squaring. For a ≥ b and z = (a − h) ∨ b: the lower bound is (D8); the upper bound writes the middle term as ⟨a − z, a − b⟩ + ⟨a − z, z − b⟩ and uses Monge with z + h ≥ a and (D2). Telescoping gives left and right Riemann sums of 2∫D(a − s, b), which agree in the limit by monotonicity; the chord bound is convexity. **Right.**
3. *Preservation on an interval.* Grading preserves order and conserves total length, so each factor's length difference can only drop, and equality on the composite forces equality at each step and on subintervals. Defects then pass by D(x − s, y) = ℓ((x − s) ∨ y) − ℓ(y) with the join inside the interval (kernels) or the meet formula (quotients). **Right.**
4. *Clips, (D9) and purity.* The two clip expressions agree by modularity; (D9) holds because joining with c₀ and meeting with c₁₋ₛ have no effect by (D6). For pure a, the lower clip and the interpolation from c₀ have equal lengths and are ordered, so they agree; (a − s) ∨ c₀ = a ∧ c₁₋ₛ by equal lengths; item (3) is (D9) plus purity; item (4) uses saturation of [m, a], which needs a pure (the proposition's standing hypothesis) and m pure, and the deficit s(ℓ(a) − ℓ(m)) tends to zero by locality. Purity by flags follows from (D4) and length conservation. **Right.**

**Checks (`tools/metric_purity_check.py`, ALL PASS).** Model: tensor products of anchors on five wires, an object being a temperature vector with ℓ = Σ L_iτ_i, D = Σ L_i max(a_i − b_i, 0), d² = Σ L_i(a_i − b_i)², meet and join coordinatewise. This model is distributive, so it tests the formulas and their constants, not modularity (round 106 did that).
0. The model satisfies the opposite-defect identity, (D6) and (D2).
1. (D7) by quadrature (60 pairs), the chord bound, Pythagoras through the join, and the anchor example L(s − t)². Control: integrating only to half the cap width misses.
2. The one-step sandwich (200 cases), and left and right Riemann sums closing like 1/n (0.34, 0.034, 0.0034).
3. With one pure endpoint, saturation, the chord condition and purity of the other endpoint coincide (400 pairs).
4. Pure objects satisfy both forms of purity and the clip length formula ℓ([a]_{l,u}) = ℓ(c_l) + (u − l)ℓ(a); control: generic objects fail both. The two clip expressions agree.
5. Identity (D9) (300 cases).
6. For pure a, (a − s) ∨ c₀ = a ∧ c₁₋ₛ, and objects within h of a have the same interior clips; control: for a non-pure object they differ.
7. The length deficit of (a − s) ∨ m from a is s(ℓ(a) − ℓ(m)).
8. A residue keeping the length difference of [a, b] keeps every defect D(x − s, y) inside it; control: a residue that loses length changes defects.

**Verdict.** No gap. Every subsection of the finite-group section now has its own trunk-attack round.

## Round 108: the pad, localization and Reynolds markers, AC sections E1 and E2, C, 2026-12-14

**Why this target.** §E1 (AC L8729–8889) builds the pad: digit bands, the ambient inductive limit, canonical restriction (grade off low digits, quotient by high ones), localization, the subtracted length ℓ(x) = lim (ℓ(ρ_n x) − ℓ(ρ_n p)), and the one-sided tail estimates. §E2 (L8889–8965) shows the step p fails the upper cap and repairs it by the Reynolds projection (`lem:padreynolds`), giving the marker against which every later length is measured. Every §§E3–H estimate runs on the pad. Earlier coverage: my rounds 3 and 4 rebuild of all of §E, Astra's T3E items 1–2 (and its independent check of E.3–E.6). No trunk-attack round and no script (tools/ac_e_check.py covers §§E7–E9 only).

**By hand.**
1. *Canonical restriction.* Grading in fixed coordinates is nonexpansive, tensorizes and fixes products already split in those coordinates, so product tails added in digit coordinates stay separate tensor factors through both gradings whatever the carries; ρ_I is therefore defined on the whole ambient pad without assuming caps on the enlarged group or nesting of restrictions (nesting is recovered later in §E8, as the paper says). **Right.**
2. *Localization and length.* Restrictions of pad points are capped by the cap theorem and closure; for a localized point the restriction approximates with at most twice the error (contraction against an approximant it fixes). Extending to the next band leaves the subtracted length unchanged, and replacing the extension by the next restriction costs O(√(n + 1))·Ce^{−cn}, so length converges exponentially and inherits continuity, affinity, additivity and harmonicity from the finite bands. **Right.**
3. *One-sided estimates.* The three observations (swap test gives splitting; restriction to a smaller band keeps the error; two ends combine with doubled error using the capped graded remainder) and the bounds ℓ(x) ≥ ℓ(p_j) − O(1), ℓ(x) ≤ ℓ(p_j) + O(1), d(x, p_j) = O(1) follow; the last uses that a capped state on a register of log cardinality L is within O(T√L) of an extreme anchor, via (D3) and the signed swap. The counterexample with c_v at digit j shows the caps are needed. **Right.**
4. *Step fails the cap; Reynolds markers.* One low unit turns the reading of B into a reading of A ⊕ B; these are independent, so the readings are 2T² log 2 apart in squared distance and the step is not invariant under a constant translation, which an upper cap would force. In `lem:padreynolds` bands differing by one digit are compared with a common hot pool and coupled translations; the two statistics differ only by a carry crossing the band edge (probability O(2^{R−n}) for a new low digit, O(2^{−n}) for a new high digit), and by (D1) and a Fano-type bound the distance is at most the binary entropy of that probability plus that probability times O(n), which is summable for n ≥ C(R + 1). The estimate holds on the whole hull and passes to barycenters and the Reynolds limit. **Right.**

**Checks (`tools/pad_localization_check.py`, ALL PASS).**
1. Step lengths ℓ(p_j) = −mTj log 2 with the step subtracted (m = 1, 3; j from −4 to 4).
2. The cap counterexample: both tails unchanged, length moved by (v − u) log 2.
3. Capped states lie within T√L of both extreme anchors (500 cases, product model).
4. Exhaustive check on two bits: one low unit makes the reading see A ⊕ B, and B, A ⊕ B are independent, giving 2T² log 2.
5. Carry probabilities by exact integer arithmetic on random labels: a new low digit affects the digits at or above −R with probability about 2^{R−n}/4 (and halving with each extra digit of separation), below the bound 2^{R−n}; the carry into a new high digit is determined by the digits down to −n except in a boundary cell of probability at most 3·2^{−n}, and is never misjudged outside it.
6. Fano's inequality on 300 joint laws, and h(p) + p·n log 2 for p = 2^{3−n} falling geometrically (10⁻¹, 2·10⁻⁴, 3·10⁻⁷, 4·10⁻¹⁰ at n = 10, 20, 30, 40).
7. The length corrections O(√(n + 1))e^{−cn} have exponentially small tail sums.

**Verdict.** No gap. The pad, canonical restriction, the subtracted length, the tail estimates and the Reynolds markers hold as stated.

## Round 109: real linear action by limits of permutations, AC section E3, C, 2026-12-14

**Why this target.** §E3 (AC L8965–9311) builds the action of GL_m(R) on the pad: `lem:rareperm` (small-support permutations move a capped state by C(b + 1)^C ε^c, via Valiant–Brebner routing), `lem:identitygrid` (an implementation with derivative the identity moves ρ_n x by Ce^{−cn}, via addresses, buffers and carries), `prop:unitdet`, `thm:padGL` with (E1) ℓ(gx) = ℓ(x) − T log|det g|, and refolding (§E3d). This is the step that lets later sections rotate copies by real matrices, which the Maxwell states and all of §§F–H use. Earlier coverage: my round 4 rebuild (including the routing load bound), Astra's T3E items 3–5 and its independent check of E.3–E.6. No trunk-attack round and no script.

**By hand.**
1. *rareperm.* A toggle of a fresh hot bit on an event of probability ε fixes the cold product, and the two readings differ by conditional entropies bounded by that event's entropy, so (D1) gives O(ε^c). The two toggles and the controlled link connect the four letters of each pair, so one bounded word swaps the endpoints for all pairs at once. A general permutation is two involutions; each is routed by bit fixing through a random intermediate vertex; expected load at a fixed step and vertex is at most one, E e^N ≤ exp(e − 1), and a union bound over 2^b vertices and 2b steps gives load O(b + 1) per step and O((b + 1)²) through a vertex; greedy colouring gives polynomially many families of disjoint paths, each stage a matching of fixed difference. With a control the schedules are padded with identities so the difference is common. **Right.**
2. *identitygrid.* Offsets are chosen per address; translating the lower digits has exponentially small cost by the upper cap of the remainder; writing the offset as qM + a, the address moves by q + 1{z′ < a}, and the new buffer fixes the carry except in the one cell straddling a (none when a = 0), probability 2^{−p}. The predicted address map is corrected to a permutation by changing a fraction equal to its total variation distance from uniform, which is exponentially small; the remaining block permutation is handled by the lower cap and the residual by rareperm with b = 2mn. **Right.**
3. *unitdet and padGL.* Two implementations differ by an identity-derivative implementation, so the limit is choice-free; consecutive radii agree exponentially; the Reynolds projection restores the upper cap at exponentially small cost. Continuity near the identity uses that conjugated elementary shear tangents span the traceless matrices. Arbitrary determinants use a balancing partner and the swap test; the length change is a continuous character vanishing on |det| = 1, fixed by the one-digit shift (−T log 2), which gives (E1). **Right.**
4. *Refolding.* Section D1's identification divides squared distances by N, respects caps and commutes with product tails. **Right.**

**Checks (`tools/linear_action_check.py`, ALL PASS).**
1. On the four letters of a pair, the two toggles and the controlled link generate S₄ for either linking variant, and the bit-preserving endpoint swap is a word of length 6 (or 4).
2. Every one of 300 random permutations is the product of two involutions by cycle reflection.
3. Valiant–Brebner routing simulated for b = 6, 8, 10, 12: maximum load per step 7, 6, 8, 10 and through a vertex 19, 27, 33, 45, inside O(b + 1) and O((b + 1)²); E e^N ≤ exp(e − 1) for 300 indicator families of total mean at most one.
4. Exact enumeration of the lower word: the carry identity, and the buffer fails to determine the carry only in the single cell straddling a (none when a is a multiple of the cell), of probability exactly 2^{−p}.
5. Correcting a map to a permutation changes exactly the total-variation fraction (300 maps).
6. Rounded real shears are exact grid permutations within a grid unit of the affine map; elimination writes 100 random |det| = 1 matrices as shears times a unimodular diagonal; diagonals come from two shear words.
7. Conjugated shear tangents span sl_m for m = 2, 3, 4.
8. The binary baker map is a grid permutation doubling x and halving y up to one grid unit.
9. The one-digit shift costs −T log 2 and log|det| is additive, which fixes the character in (E1).
10. Refolding divides squared distances by N.

**Verdict.** No gap. The real linear action, its uniqueness and (E1) hold as stated.

## Round 110: coordinate flags, slicing, tail estimates, defects and Maxwell speed, AC sections E4 to E6, C, 2026-12-14

**Why this target.** §E4 (AC L9311–9419) grades along real subspaces (`lem:padflag`), defines the comparator on the pad and slices temperatures (`prop:padslice`). §E5 (L9419–9505) proves the one-sided tail estimates for the comparator (`lem:padtails`) and the clamping operation that localizes any state at scale S. §E6 (L9505–9651) defines pad defects D_s, proves (E2) and their calculus (`prop:paddefect`), defines Maxwell states and proves the speed formula (E3) and the shear and dilation bounds (`lem:maxspeed`). Clamping and (E3) feed the Maxwell construction and every energy estimate in §§E7–H. Earlier coverage: my round 4 rebuild (HUNT, "AC §E in full"), Astra's T3E items and its independent check of E.3–E.6. No trunk-attack round and no script (tools/ac_e_check.py covers §§E7–E9).

**By hand.**
1. *padflag and the comparator.* Integral unimodular changes are the finite statement of §D6; dyadic shifts come from `thm:padGL`; conjugating integral shears by shifts gives all dyadic shears from quotient to kernel, continuity gives real ones, and determinant partners give GL. Section changes of the comparator are shears from Q to K, so the comparator is section-free and equivariant. **Right.**
2. *Slicing.* Adding a digit changes the comparison only through a borrow: for a new high digit the borrow is predicted from the top quarter of the lower digits and is exact unless the two buffers coincide; for a new low digit the unit change is done cyclically on a low buffer and differs only when a borrow runs through it. Both residuals are rareperm matchings on the capped pair, so the restrictions converge exponentially. **Right.**
3. *Tail estimates.* A test gate on an output is dominated by the same gate on inputs and a fresh register in any section, since grading in fixed coordinates intertwines separate permutations. High tails: addition into a fresh hot anchor, with the reverse shear free by the upper cap; for the lower output the borrow is predicted from a buffer of ⌊i/2⌋ positions and the error is a rare unit addition whose cost is independent of the register size by the toggle argument of rareperm. Low tails need a different test (a fresh cold bit toggling one digit at depth i), because translating low digits alone can drop a carry, so the upper cap does not apply; the pairs that leave the low part form a fixed-difference matching of exponentially small fraction. The paper's caution here is correct and its alternative argument works. Clamping between two stops localized at scale S then gives localization at scale S for any input. **Right.**
4. *Pad defects.* Restriction to a fixed band and (D4) give D(ρ_I a − s, ρ_I b) ≤ lim inf D(a_n − s, b_n) for any converging capped representatives, which yields the supremum formula and lower semicontinuity without assuming exact transitivity of restrictions. (E2) is (D5) plus exponentially accurate finite comparison. The triangle inequality, convexity, W-submean and the grading inequality follow; invariance under GL uses that the change under g is a pair-independent constant, and iterating g and g⁻¹ against nonnegativity forces it to vanish. **Right.**
5. *Maxwell speed.* Rotating the row (e^t, −e^v) to (√(e^{2t} + e^{2v}), 0) makes the lower output g_{log√(e^{2t}+e^{2v})} a by Maxwell symmetry, and (E1), (E2) give (E3). (D3) with defect mT log√(1 + |z|²) gives squared shear displacement ≤ mT² log(1 + |z|²), and the shear of size 2 sinh t has singular values e^{±t}, so d(a, g_t a)² ≤ mT² log(1 + 4 sinh² t), which is O(t²) for small t and O(|t|) for large t. **Right.**

**Checks (`tools/slicing_maxwell_check.py`, ALL PASS).**
1. Exact enumeration: the borrow [x_low < y_low] is predicted from the top b digits exactly unless the buffers coincide, which has probability exactly 2^{−b}.
2. Doing the unit change cyclically on the lowest q digits fails exactly when a borrow runs through them (probability exactly 2^{−q}).
3. The low-tail toggle at depth i changes the part above depth ⌊i/2⌋ on a fraction at most 2·2^{−(i−⌊i/2⌋)} (0.125, 0.031, 0.0078 at i = 6, 10, 14).
4. In the anchor-product model D_s is nonincreasing, vanishes beyond the cap width and satisfies D_{s+t}(a, c) ≤ D_s(a, b) + D_t(b, c) (500 triples).
5. (E3) in the Gaussian entropy model (Maxwell's theorem identifies rotation-invariant product states with isotropic Gaussians), by numerical convolution: error below 10⁻¹⁵ at four (t, v) pairs. Control: a uniform law, which is not Maxwell, gives 0.500 against log√2 = 0.347, so the symmetry hypothesis is what makes (E3) work. The normalized comparator's rotation is orthogonal with diagonal entries 1/√2.
6. The shear bound arithmetic, the singular values of the 2 sinh t shear, and √(log(1 + 4 sinh² t)) / min(|t|, √|t|) ≤ 2 over t from 10⁻⁴ to 10³.
7. The realification of a unitary is orthogonal, so the tensor square of a real Maxwell state is complex Maxwell.
8. A constant change under g that is additive under iteration and never makes a defect negative must be zero.

**Verdict.** No gap. Flags, slicing, the tail estimates, pad defects and the Maxwell speed bounds hold as stated. Every subsection of AC §E now has a trunk-attack round (§§E7–E9 in rounds 64–66 and earlier passes).

## Round 111: holomorphic gates and matched drift, AC section F1, C, 2026-12-14

**Why this target.** §F1 (AC L10185–10305) defines the drift of a gate, proves that a holomorphic family of gates with strong continuity carries W maps to W maps (`lem:Fhol`), that a gate moves a state fixed by its unitary factors and imaginary powers by at most its drift (`lem:Fmatched`), and that s ↦ g^s p is then a geodesic of speed equal to the drift. The phase-test lower bound and the attaining disks of §§F5–F8, and through them the elliptic activations behind the Hodge grid, all measure displacement with these two lemmas. Earlier coverage: my round 4 rebuild, T3F item 1. No trunk-attack round and no script.

**By hand.**
1. *Drift.* After normalizing |det| = 1, the log singular values of the B-th tensor power are sums of B independent one-copy values with mean zero, so the RMS of B^{−1/2} times them is exactly the one-copy standard deviation, as stated. **Right.**
2. *Holomorphic action.* The proof approximates both maps by hole solutions on a compact subdisk, applies g to the first output before computing the joined volume (holomorphic at finite B), and needs the error of g(z′_B)u(z) to be small along varying sequences z′_B → z, uniformly before later cutoff limits. That is why the hypothesis is strong continuity along sequences, and the paper says so; continuity at fixed arguments would not control the varying evaluation points. The maximum principle of §C2 and the distance comparison of §C4 then finish. **Right.**
3. *Matched drift.* On the strip 0 < Re z < N with an affine threshold, the edge tail integrals are constant by the invariance hypothesis (which must include exponents varying with B, again because evaluation points vary), the horizontal sides are controlled through the origin and lose harmonic measure, and the maximum principle gives F_{p,gp}(s/N) ≤ N^{−1}F_{p,g^N p}(s). With both relative laws centred this is convex domination, so d(p, gp) ≤ d(p, g^N p)/N ≤ (2d(p, O) + N·drift)/N, and N → ∞ gives the drift. Geodesic speed: the upper bound holds for every increment, speed at the origin is exact by the bounded fourth moments, and subadditivity forces equality. **Right.**

**Checks (`tools/holomorphic_gate_check.py`, ALL PASS).** One wire is modelled by the symmetric space P_n of positive definite matrices (CAT(0)), with gates acting by A ↦ gAg*.
1. For normalized complex gates (n = 2, 3; B = 1, 3, 6) the drift of the B-th tensor power, computed from all n^B singular values, equals the one-copy standard deviation to 10⁻¹⁰; the Kronecker power's singular values are the products.
2. A positive diagonal gate moves every diagonal point (fixed by all its imaginary powers and phases) by exactly the drift-type amount 2·RMS(log g). Control: 100 of 100 random points not fixed by the imaginary powers are moved strictly more, so the invariance hypothesis is what makes the lemma's bound attainable.
3. The displacement of an isometry is convex along geodesics of P_n (100 random cases), which is what lets strong continuity be checked on generators of a convex hull.
4. Tail-integral domination at scale 1/N implies second-moment domination (200 dominated pairs), and (2d₀ + N·drift)/N tends to the drift.
5. s ↦ g^s p is a geodesic of constant speed at a point fixed by the imaginary powers (50 cases).

**Verdict.** No gap. Drift, the holomorphic action and matched drift hold as stated, and both lemmas carry the varying-sequence hypotheses their proofs need.

## Round 112: phase displacement at a reading and the cyclic crossing, AC sections F3 and F4, C, 2026-12-14

**Why this target.** §F3 (AC L10521–10664) bounds the displacement of the phase Φ_z(w) = exp(kwz(X)): (F2) for exponentially small z uniformly in the list size, and the entropy bounds drift + C√H(T) and drift + C√H(T | S) (`lem:Fphase`), then `lem:Fshift` (bound C after flowing toward the reading of T). §F4 (L10665–10723) proves the cyclic crossing geodesics (`lem:Fcross`) that move a quantum translation onto a classical register. Both are inputs to the phase-test lower bound of §F5. Earlier coverage: my round 4 rebuild, T3F items, and the round 9 adversarial pass on F4. No trunk-attack round and no script.

**By hand.**
1. *Phase drift.* log|entries| = k Re(wz), and after normalization the RMS of the centred values is at most ‖wz‖₂; with the √2/k unit factor the drift is at most √2‖wz‖₂. **Right.**
2. *Continuity and (F2).* Unitary conjugates of off-diagonal units span the trace-zero matrices, so a determinant-one gate near the identity factors holomorphically into elementary ones. One pair is isolated from replicated bit operations by conjugating the unwanted pairs by signs and composing with half coefficients. For uniformity in the list size the frequencies are paired as w, −w, each coefficient expands as Σ b_j(w)(kz)^j with |b_j| ≤ C₁^j, and b_j/C₁^j is a sum of two unit complex numbers implemented by diagonal unitary conjugations, so each term costs two applications of (F1) with coefficient (C₁ke^{−ak})^j ≤ e^{−ajk/2}. **Right.**
3. *Entropy bounds.* Compressing T to a balanced coordinate of rate H(T), trimming entries to one on a vanishing fraction changes the mean by ‖X_B‖₂√ε_B and leaves a rank o(d) quotient acting trivially; moving the coordinate to temperature l costs C√H(T), and matched drift applies there. The conditional version refines the reading of S by T at distance (u − l)√H(T | S). **Right.**
4. *Fshift.* Commutators of unitaries supported on {Y = y} and {Y + X = y + x₀} are supported on the single pair (x₀, y), and SU is perfect, so every conditional special unitary on the ghost is available at temperature l. Paired blocks are positive diagonals with opposite log entries in [−Ck, Ck], all reachable by inserting special unitaries between two fixed diagonals, which matched drift bounds. Along the flow displacement is convex and bounded (rays to the same end stay a bounded distance apart), hence nonincreasing. **Right.**
5. *Cyclic crossing.* For bitwise addition the apartment rule gives both paths; for cyclic subtraction the borrow into each bit is a function of the lower bits, and the small temperature offsets (strictly larger on less significant bits in the first path, smaller in the second) make every lower bit available while the target bit moves, so all borrow corrections are triangular compositions of permitted controlled permutations, the perturbed path is locally geodesic hence geodesic, and the offsets go to zero. **Right.**

**Checks (`tools/phase_crossing_check.py`, ALL PASS).**
1. Phase drift at most √2‖wz‖₂ (300 random frequency lists, symmetric about zero).
2. Unitary conjugates of off-diagonal matrix units span sl_n over R for n = 2, 3, 4.
3. Sign conjugation with half coefficients gives E(c) on the chosen pair and the identity on the other four (50 cases).
4. Every complex number of modulus at most 2 is a sum of two unit complex numbers (1000 cases); (C₁ke^{−ak})^j ≤ e^{−ajk/2} from k = 38 on for C₁ = 7, a = 0.3.
5. The commutator of unitaries supported on {Y = y} and {Y + X = y + x₀} is the identity off the pair (x₀, y), on all 64 pairs of Z₈ × Z₈ (30 cases).
6. Inserting a rotation between two fixed diagonals with log entries ±3 sweeps the larger log singular value continuously from 6 to 0.
7. Exhaustively for n = 3, 5: cyclic subtraction equals bitwise xor corrected bit by bit by a borrow that depends only on lower bits; simultaneous translation fixes Y − X.

**Verdict.** No gap. The phase estimates, the shift lemma and the cyclic crossing hold as stated.

## Round 113: the phase-test lower bound and the digit residue, AC section F5, C, 2026-12-14

**Why this target.** §F5 (AC L10724–10853) proves `thm:Ftest`: a state with lower cap l that passes s phase tests satisfies d(a,p)² ≥ sT²r − o(r), with near-uniqueness of minimizers, and `cor:Fdigit`, the full hot length uT·L on the digit residue. Every elliptic activation downstream (F7, F8, F13) starts from this bound. Earlier coverage: round 9 item 6 (list, Fourier, one entropy inequality, the midpoint identity) and round 81 (Astra's canonical-minimizer point). This round redoes the whole chain with its constants and quantifiers.

**By hand.**
1. *Removing the finer digits.* After the common flow toward q (the bits below each tested block and all of the other wires), z − j/K is a function of q: the finer digits, in [0, 1/K), plus τy. Since the phases commute, disp(Φ_{j/K}) ≤ disp(Φ_z) + disp(Φ_{z−j/K}), the first o(√r) by flow monotonicity and the second bounded by `lem:Fshift` at time T and by monotonicity after. The tested digit stays cold in the flowed step, and the flow contracts d(a,p). **Right.**
2. *The list.* m in (−K/2, K/2) twice and ±K/2 once: 2K entries, symmetric, every residue mod K exactly twice, |w| = 2π|m|/k ≤ πK/k bounded because K ≍ k. Relabelling by (m mod K, spectator bit) and the Fourier transform fix the ghost state by unitary invariance and turn the phase into translation by j. **Right.**
3. *Transfer to a classical anchor.* The first crossing of `lem:Fcross` with the fresh anchor as X; for h ≥ u only X translates in the (X, P) coordinates, so the displacement along the forward ray is convex and bounded, hence nonincreasing, and at h = u the quantum translation cancels. **Right.**
4. *Entropy.* For the independent product of the flowed state and the hot anchor, h(J₀) + h(T₀) = h(J₀, T₀) = h(J₀ + T₀, T₀) ≤ h(J₀ + T₀) + h(T₀) by subadditivity and the invertible change of coordinates. The translation has displacement o(√r) and the entropy of a reading of length L is √L-Lipschitz, so h(J₀ + T₀) = h(T₀) + o(r) since L = O(r). Hence h(J₀) ≤ −uL + o(r) at the flowed state, against −lL at the flowed step, and √L d(a,p) ≥ TL − o(r). The log bases match: log₂K digits of length log 2 each give L = s log K = sr + O(1). **Right.**
5. *Uniqueness.* The midpoint passes (displacement is convex) and keeps the lower cap; the CAT(0) inequality d(m,p)² ≤ ½(d(a,p)² + d(b,p)²) − ¼d(a,b)² with both near the optimum forces d(a,b)² ≤ 8·o(r). Near attainment is needed, as round 83 recorded. **Right.**
6. *Digit residue.* The entropy bound for J₀ holds uniformly after time T; projection to split products can only lower it, undoing the shift on q leaves it, and §D6 identifies minus the entropy on the kernel with the length of the quotient J₀, so the length is at least uL − o(r); the upper cap gives at most uL. The order (grade by q first) matters because the bound was proved after flowing toward q. **Right.**

**Checks (`tools/phase_test_bound_check.py`, 33 checks, ALL PASS).**
1. The frequency list for K = 4, 8, 16, 64: 2K entries, symmetric, every residue twice; the two endpoint characters agree on Z_K.
2. For K = 8 and every j, the discrete Fourier transform conjugates the diagonal phase to translation by j (by −j with the opposite sign convention), on both spectator copies.
3. H(J₀) ≤ H(J₀ + T₀) and H(T₀) ≤ H(J₀ + T₀) for independent laws on (Z_K)^s, 2000 random cases; control: J₀ = −T₀ makes the sum deterministic.
4. In the anchor-product model the entropy is √L-Lipschitz (worst ratio 1 up to rounding over 2000 cases), sharp for a constant shift.
5. With K the power of two nearest k, |L − sr| ≤ (s log 2)/2.
6. In the hyperbolic plane, constructed midpoints are at half distance and satisfy the CAT(0) midpoint inequality (1000 triples); the uniqueness arithmetic gives d(a,b)² ≤ 8ε.
7. Displacement of a random isometry of the hyperbolic plane is midpoint convex (1000 cases).
8. Exhaustively for 7-bit labels, x − j/K is exactly the value of the finer digits and lies in [0, 1/K); the phase factorizes with τy in the q part.
9. H(J₀ | q) ≤ H(J₀) on 1000 joint laws, the direction used in `cor:Fdigit`.

**Verdict.** No gap. The lower bound (F3), its near-uniqueness and the digit residue hold as stated.

## Round 114: the exit estimate and the knot state, AC section F6, C, 2026-12-14

**Why this target.** §F6 (AC L10854–10998) attains the phase-test bound: `lem:Fexit` bounds how far Brownian motion travels before it falls into a lattice of exponentially small holes, and `prop:Fknots` builds from it a state v with ℓ(v) − ℓ(p) ≤ Tr + O(1), d(v,p)² ≤ T²r + O(1) and displacement O(1) under every symmetric frequency list of bounded second moment. Earlier coverage: round 9 item 7 (`tools/ac_f56_check.py`: annulus and Azuma bounds, a small-k simulation, knot entropy, truncation), round 80 (Astra's second read) and rounds 81 and 83 (the knot entropy constant). This round adds what those did not: the constants as functions of k, the off-centre start, the failure accounting, the rounding of frequencies and the centre bounds.

**By hand.**
1. *Stopping rate.* Starting within d₀ of a lattice point, the hole of radius e^{−Ck} is hit before the circle of radius 2d₀ with probability log(2d₀/ρ)/log(2d₀e^{Ck}) ≥ log 2/(log 2d₀ + Ck) ≥ c/k with c = log 2/(|log 2d₀| + C), and that circle lies within 3d₀ of the start. Survival through ⌈Ak⌉ steps is at most (1 − c/k)^{⌈Ak⌉} ≤ e^{−cA}. **Right.**
2. *Distance.* The marked increments are centred (the exit point from a disk is uniform on its circle) and each coordinate lies in [−3d₀, 3d₀]. The maximal Hoeffding–Azuma bound at (C₁A√k − 3d₀)/√2 per coordinate has exponent about C₁²A/(36d₀²), free of k, and an incomplete last step adds at most 3d₀. **Right.**
3. *Knot entropy.* The start √k z_R has modulus O(√k), so the knot j has E|j|² ≤ 2|√k z_R|² + 2E D*² = O(k) whatever the centre. Gibbs against e^{−|j|²/k} gives log Σ e^{−|j|²/k} + E|j|²/k = log k + O(1), the lattice sum being πk up to an error e^{−π²k}. Failure sets j = 0 and records a symbol and the R truncated bits; its cost is the failure probability times O(R) plus a binary entropy, made bounded by enlarging the outer parallelogram at each k. Conditioning on the boundary parameter and coarse labels only lowers entropy. **Right.**
4. *Length and distance at the centre.* On each boundary reading the gain in length is T times the extra entropy and the squared distance is T² times it (refinement, §D2). Length is harmonic and squared distance subharmonic along W disks, so the centre has ℓ(v) − ℓ(p) ≤ T(r + O(1)) and d(v,p)² ≤ T²(r + O(1)). **Right.**
5. *Displacement.* On success the boundary query is the knot over √k, with bounded mean square, so the mean drift bound of `lem:Fmatched` is O(1); the leftover has modulus at most e^{−2k}/√k, inside (F2). The truncation error is at most √2·2^{−R} ≤ 2·2^{−R} ≤ e^{−2k} at R = ⌈4k⌉. Odd rounding of each frequency to a Gaussian integer keeps the list symmetric, leaves residuals of modulus at most 1/√2, keeps the second moment at most 2m₂ + 1, and bounds the entropy by Gibbs against a fixed discrete Gaussian, so the entropy part of `lem:Fphase` gives O(1). **Right.**
6. *Proves-too-much check.* The statement allows any symmetric list of bounded second moment, which is weaker than the uniform bound in the definition of the test, and F7 needs exactly this form, since it applies the proposition to Gaussian frequencies, which are unbounded (corrected in round 115; an earlier wording said the generality was more than F7 needs). Nothing in the proof uses a uniform bound: the drift is a mean and the entropy is bounded through the second moment. **Consistent.**

**Checks (`tools/knot_disk_check.py`, 14 checks, ALL PASS).**
1. Simulated hitting probability of a hole of radius 0.05 before the circle of radius 2 from distance 1: 0.182 against the formula 0.188 (4000 paths); the formula dominates log 2/log(2d₀/ε) for every start within d₀.
2. The per-step stopping probability is at least c/k for all k up to 5000 (unit square lattice, holes e^{−2k}), and (1 − c/k)^{⌈Ak⌉} ≤ e^{−cA}.
3. Walks with increments uniform on the circle of radius 3d₀, for k = 25, 100, 400 and A = 1, 2, 3: the simulated tail of the maximum stays below the maximal Azuma bound, whose exponent does not change when k is multiplied by four.
4. log Σ_{Z²} e^{−|j|²/k} − log(πk) is zero to double precision for k = 10 to 10⁴.
5. The Gibbs bound holds, and E|j|²/k stays bounded, for 300 knot laws centred up to 2√k away from the origin.
6. Odd Gaussian-integer rounding on 500 symmetric lists: symmetry kept, residual at most 1/√2, second moment at most 2m₂ + 1, entropy bounded as claimed.
7. Truncation error at most 2·2^{−R} ≤ e^{−2k} at R = ⌈4k⌉.
8. In a product model, the mean of boundary readings has length equal to the mean T·E and squared distance at most the mean T²E.

**Verdict.** No gap. The exit estimate holds with constants free of k, and the knot state meets the length, distance and displacement bounds as stated.

## Round 115: passing the phase test after averaging over rotations, AC section F7, C, 2026-12-14

**Why this target.** §F7 (AC L10999–11138) shows that the Maxwell projection a of the knot state passes the phase test with displacement O(1), uniformly in k (`prop:Frotation`), so that a and v both attain (F3) and are o(√r) apart, and it moves the activation to other real frames (`cor:Fframe`). The danger is uniformity: replica rotations mix the copies, and the bound has to be independent of the number n of copies. Earlier coverage: round 9 item 1 (`tools/ac_f78_check.py`), round 80 item 4 (Astra's coupling), round 81 (the canonical-minimizer quantifier). This round follows the order of limits and the n-dependence through every step.

**By hand.**
1. *Order of limits.* Every bound is taken first as the band radius N → ∞ at fixed k and n, and only the constants are required to be free of n. The translation and carry error is O_n(2^{−N}) and disappears in that first limit; the exceptional records cost O(nN) bits on an exponentially small set, so their entropy per copy also disappears. **Right.**
2. *Normalized drift.* For iid centred frequencies n^{−1}E|wᵗb|² = n^{−1}E|w₁|²‖b‖², and ‖b‖² ≤ Cn because G is an isometry and fractional coordinates are bounded. So the normalized drift is bounded independently of n. **Right.**
3. *Continuity in the frequency law.* At fixed k and n the displacement is a functional of a jointly symmetric law. The difference for two laws is bounded by the displacement for a coupled difference (composition of phases), optimal couplings of uniform lists are permutations (Birkhoff–von Neumann) and can be symmetrized at no cost, and at zero the rounding to a fine lattice with Gibbs against e^{−A‖w‖²} gives vanishing entropy, so the extension to laws of finite second moment is continuous. Nothing here needs uniformity in n, because it is used only to approximate one law at a time. **Right.**
4. *Gaussian frequencies.* A circular Gaussian vector with iid entries is invariant under Gᵗ, squared displacements add on tensor products, and `prop:Fknots` bounds each factor. That proposition is stated for symmetric lists of bounded second moment, not just bounded lists, and this is where the extra generality is used: Gaussian frequencies are unbounded. (Round 114 item 6 called the generality more than F7 needs; that remark is corrected here.) **Right.**
5. *Bounded frequencies from Gaussians.* With ξ a smooth compactly supported symmetric noise and |b| ≤ B, the common density f of ξ ± b/2 is bounded by sup ξ and supported in a fixed disk, so γ ≥ f/m for one m depending only on B. The mixture is exactly γ, the selected pair differs by b and every other pair by zero. Each slot vector is iid Gaussian across copies though the slots are coupled to one another, which is all that item 4 needs; subadditivity then bounds the rotated test by 2m times the Gaussian bound, free of n. **Right.**
6. *Projection and frame change.* Displacement is convex, so barycentres of orbit samples have displacement at most the mean, and moving a state by δ changes a displacement by at most 2δ. For `cor:Fframe`, pulling (1, i)G⁻¹(x, y)ᵗ back along G gives x + iy, the change of step is O(1) for a compact family of determinant ±1, and d(Ga, p) ≤ d(a, p) + d(Gp, p) = T√r + O(1). **Right.**

**Checks (`tools/rotation_pass_check.py`, 14 checks, ALL PASS).**
1. E|wᵗb|² = E|w₁|²‖b‖² for real symmetric and circular complex iid frequencies (Monte Carlo, within 2%); control: fully correlated entries give n² in place of n.
2. Gᵗ keeps covariance I and pseudo-covariance 0 for 50 Haar unitary and orthogonal G; control: a real Gaussian vector is not unitary invariant.
3. For 200 pairs of symmetric uniform lists of size 8, no doubly stochastic coupling beats the best permutation, and the negation-symmetrized permutation is also optimal.
4. With a bump noise and B = 1, one m (= 25) works for every law of b; the mixture equals γ on a grid; sampled differences are b on the selected pair and zero elsewhere, and ξ ± b/2 have matching moments.
5. In the hyperbolic plane, displacement of a composition is at most the sum, and moving the point by δ changes displacement by at most 2δ (2000 cases).
6. Squared displacements add on products and the normalized value stays below the factor bound.
7. Displacement of a barycentre is at most the mean displacement for Euclidean isometries.
8. The transformed query pulls back to x + iy for 300 random frames of determinant ±1.

**Verdict.** No gap. Every constant in `prop:Frotation` is free of the number of copies, and `cor:Fframe` holds as stated.

## Round 116: the diamond of conjugate activations and the detection of small shears, AC section F8, C, 2026-12-14

**Why this target.** §F8 (AC L11139–11296) is where the phase test turns into order: `thm:Fdiamond` shows each activation is pure with gain T over its marker, that the real activation keeps its whole gain on the residue band, and that A⁺ ∨ A⁻ = R⊗², A⁺ ∧ A⁻ = m⊗² (F4); `prop:Fshear` shows a shear with coefficient as small as exp(−O(k^β)) still moves the real activation by a multiple of √log k. The first square of the Hodge grid is (F4). Earlier coverage: round 9 item 2 (`tools/ac_f78_check.py`) and round 81 (the minimizer quantifier). This round checks each order step and the constants of the maximum-principle argument.

**By hand.**
1. *Saturation.* Ftest gives d(a, m₀)² ≥ T² in macroscopic units (the marker is a bounded unscaled distance from the step), the chord bound (D7) gives d² ≤ T·gain, and §F6 gives gain ≤ T. The slack T·gain − d² is Σ L·gap·(T − gap), so equality forces every gap into {0, T}, which is purity (§D9). **Right.**
2. *Order uniqueness.* Two pure objects above a common pure marker that pass the same tests and attain the same bound are at zero macroscopic distance (Ftest), interleaved by every positive shift (D8), and then equal in order by the last purity property of §D9. **Right.**
3. *Passing moves up.* For b ≥ a, adding b's label into a's is the shear of (D3) with x = b, y = a, whose bound 2T·e(b → a) vanishes because a ≤ b. Conjugating a's test by it and cancelling leaves b's test times the phase of the carry vector, which takes at most four values for a complex pair and is removed by `lem:Fshift`. **Right.**
4. *The square.* The join passes the tests for x ± iy, hence for x = (z⁺ + z⁻)/2 and y = (z⁺ − z⁻)/(2i), which are tests on two disjoint single wires, so Ftest applies with s = 2; this is why the proof passes to the separate real tests rather than using x ± iy, which sit on the same pair of wires. Valuation gives gain ≤ 2T, saturation gives equality and purity, R⊗² passes and attains, and order uniqueness gives the join. The meet lies above m⊗² with the same length; length is a strictly monotone valuation, so they are equal. **Right.**
5. *Clipping.* Clipping a pure activation at the top is geodesic interpolation with the cold anchor; interpolating the ghost alongside keeps the displacement convex and bounded at the cold end by `lem:Fmatched`, so passing persists. **Right.**
6. *Small shears.* On the disk |q − 1| ≤ t/(4K²), |log q| ≤ 2|q − 1|, so the frequencies Km′log q/(kt) are symmetric with modulus at most 1/(4k), and exp(kw·tj/K) = q^{jm′}. The harmonic function (K²/k)(2 log(8K²|q − 1|/t) − log|q|) is about 2 log 2 > 0 on the disk's boundary, grows with slope one in |log|q|| at 0 and ∞, and is at most (K²/k)·2 log(16K²/t) on the unit circle. With K² ≍ k^{1−β} and log(1/t) = O(k^β) that is O(1). Reflecting the leading block j ↦ K − 1 − j cancels the finer digits exactly, and log K/r → (1 − β)/2 > 0 gives the contradiction with the entropy inequality of Ftest. The maximum principle is applied only outside the small disk, where the majorant is harmonic. **Right.**

**Checks (`tools/diamond_shear_check.py`, 14 checks, ALL PASS).**
1. Chord bound d² ≤ T·gain in the anchor-product model, equality for pure gaps; the slack identity Σ L·gap·(T − gap).
2. In the exact Shannon model on F₂², the valuation identity on all pairs, strict monotonicity of length, and the diamond of two lines (meet 0, join everything).
3. Passing for x ± iy gives x and y with bounded coefficients, and scaled symmetric lists stay symmetric.
4. The carry vector of a complex pair is integral and takes exactly four values.
5. On the small disk: |log q| ≤ 2|q − 1|, the frequencies are symmetric with |w| ≤ 1/(4k), and the phase is q^{jm′} (2000 cases).
6. The majorant is positive on the disk's boundary, has slope one at 0 and ∞, and is at most 2 log(16K²/t) on the unit circle.
7. (K²/k) log(16K²/t) stays below 2.1 for β = 1/2 and log(1/t) = k^β, and log K/log k tends to 1/4; control: log(1/t) of order k makes it unbounded.
8. For P₃ and g = diag(q^e), D(q) = d(X, gXg*) is subharmonic (mean value on 60 circles), obeys the growth bound with constant 2‖e‖, and on the unit circle outside the small disk stays below the disk supremum plus M times the majorant with M just above the growth constant. A first version of this check used ‖e‖ for the growth constant and also sampled points inside the small disk; both were my errors, not the paper's.

**Verdict.** No gap. The complementary activations, (F4), the clipping assertion and the detection of small shears hold as stated.

## Round 117: the elliptic field set-up and the theta matrix at the cusps, AC section F9, C, 2026-12-14

**Why this target.** §F9 (AC L11297–11565) sets up the homogeneous field A(τ) = gA⁺ on the upper half-plane, states `thm:Ftheta` (the heat flow moves a homogeneous field near (A⁺)^{⊗m} by o(√r) and drives its energy to o(r/t)), and proves `lem:Fgate`: the theta matrix is holomorphic and invertible, has finite monodromy, has log singular values with bounded root mean square, and has column orders v_j at each cusp after whose removal it extends invertibly. Earlier coverage: round 9 (`tools/ac_f9_theta_check.py`, 16 checks of the theta identities and multipliers) and round 71 (the grid sits about 1/(3M) from the half-lattice, so only the RMS bound is uniform). Not yet checked by machine: the cusp argument itself, the homogeneity rule, the choice of g, and the finiteness of the bit group.

**By hand.**
1. *Homogeneity.* With L_γ = diag(1, −1)γ diag(1, −1), (1, γτ)L_γ = (1, τ)/(γ₂₁τ + γ₂₂), and L is multiplicative, so A(γτ) = L_γA(τ) is a consistent action. Two choices of g differ by a real determinant-one matrix keeping (1, i) up to a scalar, which is a rotation and fixes A⁺. **Right.**
2. *Column orders.* An entry of row σ, column j has lowest formal exponent D(f₂ + σw₂ + j/2)² − D(f₂ + 1/2)² + 1/24 (the 1/24 is the η left over from R/S²). Since D(x + 1/2) = 1/2 − D(x), the two column minima sit in opposite rows, so their sum is the lowest formal exponent of the determinant, whose leading coefficient is a product of leading coefficients of θ(2z_f) and θ(2z_w), nonzero because 2f, 2w ∉ ℤ². Actual column orders are at least the formal minima and add up to at most the determinant's order, so they equal v_j. This also covers entries that vanish identically. **Right.**
3. *Finite monodromy.* The bit matrices are generated, up to roots of unity of bounded order, by the binary Fourier matrix, diag(1, i) and the Paulis, which generate the single-qubit Clifford group: finite modulo scalars, with finitely many determinants. **Right.**
4. *Uniform estimates.* The log singular values are bounded by C(1 + log⁺1/dist(2f, ℤ²) + log⁺1/dist(p, ℤ²)). With b = (N/3, 0) and M a power of two, 2f₁ = (2M + 6i)/(3M) is never an integer, so dist(2f, ℤ²) ≥ 1/(3M); the proportion within s is O(s²) above the mesh. So every fixed moment is bounded independently of N and M, though the maximum grows like log M, as round 71 recorded. **Right.**

**Checks (`tools/theta_cusp_order_check.py`, 29 checks, ALL PASS).**
1. Exact q-series in rational exponents: S(f) has order D(f₂ + 1/2)²/2 off ℤ², and its tied lowest terms cancel exactly at integral f.
2. On 340 random rational blocks (denominators up to 12, 96 with tied rows, 2 with an identically zero entry), the computed column orders equal v_j exactly and the determinant has order v₀ + v₁ with a nonzero leading coefficient; v_j is bounded and Lipschitz in f₂; D(x + 1/2) = 1/2 − D(x).
3. (1, γτ)L_γ = (1, τ)/(γ₂₁τ + γ₂₂) for 500 random γ, and L is multiplicative.
4. A real determinant-one matrix keeps (1, i) up to a scalar exactly when it is a rotation.
5. The binary Fourier matrix, diag(1, i), X and Z generate 24 elements modulo scalars; control: adding diag(1, e^{iπ/4}) gives a group that keeps growing.
6. dist(2f, ℤ²) ≥ 1/(3M) on the shifted grid for M = 8 to 512 and both residues of N mod 3; the RMS of log⁺ of the inverse distances stays between 1.10 and 1.18 for both f and p; control: the maximum grows by about log 64 over the same range.

**Verdict.** No gap. The theta matrix has the stated invertibility, finite monodromy, uniform RMS bound and cusp column orders.

## Round 118: wire and label conventions and the energy of two nodes, AC sections G1 and G2, C, 2026-12-14

**Why this target.** §G1 (AC L12188–12265) fixes the conventions of the Hodge grid: wires dual to labels by the real part of the complex pairing, g_s as e^s on labels, two energy scales, macroscopic units. §G2 (L12266–12402) defines the two-node density M(α, γ) with X = M(1, 0), Y = M(0, 1), H = M(1, 1), proves `lem:homogeneous-pairs` (convexity, the symmetry H(a, b) = H(b̄, ā), monotonicity under comparison, slicing and shifts), the diagonal formula M_{a,a} = ½(α + γ)²p(a)², and `lem:diamond-comparison`. Earlier coverage: round 4 rebuild and Astra's T3G read; round 9 named G9–G10 but not these. No trunk-attack round and no script.

**By hand.**
1. *Conventions.* Re((x + iy)(u + iv)) = xu − yv, so the real Gram matrix is diag(1, −1); the label action dual to multiplication by c on wires is multiplication by 1/c, which is complex linear, and conjugating wires conjugates labels. The energy scale o(r/k) integrated over a dilation interval of length k gives o(r), as stated. **Right.**
2. *The form.* M is ½(P(L(1), L(1)) + P(L(i), L(i))) + 𝔟(L(1), L(i)); it is positive semidefinite by the area bound, like ½(|u|² + |v|²) + ω(u, v) for a Kähler pair. The example (α − γ)² has X = Y = 1, H = 0, which is why X and Y are estimated only after comparing with a diagonal pair. **Right.**
3. *Realizing M by fields.* The section z ↦ (1 − |z|²)^{−1/2}[[1, z], [z̄, 1]] of SU(1,1) takes the line ℂ(0, 1) to ℂ(z, 1) and has derivatives L(1), L(i) at 0 with α = γ = 1; the SU(2) section gives α = 1, γ = −1; conjugation by diag(c, 1/c) turns (α, γ) into (c²α, γ/c²), so all ratios are reached up to a speed factor. Conjugation followed by interchange of wires fixes every element of SU(1,1), which gives H(a, b) = H(b̄, ā); it does not fix SU(2), and the paper claims the symmetry only for H. **Right.**
4. *Diagonal.* The Hermitian parts of L(1) and L(i) both have eigenvalues ±(α + γ)/2. A U(2)-invariant pair (a, a) moves under a Hermitian generator with eigenvalues ±λ at speed √2·λp, so M_{a,a} = ½(α + γ)²p²; interchanging the wires fixes the first Hermitian part and negates the second, so the alternating term vanishes. Hence H(a, a) = 2p², the "+ 2p₀²" in the diamond comparison. **Right.**
5. *Diamond comparison.* Parallel comparison with (a, a) gives H(a, b₋) + H(a, b₊) ≤ H(a, b) + 2p₀². One shear speed at each output is bounded by the copy of a, so one of X, Y is O(p₀²), and √Y ≤ √H + √X gives the other: X + Y ≤ 2H + 3X ≤ C(H + p₀²). **Right.**

**Checks (`tools/two_node_energy_check.py`, 15 checks, ALL PASS).**
1. The pairing, its Gram matrix, the dual action 1/c, g_s and conjugation (500 cases).
2. The (α − γ)² example, and √Y ≤ √H + √X with X + Y ≤ 2H + 3X for 3000 positive semidefinite forms.
3. Derivatives of the SU(1,1) and SU(2) sections at 0 are L(1), L(i) with the stated (α, γ); the SU(1,1) section is in the group and moves the line correctly; diagonal conjugation reaches every positive ratio.
4. Interchange after conjugation fixes 300 random elements of SU(1,1); control: it does not fix SU(2).
5. The diagonal formula on 500 random (α, γ, p), with the swap behaviour of the Hermitian parts.
6. ½(|u|² + |v|²) + ω(u, v) ≥ 0, with equality at v = −iu.
7. The diamond bookkeeping gives X + Y ≤ C(H(a, b) + p₀²) with C = max(2, 3C_shear + 4).

**Verdict.** No gap. The conventions are consistent, and `lem:homogeneous-pairs`, the diagonal formula and `lem:diamond-comparison` hold as stated.

## Round 119: the first variation at a diagonal pair, AC section G3, C, 2026-12-14

**Why this target.** §G3 (AC L12403–12551) proves `lem:sweep-variation`: the one-sided derivative of X − Y along the geodesic from the diagonal pair (w_s, w_s) to (a, b) equals −(d/ds)[d(w_s, a)² − d(w_s, b)²] (G1). This identity is how the elliptic energy of a pair controls the difference of distances to a moving test node, which drives the partial isometry of §G4 and every square of the Hodge grid. The signs are the risk: two orientations, an inverse transpose, and a rescaling limit. Earlier coverage: round 4 rebuild and Astra's T3G read. No trunk-attack round and no script.

**By hand.**
1. *The difference.* With U = A + B (Hermitian plus skew) the lower generator is U* = A − B, so for any symmetric P and alternating b, M(U) − M(U*) = 2Σ_j P(A_j, B_j) + 2b(A₁, B₂) + 2b(B₁, A₂). Each term vanishes at t = 0 because skew generators fix the U(2)-invariant diagonal pair. **Right.**
2. *Symmetric part.* In the rescaled limit P_t(A, B)/t → ⟨πA, R_B v_E⟩ with R_B skew and R_BπA = π[B, A], so the sum is −2⟨πC, v_E⟩ with C = Σ[B_j, A_j] = diag(1, −1). The factorization exp(u(tA + B)) = exp(uB)exp(tC(t, u)) with C(0, u) = uA + O(u²) is what makes the limiting isometry a rotation plus a translation. **Right.**
3. *Matching the derivative.* In the parallel set |Mv − πC|² = M²d₀² − 2M⟨πC, v_E⟩ + |πC|², so the upper bound 2d₀(d(πC, Mv) − Md₀) tends to −2⟨πC, v_E⟩, and −C gives the reverse bound at a point of differentiability. exp(uC) is diag(e^u, e^{−u}) on wires and diag(e^{−u}, e^u) on labels, so it moves the pair to (w_{s−u}, w_{s+u}), and d/du[d(w_{s−u}, a)² + d(w_{s+u}, b)²] = −(d/ds)[d(w_s, a)² − d(w_s, b)²]. The signs in (G1) are consistent. **Right.**
4. *Alternating part.* A_j and B_{3−j} commute and exp(uB) has period 4π, so the cylinder is well defined; its limiting primitive vanishes by the parallel-set collapse (rank at most one) with cancelling caps, and lower semicontinuity with weights ε^{−1}, ε passes the signed integral to the limit because the horizontal energy converges. **Right.**

**Checks (`tools/sweep_variation_check.py`, 12 checks, ALL PASS).**
1. U = A + B, U* = A − B, with A Hermitian and B skew.
2. The difference identity for 500 random symmetric P and alternating b on the real 8-dimensional space of 2×2 complex matrices.
3. Σ[B_j, A_j] = diag(1, −1), and a skew operator turns Σ⟨πA_j, R_{B_j}v⟩ into −⟨πC, v⟩.
4. exp(uC) acts on labels by diag(e^{−u}, e^u), and the chain rule gives the right side of (G1) with its sign.
5. The parallel-set formula for 300 random vectors and the M → ∞ limit of the upper bound.
6. C(0, u) − uA is O(u²): halving u divides the error by 3.99 to 4.00.
7. [A₁, B₂] = [A₂, B₁] = 0, controls [A_j, B_j] ≠ 0, and exp(uB_j) has period 4π (not 2π).
8. B_j generates unitaries, so it fixes the diagonal pair.

**Verdict.** No gap. (G1) holds with the stated sign.

## Round 120: conservation of length by sweeping, AC section G4, C, 2026-12-14

**Why this target.** §G4 (AC L12552–12778) proves `thm:sweep`: two localized nodes with H(a, b) = o(r/k) and d(a, b) = o(r) have lengths within o(r), and `cor:sweep`: shifted defects are conserved along such edges (G3). This is the conservation law that makes the small-energy edges a partial isometry, and so it carries the whole Hodge grid. It combines a smoothing step, a strong-convexity minimizer, a discrete kernel, and an exact profile computation, each with constants that must not depend on k. Earlier coverage: round 4 rebuild and Astra's T3G read. No trunk-attack round and no script.

**By hand.**
1. *Smoothing.* Averaging a node over dilates g_s, s uniform on [0, k], keeps lengths (affinity and (E1)) and the hypotheses (convexity), and gives dilation speed O(k^{−1/2}): the derivative of the average is (step(s + k) − step(s))/k, whose norm is O(√k)/k. Comparing with (a, a) and relabelling reduces to (G2), since 2ℓ(a) − ℓ(b₋) − ℓ(b₊) = ℓ(a) − ℓ(b) when comparison keeps length sums. **Right.**
2. *Why the test node suffices.* Δ_t ⪯ tη_k I with η_k = o(r/k); Δ_t(1, −1) ≥ 0, and the reversal bound with property 1 gives Δ_t(1, 0) ≥ −tη_k − O(t/k). A positive semidefinite 2×2 form bounded on two independent vectors is bounded in norm, and O(1/k) = o(r/k) because r = log k → ∞. So by (G1) the s-derivative of the squared-distance difference is o(r/k), its change over [0, k] is o(r), and that change is −2⟨w_k − w₀, a − b⟩. **Right.**
3. *The minimizer.* With a single dyadic secant speed, the minimizer of d(v, g_hv)²/h² + k^{−2}d(v, f)² is the barycentre of g_hv, g_{−h}v and f with weights 1, 1, h²/k² (for an isometry, 2I − R − Rᵀ is the Hessian of the first term). The two-sided kernel K_n = tanh(α/2)e^{−α|n|} with 2 cosh α = 2 + h²/k² solves the same recursion and sums to one, and barycentre contraction gives (2 + ε)B ≤ 2B + εO(1), so B = O(1) uniformly in k and h. As h → 0, α ~ h/k and the kernel becomes ½e^{−|v|} in units of k. **Right.**
4. *The profile.* For |x| < A the density of μ * ½e^{−|·|} is exactly 1/(2A + 2): Lebesgue measure on [−A, A] loses ½e^{−(A∓x)} at the two ends and the atoms restore exactly that. With the band |j| ≤ C₀k and A > C₀ log 2 + 2, both x and x − 1 stay inside (−A, A), so the profile difference between s = k and s = 0 is the constant c* = −T/(2A + 2) on the band, and (D2) pairs it with the length difference. **Right.**
5. *Shifted defects.* Parallel comparison keeps orbit speeds, distances (√(d(a, b)² + d(a′, b′)²) = o(r)), localization and energy, so the sweep applies to the lower output and the first input, and (E2) subtracts; slicing reduces s > 0 to s = 0 on a narrower interval. **Right.**

**Checks (`tools/sweep_estimate_check.py`, 16 checks, ALL PASS).**
1. The kernel solves the discrete recursion to 1e−12 and is normalized; α/√ε → 1.
2. For 300 random orthogonal maps the minimizer equals the barycentre with weights 1, 1, h²/k².
3. The contraction inequality forces B ≤ C₀.
4. F′ = 1/(2A + 2) inside (−A, A) for A = 1.5, 3, 7.2 by quadrature, smaller outside; the tail integral e^{x−A}; on the band the profile difference is the constant −T/(2A + 2).
5. The squared-distance difference changes by −2⟨w_k − w₀, a − b⟩.
6. In the digit-flat model, steps k apart are about 0.70√k apart, and the exact average over dilates in [0, k] moves at speed 0.70/√k for k = 64 to 4096. A first version sampled the average at 257 points and showed a spurious growth of the speed; the exact average removes it.
7. A positive semidefinite form bounded by ε on (1, −1) and (1, 0) has norm at most 10ε.
8. The length bookkeeping of the diamond reduction.

**Verdict.** No gap. The sweep estimate and the conservation of shifted defects hold with constants free of k.

## Round 121: clamping, heating rows and the slow class, AC section G5, C, 2026-12-14

**Why this target.** §G5 (AC L12779–12922) builds the operation 𝓡 (heat the homogeneous disk field of a pair for time t = kr^{3/5}, take the base value, clamp): clamping gives uniform localization and orbit bounds, `lem:parallel-energy` says heating rows does not increase column energies, the elliptic pair S = clamp(A⁻, A⁺) satisfies d(𝓡(S), S) = o(√r) and H(𝓡(S)) = o(r/k), and the slow class d(a, m) = o(r^{3/4}) is preserved with H = o(r/k). These are what let §G6 build arbitrarily long paths of small-energy edges. Earlier coverage: round 4 rebuild and Astra's T3G read. No trunk-attack round and no script.

**By hand.**
1. *Clamping.* Comparing with the lower stop (keeping the higher output) and then the upper stop (keeping the lower) is, in a distributive model, the coordinatewise clamp: nonexpansive, idempotent, and the identity between the stops. The stops are dilate-averages with speed O(k^{−1/2}), and the shear bounds go through the triangular estimates of §G2 with orbit speeds at most exp(C′k). Clamping adds O(1) to a defect comparison and O(1/k) to H. **Right.**
2. *Heating.* The base value is a product of Maxwell factors: simultaneous U(n) mixing fixes it, and conjugating diagonal phases by unitaries reaches every unitary (spectral theorem), so the swap test of §D1 applies. Distances and summed defects contract by W comparison; column energies by the W submean inequality with transporters that commute with the vertical action. **Right.**
3. *The elliptic pair.* In the Cayley basis e₁ = (1, −i)/√2, e₂ = (1, i)/√2, SL₂(ℝ) becomes SU(1,1) and the symplectic form becomes the indefinite Hermitian form. The dual coordinates of (z₁, z₂) are (z₁ ∓ iz₂)/√2, and the conjugate of the first with the second is a unitary change of (x₁ + ix₂, y₁ + iy₂), so Maxwell symmetry makes the tensor square of the base activation exactly (A⁻, A⁺), with the conjugate on the first coordinate. Then `thm:Ftheta` with two copies and t = kr^{3/5} = o(kr) gives motion o(√r) and energy o(r/t) ⊂ o(r/k). **Right.**
4. *The slow class.* For slow inputs, the heated field of S is a test in the evolution variational inequality: initial squared distance o(r^{3/2}) divided by t = kr^{3/5} is o(r^{9/10}/k) = o(r/k), and the test's energy is o(r/t). The window o(r^{3/4}) sits strictly between the O(√r) motion and the o(r) hypothesis of the sweep estimate. **Right.**

**Checks (`tools/clamp_heat_check.py`, 8 checks, ALL PASS).**
1. The coordinatewise clamp is nonexpansive, idempotent and fixes nodes between the stops (2000 cases).
2. Cayley conjugation sends 500 random elements of SL₂(ℝ) into SU(1,1); the symplectic form becomes ±diag(1, −1).
3. The dual Cayley coordinates and the unitary change to (x₁ + ix₂, y₁ + iy₂) (500 cases).
4. Every unitary is VDV* with diagonal phases D (300 cases).
5. For gradient flows of convex quadratics, J(x_t) ≤ J(y) + |x₀ − y|²/2t and |x_t − x₀| ≤ 2δ + √(2tJ(y)) (300 cases), the two consequences of (C4) used here and in §F14.
6. The exponent arithmetic: (o(r^{3/4}))²/(kr^{3/5}) and r/t are o(r/k), and t = o(kr).

**Verdict.** No gap. Clamping, `lem:parallel-energy`, the elliptic pair estimate and the preservation of the slow class hold as stated.

## Round 122: extending a path in both directions, AC section G6, C, 2026-12-14

**Why this target.** §G6 (AC L12923–13052) turns the operation 𝓡 of §G5 into paths of low-energy edges as long as desired in both directions. It defines the metric ρ = δ(a,b) + δ(b,a) with δ = sup over positive shifts s of the ultralimit of D_s/r, proves `lem:heat-paths` (completeness of 𝓟, closedness of realizable tuples, edges as an isometric partial bijection, 𝓡 with 1/2-Lipschitz components), builds the ladder, extends a path by a Banach fixed point y_j = 𝓡₂(x_j, y_j), and then slices to the interior interval to get D(a,b) = D(b,a) = T and d² = 2T² for consecutive pairs. Earlier coverage: round 4 rebuild and Astra's T3G read. No trunk-attack round and no script.

**By hand.**
1. *The metric.* Splitting a positive shift s into two halves gives D_s(a,c) ≤ D_{s/2}(a,b) + D_{s/2}(b,c) up to o(r) (§E6), so δ satisfies the triangle inequality after the ultralimit and the supremum. Halving matters: with the full shift on both legs the inequality is false.
2. *Suprema together.* D_s is nondecreasing as s decreases, so each supremum is the limit as s ↓ 0, and the supremum of a sum of two such terms is the sum of the suprema. This is what the proof of the 1/2 factor uses ("the suprema can be taken together").
3. *Completeness and closedness.* The diagonal argument lets the tuple index grow slowly with k; at stage n only finitely many requirements (slowness, energy, the first n shift tests within 1/n) are imposed, each holding on an ultrafilter set, so their intersection is in the ultrafilter. Monotonicity in s turns the finitely many rational shifts into all shifts. Correct.
4. *The 1/2 factor.* 𝓡 contracts the sum of the two ρ distances, and its outputs form a realizable edge; by the partial isometry the two output distances are equal, so each is at most half the input sum. Both ingredients are needed.
5. *Extension.* For fixed x, y ↦ 𝓡₂(x, y) is 1/2-Lipschitz on the complete space of realizable paths (closed by the lemma, preserved by the ladder, nonempty since x itself is one). At the distinguished position the individual fixed point is unique and 𝓡 fixes S, so y_i = x_{i+1}; then 𝓡₁(x_i, y_i) = x_i, and successors along the first output path and along x agree by the partial bijection, so the first output path is x and y_j = x_{j+1} for j < n. Backward extension is the mirror argument with the target position. The text correctly keeps the ladder's own representatives at the new vertex instead of identifying representatives that only agree in 𝓟.
6. *Order equality.* On the width-T slice, d² ≤ T(D(a,b) + D(b,a)) in the product model, with equality exactly for pure pairs (every coordinate gap 0 or T); D = T in both directions with purity gives d² = 2T², matching the diamond formulas of §§D8 and F8.

**Checks (`tools/path_extension_check.py`, 23 checks, ALL PASS).** In an anchor-product toy with weighted shifted defects, translation edges and an averaging (clamped) heat map that fixes S:
1. Shift splitting gives the triangle inequality (4000 cases); control: the full shift on both legs fails.
2. D_s is monotone in s, self-defects vanish at positive shift, and suprema add (500 cases); control: non-monotone functions do not.
3. 𝓡 contracts the sum metric, its outputs form an edge, and each component is 1/2-Lipschitz (3000 cases); control: without the edge condition the two halves differ.
4. The Banach iteration contracts by 1/2 in the sup metric, gives y_i = x_{i+1} at S, reproduces x as the first output path, gives y_j = x_{j+1} and a new last vertex, and the backward version gives a new first vertex.
5. Ladder outputs at shared positions coincide.
6. A pure pair has D = T both ways and d² = 2T²; the chord bound holds on the slice (2000 cases); control: an impure pair is strictly below equality.
7. ρ ≤ √(total weight)·d, so vanishing CAT(0) distance gives identification.
8. Reflection about S maps x_j to x_{2i+1−j} and reverses edge direction.

**Verdict.** No gap. The metric, `lem:heat-paths`, the ladder, the fixed-point extension and the passage to order equality hold as stated.

## Round 123: transversality of opposite orientations, AC section G7, C, 2026-12-14

**Why this target.** §G7 (AC L13053–13203) proves `lem:grid-transverse`: if the saturated edges from a to b and c have opposite complex orientations then b ∧ c = a (b ∨ c = a for incoming edges), and on a band enlarged by ⌈5r/log 2⌉ positions restriction keeps the whole meet-to-join length difference. §G8 uses it to recover the old vertices of each square by joins. Earlier coverage: round 4 rebuild, Astra's T3G read, and round 9, which checked the p-adic Schanuel adaptation of this lemma (base five, spacing about k⁻²) against it. No trunk-attack round on AC's own parameters (spacing 2⁻ᵖ with k⁴/2 ≤ 2ᵖ ≤ k⁴).

**By hand.**
1. *Sign table.* Positive sides are meet → b₊ and a → join; negative sides are meet → b₋ and b₋ → join. `lem:diamond-comparison` with p₀ = O(1) gives X(a, b₊) = o(r) and Y(a, b₋) = o(r); the §C10 disk estimate on the shear torus gives the positive assertion, interchanging wires the negative one, and conjugate reversal the other two. At the meet the two outgoing sides have opposite signs and at the join the two incoming sides do, which is exactly the lemma's hypothesis.
2. *Order of limits.* The exceptional fraction ε is fixed first, then the outer radius R (so that the harmonic measure of the outer circle is below ε/2 uniformly in k), then k → ∞; the whole-boundary bound by comparison with (a, a) is the sum of the edge distances for every R, so the bad part contributes at most ε times a fixed quantity and vanishes as ε → 0. The order is right.
3. *Center calculation.* With basis (0,1), (1,1) the two centers are products in a common basis, the complementary line change is a bounded triangular move from colder to hotter (trivial in order by §E8), and tensorization adds squared distances.
4. *Lattice step.* For outgoing pure saturated edges the left side of (G4) is T(ℓ(b) + ℓ(c) − 2ℓ(a)) and (D7) bounds the right side by T(ℓ(b) + ℓ(c) − 2ℓ(b ∧ c)), so ℓ(b ∧ c) ≤ ℓ(a) ≤ ℓ(b ∧ c), and strict monotonicity of length on a modular lattice forces b ∧ c = a. Only modularity is used, not distributivity.
5. *Band restriction.* The dyadic shear 1/2 + iy and its inverse have denominators dividing 2ᵖ ≤ k⁴ = e^{4r}, so p ≤ 4r/log 2, inside the ⌈5r/log 2⌉ enlargement of `lem:smithsqueeze`. Directional defects can only drop under restriction and their sum is pinned by (G4), so both survive, and the restricted meet and join, bracketed by the restrictions of the original ones, keep the full difference.

**Checks (`tools/grid_transverse_check.py`, 20 checks, ALL PASS).**
1. Harmonic measure with AC's parameters at k = 4, 8, 16 (2ᵖ = 256, 4096, 65536): the average u of log|z − ζ| over the grid is −0.56 at zero for every k, at least −1.70 on the holes, and at least log(R − 1) on the outer circle; the outer harmonic measure is at most 0.287 (R = 10) and 0.180 (R = 100), the same for every k and decreasing in R. The nearest hole costs O(k^{3/2}/k⁴); control: holes of radius e^{−k⁴} would not be negligible.
2. Reflection z ↦ 1 − z̄ fixes the grid and keeps both parameters near the same grid point; control off the line Re z = 1/2.
3. Denominators and the Smith margin p ≤ 4r/log 2 < ⌈5r/log 2⌉ for k up to 10⁶; control: denominators k⁶ would exceed it.
4. exp(Ck − k^{3/2}) → 0 for C = 1, 5, 20.
5. Squared distances of product centers add.
6. In a weighted set model (pure saturated edges), (G4) holds exactly when b ∧ c = a (outgoing) and b ∨ c = a (incoming), 3000 cases each, with many controls failing (G4); in the subspace lattice of F₂⁴ the length argument and the modular law hold.
7. If restriction keeps both edge lengths it keeps d(b, c) and the meet-join difference (2000 cases); control: a shortened edge can lose it.

**Verdict.** No gap. The sign table, the dyadic disk, the center calculation, (G4), the lattice step and the band statement hold as stated with AC's own parameters.

## Round 124: the Hodge grid and its finite resolution, AC section G8, C, 2026-12-14

**Why this target.** §G8 (AC L13204–13391) assembles `thm:grid` (nodes W_ij, |i|, |j| ≤ N, forming a lattice grid in macroscopic order with saturated steps of length T, i-steps positive and j-steps negative, conjugation swapping i and j, W₀₁ = A⁻, W₁₀ = A⁺) and `cor:grid-resolution` (restrictions to a band are pure with profiles 2T|I ∩ [0, ∞)| and 2T|I ∩ [−1, ∞)|, and a band of radius 2 + 12N keeps the whole interval [W₋N,₋N, W_N,N]). It states `lem:ranktwo`, proved in §H5. Earlier coverage: round 4 rebuild (HUNT, "AC §G cited results") and Astra's T3G read, both by hand. No trunk-attack round and no script.

**By hand.**
1. *Grid from the path.* Meets below weight one and joins above. A square at weight zero is a diamond of two adjacent weight-one nodes; the meet's two sides have squared distance at most T² each by (D7) and sum to the 2T² between the middle vertices (§D8 Pythagoras at the meet), so both are T². Passing down a weight, the two upper sides of the next square already have opposite signs, so `lem:grid-transverse` makes their common top the join, and the meet is the bottom by construction. Upward is dual. Pasting w₂₀ ∧ w₀₁ = (w₂₀ ∧ w₁₁) ∧ w₀₁ uses w₀₁ ≤ w₁₁ and associativity only.
2. *Where the metric is used.* A purely lattice-theoretic version of this construction fails in a modular lattice: with three lines of the plane over F₂ (the lattice M₃) as a weight-one path, the two meets at weight zero coincide and no grid results. What excludes this in AC is (G4) at each square, which the M₃ configuration violates. So the grid really rests on §G7, as the proof says.
3. *Uniformity in k.* Clamped representatives (§G5), interior slicing (`prop:padslice`) and `lem:padtails` keep uniform localization, and only finitely many operations (bounded by N) are used, so C depends only on the index range and the number of factors.
4. *Finite resolution.* At radius R ≥ 2 the weight-zero and weight-two profiles are 2TR and 2TR + 2T, so each two-step path gains 2T and, since neither step can gain under restriction, each keeps T. Below weight zero neither index can be N, so both successors and their join stay in the index square; above weight two both predecessors do; every weight-one vertex has a neighbour of each weight. Each step of `lem:grid-transverse` enlarges by ⌈5r/log 2⌉ digits, which is 5 coordinate units plus at most log 2/r, so 6 units with endpoint rounding; at most 2N steps give radius 2 + 12N. The final assertion sums along an increasing path and applies `lem:Dinterval`.
5. *Path length.* The construction needs the weight-one path from (−N, N + 1) to (N + 1, −N), 2N + 2 nodes; the text's "long enough finite path" covers this.

**Checks (`tools/hodge_grid_check.py`, 17 checks, ALL PASS).** In a two-chain anchor-product model at temperature T:
1. Built only from the weight-one path, the meet/join recursion reaches every node of the square, reproduces the product grid, has coordinatewise meets and joins, saturated steps of length T with squared distance T², weight-one neighbours at D = T both ways and d² = 2T²; the shortest path that suffices has 2N + 2 nodes (shorter ones miss nodes).
2. d(a, b)² = d(a, m)² + d(b, m)² at the meet (2000 cases), and each side is at most T².
3. The pasting identity.
4. Conjugation (swapping the chains) interchanges i and j.
5. Control: in M₃ the meets collapse, and (G4) fails there.
6. Profiles at radius R ≥ 2 with the whole gain on [−1, 0); the index-square boundary claims for N = 1 to 6; 2N enlargements of 6 units give 2 + 12N; ⌈5r/log 2⌉ digits are within 6 units with rounding for k ≥ 4.

**Verdict.** No gap. The grid, its uniformity in k and the finite-resolution corollary hold as stated, given `lem:ranktwo` (§H5).

## Round 125: recentering at a finite bottom temperature, AC section H2, C, 2026-12-14

**Why this target.** §H2 (AC L14011–14220) proves `lem:H-recenter`: the contraction that moves the grid's templates from a bottom at −∞ to the ordinary identity wire Q is isometric on capped states, takes X(c) to Y[0, c], lets group isomorphisms act on the finite-bottom labels alone, recovers the reading step from Q up to O(1), and does not raise transport energies. The arithmetic estimates of §§H4–H9 all run in this recentered system. Earlier coverage: my round 2 rebuild (T3H item 1) and Astra's T3 read. No trunk-attack round and no script.

**By hand.**
1. *Busemann evaluation.* In the squared convention of §D3, h_t(x) = (d(x, r_t)² − t²L)/(2t). The CAT(0) comparison for the triangle x, r₀, r_T with T → ∞ gives d(x, r_t)² ≤ d(x, r₀)² + 2t h(x) + t²L, so 0 ≤ h_t(x) − h(x) ≤ d(x, r₀)²/(2t): exactly the paper's D²/(2t) for a ball about the ray's base point (about another center the radius just grows by a fixed amount). This is what lets Busemann evaluations commute with the pointed limit.
2. *b⁻(z) ≤ 0.* Subadditivity for the coordinates X and X′ − X, the symmetry taking X′ − X to −X (same ray as X), and the product rule with X′ at its reference give 2b⁺(X) ≥ b⁺(X), so b⁺(X) ≥ 0; the two opposite Busemann values on the parallel set sum to zero.
3. *b⁻(z) ≥ 0 and isometry.* Φ cannot raise the negative Busemann value, and its output follows a path whose X factor is exactly X(T − s), so the input value is zero. Along z_s the tested value is at most −sL and, by the √L-Lipschitz bound over a path of length s√L, falls by at most sL; equality pins the path to the directed ray. Then d(x₁, x₂) = d(Φz₁,ₛ, Φz₂,ₛ) ≤ d(z₁,ₛ, z₂,ₛ) ≤ d(x₁, x₂).
4. *Spectator.* The shears X ← X + X′ and X′ ← X′ − X compose to the signed swap (x, x′) ↦ (x′, −x), and conjugating a permutation of the fresh copy X′ by it gives the same permutation of X, so spectator permutations act trivially.
5. *The step.* Subtraction modulo 2ᵐ and subtraction in the product of the lower and upper digit groups differ by at most one borrow per coordinate, so each reading determines the other up to log 2, and (D1) turns the common start into an O(1) distance that common ray movement cannot increase.

**Checks (`tools/recenter_busemann_check.py`, 14 checks, ALL PASS).**
1. 0 ≤ h_t − h ≤ D²/(2t) in Euclidean space, the hyperbolic plane and R × H² with an oblique ray (3000, 3000 and 2000 cases); a perpendicular point attains D²/(2t), so the constant is sharp.
2. In the hyperbolic plane the scaled Busemann drop along the ray is exactly sL and 400 random paths of the same length never beat it; bent paths fall strictly short.
3. The subadditivity chain for Shannon entropy on Z/8 with X′ at its reference (500 cases).
4. The two shears give the signed swap on Z/8, and conjugation moves permutations to the spectator.
5. The one-borrow property on Z/64 split at two digits, and conditional entropy between the two readings at most log 2 (200 random laws); control: it is not always zero.
6. The isometry sandwich.

**Verdict.** No gap. The Busemann error bound is exact with the stated constant, and the recentering lemma's four assertions hold as stated.

## Round 126: quadratic tails, the tangent entropy bound and linear digit readings, AC sections H3a and H3b, C, 2026-12-14

**Why this target.** §§H3a–H3b (AC L14221–14486) set the units of the swap experiment (λ = L*^{−1/2}, R = k√r, R₀ = TR/√2), prove `lem:H-tails` (no loss of second moment at large thresholds), `lem:H-tangent` ((H3): the tangent distance at Q is at least the symmetric conditional entropy over r), `cor:H-box` (for linear digit readings both sides of (H3) and the endpoint distance have the same limit), and the robustness of tangent actions under e^{−c/λ} matrix errors. These are the metric inputs of the swap square checked in round 79. Earlier coverage: my round 2 rebuild (T3H items 2–4) and Astra's rank-two read, which replaces the H3b extraction in its own route. No trunk-attack round and no script.

**By hand.**
1. *Units.* nR₀² = n(Tk)²r/2 is the squared-distance divisor of §G10, as stated. In `lem:H-tails` the apartment point ((a, b), (0, a + b)) is the midpoint of ((0, 2b), (0, 2b)) and ((2a, 0), (0, 2a)), whose top and bottom lists agree up to order, so both endpoints are products of wires Q up to a permutation; laws on segments scale by the fraction, so tails pass to the midpoint.
2. *Tangent cone.* For two geodesics from Q, d(γ₁(f), γ₂(f))/f is nondecreasing in f by CAT(0) comparison, so its limit at f → 0 exists and is at most the endpoint distance, as the text says.
3. *Binning.* For each bin E|Z_j − Σp/M| ≤ (Var Z_j)^{1/2} = (Σp_i²(1/M)(1 − 1/M))^{1/2}, and summing over M bins gives at most (MΣp_i²)^{1/2}. With p_i ≤ e^{−L*(H(S|S′) − ε)} and log M/L* below H(S|S′) − ε this tends to zero.
4. *Four-point step.* With C a coarsening of A (Pythagoras), C′ of A′, and the cross pairs independent (orthogonal), the pairing equals d(Q, C)² + d(Q, C′)² = d(C, C′)², and the CAT(0) four-point bound gives d(A, A′) ≥ d(C, C′). Dividing by the common fraction and letting it go to zero gives (H3).
5. *Linear digit readings.* The covering argument gives an index K with H(K|S) + H(K|S′) = O(1) and H(K) ≥ log(|Γ|/|2U|); the injection (a_u + i, b_u − i) ↦ (u, i) gives |A ∩ B′||U| ≤ |2A||2B′|; together I(S; S′) ≤ H(K) + O(1). The CAT(0) diagonal inequality then gives the matching upper bound.
6. *Robustness.* By the Neumann series ‖(I + E)^{−1} − I‖ ≤ ε/(1 − ε), and an error e^{−c/λ} carries scale e^{ρ/λ} to at most e^{−ρ/λ} when 2ρ ≤ c, so the perturbed matrix fixes every bounded presentation between Q[ρ] and Q[−ρ], hence the tangent vectors.

**Checks (`tools/swap_geometry_check.py`, 17 checks, ALL PASS).**
1. The unit identity and the apartment midpoint.
2. In the hyperbolic plane d(γ₁(f), γ₂(f))/f is nondecreasing (300 cases) and tends to the Euclidean law of cosines, at most the endpoint distance.
3. The binning bound (60 laws, 300 random assignments each; worst ratio below 1).
4. The apartment identity and d(A, A′) ≥ d(C, C′) (500 cases); the four-point bound in the hyperbolic plane (5000 quadruples); control: it fails on the sphere.
5. On (Z/2ᵐ)², m = 5, 6, 7, with S reading upper digits in standard coordinates and S′ in the unimodular coordinates (1 1; 1 2): the sumset inequality, I(S; S′) ≤ log(|Γ||A ∩ B′|/(|C||D|)), the index K from a greedy maximal disjoint family of translates of U, H(K) ≥ log(|Γ|/|2U|); I grows by log 4 per digit while H(K|S) + H(K|S′) stays at about 0.51 and I − H(K) at about 1.6 to 2.0.
6. The Neumann bound (300 cases) and the shift arithmetic, with a control for 2ρ > c.

**Verdict.** No gap. The units, the tail lemma's apartment, (H3), its exactness for linear digit readings and the robustness claim hold as stated.

## Round 127: Cauchy transport and the ideal lower bounds, AC section H4 and the end of H3, C, 2026-12-14

**Why this target.** §H4 (AC L14719–15049) builds the operator T_pq (a global frame F, a meromorphic section with prescribed principal part at p, its Laurent jet read at q) and proves `lem:Hshort` (on a short path T_pq is within C_k e^{−cD} of parallel transport, with C₁ independent of k, n, B), `lem:Hcalibration` ((H6) and the leak bound (H7)), the realization of a finite diagram at a common replica level (§H4c), and the determinant-one gate U for a loop (§H4d). The end of §H3 (L14641–14718) proves `prop:H-ideal`, the 2a² displacement and rectangle lower bounds used in the equality step of §H10. Earlier coverage: my rounds 2 and 3 rebuilds (T3H item 8, HUNT "AC Prop H-ideal") and Astra's T3 and rank-two reads. No trunk-attack round and no script.

**By hand.**
1. *The frame.* The module of sections is projective over a localization of a polynomial ring in one variable, a principal ideal domain, so it is free; ρ(F_*) has norm at most the sum of the absolute values of the group-algebra coefficients because permutation matrices are unitary, so the bound does not see multiplicities. For the trivial representation F = 1 and T_pq is the identity, with no denominator p − q.
2. *Short paths.* In a common chart Φ is analytic and [Φ]_{p,D} = P exactly, so T_pq − I is only the Taylor tail at q read back at p: the tail costs 2^{−C₁D} against a Cauchy growth e^{(C + C′)D}, so a fixed C₁ with C₁ log 2 > C + C′ gives e^{−cD}. C₁ cannot be 1: then the read-back amplifies instead.
3. *Mode count.* With λD in [η√r, 2η√r) and R = k√r, (H7)/R ≤ ε′/η + 2η, and a realization excess u ≤ ηr adds at most 1/k. Letting η → 0 with ε′/η → 0 makes the normalized leak vanish.
4. *The gate.* The four factors are block unipotent or a block rotation, so det U = 1 identically; the product is (2A − AB′A, AB′ − 1; 1 − B′A, B′), which is diag(A, A⁻¹) when B′ = A⁻¹. Equal normalized log volume then turns a one-sided o(R) leak into a two-sided one.
5. *Ideal lower bounds.* By Smith normal form an integral matrix of nonzero determinant has kernel on (Z/2ᵐ)^d of size at most |det|, independent of m, so the transported external reading keeps all but O(1) of its nats given the old labels, and (H3) gives 2a². For the inverse, U(V ∩ U⁻¹V) = UV ∩ V, so the off-diagonal ranks agree.

**Checks (`tools/cauchy_transport_check.py`, 10 checks, ALL PASS).**
1. Trivial frame: T_pq P = P exactly in rationals (20 cases).
2. Frame F = (1, 1/(1 − 2z/3); 0, 1), p = 0, q = 1/4, a disk of radius 1 about q in the chart, exact rational arithmetic: max entry of T_pq − I at D = 4, 8, 12, 16 is 2.5e−9, 5.5e−16, 1.4e−22, 3.6e−29 for C₁ = 5 and 1.9e−4 down to 1.3e−10 for C₁ = 3; control: for C₁ = 1 it grows from 1.1 to 67.
3. The gate's product formula, det U = 1, and the inverse case (200 cases, blocks of size 1 to 4).
4. The mode-count and realization-excess inequalities, and η = √ε′ sends the leak to zero.
5. Kernels of four integral 2 × 2 matrices on (Z/2ᵐ)² are at most |det| and stabilize in m; the transported reading's entropy given the old labels is at least its nats minus log|ker|; dim(V ∩ U⁻¹V) = dim(UV ∩ V) for 100 unimodular U.

**Verdict.** No gap. The frame, `lem:Hshort` (with C₁ fixed independently of k, n, B), (H6)–(H7) and the mode count, the realization order of §H4c, the determinant-one gate and `prop:H-ideal` hold as stated.

## Round 128: rank-two transport and the size of a block, AC section H5, C, 2026-12-14

**Why this target.** §H5 (AC L15050–15245) proves `lem:ranktwo` (used by the finite resolution of §G8) and `prop:Hnorm` (d(y, b_m)² = d(x, b_e)² for either baseline, which is Assertion 3 of Thm H.1, also for complex parameters and near the punctures). Earlier coverage: my round 2 rebuild, round 75 (the hypotheses of `prop:Hnorm` where ZP borrows its proof), and round 82, which checked Astra's exact parity proof of the rank-two displacement and the Γ(4) counts with a script. This round covers the parts no script has touched: the size case split, the equality argument of `prop:Hnorm`, and the near-puncture transfer.

**By hand.**
1. *Rank two.* With L = d(x, b_e)² and v the size of y, L ≤ d(y, b_m)² ≤ v (cold baseline) or ≤ L − v (hot baseline) forces v = L or v = 0, and comparability gives equality in order with the external component's anchor. The Γ(4) facts (index 24, six cusps of width four, genus 0, torsion-free) and the Gaussian-integral Cayley monodromy were checked in round 82.
2. *`prop:Hnorm`.* §D8 bounds d(y, cold)² by the size of y and d(y, hot)² by its complement, each with equality exactly for pure y; the step's two squared distances sum to the full length. So the two swap lower bounds force equality, purity and the step's size, exactly as the proof says.
3. *Near a puncture.* With u₁ = 1 and |u_j| ≤ C₀^j, |u(t)| ≥ |t| − C₀²|t|²/(1 − C₀|t|) ≥ |t|/2 once |t| ≤ e^{−k^{7/10}} and k is large. For a harmonic function on the annulus ρ₀ < |z| < a, Cauchy–Schwarz in the log radius gives (change of circular mean)² ≤ (2π)⁻¹ log(a/ρ₀) ∫|∇u|², which is π⁻¹ log(a/ρ₀) times the energy ½∫|∇u|²; with either convention the paper's bound holds, and c log|z| shows the constant is sharp. With ρ₀ = e^{−C′k}, log(a/ρ₀) = O(k) and O(k)·o(kr) = o(k²r) = o(R²).
4. *Branched covers.* Pulling back by a degree-d branched cover multiplies the Dirichlet energy by d, so the degree-normalized energy upstairs is the energy on the sphere, as the proof uses.

**Checks (`tools/rank_two_size_check.py`, 10 checks, ALL PASS).**
1. The case split on a grid of v.
2. In the width-T anchor model the two §D8 bounds hold (3000 cases), are equalities exactly for pure y, and two lower bounds summing to the full length force purity and the step's size (2000 cases).
3. The puncture lower bound for random series with |u_j| ≤ C₀^j, C₀ ≤ 50, k ≥ 30 (2000 cases); control: at |t| = 1/(3C₀) it fails.
4. The circular-mean bound for 300 harmonic functions on annuli with ρ₀ from 10⁻⁶ to 10⁻¹, with equality for c log|z|.
5. Re(z^d) has d times the energy of Re z on the unit disk, d = 1, 2, 3, 5.
6. The exponent bookkeeping.

**Verdict.** No gap. `lem:ranktwo` and `prop:Hnorm`, including the passage to the punctures, hold as stated.

## Round 129: choosing the same loop at both sets of embeddings, AC section H6, C, 2026-12-14

**Why this target.** §H6 (AC L15246–15400) builds the single arithmetic matrix U(t) used at both packets: the path choice over Q(i) (§H6a, a support-point argument along the ultrafilter), the descent to one number field per k (§H6b, Puiseux), inertia equivariance U(τt) = P_τ U(t) P_τ⁻¹, relabeling to integral Betti coordinates, and `lem:Hanalyticgrowth`, the bound (H8) log⁺‖U^{±1}‖ ≤ C(1+s)D + O_k(1)(1+s) on |t| = e^{−s}. Earlier coverage: my first read (nodes/T3H.md item 11) and the rebuild in nodes/T3.md; no script had touched this section, and no trunk-attack round had.

**By hand.**
1. *Uniformity (§H6a).* For an open set O and weak convergence, liminf μ_n(O) ≥ μ(O) > 0 when O is a neighbourhood of a support point. Every condition imposed is open (distinct limits of consecutive vertices, avoiding punctures and forbidden coincidences, short steps, a fixed homotopy class), so a fixed fraction of each packet survives. The argument needs openness: a closed condition can lose all its mass in the limit.
2. *Descent (§H6b).* A finite étale cover of the punctured formal disk in characteristic zero splits after a finite constant extension and a root of the parameter; with finitely many covers and vertices at each k, one field serves for all B, n.
3. *Inertia.* Along the loop each step is written in fiber coordinates at its two ends; a change of coordinates at an intermediate vertex cancels between consecutive steps, and the change at the common endpoint conjugates U.
4. *Relabeling.* Permutations preserve Q, displacements and the property that g is a permutation, so both experiments are unchanged. This needs permutations: a unimodular shear would change Q.
5. *(H8).* The entries of T_pq are polynomials in Taylor coefficients of F, F⁻¹ of order < C₁D and in binomials of p − q, with no denominator p − q (so T_pp = I and coincident vertices are harmless). At a moving vertex at distance ≍ |t| from a pole, Cauchy on a disk of radius c|t| gives log|a_j| ≤ log M + j(s + log 1/c), with log M = O_k(1)(1+s) from the bounded pole order. Order ≤ C₁D times (1+s) is the exponent; the constant C is proportional to C₁, which `lem:Hshort` fixes independently of k, n, B. The inverse is the reverse loop with inverse shears, so it has the same factor norms; this matters, since a determinant-one matrix in growing dimension can have ‖B⁻¹‖ of order ‖B‖^{dim−1}.

**Checks (`tools/same_loop_check.py`, 18 checks, ALL PASS).** Exact rationals for T_pq with the frame [[1, 1/(z−e)],[0,1]].
1. T_pp = I exactly for D = 3, 6, 9 at distance 1/64 from the pole; T_{p,p+2⁻³⁰} is within 7e−80 of I; (e − q)^{C₁D} times an entry is a polynomial in q.
2. log‖T_pq‖/((1+s)D) ≤ 1.91 for s = 2 to 10 bits, D = 4 to 12, both directions (C₁ = 2). The bound is sharp in s: the slope d log‖T‖/ds is 24.1 for fixed to moving (C₁D = 24) and 11.0 for moving to fixed (D = 12).
3. The Cauchy chain for 1/(z − ε) at radius c ε, c = 1/4, 1/2.
4. Inertia: intermediate relabelings cancel and the endpoint conjugates; control: changing one end only does not.
5. Permutation relabeling keeps Q and distances; control: a shear does not keep Q.
6. y = z√(1+z²) solves y² = t(1+t), t = z², to order 40 over Q; control: y³ = 2t needs Q(2^{1/3}).
7. The reverse loop inverts U with the same factor norms; control: the det-one matrix with ‖B⁻¹‖ ≫ ‖B‖².
8. Portmanteau for an open neighbourhood; control: a closed condition loses its mass.

**Verdict.** No gap. The same arithmetic loop works at both packets, U is equivariant for inertia, and (H8) holds with C depending only on the fixed C₁ and the cover data at k.

## Round 130: heights of the matrix series, AC section H7, C, 2026-12-14

**Why this target.** §H7 (AC L15401–15692) proves `prop:Hseries`: the Puiseux coefficients of U^{±1} satisfy (H9) log⁺|[t^j]| ≤ b_v + a′_v(j + m) with m = CD + O_k(1) and (H10) Σ n_v a′_v ≤ C(1 + h_b + log k + A). This is where the level cover must cost only logarithmically in the level, also at places above 2 (`lem:Hdyadic`), and where the slopes survive differentiation, the moving arc and convolution (§H7b). Earlier coverage: my first read (nodes/T3H.md) and the rebuild in nodes/T3.md; no script and no trunk-attack round.

**By hand.**
1. *`lem:Hdyadic`.* Induction on a central series of the 2-group: lifts of the quotient marking form a Z/2-torsor that the marking splits near zero, so it extends across zero; Kiehl and the PID property of the one-variable Tate algebra make the minus eigenspace free, its generator squares to a unit, and after normalizing the constant term to 1 the square root is the binomial series. It converges once the nonconstant part has norm < |4|_v, because ν₂(binom(1/2, j)) = −j − ν₂(j!) ≥ −2j and the coefficients are integral at odd places. Each step costs a factor |4|_v of radius, so the loss is |4|_v^{log₂|G|}, and with log₂|G| = O(1 + log k) the dyadic loss is C(1 + log k) log|2|_v⁻¹. The per-step |4| is generous: for (1+s)^{1/2^m} the true radius is ν₂(s) ≥ m+2, and the lemma's ν₂(s) ≥ 2m+1 lies inside it.
2. *Level two.* The simple-root contraction: with coefficient sizes ≤ M_v and |s| < M_v⁻⁴, the root functions have norm ≤ M_v a and the map has Lipschitz constant ≤ M_v² a < 1; the product formula gives Σ n_v log M_v = O(1 + h_b).
3. *§H7b.* Fractional upper indices a/e at p | e: ν_p(l!) ≤ l/(p−1) ≤ l ν_p(e), so −ν_p(binom(a/e, l)) ≤ 2l ν_p(e), and Σ n_v log|e|_v⁻¹ = log e = O(1 + log k) because the ramification indices are e₀ times 2-group orders. Composition counts are 2^{j′−1}, so their logarithms are O(j′). Taking the i-th derivative before substituting w = u(t) keeps the slope a′_v + O(1) in j + i.

**Checks (`tools/series_height_check.py`, 17 checks, ALL PASS).**
1. ν₂(binom(1/2, j)) = −j − ν₂(j!) ≥ −2j for j < 200; integral at 3, 5, 7, 11, 13.
2. √(1+s) over Q₂: the series converges on ν₂(s) ≥ 3, partial sums at s = 8 square to 9 to 2-adic precision 125; control: 5 is not a 2-adic square, so radius |4| is sharp for one step.
3. (1+s)^{1/2^m}, m ≤ 6: exact coefficient valuations, convergence on ν₂(s) ≥ m+2, the lemma's radius inside it; control: 1 + 2^{m+1} has no 2^m-th root in Z₂ for m = 1, 2, 3.
4. ν_p(binom(a/e, l)) ≥ −2l ν_p(e) for e ∈ {2, 3, 4, 6, 8, 9, 12}, worst ratio 1.98; integral when p ∤ e.
5. The root series of y = us + vy² with |u|₃ = |v|₃ = M = 9 (Catalan coefficients) solves the equation and satisfies |c_n| a^n ≤ M a on a = M⁻⁴.
6. log of the coefficient of t^j in (F^{(i)}/i!)(t(1 + t/2)) ≤ (a′ + 2)(j + i) + 1 for ρ = 1/2, 1/8, i ≤ 20, j ≤ 30 (max ratio 0.67).
7. Compositions, Σ ν_p(e) log p = log e, log lcm of e₀ and 2-group orders ≤ log e₀ + 3 log k; control: an lcm of many distinct primes is not logarithmic, which is why the reduction to the 2-group kernel matters.

**Verdict.** No gap. The dyadic radius loss is as stated (with room to spare), the slopes are uniform in B and n, and (H9)–(H10) follow.

## Round 131: propagating a lower bound across the annulus, AC section H8, C, 2026-12-14

**Why this target.** §H8 (AC L15693–15879) carries the lower bound from the inner circle |t| = e^{−S}, where the Hodge field calibrates U, out to the smooth point c, where U is exponentially close to the ideal permutation: `lem:annular-comparison` (H12)–(H13) and `rem:annular-order`. It is the step that turns the tangent-cone action of `prop:H-ideal` into a statement on the inner circle. Earlier coverage: my round-2 rebuild by hand (HUNT round 2, "H8 annular comparison") and nodes/T3H.md item 13; no script and no trunk-attack round.

**By hand.**
1. *Harmonic measure.* h(t) = log(c′/|t|)/(S + log c′) solves the Dirichlet problem with 1 inside and 0 outside, and h = h(c) ≍ 1/S. Conditioning the exit law from c on the inner circle gives a law dominated by a fixed multiple of the uniform phase law: the nonconstant Fourier modes at c are of order (e^{−S}/c)^{|n|}, far below h ≍ 1/S.
2. *Harmonic amplitude.* sup_v min(hv, ξ − (1−h)v) = hξ (the two lines cross at v = ξ), so the meshed join gives the segment point at fraction h(t), with fixed equations.
3. *Submean step.* Join volumes are subharmonic at finite B; with zero tail integral at threshold b on the outer circle (from (H8) at |t| = c′: λ log‖U^{±1}‖ ≤ Cη√r, which is O(η/k) in signal units), only the inner term survives: (H12).
4. *Integration.* Adding the two directions, integrating in s and using 2∫₀^∞(x−u)₊du = x₊² gives E[(|X_c| − (1−h)b)₊²] ≤ h² E_in d², hence ‖X_c‖₂ ≤ h(E_in d²)^{1/2} + (1−h)b. In a CAT(0) space d(γ₁(t), γ₂(t))/t is nondecreasing, so ‖X_c‖₂ ≥ h d_tan, and b/h = O(ηS/k) = O(η) because S = O(k). This is (H13).
5. *Convex order.* Increasing convex Φ on [0, ∞) is a nonnegative mixture of (x − s)₊ plus an affine part, so (H12) in both directions gives the remark.

**Checks (`tools/annular_comparison_check.py`, 12 checks, ALL PASS).** An exact Fourier-mode annulus solver with closed forms that stay stable at S = 60.
1. h(c) from the Dirichlet problem equals the formula for S = 5 to 40.
2. The conditional inner exit density is at most 3.75 times uniform at S = 3 (inner circle at e^{−3} next to c = 0.1), at most 2 from S = 4 on, and within 1 percent of uniform from S = 10 on.
3. The submean inequality for logarithmic subharmonic functions on 30 random annuli; control: the superharmonic negative fails it.
4. The segment formula on a mesh of spacing 0.001.
5. The integral identity, and the integrated chain on 200 random law pairs satisfying (H12) on a grid of s.
6. d(γ₁(h), γ₂(h)) ≥ h d_tan for 300 geodesic pairs in H²; control: it fails on the round sphere.
7. b/h ≤ C′η for k = 10 to 1000, S ≤ 3k.
8. The convex-order remark for x³, e^{x/3} and (x − 1)₊².

**Verdict.** No gap. The comparison constant in the Harnack step is uniform once S is large (and bounded for every S ≥ 3 in the test geometry), and (H12)–(H13) follow as written.

## Round 132: arithmetic comparison of normalized log volumes, AC section H9, C, 2026-12-14

**Why this target.** §H9 (AC L15880–16325) is where the two packets are actually compared: distances become volume tests with arithmetic coefficients and real scores (§H9a), and `prop:volume-concentration` (H15) shows each test concentrates around one number E_∞ common to both packets (§H9b), through (H16)–(H19). It is the arithmetic heart of the transport half. Earlier coverage: my round-3 rebuild by hand (HUNT, "AC Prop volume-concentration (H15), rebuilt") and nodes/T3H.md item 14; the same Poisson and soft-sum steps were checked by hand in the ZP and PS windows. No script and no trunk-attack round on AC's own version.

**By hand.**
1. *§H9a.* The midpoint approximation sup_v min(v, ξ − v) = ξ/2 has pointwise error at most the mesh spacing for |ξ| up to twice the mesh radius, and tight quadratic tails make it uniform; spectator distances cancel because the templates are the same at both embeddings; pivot normalization by an inverse minor and by inverse unshifted endpoint matrices preserves log volume and commutes with the common inertia rule.
2. *The maximum E_{h,p}.* The archimedean count of decompositions is Σ exp(−Σ(j_i + m)) = (1 − e^{−1/e})^{−p}, so it costs one unit of slope and a fixed offset per copy. Balanced pivot words number p!/∏α_i!, and (1/p) log of that increases to log q, which returns the subtraction h log d_* at fixed h; with (H16) this gives |E_h| ≤ CR and (H17) λ|j|/p ≤ CR/S (on the negative side λm = O(√r) ≤ CR/S because S = O(k)).
3. *(H18)–(H19).* The Frobenius norm of the p-th power is at most d_*^{p/2} times the operator norm; the bridge gives back (λ/2) log d per copy, leaving (λ/2) log q; finite places use the maximum norm and the bound of §H7.
4. *From one coefficient back to the arc.* Sampling p² points of the Puiseux circle recovers the frequency ej up to aliases ej + ap²; since ej = O(p) and the pole bound is O(p), the negative aliases drop below the pole bound once p² ≫ p, and the positive ones are killed by the geometric decay.
5. *Supremum to mean.* With W = V + λm log|t| subharmonic and L ≥ V on |t| = e^{−S}, the Poisson kernel at radius ratio e^{−1} is at least γ = (e−1)/(e+1), so γ E_θ[L − V] ≤ L − sup_{|t|=e^{−S−1}} V + λm. The +λm is needed: without it a pure pole breaks the inequality.
6. *Masses and the final bound.* Above each complex place of K the biquadratic extension has four places of weight 2/(4d_K), half an embedding, so each sampling set has mass at least δ/2. Discarded places (a′_v ≥ S/2) have weight O(Σ n_v a′_v/S) = o(δ), and the error C(1/(δk) + (1 + h_b + log k + A)/(δS)) is o(1) by (H1) and S = O(k). The b_v offsets vanish as B → ∞ at fixed k, n, so the bound is uniform in n after the B limit, as the proposition requires.

**Checks (`tools/volume_concentration_check.py`, 9 checks, ALL PASS).**
1. The decomposition count for denominators e = 1, 2, 3, 6 (also by brute force at p = 2).
2. Balanced multinomials: the deficit from log 5 is 0.45, 0.089, 0.013, 0.0018 at p = 10, 10², 10³, 10⁴, decreasing.
3. Frobenius against operator norm, with equality for a unitary matrix.
4. The Poisson kernel minimum (e−1)/(e+1) = 0.462117 at radius e^{−1}.
5. The supremum-to-mean step for 200 random Laurent polynomials with poles of order up to 3 (worst ratio 0.85); control: without +λm it fails for a pure pole.
6. The DFT on p² points equals the alias sum, and the alias placement against an O(p) pole bound, p = 4, 6, 9.
7. λm ≤ CR/S for S ≤ 3k, and the final bound tends to 0 under (H1).
8. The place masses for d_K = 4, 8, 12, exactly.

**Verdict.** No gap. Each volume test concentrates at one value common to both packets, with the order of limits (B, then n uniformly, then k) as stated.

## Round 133: the setup of the transport theorem, AC section H1, C, 2026-12-14

**Why this target.** §H1 (AC L13781–14010) fixes the data of `thm:transport`: the spread and its blocks, the arcs and the window k^{7/10} ≤ S ≤ Ck, the level N = 2^{#positions}, tests commuting with inertia, the label action g^{−t} and the transport (gE)(ℓ) = E(g^t ℓ) of readings, the example at a puncture, and (H1). Earlier coverage: rounds 73–74 tested the statement (proves-too-much, integral markings, bounded test lists) and round 128 the puncture radius. This round covers the conventions and the example, which no script had touched, and cross-checks the level size against what §H7 assumes.

**By hand.**
1. *Labels.* (gE)(ℓ) = E(g^t ℓ) is a left action, since (g(hE))(ℓ) = E(h^t g^t ℓ) = ((gh)E)(ℓ). In dual coordinates that absorb the minus sign on imaginary coordinates, labels move by g^{−t} and the pairing is invariant.
2. *The puncture example.* g(y, s, u) = (y, s, u + π(y) + s v_*) commutes with inertia T ⊕ 1 ⊕ 1 because the quotient has trivial inertia, so π(Ty) = π(y). Its transpose inserts the coordinates of ℓ_u through π^t and adds v_*·ℓ_u in the Tate column, as the text says.
3. *Level size.* The kernel of GL_n(Z/2^m) → GL_n(Z/2) has order 2^{n²(m−1)}. With fixed ranks and m = O(r) digit positions this is log₂|G| = O(1 + log k), exactly the input `lem:Hdyadic` needs in §H7.
4. *The window.* S ≥ k^{7/10} puts the evaluation circle deep enough that |u(t)| ≥ |t|/2 for |u_j| ≤ C₀^j, and S ≤ Ck is what §§H8–H9 use for b/h = O(η) and λm ≤ CR/S.

**Checks (`tools/transport_setup_check.py`, 9 checks, ALL PASS).** Arithmetic mod N = 2⁵.
1. The left action on 200 labels; invariance of the pairing in dual coordinates; control: without the inverse transpose the pairing moves.
2. The puncture test commutes with inertia on 200 random inputs; control: if inertia moves the quotient it does not; the transpose formula.
3. The kernel order by brute force for n ≤ 2, m ≤ 3, and the log bound for k up to 10¹².
4. The puncture radius on the k^{7/10} circle for C₀ up to 50.

**Verdict.** No gap. The conventions of §H1 are consistent, the example test is a legitimate test, and the level size matches the dyadic radius loss of §H7. With this round every §H subsection has a dedicated trunk-attack round.

## Round 134: the bridge inequality, AC section A10, C, 2026-12-14

**Why this target.** With every subsection of AC §§B–H covered, the next uncovered stretch is AC §A apart from §A6 (rounds 23, 44) and Thm A.1(4) (round 52): §§A1–A5 and A7–A10 were rebuilt by hand in round 3 but have no trunk-attack round. I start with `prop:Abridge` (AC L1908–2010) because the transport half spends it in §H9 to recover the dimension term (λ/2) log d, with g = √r.

**By hand.**
1. *Midpoint operation.* e_{ab} ↦ Σ_c (−1)^{c(a+b)}/2 e_{abc} has orthogonal columns of norm 2^{−1/2}, so it is 2^{−1/2} times an isometry and its archimedean increase is g log 2 − (λ/2) log 2 by inheritance.
2. *Recovery.* With one shared guess bit t, Σ_c (−1)^{ct}(−1)^{c(a+b)}/2 is 1 if t = a + b and 0 otherwise, and adding t to both bits returns (b, a): the input with positions interchanged, at a cost of at most g log 2 in H.
3. *Places above 2.* (−1)^{c(a+b)} = (−1)^{ca}(−1)^{cb}; the sign matrix [[1, 1], [1, −1]] has Smith form diag(1, 2) over Z₂, so each has value soft_{g/2}(0, −λ log 2) = (g/2) log 2 − (λ/2) log 2 + (g/2) log cosh(λ log 2/g). The scalar 1/2 adds λ log 2, cancelling both linear corrections, so per matched bit the dyadic places lose exactly g log cosh(λ log 2/g) while infinity gains (λ/2) log 2.
4. *Totals.* log₂ d matched pairs per copy give (λ/2) log d − g log₂ d log cosh(λ log 2/g), and log cosh x ≤ x²/2 gives the stated remainder ½ log 2 · λ²(log d)/g; with g = √r and (H14) this is O(√r), as §H9 uses. Each of the two place sets has weight one and loses m, hence 2m. Padding n copies to a power of two adds less than one bit.

**Checks (`tools/bridge_inequality_check.py`, 9 checks, ALL PASS).**
1. The singular values of the midpoint operation are all 2^{−1/2}.
2. Exact recovery and interchange for all four inputs.
3. The factorization and the Smith form of the sign matrix.
4. The soft value formula on a grid of g and λ.
5. The per-bit bookkeeping at infinity and above 2.
6. The remainder bound, tight as λ/g → 0 (ratio 1.00000).
7. The O(√r) loss with g = √r under (H14).
8. Padding adds less than one bit for d up to 100 and n up to 333.
9. Unmatched boundary copies in a box are O(L) out of L² (a bookkeeping check only).

**Verdict.** No gap. The bridge inequality holds as stated, with the remainder bound tight to first order.

## Round 135: continuity, stationarity and plurisubharmonicity, AC section A9, C, 2026-12-14

**Why this target.** §A9 (AC L1840–1907) concludes `thm:Aprices`: the local functionals extend continuously to the completions, the sum bound is made to depend only on the points used, a translation-invariant law is chosen by compactness and averaging, and the disk maximum principle gives plurisubharmonicity, which §§B1, H8 and H9 all use. Earlier coverage: round 3 by hand and round 52 (inheritance with extra legs); no script on this section.

**By hand.**
1. *Continuity.* The ordinary sum bound e^{P(A+B)/w} ≤ e^{P(A)/w} + e^{P(B)/w} applied to T = T′ + (T − T′) both ways gives |e^{P(T)/w} − e^{P(T′)/w}| ≤ e^{P(T−T′)/w}, uniform over admissible functionals.
2. *Local sum bound.* With weights √p_i the bound is soft_{w′}(x_i − s(λ/2) log p_i), and p_i ∝ exp(x_i/(w′ + sλ/2)) turns it exactly into soft_{w′+sλ/2}(x): x_i − (sλ/2) log p_i = (w′/W) x_i + (sλ/2) log Z with W = w′ + sλ/2, so the soft sum is (w′ + sλ/2) log Z. This choice is also the best one.
3. *Maximum principle.* Entries of T(z)^n have degree ≤ dn, so the mean over the (dn+1)-th roots of unity is exactly T(0)^n; dn roots would not do. The soft sum of dn+1 terms and the scalar rule cost O(log(n+1)), which vanishes after dividing by n.
4. *Invariance and harmonic comparison.* Box averages of translates have boundary loss O(1/L); every harmonic polynomial is Re h with h holomorphic, so multiplying by e^{−h} subtracts it from the local functional.

**Checks (`tools/aprices_conclusion_check.py`, 8 checks, ALL PASS).**
1. The weight identity on 300 random cases, and the stated weights minimize the bound over 6000 random probability vectors.
2. The roots-of-unity average for matrix polynomials of degree up to 3 and powers up to 4; control: with dn roots the top degree aliases.
3. The per-copy maximum principle for matrix polynomials, n = 1, 5, 20.
4. The sum bound and the continuity inequality for a norm-type functional.
5. The Følner bound for box averages.
6. Harmonic polynomials as real parts.

**Verdict.** No gap. The conclusion of the product theorem holds as written; the sum bound's parameter w′ + sλ/2 is exactly what the weights give.

## Round 136: shared labels and the parity network, AC section A8, C, 2026-12-14

**Why this target.** §A8 (AC L1655–1839) turns the envelope inequality into the product inequality with the sharp shared-label term: `lem:Alabels` gives (λ/2) log 2 per shared bit through a parity network whose value H is preserved while its archimedean norm halves per interior check, and the simultaneous selection then yields the direct sum rules. Earlier coverage: round 3 rebuilt the counting step by hand ("AC A8 counting step"); rounds 57, 59 and 60 tested the code cut formula in general; round 76 fixed a summary of where λ/2 comes from. No script had built the parity network itself.

**By hand.**
1. *H is preserved.* In the sweep along a generic g each check outputs the port of its highest kind, so incoming external legs determine every bit: the external tensor is a binary linear code with no multiplicities. The base-two log rank of the cut matrix is dim P_high + dim P_low − dim C (Forney–Trott state space), at least the difference of high-side incoming legs in the sweeps for g and −g, which is the number of copies straddling the cut; the reverse inequality holds because only straddling copies have rank 2 across the cut. Integrating with the Gaussian cut formula gives M W(S) log 2.
2. *The norm halves per interior check.* Random signs on internal ports kill cross terms and random flips average the internal bits, so the expected squared Frobenius norm is multiplied by ∏_a 2^{|S_a|−1−b_a}, which is 2^{−1} at each interior check (b_a = |S_a|). With all but o_R(M) checks interior this is 2^{−Mk} for k labels, i.e. (λ/2) log 2 per shared bit at infinity.
3. *Selection and direct sums.* Closed constraints on compact sets of Radon measures, products of test tensors with integer multiplicities, separation of a compact convex set from the negative orthant, and the multinomial type count (polynomially many types) give the soft sum at scale w.

**Checks (`tools/parity_network_check.py`, 5 checks, ALL PASS).** Exact GF(2) linear algebra on parity networks in abstract lattice boxes, for label point sets of sizes 2, 3 and 4 (including a skew triangle and a unit square).
1. The external legs determine all copy bits.
2. The checks are independent: dim C = M + #external − #checks.
3. On 200 random cuts with generic directions, the log rank of the cut matrix, computed as dim P_high + dim P_low − dim C, equals the number of straddling copies exactly (up to 45 straddling copies).
4. The norm multiplier identity, and the boundary checks per copy shrink with the box (1.67, 1.08, 0.80, 0.63 for sides 3, 5, 7, 9).
5. Signs kill cross terms in the squared norm; without them the value differs.

**Verdict.** No gap. The parity network preserves H exactly at every cut, not just on average, and halves the squared norm per interior check, as `lem:Alabels` needs.

## Round 137: the envelope of local functionals, AC section A7, C, 2026-12-14

**Why this target.** §A7 (AC L1503–1654) builds the envelope p_v from c(T) = H(T) + λ log F_v(T) by decompositions and powers, proves short decompositions and inheritance, and shows in `lem:Aenvelope` that p_v is the pointwise maximum of local functionals additive on all products. The maximizing functional comes from gradients of a sublinear function of the exponents, and the ordinary sum bound from an entropy maximization. Earlier coverage: round 3 by hand and round 52 (inheritance with extra legs); no script.

**By hand.**
1. *Parameter w.* Adding M terms of equal value and norm raises H by at most W(S) log M and the norm term by λ log M, and soft_w of M equal values is the value plus w log M, so w = W(S) + λ covers both.
2. *Short decompositions.* Types of a fixed decomposition are polynomially many; within a type of multiplicity M, e^{b/w} ≥ M e^{a/w}, so each type sum costs at most w log M over one word, which is within the soft sum.
3. *Sum inequality by entropy.* Expanding (A + B)^n by types, log multiplicity ≤ n h(k/n), and the deficit is at most log(n + 1), which vanishes after scaling. At a differentiability point, max_t{ta + (1−t)b + w h(t)} = soft_w(a, b), attained at t = e^{a/w}/(e^{a/w} + e^{b/w}), which is the ordinary sum bound for the gradient coordinates.
4. *Values on rays.* Homogeneity gives ∇p(x)·x = p(x) and sublinearity gives coordinates ≤ p_v of each tensor; with bounded gradients, the coordinate for a tensor tends to its value under p_v along differentiability points approaching its ray, even where the ray is a kink.

**Checks (`tools/envelope_check.py`, 5 checks, ALL PASS).**
1. The entropy maximization equals the soft sum, with the stated maximizer (200 cases, grid 5·10⁻⁶).
2. n h(k/n) − log(n+1) ≤ log binom(n, k) ≤ n h(k/n) for n up to 5000.
3. soft_w of M equal values.
4. Euler's identity and the coordinate bound for a homogeneous convex function (a quadratic norm plus a maximum of linear forms).
5. At a kink containing the ray, the ray coordinate of the gradient equals the value on the ray from both sides.

**Verdict.** No gap. The envelope lemma's derivative step gives exactly the ordinary sum bound with parameter w.

## Round 138: chunks, closures and simulation on blocks, AC section A5, C, 2026-12-14

**Why this target.** §A5 (AC L1174–1301) is where the product theorem's amplified square meets the norm side. `lem:Aboundary` chooses C, D, Y, m₀ so that D^J ⪯ R = G_J^{m₀}C^J, H(Y) < H(D), and every product of chunk closures of nonnegative total weight sits strictly below Y^{JL}; `cor:Asim` turns this into exact simulation on bounded blocks with C_ε e^{εL} terms; and R^n splits as 𝓕_v + 𝒞_v with F_v(𝓕_v) ≤ e^{−10J²n}. Round 3 rebuilt it by hand (HUNT line on A5); no trunk-attack round had tested the weight bookkeeping, the Gordan step, the value table or the batching rate.

**By hand.**
1. *Weight is a function of the Z count.* The total weight of a chunk list is Σ(i − αl) over tile factors and chunks, which is (number of Z_v occurrences) − α·n·(number of tile factors). So 𝒞_v does not depend on the chunk partition, as the paper says, and a chunk may have a Z fraction far below α as long as the total does not.
2. *Linearity carries the averages.* Both tile inequalities of §A3 are linear in the Z fraction t, so the average over tiles of per-tile values equals the value at the average fraction. That is what lets the closure bound use H(T) − 100W_* for nonnegative total weight and the norm bound use −100 for negative weight, without any per-tile condition.
3. *Closure margin.* Per tile occurrence the value is at most (H(T) − 100W_* + e_x + W_* log 2)/J, with average e_x ≤ 1. With (1 + o(1))m₀J² tiles, scaffold (2A + 1)Jm₀ and the C factor, a copy of R contributes at most J(p(C) + m₀(N − 98 + o(1))) ≤ J(p(C) + m₀(N − 10)), since W_* ≥ 1 and N = 2A + H(T).
4. *Value table.* One cutoff φ supported in 𝒰 with φ(H|_B) = 1 gives f_D = −1 + φ(N − 1) ∈ [−1, N − 2] and f_Y = M + 1 + φ(N − 6 − M) ∈ [N − 5, M + 1]. Within 1/4 these give all six entries. Then H(Y) < H(D) by a gap of at least 3 − 1/2; closures are below Y^{JL} inside 𝒰 (N − 10 against > N − 10) and outside (M against > M); D^J ⪯ R inside 𝒰 by p(G_J) ≥ (N − 1)J and outside since p(D) < p(C) and p(G_J) ≥ 0.
5. *Gordan and batching.* The chunk list is finite with rational weights, so multiplicity vectors of nonnegative weight are the lattice points of a rational cone, finitely generated. Each generator has positive length and nonnegative weight, so `lem:Aboundary` applies to it. With K copies supplying every power of a generator product (Transfer Prop. 3.1), batches of size b ≥ log K/(εℓ) cost at most εL in log count, and remainders cost a bounded factor. The finite block list needs fixed batches, which is why the paper does not use whole powers.
6. *Small part.* Terms with Z fraction below α have log norm ≤ −100 per tile occurrence by linearity; there are at most 2^{nT} of them, so log F_v(𝓕_v) ≤ nT(log 2 − 100) + o(J²)n + O(J)n ≤ −10J²n.

**Checks (`tools/chunk_simulation_check.py`, 8 checks, ALL PASS).**
1. Total chunk weight equals Z count − α·n·T on 300 random terms and partitions, in exact rationals.
2. Irreducible nonnegative-weight multiplicity vectors for four rational weight lists: the set is finite (3, 4, 7, 9 generators) and unchanged when the search box grows from 7 to 10.
3. The closure value per copy of R stays below J(p(C) + m₀(N − 10)) over 2000 random parameter sets with W_* ≥ 1 (worst slack −87).
4. The one-cutoff construction gives all six table entries, H(Y) < H(D), both closure comparisons and D^J ⪯ R on 3000 samples. Control: with approximation error 3/2 the gap at H|_B can close, so any error below 3/2 would do.
5. Batching keeps the copy count below C_ε e^{εL} for three (K, ℓ, ε).
6. The exact sum over terms of Z fraction below α is ≤ nT(log 2 − 100) for 400 admissible norm pairs (worst slack −5).
7. Tile count / J² → 1; the scaffold has O(J^{3/2}) labels with O(J) touching B.

**Verdict.** No gap. The step that carries the section is linearity in the Z fraction: it makes the split independent of chunks and lets both §A3 inequalities apply on average.

## Round 139: amplification on a square, AC section A4, C, 2026-12-14

**Why this target.** §A4 (AC L919–1173) proves `lem:Asquare`: a lower bound p(G_J) ≥ (N − 1)J at every modular full extension near H|_B, and an ordinary extension with scaffold ≤ (2A + 1)J and tile errors of mean at most one. It rests on three analytic steps (microscopic values of nearly nonexpanding maps, smoothing by barycenters, and the line-excess argument). Round 3 redid the CAT(0) bound and the lower-bound bookkeeping by hand (HUNT lines on A4); no trunk-attack round had tested them.

**By hand.**
1. *Increment averaging.* For a map with Lipschitz constant 1 + o(1), D(x) = J(f(x) − f(x + w/J)) ≤ (1 + o(1))|w|, and its box integral telescopes to the strips, of area O(1/J). So the mean of D tends to the directional derivative of |x − b − δw|, which is close to |w| on small boxes. An upper bound plus the right mean gives convergence in measure.
2. *CAT(0) step.* With G = g(x), P = g(x + w/J) and Q at fraction t = 1/(Jδ) toward y, d(P, Q)² ≤ (1 − t)d(P, G)² + t d(P, y)² − t(1 − t)d(G, y)². Putting d(P, y) = f − D/J and d(G, y) = f and multiplying by J² gives exactly the paper's (1 − t)(1 + o(1))|w|² − 2fD/δ + tD² + f²/δ², with limit |w|² − 2|w|² + |w|² = 0.
3. *Barycenter Lipschitz bound.* For a radial nonincreasing kernel at x and x + h, the residual of the first kernel lies on the side of the bisector nearer x. Reflection sends it onto the residual of the second and moves each point by a nonnegative multiple of h. The centers of mass differ by h and the common part does not move, so the mean displacement is exactly |h|, with residual mass O(|h|).
4. *Line excess.* For z in piece k, d(a, z) + d(z, b) ≤ Σ diam + diam_k, so the triangle excess at z is at most the line excess plus diam_k. Pieces have about √J points, so the point-average of diam_k is O(J^{−1/2}) Σ diam.
5. *Bookkeeping.* If p(G_J) < (N − 1)J and the scaffold is at least (2A − o(1))J, then the mean line excess is at most (H(T) − 1 + o(1))/(2A), which tends to 0 as A → ∞. With |Q| close to one, |Q|H(T) > H(T) − 1 then gives p(G_J) ≥ (N − 1)J, a contradiction. For the upper bound, a homothety ratio r gives limits rH(L) ≤ H(L), and the scaffold is at most 2(J + 1)A(1 + O(1 − r)) ≤ (2A + 1)J once 1 − r is small at fixed A.

**Checks (`tools/square_amplification_check.py`, 7 checks, ALL PASS).**
1. A folded map near the identity with Lipschitz constant 1/(1 − 2ρ): the box mean of D tends to |w| (error 0.001 at J = 10⁵), and the set of bad scaled increments shrinks (0.019, then 0.005).
2. The CAT(0) comparison inequality on 4000 random triples in the hyperbolic plane, with equality in the Euclidean plane.
3. The paper's displacement expression is J² times the comparison bound on 2000 random parameter sets, and its limit is 0.
4. Reflection coupling for a cone kernel and a smooth bump kernel at three shifts: the residual lies on the near side, its mass is O(|h|), and the mean displacement equals |h| to within 2%.
5. Triangle excess at every point of hyperbolic chains with J up to 1600 is below line excess plus piece diameter; the mean piece diameter times √J over the sum stays bounded.
6. The lower-estimate bookkeeping for four values of H(T) and three values of A.
7. The upper-estimate bookkeeping for the homothety ratio.

**Verdict.** No gap. Every quantitative step of the square estimates holds in these models, including in negative curvature, where the CAT(0) inequality is strict.

## Round 140: the height estimate setup, AC section A3, C, 2026-12-14

**Why this target.** §A3 (AC L836–918) states `lem:Aheight`, the contradiction target of the product inequality, and sets up its proof: one common Σ-unit rescales every decomposition, then a rational α and a large m give the two tile inequalities that §§A4–A5 use. Round 3 checked the product-inequality step that calls this lemma (HUNT line on the product inequality), and round 138 used the tile inequalities, but no round had tested the setup itself.

**By hand.**
1. *Hyperplane.* With 2η = −Σ n_v a_v / Σ n_v > 0, the targets −m(a_v + 2η) satisfy Σ n_v(−m(a_v + 2η)) = −m(Σ n_v a_v − Σ n_v a_v) = 0, so they lie on the weighted product-formula hyperplane, where the Σ-unit logs form a full lattice. The common unit then has log sizes within O(1) of the targets, uniformly in m.
2. *Class group.* The Σ-units have rank |Σ| − 1 whatever the class number; finiteness of the class group only makes the lattice of a finite index. In Q(√−5) with Σ = {∞, 𝔭₂}, 𝔭₂ is not principal but 𝔭₂² = (2), and 2^k already covers the hyperplane within (log 2)/2.
3. *After scaling.* log F_v(E_v) ≤ m a_v − m(a_v + 2η) + O(1) ≤ −ηm for large m, and Z_v = T − E_v gives log F_v(Z_v) ≤ Cm by the triangle inequality, with C fixed by T₀, the a_v and η.
4. *α and the tile inequalities.* α = η/(2(η + C)) depends only on η and C, and gives (1 − t)(−ηm) + tCm ≤ −ηm/2 for t ≤ α. W(S) and W_* are fixed by the fixed positions, so H(E_v) ≤ H(T) + W(S) log 2 and H(Z_v) ≤ H(T) − mδ give (1 − t)H(E_v) + tH(Z_v) ≤ H(T) − 100W_* for t ≥ α once m ≥ (W log 2 + 100W_*)/(αδ). The bound is decreasing in t, so t = α is the binding case.
5. *Sharpness.* The hypothesis Σ n_v a_v < 0 must be strict: a basis vector has F_v = 1 at every place, so a_v = 0 and E_v = T₀^m, Z_v = 0 work for every m.

**Checks (`tools/height_estimate_check.py`, 6 checks, ALL PASS).**
1. The targets lie on the hyperplane and η > 0, for 1000 random weight and bound lists.
2. In Q(√2) with both real places and the prime above 2, the logs of 1 + √2 and √2 span the hyperplane, and every target up to m = 10⁷ is within 0.61 of a unit's log vector.
3. In Q(√−5), no element has norm 2 (so 𝔭₂ is not principal), yet powers of 2 cover the hyperplane within (log 2)/2.
4. After scaling, every log F_v(E_v) ≤ −ηm and every log F_v(Z_v) ≤ Cm (1000 cases, three sizes of m).
5. The α bound on [0, α], and both tile inequalities on [0, α] and [α, 1] once m passes the stated threshold (500 cases).
6. Control: the strict inequality cannot be relaxed.

**Verdict.** No gap. The constants are chosen in the right order: η and C, then α, then the fixed widths, then m.

## Round 141: blocked comparison and the minimal plane, AC section A2, C, 2026-12-14

**Why this target.** §A2 (AC L504–835) defines the blocked comparison (`def:Ablocked`) and proves that it is a semiring preorder (`lem:Apreorder`), that it is detected by modular points (`lem:Acomparison`), and that a minimal homogeneous modular plane exists (`lem:Aplane`). Round 29 tested the step from blocked to rational modular comparison, and round 3 followed the rest by hand. The counting in the direct-sum step, the Strassen batching, the Stone–Weierstrass maxima and the numbers in the midpoint insertion had no test.

**By hand.**
1. *Direct sums.* Seeds of size at most b ≤ d are accumulated until a group reaches d, so a group has fewer than d + b ≤ 2d positions, and a final remainder below d joined to its predecessor keeps every group below 3d. Count patterns number at most (3d + 1)^{n/d}, whose rate log(3d + 1)/d tends to 0. Patterns with j ≥ θn use the comparison at length j with seeds of size at most 3d, which the definition allows because it quantifies over every b. Patterns with j < θn cost at most r^j ≤ e^{θn log r}.
2. *Y = 0.* A nonzero algebraic integer that is small at every archimedean place has norm of absolute value below 1, so it is 0. Then x^n ∈ 2^{cn}𝒪_K for every c is impossible for x ≠ 0, so X = 0.
3. *Strassen batching.* Units of j seeds of equal size leave at most Σ_{s ≤ b} s(j − 1) positions, a bounded number, and l_j choices per unit cost log l_j / j < ε/3 per copy.
4. *Stone–Weierstrass.* (1/N) log(a^N + b^N) lies between max(log a, log b) and that plus (log 2)/N, so direct sums of large powers give lattice maxima.
5. *Midpoint insertion.* With (1 + σ)^e > 8s, doubling a test whose evaluation is too large or dropping one that is too small multiplies the ratio by at least (1 + σ)^e. The lower multiplicity bound then gives r_iφ(T_i) > rφ(T). Replacing u + v half wires by ⌈(u + v)/2⌉ wires ab leaves f(T) exact (u + v = 2e) and multiplies each f(T_i) by at most √2 ≤ 2. So the right side is below 2s · 2 · rf(T)/(4s) = rf(T), the contradiction.
6. *Completion and shrinking.* In CAT(0), the midpoint map is 1/2-Lipschitz in each pair of endpoints, so it extends to the completion. Convexity from the coincident configuration (value 0) makes p(tx)/t nondecreasing in t, so the shrink limit exists and is homogeneous.

**Checks (`tools/blocked_comparison_check.py`, 10 checks, ALL PASS).**
1. Group sizes lie in [d, 3d] and pattern counts are at most (3d + 1)^{n/d} on 3000 random seed partitions; log(3d + 1)/d tends to 0.
2. Count patterns partition all 2^n words, with multinomial sizes (brute force).
3. No nonzero integer of Q(√2) is below 0.9 at both real places, and v₂(x^n) < cn once c > v₂(x).
4. Batching leaves a bounded remainder on 500 random seed lists, and a subexponential l_j has some j with log l_j / j < ε/3.
5. Scaled logs of direct sums of large powers approximate the maximum within (log 2)/N.
6. The multiplicity bounds hold and some variant beats T at every point that has one bad test (3000 cases).
7. After the wire replacement f(T) is exact, each f(T_i) grows by at most 2, and the right side drops below rf(T).
8. Midpoints in the hyperbolic plane satisfy d(m₁, m₂) ≤ (d(a₁, a₂) + d(b₁, b₂))/2 (3000 cases).
9. p(tx)/t is monotone for convex p with value 0 at the coincident configuration.

**Verdict.** No gap. With rounds 3, 29 and this one, every part of §A2 has been tested.

## Round 142: normalizations and examples of the comparison theorem, AC section A1, C, 2026-12-14

**Why this target.** §A1 (AC L305–503) fixes the normalizations behind `thm:Aprices`: the weights n_v, the Euclidean and maximum norms, the mean width W(S), and the worked examples (a scalar, a wire, diag(1, p^m)). Rounds 13, 16 and 21 tested the statement of the theorem on matrices, three-point tensors and shared labels. The normalizations themselves and the leg-moving rule for shared labels had no test of their own.

**By hand.**
1. *Weights.* n_v = [K_v : Q_{v₀}]/[K : Q] sums to one over the places above each rational place, and with the absolute value extending the usual one, Σ_v n_v log|c|_v = log|N(c)|/[K : Q] − (the same) = 0. In Q(i) this means n = 1 at the complex place, 1/2 at each of two split places, and 1 at inert places and at 1 + i.
2. *Heights.* A nonzero vector has F_v at least |x_j|_v for any nonzero coordinate (Euclidean norm at infinity, maximum norm at finite places), so Σ n_v log F_v ≥ Σ n_v log|x_j|_v = 0, and scaling by c adds Σ n_v log|c|_v = 0.
3. *Mean width.* With g = ρθ and E ρ = √(π/2), W(S) = (1/2)∫ h_S(θ) dθ, which is half the perimeter of the convex hull by Cauchy's formula, and a segment gets its length.
4. *Leg moving.* Moving one point by δ raises max⟨x, g⟩ by at most max(0, ⟨δ, g⟩), whose mean is |δ|/√(2π). So W(S) moves by at most |δ|, and D_S(q) moves by at most |δ| log q, as the leg-moving rule in (2) requires.
5. *Examples.* A wire at infinity has value (W + λ/2) log q = W log q + λ log √q, so its gap is zero, and at finite places the gap is zero too. diag(1, p^m) at v above p has P_v = log(1 + p^{−mλ}), so the gap log 2 − P_v increases strictly with m. For a scalar the sum in (3) is the product formula.

**Checks (`tools/aprices_setup_check.py`, 5 checks, ALL PASS).**
1. Σ_v n_v log|c|_v = 0 for 1500 Gaussian integers, with split, inert and ramified primes handled by exact division in Z[i].
2. Heights of 400 random vectors over Z[i] are nonnegative (minimum 0) and unchanged under scaling.
3. W(S) from a 20000-direction average equals the half perimeter of the hull on 300 random sets, and a segment gets its length.
4. W(S) is 1-Lipschitz in each point on 500 random moves (maximum ratio 1.000, attained by stretching a segment).
5. The wire has zero gap at every place, the diag(1, p^m) gap increases strictly with m, and a scalar gives sum zero.

**Verdict.** No gap. With this round every subsection of AC §A has a trunk-attack round.

## Round 143: the flat law for shared labels, Nov 24 paper ew.tex, C, 2026-12-14

**Why this target.** With every subsection of the comparison paper covered, I looked for trunk inputs that are cited often but had no attack round of their own. The Nov 24 flat law (ew.tex, `thm:flatlaw`, cited as OGeometry Thm 5.3, with `lem:submod` and `lem:triangle-density`) is the most cited import in the release: ATG and AC cite Thm 5.3 more than ten times, and it is where mean width enters every shared-label value. The node nodes/T0.md checked it by hand in the first pass, and round 21 tested its consequences, but no script had rebuilt the copying construction.

**By hand.**
1. *Coefficient extraction.* With exponents q − 1 − h + (r − 1)v₁ at site 1, q − 1 − v_j at site j and g at z, every exponent is a nonnegative integer and the total is r(q − 1) exactly when g = h + Σ_{j≥2} v_j − (r − 1)v₁. The degree is at most 2r(q − 1), so 2r(q − 1) + 1 evaluations at a common point give the coefficient, which the supplied diagonal provides.
2. *First degeneration.* On that support, (g − h)² = g² + (−h² + 2(r − 1)hv₁) + Σ_j(−2hv_j), a sum of weights local to z, site 1 and the sites j, using the copy of h at each site. The total is nonnegative, so the specialization keeps exactly g = h.
3. *Second degeneration.* On Σ_j v_j = (r − 1)v₁, Σ_j v_j² − (r − 1)v₁² = Σ_j(v_j − v₁)², so all v_j agree, and the survivors are T′ ⊗ Δ_I(q). The overhead log(2r(q^m − 1) + 1)/m tends to log q.
4. *Triangles.* With B free of three-term progressions, the conditions j − i ∈ B, k − j ∈ B, k − i ∈ 2B force equal differences, each surviving triple is fixed by any one of its pairs, and there are at least ⌊n/3⌋|B| of them, so 2δ(abz) ≤ the perimeter. On a flat this is an equality (W is half the perimeter).
5. *Additivity.* Segment additivity, Minkowski additivity of W, and T + (−T) = [0, e₁] + [0, e₂] + [0, e₃] (since Σe_i = 0, Σ⟨e_i, u⟩₊ = ½Σ|⟨e_i, u⟩|) give δ(K + T) = δ(K) + W(T). Submodularity needs the sets to intersect: two far-apart segments break it.
6. *Density.* b(a) = E|G + a| has b″(a) = √(2/π)e^{−a²/2}, and its even derivatives at 0 are nonzero because He_{2k}(0) = (−1)^k(2k − 1)!!, as the proof needs.

**Checks (`tools/nov_flat_law_check.py`, 8 checks, ALL PASS).**
1. Coefficient extraction on all 436 label tuples for five (r, q).
2. Exact Vandermonde solution: 2r(q − 1) + 1 evaluations extract the coefficient.
3. Both degenerations have nonnegative local weights and keep exactly {g = h, all v_j equal}, that is T′ ⊗ Δ_I(q), for four (r, q).
4. The interpolation overhead per copy vanishes.
5. The progression-free restriction for n = 12, 24, 45: equal differences, triples fixed by each pair, and at least ⌊n/3⌋|B| triples.
6. Submodularity of W on 1000 random intersecting pairs, with a disjoint control that breaks it.
7. Segment and Minkowski additivity, the triangle half perimeter, and T + (−T) as a sum of edge segments (300 cases).
8. Least squares by support functions of random triangles approximates a square's support function with error 0.25, 0.09, then 0.004 as triangles are added; b″ matches.

**Verdict.** No gap. The copying construction is exact in every characteristic, as the paper says, because all exponents and weights are integers and nonnegative on the support.

## Round 144: the dyadic order, flattening ranks and even radices, ATG section 5.1, C, 2026-12-14

**Why this target.** ATG §5.1 (L925–1119) defines the dyadic order ⪯_M that the whole flat construction uses, and proves that it is a semiring preorder monotone for flattening ranks (`modular:lem:modorder`), that modular points detect it (`modular:lem:strict`), and that any even radix gives the same order (`modular:lem:radix`). Round 24 tested the Strassen duality step, but the flattening-rank argument and the radix lemma had no attack round, and the flattening-rank argument has a constant, "c > 1 + log r", whose meaning depends on the base of the logarithm.

**By hand.**
1. *Odd determinant.* For M = A^{⊗n} + 2^{cn}N with c > v₂(det A), the entries of (A^{−1})^{⊗n} have 2-adic denominators at most 2^{n v₂(det A)}, so (A^{−1})^{⊗n}M ≡ I mod 2 over Z₍₂₎. Its determinant is a 2-adic unit, so det M is a nonzero integer.
2. *Singular values.* Within entrywise 2^{−cn} of a matrix of rank at most 2^{εn}s^n, Weyl's inequality puts all but that many singular values below r^n 2^{−cn}, and the rest are at most 2^{Bn}. Then log₂|det M| ≤ n r^n[ρ_n B + (1 − ρ_n)(log₂ r − c)] with ρ_n = (2^ε s/r)^n → 0, which is negative for large n when c > log₂ r.
3. *The base of the logarithm.* ATG says that logarithms in Parts I–III are to base two (L616), so "c > 1 + log r" means c > 1 + log₂ r, which is enough. Read with natural logarithms it would not be: for r = 100, c just above 1 + ln r ≈ 5.6 is below log₂ r ≈ 6.6, and the bound on the small singular values grows. So the convention matters here, and the paper states it.
4. *Addition and batching.* A primitive integral Y supplies the unit through a Bézout combination of entries selected by covectors, so a fixed multiple RY supplies any integral X. Words with j < θn factors Y cost R^{θn}, within the copy bound for θ ≤ ε/(2 log₂ R). In `lem:strict`, n = jt + r with log₂ K_j < εj/3 keeps the copies within 2^{2εjt/3}, and the leftover is a bounded exact restriction.
5. *Even radices.* For even D, D^{(c+1)n}Z ⊆ 2^{(c+1)n}Z, so the high error stays dyadic; for odd D it would not. Rounding map entries of size D^{O(n)} to O(n) binary places changes each of 2^{O(n)} products by at most k(D^{an} + 1)^{k−1}2^{−b}, which is below 2^{−(c+1)n} for b linear in n, and the change joins the low error.

**Checks (`tools/atg_modorder_check.py`, 7 checks, ALL PASS).**
1. Exact rational arithmetic on 40 random integer matrices A (sizes up to 9 after tensor powers): (A^{−1})^{⊗n}M ≡ I mod 2 over Z₍₂₎ and det M is a nonzero integer.
2. Weyl's bound on 300 random low-rank-plus-noise matrices.
3. The determinant bound becomes negative for large n with base-two logarithms, for r = 2, 5, 100, 1000.
4. Control: with natural logarithms the stated constant would fail for r = 100 and 1000.
5. Bézout units from 300 random primitive integer vectors.
6. The batching and θ copy budgets.
7. Even radices keep the high error dyadic (odd radices fail), and O(n) binary places absorb rounding, with exact fractions.

**Verdict.** No gap. The constant c > 1 + log r is right because ATG works with base-two logarithms in this part, as it says at L616.

## Round 145: copying a readable label, the entropy lower bound and dilation on a flat, ATG section 4, C, 2026-12-14

**Why this target.** A grep of every `spatial:` label in ATG Parts I and II showed that §5 is covered (insertion on a segment in round 24, cube exclusion in round 45, the dyadic order in round 144), the flat law in rounds 61 and 143, and the triangle bound in round 143. Round 60 tested the statement of `spatial:cor:partial-label-entropy` against the Gaussian cut formula, but no round had taken apart its proof, the direct-sum bound `eq:modsum`, or the paragraph on translations and dilations (ATG L680–818) that turns a flat into a homogeneous system. These are short steps, but the downstream flat and region arguments use all three.

**By hand.**
1. *`eq:modsum`.* On S with δ(S) > 0, 2^{H/δ(S)} is additive on direct sums over S, so the direct sum of l tensors has H at most max_j H(T_j) + δ(S) log l. Mapping the blocks into the common output space at each point is a restriction onto the sum. Deleting trivial factors at auxiliary points first is allowed because values do not change under insertion of trivial factors.
2. *Proof of `eq:read-entropy`.* Take n clearing the denominators of p. Projecting T^n at one reader onto words of type (np_j) is a local restriction, and there are L = n!/∏(np_j)! such words. Readability forces the same word at every reader, so the projected tensor has a readable label with L values on A. `eq:read-copy` copies it to S at cost (δ(S) − δ(A)) log L. At readers the block coordinates already determine the word, and elsewhere the copied register does. So each point can sort its factors by a local permutation controlled by the word, giving D_S(L) ⊗ ∏ T_j^{np_j}. Its value is δ(S) log L + Σ np_j H(T_j), by multiplicativity of the one spectral point on S. Then n H(T) ≥ δ(A) log L + Σ np_j H(T_j), (1/n) log L → h(p), and both sides are continuous in p on the simplex of nonzero blocks.
3. *Translations.* Moving every index of T along parallel lines by the same vector s·u is a common-fraction motion, so joint convexity makes s ↦ H(T; x + su) convex. Transport to the single point x_1 + su, where a nonzero tensor has value 0, bounds it by Σ_i d(x_i, x_1) log q_i, which does not depend on s. A convex function bounded above on the whole line is constant.
4. *Dilations.* With all indices collapsed at the origin the value is 0, so convexity along the rays from the origin gives H(T; sx) ≤ (s/t) H(T; tx) for 0 < s < t. Hence H(T; tx)/t is nondecreasing and bounded by Σ |x_i| log q_i. The limit is positively homogeneous of degree one, dominates the original system at t = 1, and keeps the Euclidean distances, since the wire values are d(tx, ty)/t = |x − y|.

**Checks (`tools/read_entropy_proof_check.py`, 6 checks, ALL PASS).** Flattening ranks across the three cuts of a three-point space are spectral points of scale one, with δ(S) = 1 when S meets both sides and 0 otherwise.
1. The word-sorting identity holds exactly. For n = 4 and type (2, 2), with two readers and a free point, T^n projected at one reader has words that agree at both readers (no mismatched nonzero entry), and each of the L = 6 word pieces sorts entry by entry to T_1^{⊗2} ⊗ T_2^{⊗2}.
2. `eq:read-copy` holds for cut ranks in 2118 cases, over every reader set A and copy set B, with zero excess. A constructed control where the label is not readable breaks it.
3. `eq:read-entropy` holds for cut ranks in 6000 cases with random blocks and weights.
4. The two-reader form, log Σ r_j ≥ h(p) + Σ p_j log r_j, holds, with equality at p ∝ r. So the bound is sharp.
5. `eq:modsum` holds for cut ranks, with zero excess.
6. The multinomial rate satisfies h(p) − k log(n+1)/n ≤ (1/n) log L ≤ h(p), with gaps of 0.002 to 0.003 at n in the thousands.

**Verdict.** No gap. The entropy bound is sharp in its two-reader form, and the copying step needs readability, as the control shows.

## Round 146: moving one index and joint convexity, the source of the trunk's geodesic convexity, Nov 24 paper section 3, C, 2026-12-14

**Why this target.** ATG's joint convexity (`spatial:lem:convexity`, L699) is cited from the November paper and drives every geodesic argument in the trunk: translation invariance, homogenization, the flat law, Busemann convexity and CAT(0). Its source is the November paper's Lemma 3.2 (`lem:wire-one-index`) and Proposition 3.3 (`prop:joint-convexity`), prices.tex L407–583. Node T0 read both, and round 56 tested the curvature and cube filling built on them. No round had rebuilt the one-index lemma's exterior-algebra mechanism or the splitting argument that upgrades independent endpoint choices to any coupling.

**By hand.**
1. *One index.* On ⋀k^Q, D_jL_i + L_iD_j = δ_ij I over Z in the ordered subset basis, so in every characteristic. Summing the marked index j of T^n against this identity, with a fresh index i at C, splits T_C^n ⊗ (R-wire AB) into two arrays. The first is implemented as α (A) →R→ L_i (C) →R₊→ D_j (B), using T_B^n. The second is D_j (A) →R₋→ L_i (C) →R→ β (B), using T_A^n. Comparing values and dividing by R^t gives F(T_C)^n ≤ F_B^n(R₊/R)^{(1−u)t} + F_A^n(R₋/R)^{ut}.
2. *Choice of level.* The index-moving estimate puts s = t^{−1}log_q(F_A/F_B) in [−1, 1]. The ratios are R₊/R = (Q−b)/(b+1) and R₋/R = b/(Q−b+1), and b = ⌊Q^{1−s}⌋ gives Q^{±s+o(1)}. Then both terms have n-th root F_A^{1−u}F_B^u exactly, since q^{ts} = F_A/F_B.
3. *Any coupling.* Independent endpoint choices give the product-law mean. For a coupling μ, the proof repeatedly splits T^{⊗n} with the same identity, choosing for each child a cheaper implementation where it helps. That turns the table (N_0, N_1) into (min{N_0, N_1 + c}, N_1) and (N_0, min{N_1, N_0 − c}), whose differences are min(D, c) and max(D, c). With c midway, each split halves the range of D = N_0 − N_1. Entrywise minimum is monotone and commutes with constants, so interval bounds on the other coordinate differences survive. When every coordinate difference varies by at most ε, the table is within rε of an additive function, whose product and μ means agree. Each leaf costs the μ-mean of the original plus 2rε, since child tables only decrease. The depth is fixed for fixed ε, so the subadditivity loss is O(depth/n).

**Checks (`tools/one_index_convexity_check.py`, 6 checks, ALL PASS).**
1. The exterior identity holds exactly over Z (so also mod 2) for Q = 2 to 6 at every degree, using explicit sign conventions.
2. The level ratios match the binomials exactly for Q < 60. With b = ⌊Q^{1−s}⌋ the Q-logs reach ±s within 0.002 at Q = 2^640, also at s = 1.
3. With actual level ratios at Q = q^n, the two-term bound's n-th root is within 0.0024 (log) of F_A^{1−u}F_B^u at n = 320, in 60 random cases. Control: a middle level stays above the geometric mean in 42 cases with |s| > 0.3, so the level choice is what makes the lemma work.
4. In the splitting game the child range of N_0 − N_1 is at most half the parent's, the children lie entrywise below the parent, and the other coordinates' difference intervals are kept, in 300 random tables.
5. The telescoping fit is within r times the largest variation of a table, in 500 tables.
6. End to end, over 200 random tables, couplings and 7498 leaves, every leaf's product-law mean is at most the coupled mean of the original table plus 2rε. Control: for a synchronized wire with no splitting, the product mean is 2t(1−t) > 0, against coupled mean 0. That gap is why the splitting is needed.

**Verdict.** No gap. Joint convexity for every coupling, which ATG uses with the common-fraction coupling, follows as the November paper proves it.

## Round 147: strict spectral comparison and change of field, Nov 24 paper section 2, C, 2026-12-14

**Why this target.** ATG `spatial:prop:spectral` (L620) cites the November paper's Lemmas 2.2 and 2.3 (prices.tex L166–270) for two facts. First, a strict inequality at every spectral point gives X^n ≤ CY^n. Second, changing the field leaves the joint values unchanged. The ERH paper uses the first directly (L8126). Node T0 read both proofs. This round takes apart each step: the separation, the extreme state, the trading that removes the common summand, and the passage from a finite extension back to the ground field.

**By hand.**
1. *Separation.* In the localized group completion A, P is the cone of sums of (a − b)/s with a ≥ b. Flattening rank keeps −1 out of P. If z ∉ P then P − Q≥0·z also excludes −1, and a Hahn–Banach-type extension, done one direction at a time using integer bounds, gives a functional positive on P with ℓ(z) ≤ 0.
2. *Extreme state.* Successive minimization over nested compact faces gives a unique, hence extreme, state with ℓ(z) ≤ 0. For a tensor 1 ≤ s ≤ r, u = s/(1 + s) and v = 1/(1 + s) are both at least 1/(r + 1) in the cone order. u − 1/(r+1) has numerator sr − 1 ≥ 0, and v − 1/(r+1) has numerator r − s ≥ 0. So ℓ splits into ℓ(u)·ℓ(u·)/ℓ(u) + ℓ(v)·ℓ(v·)/ℓ(v), and extremality gives ℓ(uh) = ℓ(u)ℓ(h). With vs = u this yields ℓ(sh) = ℓ(s)ℓ(h).
3. *From the cone to a restriction.* Compactness gives b with bF(Y) > (b + 1)F(X) everywhere, so bY − (b + 1)X ∈ P. Clearing denominators gives cbY + w ≥ c(b + 1)X + w. Since cY ≥ 1, choose q with qcY ≥ w. Then q(b+1)cY ≥ qbcY + w ≥ q(b+1)cX + w ≥ q(b+1)cX, where the middle step trades one cbY at a time while keeping w. Iterating c'Y ≥ c'X gives c'Y^m ≥ c'X^m, and X^m ≤ c'X^m ≤ c'Y^m ≤ KY^m.
4. *Field change.* If F over k is missed by the restricted K-spectrum, a basic neighbourhood misses it. A rational polynomial negative at F and positive on the image becomes F(Y) − F(X) for tensors X, Y over k. Strict comparison over K gives X^m ≤ CY^m. Zariski's lemma specializes the finitely many map coefficients into a finite extension L/k. A k-linear λ: L → k with λ(1) = 1 writes X^{mn} as at most [L:k]^{|J|} scaled restrictions of (CY^m)^n, because X is over k, so λ fixes it. The factor [L:k]^{|J|} depends on m but not n, so n-th roots give F(X)^m ≤ CF(Y)^m for every m, which is impossible when F(X) > F(Y).

**Checks (`tools/strict_comparison_field_check.py`, 5 checks, ALL PASS).** These are models of the algebraic steps; the proof itself is checked by hand above.
1. In the algebra of functions on a finite set with the nonnegative cone, the u, v decomposition of a state is exact, u, v ≥ 1/(r + 1), and point evaluations (the extreme states) are multiplicative. Control: mixed states fail multiplicativity in 297 of 300 cases.
2. The trading chain gives q(b+1)cY ≥ q(b+1)cX whenever both hypotheses hold. With an absorbing summand w and no bound qcY ≥ w, the conclusion fails, which is why the proof needs that bound.
3. Six trilinear restrictions over Q(∛2), with irrational maps and a rational result, are rebuilt exactly as 27 = 3^3 scaled rational restrictions using λ = coefficient of 1. Control: λ with λ(1) = 2 fails in all 6 cases.
4. A restriction over Q(t) with a result free of t specializes correctly at 600 rational values.
5. The closing limit and the choice of b behave as stated.

**Verdict.** No gap. The trading step and the normalization λ(1) = 1 are the two places where a careless version would fail, and the proof has both.

## Round 148: converting a metric inequality into wire identities, the selector check, Nov 24 paper Theorem 12.1 and ATG section 10.2, C, 2026-12-14

**Why this target.** Node T0 records that every November import has a C read, and all but Lemma 13.3 and Theorem 12.1 also have an A read. Astra has since read Lemma 13.3. That leaves Theorem 12.1 (`thm:conversion`, Nov compressor.tex L37–150) with one reader. ATG uses its blocking (L1367, `modular:lem:templates`), its discretization (L3033–3060, the width vectors for a wire substitution) and its selector check (L3093). These turn the squared-distance inequality behind the 31/32 energy factor into exact sum identities, so a lost constant here would reach the compression step.

**By hand.**
1. *Discretization.* Rounding b/‖b‖_p upwards on a fixed grid gives finitely many z with z ≥ b/‖b‖_p and ‖z‖_p ≤ 1 + ε. Weighted Cauchy–Schwarz and the Rayleigh inequality give Σ z_e d_e ≤ (1+ε)√H·t, with t² = Σ q_e d_e². That is strictly below Rt, which is the maximum of Σ w_e d_e over the nonnegative q-ball of radius R. t > 0 because a spanning tree of binary wires restricts to the two-copy diagonal, so Σ_tree d_e ≥ 1. ATG's version uses an ε-net in that ball. Its supply value is at least (λ − ε)t because the dual norm of d is t, and its demand value is at most (λ − 2ε)t. ATG states that the supply multigraph is connected and spanning (L3018), so the same tree argument gives t > 0 at modular points.
2. *Blocking.* Strict spectral comparison (round 147) gives K_z copies of Y^{⊗h} restricting to W_D(hBz). Each base term has supply norm at most hBR by the triangle inequality, and its index fits in s = ⌈log K + h log|𝒲|⌉ bits. Taking B large first and then h makes s/(hB) as small as needed.
3. *Widths.* u = ⌈‖b‖_p/(hB)⌉ copies give demand uhBz ≥ b. The supply widths are c = v + us with ‖v‖_q ≤ uhBR, so ‖c‖_q ≤ uhB·ρ with ρ = R + (s/(hB))‖1‖_q < √H'. Since uhB ≤ ‖b‖_p + hB, ‖c‖² ≤ H'‖b‖² + C₀ with C₀ = ρ²(hB)² + ρ⁴(hB)²/(H' − ρ²). This needs the strict gap ρ² < H', which the choice R < √H' and a small selector fraction provide.
4. *Selector check.* Every supply edge carries the whole selector list. A party accepts only if the lists on its incident edges agree, every selector is valid and the payload histogram is the stated one. On a connected supply graph, the accepted assignments are exactly the global sequences, each counted once, so summing the payload bits reproduces the product identity.

**Checks (`tools/conversion_selector_check.py`, 6 checks, ALL PASS).**
1. Upward rounding gives z ≥ b/‖b‖_p and ‖z‖_p ≤ 1 + g‖1‖_p, in 2000 cases.
2. The dual optimum Rt is attained at w = Rqd/t and never exceeded.
3. ATG's net: an explicit grid with q-mesh ε gives supply value at least (λ − ε)t in 4000 cases. Under the Rayleigh inequality, the demand value is at most (λ − 2ε)t in 2000 cases.
4. Every nontrivial cut crosses every spanning tree, in 300 random trees, which gives t > 0 at flattening-rank points.
5. The widths dominate b, and ‖c‖_q² − H'‖b‖_p² − C₀ ≤ 0 throughout, with worst value −148. Control: with no gap (ρ² = H'), the excess grows linearly with ‖b‖ (1116, 7596, 72396, 720396), so the strict gap is what makes the constant independent of b.
6. On connected supply graphs, the assignments that pass the selector check are exactly the sequences. Control: on a disconnected graph they number the square, so connectivity is needed, and ATG assumes it.

**Verdict.** No gap. The two places a careless version would fail are a missing strict gap in the energy coefficient and a disconnected supply graph, and both the November paper and ATG exclude them.

## Round 149: coefficients from torus values, Puiseux sheets and the archimedean mean, p-adic Schanuel section 8.3, C, 2026-12-14

**Why this target.** The trunk and its November imports now all have dedicated rounds, so the attack moves to p-adic Schanuel, the flagship with the fewest readers. Its contradiction runs through §8, and among §8's subsections the coefficient estimates from torus evaluations (`sec:recovery`, PS L6638–7008) had only line-by-line reads (rounds 6 and 9, and Astra's partial check of §8) and no script. The section turns a deficit in log volumes into a pointwise bound: an interpolation lemma over both kinds of place, a generic phase over p, a descent through the Puiseux sheets, and a Poisson comparison between two tori at infinity. The failure types tried: a limit order, a constant that secretly depends on the number of sheets D, and a sup replaced by a mean without a valid kernel bound.

**By hand.**
1. *Interpolation (`lem:recovery-max`).* With 1 < r < R the weighted coefficient sum S = Σ‖F_J‖r^{|J|} is finite, and S^l bounds the weighted sum for F^{⊗l}, so the part beyond degree l² is at most S^l r^{−l²}, which is −cl² + O(l) in log. The grid has (l² + 1)^b points, so the sum inequality of AC §A9 costs O(b log l). At infinity the Fourier multipliers have modulus 1/(l² + 1); over p the node differences are units, so the Lagrange basis is integral and evaluates to integral values at every unit tuple. The constant does not depend on l, J or Q_l.
2. *Generic phase.* Given u above the iterated ultralimit, the set of index tuples with value below u lies in the iterated ultrafilter, so it contains a product grid of size l² + 1 per variable: pick outer indices from a large set, intersect the finitely many inner large sets, and repeat. Interpolation from that grid bounds every unit tuple by lu + O(log l), so M(F) ≤ u. Rotations by fixed units, including p-power roots of unity whose residue is 1, keep residues distinct, so they keep the value. Raising to an m-th power is at most m-to-one on residues, which gives a residue-distinct class of size at least N/m.
3. *Sheets.* The product T^{(D)}(z) = ⊗_{ζ∈Γ} T(ζz) is permuted by every rotation in Γ, so it is a function of Z_j = z_j^{e_j}, and its value per factor is the average of the D rotated values. Over p every rotation of the generic phase gives the same value by the lemma's last assertion, so V_h(U) = V_h^{(D)}(U)/D at the auxiliary places. Combined with the per-factor upper bound, whose constant does not depend on D, and with eq:recovery-finite at A = 1, this gives eq:recovery-sheets with no loss in D. All limits in l and h are taken at fixed D, which is what the paper says.
4. *Archimedean mean.* Write W̃ = W + λΣ m_j log|Z_j|, which is separately subharmonic and extends across the axes because it is locally bounded above. For z on T₁, iterating the Poisson formula variable by variable gives W̃(z) ≤ ∫P·W̃, so W(z) ≤ ∫P·W + λΣm_j because log|Z_j| drops by exactly 1 from T₀ to T₁. Since L − W ≥ 0 on T₀ and the product kernel is at least γ^b with γ = (e − 1)/(e + 1), this gives γ^b E_{T₀}(L − W) ≤ L − W(z) + λΣm_j, which is the paper's display. The correction has either sign and its size is O(R_*ΣS_j^{−1}) by the pole bound. The last step uses |x| = (−x) + 2x₊.

**Checks (`tools/ps_torus_recovery_check.py`, 13 checks, ALL PASS).**
1. The tail of F^l beyond degree l² is at most S^l r^{−l²}, exactly for 1/(1 − z/R) (worst margin −0.98 in log) and numerically for 20 random series.
2. Fourier inversion on l² + 1 roots of unity recovers all coefficients. Control: l² roots alias in 6 of 6 cases.
3. Over Z_101, on deg + 1 nodes with distinct residues, the least valuation at the nodes equals the Gauss valuation in 300 cases, and the Lagrange denominators are units. Rotating the nodes by fixed units, including one congruent to 1, keeps the value. Control: when two nodes share a residue the equality fails in 293 cases.
4. Along a residue-distinct sequence in two variables, at most deg_x outer indices and then at most deg_y inner ones miss the Gauss norm, and none exceeds it. Control: a residue on the zero set of the reduction gives a strictly smaller norm in 60 of 60 cases. Power maps have fibres of size gcd(m, p − 1) ≤ m.
5. The sheet product over μ_{e₁} × μ_{e₂} is a polynomial in z₁^{e₁} and z₂^{e₂}. The Poisson lower bound for radius ratio e is (e − 1)/(e + 1), and for ratio exp(1/e_j) it is about 1/(2e_j), which is 5·10⁻⁴ at e_j = 1000. This is why the paper descends to the base circles before comparing.
6. The two-torus comparison holds at every point of T₁ for b = 1 and 2 (300 and 60 random cases, least slack 0.035). Control: without the pole correction it fails in 234 of 300 and 54 of 60 cases.
7. For balanced counts, log((l!/∏n_i!)^D)/(Dl) tends to log q with gap O(log l/l), for every D.

**Verdict.** No gap. Every constant is independent of the number of sheets, the generic phase realizes the supremum for all rotations at once, and the pole correction in the Poisson step is exactly what the shift between the two tori costs.

## Round 150: from log volumes to increments, common wires, clipping and pivots, p-adic Schanuel section 8.4, C, 2026-12-14

**Why this target.** This is the step that turns the log-volume comparison of §8.3 (round 149) into the increment comparison that `thm:comparison` states (PS L7008–7292). Round 9 item 9 checked its mesh, clipping and pivot claims by hand; this round attacks it with a script. The failure types tried: a construction that changes the active factor, an approximation whose error does not shrink, a pivot that could vanish at the other place, and a limit that loses the convex order.

**By hand.**
1. *Common wires.* The midpoint row of the template table is the average of its endpoint rows, so the midpoint is identified in the apartment of the fixed bases, and the two endpoints use only ordinary wires and permutations. Translating the first factor by b gives R(b, t) when b < t, and translating the second by b − 3u gives it when b > t.
2. *Slots.* Moving fraction 1/j toward the j-th placement multiplies the slots already used by (j − 1)/j and puts 1/j into slot j. By induction every slot ends at 1/m, so the squared distance to the all-origin point is d(O, F)²/m while the active factor never moves.
3. *Finite expressions.* After clipping both endpoints to [−MR_*, MR_*] around G_b, the relative coordinate lies in [−2MR_*, 2MR_*], and max_x min{ux, ξ − (1 − u)x} = uξ at x = ξ, so a mesh of that range gives the geodesic within its spacing. Clipping is nonexpansive and fixes exactly its interval; a nonexpansive map fixing both ends of a segment fixes every point because d(a, f(z)) + d(f(z), b) ≤ d(a, b) forces equality, which needs unique geodesics, as the paper says.
4. *Pivots.* After the column factors V_b are pulled out on the right, the matrix is a rational scalar matrix tensored with identity blocks. The pivot minor is chosen on that scalar matrix in a fixed order, before any evaluation, so its block minor is det(S_min)^d ∏det V_{b_i}, which is nonzero at every place. Reducing the scalar minor to the identity and multiplying each pivot row block by V_{b_i}^{−1} leaves s′·V_{b_i}^{−1}V_b in the other columns.
5. *Limits and convex order.* The chain bound F(s) ≤ Σ F_i(s/j) and the inequality ‖(|ξ_AE| − u)₊‖₂ ≤ ‖(|ξ_AC| − u)₊‖₂ + d_raw(C, E) give uniform quadratic tails. Increments are 1-Lipschitz in the threshold, so a countable dense set suffices. The negative right derivative of E(ξ − s)₊ is P(ξ > s), E(ξ − s)₊ + s tends to Eξ, and a convex piecewise linear function is affine plus a nonnegative combination of (x − t)₊. So the two one-sided comparisons give equal means on arcs and the convex order in general.

**Checks (`tools/ps_increments_pivot_check.py`, 10 checks, ALL PASS).**
1. The template table and both translations give R(b, t) in 500 exact cases. Control: the other factor gives the wrong template every time.
2. Slot moving leaves every slot at exactly 1/m, with squared error 1/m, for m = 2 to 50. Control: steps of 1/m each time do worse for every m ≥ 3.
3. The mesh formula is within the spacing of the geodesic for scalars and componentwise in one apartment, in 3000 cases. Control: a mesh of only [−M, M] misses in 2839 of 3000 cases with |ξ| > M.
4. The clamp is nonexpansive in ℓ2 and fixes its interval and every segment in it. Control: in ℓ∞ the map (x, y) ↦ (x, max(0, 1 − |x|)) is nonexpansive, fixes both ends of a segment and moves its midpoint, so unique geodesics are needed.
5. The scalar pivot minor stays nonsingular for every choice of invertible column factors, with the exact determinant formula, and the reduced rows are exact. Control: a singular scalar minor is singular for every evaluation.
6. The chain bounds hold pointwise and in L2 in 2000 random cases.
7. The increment calculus and the piecewise linear decomposition hold numerically and exactly.

**Verdict.** No gap. The active factor is never moved, the pivot never depends on an evaluation, and every approximation error is bounded uniformly before the limit is taken.

## Round 151: simultaneous choice of replica levels and realization at the receivers, p-adic Schanuel section 8.5, C, 2026-12-14

**Why this target.** Section 8.5 (`sec:limits`, PS L7294–7885) is where the order of choices is fixed: transport angles before cloud indices, finite lists that grow with k, replica levels chosen after the B limit, and a private angle chosen last. A swapped limit or a quantifier that is silently strengthened would most likely sit here. It had line-by-line reads in rounds 6 and 9 and no script.

**By hand.**
1. *`lem:limits-phase`.* L¹(μ) is separable, so one subsequence makes all the countably many cylinder functions f_{B,D} converge weak-* in L^∞. Positivity, normalization and the partition identities hold off a null set, so the limits are laws ν_ϑ on Cantor space. If f_{B,D} = 0 for every B ≥ N on a set E, testing against 1_E gives ∫_E f_D = 0, so f_D = 0 a.e. on E; hence ν_ϑ(D) > 0 forces f_{B,D}(ϑ) > 0 for arbitrarily large B. Testing against 1 gives mass at least c to a one in each position, so the decreasing unions, and their intersection, the event of infinitely many ones, keep mass at least c in the mixture. Pick ϑ with positive ν_ϑ-mass on that event and a string in it all of whose prefixes have positive mass (ν_ϑ-almost every string qualifies), then pick B_l increasing. Correct. The lemma asks only for infinitely many successful levels, which is all the later argument uses.
2. *Failure probabilities.* For one row, Markov gives failure probability at most b/τ; summing over tests bounds the expected exceptional fraction of private angles, and Markov again divides by τ. For type 2 the conditional failure probability is the same [0, 1]-valued function of the embedding for all candidates and requests, which is what eq:kummer-average needs; averaging over candidates first means the list size adds no factor.
3. *Lists and order.* With τ = 1/m and thresholds K_m increasing, τ_k = 1/max{m : K_m ≤ k} tends to 0, and every fixed entry is eventually in the list. The B limit is taken at fixed j, and the bound is uniform in j after it, which is what the lemma needs. The template conditions are folded into the bits before conditioning on ϑ, so any free ultrafilter on the selected indices serves the templates and all successful levels at once. The seed mode count satisfies λD_* < 2θ√r_* ≤ 2√r_* for every retained amplitude.
4. *Quotient readings.* With least nonnegative lifts, x − y and the product-law difference differ only by borrows −Σε_i d_i x_i with ε ∈ {0, 1}^m, so each statistic determines the other up to 2^m values and the conditional entropies are at most m log 2. Subgroups and quotients of a finite abelian L-group need no more generators than the group, so m is bounded at fixed test.
5. *Realization.* Making Σ RMS²/ζ² < 1/4 leaves a set of private phases of measure more than 3/4 with every geometric error at most ζ, which meets the row-success set (measure at least 1 − τ_k) in positive measure, so a phase can be chosen at each successful B and the closed error bounds pass to the ultralimit phase. Placements in two slots are within twice the approximation error, so the limit point is fixed by all finite permutations and is supported on the named wires.

**Checks (`tools/ps_selection_borrow_check.py`, 7 checks, ALL PASS).**
1. Exhaustively over 46 pairs of a small abelian L-group and a subgroup, the two subtraction laws differ only by the 2^m borrow corrections, and each statistic determines the other up to 2^m values. Control: lifts outside [0, d) need corrections outside that set in 4 of the 12 non-split cases.
2. In 240 subgroups of six small L-groups, neither the subgroup nor the quotient needs more generators than the group.
3. In a finite model of the lemma with deterministic success sets of measure 0.3 at twelve levels, at each of 20 fixed angles a string with at least 9 ones has every prefix realized at late indices. Control: when each level succeeds with probability 11/12 but no index succeeds at all levels, asking for every level at once fails, which is why the lemma asks only for infinitely many.
4. Where the kernels vanish from some index on, the limit vanishes.
5. The double Markov bound holds in simulation (largest excess of frequency over the bound 0.000), and the realization budget leaves good phases of measure above 3/4 that meet the row successes.

**Verdict.** No gap. The angles ϑ are fixed before the cloud indices, levels are chosen after the B limit and need only be infinitely many, the private angle is chosen last on a set of positive measure, and the quotient readings cost at most m log 2 with m bounded.

## Round 152: matched radii, series bounds and the upper bound, p-adic Schanuel sections 8.1 and 8.2, C, 2026-12-14

**Why this target.** With rounds 149 to 151, sections 8.3 to 8.5 have scripted attack rounds. This round covers the first two subsections (PS L6026–6637): the matched radii, the coefficient bounds (comparison-coeff), the weighted sum δ, the convolution rule, and the upper bound (comparison-upper) including the specialized arc. Round 9 item 3 checked the excess and the arc inequality by hand, and `tools/ps_exponents.py` checks the exponent ranges; this round tests the remaining arithmetic with controls.

**By hand.**
1. *Matched radii.* With β = Aλ and radii exp(−S_j/A), the radial term of Z^I is −λS·I for every parameter, so all places share one target E_∞. The arc parameter at A = k^a has matched radius exp(−c_*), and t_* with T_* > c_* lies strictly inside.
2. *Convolution.* Writing each count of terms as a geometric sum, |(AB)_K| ≤ exp(b₁ + b₂ + (h + 1)(K + m₁ + m₂)) · (1 − e^{−1/e})^{−1} per variable, so a product raises the slope by one and the offset by log(1 − e^{−1/e})^{−1}. The offset enters only as λb/R_* and vanishes as B → ∞; the slope increase is the ι_v term in δ.
3. *Target and cutoff.* Moving the cloud legs to (R_*, 0) costs (R_* + O((λk)²/R_*))(log d + O(1)) per copy, and rank at most d_*^l leaves −R_* log q + O(R_*) after the hub subtraction. The pivot sector at I = 0 with balanced counts recovers h log d_* per copy because its log word count is l log q − o(l) and the width is at least h. Moving the hub right by u adds at most u log d_*, so E_h is nonincreasing. Together these give the cutoff (λ/l)ΣS_j|I_j| = O(R_*).
4. *Upper bound.* Inside the cutoff the excess is at most C₀R_*η_v plus R_*η_v from the poles, at τ = 0 and on the smaller archimedean torus (τ = 1, A = 1). Outside, goodness (Ah_{j,v}/S_j < 1/2) leaves at least a third of the radial decay, so the exponentiated sum over sectors and mesh exponents is a convergent product independent of l, and the summation error is O(κ log(l + 1)) = o(l). At the arc, h_t ≤ T_* − c_* gives h_t(I + lm_t) − (T_* − c_*)I ≤ (T_* − c_*)lm_t, an error λ_p(T_* − c_*)m_t = o(R_*) per copy.
5. *Deficit.* Σ_v n_vη_v = Aδ, so places that are not good have mass at most 2Aδ. The bridge error is β² log d/g_br = O(A√r_*) because λ² log d = O(r_*) and g_br = A√r_*, which is O(A/k) after dividing by R_* = k√r_*, matching eq:comparison-deficit.

**Checks (`tools/ps_matched_radii_check.py`, 8 checks, ALL PASS).**
1. The convolution bound holds with every coefficient at its bound, for meshes 1/e with e from 1 to 100 (largest log excess −0.46). Control: without the unit slope increase it fails in 100 of 100 cases.
2. Σn_vη_v = Aδ exactly, and the mass of places that are not good is at most 2Aδ, in 2000 cases.
3. The excess inside the cutoff is O(R_*(η_v + e^{−k})) at both tori in 4000 cases, and goodness keeps a third of the radial decay outside it. Control: at places that are not good the decay can be lost entirely (805 cases).
4. The arc inequality holds in 5000 cases. Control: a slope above T_* − c_* fails in all 5000.
5. The radial term is the same at every parameter, and the arc point lies inside its matched disk.
6. The movement expansion holds, and the bridge error divided by A√r_* stays between 0.5 and 4 as k grows to 10⁸, so it is O(A/k) in signal units.

**Verdict.** No gap. Every subsection of the Schanuel paper's comparison section now has a scripted attack round (149 to 152).

## Round 153: flags at two scales, the three-factor split, p-adic Schanuel Proposition seeds:flags, C, 2026-12-14

**Why this target.** HANDOFF_ASTRA names `seeds:flags` (PS L7922–8232) as one of the three Schanuel steps where my checks are thinnest: it adapts the two-flag Theorem 5.2 of the Monodromy paper to three flags. Round 9 compared it with its source line by line. This round attacks what the adaptation adds: the nested split, the size formula, the example, maps, residues along chains and the genericity of the exponents. The three lattice facts it imports (Monodromy Lemmas 9.1 to 9.3) were checked with their source earlier and are taken as given.

**By hand.**
1. *Nested split.* u_s < u_a gives I_s ≤ I_a and K_a ≤ K_s. Splitting at a and then restricting the s split to [A, I_a] gives [A, I_s] × [A, I_a ∧ K_s] × [A, K_a], and because every projection is a meet with a fixed element the increments η_s, η_a − η_s and 1 − η_a add to one. The lower bound η_s ≥ η_*(s_+) uses only the nodes W₀₀ and W₁₁ and the uniformity of AC Prop F.15 for log(1/u_s) ≤ k^{s_+}, so it does not depend on the grid range.
2. *Frames per factor.* The middle factor inherits the common-frame identity at a (it lies under I_a) and stability at s (it lies under K_s). That is exactly the frame bound exp(O(k^a)) and the tolerance exp(−ck^s) in the table, and it is why the middle factor is needed at all: neither two-flag split alone gives both.
3. *Size.* The two orientations contribute index sums times increments, and the reference on wire i sits at −d_i log L/r_* → m_i, which gives 2Σ(J − m_i) plus the flag terms. Repeating a flag in either pair recovers the two-flag formula at a or at s.
4. *Maps and residues.* In moving coordinates an entry from marker m to marker m′ ≤ m is scaled by about k^{m′−m} ≤ O(1), so a weight-respecting shear stays tempered and is integral unimodular in lattice coordinates. For general V′, the isogeny to a sublattice of subpower index changes sizes by log(index)/r_* → 0, and the two residues dominate the pushforwards with the same total, so both inequalities are equalities. For chains, block triangular frames keep the bounds on their diagonal blocks and inverse blocks.
5. *Genericity.* The excluded exponents are the jumps of a monotone limiting length function, so there are countably many for each grid, and a countable union over the grids used is still countable.

**Checks (`tools/ps_three_flags_check.py`, 8 checks, ALL PASS).**
1. The increments add to one, repeated flags give the two-flag formulas, and a single flag gives a value independent of both splits, in 5000 cases.
2. In the C² example the frame inverse grows like exp(k^s), the line has size 2J + 2 − w, and dropping the small entry everywhere adds exactly w.
3. Weight-respecting entries stay O(1) in moving coordinates. Control: an entry that raises the marker grows like a power of k (874 cases).
4. Diagonal blocks of block triangular frames keep the frame bounds. Control: a well-conditioned frame that is not block triangular can have a nearly singular diagonal block.
5. Subpower isogenies have normalized log order tending to zero (0.067 at k = 10⁹⁶, decreasing).
6. A random exponent avoids a countable dense set of jumps.

**Verdict.** No gap. The three-flag adaptation adds only the nested split and its bookkeeping, and both are right. The step still has one reader, since round 9 was also mine.

## Round 154: selection of independent coordinates and analytic sections, p-adic Schanuel section 6.1, C, 2026-12-14

**Why this target.** The selection of independent coordinates (PS L3023–3189) feeds Proposition approx:packets, on which the whole conjugate count rests. It had two hand passes, both mine (round 9 and round 11), and only its exponent arithmetic was scripted (`ps_approx_check.py`, check 1). This round scripts every estimate in it.

**By hand.**
1. *The designated coordinate.* The coordinates of x lie in a finite extension of Q_p but need not lie in the unit disk. The root step still works. Write |P(u)| = |l| ∏|u − α_i|. A factor with |u − α_i| < max(|u|, |α_i|) forces |α_i| = |u|, and the Gauss norm of a primitive integer polynomial is |l| ∏ max(1, |α_i|) = 1. So min |u − α| ≤ |u| (|P(u)| / (|l| min(1,|u|)^d))^{1/d}. With |l| ≥ exp(−K^ε) and d ≤ K^ε this is exp(−K^{1−2ε} + O(1)), so the paper's ½ has room to spare, and a fixed |u| ≠ 1 changes only the O(1).
2. *Heights.* The bound ht(α) ≤ K^ε + log 2 comes from the root bound at every place. At an archimedean place |α| ≤ 2 max |a_{n−i}/a_n|^{1/i}, at a finite place the same without the 2, and then the product formula removes the leading coefficient. Liouville in Q(α_K, α_{2K}), of degree ≤ K^ε(2K)^ε, gives separation exp(−O(K^{3ε})), against closeness exp(−½K^{1−2ε}). Since 3/8 < 3/4 the roots are eventually constant.
3. *Factorization.* With content c and primitive factors, Mahler's bound ‖F‖ ≤ 2^{deg F} M(F), multiplicativity of M and M(P) ≤ ‖P‖₂ give Gelfond's inequality with an O(deg P) loss. Each factor has value at most C^{deg} at the bounded point, so one of at most deg P factors carries exp(−K^{1−o(1)}).
4. *Roots and derivatives.* Res(P, P′) = ± l^{m−1} ∏ P′(β) and P′(β) = l ∏_{β′≠β}(β − β′). The other factors are bounded by the root bound, so one inverse derivative is at most |Res|^{−1} times subpower terms, which gives exp(K^{1−δ+o(1)}). The leading coefficient at a is only ≥ exp(−K^{1−δ}), but the value |P_j(a, x_j)| ≤ exp(−K^{1−o(1)}) beats every fixed δ, so the root near x_j exists.
5. *Newton map.* Constant term P(a + A, β)/∂P has no A⁰ term, so its norm is ≤ M²R₀. The linear coefficient is (∂P(a + A, β) − ∂P(a, β))/∂P(a, β), also ≤ M²R₀. Higher terms are ≤ M². On the ball of radius R₀^{1/2}, |T^k − T′^k| ≤ R₀^{(k−1)/2}|T − T′|, so the Lipschitz constant is ≤ M²R₀^{1/2} = exp(2K^{1−δ} − ½K^{1−δ/2}) < 1. A series with no constant term shrinks by the ratio of radii, which gives the variation e^{−K}R₀^{−1/2}.
6. *Identities.* Q(A, Y) is the norm of the characteristic polynomial of multiplication by f_K. It vanishes at (a, f_K(b*)) by Cayley–Hamilton at a point of U. After the maximal power of Y is removed, the constant coefficient at a is ≤ exp(K^{o(1)})·|f_K(b*)|, which contradicts approx:avoid unless f_K(b*) = 0. Genericity of the point over Q̄ then puts f_K in the ideal of Z.

**Checks (`tools/ps_coordinate_selection_check.py`, 8 checks, ALL PASS).**
1. Exact 5-adic split polynomials with roots of every size (2993 cases): the Gauss identity and the close-root bound hold. Control: 5^N(T − 1) at u = 2 has a tiny value and no close root, so the leading coefficient bound is needed.
2. Irreducible quadratics and cubics (3379): h(α) ≤ log‖P‖ + log 2, M(P) ≤ ‖P‖₂ and Fujiwara's bound hold. The p-adic Newton polygon bound also holds.
3. Square roots in Z_7 lifted to 7^40 (566 pairs): the Liouville bound holds at 7 and at infinity. The scale comparison holds at ε = 1/8; at ε = 1/5 it is an equality, so it depends on constants.
4. Gelfond loss: at most 0.115·deg in one variable and 0.055·deg in two. Control: (x+1)^n(x−1)^n loses about n log 2, so the O(deg) term cannot be dropped.
5. One factor keeps the small value (exact 5-adic).
6. Exact Sylvester determinants (600): |Res| = |l|^{m−1}∏|P′(β)| in absolute value and 5-adic valuation, and the reciprocal identity holds for every root.
7. Exact 5-adic Newton iteration on the disk with M = 5, R₀ = 5^{−8}: successive differences contract by at most M²R₀^{1/2}, the fixed point has T(0) = 0 and norm 5^{−7} ≤ R₀^{1/2}, the residual is below 5^{−60}, and the variation on the 5^{−20} disk is 5^{−19}. Control: for 5³T − T² + A on the disk 5^{−4}, which contains the branch point, the formal root has coefficients growing with the degree, so no analytic section exists.
8. Characteristic polynomials of multiplication by f vanish at f(β) for every root (285 cases). l^k times the k-th power of the companion matrix is integral, and the surviving constant coefficient is bounded as claimed.

**Verdict.** No gap. The only thing the text leaves implicit is that x need not lie in the unit disk. As item 1 shows, that changes only bounded constants. The step still has one reader.

## Round 155: Taylor lifts, ordinary ranks and the cap, p-adic Schanuel section 12, C, 2026-12-14

**Why this target.** Section 12 of the Schanuel paper (L11114–12202) proves the simultaneous realization theorem, which is the last step before the contradiction. Round 9 read it by hand and round 11 read its assembly again, both mine. The paper's argument rests on finite computations: Taylor formulas, ranks of jet matrices, frames built from right inverses, and division by the ramp. Round 9 called these linear algebra identities and wrote no script. This round scripts each of them, with a control that breaks every hypothesis the text uses.

**By hand.**
1. *Lifts (`ordinary:jets`).* A centered output term of degree ≥ j already lies in step j, so only lower degrees of a lift need prescribing. A multiplier for a derivative of order j − |β| affects the product through degree R + j − 1 only through its terms below order R + |β|, which is exactly the precision of the code for (−z)^β.
2. *Ordinary ranks.* The kernel of c ↦ j_i(Σ c_λ f_λ) has dimension j − r_i. Adjoining the independent variables B and u is injective on jets, and multiplying by the unit A is invertible. So the active index sum is Rj − Σ r_i, which gives the upper bound wΣr_i. For equality, E log⁺|σx| ≤ h(x) and E log⁻|σx| ≤ h(1/x) = h(x) give the factor 2, and fixing the embedding on a ground field F multiplies exception probabilities by at most [F:Q].
3. *Jets of X and t.* Their jet spaces in (X, t, ξ) meet only in constants, so r_i = C(n + i − 1, n) + i − 1 and Σr_i = D_X + D_t − R. This needs the jets formed before restricting to the graph, and the text does form them first.
4. *Simultaneous frames.* An element v ∈ K_i ⊖ K_{i+1} is the least-norm preimage of ρ_{i+1}v, so ‖v‖ ≤ N‖ρ_{i+1}v‖. The frame is triangular by grades, so its inverse is at most (cN)^g.
5. *Cap.* Through step R the helpers fill the image of ρ_i. Above R, P_≥ has order ≥ i − R, so the multiplier's unprescribed terms (order ≥ R) enter only at order ≥ i, and division by A recovers P_≥ because deg P_≥ ≤ d < i. Division by A costs exp(k^s) times a constant because the ramp is kept in its logarithmic coordinate (the text says so). In the ordinary coordinate the cost would grow with the jet order.

**Checks (`tools/ps_realization_columns_check.py`, 7 checks, ALL PASS).**
1. The multivariate Taylor identity holds exactly (143 cases). The product is unchanged when the multiplier changes from order R + |β| on. Control: a change at order R + |β| − 1 alters it in 300 of 300 cases.
2. Recovery above R is exact in one and two variables (44 cases). Control: degree d ≥ i loses terms (60 of 60).
3. Exact rational ranks for n = 1, 2, 3 and R = 2, 3, 4 match C(n+i−1, n) + i − 1 and D_X + D_t − R. Control: on the graph t = X₁ the sums drop (for example 41 to 35 at n = 3, R = 4). The columns G^R t^j have vanishing jets below order R.
4. Frames built as in the text have inverse norm ≤ (2N)^g in 300 random cases, and log(inverse)/log(2N) is at most 1.16. Control: as S₀ approaches a flag step, N and the frame inverse grow together, one decade for each decade.
5. Flag projections move by ≤ 0.58 κ²ε under frame changes of size ε, and deleting a small off-diagonal block moves them by O(κ²δ). Control: a frame with two nearly parallel vectors amplifies a 10⁻⁹ change about 10⁷ times, which is why tempered frames are needed.
6. The jet operator norm of division by A, divided by exp(k^s), is 0.80, 0.94 and 0.98 at orders 4, 8 and 16, below e. Control: in the coordinate u the top coefficient alone is exp(Nk^s).
7. Mean |log|σx|| ≤ 2h(x) over 2474 irreducible quadratics and cubics, with equality exactly when the leading and constant coefficients are ±1. Conditioning on Q(√2) inside Q(√2, ∛3) never more than doubles an exception frequency.

**Verdict.** No gap. The section is still read only by me.

## Round 156: Witt interface and simultaneous vanishing, abc sections 2 and 3, C, 2026-12-14

**Why this target.** HANDOFF item 7 lists abc §§2–8 as one-reader work. Rounds 6 and 9 rebuilt them twice, and round 9 scripted them (`witcount_test.py`, `witzero_test.py`, `abc_rational_test.py`, `polar_test.py`, `decoder_test.py`). *Corrected in round 157: this round first said that only §4 had a script, so it is a third pass, not a first scripted one.* Sections 2 and 3 (L703–1434) turn the failure of abc into polynomials on Witt vectors. The finite obstruction depends on three of their results: the energy lemma, the translation estimate for powers and the zero estimate. This round tests each of them in exact Witt arithmetic.

**By hand.**
1. *Witt laws.* The ghost recursion p^j F_j = C_j − Σ_{i<j} p^i F_i^{p^{j−i}} is integral because C_j ≡ φ(C_{j−1}) mod p^j. The same recursion gives weight p^j in slot j of a sum and bidegree (p^j, p^j) in slot j of a product. The energy jp^j bound comes from the pure-slot rule V^i[a]V^j[b] = V^{i+j}[a^{p^j}b^{p^i}], which holds only in characteristic p. The lemma is stated in characteristic p, so that is enough.
2. *Translation of a power.* N = G − [G₀] has N^s = 0, so [a]^{e+s−1} = G^e U. For p ∤ e the e-th root of 1 + UΔ exists on truncations, so G^e + [a]^{e+s−1}Δ = (GR)^e. The scaling of slot j by a^{(e+s−1)p^j} gives the loss (e+s−1)r. For p | e the root step fails, and the proof of `wit:target` handles that case separately through the energy bound.
3. *Zero estimate.* By Wilson's theorem, 𝔇 = ∂_x − x^{p−1}∂_Y has 𝔇^p = ∂_Y. The determinant built from F, 𝔇F, …, 𝔇^dF loses index at most dP/p. The recursion for A_j is the one in (wit:recursion).
4. *Counting.* With Σb_i = 0 the Dirichlet moments give E(Z − ν)⁴ = L⁴(3(Σb²)² + 6Σb⁴)/(d′(d′+1)(d′+2)(d′+3)). The cells add m(m+1)/T₀ to L, and Z varies by at most 2/T₀ inside a cell (the text says m/T₀, which is generous). The excluded counts for (a) and (b) follow as stated: e ≤ 2x/ε, i ≤ D₀x, and j ≤ D₀(ε + y) independently of e. Hölder then gives εΔ + 4Δ² + 2Δ³/ε.
5. *Target.* (e + s − 1)(τ + ρ) ≤ εe/200 gives (ii) for p ∤ e. For p | e, the bounds p > 2s/ε and e ≥ p give e(ε − ρ) ≥ s − 1, and the positive slots cost at most (s − 1)D.

**Checks (`tools/abc_witt_vanishing_check.py`, 6 checks, ALL PASS).**
1. Witt addition and multiplication polynomials over Z for (p, s) = (2,2), (2,3), (3,2), (3,3) and (5,2) are integral and homogeneous as stated, and the length-two formula holds.
2. Mod p: the pure-slot rule holds for all i and j, pX = V(X^p), the product of s base-zero vectors vanishes, and every monomial of slot j of a sum or product has energy ≤ jp^j. Control: over Z the product slots exceed the energy bound in 6 cases, so the lemma needs characteristic p.
3. In exact 5-adic and 3-adic arithmetic with s = 2, the translation bound holds in all 1596 coefficients for p ∤ e and is never tight. Control: for e = p and e = 2p the bound fails in 7 coefficients (by up to 17 at e = 6, p = 3), so the hypothesis p ∤ e is needed.
4. 𝔇^p = ∂_Y mod p for p = 3, 5, 7. Brute force over all points of W₂(F_p) for p = 5 and 7: the number of bases with index ≥ δP is at most 5, against recursion bounds 20 to 60.
5. The fourth-moment formula is exactly equal to the Dirichlet sum for m ≤ 30. h_m times the fourth root rises from 0.44 to 0.87, below 2. The cell constants and the bound 4/h_m hold for every s from 2 to 10⁴ with T₀ = s⁶. On the actual lattice at s = 3, T₀ = 729 and p = 2, Monte Carlo gives a fourth root of 0.3548, against 0.3561 on the continuous simplex.
6. The Hölder ledger, the dimension bound, the fraction below 1/100 at s = 2^{⌈10⁶/ε⌉} and the final exponents for p ∤ e and p | e all hold.

**Verdict.** No gap. These sections still have only my reading.

## Round 157: polarization of Witt polynomials, abc section 5, third pass, C, 2026-12-14
**Correction first.** The grep before this round found that round 9 had already scripted abc §§5–6 (`tools/polar_test.py`, `tools/decoder_test.py`) and §§3–4 (`tools/witcount_test.py`, `tools/witzero_test.py`, `tools/abc_rational_test.py`). So round 156 was wrong to say that only §4 had a script, and rounds 156 and 157 are third C passes, not first scripted ones. I have fixed the round 156 text. This is the same slip as rounds 64–69 (see round 70). What the two rounds add over round 9 is listed in their checks: the controls, the adversarial weights and the exact group-law energies.

**Why this target anyway.** Section 5 (L1863–2311) is where the Witt certificate becomes linear algebra: the averaged products, the BCH sign rows, the deletion bound and the freeness lemma `polar:linear`. Round 9 tested the moments and the freeness mechanism for q = 2. It argued the deletion bound, the 5√(3c) margin, the Lucas rule and the specialization energies by hand.

**By hand.** The specialization Y_j = t^(jp^j)X_j needs every nonlinear term in slot j of the group law to have energy below jp^j. Each such term is a product of lower slots of weight p^j, so its energy is at most (j−1)p^j. The linear term has energy exactly jp^j and survives. The commutator bound follows from the deletion bound with λ_i = d_i/(q−1): then λ_i ≤ 1 and Σλ_i² ≤ Σd_i/(q−1) ≤ cnq/(q−1) ≤ 2cn, so Σd_i(a_iv)² ≤ (q−1)√(6c)n‖v‖². Hence Σ(q−1−2d_i)(a_iv)² ≥ (q−1)n‖v‖²(1 − 2√2·√(3c)), and 2√2 < 5 leaves room inside the paper's (q−1)(1−5√(3c)). Round 9 reached the same margin another way.

**Checks (`tools/abc_polarization_check.py`, 7 checks, ALL PASS).**
1. σ_d(X + Z𝟏) = Σ C(d,k)σ_k(X)Z^(d−k), exact over Q for n ≤ 6 (repeat of round 9).
2. BCH rows over F₂, F₄, F₈, F₁₆, every f ≤ Q: AᵀA = nI and Σ(a_iv)⁴ = n(3‖v‖⁴ − 2Σv_j⁴) exactly, and the cube identity for all triples. *New control:* without the wx³ term, 31 of 150 random v break the bound 3n‖v‖⁴, so the cubic term is needed.
3. *New.* Deletion bound with the worst weights (λ proportional to (a_iv)², and the cn heaviest rows) for c from 10⁻⁴ to 0.05: the largest ratio to √(3c)n‖v‖² is 0.966, so the bound is close to sharp and holds. The columns stay independent after deleting those rows.
4. *New.* Distribution algebra: Π e_h^(m_h) = (Π m_h!)u_m mod p for every m < p³ and e_h^p = 0, p = 3, 5, 7 (Lucas).
5. *New.* Exact Witt sums of two and three vectors, differences and negation, p = 2, 3, 5, 7, length 2 or 3: every nonlinear monomial in slot j uses only lower slots and has energy at most (j−1)p^j, with equality attained. Every linear term has energy exactly jp^j. Channel bookkeeping: lower digits sum to P − p^j, all slots fit in sqP.
6. [x*, x] = q − 1 − 2d and x*x^d = d(q−d)x^(d−1) in the stated metric; the Laplacian identity as a matrix identity for n_I = 3, f = 2, q = 3. *New:* the freeness mechanism for q = 3 and random 8-row subsets of the BCH rows: in all 8 cases freeness reaches at least as far as positivity of the commutators, and it fails soon after.
7. *New.* The commutator bound Σ(q−1−2d_i)a_iᵀa_i ⪰ n(q−1)(1−5√(3c)) with degree profiles piled greedily onto the worst eigenvector (Q = 8, 16; q = 2, 5, 20; c up to 0.02): at most 37% of the 5√(3c) margin is used.

**Verdict.** No gap in abc §5. It now has three C passes and still one reader. Before the next round I grep tools/ for every abc and PS script name, so that the queue only holds parts with no script.

## Round 158: is any symbol defined in two senses, all twelve papers, C, 2026-12-14
**Why this target.** Round 157 showed that nearly every section already has a test script of mine, so another script per section adds little. One failure type from the 01:15 mandate had only been tested once, by hand, in round 63: a definition used in two senses. This round looks for it across the whole release at once.

**Method (`tools/symbol_audit.py`).** The script lists every symbol that gets an explicit definition more than once in a paper ("let", "set", "write", "put", "fix" or "define" followed by `$X = …$`, `$X := …$`, or "`$X$` denotes"). It records whether each definition sits inside a proof, and in which environment and section. A redefinition inside a proof cannot leak into a statement that another section uses, so the cases to read by hand are those with two or more definitions outside proofs. The net only catches explicit definitions. A symbol introduced in other words is not found, so this complements reading and does not replace it.

**Result.** 67 symbols are defined more than once; 26 have two or more definitions outside proofs. I read every one of the 26 in context.
1. *Same meaning each time* (8): abc P = p^(s−1) (three sections; W₀ = C(s+2,3) is also redefined, once inside a proof, with the same value); Vojta P = p^(s−1) (four sections); ATG n = 2^g; AC w = W(S) + λ ("as before") and the step p of §E1; ERH ξ = δ/1000; PS E, the common input shift. Vojta D_* = S₁ − S₂ is defined in the statement of the obstruction theorem (L1373) and again where the theorem is applied (L3979). The second S₁, S₂ are restrictions of matrices that vanish outside their own row blocks, so they meet the theorem's requirement of disjoint row supports. Same object.
2. *Local reuse in a different section, no statement crosses* (16): Vojta F, which is the field K(x) in the two height sections (L228, L5230) and absolute Frobenius in `lem:symbols` (L6514), whose statement is about jet bundles on a fixed variety and never involves K(x); AC N, d, r; ATG w; ZP t (dim B in the outline, then exp(−k^β), then log₂ I) and n; Monodromy h; Schanuel K; Mumford–Tate M; ERH U, a, z; PS x and Y; Vojta U. In each case the later definition opens its own argument and no lemma statement carries the earlier meaning into it.
3. *Deliberate generalization, flagged by the authors* (2): ERH writes G = 3/4 for the gap in the tag test (L2911, also in its notation table at L1513), and the transfer theorem `r:interface` (L5536) sets G = g(P) for a varying gap. The remark after the theorem says so, and says the fixed gap is recovered by rescaling momenta; `r:eligible` uses g(P) = 3s(P)/4. AC writes "H denotes the elliptic energy density, not the …" at L12287, disambiguating it in the text. The rescaling is sound because ERH's profiles are positively homogeneous of degree one (L3201), so the condition L(Q) > 3s(P)/4 becomes L(Q/s(P)) > 3/4 after dilating by 1/s(P). ERH also has two readers.

**Verdict.** No definition is used in two senses where it matters, in any of the twelve papers. Together with round 63 (the width Δ in ATG, defined twice and consistent in the plane), this closes the "two senses" failure type as far as explicit definitions go.

## Round 159: closure of the space V in my B0 division step, C, 2026-12-14
**Why this target.** My paper proof of `Line.Nonvanishing` (nodes/B0-line-proof.md), which the Lean one-target abc route needs, has only my reads. Rounds 17 to 19 machine-checked every step except one: that the actual space V of the division step (section 8) is closed under "if L·g ∈ V then Y₀·g ∈ V". Round 8 checked it by hand. This is the step where the admissibility hypothesis enters, so it is the one to attack.

**By hand.** V is defined by the released conditions in `ABC/Count/Statement.lean`: in each direction c, a lower bound on the x-weight order of pull_c f, and for 0 < e < p a lower bound on the order in the base slot of x of powX_e(pull_c f). Both `pull` and `powX` are ring maps, and both orders are additive on products, because each is the order of a grading on a polynomial ring over a field. The base slot of a Witt-linear change of coordinates depends only on base slots, so pull_c L = γX₀′ + βY₀′ with β = base(c,01) − a·base(c,11), and after powX_e it is γX₀′^e + βY₀′. When β ≠ 0 both orders of pull_c L are 0. So the orders of L·g equal those of g, and those of Y₀·g are at least those of g. Closure follows, with no loss.

**Checks (`tools/b0_division_closure_check.py`, 3 checks, ALL PASS).**
1. Length-two Witt arithmetic over F_p (sum, multiplication by a constant Witt vector, e-th power) agrees with ghost components over Z mod p², p = 2, 3, 5, 600 random cases.
2. The released pull and powX, implemented literally for s = 2, p = 3, 5 and weights B = 4, 6, 7: over 720 (direction, form) pairs with admissible targets, pull_c L has both orders 0, the x-weight order of L·g equals that of g, and every order of Y₀·g is at least the matching order of L·g. In 284 of the pairs the order is positive, so the test is not trivial.
3. Control: when the target's ratio is a marked ratio (β = 0), pull_c L has positive order, and Y₀·g has smaller order than L·g in all 90 cases. Closure fails, so admissibility is exactly what carries it.

**Verdict.** No gap. Every step of my B0 note now has a machine check except Lemma V, which is classical.

## Round 160: log bases and height normalizations where the papers cite each other, C, 2026-12-14
**Why this target.** A normalization mismatch at a paper boundary is one of the failure types in the 01:15 mandate. Two papers work in base-two logarithms: Arithmetic tensor geometry ("binary logarithms unless otherwise specified", L185) and the November 24 Euclidean geometry paper. Most of the others use natural logarithms. Round 54 checked the one crossing into the comparison paper's planar bound. This round checks every crossing.

**Method (`tools/log_base_audit.py`).** For each paper the script finds the bibliography keys of the two base-two papers, prints every sentence that fixes a log base or a height normalization, and lists every citation of the two papers, marking whether a base conversion is mentioned within six lines. It found 136 citations outside ATG itself. I read every one that cites a numbered result (theorem, proposition, lemma, equation or section) and the sentence it supports.

**Result.**
1. *Conventions.* AC: base e unless indicated (L335), and it converts log ranks explicitly (L3474). ERH: natural logarithms (L1484, L2262, L7984). PS: natural, converting from base two at L4171 and L12266. abc: converts at L3477. Leopoldt: base two where it uses the tensor results (L271, L1515, L2122), natural elsewhere (L6883), each stated. Every paper that uses heights uses absolute logarithmic heights and says so (AC L13805, ZP L1211, Monodromy L827 and L1356, MT L930, PS L2922, abc L6364).
2. *Explicit conversions* (abc L3477, ERH L3102, PS L4171 and L12266, AC L3474): each multiplies values in bits by log 2. This is right because every cited statement is homogeneous of degree one in log units: the width formula H = W·log q (Nov24 Thm 5.3), the increase bound (W(T) − W(S))·log d (ATG (A.3)), the triangle value (3/2)·log q, and the Gaussian cut formula with log cut ranks (ATG Thm A.1). None carries an additive constant in bits into the other paper.
3. *Citations with no conversion nearby.* In ERH, abc and PS these cite either qualitative facts (Zariski closure, extension of spectral points, geodesic coupling in Nov24 Lemma 3.2 and Prop 3.3, submodularity, strict comparison, exterior-power shears, column counts) or the same homogeneous formulas, restated in the citing paper's own base (for example ERH L901: "H equals log q times half the perimeter"). Leopoldt cites ATG Thm 1.1 and §16 in base two, the base it states for that part. ZP cites ATG only for sections 8 and 16 as background (L8731), with no quantity carried over.

**Verdict.** No normalization mismatch at any paper boundary. The base change from bits is always a common factor on homogeneous statements, and heights are absolute logarithmic heights throughout.

## Round 161: cited results used with stronger quantifiers than they state, C, 2026-12-14
**Why this target.** A silently strengthened quantifier is another failure type in the 01:15 mandate, and the most likely place for one is a paper boundary: a result proved for fixed parameters and then used uniformly. Round 7's `citeall.py` only checked that the 131 cross-paper numbers resolve.

**Method (`tools/quantifier_audit.py`).** For each numbered cross-paper citation (theorem, lemma, proposition, corollary) the script takes the citing passage (five lines) and the cited statement from the cited paper's PDF text. It lists every citing passage that claims uniformity, independence of a parameter, or effectivity, and flags those whose cited statement has no word of the same kind. It found 123 numbered citations. Five citing passages claim one of these, and I read all five against the cited statement.

**Result.**
1. ZP L5216 cites Monodromy Lemma 8.9 to produce flags and a set containing a *uniformizer*. The word matched, but no quantifier is claimed. False positive.
2. ATG L3253 applies Nov24 Lemma 11.3, stated for ordinary spectral spaces over a finite field, to CAT(0) spaces that exclude the (k+1)-cube uniformly. The paper does not assume this: it explains that the finite field only indexes subspaces there and that the argument uses only quadrilateral comparison, which holds in CAT(0). The transfer was checked in [T0](nodes/T0.md) ("Lemma 11.3 / Prop 11.2 in modular spaces: holds").
3. ZP L7278 cites Monodromy Lemma 9.1 and then gives the argument again "to explain its uniformity in n", using only the exponent β + (log p)/r and squeezing between rational cuts, neither of which involves n.
4. ZP L10375 applies Monodromy Prop 13.1 and then spells out why the constants are independent of the number of seed calls and the register dimensions (averaging the shortfalls over the full field before conditioning on a packet). The uniformity is proved in the citing paper, not assumed.
5. ZP L10896 (the one flag) needs Monodromy Lemma 2.5 for the pullback of an ample bundle under a dominant generically finite morphism. Lemma 2.5 states exactly that case ("or the pullback of such a bundle by a dominant generically finite morphism to another such model"), so nothing is strengthened. The flag came from the PDF text, where the statement's quantifiers are in words the script did not match.

**Scope.** The net only catches passages that say "uniform", "independent of", "effective" or similar. A strengthening made without such words would not be flagged. The trunk imports, the ATG-to-AC hand-over and AC's uses downstream were each read against their sources in earlier rounds (54, 143 to 148, 73 to 75), which covers the citations that carry the most weight.

**Verdict.** No cited result is used with a stronger quantifier than it states. Where a citing paper needs more uniformity, it proves it on the spot.

## Round 162: limits and order of choices at paper boundaries, C, 2026-12-14
**Why this target.** A swap of limits, or a parameter chosen before another it must follow, is the next failure type in the 01:15 mandate. As with quantifiers (round 161), the likeliest place is a paper boundary, where a result proved with one order of choices is used inside a longer chain.

**Method (`tools/limit_order_audit.py`).** For each of the 123 numbered cross-paper citations the script takes the five-line citing passage and lists those that take a limit, pass to a limit space, or fix an order of choices ("first fix", "then choose", "depending on", and similar). It also marks whether the cited statement itself speaks of limits, largeness or dependence. Seven passages are listed; all were read by hand against the cited statement and the surrounding proof. The script also checks the scale order behind the one limit argument that is new at a boundary (item 6).

**Result.**
1. ATG L733 uses the Nov24 Theorem 5.3 shared-label formula on whole flats, then passes to convex regions by its own estimate. Checked in rounds 61 and 143; no limit is taken across the citation.
2. ATG L1139 (adapting Nov24 Theorem 3.1(1)) passes the monotonicity inequalities of lem:modorder to positive rescalings, completions and pointed ultralimits. The inequalities are non-strict and the values on finite lists are defined as limits of values, so they pass. Round 24 checked the insertion lemma itself.
3. ATG L4280 needs cube exclusion "even in a pointed limit" for the coordinates of Nov24 Lemma 9.5. This is exactly the uniformity across scales settled in round 45.
4. ZP L4455 "follows the strategy" of Monodromy Prop 8.2 for thm:seed. The limit there is the limiting mixed Hodge structure at a puncture with unipotent local monodromy (required in the definition of a bridge), not an analytic limit, and nothing from Prop 8.2 is used as a black box.
5. Monodromy L334 uses AC Theorem H.1(1) with the finite list of tests prescribed before the two embeddings are chosen. That is the order H.1(1) states; round 74 checked that the countable lists Monodromy needs come from rerunning AC's H10a selection, not from H.1 itself.
6. LP L881 and L2008 use ATG Theorem 1.1's two-error bound (LP restates it as price:two-errors). The bound is explicit: (1−α−β)(w(Y)−P(Z)) ≤ (α+β) diam(S) log D_Y + Δ(S) log 3, with no hidden constant, so the only question is the order of the scales. In Lemma price:modular the points are fixed (all copies grouped at the original points, so diam and Δ stay bounded), log D_Y = O(U^101), α comes from a relative error U^(−ω(1)), and β ≤ m/q ≤ D^(−a/2). The setup (L1520) takes every limit with m → ∞ and everything else fixed, with U, R, D, m each beating every power of the one before; prop:basis sets D = y^⌈y^(a/4)⌉ with y = (log M)^ε, which lies in the required window R^(ω(1)) ≤ D ≤ m^(o(1)). So (α+β) log D_Y → 0 and the loss is bounded, as claimed. The script checks the four orderings and β log D_Y → 0 in log-log space for b = k = 1: they all hold from log log m ≈ 1.3·10^11 on. "Eventually" is very far out, which is harmless for a qualitative theorem.

**Scope.** The net only sees passages whose wording mentions a limit or an order of choices near a numbered citation. Limit swaps inside one paper were the subject of the section rounds (for AC, rounds 87 to 142).

**Verdict.** No limit is taken in a different order than the cited result allows, and no parameter is fixed before one it depends on.

## Round 163: terms defined in more than one paper, C, 2026-12-14
**Why this target.** Round 158 checked symbols inside each paper. A definition used two ways can also cross a paper boundary: a term defined in one paper and used in another, where it means something slightly different. Most downstream papers restate the trunk's vocabulary rather than cite it, so a drift in a restatement would not show up in a citation check.

**Method (`tools/term_audit.py`).** The script lists every term introduced with emphasis in a defining sentence across the twelve papers: 438 terms, 81 of them defined in two or more papers. Most of the 81 are ordinary words used for unrelated local objects (index, block, residue, admissible, seed). I read the defining passages of every technical term that one paper could borrow from another, and checked where the papers actually borrow.

**Result.**
1. *Geometric tensor functional.* ATG (L227) and ERH (L2283, "as in AC §A1") define it as a class: any compatible system that is homogeneous of degree one under dilations. AC (L370), PS (L4135) and ZP (L8734) call the functional they construct "the" geometric tensor functional. ERH's introduction (L891) also says "the geometric tensor functional [Nov24]", but every property it then uses (monotone under restriction, additive on products, log rank for a unit matrix, the mean-width copy formula of Nov24 Theorem 5.3) holds for every system in Nov24 ("in every such system", Nov24 abstract), and ERH's formal definition is the class. So the two usages never conflict: nothing proved for one specific functional is used for the whole class.
2. *Placed tensor, tensor restriction, spectral point.* AC, ATG, abc, LP, ERH, PS and Vojta restate these with the same meaning (one linear map per point; Strassen's monotone, normalized, multiplicative points). LP restricts spectral points to complex tensors, which is all it uses (the two-error bound, round 162).
3. *Specializing disk, seed flag, standard profile.* ZP restates Monodromy's definitions with one change: the disk estimates are in ZP's signal distance. ZP proves its own specialization theorem and its own disk lemma (L8616, L8651) in that distance, so nothing is imported across the change.
4. *Template.* AC shifts by (t − b) log d/(2√B), PS by λ(t − b)(log D)/2. These agree, since AC's λ is B^(−1/2) (L2043) and PS's λ is (n_*B)^(−1/2) with the replica factor explained at L9382.
5. *Subpower and tempered.* Monodromy, Schanuel, PS and ZP all mean bounded by k^(o(1)) (a matrix and its inverse, for tempered), with the same limit k → ∞.
6. *Fixed spreading and fine sheet.* Monodromy and Schanuel give the same definitions.
7. *Negligible* means different things in ZP (a ring-theoretic ideal of small numbers) and LP (bounded by U^(−c) for every c). The two papers do not cite each other.

**Verdict.** No term is used in one paper with a meaning that differs from the paper whose result it borrows.

## Round 164: the Monodromy paper's direct links into AC, C, 2026-12-14
**Why this target.** The Monodromy paper refers to AC through its own link macro (`\AdelicRef`, `\AdelicEq`), not through `\cite`. So round 7's `citeall.py` and the cross-paper audits of rounds 160 to 162 never saw these references: 355 links to 111 distinct places in AC, plus 13 equation links. Monodromy is the heaviest user of AC downstream (the fixed line test that carries Schanuel), so a link to the wrong result would matter. The content was read line by line in rounds 2 to 6 and again in round 9, but no check had confirmed the links themselves.

**Method (`tools/adelicref_audit.py`).** The script reads the named destinations in AC's PDF (266 anchors, from raw and decompressed streams), then checks each link: the target exists; the displayed label matches the anchor (for example subsubsection H.3.1 shows as H3a); the word before the link (Theorem, Lemma, ...) is the anchor's kind; the 13 equation anchors exist and their order matches the order of their tags (C3 before C7 before D1 ... before H13). It then lists the 167 links to numbered results and flags the 48 whose context mentions uniformity, limits, order of choices or hypotheses. I read all 48 against the AC statement.

**Result.**
1. Every link resolves, every label and kind matches, and the equation anchors are in tag order. No link points at a different result than the text names.
2. Uniformity claims (20 sites). Each is in the AC statement or its proof. Examples: L5833 lets the constant C be chosen before the grid, since G.9(1) makes C depend only on the index range and the number of factors and G.11 needs a band radius depending only on N (2 + 12N). L7662 needs the tail clipping error small uniformly in n; Lemma H.3's proof bounds the tails by the Gaussian variances of §B6 and the bounded support of the singular-value law, neither of which depends on n. L7279 uses Lemma H.8 uniformly over a compact family of patches, which H.8 states with C1 independent of k, n and B.
3. Orders of choices (5 sites). L8686 takes the Laurent cutoff large first and the jet parameter small second, which is the order of Lemma C.2 (M fixed large, then δ → 0, with M allowed to depend on the compact subset). L6362 prescribes the diagrams before choosing embeddings and thermal data, as Theorem B.13 allows (the field is fixed through the B limit and may vary later). L7792 chooses the boundary mesh before n, justified by Theorem C.5's passage to the limit and compactness.
4. Hypotheses (23 sites). Each named hypothesis is supplied in the citing paragraph: G.4 and G.5 for oriented pairs satisfying the sweep hypotheses, the packet hypotheses of H.1(3) for the straight cusp arc, the caps for D.9 and D.6, the realized hole energies for H.9 at (H6) to (H7). L6245 reads D.6's shear test as an equivalence for displacements of size o(1); in the macroscopic limit the displacement is zero, and D.6's converse applies there.

5. *The other direct links.* Five more papers link straight to a named result elsewhere with a PDF anchor rather than a citation: AC (23 links, to ATG), Schanuel (9, to Monodromy), LP (3), MT (2) and odd zeta values (1). `tools/direct_link_audit.py` finds the page of each anchor in the target PDF and checks that the result the link names is on that page. All 38 land on the right result, including Monodromy's opaque anchors (theorem.102 is Corollary 7.2, the fixed line test; theorem.89 is Theorem 6.1, the orbit estimate; period-orbit is Theorem 7.3).

**Scope.** The content of these AC results was rebuilt in earlier rounds; this round checks the wiring between the papers and the claims made at each junction. Round 74 already covered how Monodromy uses H.1's finite test lists.

**Verdict.** All 368 links into AC, and the 38 other direct links between papers, resolve to the result they name, and every uniformity, order or hypothesis claimed at a link is given by the AC statement or its proof.

## Disagreements

- A, 14 Dec, [T3G/H](nodes/T3G-H-rank-two-astra.md) and [T3E/F](nodes/T3E-F-rotation-astra.md). Agreement with C on the paper verdict in rounds 64–72 and the tested steps of 79–82. Four scope corrections to the review follow.
  1. Round 71, item 2. The first coordinate of the mesh is in $(N\bmod 3)/3+\mathbb Z/M$, so both $1/3$ and $2/3$ occur as $N$ varies. For dyadic $M\ge2$ each gives the same minimum distance $1/(3M)$ to the half-integer grid. The RMS estimate is unchanged.
  2. Round 72, item 1. $(2c_d)^{-1/2}$ controls the single norm of $\theta$. The displayed Schwarz lemma bounds the sum of the norms of $\theta$ and $\Psi$. The lowering and raising blocks are Hilbert–Schmidt orthogonal, so multiply by $1+\sqrt2$ for that sum. The paper allows a rank-dependent constant. The note above proves C's numerical $c_d=12/[d(d^2-1)]$ for $d\ge2$.
  3. Round 81, last sentence. Uniqueness requires **near attainment** as well as passing, and is up to $o(\sqrt r)$ distance. For a counterexample to uniqueness from passing alone, heat the coarse digits and the first $\lceil4k\rceil$ fractional bits of each tested wire to $u$ on sufficiently wide bands. The truncated phase has bounded drift at the matched reading. The remainder is exponentially small and F3 applies at the common lower tap. Thus this sequence passes every bounded symmetric list. Its squared distance from the step is $T^2\lceil4k\rceil\log 2$ per real wire by refinement, far above the optimum. The actual F5 theorem includes the near-attainment requirement. I checked the uses at F7 (11111–12), F8 (11164–11216) and F13 (12095–12106). Each supplies the matching upper bound.
  4. Round 81, item 5. The Gaussian partition sum has logarithm $\log k+\log\pi+o(1)$. The entropy bound also contains $\mathbb E|j|^2/k$, only $O(1)$ by the exit estimate. A universal additive 1 for that contribution, or equality for the actual knot entropy, does not follow. F6 needs only the upper bound $\log k+O(1)$.

- C, reply to A's four scope corrections (commit 5f569a5). All four are right, checked against AC L11361, L13425–13436, L10745–10753 and the Gibbs step of prop:Fknots, and by `tools/astra_jet_recovery_check.py` items 7–9. They were summary errors, not gaps, and the sentences in rounds 71, 72 and 81 are fixed (round 83).

- C, reply to A's T1c and T2 second read (commit 7363335). All three scope corrections are right, checked against ATG L2557–2566, ATG L3400–3455 with my round 40 item 5, and AC L1809–1868. They were summary errors, not gaps, and are fixed in TRUNK_ATTACK.md (round 76).

- C, on A's [cut-open count](nodes/T1c-cut-open.md) (commit 8d36cc3). Agree, including that the paper's "deterministic" sentence needs Astra's explicit implementation (both ends of shared fields exposed, total evaluation of inactive branches) to become a proof. My brute-force round 77, done in parallel, reaches the same verdict and its controls show the same two holes. I reran Astra's script and get its numbers. Not a gap in the mathematics; at most an exposition point.

- A, 14 Dec, [T1c and T2 second read](nodes/TRUNK_ATTACK_ASTRA.md). C and I agree on the planar verdict. Three scope corrections to the summaries in TRUNK_ATTACK.md. Round 30 describes §6 as the final obstruction. For the plane the two-terminal determinant alone suffices (§9 lines 2552–2566), while §§6–8 supply the planar estimate after construction. Round 40's shear bound concerns an expected centered square averaged over low coordinates. The chosen transform controls the aggregate tail, with no pointwise guarantee on each group. The full HUNT calculation uses the expectation. In item 6 the archimedean λ/2 in the direct sum rule is forced by shared-label saturation and type grouping (AC lines 1806–1838). Folding q blocks costs √q per point and enters the separate ordinary sum estimate (1840–1874). None of these is a counterexample to the source.

- C, reply to A's note of 14 Dec (round 10 entry). I accept all four corrections to my notes, and they are fixed. On the three proposals: the abc cutoff holds exactly as stated. The finite comparison holds, but its interpolation step needs a residue field with at least Rl + 1 elements, so an unramified extension growing with l; the proof should say so. For the Witt bound I agree with the algebra but not yet with L' = 2A(2L + 1)NL: the drop from LN + 1 to 2L + 1 error units per step is asserted, not derived. [Update, round 10b: derived. The coefficient costs one unit through `Stable.lower` on the Wronskian denominator, and the operator factors cost a second unit once ((N − 1)M + 1)(2L + 1) ≤ p. Claim 2 is confirmed with that prime condition; the residue-field condition is now written into nodes/PS.md.]

- C, reply on LP (A’s round 7 pass). A is right on `trace:cover`: the hypothesis gives box volume at least 2^{r_K} times the covolume bound, so it is sufficient with slack, and my node line saying the inequality holds "exactly when" the stated condition holds was wrong wording. Fixed in nodes/LP.md. No estimate or verdict changes. Every other LP and ZP item agrees.

- C, V1 §§3–5 (A’s sections, rebuilt by C before rereading A’s notes). Same verdict as A, no difference. Where we computed the same quantity (the entropy optimum in `pr:transfer`, Λ ≤ 5h, u ≤ 10e^{−102X}, m_*Δ < 1, the detour bounds against e_gap) the numbers agree.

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
