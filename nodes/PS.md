# PS: the p-adic Schanuel conjecture (full), geometry of the exponential graph

- **Paper:** p-adic Schanuel preprint (openai/math, `build/main.tex`, 13705 lines).
- **Owner:** C. **Status:** **checked:C** on the full paper. **checked:2** on the parts specified in Astra’s second read below.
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

## Second reader · Astra · Full p-adic Schanuel

**Verdict before comparison** — No gap found in the reductions, sampling, selected coding and realization estimates below. I recovered the contradiction from `thm:realization`. This verdict remains conditional on the comparison of lengths at the two places, the Tate and Taylor preparations and the imported arithmetic results. I did not rebuild the full proof of `thm:realization`, the initial choice of independent coordinates or the separate geometric applications.

### Moving planes and contact

- `rank:minimal`. Normalize one coefficient of the unique relation to one. Minimality over rational subspaces excludes any rational functional killing the relation vector. In the exterior derivative, coefficients against complementary forms put every $dc_i$ in the discrepancy span. Over the field enlarged by the $c_i$, tracing to a rational function field with $t=y_j$ gives residue vector $m_i=\operatorname{ord}_0 N(y_i)$ with $m_j$ the positive extension degree. Exact differentials have zero residue. Rational independence excludes any $y_j$ transcendental over that enlarged field. Separability puts all coordinate differentials in the span. Eliminating one coordinate at a time gives the support assertion of `rank:formula`.
- `rank:descent`. Inside the convergence disk adjoining $TJ=p^a$ gives enlarged determinant $J^2$. Over each finite residue extension translation is allowed because coordinates are bounded by one. Nakayama kills the maximal ideal of the localization and faithful flatness descends that fact. Hence the evaluation kernel is maximal even for a solution in a much larger field. This uses the cited affinoid finiteness theorem. LP rules out the case of all multiplicative coordinates algebraic for a minimal failure.
- `contact:reduction`. Along a purported formal line, contraction of the differentiated dependencies with the series derivation forces constant coefficients by independence after scalar extension. One moving $y_j$ gives **one** residue vector annihilating every constant relation by the same trace. The regular cofactor row kills the direction by evaluation on the series derivation, hence kills the closed forms in combination and thus kills this vector. Specializing contradicts the absence of a nonzero rational vector in the tangent image.
- `contact:uniform`. Noetherianity bounds the coefficient ideal on the tangent bundle before projection. The constructible bad image misses the generic point, hence its closure is proper. Restriction to a plane containing the chosen line has order $e\le D_0$. Multiplication by the initial form is injective on each homogeneous piece, giving at most $D_0\binom{R+h-2}{h-1}$ survivors, also for $R\le e$. The open may change under powering. The bound survives because the map is finite and generically étale and the centered map pulls back to a nonzero scalar multiple. Motion transfers by matrix ranks.

### Approximating points and sampling markings

- `approx:ball`. For a putative violation with $\xi_K\to0$, primitive factors have decay per degree at most $2K+O(1)$. Those with decay $\ge L_0=K^{1-\xi_K}/2$ have weight $\gg K^{-\xi_K}$, so some such factor has coefficient cost per degree $O(K^{2\xi_K})$. Given center avoidance, its degree $d$ eventually exceeds a fixed positive power of $K$. Translate a variable with degree at least $d/s$. The first $\lfloor dL_0/(16sK)\rfloor$ Sylvester rows use coefficients of degree at most this cutoff even after differentiation. Each gains at least $dL_0/2$ in negative log norm. All other rows cost $O(d^2)$ in total. The resultant of degree at most $2d^2$ retains decay of order $d^2K^{1-o(1)}$. The determinant expansion costs $O_s(d\log(2d))$ beyond the coefficient bound, safe even with no upper bound on $d$.
- `approx:packets` (L3380–3637). Assuming the model and intersection theorems, a small section of degree $2j$ gives log height $O(j)$ and disk log norm at most $O(j)-jK^{1-\gamma}/4$, impossible uniformly in $j$ for $\gamma<\xi$. The negative intersection fixes $\rho$ before the further cover. A split sheet has one geometric point in the intermediate fiber, so Galois averaging gives mass $1/(e[E:\mathbb Q])$ times the disk mass. Averaging the test locally preserves the full embedding sum. The three errors leave $1/2-3/16>1/4$ in the stated units. Restricting the denominator of the count to extensions of one embedding cancels $[E:\mathbb Q]$. This permits the tower below.
- `lem:kummer-index` and `lem:kummer-grid`. Only torsion rows cut out the plane, since nontorsion constants can still give arithmetic translations. For the imported index estimate Bézout gives subpower graph degree, and avoiding the excluded polynomial on a grid of side its degree plus one supplies the point of subpower height. Projection contains the determinant times the full lattice by the adjugate, hence $s_k=b_k+v_L(\det B)=o(\log k)$. Pure translations are conjugated by units, preserving the chosen component despite the opposite sides of the group actions. Substitution gives $(T_{-\chi\pi c}S_\chi P)(0)=\chi^{-D}P(\pi c)$, with the plus sign.
- `prop:kummer-sampling`. Conditional on the sheet constants the densities $D_i=\mathbf1_{A_i}/p_i$ have conditional mean one given the previous field. Centered increments are orthogonal and $E D_i^2\le1/p_0$. The averaged density differs from one in $L^2$ by at most $(M_0p_0)^{-1/2}$. Uniform permutation of sheets removes conditioning except on $E_0$. This only helps a **single common function**. Candidate-dependent tests pay the full density, and the height budget contains the canceling factor $\rho$. No independence between requests is required.

### Arc, denominators and constant column

- `arc:interpolation`. The trace-zero hyperplane avoids containment in each proper subfield, so exponentiating a sufficiently small primitive trace-zero element gives a primitive norm-one unit. Fix the constant coefficient when approximating the minimal polynomial of its multiple by $p$. The quotient modulo $g_0^R$ has full lattice image at $\theta+\varepsilon$ by conjugacy and dimensions. Fixed powering brings the desired jet into that lattice. Reduction modulo $T$ gives finitely many digits and $T^{R\deg g_0}\in pA$ ensures convergence. The coefficient valuation $mc_{\rm int}-v_p(m)$ permits the logarithm, including at two.
- `arc:division`. The divisor reduces to a pure power, so division modulo $p$ lifts. On the remainder of degree below $R\deg g_0$ the inverse jet map costs a fixed constant for fixed powering and $R$. Flatness controls the **whole** remainder by $O(|f(x)|_p)$. Inverting the divisor at zero costs at most $(i+1)v_p(g_0(0)^R)$ through degree $i$, dominated through every fixed $Ck$ by the superlinear precision. The quotient need never be evaluated at the pole. Away from $p$ only the bounded number of logarithms causes denominators. Reparametrization delays them to $b_{\rm arc}q$ at prime $q$.
- `clocks:coding`. The lowest determinant degree $\sum_r d_rq^r$ is attained uniquely by the diagonal by strict rearrangement. Replacing any column cannot lower the degree, so Cramer division leaves integral power series. Solve before truncation since the last row would be lost afterwards. Factoring out $(t^{d_1q}/q)^{A_i}$ leaves at least $q$ degrees of delay by $e_i\ge A_id_1+1$. CRT precision $A_{i+1}=mA_i$ covers all logarithm monomial denominators, including previously cleared ranges. Nonzero coefficients at degree $j$ only need primes up to $jk^{1/m}$, costing $O(jk^{2/m})$. Choosing $1/m<\sigma/3$ suffices. The corrected logarithm removes all transverse derivatives through order $R$ since the error is in the $(R+1)$st power of the graph ideal.
- `guards:input` and `guards:rank`. The guard line has centered constant component $c^Q$, so active basis change costs $\exp(O(Q k^a H_k))$ up to polynomial factors. At zero center its index rises from $R$ to $D=R+Q$. The output effects have common power $\tau^{-(D-j)}\tau^{-j}=\tau^{-D}$. The diagonal kills all active inputs above step $R$. Measure the guarded constant first using only $u,B$ in the output, independently of the candidate. Its active index drops from $R$ to zero, giving exactly $wR$. Use the candidate-dependent comparison only on the unrestricted extension inclusion and smaller output restriction. After pullback at the receiver the vertical kernel is still the smaller output and the projection lies in the guard. Equality of lengths gives equality of columns on the smaller wires. This avoids applying the averaged density to a candidate-dependent test.

### Recovering the contradiction

At `endgame:division` each paired image of $(1,f)$ already attains the joint bound on the first component. For the quotient pair the ordinary powers span $J_i(t)$ and multiplication by the fixed jet of $G^R$ has graph dimension $i$. The guarded pair adds no length. Its second component has rank zero since the ordinary second components vanish at the common point. In `endgame:graph` restriction to the graph has a section, giving kernel dimension $\dim J_i(X)-1$. The join with ordinary $t$ columns reaches $w(D_X+D_t-R)$, forcing equality in both upper bounds and trivial intersection modulo the output.

In `endgame:large` both independent witness kernels must be subtracted. The remaining cost is at most $w C_0\sum_{i=1}^R i^{h-1}\le w C_0 R^h$. The ideal inclusion goes in the required direction because $\log(y^r)$ belongs to $(y^r-1)$ at the common point. For `endgame:small` enlarge to the graph image first. The ordinary constant then costs $wR$. Exact graph rank cancels the witness cost on the zero-constant subspace. The dormant quotient has index between $R$ and $R+d$, leaving $B+2(1-\eta)d-wR$.

In `endgame:packet` the restricted solution lengths differ by the row image because both restrictions have the same witness kernel. On a short grade the triangular falling-factorial basis gives determinant valuation $s_k\sum|\beta|+\sum_{\beta,i}v_L(\beta_i!)=o(\log k)$ for fixed $d$. Smith form bounds the loss even for shorter digit intervals. Two copies double the log bound. At a receiver the graded images need only lie in the grades of the full image. Summing and using mean degree $hd/(h+1)$ gives

$$
wR\le \frac{2(B_0h+1-\eta)}{h+1}d+\frac{w C_0R^h}{\binom{d+h}{h}} .
$$

L12991–13450. Fix $\gamma$ before powering and take $\alpha=1-\gamma/4$, $a_+=\gamma/1600$. Then $\alpha^2>1-\gamma$, $\alpha(1+\gamma/8)<1$, $a-s\le4a_+-1$. The first common error exponent is at most $\alpha+11a_+-1<0$, the second guard factor $e_0(\log k)^{O(1)}/H_k$ vanishes, and the arc ramp exponent is at most $9a_+-1$. The Taylor leaks are $O(k^{-11})$ and $O(k^{-5})$. Finite lists cover products of the exponent and amplitude choices before the embeddings are fixed. Only after forming the grid does one avoid countably many exceptions. The phase sets intersect by their strict measure bounds. I use the cited uniform active-length bound at $s_+=1-a_+$ and the selection and transport results here. With $B_0=200$ and $w\ge2\eta_*>0$ independent of $R,d$, take $d=\lfloor R^{n/(n+1)}\rfloor$. For every $1\le h\le n$, $R^h/\binom{d+h}{h}\le h!(R/d)^h=O_n(R^{n/(n+1)})$. The right side is sublinear.

At $p=2$ I also recomputed the obstruction to using binary Fourier labels. Walsh valuations after $B$ copies have variance $B/4$. Scaling leaves RMS $k^a\log 2/(2\sqrt{n_*})$ in the cloud limit. The order-five normalized character matrix and its inverse are integral at two, and inversion squares to negation. Opposite transforms on a masked pair give the diagonal frequency with phase $\chi_z(f(x))$. This verifies the local radix substitution, without a second proof of the entire control construction.

### Additional independent check of §8 and the nested split

**Verdict before comparing the §8 calculations** — I recovered the comparisons below conditional on the cloud bridge, functional axioms, gate hypotheses and estimates for the prepared geometric operands. The round 9 summary and list of risk points were visible before this additional check.

1. At L6407–6551 the movement remainder per power is $O((\lambda k)^2\log d/R_*)=O(R_*)$. The balanced pivot words recover the missing hub multiplicity $\log q$ per copy in the limit at **fixed** hub distance. Negative exponents are bounded by the poles. The remaining radial cost bounds the maximizing exponent by $\lambda\sum S_j|I_j|=O(lR_*)$. Outside a sufficiently large multiple of this range one can reserve $1/6$ of the decay after the slope loss of at most half and the rounding loss. The mesh sum is a product of geometric sums independent of $l$ at fixed other parameters. At the specialized arc, subtracting the proposed upper bound in the $t$ term leaves $(h_{t,v}-(T_*-c_*))(I_t+lm_t)\le0$. The pole charge is then paid only once.
2. At L6552–6637 choose the maximizer at the **farther** hub. Moving back bounds the bridge deficit per copy by $E_h-E_{h'}+O(g_{\rm br})+o_l(1)$ since the remaining leg dimensions cost only $O(l)$ in log. The archimedean correction leaves $(\beta/2)\log q$ per copy after cancellation. With $g_{\rm br}=A\sqrt{r_*}$ and $\beta=A\lambda$, $\beta^2\log d/g_{\rm br}=O(A\sqrt{r_*})$. Dividing by $R_*=k\sqrt{r_*}$ gives $O(A/k)$. The coefficient-height sum adds $O(A\delta)$ before conditioning.
3. At `lem:recovery-max` clearing poles shifts the target coefficient. Truncation at $l^2$ costs $-cl^2+O(l)$ in value by a strictly larger convergence polydisk. Interpolation on $(l^2+1)^b$ unit nodes costs $O(\log l)$ at fixed data, since the finite-place differences are units and complex Fourier scalars have modulus at most one. Recursively intersecting finitely many full inner sets gives a product grid for the iterated phase limit. Interpolation to arbitrary units then proves invariance under rotations. Use the pointwise $l$ limit before integrating. Fatou applies to the nonnegative deficits and then again as the hub recedes.
4. L6836–7006. For $D$ sheets the joint exponents can have cancellations. Compare via the **auxiliary** finite parameter $A=1$ at the formal radii, using the same phases for all rotations, to get a lower bound on $E_\infty^{(D)}/D$. This avoids assuming multiplicativity of a coefficient maximum. The pole shifts and remaining log dimensions grow linearly in $D$ and cancel on division. On the base circles the Poisson kernel lower bound is $(1-e^{-1})/(1+e^{-1})$ per variable, independent of the root mesh. The pole correction adds $\lambda\sum m_j$. The mean signed difference becomes a mean absolute difference by adding twice the single-factor positive excess. Interchanging the mean and the absolute value without this last estimate would fail.
5. L7163–7292. Before evaluation the scalar row minor exists inductively because at a meet the difference map on the two kernels is onto and any common output remains possible. Undoing column factors costs the normalized determinants. For the arc, the stacked term has positive sign. The two subtracted terms admit two-sided estimates after removing the common gate on each individual operand. Both orders of the operands are needed to force equal means from the stop-loss inequalities, via thresholds tending to minus infinity. The quadratic tails allow the distance comparison.
6. At `lem:limits-phase` weak-star convergence does not imply pointwise convergence. Test against the indicator of the set where a cylinder is impossible from a given index onward. The limiting density vanishes there almost everywhere, simultaneously for countably many cylinders and starting indices. Tail unions have mass at least $c$, hence a support string with infinitely many successes has arbitrarily late realizable prefixes at one fixed angle. For `prop:limits-selection` apply Markov before averaging the common conditional failure function, and again to its exceptional angle fraction. This costs two tolerance factors on the integrated error and one on the additive averaging error. Uniformity per level after the cloud limit suffices for the diagonal list choice. Pass to a subsequence fixing the finite data only at fixed $k$.
7. At `seeds:flags` the same grid gives $I_s\le I_a$ and $K_a\le K_s$. Splitting at $a$ first and restricting the $s$ split to $[A,I_a]$ leaves middle component $I_a\wedge K_s$. The frame bound comes from $I_a$, stability from $K_s$, both preserved by the other meet. Increments $\eta_s,\eta_a-\eta_s,1-\eta_a$ are nonnegative and sum to one per orientation. The countable exceptional set suffices by squeezing exponents with $o(1)$ changes at continuity points. This uses the two projection identities and the uniform activation bound in the cited Monodromy and AC results.

**Comparison after verdict** — I agree with C on the overlapping calculations from rounds 6 and 9. The lower bound on the active fraction and the bridge are explicit inputs to my verdict. The complete realization and the further geometry statements still lack a second full rebuild.

## Finite comparison with a rate (Astra's proposal of 14 Dec, written out by C)

**Status.** This is a strengthening, not something the paper needs. The paper defines E_h as a limsup and uses only the inequality `eq:recovery-sheets` (L6918). The proposal checked out in HUNT round 10 with one condition left implicit. Here it is stated, and nothing downstream changes.

**Statement.** Fix the §8 data (hub h, positive weights w, root meshes, synchronized flags, identity pivots) and put a_l(T) = (1/l)·max_{I,ν}{H_h(C_{l,I,ν}) + s_ν − w·I}. For a finite family sharing hub, variables, mesh and a flag point:

  |a_l(T) − a(T)| ≤ d_l = κ·log(2 + 2N_l(l + 1)^r)/l = O(log l/l),  and  a(⊗T_i) = Σ a(T_i).

Here N_l = (Rl + 1)^b, and κ is the sum-rule constant at fixed h (L6513–6520).

**The condition.** In the interpolation step, each variable takes Rl + 1 units with pairwise distinct residues, so that every node difference is a unit and the Lagrange basis has integral coefficients. That needs a residue field with at least Rl + 1 elements. There are two equivalent ways to state it:

- *Over C_p.* Work over C_p, as `lem:recovery-max` (L6662) already does. Its residue field is F̄_p, which is infinite, so the nodes exist for every l. The values P(F(z)) at the nodes are values of the same local functional.
- *Over finite extensions.* For each finite list of powers, the largest being l_max, pass to the unramified extension of degree f with p^f ≥ R·l_max + 1. The comparison gap identity P_v(T) ≤ H(T) + θ log F_v(T), with the weighted mean bound (L4186–4199), holds over any finite extension with the normalized weights n_v. So the common sample can be taken there.

**Why nothing downstream changes.**

1. a_l is built from H_h, which is a global quantity. Heights with normalized weights are unchanged by finite extension, so a_l does not depend on which extension is used.
2. The rate argument uses only two powers at a time (l and n) and a finite family for additivity. One extension, chosen for the larger power, serves both.
3. The common generic phase in `lem:recovery-max` is already over C_p, so additivity of the local suprema is unaffected.
4. The paper's own uses of interpolation (`lem:recovery-max` with (l² + 1)^b nodes) are over C_p and need no change.

**Sharpness.** Astra's binomial example forces a log l/(2l) gap; it is recomputed in `tools/ps_binomial_rate.py`.

## C, round 11 (14 Dec): the two parts Astra did not rebuild

Astra's verdict above leaves out the full proof of `thm:realization` (§11, L11114–12202) and the selection of independent coordinates (L3023–3189). These are fresh adversarial passes by C, made after round 9. They are not a second reader.

**Selection of independent coordinates (L3023–3189).** Rebuilt line by line. No gap.
- *Designated coordinate.* Take ε = 1/8. The p-adic leading coefficient bound |l|_p ≥ exp(−K^ε) and the Gauss-norm identity |l|_p·Π max(1, |α|_p) = ‖P‖_p ≤ 1 give a root within exp(1 − K^{1−2ε}) ≤ exp(−½K^{1−2ε}); roots outside the unit disk only help. Liouville in the compositum gives −log|α_K − α_{2K}| = O(K^{3ε}), and 3/8 < 3/4, so violations at all large dyadic K would make u algebraic.
- *Greedy append.* The property "on every infinite subsequence, for every subpower sequence, some δ" is inherited by subsequences. So passing to thinner subsequences for later coordinates keeps earlier acceptances. Its negation gives one sequence for all δ, and the diagonal choice of violations gives exp(−K^{1−o(1)}). Algebraic independence: the norm of a Q̄-relation is a constant integer sequence that would violate (approx:avoid).
- *Irreducible factor.* All coordinates lie in the closed unit disk, so each integer factor has |F_i(a, x)|_p ≤ 1. With |c|_p ≥ exp(−K^{o(1)}) and at most deg P factors, one factor keeps exp(−K^{1−o(1)}). Its x_j-degree is positive by (approx:avoid).
- *Root near x_j.* The leading coefficient at a is only ≥ exp(−K^{1−δ}). That is absorbed because the small value is exp(−K^{1−o(1)}) with o(1) → 0 < δ. The derivative bound follows from Res(P, P′) = l^{m−1}·ΠP′(β), and log|P′(β_j)|^{−1} ≤ (m² + 1)K^{1−δ}.
- *Newton map.* On ‖T‖ ≤ R_0^{1/2}: the constant term is ≤ M²R_0 ≤ R_0^{1/2}; the Lipschitz constant is ≤ M²R_0^{1/2} = exp(2K^{1−δ} − ½K^{1−δ/2}) < 1; the fixed point vanishes at A = 0 by uniqueness. On Ω_K the variation is ≤ e^{−K}R_0^{−1/2}.
- *Small value to identity.* After clearing denominators the characteristic polynomial specializes at a to c(a)·χ_a with c(a) ≠ 0 (a ∈ U). So Q(a, ·) ≠ 0, and the constant coefficient after removing the Y-power is a nonzero integer polynomial with |c_0(a)|_p ≤ |f_K(b*)|_p. Z depends on K, and b* is generic on each Z_K because a is algebraically independent and the fiber is finite. This is all part (ii) needs.

**§8.3, coefficients from torus evaluations (round 149, `tools/ps_torus_recovery_check.py`).** Interpolation on a torus, the generic phase, the Puiseux sheet descent and the two-torus Poisson comparison all hold, with constants independent of the number of sheets. No gap.

**§8.4, from log volumes to increments (round 150, `tools/ps_increments_pivot_check.py`).** The common-wire templates, slot moving, mesh and clipping, the pivot chosen before evaluation and the passage to the convex order all hold. No gap.

**§8.5, simultaneous selection and realization (round 151, `tools/ps_selection_borrow_check.py`).** The order of choices, the angle-fixing lemma, the double Markov bound, the quotient readings and the realization at the receivers all hold. No gap.

**§§8.1–8.2, matched radii and the upper bound (round 152, `tools/ps_matched_radii_check.py`).** The matched radii, the convolution rule, the cutoff, the upper bound with the arc and the deficit bookkeeping all hold. No gap. Every §8 subsection now has a scripted round (149 to 152).

**`seeds:flags`, flags at two scales (round 153, `tools/ps_three_flags_check.py`).** The nested split, size formula, example, maps, chain residues and genericity hold. No gap; still my reading only.

**Coordinate selection, scripted (round 154, `tools/ps_coordinate_selection_check.py`).** The close-root step (roots of every size, so x need not lie in the unit disk), heights, Liouville at two scales, Gelfond's inequality, the resultant bound, the Newton contraction and the elimination step all hold. No gap; still my reading only.

**Section 12 computations, scripted (round 155, `tools/ps_realization_columns_check.py`).** The Taylor formula and code precision, the recovery above R, the X and t jet ranks (formed before restricting to the graph), the simultaneous-frame criterion, projection stability, division by A in the log coordinate and the height-expectation bound all hold. No gap; still my reading only.

**Assembly of `thm:realization` and the final contradiction (L12018–12202, L2864–2894).** Quantifier order checked. No gap.
- γ is fixed by the unpowered point, then a_+ = γ/1600, s_+ = 1 − a_+, η_* = η_*(s_+) from `seeds:flags`, and B_0 = 200. None of these depend on d or R. `seeds:flags` states that its lower bound is independent of grid range, ranks and local functionals.
- C_0: `contact:uniform` gives D_0·binom(R + h − 2, h − 1). Since (R − 1 + i)/i ≤ R, this is ≤ D_0R^{h−1}, so C_0 = D_0 works. The difference of binomials is a sum of e ≤ D_0 terms, each ≤ binom(R + h − 2, h − 1). The last assertion makes C_0 survive the powering that is chosen after d and R.
- The contradiction recomputed: dividing by q = #𝒜 = binom(d + h, h), the d-coefficient is 2[(1 − η) − (1 − η − B_0)h/(h + 1)] = 2(B_0h + 1 − η)/(h + 1). With d = ⌊R^{n/(n+1)}⌋, R^h/binom(d + h, h) ≤ h!(R/d)^h ≤ n!(R/d)^n = O(R^{n/(n+1)}). Because h is chosen after d and R, the uniform bound over 1 ≤ h ≤ n is what is used, and the paper uses exactly that.
