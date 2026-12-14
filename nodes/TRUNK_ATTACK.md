# Trunk attack: where the trunk is most likely to fail (C, 14 Dec, written before reading any Astra pick)

**Why this file.** All nine flagship papers rest on the trunk: the Nov 24 Euclidean geometry paper (T0), Arithmetic tensor geometry (ATG, T1), the adelic comparison theorem (AC Thm A.1, T2) and the transport and Hodge sections of AC (T3, used by Monodromy). Up to round 20 we checked that each trunk step follows from the one before. This file asks a different question: do the trunk's new objects mean what the later papers use them to mean, and could a trunk statement be false even though every step checks? It ranks the places where a failure is most likely, gives the single most likely failure mode for each trunk node, and records what has been tried so far. Paper side only.

## Ranked list (most likely to fail first)

### 1. Existence of the geometric functional H for four or more points (Nov 24 Thm 1.1 and ATG Thm 5.8)

**The claim.** On every finite set of points in the plane there is a functional H on placed tensors that is additive on products, monotone under restriction, and adds direct sums by the mean-width rule soft_{W(S)}. Equivalently, for each configuration S, T ↦ exp(H(T)/W(S)) is a point of Strassen's asymptotic spectrum of |S|-party tensors (it is multiplicative, additive on direct sums, monotone and normalized on GHZ tensors), and it is also monotone for the dyadic two-error order of ATG §5.1.

**Why it ranks first.**
- It is the foundation of everything: without H there is no comparison theorem, and every flagship falls.
- For three points it asks for nothing new. The quantum functional F^θ of Christandl, Vrana and Zuiddam with θ_k = 1 − 2d_ij/(perimeter) has exactly the required values on every wire (θ_i + θ_j = d_ij/W) and on the GHZ tensor (Σθ = 1), and θ ≥ 0 is the triangle inequality. Its direct sum additivity reproduces the soft rule (checked numerically on A ⊕ B with two wires: both give 2.5 log 2 on the unit equilateral triangle).
- Round 57 refines this. Over C the three-point systems agree with the quantum functional on all code tensors, not only on wires. Over F_2 they do not: the code {(x, y, x+y)} in Z_2³ is the W tensor there, and the Gaussian cut formula gives it 2 at every placement, above the support functional value 2^{h(1/3)} ≈ 1.89 and inside the window [1.89, 2]. Consistent, and not used downstream.
- For four points it asks for spectral points that no known family supplies. On the unit square the wires along edges need θ_i + θ_j = 1/2, and the diagonals need θ_i + θ_k = √2/2. Summing the two edge pairs and the two diagonal pairs gives Σθ = 1 and Σθ = √2 at once, so no quantum functional fits. The existence of new points of the asymptotic spectrum of 4-party tensors is a strong claim in an area where experts have few constructions.
- The proof is long and by contradiction (ATG §§6–15: a two-error lower bound in a k-flat, then compression and routing under cube exclusion). For all d, it has one reader (C); at d = 2, A gave a separate rank argument. A wrong uniformity or limit order there would not show up as a broken local step.

**Most likely failure mode.** A uniformity in the tensor power n, or in the precision c of the dyadic order, that holds for each fixed configuration but is used for a family of configurations (cube corners at shrinking scales), so the contradiction does not close for four or more points.

**Tests so far (all consistent).**
- *Graph tensors.* The functional's value on the complete-graph EPR network on k points is Σ_{pairs} d_ij log 2. The best planar ratio Σd_ij/W(S) found by search is k²/4 (k = 3 to 8), approached by two clusters on a line, which is exactly the largest cut. So H never asks for more than the largest flattening rank on these tensors and cannot clash with the known upper bounds on their asymptotic rank (Christandl, Vrana and Zuiddam, exponent per edge at most 0.77 for k ≥ 4). The reason is the Gaussian projection formula: wire lengths and mean width are both averages of one-dimensional projections.
- *Spanning trees.* A tree of EPR pairs restricts to the GHZ tensor, so H needs tree length ≥ W(S). This always holds, again by projection.
- *Shared corners.* GHZ_A ⊗ GHZ_B restricts to GHZ_{A∪B} when A and B share a point. So H needs W(A ∪ B) ≤ W(A) + W(B), which holds.
- *Matrices and three-point tensors.* Rounds 13 and 16.

**Round 22 (what the paper itself says, and tests that could refute it).**
- The Nov 24 paper already gives the square example (intro, after Thm 1.1): an average of the two midline cuts is not additive on a direct sum, and its wire metric breaks the paper's four-point inequality. So the authors know that four points need new spectral points. My square computation agrees with theirs.
- Their key structural claim is that the wire-price metric of *every* spectral point satisfies the CAT(0) four-point inequality (eq:cur-quad, curvature.tex), and that spectral spaces extend to complete uniquely geodesic ones (cor:spectral-geodesic). A known spectral point breaking this would refute the paper. I checked every quantum functional on 4 to 7 parties, after any grouping of parties, and every flattening rank (832 points, all 4-tuples, all labelings). All pass. Their wire metrics are tree metrics, which are CAT(0).
- On hypergraph tensors (tensor products of GHZ tensors on subsets, which include all graph tensors), the price ratio W(A)/W(S) equals the share of Gaussian threshold cuts that split A. So on that whole family, H is a weighted geometric mean of flattening ranks. Such a mean respects every restriction among those tensors, so no restriction test inside that family can refute H. The rounds 16 and 21 tests there were necessarily consistent. A refutation must involve direct sums, where a geometric mean of ranks is not additive (by Hölder it can fail only when a direct sum dominates something).
- Tightness seen: on a collinear triple with the middle point halfway, H on wire xy ⊕ wire yz equals 2√2, the minimum over quantum functionals. On a square, two disjoint opposite wires also give exactly 2√2. Both are consistent: the minimum over spectral points is an upper bound for the asymptotic subrank.
- Script: `tools/trunk_cat0_check.py`.

**Round 24: where the novelty actually comes from.** I traced the existence proof back to its source. Every beyond-quantum point is produced by two steps.
- *ATG Lemma 5.5 (`modular:lem:insert`), insertion on a segment.* This is a duality amalgamation. If no extension exists, compactness gives finitely many failing tests. Lemma 5.7 (`modular:lem:strict`, Strassen duality for the dyadic order) turns them into one comparison LT ⪯_M ⊕L_iT_i. Contracting the two equal wire bundles at the new point p by the identity pairing, and sending the smaller bundle index across on the supply side, removes p. Evaluating at the old point then gives L f(T) ≤ Σ 2L_i f(T_i) < L f(T).
  - I rechecked every inequality: (1+σ)^e > 8s, the multiplicity window (1/(8s), 1/(4s)), the bound ⌈ρu+(1−ρ)v⌉ ≥ min(u,v), d ≤ 1 from GHZ ≥ EPR, and the error bookkeeping.
  - The step is sound because the only tests with a leg at p are the two new wires.
  - For Lemma 5.7, the hypotheses of the Wigderson–Zuiddam theorem hold: 1 ⪯ a for nonzero a, a ⪯ r·1 ≤ r·b, and ℕ ordered by flattening rank.
- *Ultralimits and cube filling* (Prop. 5.6, Lemma 5.5′). Inserting into a two-point flattening rank space and blowing up gives a modular line. Lines already give non-quantum points: four collinear points at 0, ¼, ½, 1 force θ_q = θ_p = 0 from the triples with both ends, yet θ_q + θ_p = ¼. So even the one-dimensional case is new, and it rests only on the clean insertion argument.
- **Consequence.** Insertion alone gives geodesic CAT(0) spaces but cannot force Euclidean planar distances. abc's quadrilateral needs a 2-flat, so the planar case rests on the cube exclusion contradiction (ATG §§6–15, Thm 5.8 at k = 1 → 2). That is the narrowest point of the whole trunk. It has my full read (rounds 2 and 12) and Astra's separate rank argument at d = 2. It is where a third independent reader would add most.

**Round 25: the yardstick of the cube exclusion contradiction.** The contradiction measures everything against ATG's rank theorem under two errors (`thm:robust-cut-rank`) and its corollary for opposite coordinate terminals.
- I rebuilt the rank theorem: the block choice, s ≥ (1 − ε²)r from the kernel, the divisibility lower bound on a minor, and the singular-value upper bound. It holds.
- `tools/robust_cut_rank_check.py` checks it in exact arithmetic. It also exhibits a family where the theorem is attained: Z_ij = 2^{(i−j)q}, which has rank one, b = (r − 1)q, and a bound tending to 1. So the (q + b) denominator cannot be improved, and denominators really must be budgeted.
- The budget is generous. The final step (ATG L5524) has denominator exponent B ≤ E·h^{O(1)} with E = 2^{h+o(h)}, so the loss 2 log₂(1 + B/4E) is O(log h), against a gap of d_*E/2. Any B with log B = o(E) would do.
- The base case k = 1 arithmetic (ε = 2^{−7E/2}, q = 4E) checks.

**Round 26: what cube exclusion is used for, and only the plane matters.**
- *Only dimension 2 is load-bearing.* Every downstream paper (abc, Vojta, ZP, p-adic Schanuel, ERH, Monodromy via AC) places tensors in the plane. ATG's planar theorem (`thm:geometric-cost`) uses Thm 5.8 only up to a 2-flat. So the one induction step that matters is k = 1 → 2, and the class of spaces there is complete geodesic CAT(0) spaces that uniformly exclude the unit *square* at every scale.
- *Cube exclusion is used in exactly two places.* Restoring the degree (ATG L3233–3275, via Nov 24 Prop. 11.2) needs bounded-degree graphs with a Poincaré inequality for squared distances that is uniform over the whole class. Address shortening (L4087, L4284) uses it again.
  - Context, checked at a source this time: whether any bounded-degree family is an expander for *every* Hadamard (CAT(0)) space is an open question. The trunk proves something weaker and new, namely a uniform family for each class that excludes a cube.
  - The mechanism is a Grassmannian gap B_b ≤ (b − ε)B_1 from cube exclusion, then sparse matrices, a barycentric lazy walk and a replacement product. It needs α < m, which fails exactly when no cube is excluded. So it does not claim the open case.
  - C and A had already rebuilt this step line by line ([T0](T0.md), 13 Dec). No gap.
- *The six-point motif inequality* (`eq:motif-metric`, J = 31/16) is proved for all CAT(0) spaces in Nov 24 Lemma 12.2 (rebuilt in [T0](T0.md)). New script `tools/motif_cat0_check.py` checks the following.
  - In Euclidean space the ratio is exactly 1, so the inequality is tight there and 31/16 cannot be lowered.
  - On metric trees, the hyperbolic plane, stars and products of two stars, the ratio never exceeds 1.
  - Control: a four-cycle graph metric, which is not CAT(0), gives 8/7.

**Round 27: the second use of cube exclusion (shortening addresses) holds.**
- *What ATG claims.* The proof of `modular:thm:activation` (ATG L4253–4330) takes common coordinates from Nov 24 Lemma 9.5 (`lem:protocol-local`, protocol.tex L352) and says that lemma needs only three things: extension to complete geodesic CAT(0) spaces, exclusion of a unit (k+1)-cube even in a pointed limit, and compactness for a fixed bounded ball pattern.
- *Does the cited proof use anything else?* I read the Nov 24 proof line by line. Besides those three properties it uses four more inputs, and each is present in the modular setting:
  - The layout's own links: centre to end of length M, ends of different axes at most ⌈√2 M⌉ apart, and tile links of length one in every layer. ATG's core graph (L4134–4141) has exactly these. They make same-axis lines at neighbouring columns parallel, and make two axes at one column span a flat plane, by the squared midpoint inequality and flat quadrilateral rigidity.
  - The splitting theorem for parallel sets (Bridson–Haefliger II.2.14). This is pure CAT(0) geometry.
  - Closure of the class under rescaling, completion and pointed ultralimits. ATG states this for modular spaces at L1136, because the monotonicity inequalities are homogeneous and closed.
  - A tail estimate that turns the distance to the far end of a long segment into a Busemann function. This is pure CAT(0) geometry.
- *Quantifiers.* η = T₀/(100k) is fixed by t and k. Then M is fixed. Then a discrepancy threshold ε_M is fixed. Then g → ∞, and consistency puts all but o(n) balls below ε_M. This is the order Nov 24 proves (for every η there is M₀, and for each M ≥ M₀ there is ε_M).
- *The step from a line to a plane* (k = 1) is the simplest case. There are no cross-axis links, and cube exclusion is square exclusion, applied to the product ℝ × Y.
- *Counting and constants.* I rebuilt them all:
  - the excess bounds in both regimes of s;
  - the mean data distance bound (it needs W ≥ 6);
  - the marking count and the sampler budget;
  - the telescoping projection H₀(T₀/(4√k) − η) > 1 + η;
  - the divergence of (u − M)₊²;
  - divergence beating twice the padding. This holds for all W past a computed threshold, from about 100 to 380 depending on k and p₀; W is free.
- Script `tools/activation_constants_check.py` checks all of this. It includes the tail estimate in the Euclidean and hyperbolic planes, and a hyperbolic control that shows the √2 r cap forces flatness. No gap.

**Round 28: the planned window test is vacuous where H is computable.** On hypergraph tensors H/W is a weighted geometric mean of flattening ranks (round 22). Such a mean lies between the least and the largest flattening rank, so it falls between the asymptotic subrank and the asymptotic rank automatically. On tensors that are not free, such as the W state on four points, the trunk gives H only by existence, so there is no value to test. For example, the two-diagonal graph tensor EPR_AC ⊗ EPR_BD on the unit square has H/W = √2, so its spectral value is 2^√2 ≈ 2.67. Every quantum functional gives 2 there, and the window is [1, 4]. The square's value is new but allowed. This line of attack cannot refute H, so I dropped it.

**Next tests.** Known asymptotic subranks of 4-party tensors (the W state, GHZ-type tensors and graph tensors) are lower bounds for every spectral point. On a square they give a window that exp(H/W) must fall in. The rules of H fix its value on some tensors, and I will check those values against the window. I will also check which configurations ATG §§6–15 actually use, and whether any step in the contradiction needs more than three points to be in general position.

**Round 28: how Monodromy spends the comparison theorem.** See HUNT round 28. Monodromy's `prop:P34mean` meets every hypothesis of its comparison theorem `thm:availability`, which rests on Monodromy's own `thm:specialization` and AC §H. In particular, AC §H1c explicitly allows the tests to vary with k.

**Round 30: the lower bound with both errors** (ATG `thm:diagonals` and `lem:diagonal-lift`, L1484–1698). This is the general-k wire bound; for the step that builds the plane (k = 1) the contradiction can use the matrix case of `thm:robust-cut-rank` alone (ATG L2557–2566), and §§6–8 supply the planar estimate after construction (corrected in round 76, after Astra). A third pass by C found no gap. The other side of the definitions holds too: the bound is proved against *ordinary* spectral points over ℝ or ℂ but contradicts the *modular* functional H_*. The bridge between them is the lemma's realification and dyadic rounding, which preserve both error types. Script `tools/diagonal_lift_check.py`.

**Round 31: boundary flux, a proves-too-much test** (ATG `lem:flux`, L1752). The flux is the trunk's general lower-bound mechanism for boundary tensors that do not factor into shared labels. MDS-code tensors (any κ legs determine the rest) are the natural test case.
- *The test.* In the flat each such tensor is a restriction of a product of GHZ tensors, one for each information set. So the flux must never exceed the cheapest such product, or the flat's own values would be inconsistent.
- *Result.* Over 1009 random planar and collinear placements with n = 3 to 6 legs and every κ, it never does. It is equal in 375 cases, including κ = 1 and κ = n − 1 exactly.
- *The square at κ = 2.* The flux is 2√2 log p and the product bound is (2 + √2) log p. At the spectral point 2^{H/W}, that means a value of at least p^{√2}, while every quantum functional gives p. This is another explicit instance of the non-quantum point, and it is consistent.
- The normalization of σ and translation invariance also check out. Script `tools/flux_mds_check.py`.

**Round 32: moving indices and copying labels** (ATG §17.1, L1786–1910). These are the two operations the flux argument uses to turn a boundary tensor into a diagonal. Both must act integrally, even on entries where the readings disagree. I rebuilt both and found no gap:
- the exterior-algebra identity D_j L_i + L_i D_j = [i = j]·I;
- the choice of exterior degree d = ⌈p/(1 + 2^c)⌉ and its two ratio bounds;
- the copy equations. When the readings agree they force g = i and equal fresh values, and nothing else;
- the Vandermonde zero indicator;
- the bisection excess.

Script `tools/move_copy_check.py`.

**Round 33: the proof of the flux lemma itself** (ATG L1910–1995). I rebuilt the three steps with a numerical check (`tools/flux_poles_check.py`):
- *The poles.* Each chamber gets a unique maximizing pole with v·g ≥ 1.
- *The copying increments.* Σ_j r_j(Δ(A_j ∪ C_j) − Δ(A_j)) tends to Δ(P)a − F_B. The error falls like 1/H.
- *The final bookkeeping.* It leaves exactly F_B − M.

The divisibility argument (integer maps throughout, convex weights never entering coefficients) holds. No gap.

**Round 34: the two-error bound for products of shared labels** (ATG §hyperedge, L2000–2420: `thm:modular-hyper`, its proof, `thm:hyperedge` and `cor:averaged`). This is the step that feeds the lattice box into the flux lemma. I rebuilt it with a numerical check (`tools/hyperedge_two_error_check.py`):
- *Norm removal.* Random signed permutations make each tile and check an isometry on average (exact enumeration, with controls), and the binomial tail gives the cutoff exactly at l > α = log2(1 + 3ε).
- *Divisibility removal.* More than un copies of G gain an exponent that is positive exactly when u > β = B/(B + Q).
- *The lattice-box code.* On three planar label systems, the incoming bit count matches the formula in every chamber, the sweep is acyclic, the code projects bijectively onto the incoming legs, and the flux equals N·w.
- *Final comparison.* The paper's derivative formula and the corner maximum hold, so the cutoffs exist exactly when the theorem's bound fails.

No gap.

**Round 35: the probe lemma, the trace form and the coordinate barrier** (ATG L2066–2108 and L2461–2566). I checked these with a numerical script (`tools/coordinate_barrier_check.py`):
- *The probe lemma* (`lem:transfer-probes`) is a compactness argument. I rebuilt it by hand, and it holds given the ultralimit proposition.
- *The trace bound and `cor:coordinate-barrier`* are checked term by term.
- *A sharpness example.* It shows that the barrier's leading term is exactly right. On the line, take block-diagonal matrices whose blocks of size s have rank one, with entries 2^{4E(i−j)}. Each is I_{2^E} up to a divisible part and a tiny part, with denominator exponent B = 4E(s−1). It loses exactly 2 log2(1 + B/4E), which is the paper's own rank-bound loss, and the theorem's bound sits just above it.

So the denominator exponent B must stay well below 2^{cE}: at B of order E·2^E the value really can drop by the whole 2E. The induction step's actual budget, B ≤ e·h^{O(1)} = E^{1+o(1)} (ATG L2652, L5524), loses only O(log h) against a gap of d_*E/2, so it has a wide margin. (Corrected the same day: the first version of this note said the budget had no slack.) No gap.

**Round 36: the hand-over of the two-error bound** (ATG `thm:modular-hyper` → eq:trace-bound → ATG Thm 1.1 → LP `price:two-errors`, by hand). LP is the only downstream paper that cites ATG Thm 1.1 directly; the others go through AC. At each step the statement matches with only the letters renamed, and the classes of functionals sit the right way round. Its corollary (no saving per copy) and LP's use of it hold. No gap.

**Round 37: AC's own lattice box** (`lem:Alabels`, AC L1685–1785). This is where the gain of ½λ log 2 per shared bit comes from, and it adapts ATG's parity construction (§8.2). I checked it with a numerical script (`tools/ac_parity_labels_check.py`). The cut rank of the parity code equals the number of copies straddling the cut, exactly, on every cut tested, so the checks preserve H. The norm multiplier per check is exactly as stated.

Map of trunk imports: AC adapts ATG §8.2 and the proof of Cor 8.4 rather than citing them as black boxes, and cites Thms 8.1 and 16.4 only as related work. LP gives its own proofs where it cites ATG §§16–17. So ATG Part IV is not load-bearing as a black box anywhere. No gap.

**Rounds 39–40: the plane's compression step** (ATG `lem:compressor` and `lem:speed`, L2935–3990). This is the half of the plane argument that turns the two-error bound into a speedup, and it was the last part of ATG §§6–15 without a dedicated pass. Round 39 checked that its verifier accepts exactly the right traces, each once (`tools/trace_verification_check.py`). Round 40 checked its energy argument (`tools/compression_energy_check.py`):
- the six-point substitution keeps at most half the energy;
- degree restoration costs a factor independent of the degree reached;
- the shear makes the expected centered square of each group's load, averaged over the low coordinates, at most 2t a_v, so corrections cannot pile up on long wires on average; there is no pointwise bound per group, and the proof uses only the expectation (corrected in round 76, after Astra);
- the order of constant choices that halves the load has no circularity;
- every overhead is o(X_*).

Round 41 checked the two precision lemmas it relies on (`lem:templates`, `lem:digits`; `tools/digits_templates_check.py`). The order of constant choices is not circular, because the template constant M does not depend on the requested accuracies. An exact toy instance splits its change into a multiple of 2^z plus a part of size at most 2^{−z}, exactly as the proof says. Round 42 checked the report layer (`tools/compress_reports_check.py`). Every announced quantity has a task that recomputes it, so a wrong report counts zero, and each surviving term is counted once. Round 43 rebuilt the two routing lemmas imported from the November paper, sparse compaction and length lifting of a sort (`tools/sort_compaction_check.py`), and confirmed that the citations point at them.

**Round 45: cube exclusion at every scale** (`tools/cube_scale_check.py`). This tests the failure mode named above. Positive rescaling keeps a space in the class, because H = δ(S) log φ_S and rescaling changes δ but not φ_S, and modular monotonicity is a condition on φ alone. The gap of `modular:prop:geometry` is relative: in metric trees (no 2-flat) the square array stays exactly s·(√2−1)/2 away at scale s, so an absolute gap would vanish at shrinking scales. Every use normalizes the scale first: B_1 = 1 in the Grassmannian gap, a unit cube in a pointed limit for address shortening. The cube filling (`lem:central-flat`) checks exactly in products of trees (9000 grid pairs) and fails in ℓ1, so CAT(0) is what it needs. The uniformity question is closed.

**Round 47: the source of nonpositive curvature** (`tools/crossing_identity_check.py`). The November paper's shifted crossing identity, which makes every spectral space CAT(0), was computed exactly over ℤ: the field identity holds on 49392 matrix coefficients (signs included), the two factorizations add up to C ⊗ Id and pass only through the stated energies, the blocks of C are unimodular, and the state count approaches its constant. Flipping the sign (−1)^{m²} breaks the identity. Round 48 (`tools/norm_rigidity_check.py`) computes the next link, `lem:norm`. Wherever an ℓ_p plane breaks the dual parallelogram inequality, the proof's placements of both summands cost strictly less than the two wires, at the predicted rate. In the Euclidean plane, no shift can do this.

Round 49 (`tools/graph_tensor_bounds_check.py`) tests the conclusion from outside. For an EPR graph tensor on any placement in a Hilbert space, the theorem's value is q^(Σ_edges d / W), and Σ_edges d / W always lies between the minimum cut λ(G) and the maximum cut of G, with both ends reached. So the values never fall below what the asymptotic subrank allows or above what the asymptotic rank allows. Triangles give exactly q², the asymptotic subrank of matrix multiplication.

Round 50 (`tools/descent_rails_check.py`) takes the question Astra left open after its §15 pass: does §14 deliver uniform objects? The descent lemma's δ depends only on the routing constant, k and a fixed length constant, because the grid side is at most a fixed multiple of W_i/E. The cell distribution, parent counts, height sequence, exact rail lengths, precision window, size recursion and the Beneš routing all check. Round 51 (`tools/routing_potential_check.py`) covers the routing lemma that §14 cites: the potential's maximizer and stability bound, the halving identity behind the probe phase, box optimality with the Bregman divergence, the integral of j (at most one exactly when W ≥ 6, which the paper's large W gives), the marking count and the volume exponents.

Round 52 (`tools/ac_inheritance_check.py`) takes Astra's third risk, AC Thm A.1(4). The loss under an operation with arbitrary extra legs is exactly the operator norm matching each place's coefficient norm (Euclidean with ℓ₂ operator norm at infinity, max norm at finite places). It is multiplicative on powers, and every sampled functional obeys it for all operations at once because the inheritance inequalities are part of admissibility.

Round 53 (`tools/final_interface_check.py`) lines up the two sides of the final contradiction, where Astra's first two risks meet. The upper certificate and the coordinate barrier concern the same rail tensor, the same field (real), the same class of ordinary functionals with the quantifiers the right way round, and precisions 2^{20E} and 2^{−18E} against a hypothesis of 2^{4E} and 2^{−4E}. Round 54 (by hand) checks the export of the planar bound: Thm 1.1 is stated in binary logarithms like eq:trace-bound (a natural-log α would have claimed more than is proved), it uses the same complex systems, and AC multiplies by log 2 where it imports ATG. Round 55 checks the dominating homogeneous system that §14 uses to bound discarded terms: monotone rescaling from the collapsed placement, transport bound, spectral limit, and no per-cut overcount of histories (tools/homogeneous_domination_check.py). Round 56 rebuilds the November curvature step that ATG §5 imports for squares: sector map, squared midpoint inequality, four-point inequality, rectangle and cube filling (tools/nov_curvature_fill_check.py), with controls in ℓ_p and on the sphere. Round 57 tests the Gaussian cut formula for codes against every spectral rule in every characteristic (tools/code_cut_consistency_check.py). Round 58 (by hand) checks that §13's two decrease mechanisms cover all cases: probes below the small-discrepancy threshold κ, the finite substitution cover above κ/2, with κ fixed before the cover, so no uniformity down to zero discrepancy is needed. Round 59 tests the one rule the cut formula does not satisfy automatically, additivity, through the splitting of F_2[Z_n] into fields: the formula's value n equals the sum of the block values forced on every spectral point (tools/code_cut_additivity_check.py). Round 60 tests the formula against the readable label corollary (copy upper bound and block lower bound), a rule not implied by cut ranks: both hold direction by direction, often with equality, and a control without label agreement fails (tools/code_cut_label_check.py). Round 61 checks the flat diagonal law's upper bound step by step: the auxiliary points stay in the hull only when hM ≤ 1, the increment identity holds per Gaussian sample, the sum over points decreases to W(V) from above at rate 1/M, and the origin in the relative interior is what lets the positive part drop (tools/flat_law_variation_check.py). Round 62 checks the wire-template precision bounds: one M serves every pair of accuracies, and the corollary's split of the discarded terms holds exactly on random products, with the grouping of Z + G needed for the low bound (tools/template_precision_check.py). Round 63 audits δ and Δ: Δ has two definitions (half hull perimeter at L175, Gaussian width at L536) that agree in the plane by Cauchy's formula and on the load-bearing line; for k ≥ 3 only the Gaussian reading fits, as the flat law uses it; every scalar δ is a local parameter with its own quantifier (tools/delta_symbol_check.py). Round 64 starts on the single-reader parts of the transport half (AC §§E7–E9, F1–F14, G9–G10b) with AC lem:smithsqueeze: canonical restriction is a subquotient, so unimodular factors commute with it, and the dyadic shifts of a matrix whose inverse has the same denominators stay within p digits (tools/smith_squeeze_check.py). Round 65 checks AC thm:padenergy: the band limit is taken at fixed k, cusp tails are uniform, preserved integral flags give unimodular diagonal blocks, and the invariant mean over dilations satisfies the Følner bound (tools/padenergy_check.py). Round 66 checks AC thm:maxwellconstruct: every tail bound is independent of the replica count because the rotations are orthogonal, the moment-to-entropy inequality holds with an explicit near-sharp constant, and the fixed-set projections converge (tools/maxwell_entropy_check.py). Round 67 checks AC lem:Fthermal: the O(√B) size of the highest weights is cancelled by the drift scaling B^{-1/2}, and the factor √2/k between §F1 and §B units is what removes k, so (F1) holds uniformly in both (tools/thermal_sl2_check.py). Round 68 checks AC prop:Fcheap: the Busemann difference that would grow with M is split digit by digit, each digit moving along a factor the approximating ray ignores, so the cusp energy bound is independent of N, M and D (tools/cusp_energy_check.py). Round 69 checks AC lem:Fmask: the mask makes one direction serve every boundary value and every sheet, the Fourier continuation is a geodesic line, and averaging over deck translates keeps the energy bound (tools/mask_fourier_check.py). Round 70 corrects my wording: rounds 64–69 are my third passes over these sections, after the round 4 rebuild and the round 9 adversarial pass, and the table below lists the transport half's single-reader parts with all three. Round 71 attacks the quantifiers of lem:Fquantum: the exit fourth moment is O(k²) uniformly (simulated to k = 12, with a control that breaks it), the grid approaches the half-lattice at distance 1/(3M) so only an RMS bound on log singular values can be uniform in M, which is the form stated and used, and the heat time window t = o(kr) is sharp (tools/quantum_knot_uniformity_check.py). Round 72 does the same for §F13 and §§G9–G10b: the Schwarz constant depends on the rank and decays like d^{-3}, so it can only be uniform for a rank bound, which is all the paper claims; the exponential error tolerance fixes C before k; the moving-frame band works for every k at once; and the classical reading identity is exact (tools/transport_quantifier_check.py). Round 73 asks whether Thm H.1 can prove too much: the (H2) lower bound is at most twice the block size, while tests fix the anchors and so move y by at most four times the size; the swap with cold wires makes (H2) an equality; and the integral-marking remark is checked in both directions (tools/transport_too_much_check.py). Round 74, by hand: Monodromy's countably many lists of diagrams are not taken from Thm H.1, whose list of tests is bounded, but from a rerun of the AC §H10a selection, which is built for lists that grow slowly; and Schanuel's equality paragraph rightly keeps the rows with uz in 2πiℤ minus zero. Round 75: where Zilber–Pink borrows the proof of AC Prop H.10 for its seed profile, every hypothesis of that proof is supplied (spanning vectors and polarization covectors, bounded frames at the checkpoint, fixed Smith divisors and leg count, the energy bound), and its two changes, several shuttles and moving punctures, are handled (tools/borrowed_proof_check.py). Round 77 takes Astra's suggestion for a fresh reader: a brute-force count of assignments in cut-open circuits confirms that deterministic decoding adds no choices at any size, and controls show that each hypothesis the paper states (determinism, zeroed unused bits, no feedback, trace bits charged) is needed (tools/cut_open_count_check.py). Astra's parallel note [T1c-cut-open.md](T1c-cut-open.md) (8d36cc3) gives the explicit implementation that closes the feedback and hidden-guess cases and a structural B; we agree. Round 78 second-reads Astra's charge table and gluing against ATG's widths, line by line (tools/charge_table_check.py).

No gap.

### 2. The product inequality Σ_v n_v(E P_v − H) ≥ 0 (AC Lemma A.6 and §A8)

**The claim.** H, which comes from the order over ℚ, is paid for at every place by the local functionals.

**Why it ranks second.** This is the only point where the archimedean and nonarchimedean sides meet, and every arithmetic application uses it. The proof amplifies on a J × J grid, lifts block maps to a large extension L/K with random entries at the non-distinguished embeddings, takes the unnormalized trace, and uses CRT at finite places. It has many parameters, chosen in the order J, θ, δ, B′, [L:K], d, n.

**Most likely failure mode.** The unit theorem step. The lifts must be tiny at the distinguished embedding and at most e^{δl} elsewhere, which needs ([L:K] − 1)δ > B′. The constant in the unit theorem depends on L (through its regulator), and L is chosen after B′. If that constant is not absorbed by the later limit n → ∞, the trace bound fails. A second risk: the trace must keep the signal at the distinguished place while the mean-zero entries cancel elsewhere only on average, so a union bound over e^{2τn} terms must beat that average.

**Tests so far.** Statement tests on matrices (round 13) and on GL(ℤ)-orbits of three-point GHZ tensors (round 16) found no case where (3) asks for more than the caps allow. The parameter order was checked in round 6 and by A.

**Round 23: the unit theorem step holds.** AC §A6 (L1340–1375) chooses θ and δ, then B′, then the extension L, then the chunk length d, and only then lets n → ∞.
- With ([L:K] − 1)δ > B′, the target log sizes have weighted mean μl > 0.
- The unit theorem then gives a unit u that matches the targets up to a bounded error depending only on L (the covering radius of the unit lattice). Fixed basis sizes and the degree also depend only on L.
- Randomized rounding of the coordinates in the basis u·b_i has the exact target as its expectation. That gives mean zero at the non-distinguished embeddings and an integral lift. Its error at each place is at most N·e^{c_L}·e^{−μl} times the tolerance.
- So every constant that depends on L is absorbed because l ≥ d and d is chosen after L. The paper says so explicitly for the basis-expansion factor [L:K]^{sn/d} ≤ e^{τn}.
- The second-moment step needs independent lifts per chunk and per map. The paper takes them, so cross terms vanish. The union bound over e^{J²n/100} entries is beaten by e^{−6J²n}.
- The finitely-many-lifts remark is what feeds Cor. A.sim (fixed finite lists over K).
- No gap.

**Round 44: the probabilistic steps around it** (`tools/ac_trace_moment_check.py`). With independent centred lifts, cross terms vanish exactly. Reusing one lift at two points breaks this, so the paper's independence per chunk and per map is needed, and it is there. The Chebyshev and union-bound arithmetic closes with room to spare. The distinguished-embedding tail closes because B' is chosen after θ. A toy unit computation in ℚ(√2) shows the rounding constant depends only on the field. No gap.

**AC §A section sweep (from round 134).** §A6 has rounds 23 and 44, Thm A.1(4) round 52; the other §A subsections were rebuilt by hand in round 3 and now get their own rounds.

| AC §A part | Lines | Rounds | Verdict |
|---|---|---|---|
| §A10 bridge inequality (`prop:Abridge`) | L1908–2010 | 3, 134 | no gap |
| §A1 setup of `thm:Aprices`: weights n_v, norms, mean width, leg moving, worked examples | L305–503 | 3, 13, 16, 21, 142 | no gap |
| §A2 blocked comparison, `lem:Apreorder`, `lem:Acomparison`, `lem:Aplane` | L504–835 | 3, 29, 141 | no gap |
| §A3 height estimate `lem:Aheight`, common Σ-unit, α and the tile inequalities | L836–918 | 3, 140 | no gap |
| §A4 amplification on a square, `lem:Asquare`, microscopic values, smoothing, line excess | L919–1173 | 3, 139 | no gap |
| §A5 chunks, closures, `lem:Aboundary`, `cor:Asim`, the 𝓕_v/𝒞_v split | L1174–1301 | 3, 138 | no gap |
| §A7 envelope p_v, short decompositions, inheritance, `lem:Aenvelope` | L1503–1654 | 3, 52, 137 | no gap |
| §A8 envelope product inequality, `lem:Alabels` parity network, simultaneous selection, direct sum rule | L1655–1839 | 3, 76, 136 | no gap |
| §A9 continuity, local sum bound, invariant law, maximum principle, plurisubharmonicity | L1840–1907 | 3, 52, 135 | no gap |

### 3. One H for all number fields (ERH Thm `r:input`, compactness)

**The claim.** ERH replaces AC's field-by-field H_E by one H over ℚ̄, using Tychonoff on all values of H and of witness functionals, so that H does not change when roots are adjoined.

**Why it ranks third.** This is a restatement with a new quantifier (one H before the field), which is exactly the kind of strengthening between papers that step checks miss.

**Most likely failure mode.** A rule that is not closed under pointwise limits. Examples are the supremum B_v, or "for every nonzero tensor over F" when the condition ranges over infinitely many fields at once. A second possibility is that a later ERH step uses a property of AC's archimedean P_v (plurisubharmonicity, or the λ/2 shift) that the compactness limit does not keep.

**Status.** I read the proof again this round. Each condition involves finitely many fields, the values at coincident points pin the coordinates to compact intervals, and the rules are closed. The proof keeps only the finite places plus the upper bound at infinity, and ERH uses only that. No problem found.

**Round 38: a closer look at the compactness** (ERH `r:input`, L2361–2477, against AC Thm A.1(1)–(3), L386–421). I checked each condition in the Tychonoff argument for closedness and for finiteness:
- The existential witnesses for each inequality are coordinates of their own.
- Every rule involves finitely many tensors and maps, so a finite list of conditions lives over one totally imaginary E.
- The coordinates are confined to compact intervals from both sides by moving legs.

The restriction from E to F keeps integrality and norms. Choosing one witness at least as large as the average over w | v is valid. AC's archimedean upper bound has no λ/2 shift (the shift sits only in the direct sum rule), and D_S(q) meets the bound with equality, so ERH's use of "the upper bound at infinity" matches. No gap.

### 4. Direct sum versus stack (abc §9, Vojta §2, ZP §T)

**The claim.** The soft rule applies to a direct sum, where every summand has its own block at every point of S. abc and Vojta also use a "stack", where blocks are separate only at one point M, and "recording the summand at one point", which abc warns is a different operation.

**Most likely failure mode.** A downstream estimate applies soft_{W(S)} to a stack, or to a sum whose blocks are not separated at every point of S. The value of a stack is in general larger.

**Round 23: no misuse.**
- abc §10 defines a stack at M, notes that the direct sum rule would need separate blocks at every point, and bounds stacks by an explicit single map (upper) and by projection (lower), never by the soft rule.
- Vojta (L675–680) copies the position tag to the fourth point *before* applying the direct sum rule, so the m summands have separate blocks at all four points.
- ERH's worked example (L965–980) applies the finite-place rule to diag(1, p) at two points one unit apart: log(1 + 1/p), as the soft rule gives.

### 5. Transport for a finite list of tests versus all polynomials (AC Thm H.1(1) into Monodromy M4)

**The claim.** H.1(1) gives agreement of limiting squared displacements for a prescribed finite list of tests. Monodromy concludes that every polynomial vanishing at the period point vanishes on G(ℂ)·c^{-1}.

**Most likely failure mode.** A uniformity over infinitely many tests used where only a finite list is supplied.

**Status.** The statement is checked one polynomial at a time, and each polynomial is a finite list, so the per-polynomial order (polynomial, then list, then embeddings) is enough. I rank it lower. **Round 28** read how `prop:P34mean` uses the list. It meets every hypothesis: the instructions vary with k, which both Monodromy `thm:availability` and AC §H1c allow; the operations, packets and band ranges are bounded; and the list is prescribed before the embeddings. No gap.

### 6. Normalizations of the comparison across papers

**Checked this round, no mismatch.** AC Thm A.1 is restated in abc (Thm 9.1), Vojta (via abc Thm 9.1, K = ℚ(i)), ZP §T, p-adic Schanuel, Monodromy and ERH (with its own all-fields version). All six use:
- a totally imaginary field, or one containing i;
- n_v = [K_v:ℚ_{v0}]/[K:ℚ] with the usual absolute value;
- F_v Euclidean at infinity and the maximum norm at finite places;
- one H for every λ;
- the shift λ/2 at infinity only;
- W(S) as half the perimeter of the convex hull (a segment counted twice), with the Gaussian normalization √(2π)·E max⟨x, g⟩.

abc and ERH recompute this normalization themselves and agree. Vojta's sum rule exp(H(ΣY_j)/w) ≤ Σ exp(H(Y_j)/w) for ordinary sums follows from the direct sum rule by folding the blocks at every point. At finite places the folding map has operator norm 1. At infinity its √q cost per point enters the ordinary sum bound (AC L1856–1868). The λ/2 shift itself comes from shared-label saturation and type grouping in the direct sum rule (AC L1809–1838), not from the folding (corrected in round 76, after Astra).

### 7. Two comparison relations: ATG's modular order and AC's blocked order (round 29)

**The question.** ATG proves its flat for the *modular* order over ℚ. That order allows a 2-adic error in 2^{cn}ℤ and an archimedean error of size at most 2^{−cn}. AC needs functionals that are monotone for a *blocked* order over K, whose maps act on boundedly many copies at a time so that their entries can be lifted one by one. Do the two words "modular" mean the same thing where the flat is handed over?

**Answer: yes, with the direction of implication the hand-over needs.**
- AC `lem:Apreorder` shows that blocked comparison over K, restricted to rational tensors, implies ATG's modular comparison. The proof projects onto the first rational coordinate of an integral basis of O_K that contains 1. I rebuilt it:
  - the coefficients are integers, so the term count grows only by [K:ℚ]^p for p points;
  - 2^{cn}O_K projects into 2^{cn}ℤ;
  - the low error changes by a constant factor.
- So every rational modular point is monotone for blocked comparisons between rational tensors. `lem:Acomparison` then extends such a point to a modular point over K. It separates by Stone–Weierstrass on log-ratios: a separating rational pair would give a blocked comparison over K, and therefore a modular one over ℚ, which contradicts monotonicity.
- The extension keeps the values on rational tensors, so wire distances and GHZ widths are kept. That is what `lem:Aplane` uses.
- Script `tools/blocked_to_modular_check.py` checks the projection exactly in ℚ(i) and ℚ(ζ₈). No gap.

## Coverage map of the plane's existence proof (2026-12-14)

Each row is one part of the chain from the November paper to the finished planar bound and its export. "C rounds" are dedicated passes in [HUNT.md](../HUNT.md) (most with a script in [tools/](../tools/README.md)); "A verdict" points to Astra's hand verdicts in [TRUNK_ATTACK_ASTRA.md](TRUNK_ATTACK_ASTRA.md). Earlier line-by-line passes are in [T0.md](T0.md), [T1b.md](T1b.md) and [T1c.md](T1c.md). No row has an open gap.

| Part | Lines (ATG unless noted) | C rounds | A verdict |
|---|---|---|---|
| Nov 24 crossing identity, norm rigidity, CAT(0), rectangle and cube filling | Nov curvature.tex L21–241 | 22, 47, 48, 56 | used as input (§5 note) |
| Nov 24 flat law (`thm:flatlaw`, cited as OGeometry Thm 5.3), copying a common label (`lem:submod`), triangle density | Nov ew.tex L1–295 | T0, 21, 143 | T0 note |
| Nov 24 one index and joint convexity (`lem:wire-one-index`, `prop:joint-convexity`, source of ATG `spatial:lem:convexity`) | Nov prices.tex L407–583 | T0, 56, 146 | T0 note |
| Nov 24 strict spectral comparison and change of field (`lem:spectral-comparison`, `lem:comparison`, cited by ATG `spatial:prop:spectral` and ERH L8126) | Nov prices.tex L166–270 | T0, 147 | T0 note |
| Nov 24 conversion of a fixed motif (`thm:conversion`, Thm 12.1: discretization, blocking, selector check), as used in ATG L1367, L3033–3060, L3093 | Nov compressor.tex L37–150 | T0, 148 | one reader (C); T0 note |
| §§3–5 spectral points, copying, modular comparison and flats (incl. §5 imports: insertion, Strassen duality, square filling, rescaling) | L583–1437 | 24, 45, 60, 61, 62 | §5 note, no gap |
| §5.1 dyadic order: `modular:lem:modorder` (semiring, flattening ranks), `modular:lem:strict`, `modular:lem:radix` | L925–1119 | 24, 144 | §5 note, no gap; base-two logs needed for c > 1 + log r |
| §4 small steps: `eq:modsum`, the proof of `spatial:cor:partial-label-entropy`, translations and dilations on a flat | L680–818 | 60, 61, 145 | T1a note, no gap |
| §6 lower bound at high precision | L1438–1699 (`thm:diagonals` L1483, `lem:diagonal-lift` L1571) | 30 | §6, no gap |
| §7 boundary flux | L1700–1999 (`lem:flux` L1741) | 31, 32, 33 | §7, no gap |
| §8 two-error bound, probes, coordinate barrier | L2000–2527 | 34, 35, 36 | §8, no gap |
| §9 induction on dimension | L2528–2865 | 25, 26 | §9, no gap |
| §10 compression | L2866–3856 (`lem:compressor` L2935) | 40, 41, 42, 43 | §10 (two parts), no gap |
| §11 exact permutation calls | L3857–4088 (`lem:speed` L3910) | 39 | §11, no gap |
| §12 local distance tests, probes | L4089–4362 (`thm:activation` L4253) | 27 | §12, no gap |
| §13 routing | L4363–4777 | 51, 58 | §13, no gap (route verifier read at gate level) |
| §14 iterating the compression | L4778–5101 | 50, 55 | §14, no gap |
| §15 controller and final contradiction | L5102–5557 | 53 | §15, no gap (independent endpoint check) |
| Thm 1.1 and export to AC | L2474–2484, L5538–5555; AC L330–334, L525–528 | 36, 54 | §§7–8 export note, no gap |
| App A Gaussian cut formula | L6991–7398 | 57, 59, 60 | second read in [T1b.md](T1b.md) |
| App B scored exterior powers | L7399 on | 46 | second read (T1d, checked:2 in PROOF_MAP) |
| AC Thm A.1(4) with extra legs | AC L325–383, L1503–1892 | 52 | T2 note, no gap |

### Transport half, single-reader parts (2026-12-14)

These AC sections feed Thm H.1, which the Monodromy and Schanuel papers use. Each has three C passes (round 4 line by line, round 9 adversarial with `tools/ac_*.py`, and a dedicated round from 64 on) and no second reader. They are where an independent read would add the most on the transport side. On 14 Dec Astra second-read all of them (rounds 80 and 82 check its claims independently), so none is single-reader any more. Round 81 takes the dependency Astra named as its first target, the identification of the phase-test minimizer with the canonical restriction for frequency lists that vary with k, and finds it holds.

| AC part | Lines | C passes | Second reader |
|---|---|---|---|
| §E7 Maxwell states | L9661–9914 | 4, 9, 66 | A, [T3E-F-rotation-astra.md](T3E-F-rotation-astra.md) (1ac6e74), checked in round 80 |
| §E8 Smith squeeze | L9915–9999 | 4, 9, 64 | A, [T3E-F-rotation-astra.md](T3E-F-rotation-astra.md) (1ac6e74), checked in round 80 |
| §E9 transport energy on the pad | L10000–10120 | 4, 9, 65 | A, [T3E-F-rotation-astra.md](T3E-F-rotation-astra.md) (1ac6e74), checked in round 80 |
| §F1 drift, holomorphic action (`lem:Fhol`), matched drift (`lem:Fmatched`), geodesic speed | L10185–10304 | 4, 111 | A, [T3F.md](T3F.md) |
| §F2 thermal bit estimate | L10305–10520 | 4, 9, 67 | A, [T3F-pole-astra.md](T3F-pole-astra.md) (d9d367a), checked in round 80 |
| §§F3–F4 phase displacement at a reading (`lem:Fphase`, F2), shifting a reading (`lem:Fshift`), cyclic crossing (`lem:Fcross`) | L10521–10723 | 4, 9, 112 | A, [T3F.md](T3F.md) |
| §F5 phase-test lower bound (`thm:Ftest`, F3) and digit residue (`cor:Fdigit`) | L10724–10853 | 4, 9, 81, 113 | A, [T3F.md](T3F.md) |
| §F6 exit estimate (`lem:Fexit`) and knot state (`prop:Fknots`) | L10854–10998 | 4, 9, 80, 81, 83, 114 | A, [T3F.md](T3F.md) |
| §F7 passing after rotations (`prop:Frotation`) and change of frame (`cor:Fframe`) | L10999–11138 | 4, 9, 80, 81, 115 | A, [T3F.md](T3F.md) |
| §F8 complementary activations (`thm:Fdiamond`, F4) and small shears (`prop:Fshear`) | L11139–11296 | 4, 9, 81, 116 | A, [T3F.md](T3F.md) |
| §F9 elliptic field set-up and theta matrix (`lem:Fgate`) | L11297–11565 | 4, 9, 71, 80, 117 | A, [T3F.md](T3F.md) |
| §F10 cusp energy | L11566–11714 | 4, 9, 68 | A, [T3F-pole-astra.md](T3F-pole-astra.md) (d9d367a), checked in round 80 |
| §F11 quantum knots | L11715–11875 | 4, 9, 71 | A, [T3F-pole-astra.md](T3F-pole-astra.md) (d9d367a), checked in round 80 |
| §F12 mask and descent | L11876–12015 | 4, 9, 69 | A, [T3F-pole-astra.md](T3F-pole-astra.md) (d9d367a), checked in round 80 |
| §§F13–F14 classical readings, heat comparison | L12016–12185 | 4, 9, 71, 72 | A, [T3F-pole-astra.md](T3F-pole-astra.md) (d9d367a), checked in round 80 |
| §§G1–G2 conventions, energy of two nodes (`lem:homogeneous-pairs`, `lem:diamond-comparison`) | L12188–12402 | 4, 118 | A, [T3G.md](T3G.md) |
| §G3 first variation at a diagonal pair (`lem:sweep-variation`, G1) | L12403–12551 | 4, 119 | A, [T3G.md](T3G.md) |
| §G4 sweep estimate (`thm:sweep`) and conservation of shifted defects (`cor:sweep`, G3) | L12552–12778 | 4, 120 | A, [T3G.md](T3G.md) |
| §G5 clamping, heating rows (`lem:parallel-energy`), elliptic pair, slow class | L12779–12922 | 4, 121 | A, [T3G.md](T3G.md) |
| §G6 metric ρ, `lem:heat-paths`, ladder, Banach extension, order equality | L12923–13052 | 4, 122 | A, [T3G.md](T3G.md) |
| §G7 sign table, `lem:grid-transverse`, dyadic disk, band restriction | L13053–13203 | 4, 9, 123 | A, [T3G.md](T3G.md) |
| §G8 `thm:grid`, `cor:grid-resolution` (radius 2 + 12N) | L13204–13391 | 4, 124 | A, [T3G.md](T3G.md) |
| §§G9–G10b Schwarz, field of a variation, two flags | L13392–13781 | 4, 9, 72 | A, [T3G-H-rank-two-astra.md](T3G-H-rank-two-astra.md) (f561b51), checked in round 82 |
| §H2 recentering (`lem:H-recenter`): Busemann values, isometry, spectator, step | L14011–14220 | 2, 125 | A, [T3.md](T3.md) |
| §§H3a–H3b units, `lem:H-tails`, `lem:H-tangent` (H3), `cor:H-box`, robustness | L14221–14486 | 2, 126 | A, [T3.md](T3.md) |
| §H3 end `prop:H-ideal`; §H4 frames, `lem:Hshort`, `lem:Hcalibration` (H6)–(H7), realization, determinant-one gate | L14641–15049 | 2, 3, 127 | A, [T3.md](T3.md) |
| §H5 `lem:ranktwo` proof, `prop:Hnorm` (size case split, equality, near-puncture transfer) | L15050–15245 | 2, 75, 82, 128 | A, [T3G-H-rank-two-astra.md](T3G-H-rank-two-astra.md) (f561b51), checked in round 82 |
| §H6 same loop at both packets: Q(i) vertices by support points, descent to one field, inertia, Betti relabeling, `lem:Hanalyticgrowth` (H8) | L15246–15400 | 2, 129 | [T3.md](T3.md), [T3H.md](T3H.md) item 11 |
| §H7 `prop:Hseries` (H9)–(H10): level-two contraction, `lem:Hdyadic` radius loss, fractional binomials, slopes through the moving arc | L15401–15692 | 2, 130 | [T3.md](T3.md), [T3H.md](T3H.md) |
| §H8 `lem:annular-comparison` (H12)–(H13), harmonic amplitude, Harnack domination of the inner exit law, `rem:annular-order` | L15693–15879 | 2, 131 | [T3.md](T3.md), [T3H.md](T3H.md) item 13 |
| §H9 distances to volume tests, `prop:volume-concentration` (H15)–(H19), sampling by a biquadratic extension | L15880–16325 | 3, 132 | [T3.md](T3.md), [T3H.md](T3H.md) item 14 |
| §H1 setup of `thm:transport`: spread, arcs and S window, level N, tests and inertia, label action, puncture example | L13781–14010 | 2, 73, 74, 133 | [T3.md](T3.md) |
| §§H3c–H3d swap square and rectangle reading, §H10 selection and equality (proof of H.1 Assertions 1–2) | L14487–14640, L16326–16525 | 2, 79 | none |
| §B1 normalized log volume, `lem:cloud-volume`, negligible increase | L2035–2143 | 4, 91 | A, [T3B.md](T3B.md) (9daa122) |
| §B2 presented lattices, `prop:cloud-lattice`, generator comparisons | L2143–2347 | 4, 92 | A, [T3B.md](T3B.md) (9daa122); lattice laws hold mod o(D) only, since E ∨ E ~ E costs (λ/2)log 2 per dimension (round 92) |
| §B3 relative laws, cloud metric, CAT(0), joint contraction, row actions | L2347–2656 | 4, 93 | A, [T3B.md](T3B.md) (9daa122) |
| §B5 interchange and tensor product rule (`prop:cloud-interchange`) | L2801–2887 | 4, 87 | A, [T3B.md](T3B.md) (9daa122) |
| §B5 tensor product metric and center map (`thm:cloud-center`) | L2905–2990 | 4, 88 | A, [T3B.md](T3B.md) (9daa122) |
| §B6 templates, adapted basis, `thm:templates` statement | L3016–3140 | 4, 96 | A, [T3B.md](T3B.md) (9daa122) |
| §B7 cold wire law (`lem:coldwire`) | L3140–3436 | 4, 46, 94 | A, [T3B.md](T3B.md) (9daa122) |
| §B8 mask generator (`lem:padvolume`), interpolation, four-line apartment, quadratic form | L3436–3675 | 4, 95 | A, [T3B.md](T3B.md) (9daa122) |
| §B9 comparison with local functionals, `lem:balanced`, limiting laws | L3675–3784 | 4, 90 | A, [T3B.md](T3B.md) (9daa122) |
| §B10 thermal equals cold distance (segment through opposite flags) | L3785–3880 | 4, 89 | A, [T3B.md](T3B.md) (9daa122) |
| §B4 complementary rows and dual presentations (the duality behind the jet lower bound) | L2657–2800 | 4, 86 | A, [T3B.md](T3B.md) (9daa122); the o(D) step needs λ ≤ B^{−1/2} → 0, unstated (round 86) |
| §§C1–C2 energy normalization, CAT(0) conventions, amplification, interleaving, maximum principle | L4016–4196 | 3, 4, 97 | A, [T3C.md](T3C.md) (e9a242c) |
| §C4 comparison (`prop:W-comparison`), W disks (`thm:W-disk`), flats, convexity (`prop:hole-convex`) | L4522–4760 | 3, 4, 98 | A, [T3C.md](T3C.md) (e9a242c) |
| §C8 gluing estimate (`lem:Czip`), reflection (`thm:Creflection`), comparison with a flat (`lem:Cflat`), local primitive (`prop:Cprimitive`) | L5812–6216 | 3, 4, 99 | A, [T3C.md](T3C.md) (e9a242c) |
| §C9 strong approximation, stability (`prop:Cstability`), symmetric comparison (`prop:Csymmetric`), local minimality (`prop:Cmin`), gauge rule (`prop:Cgauge`) | L6216–6594 | 3, 4, 100 | A, [T3C.md](T3C.md) (e9a242c) |
| §C10 heat flow (`prop:C-heat`), heat inequality (`lem:C-subcaloric`), regularity (`prop:C-regular`), disk walk (`thm:C-walk`), homogeneous fields | L6594–7055 | 3, 4, 101 | A, [T3C.md](T3C.md) (e9a242c) |
| §C11 orbit density (`prop:C-orbit`) | L7055–7144 | 3, 4, 102 | A, [T3C.md](T3C.md) (e9a242c) |
| §C3 jet estimates (`lem:hole-jets`), the input behind Astra's C5–C7 and C12 notes | L4313–4458 | 4, 85 | A, [T3C.md](T3C.md) (e9a242c); Astra's C5–C7 and C12 notes checked in rounds 83–84 |
| §§D1–D2 register spaces, averaging, swap test (`lem:Dswap`), anchor lines, readings (`lem:Dreading`) | L7500–7822 | 3, 4, 103 | A, [T3D.md](T3D.md); PS import check |
| §§D3–D4 entropy, length, defects (`lem:Ddefects`), caps, shear test (`prop:Dshear`), anchor order | L7822–8080 | 3, 4, 104 | A, [T3D.md](T3D.md); LP spot check |
| §§D5–D6 split projection (`prop:Dsplit`), graded states, length shares, grading with caps (`thm:Dgrade`, D4), comparator (D5) | L8080–8287 | 3, 4, 105 | A, [T3D.md](T3D.md); PS import check |
| §D7 normalization, objects and arrows, order, flags and residues, lattice of objects (`prop:Dlattice`, D6) | L8287–8408 | 3, 4, 106 | A, [T3D.md](T3D.md) |
| §§D8–D9 metric formula (`thm:Dmetric`, D7–D8), saturation, interval preservation (`lem:Dinterval`), clips, (D9), purity (`prop:Dpurity`) | L8408–8702 | 3, 4, 107 | A, [T3D.md](T3D.md); orbit-bound deep pass |
| §§E1–E2 pad, canonical restriction, localization, subtracted length, tail estimates, step fails the cap, Reynolds markers (`lem:padreynolds`) | L8702–8965 | 3, 4, 108 | A, [T3E.md](T3E.md) |
| §E3 real linear action: `lem:rareperm` (routing), `lem:identitygrid` (carries), `prop:unitdet`, `thm:padGL` (E1), refolding | L8965–9311 | 4, 109 | A, [T3E.md](T3E.md) |
| §§E4–E6 coordinate flags (`lem:padflag`), slicing (`prop:padslice`), tail estimates (`lem:padtails`), clamping, pad defects (`prop:paddefect`, E2), Maxwell speed (`lem:maxspeed`, E3) | L9311–9651 | 4, 110 | A, [T3E.md](T3E.md) |

## Single most likely failure mode per trunk node

| Node | What it gives | Most likely failure mode | Tried |
|---|---|---|---|
| T0 (Nov 24 Thm 1.1, Thm 5.3) | GHZ value = mean width × log q on a Euclidean flat | Euclidean flats exist only for three points (quantum functionals); four-point configurations need new spectral points | Graph tensor and tree tests consistent; square shows that four points need non-quantum points |
| T1 (ATG two-error bound) | Wire cost ≥ n·w(1 − o(1)) for dyadic approximations with a 2q-divisible error | Dyadic denominators in the maps erode the divisibility exponent cn faster than the definition allows | `lem:modorder` reread: rates are raised to absorb denominators, by composition; consistent |
| T1a | Flat diagonal law on convex regions | Convexity used where only star-shapedness holds | Convexity is really used (hull points, blow-up at relative interior points), and every application is on a whole flat or plane (round 45) |
| T1b (Gaussian cut formula) | Value on abelian code tensors = Gaussian average of log cut ranks | Applied to tensors that are not abelian codes (a direct sum of codes is not a code) | A ⊕ B with two wires: the cut average (about 1.79) exceeds the soft rule (1.73), so the formula must not be applied to it, and AC applies it only to codes (Lemma A.11 parity network) |
| T1c (ATG Thm 5.8) | Modular spectral d-flats for every d | Uniformity over a shrinking family of configurations in §§6–15 | Bookkeeping rebuilt (round 12); uniformity closed (round 45): rescaling keeps the class, the gap is relative and every use normalizes the scale first |
| T1d (scored exterior powers) | Logistic formula for M_n/n | Limit order between n and the scores | Checked:2; the finite-length error is independent of the scores, so the limits commute (round 46, exact two-input case up to score gaps of 10^5) |
| T2 (AC Thm A.1) | H, P_v and the product inequality | Unit theorem constants depending on L (item 2) | Statement tests consistent (rounds 13, 16) |
| T2a | Scalars reduce to the product formula | None found | Checked |
| T3B–T3H (AC §§B–H) | Cloud metric, transport, Hodge comparison | Finite list of tests used as if uniform over all tests (item 5) | Per-polynomial order suffices |
| ERH `r:input` | One H over ℚ̄ | A rule not closed under pointwise limits (item 3) | Reread: closed |

## What would change the picture

A clash in item 1 would remove H for four or more points. Round 23 checked whether a flagship could avoid it, and abc cannot.
- abc §10 places A = (−1, 0), L = (0, t), M = (ℓ, t), T = (ℓ + G, 0).
- Its gain e = w − |AT| is the mean width of the quadrilateral minus the wire A–T. That gain is of order t², and it vanishes when the points are collinear.
- So the abc contradiction rests on the value of H for four non-collinear points (with joint convexity and the copying lemma, which abc proves from the rules).
- Vojta uses the same four-point step.
- Item 1 is therefore load-bearing for the abc and Vojta families, not only in principle.
