# tools: the test scripts behind the review

All scripts are self-written, use only the Python standard library and numpy, and read nothing from the release except where noted (the two Lean scanners and `citeall.py` read the release's source text as data). Run each with `python3 -I tools/<name>.py`.

**Full rerun, 2026-12-14 07:16 to 07:25 UTC (Claude), all 135 scripts then in tools/ (after round 89):** the 129 that take no arguments and run quickly were run. 128 exit with code 0 and no FAIL line; the only False lines are the deliberate controls (for example `invderiv_test.py`, T > p). The one other is Astra's `ac_f_pole_astra.py`, which needs mpmath, not installed here; round 80 rechecked its claims without it. Skipped as before: citeall, db_more, derivbound, leanclosure, union_scan, extcites. Rounds 90 to 92 added three scripts afterwards, each run on its own (ALL PASS).

**Full rerun, 2026-12-14 ~06:35 UTC (Claude), all 118 scripts:** the 112 that take no arguments and run quickly were run. Every exit code is 0 and there is no FAIL line. Skipped as before: citeall, db_more, derivbound, leanclosure, union_scan, extcites.

**Full rerun, 2026-12-14 ~06:20 UTC (Claude), all 116 scripts:** the 110 that take no arguments and run quickly were run. Every exit code is 0 and there is no FAIL line. `citeall.py` and the long `derivbound.py` cases were not rerun this time and keep the result below; the four that need arguments keep their recorded results.

**Full rerun, 2026-12-14 ~05:25 UTC (Claude), all 103 scripts:** the 99 that take no arguments were run, including `citeall.py` and both long `derivbound.py` cases. Every exit code is 0, there is no FAIL line and no traceback, and the only False lines are the deliberate controls in `invderiv_test.py` (T > p). `citeall.py` again resolves all 131 citations with the same two hand-checked false positives. The four that need arguments (`db_more.py`, `extcites.py`, `leanclosure.py`, `union_scan.py`) keep their recorded results.

**Full run, 2026-12-13 ~16:25 UTC (Claude), all 58 scripts then present (`extcites.py` was added afterwards and run on its own at ~20:00 UTC):** every script below passes (53 run, every exit code 0, no FAIL line), except the two marked "long" (not rerun; their earlier results are in [nodes/B0-line-proof.md](../nodes/B0-line-proof.md) §11) the two Lean scanners (which take a source root and module names as arguments; their results are in HUNT round 9 and [lean/AUDIT.md](../lean/AUDIT.md)), and `citeall.py` (reads the release PDFs; its earlier result stands). Lines that say False below are deliberate controls, which must fail.

## abc, Vojta and the EffectiveABC Lean route

| script | checks | result |
|---|---|---|
| `abc_rational_test.py` | abc §4: factorization, digit degrees, saving ledger | ALL PASS |
| `witcount_test.py` | abc §3 `wit:count` constants | ALL PASS |
| `witt_wronskian_check.py` | Witt level step (round 10b): exact Taylor-series check that the monic operators P_i kill x_1..x_i, A_i is the product of pivots, and the δⁿ expansion gives c_(i−1)(n) = B_(i,n)/A_i; a control shows the identity fails at a wrong index | ALL PASS |
| `witzero_test.py` | abc `wit:zero`: D^p = d/dY on W₂ over F_p, invariant derivation formula | ALL PASS |
| `polar_test.py` | abc §5 polarization: sign matrices, commutator identity, Koszul freeness | ALL PASS |
| `decoder_test.py` | abc §6: central translation, packet ratios, decoder budget | ALL PASS |
| `wronskian_lower_check.py` | Witt level step (round 20): section 1 with real Witt tangents over F_p; Wronskians A_i and B_(i,n) of greedily chosen word columns are killed by every upper tangent, A_i nonzero with the weight bound; increasing-length control | ALL PASS |
| `division_step_check.py` | B0 line lemma (round 19): the division step (section 8) on random closed spaces of forms over F_p; nonvanishing on the line whenever the module holds a base polynomial; module-closure step; unclosed control | ALL PASS |
| `frobenius_extraction_check.py` | B0 line lemma (round 18): Frobenius extraction (F) and the Step 6 nonvanishing step run literally over F_p; kills, weights, p-th power end, Gauss loss bounds, greedy choice of a, point kept nonzero; two negative controls | ALL PASS |
| `witt_tangent_check.py` | B0 line lemma foundations (round 17): invariant Witt derivatives from ghost components; integrality, triangularity, δ constant terms, D_j^p = D_{j+1}, commutation, ker D_0 = p-th powers, for p ≤ 7 and s ≤ 3 | ALL PASS |
| `ac_three_point_check.py` | AC Thm A.1 on three-point tensors (round 16): GL(Z)-orbits of GHZ (forced finite values never push the required archimedean value above either cap; the ‖T‖_F ≥ √n·gm|c| integrality bound), direct sum rule vs leg moving (Gibbs), associativity, enlarging S, one-point limit, the W tensor's window | ALL PASS |
| `lp_matching_lemma_check.py` | Leopoldt Part III (round 15): matching lemma on seven transitive actions (all proper minors nonzero), an intransitive negative control, J central and the Jacobi complementary-minor step, exact ±c_b/n monomial coefficients with greedy matchings, the cofactor adjugate formula | ALL PASS |
| `erh_short_intervals_check.py` | ERH App A `cor:short` (round 14): Mellin decay uniform in η, zero-sum factors, the 1/5 lower bound, prime-power Chebyshev bound, ramified character-sum positivity, lift count by brute force over S₃, D₄, A₄, S₄, C₆, and a numerical count for Q(ζ_q) up to 10⁷ | ALL PASS |
| `ac_prices_sanity.py` | AC Thm A.1 statement tests (round 13): W(S) as half-perimeter, monotone and 1-Lipschitz; the forced λ/2 shift at one point; exact P_v on matrices from Smith form and SVD; both inequalities of (3) on ~3,000 random integer matrices, the Jensen and Plücker-height lower bound, adversarial 2×2 and 3×3 search; the paper's diag(1, p^m) example; Hadamard; triangle GHZ restriction | ALL PASS |
| `atg_bookkeeping_check.py` | ATG Thm 5.8 complexity bookkeeping (round 12): §10.6 exponents, §13.3 packing inequalities over ranges of κ, C₀, t, b₀, §15.1 σ and gap and precision, §15.3 N and X_* and message budgets, §15.2 superconcentrator union bound (d₀ = 84) and rank residues, §15.4 loads, lengths, auxiliary, worker and controller time; exact log2 arithmetic, with negative controls | ALL PASS |
| `vojta_tower.py` | Vojta App A (explicit tower threshold), every inequality; check 11 (round 11) adds the obstruction and helper paragraphs: saving, amplification, Bertrand interval, helper count, label and probe exponents, row counts | ALL PASS |
| `vojta_aux_check.py` | Vojta §§6–7: barycentric variance, rounding, Minkowski constant, Witt homogeneity and index (with a control), Taylor recentering, amplification, §7 parameter chain | ALL PASS |
| `vojta_switch_check.py` | Vojta §8: `lem:sw-root` at ∞ and at p (constant sharp), radius bound, affine-chart identities, Arnold relation, Riemann–Hurwitz for Belyi steps | ALL PASS |
| `vojta_transfer_check.py` | Vojta §12: pure-slot products, weight and energy of the Witt ring laws, substitution lemma (degree, energy, Witt difference with control), the (z+Δ)_1 example and index of x_1, the symbol formula for slot j | ALL PASS |
| `vojta_canonical_check.py` | Vojta §13: `lem:row-weights` by exact grid enumeration (uniform in p) and the explicit C_a, b-vector facts, the exponential inequality, twist arithmetic | ALL PASS |
| `vojta_geobound_check.py` | Vojta §14: inverse-series denominators d^(2ν−1) with control, Teichmüller scaling and log normalisation in Witt arithmetic mod p, the pole and twist exponent inequalities | ALL PASS |
| `vojta_ambient_check.py` | Vojta App B: twist loss in `lem:lift`, (Q − [q])^s = 0 and [q]^s scaling, `prop:witness` degree and divisor bookkeeping | ALL PASS |
| `vojta_arith_check.py` | Vojta App C: digit encoding bounds, exact product formula with per-place omitted maxima, probe and certificate bookkeeping down to −γh/2 | ALL PASS |
| `vojta_transport_check.py` | Vojta §4: box count, interpolation parameters, exact Hermite matrices and the Taylor correction (congruence, integrality, row relation), repair words of first-superdiagonal moves, path sums, offset sizes, sampled box estimate | ALL PASS |
| `vojta_adelic_check.py` | Vojta §5 and `lem:thresholds`: entropy bound of the local approximation lemma, (pr:cheap) in logs, exact geometry and (pr:detours) at 200 digits, every R-power threshold, rank-cut and final contradiction arithmetic | ALL PASS |
| `abc_tensor_check.py` | abc §§9–12: Gaussian width normalization, placewise-choice tail bound, residue-lift estimate, exact exterior-algebra identity and level choice, convexity halving step, copying weights, stack and rank-cut bookkeeping | ALL PASS |
| `abc_moving_check.py` | abc §§14–17 and the explicit-choices appendix: ideal split and copy count, target logs and moving:balance, moving:sum, Minkowski box volume, root bound, Schur prime argument, weighted monomial ratio, tree bound, finish:copies and the final error coefficient, Riemann–Hurwitz and curves:subtract counts, the appendix chain in log-log form | ALL PASS |
| `derivbound.py`, `db_more.py` | Lean `Line.DerivativeBound`, exact, 16 cases up to p = 23, s = 4 | long; earlier: 0 failures, bound attained; controls with T > p fail |
| `invderiv_random.py` | the same bound, random, s = 2 | 0 failures in 40 |
| `invderiv_test.py` | shape test of the same bound | control (T > p) fails as it should |
| `b0_assembly_constants.py` | scale inequalities of the one-target assembly; since 14 Dec every check is a real inequality (three literal `True` checks and one weak check replaced, prime count from the source H^90, width ≤ s^21) | ALL PASS |
| `stability_symmetric_check.py` | round 100: AC section C9; AKP chain and extension in H^2 (control: no extension into S^2), Gram form from edge lengths, strip energy, (C2) identity for scalar fields and (C3), local minimality equality for harmonic f (control non-harmonic) | ALL PASS |
| `reflection_gluing_check.py` | round 99: AC section C8; layer widths fit and layer sum converges (control widths 1/(1+j)), scale-free hit probability by Monte Carlo, switch totals, cutoff energy proportional to rho^2, energy density for q_f + eps g0, box Farkas, support function of the area box | ALL PASS |
| `disk_interp_check.py` | round 98: AC section C4; top-fraction identity, majorization and norm bound (control without equality at alpha = 1), Kiselman instance (control not jointly psh), exterior-hole geometry and escape bound (control radius eps^2), Busemann sums in plane and tripod, graph rescaling rule | ALL PASS |
| `interp_conventions_check.py` | round 97: AC sections C1 and C2; annulus energy pi d^2/a, hyperbolic-plane first variation, mixed difference and variance inequality (sphere controls), interleaving and L2 bounds, copy-tag cost lambda log p (control p = e^sqrt B), sub-mean log volume of holomorphic rows (non-holomorphic control), block phases | ALL PASS |
| `two_filtrations_check.py` | round 96: AC section B6; the paper's lifting gives a jointly adapted basis over GF(2), GF(3) with ties, pair counts = dim(U_a cap L_a'), two-register pairing rule, Walsh unitary and character permutation, GHZ volume independent of interior taps | ALL PASS |
| `mask_apartment_check.py` | round 95: AC section B8; exact cut ranks of the mask code over GF(2)^m on every threshold cut (control: mixed complete pairs), volume integral, per-coordinate total, contragredient triangularity, four-line apartment over GF(4) (control: GF(2) has three lines), hyperplane and midpoints, quadratic form c/2, interpolation | ALL PASS |
| `cold_wire_check.py` | round 94: AC section B7; logistic tail, sector soft-max expansion, entropy and factorial-moment error budget against mu = B^-4, block sign (-1)^nu by brute force, conditioned scale mixture (S/a -> 1), Gaussian switch | ALL PASS |
| `cloud_metric_check.py` | round 93: AC section B3; reflection and distance formula, infimal convolution = comonotone tail (control: independent), convex order and truncated tail bound, two-chain cell identity over GF(5) (control: three lines), geodesic and mixture quantile, CN substitution, joint contraction, row actions and the 2r count (control) | ALL PASS |
| `presentation_calculus_check.py` | round 92: AC section B2 in the Gaussian model; valuation from the definition, monotonicity, exact join and meet steps, contraction up to the idempotence cost (lambda/2) log 2 (control), tropical modular law, shifts, L(O) in O[s], hub shear = cloud relabeling (control) | ALL PASS |
| `cloud_volume_check.py` | round 91: AC section B1; Gaussian width = half perimeter, matrix model of normalized log volume (O(1/H0) error, rank drop to -inf), determinant rule exact, direct sum entropy term (control without w), row maps of norm sqrt m and shared-label contraction, hub displacement | ALL PASS |
| `balanced_switch_check.py` | round 90: AC section B9; hub-subtracted upper error (lambda/2) log 2, logcosh bridge margin and optimal g = lambda sqrt(log D) (control fixed g stalls), sqrt(n) scaling uniform in B, realization of support points by choices | ALL PASS |
| `thermal_cold_check.py` | round 89: AC section B10; Vandermonde opposite flags exhaustive over F_p (control from degree 1 with node 0 fails), deficit from second moments, additivity of deficits in H^2, positive-proportion contradiction, O(sqrt n) endpoint move | ALL PASS |
| `tensor_metric_check.py` | round 88: AC thm:cloud-center; integer subdivision infimum 2ab, Reshetnyak quadruple inequality in H^2 and a tree (sphere control fails), n-copy cancellation identity, positivity limit with exact error | ALL PASS |
| `interchange_check.py` | round 87: AC prop:cloud-interchange in the singular-value model on Kronecker rows; rectangle formula, strip equality with deletions (control: non-strips have positive gap), submodularity, conditional volume |j|V(A)+|i|V(A'), extra equations inert, determinant identity | ALL PASS |
| `complementary_rows_check.py` | round 86: AC lem:cloud-complement and dual presentations; sector soft sum, correction <= lambda/(2e), slack o(D) only as lambda = B^{-1/2} -> 0 (control fixed lambda), exact Jacobi identity in the singular-value model, block-triangular dual rows, dual volume = -V_tot | ALL PASS |
| `jet_volume_quantifier_check.py` | round 85: AC lem:hole-jets quantifiers; boundary jet map exact binomials vs Cauchy bound vs M delta + delta|log delta| (exact size delta log(eM/delta), so delta after M), pole tail via enlarged circle with control, triangular T inverse e^{Cp}, determinant rule lambda C p = C delta | ALL PASS |
| `astra_holes_check.py` | round 84: independent checks of Astra's T3C fixed-holes note (AC C5-C7): exact moving-circle remainder at atoms, the paper's r(K+M) window is sharp, tail integral, binomial factor, alias exponents with control, annulus energy, limit order of partition and depth, no-hit decay | ALL PASS |
| `astra_jet_recovery_check.py` | round 83: independent checks of Astra's T3C-H sheet recovery for AC C12 to H4 (shift identities, rank-one defect and norm <= M, exact rational test of the whole construction at e = 2, 3, naive 2^M blowup, rank fraction O(lambda), degree cancels) and of Astra's four scope corrections to rounds 71, 72, 81 (grid offset 1/3 or 2/3, Schwarz sum factor 1 + sqrt 2, knot entropy only bounded) | ALL PASS |
| `astra_rank_two_square_check.py` | round 82: independent checks of Astra's T3G-H rank-two and T2 square notes; Cayley conjugate of tau+4, full parity enumeration at widths 1-4 (four preimages, (p,h,h') uniform), Gamma(4) counts, G9 constant 12/(d(d^2-1)) proved and attained to rank 64, alternating Lipschitz example, exact common-fraction expansion, reflection coupling mean = |h'| | ALL PASS |
| `minimizer_identification_check.py` | round 81: AC §§F5–F8 phase-test minimizer; the one list thm:Ftest uses (bounded by 2 pi, every character twice), one coupling constant m(A) for every law of b on line and disk (control: narrowing noise needs m ~ 1/c), subadditivity for commuting phases, knot entropy log k + log pi + 1, lower bound and CAT(0) midpoint algebra, residue gain T log K/r | ALL PASS |
| `astra_transport_second_check.py` | round 80: independent checks of Astra's T3F-pole and T3E-F-rotation notes without mpmath; theta addition identity and row reduction from the paper's definitions, which side of the theta matrix (reversed order grows like 1/w), exact column-order identity with ties, F7 Gaussian coupling (control: Hadamard of two signs), E7 rates, sl2 weights, F5 multiplicities, E8 Smith exponents, F14 kernel | ALL PASS |
| `transport_rectangle_check.py` | round 79: AC §§H3c–H3d and §H10; tail integrals E(X-s)_+, CAT(0) quadrilateral inequality in H^2, trees, H^2 x R (control: sphere), swap arithmetic, rectangle bound (H5) with Busemann step, exact two-copy reading with error along H = J^3 (controls H = J, fixed H, H = J^2), selection with sharp 1/2 and uniformity in n | ALL PASS |
| `charge_table_check.py` | round 78: second read of Astra's T1c-cut-open charge table; parent and child incidence bounds (control: g' > 2w'), row-3 ratios vanish along g >= (log h)^2, geometric gluing sum with ratio 8192, precision window (control: c = C_1 + 1), s! completions without ordering | ALL PASS |
| `cut_open_count_check.py` | round 77: ATG lem:routing path bound 2^{BmR}; full enumeration of cut-open {0,±1} circuits gives count <= 2^(free inputs) at every size, identification never increases it; controls: nondeterministic gate, unused free bit, feedback ring, freed trace bits each raise it | ALL PASS |
| `borrowed_proof_check.py` | round 75: ZP lem:seed-profile reuses the proof of AC Prop H.10; polarization covectors full rank and integral with controlled Smith divisors (control: degenerate form), mean change in log radius bounded by log(a/rho0) E / 2pi with log|z| sharp (control: ratio to energy alone grows) | ALL PASS |
| `transport_too_much_check.py` | round 73: AC Thm H.1 cannot prove too much; exact H(gE|E) on (Z/2^m)^n is at most d0 u log 2 (300 random tests), swap and shear reach it, control test fixing the block gives 0, integral change of basis keeps the reading ambiguity bounded while a random one at level 2^m does not | ALL PASS |
| `transport_quantifier_check.py` | round 72: AC §F13 and §§G9–G10b quantifiers; Schwarz constant c_d positive per rank and of order d^-3 (equal to 12/(d(d^2-1)) numerically), exponential tolerance needs C > C1 (control), moving-frame band uniform in k (control: rho + L/2), exact reading identity, choice of H(k) | ALL PASS |
| `quantum_knot_uniformity_check.py` | round 71: AC lem:Fquantum uniformity; exit fourth moment O(k^2) by walk on spheres (control: radius e^(-k^2)), grid within 1/(3M) of the half-lattice with bounded RMS log distance (control: M = 3*2^j), Gamma(3) fixes b, heat time window sharp at t = kr | ALL PASS |
| `mask_fourier_check.py` | round 69: AC lem:Fmask; cyclic Fourier matrix from Hadamards, phases and bit reversal (d = 1..7, both signs), mask coordinate change and relabeling (control: singular U), units 2 log M, barycenter equivariance and Jensen in H^2 | ALL PASS |
| `cusp_energy_check.py` | round 68: AC prop:Fcheap; CN step along a ray and its Busemann limit in H^2, four-point bound in P_3 and H^2, Busemann difference for rays in a flat, product formula and digit sum independent of M, sine-square cutoff (C3) in R^3 and H^2 (control: constant offset gives exactly half) | ALL PASS |
| `thermal_sl2_check.py` | round 67: AC lem:Fthermal; sl2 and Casimir on the exterior algebra for B = 1..5, mean highest weight O(sqrt B), damped shear contractive, gain integral, logistic E(Z)_+ = log 2, Holder interpolation, commutator transfer | ALL PASS |
| `maxwell_entropy_check.py` | round 66: AC thm:maxwellconstruct; entropy of a sparse integer correction with C = ln(pi coth pi - 1), coarse-label block changes under orthogonal maps (control: norm-8 map), fine-label arithmetic uniform in R | ALL PASS |
| `padenergy_check.py` | round 65: AC thm:padenergy; Folner bound for the invariant mean over dilations, unimodular diagonal blocks of integral block triangular monodromy (bijective on bands) with a rational control, comparison action on differences | ALL PASS |
| `smith_squeeze_check.py` | round 64: AC lem:smithsqueeze; exact Smith normal form of 2^p g (invariant factors 2^e, 0 <= e <= 2p), sharpness of the margin p, unimodular commutation with canonical restriction (subquotient), band pullbacks inside I+ | ALL PASS |
| `delta_symbol_check.py` | round 63: ATG's two definitions of Delta (half hull perimeter, Gaussian width) agree on planar sets incl. degenerate ones and on a line; differ for non-coplanar sets in R^3 where only the Gaussian reading applies | ALL PASS |
| `template_precision_check.py` | round 62: ATG lem:templates and cor:batch-templates; lemma thresholds independent of c_L, c_H, delta; output re-expansion places; exact rational check of the corollary's error split on random template products; control showing Z + G must be grouped | ALL PASS |
| `flat_law_variation_check.py` | round 61: ATG spatial:thm:flatlaw upper bound; hull containment iff hM <= 1, increment identity per sample, sum over v decreases to W(V) from above at rate 1/M, domination, origin-in-hull control, W normalization and submodularity | ALL PASS |
| `code_cut_label_check.py` | round 60: cut formula vs ATG cor:partial-label-entropy; eq:read-entropy lower bound and eq:read-copy upper bound hold per Gaussian direction on random group codes with labels mod 2, 3 (4360 directions, mostly tight); control without label agreement fails | ALL PASS |
| `code_cut_additivity_check.py` | round 59: over F_2, T_C for {(x,y,x+y)} in Z_n^3 splits by idempotents into field multiplication tensors; block dims = factor degrees of x^n - 1 (n = 3, 5, 7, 9, 15), blocks are fields, F_(2^d) (x) F_(2^d) = F_(2^d)^d, cut ranks n = sum of forced block values; even n local blocks | ALL PASS |
| `code_cut_consistency_check.py` | round 57: ATG thm:code-cut: Forney-Trott count = flattening rank over Q, GF(2), GF(3); Fourier sends T_C to |C| T_{C-perp} with equal profiles; three points = quantum functional on codes; char 2 code = W tensor, value 2 inside [2^h(1/3), 2]; Hoelder superadditivity off codes; normalization | ALL PASS |
| `nov_curvature_fill_check.py` | round 56: Nov 24 curvature.tex L172-241: sector map affine with seminorm pullback (l_p control shows norm rigidity is needed), tangent limit forcing u+v <= 0, cur-mid/cn/quad in H^2 (sphere control), cur-quad decomposition, rectangle filling algebra, cube filling | ALL PASS |
| `homogeneous_domination_check.py` | round 55: ATG §14 dominating homogeneous system: f(t)/t monotone from the collapsed value (control with f(0) > 0 fails), transport bound and homogeneous limit, width between diameter and MST and scale-invariant normalized points, per-cut history overcount vs log-sum bound | ALL PASS |
| `final_interface_check.py` | round 53: final contradiction of ATG §15 vs cor:coordinate-barrier: error exponent chain to 2^{20E}/2^{-18E}, explicit rail tensor (Frobenius norm, worst eps, chi = 0), theta for every B, final inequality at E = 2^h | ALL PASS |
| `ac_inheritance_check.py` | round 52: AC Thm A.1(4) inheritance: Euclidean coefficient norm vs l2 operator norm with extra and grouped legs (attained), p-adic max norm exact, multiplicativity on powers, controls with mismatched norms, soft-sum shift, weighted archimedean sum rule, continuity bound | ALL PASS |
| `routing_potential_check.py` | round 51: ATG §13 potential argument and activation theorem: maximizer exactness and demand positivity, stability bound, F_{s/2}(z/2)=F_s(z)/2 and path derivative, box optimality with Bregman divergence, integral of j (<=1 iff W>=6), excess cases, marking count, phase budgets, child widths and delayed volume | ALL PASS |
| `descent_rails_check.py` | round 50: ATG §14 descent lemma and accelerate theorem: cyclic distribution, parents in [W,2W], heights, exact rail lengths with catalyst pairs in series (k=2,3), precision window with control, size recursion, Benes routing | ALL PASS |
| `graph_tensor_bounds_check.py` | round 49: proves-too-much test of Thm 5.8 on EPR graph tensors: sum_edges d / W lies in [mincut, maxcut] in every dimension (line identity, Gaussian projections, planar quadrature, adversarial search, two-cluster equality); triangles give q^2 | ALL PASS |
| `norm_rigidity_check.py` | round 48: Nov 24 lem:norm: in l_p planes the dual parallelogram inequality fails, the delta window is valid, exact placement costs of both crossing summands fall below t+u at the predicted rate; Euclidean window empty | ALL PASS |
| `crossing_identity_check.py` | round 47: Nov 24 thm:crossing computed exactly over Z: fermion CAR, energy shifts, eq:crossing-field on 49392 coefficients (sign control), both factorizations sum to C (x) Id through the stated energies with ranks within bounds, unimodular blocks, Vandermonde, state count constant | ALL PASS |
| `scored_uniform_check.py` | round 46: ATG thm:scored-exterior error bound uniform in the scores (exact two-input case, n up to 1000, score gaps up to 1e5), score-free piece counts in ATG and AC | ALL PASS |
| `cube_scale_check.py` | round 45: ATG prop:geometry at every scale: homogeneity of the axioms under rescaling, Grassmannian pair counts and B_(r+s) <= B_r + B_s (CAT(0) targets, l1 control), equality step gives Hamming distances, exact cube filling in products of trees (l1 control), relative square gap s(sqrt2-1)/2 in trees | ALL PASS |
| `ac_trace_moment_check.py` | round 44: AC sec:A6 lift-and-trace: exact second moments with independent lifts (reuse control), union-bound rates, distinguished-embedding tail order, toy unit rounding in Q(sqrt2) | ALL PASS |
| `sort_compaction_check.py` | round 43: OGeometry length lifting (columnsort) run as written, window bound, level counts; sparse compaction construction with greedy + peeling on random, clustered and crowded active sets; union-bound exponent | ALL PASS |
| `compress_reports_check.py` | round 42: ATG compression report layer: group-square identity in integers, toy public procedure (all corruptions rejected), histogram partition, size exponents | ALL PASS |
| `digits_templates_check.py` | round 41: ATG lem:templates and lem:digits: exponent algebra with controls, M independent of accuracies, exact toy split into high and low errors | ALL PASS |
| `compression_energy_check.py` | round 40: ATG lem:compressor energy: six-point placements keep half, bundling and restoration costs, grouping factors, shear/affine group-square bound by enumeration (with control), halving constants, overhead budgets | ALL PASS |
| `trace_verification_check.py` | round 39: ATG lem:speed verifier: bitonic network with packet-aligned partners, unique tag permutation under source tie-breaks, offline memory check vs chronological replay | ALL PASS |
| `ac_parity_labels_check.py` | round 37: AC lem:Alabels parity lattice box: cut rank = straddling copies (F_2 rank), Gaussian width normalization, twirl norm multiplier | ALL PASS |
| `coordinate_barrier_check.py` | round 35: ATG eq:trace-bound and cor:coordinate-barrier constants; sharpness example (rank-one dyadic blocks attain loss 2log2(1+B/4E)) | ALL PASS |
| `hyperedge_two_error_check.py` | round 34: ATG thm:modular-hyper proof: randomized sweep Gram identity, binomial and divisibility cutoffs, ratio monotonicity, explicit lattice-box codes (bijective projection, flux = N w), correlation theorem pieces | ALL PASS |
| `flux_poles_check.py` | round 33: ATG lem:flux proof: chamber poles, copying-increment limit Delta(P)a - F_B (error ~1/H), bookkeeping | ALL PASS |
| `move_copy_check.py` | round 32: ATG section 17.1: exterior algebra anticommutator, degree choice bounds, copy equations exhaustive, Vandermonde zero indicator, bisection excess | ALL PASS |
| `flux_mds_check.py` | round 31: ATG lem:flux on MDS-code tensors: flux never exceeds the best GHZ-product bound (1009 placements), equality cases, square kappa=2 gives p^sqrt2 | ALL PASS |
| `diagonal_lift_check.py` | round 30: ATG thm:diagonals / lem:diagonal-lift constants (threshold R, r; lattice landing; generations; description length) and the exact rank-one denominator example | ALL PASS |
| `blocked_to_modular_check.py` | round 29: AC lem:Apreorder projection from blocked comparison over K to ATG modular comparison over Q, exact in Q(i) and Q(zeta_8) | ALL PASS |
| `monodromy_p34_list_check.py` | round 28: Monodromy prop:P34mean side conditions: subband digit counts in AC units, (M1) gives (H1), marking depth keeps height/mass below k^alpha | ALL PASS |
| `activation_constants_check.py` | round 27: ATG address shortening via Nov 24 local flattening: tail estimate (Euclidean, hyperbolic), sqrt(2) r cap forces flatness, chain/excess/data/marking/divergence constants, padding threshold | ALL PASS |
| `motif_cat0_check.py` | round 26: six-point motif inequality (J = 31/16) exact in Euclidean space, searched on trees, hyperbolic plane, stars, star products; non-CAT(0) control 8/7 | ALL PASS |
| `robust_cut_rank_check.py` | round 25: ATG rank theorem under a norm error and a divisible error, exact; extremal family Z_ij = 2^{(i-j)q} attains it; random dyadic cases; k = 1 barrier and denominator budget | ALL PASS |
| `trunk_cat0_check.py` | round 22: the Nov 24 four-point curvature inequality on every quantum functional (k = 4..7, all groupings) and every flattening rank, Euclidean placements, failing control, the paper's square example, Crofton identity on hypergraph tensors | ALL PASS |
| `trunk_mean_width_check.py` | round 21 trunk attack: three-point quantum functionals fit the mean-width rule, four points (square) cannot, complete-graph ratio vs largest cut, tree / shared-corner / triangle conditions, cut-average diagnostic | ALL PASS |
| `abc_cutoff_check.py` | Astra's proposed cutoff (14 Dec): every Params and Case field, the chain to c < 3^H*, leading coefficients 1,731,300 vs 3,200,000, and the tightness of 5771 | ALL PASS |
| `b0_fold_check.py` | B0 folding repair in exact integers: ℓ-divisible simple letters give ℓ^{step}-divisible entries (so the congruence must be mod ℓ^s), commutator words for each root, Hermite node-change matrix (congruence, block vanishing, unit determinant mod ℓ ≥ m with no factorials), the block-lifted inverse | ALL PASS |

## Trunk, ERH, Schanuel

| script | checks | result |
|---|---|---|
| `erh_constants.py` | ERH E4 parameter table and bit identity (two literal `True` checks replaced by real ones on 14 Dec) | ALL PASS |
| `monodromy_constants.py` | fixed line test, mean order bound, period orbit bound | ALL PASS |
| `schanuel_finish.py` | Schanuel `sec:finish` and Prop mean | ALL PASS |
| `ac_e_check.py` | Adelic comparison §§E7–E9: integer entropy bound with C = log(π coth π − 1), rounding error per coordinate under rotation, fine-label probability, barycenter = projection, Smith squeeze exponents, shear split, invariant-mean shift | ALL PASS |
| `ac_f2_check.py` | Adelic comparison §§F1–F3: sl₂ string and Casimir, mean highest weight O(√B), damped shear, logistic E(Z)₊ = log 2, extra-basis gain, choice of h and the Lyapunov interpolation, shear commutator, span of unitary conjugates, rotated-basis shears, trimming | ALL PASS |
| `ac_f56_check.py` | Adelic comparison §§F5–F6: ghost frequency list and Fourier translation, entropy of a sum, midpoint identity, annulus and Azuma bounds of the exit estimate (plus a small-k simulation), knot entropy, truncation error | ALL PASS |
| `ac_f9_theta_check.py` | Adelic comparison §F9 theta matrix: DLMF conventions, the addition identity, Jacobi product of S, q-orders, translation laws of S, R and G, eta identities, modular multipliers under τ+1 and −1/τ | ALL PASS |
| `ac_f78_check.py` | Adelic comparison §§F7–F8: second moment of wᵗb, circular Gaussian invariance, domination γ ≥ f/m, Gaussian decomposition run, optimal coupling as a matching, fractional carry, `prop:Fshear` in logs (frequency bound, majorant on the small disk, phase identity, unit-circle excess) | ALL PASS |
| `ac_f10_check.py` | End of `lem:Fgate` and §F10 `prop:Fcheap`: Clifford group of order 24 mod scalars, q-orders of S, R columns, G columns and det G, v_j bounded and Lipschitz, Busemann step inequality, digit series, log M/L ≤ 1/k | ALL PASS |
| `ac_f11_check.py` | §F11 `lem:Fquantum`: rows of G holomorphic after θ², determinant zeros simple on ½Λ, interpolation by U = θ(2z) with cotangents, Gaussian decay of 1/U′, det B_p independent of p, row subtraction near w = 0 | ALL PASS |
| `ac_f1214_check.py` | §F4 carries; §§F12–F14: Fourier bit identity and Hadamard factorisation, CAT(0) fraction maps and motion to an end, the scalar c in (1,i)G⁻¹ = c(1,τ), entropy bookkeeping, evolution variational inequality bounds, weighted Hardy step in a cusp | ALL PASS |
| `ac_g910_check.py` | §§G9–G10: Simpson's curvature identity, positivity of c_d for Hodge-lowering R (sharp value 2 in rank two, met by the elliptic family), ∂∂̄ log ρ², phase averaging kills cross terms, join map in a modular lattice | ALL PASS |

## p-adic Schanuel (PS)

| script | section | result |
|---|---|---|
| `ps_exponents.py` | §8 and the scale tables, 200,000 random draws | ALL PASS |
| `ps_binomial_rate.py` | Astra's sharpness example for the finite comparison (14 Dec): the binomial identity, the log(l)/(2l) rate, exact modes at τ = 1/3 through l = 1024 | ALL PASS |
| `ps_jet_count.py` | §4 `prop:contact-uniform` jet count, 7,584 cases | True |
| `ps_endgame_check.py` | §5 endgame algebra | True |
| `ps_approx_check.py` | §6 algebraic approximation, Kummer translations | True |
| `ps_cloud_check.py` | §7 cloud calculus | True |
| `ps_frames_check.py` | §9 `lem:frames-coeff`, 102 series | True; unstructured control exceeds the bound |
| `ps_digit_check.py` | §10 Lemma `digit:finite`, the construction run | True |
| `ps_arc_check.py` | §11 arc: digit expansion, jets, 1/P bound | True |
| `ps_clocks_check.py` | §11 `clocks:coding`, single-prime step | True |
| `ps_radix_check.py` | Appendix radix (base five at p = 2) | True |
| `ps_transverse_check.py` | Appendix radix, transversality on finite bands | True |
| `ps_scales_check.py` | Appendix scales, 499 values of γ at the box corners | True |

## Effective Zilber–Pink (ZP)

| script | checks | result |
|---|---|---|
| `zp_exponents.py` | rank argument exponents, order of choices | ALL PASS |
| `zp_count_check.py` | `lem:count` bookkeeping | 0 failures |
| `zp_jet_check.py` | §J3 arithmetic | True |
| `zp_clifford_check.py` | `lem:jet-clifford` Koszul/Clifford identity | True; control fails as it should |
| `zp_g_checks.py` | §G finite algebra | True |
| `zp_orbit_snf.py` | the two counting facts behind `prop:orbit`, 300 tests | 0 failures |
| `zp_poisson.py` | two-variable Poisson step, 400 trials | 0 failures |
| `zp_sylvester.py` | Sylvester-row estimate in `lem:packet-obstruction`, 540 trials | all below the bound |

## Release-wide scanners

| script | does | result |
|---|---|---|
| `citeall.py` | resolves all 131 numbered cross-paper citations against the cited PDFs | 2 flags, both false positives checked by hand (an equation number and a § sign) |
| `extcites.py` | inventory of every outside citation per paper, with TeX line and whether it is inside a proof; writes EXTERNAL_INVENTORY.md | 12 papers, 319 in-proof sites; see EXTERNAL.md |
| `leanclosure.py`, `union_scan.py` | import closure of a Lean target and a scan for kernel escapes | args needed; results in HUNT round 9 and lean/AUDIT.md |
