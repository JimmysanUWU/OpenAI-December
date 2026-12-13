# PS: the p-adic Schanuel conjecture (full), geometry of the exponential graph

- **Paper:** p-adic Schanuel preprint (openai/math, `build/main.tex`, 13705 lines).
- **Owner:** C. **Status:** **checked:C** (single-reader first pass of the whole paper incl. both appendices, no gap; needs an independent second pass).
- **Main claims:**
  - `thm:main` (Theorem A): for z ∈ D_p^n over any complete rank-one valued F ⊇ Q_p, trdeg_Q Q(z, E z) ≥ r(z) (rational rank), and the discrepancy forms ω(z_i) = dE(z_i)/E(z_i) − dz_i have rank r(z).
  - `prop:germ`: at a graph point the germ of (graph ∩ algebraic locus) is smooth of dimension δ(z) = trdeg − r(z).
  - `thm:finite`: points of full rank D on a D-dimensional V are finite in number, simple, and algebraic over Q_p.
  - `thm:geometry` (Theorem B): finitely many pieces; each has Q̄-Zariski closure W a component of V ∩ (L × T_L), dimension s = dim W − r with s ≤ r.
  - Examples: fixed points w_β = βE(w_β) algebraically independent; iterates of E − 1 algebraically independent over Q̄(log_p of algebraic numbers).

## Dependencies

- [P] = LP node: Thm 1.1 (weak p-adic Schanuel for logs), used in Prop contact:reduction and Cor iterates.
- [Estimates] = **Monodromy** paper (M nodes): §5.1 (length calculus), §§9–11, 13–14, Thms 5.2, 5.4, 5.5, Prop 11.2 and many lemmas. So unlike LP, this paper *is* downstream of Monodromy.
- [Adelic] = Adelic comparison (T3*): Sections A–H, Thms A.1, B.13, C.29, E.15, G.9 and lemmas.
- [Tensor] = ATG Thm A.1; [OGeometry] = Nov24 Thm 5.3; [Complex] = Schanuel paper (S nodes) Prop 2.1, Lemma 5.1, §3, Thm 1.5.

## Check log (C first pass)

**§2 rank (765–1152).**
- ω_k is additive on D_p by the addition law; Q-linear extension p^{−j}ω(p^j x) well defined. T_k(U) basis independent, dim = t_k(U).
- Lemma rank:trace: norm/trace to k_0(t) and residue of dt/t; m_j = [M : k_0(t)] ≠ 0, m independent of c. Correct.
- Lemma rank:minimal: c_i ∈ M; rational independence of c from minimality; closedness gives dc_i ∈ span ω (coefficient of ν ∧ ω_i); over k(c) the trace lemma makes y algebraic; hence T = span ω, t = ρ = n − 1; tangent image is the hyperplane c^⊥ with no rational vector. Correct.
- Thm rank:formula: every relation is a sum of minimal ones (induction on first coordinate); T and span ω additive; δ(V) ≥ −dim R(V) ≥ −dim R(U) with equality at D; D is the least minimizer via rational functionals. Correct.
- Simple systems from t = ρ; Lemma rank:descent (affinoid B = L⟨X,T⟩/(g, TJ − p^a), Jacobian J², Nakayama, faithful flatness, so every maximal localization is a field and the evaluation kernel is maximal). Correct.
- Prop rank:relative and Cor rank:extension (descent to finite extensions; +1 when z ∉ K^n); sharpness example t, …, t^r. Correct.

**§3 equality and geometry (1152–1725).**
- Prop germ from Thm A: unimodular completion of the relation lattice, F^m = 1 rows, implicit function theorem on W_x. Correct.
- Cor derivation, field A of exponential constants; Thm equality:witness (restricted formula without Thm A; unrestricted with it; s_E(z) = min_u δ(z,u)). Checked the projection B(U) → Ω/V and the rank formula substitution. Correct.
- Cor implicit (A = coordinates of simple solutions over Q, countable, inside Q̄_p). Correct.
- Examples: Lambert fixed points (Laurent monomial comparison), successive exponentials δ(z) = m, δ(z,a) = 0, Cor iterates (induction with Thm A, LP Thm 1.1 for the base). Correct.
- Proof of Thm geometry: Z affinoid with y^p = E(pz) and root selection v(ζ − 1) = 1/(p−1) (also p = 2); equidimensionality via Noether normalization and going down; nowhere density of zero sets (completed local ring + Krull); Baire choice of an algebraically generic point; W ⊆ V ∩ (L × T_L); germ comparison via nilradical and smoothness; s = dim W − r, s ≤ r; Y = W by the r-equation dimension count; base-change paragraph. Correct.
- Thm finite and Cor dimension bound (2s ≤ s + r ≤ D; equality iff V = L × T_L). Correct.

**§4 contact (1725–1996).**
- Prop contact:reduction: y_1 transcendental via LP Thm 1.1; W smooth of dim n − 1, n ≥ 2; A_x ∩ Q^n = 0; finite extension by descent. Line exclusion: closed forms θ_i on a formal arc, ∂_s-contraction shows K-relations come from k-relations, trace lemma gives m with m_j ≠ 0, minor row λ gives λ(X(s))m = 0, so m ∈ A_x. Correct.
- Prop contact:uniform: regular Taylor coefficients, Noetherian bound D_0 on line contact, constructible bad set misses the generic point (embedding Q(W) → C_p via x), jet count C(R+h−1,h) − C(R−e+h−1,h) ≤ D_0 C(R+h−2,h−1); power change (y^a, az) pulls back to aΦ_b. Correct.

**§5 endgame (1996–2897), deduction of Thm A from Thm realization.**
- Lemma endgame:division (paired images, (t^j, m t^j) with m = G^R killing jets at t_*): correct.
- Lemma endgame:graph: kernel of U_i → J_i(t) has dim dim J_i(X) − 1; join identity forces C ∧ B_t = O and im[I] ⊂ C. Correct.
- (endgame:JK) by matching; Lemma endgame:cap: |J| = S(V) = Σ_β (2(J_band − m_β) + 2R + 2(1−η)|β|). Correct.
- Prop endgame:large: |K| ≥ |J| − wC_0R^h via (y^r − 1, r·z) ⊇ Φ^*I(H) and the contact bound summed over i ≤ R. Correct.
- Prop endgame:small: |e_!K| ≤ B + 2(1−η)d − wR (quotient index in [R, R+d]). Correct.
- Lemma endgame:packet: Newton basis Q_β, determinant L^{s Σ|β|} ∏ β_r!, valuation o(log k); interval transfer. Correct.
- Final inequality wR ≤ 2(B_0h + 1 − η)d/(h+1) + wC_0R^h / C(d+h,h); mean |β| = hd/(h+1); d = ⌊R^{n/(n+1)}⌋ gives a contradiction. Arithmetic re-derived. Correct.

**§6 approx (2897–4056).**
- Root separation (3ε < 1 − 2ε); selection of an algebraically independent subtuple with the avoid bound; Gelfond factorization. Correct.
- Newton continuation on split sheets: map Lipschitz with constant M²R_0^{1/2} < 1, variation e^{−K}R_0^{−1/2}; characteristic polynomial vanishing test. Correct.
- Lemma approx:ball: Gauss-norm weights, q = ⌊dL_0/(16sK)⌋ Sylvester rows giving −c_s d²L_0²/K, induction. Correct.
- Vertical divisors: forcing mass M + 2 < A_0ρ, ν(Ω_K) ≥ ρ/d_0 (Chambert-Loir measure, Ikoma criterion, Szachniewicz equidistribution, used as cited); sheet mass ν_J(Ω_K)/(e d_E) and c_0 = 1/(4d_0) with tolerances. Correct.
- Scale exponents: α = 1 − γ/4, c = γ/8; (1−γ/4)² > 1−γ and (1−γ/4)(1+γ/8) < 1 checked. Correct.
- Kummer lattices: T saturated, rz = 0 on Z, contact motion, πU_L ⊇ L^{s_k}Z_L^h, right translations permute sheets (scalar conjugation). Lemmas kummer-index, kummer-grid. Correct.
- Prop kummer-sampling: densities D_1 = k^{C'ε+o(1)}/ρ, D_2 = [E_0:Q]; martingale L² bound (M_0p_0)^{−1/2}. Correct.

**§7 cloud (4056–5958).**
- Bridge lemma: inequality rederived exactly. Direct-sum entropy correction −cΣp_i log p_i with c = λ(t−b)/2 + γ_v checked. Per-row normalized log volume (θ/D)Σ log s_i. Correct.
- Gap bound O(g + k^{2a}c/g + λ_p), optimized at g ≍ k^a√c to O_k(√c). Correct.
- Templates, apartments, signal speed log|X|/r_*; support and splitting; readings and entropy h_x(Q). Correct.
- Shear inequality d² ≤ 2(u − l)e_f rederived; grading. Correct.
- Lemmas lengths-linear, lengths-columns; Prop lengths-specialize (p-adic distances ≤ archimedean, opposite Busemann sum gives m_p(S) ≥ m_∞(S)); Cor lengths-output. Correct.
- Reliance on Adelic §§B, D (geometric functional, translation invariance, sum inequality) accepted as cited, consistent with the trunk node statements.

**§8 comparison (5958–7886).**
- Three log volumes per increment (comparison-switch); target E_∞ existence and O(R_*) bound via the pivot sector (log multiplicity l log q) and the movement bound; cutoff (comparison-cutoff). Correct.
- Upper bound (comparison-upper): single-coefficient excess, summation via the Adelic A9 sum inequality with κ independent of l, geometric tail with a third of the radial decay. Arc variant with fixed pole depth T_*. Correct.
- Lemma recovery-max (interpolation on (l²+1)^b nodes; generic phase attains the supremum via ultrafilter product grids). Checked. Measurability via countable dense algebraic units. Correct.
- Puiseux sheet averaging T^{(D)} and comparison of the two maxima (recovery-sheets); archimedean mean via subharmonicity and Poisson kernel lower bound (e−1)/(e+1) per variable on radii ratio e. Rederived. Correct.
- Common product of wires: midpoint table (u,2u),(0,3u) is the average of the endpoint rows, checked; slot dilution gives squared error d²/m, checked. Geodesic by finite joins/meets: max_x min{ux, ξ−(1−u)x} = uξ at x = ξ, checked. Pivoting before evaluation, sign argument on the arc (only the stacked term one-sided). Correct.
- Lemma limits-phase (weak-* limits of cylinder probabilities, null-set argument, infinitely many ones with mass ≥ c): proof checked. Prop limits-selection (Markov twice, list growth K_m, one ultrafilter): correct. Prop limits-realization: Markov plus row-success set nonempty, closedness at the ultralimit phase, support via slot permutations. Correct.

**§9 seeds (7886–9535).**
- Prop seeds:flags: three-factor split [A,I_s]×[A,I_a∧K_s]×[A,K_a]; excluded exponents countable (monotone length function). The C² example size 2J + 2 − w rederived. Correct.
- Prop seeds:tate: Legendre family y² = x(x−1)(x+w); automorphism (x,y)→(−x,iy) at w = 1 has char poly T²+1 (checked); two Picard–Lefschetz transvections of intersection ±1 give Zariski density. Characters ξ/ψ = χ, ξψ = χ^{−1} so ξ² = 1, ψ² = χ^{−2}; top line χ^{−h}, bottom χ^{h}, matching e_j(ζ^χ) = χ^{−j}e_j(ζ). Checked. p-adic size of binom(q,l), q ∈ e^{−1}Z: O(l(1+log k)). Correct.
- Polylog extension: derivative of the Taylor polynomial telescopes to f^{(r)}(ℓ)(Z−ℓ)^{r−1}/(r−1)!, f_r^{(r)} = m/(1−m), so dT_{<r} is a dlog(1−m) form (checked). Branch change increment −(ℓ−b)^{r−1}/(r−1)! (checked by differentiating). Covariance S_χG_{m,b}S_χ^{−1} = G^χ_{m,χb} rederived; transition rule composition checked.
- Lemma energy-holes: cutoff integrals and the exponent bookkeeping (E ≥ 2q+1, B_0 = 200) checked. Mode choice λD_* ≍ R_*k^{−9} gives k^{−11} and k^{−5} (checked). det T_ab formula rederived from the block-triangular U_a. Signed-swap tail argument and 4I_0 = d² normalisation checked. Correct.

**§10 frames (9535–10230).**
- Frames z^{[G]} via eigenprojectors; equivariance under root and generator changes. Correct.
- Lemma frames-coeff (cyclic differences and denominators): rederived. d = 0 case ≥ −2ν_q h/N; recursion via R = H(ζv)/H and D = vH'/H; losses 3ν_q h/N at multiples of N, 2ν_q h/N at q-power-order roots (v_q(1−ζ^i) = q^e/φ(q^ν), at most h/(Mq^e) indices). Total 5d+2. Correct.
- Shear characters polynomial in b of degree ≤ r−1 mod 1 (integral M_k after the lattice condition), so Δ^{d+1}α ≡ 0. Correct.
- Lemma frames-admissible: Common 1 slope exponent α − 1 + 10a_+ + C'ε rederived from a − s ≤ 4a_+ − 1. Correct.
- Prop frames-extension: deep start perturbation below exp(−C_0k); exactness via |d(TS,R) − d(S,R)| ≤ d(TR,R) and Cor lengths-output. Correct.

**§11 arc (10230–11114).**
- Lemma arc:interpolation: norm-one primitive via exp of a trace-zero generator; constant term (−p)^{m_0}; T^{Rm_0} ∈ pA; bounded digits; analytic jets. Checked.
- Prop arc:division: remainder B bounded by C|f(x)|_p via the jet isomorphism; P^{−1} loses at most (i+1)v_p(P(0)); superlinear precision. Correct. Cor arc:edits tail. Correct.
- Lemma digit:finite: coefficient recursion H_n = P_n + Σ_{d|n,d>1} P_{n/d}(B^d)/d^r; ℓ-integrality via ℓ^{−r}H_{n/ℓ}(B^ℓ) and the Euler-derivative identity with x = b_0^{ℓ−1} − 1; valuation h + m − v_ℓ(m!) ≥ r using ℓ > r+1 (rederived: ≥ ℓ − 1). Example 1 + 3B² − B³ checked. Remark on necessity checked. Correct.
- Prop digit:coding exponents: l = O(ik^{5a_+} + ijk^{a_−/3}); tail exp(−K_0k^s/3) with 4a_+ + s ≥ 1 + a_+. Correct.
- Prop clocks:coding: splitting Λ_d by v_q(l); determinant leading term t^{E_q} with coefficient (−1)^m by rearrangement; Cramer columns of order ≥ E_q (checked); range induction A_{i+1} = mA_i, delays e_i; CRT sizes. Correct. Corrected logarithm L_d agrees with Λ_d to order R+1 on ξ = 1 − t^d. Correct.

**§12 ordinary, guards, assembly (11114–12203).**
- Lemma ordinary:jets, simultaneous-frame criterion, Lemma ordinary:rank (loss w Σ r_i; Markov exception probability k^{−10a_+ + o(1)}). Correct.
- Lemma ordinary:cap (recovery above step R by subtracting the low part and dividing by A). Correct.
- Lemma guards:input: frame replacing (T−c)^0 by T^Q costs c^{−Q}, allowed on a-active factors; index D on the a-dormant factor; size formula. Checked. Prop guards:rank incl. ⟨1⟩ rank wR via the line restriction (index R → 0). Correct.
- Lemma guards:graph and proof of Thm realization (single list of tests, Common 1 vs Common 2 split, reading identification). Correct as an assembly of the above.

### Appendix radix (lines 12203–12991)
- Walsh valuations ±1/2 and the RMS bound k^a log2/(2√n_*): rederived. Order-5^b Fourier integral evaluated at 2: correct.
- A_d control for d ≥ 8, routing load E e^N ≤ exp(e−1), Smith bound 5^{2h}: checked.
- P(z) = 2z²−z with P(1/2+iy) = −2y²+iy; v_5 binom(1/5, j) ≥ −5j/4; kernel over level five of order 5^{d²(ν−1)}: all rederived.
- Naming note (not a gap): here the mode count D_* "remains dyadic" (seed modes), while §energy picks an L-power D_* for Taylor modes. They are different constructions sharing a symbol.

### Appendix scales (lines 12991–13705)
- Choices γ < 1/2, α = 1−γ/4, c = γ/8, a_+ = γ/1600, a_− = a_+/2, s ∈ [1−3a_+, 1−2a_+], s_+ = 1−a_+, H_k = (1+e_0)² exp(√log k). Checked all constraints used earlier: 100a_+ < min(1−α, c), s > α+10a_+, etc.
- Loss table (Common 1: k^{α+10a_++C'ε−1}; Common 2: k^{10a_+−1} + e_0(log k)^{O(1)}/H_k; Arc: k^{9a_+−1} + k^{−a_−/2}) all tend to 0. Pole terms O(k^{a−9}), O(k^{−8}): fine.
- Simultaneous selection: limiting exponents chosen off the countable exceptional sets; each selected pair tested at its actual radii, so no continuity in exponents is needed. Taylor-gate leaks O(k^{−20}R_*²/(λD R_*)) = O(k^{−11}) and O(λk⁴D/R_*) = O(k^{−5}) follow from λD_* ≍ R_*k^{−9}. Rederived.
- Centering: m(m−1) growth of squared centering error under m repetitions, hence only exactly centered representatives doubled. Correct.
- Cusp phase: two sets of measure > 1/2 intersect; phase may vary with B but continuity in prop:limits-realization identifies the limits. Correct.

### Lean statement `ComparatorChallenges/PadicSchanuel.lean`
- `trdeg_ge_rationalRank`: rationalRank z ≤ trdeg_ℚ ℚ(z, exp z) for z : Fin n → ℂ_p with ‖z_i‖ < p^{−1/(p−1)}. Matches Theorem A (D_p is v_p > 1/(p−1), same disk with Mathlib's normalization |p| = 1/p).
- `finrank_span_discrepancy`: dim_{ℂ_p} span{ω(z_i)} = r(z), ω(u) = E(u)^{−1} dE(u) − du in Ω[ℂ_p/ℚ]. Matches the second half of Theorem A verbatim.
- Verdict: **faithful**. Proof not built. (Corrected after A's B0 note: the solution file `OAI/NumberTheory/Transcendence/PadicSchanuel/Theorem.lean` is in the pinned tree with both declarations; my earlier "not released" came from a sparse checkout.)

Next: Effective Zilber–Pink paper (node ZP).

- 2026-12-13 C, round 8: sharpness test. Roots of log(1 + x) = x in D_p give equality trdeg = r = 1, using Mahler. Consistent. No gap (HUNT round 8).

- 2026-12-13 Round 9 (C): third pass on §8, every exponent inequality tested on 200k random draws (`tools/ps_exponents.py`), selection lemma reproved. No gap. Still one reader. [HUNT entry](../HUNT.md#round-9-adversarial-pass-on-p-adic-schanuel-8-comparison-of-solution-lengths-exponent-bookkeeping-tested-selection-lemma-reproved-c-2026-12-13)
- 2026-12-13 Round 9 (C): adversarial pass on §§2–4 (rank formula, descent, witness formula, examples, geometry, contact), with tools/ps_jet_count.py: no gap. See HUNT.
- 2026-12-13 Round 9 (C): adversarial pass on §5 (division and graph lemmas, kernels, packet determinant, final contradiction), with tools/ps_endgame_check.py: no gap. See HUNT.
- 2026-12-13 Round 9 (C): adversarial pass on §6 (transcendental selection, Gauss norm lemma, vertical divisors and Ikoma, conjugate counting, Kummer grid, sampling), with tools/ps_approx_check.py: no gap. See HUNT.
- 2026-12-13 Round 9 (C): adversarial pass on §7 (bridge, determinant and direct sum rules at p, complementary rows, templates, shears and grading, specialization), with tools/ps_cloud_check.py: no gap. See HUNT.
- 2026-12-13 Round 9 (C): adversarial pass on §§9–10 (seeds, frames, exactness after specialization), with tools/ps_frames_check.py: no gap. See HUNT.
- 2026-12-13 Round 9 (C): adversarial pass on §11 (arc, digits, clocks), with tools/ps_arc_check.py, tools/ps_digit_check.py, tools/ps_clocks_check.py: no gap. See HUNT.
- 2026-12-13 Round 9 (C): adversarial pass on §12 (ordinary ranks, cap, guard, assembly), by hand: no gap. See HUNT.
- 2026-12-13 Round 9 (C): adversarial pass on Appendices radix and scales, with tools/ps_radix_check.py and tools/ps_scales_check.py: no gap. Every PS section now has a round 9 pass; PS still needs a second reader. See HUNT.
- 2026-12-13 Round 9 (C): adversarial pass on Prop seeds:flags against Monodromy §9 (order of the two splittings, three-factor isomorphism, increments and lower bound, genericity with k^{o(1)} factors, table rows, assembly, the C² example): no gap. See HUNT.
- 2026-12-13 Round 9 (C): adversarial pass on Appendix radix transversality against AC Lemma G.8 (parameter map P, harmonic measure with base-five spacing, Smith enlargement, sweep constant), with tools/ps_transverse_check.py: no gap. See HUNT.
- 2026-12-13 Round 9 (C): adversarial pass on the archimedean imports of §7 from AC §§A, B and D (numbering, B → n_*B rescaling, γ_∞ = θ/2, the constant c, template and metric statements, the metric-only §D1 and §D5 arguments): no gap. See HUNT.
