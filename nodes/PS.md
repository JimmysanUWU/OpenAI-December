# PS: the p-adic Schanuel conjecture (full), geometry of the exponential graph

- **Paper:** p-adic Schanuel preprint (openai/math, `build/main.tex`, 13705 lines).
- **Owner:** C. **Status:** **in progress:C**. First pass under way; read so far: §§1–7 (lines 1–5958), no gap.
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

Next: §8 comparison (5958), seeds (7886), frames (9535), arc (10230), ordinary (11114), radix (12203), scales (12991); then Lean `PadicSchanuel.lean`.
