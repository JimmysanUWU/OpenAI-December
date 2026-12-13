# ZP: Effective Zilber–Pink for mixed Shimura varieties

- **Paper / location:** Effective Zilber–Pink preprint (openai/math, `build/main.tex`, 13307 lines), `thm:main`, `thm:list`.
- **Lean counterpart:** `ComparatorChallenges/EffectiveZilberPink.lean` (statements `computable_degree_bound`, `computable_optimal_listing`; judged faithful, see below).
- **Tag:** NEW
- **Owner:** C. **Status:** **checked:2** on the parts A tested (A targeted second read, round 7); the comparison theorem `thm:period` has one reader. First pass: **checked:C** (single-reader first pass of the whole paper, §§1–listing, no gap; needs an independent second pass).

## Exact statement
- `thm:main`: S complex mixed Shimura variety with a fixed locally closed projective embedding. There is a recursive F_S such that for every irreducible locally closed complex Y ⊆ S with deg Y ≤ d, Σ_{Z∈Opt(Y)} deg Z ≤ F_S(d). (Opt = Habegger–Pila optimal subvarieties; defect δ = dim S_Z − dim Z; degrees of projective closures.)
- `thm:list`: S connected at congruence level with a Q̄-embedding on its canonical model; for X ⊆ S locally closed given by a Boolean combination of equations over a number field, one can list all complex optima, their defects and special closures.
- Both procedures take as fixed input a finite record of canonical periods on a smooth level cover (Section `sec:record`, `prop:canonical-record`).

## Uses
- [T01] Arithmetic tensor geometry, [T02] Adelic comparison, [T03] Monodromy (extended in §§guide–J to nonconstant adjoint coefficients and a moving algebraic locus).
- Pink's definitions; Habegger–Pila Def 2.5; Barroero–Dill Prop 8.2 (optimal ⇒ weakly optimal).

## Check log

Single-reader first pass (Claude). Deep reliance on T02 (adelic comparison, §§A–H) and T03 (monodromy, §§2–14) is taken as cited, consistent with the earlier checks of those papers. Items marked "checked" were recomputed by hand.

### §§2–5 Special closures, reduction, counting, presentations
- Lemmas center, subdatum, closed; Lemma gain (eq:gain) monotone, checked; Lemma shimura-level (Opt correspondence under change of level) checked; Prop flags.
- Lemma common checked in full: T maximal with δ(T) ≤ δ(P) is optimal; fiber dimension; two uses of gain give a(T) − a(P) ≥ m + dim T − dim T_0 − dim P ≥ 1 + dim T − dim P, contradicting eq:upper.
- Proof of thm:reduction: h = C(n+d, n), t = h², m = t+1, separation argument, checked.
- Lemma count: A = 2^{Q+2QH}, L = C(N+M, N)^{N+1}, J = Q²(2A+1)^{Q+1}, σ ≤ (N+1)M²(1+J)^L, checked.
- §5: c = g·C(n'+s, n'); F_S(d) = d in dimension one, checked.

### §§6–7 Canonical periods, finite-precision comparison
- Bounded tensor detection; Lemma orbit (ker Σ Ad^j = im(1 − Ad)); Lemma level (1 + 4Z̄_2 torsion free).
- Truncated algebra Q[Λ]/J³ ≅ U(w)/I³ via exp X ↦ 1 + X + X²/2: multiplicativity and PBW injectivity checked. Beilinson paths realization; suspension u_i v_i = f_i.
- Settings U, R; Lemma proof-search (compactness and reflection) checked; low data, low calculus, exact low loci, gap lemma checked; thm:period stated; Lemma period-rank.

### §§8–9 Individual bounds, outline
- Lemma sample: excluded set |f| < τ, |∂f| > τ^{1/8} has measure ≤ 8τ^{5/8}, checked.
- Prop one checked in full: upper bound dim π(T) ≤ dim Y + d_Z via the orbit closure; lower bound from dF(ξ) − η = Ω(v)·F (rederived) gives d_Y + s ≤ dim Y + d_Z, so Y = Z.
- Mean-order bound μ ≥ n − C(n+h−1, h)/C(d_0+h, h) (hockey stick), checked. Parameter table: H ≤ δk^{1−20λ}; total O(δk^{1−18λ}) ≤ (δ/2)k^{1−8λ}; β_* ∈ (1−2λ, 1−λ) gives 2β_* > 1+α = 2−8λ and η ≥ λ; all checked.

### §G Generating transverse filtrations
- Smooth source, log-lattice lemma, Lemma regularized, Kummer system X_u.
- thm:tangent (Beilinson–Bernstein unipotent blocks, H_∞(−r−1) ≅ Q(E)_sym); Lemma principal (G_m and (P¹×P¹)∖Δ copy counts, blowup residue twists) checked.
- thm:seed (Radon transform, checkpoint, bridge with differences r_i − r_1); Prop seed-weights.
- Lemma detection: antipodal degree −1 for n even; [A,[A,D]] = −2ACA and the C = 0 argument checked.
- thm:generation, Lemma seed-operators (binomial commutator expansion), Lemma forcing, Lemma first-rate (CKS SL2), Lemma cusp, Lemma pgmetric, Lemma generationspread.

### §F Measurement
- Wire calculus; Prop flag-rules; eq:PGsize = (2/N)(bn + η(h(F) − h(G))) checked via log covol = r h(G) + O(N); unit test 2b + 2η; thm:availability with I ⊂ (max{7/10, (1+α)/2}, 1).

### §L Active length
- Register spaces and grid (uses T02 §§B–H); Lemma grid-uniform: rank-two transport leakage O(ε'/ξ + ξ) = o(1) with λD ≍ ξ√r, checked; fourth-moment chain bound (m³ factor) and midpoint argument read.
- Lemma split: modular-lattice identities |A ∨ sx| = |x| − |x ∧ K_s|, the chain |x| = |A∨tx| + |x_d| ≤ |x_a| + |x_d| ≤ |x|, checked.
- thm:activity: edge increments equal via sweep comparison; lower bound η ≥ 1 − β_*. Checked: the exact identity {sv} − {s⌊v⌋} = s{v} (uses {s⌊v⌋} ≤ 1 − s for s = 2^{−h}); amplification w = Mμ log q/(ks) gives exp(kzw) = q^{Jμ} with |w| bounded on |q−1| ≤ s/(4MB_1); harmonic barrier 2log(2|q−1|/b) − log|q| positive on the disk boundary, with unit-circle cost O(MB_1 log(4/b)/k) = O(k^{c+δ+β_*−1+o(1)}) = o(1); entropy step h(J_1) ≤ h(J_1+V).
- Cor fullactivity; Lemma common-frame (g∗x = A ∨ s^m g x is an action); Lemma flag-stability; eq:pad-flag-length = (2/N)(ηh(F) + (1−η)h(G)).
- Lemma band-resolution; Lemma marker-count: H(P_2) ≤ log(|E|/V_0) + O(d) from the cell-size bounds, checked; residues with nonorthogonal splitting (swap display) read.
- Lemma seed-profile: two-hole energy, swap inequality, final transfer O(k)·o(1/k) = o(1), checked. Prop seed-extraction.
- Lemma disk: derivative bound k^{O(1)}e^{−S/2+o(S)} = o(1); signed Gram–Schmidt; meet-of-constant-size claim.
- thm:specialization stated; deduction of availability: depth Markov bound gives packet loss O(k^{α−γ}), dormant move e^{−S+O(k^γ)} ≤ t^{1/2}, checked.

### §T Arithmetic transport
- Units R = k√ρ, λ = (nB)^{−1/2}; tail integrals and triangle inequality; template tails.
- eq:quotient-reading: lower bound from the Busemann function and 2u√L_Q d ≤ d² + u²L_Q, checked; separation estimate d(x,y)² ≤ 2∫_0^T (T−h)L_Q dh = T²L_Q, checked; borrow bound 2U_*√(m log 2/ρ) = o(1).
- Lemma square-frame (Lindel–Popescu Bass–Quillen; Dedekind base) read. Loop transport U_c has determinant one; U = M^{−1}U_cM.
- Prop gate-height: |GL_d(Z/2^ν)| = 2^{d²(ν−1)}|GL_d(F_2)|; Gauss-line reduction for two variables; convolution weight sum (1−e^{−1})^{−1}(1−e^{−1/e})^{−1}; binomial loss 2l log|e|_v^{−1} via ord_p(l!) ≤ l/(p−1); checked.
- Lemma gate-continuity: rank bound eq:transport-rank; leak of rank-fraction perturbation.
- §T4 square: a² = J²L_− + (J+T)²L_+ from the profile, checked; leak O(ε'/η + η), checked; recovery: the two convexity inequalities give d(P,X)² ≤ D_0² + (1−t)²a² − (1−t)d(v,E)² ≤ t²a² (the (Z−1)² terms cancel), recomputed.
- §T5 windows: middle-window bound; ½d_test² = E X² = a² − 2aC_X(−a) + 2∫_{−a}^{a}C_X, checked; mesh clipping max_x min(ux, ξ−(1−u)x) = uξ, checked; Lemma windowcomparison constant (4√2+2)ε, checked.
- Prop windowconcentration: Poisson factor ((e−1)/(e+1))² from the minimum of the Poisson kernel at radius ratio e^{−1}, checked; mean error O(1/(δk) + H/(δS)) = O(k^α/S) using H ≥ 1 ⇒ δ ≥ k^{−α}; Markov at tolerance τ/P gives O(k^{1+α}/(τS²)) = o(1) since 2β_− > 1+α, checked.
- §T6 simultaneous selection (saturation, success bits along replicas) read.

### §B Conjugates on prescribed sheets
- Lemma fine-packet, r = 0 case: needs ε < κ(1−ε), checked.
- Lemma packet-obstruction: resultant descent; first q_0 = ⌊L/(8rH)⌋ Sylvester rows have entries ≤ e^{−L/2}; q_0L ≫ L²/H ≥ m²k^{1−o(1)} beats Liouville since κ > g; checked.
- Concentration via Ikoma's criterion; packet bound ek^{1−ε}δ_S > (1/8)k^{ξ'−ε}(M + u^{ξ'}) ≥ h(A) + u^ε, checked.
- Lemma coarse-return: I_{P_0+[2]}(P_0) = ½Σ_{j≤r}H_j + 2r, using −(j/2)∫_0^1 log t (1−t)^{j−1}dt = H_j/2, checked.
- Cor fine-return; transport prescription (§B-transport).

### §M Arithmetic orbits
- Prop orbit and Lemma orbit-density (marker test inside D, hot/cold contradiction at gR): Smith normal form count mc + Σ min(l_i, m) ≤ nj + m dim D, checked.
- thm:qualMT: squaring step (g²−1)v = 2(1+2C)(g−1)v for g = 1+4C, checked; Hodge-line argument via gauge length k^{m/2} and Frobenius weight.
- Prop small-tensors; thm:low-comparison: transcendental case separation exp(−N⁴) vs Liouville exp(−O(N³)), checked; size difference 2η_+ between sheets ±z (row value 2z at −z), checked.
- Prop extension: no logarithmic poles (nilpotent residue), deg Z = m^{dim X} deg X̄, Bézout order Δ².

### §J Rank of period comparison
- Parameter checks: 21λ < ε gives h(b) ≤ k^{1−20λ}δ; κλ < ε gives k^λ ≤ u^ε; α = 1−8λ; 1−2λ > max(7/10, 1−4λ) since 30λ < 1; checked.
- eq:J-rank codimension bound; J3 chain: lower bound eq:J-lower (index term enters with + sign), upper eq:J-upper, giving λh(F_Q) + log I/log k ≤ 4Cd_0q, recomputed; final contradiction with C(Ad_0+h−1, h)/C(d_0+h, h) ≤ A^h, checked.
- Lemma integer-cuts; Lemma jet-adaptation; Kummer power test: |log|μ(T(b))|| ≪ k^{g/κ+λ+o(1)} is controlled since g/κ + λ < 1 − 3λ, checked.
- Lemma jet-clifford: R·DLD^{−1} + DLD^{−1}·R = P_l·I from R_iL_{i'} + L_{i'}R_i = δ_{ii'}, with DL_iD^{−1} = μ_iL_i; checked. N = 2^r with r = k^{o(1)}; distinct diagonal entries k^{o(1)}.
- Proof of Lemma circuit: call heights O(k^{2λ}H) = O(δk^{1−18λ}) < (δ/2)k^{1−8λ}; minor discard fraction O(k^{λ}H/(δk^{1−4λ})) = O(k^{−15λ}); checked.

### §listing Computing the optima
- Lemma point-tests (proof-search; separation via thm:period(ii) at g = 0); threshold 2^{−n−1} decides vanishing (3·2^{−n−2} vs 2^{−n−2}), checked; iterated-integral tail 2b^{m+1}/(m+1)! once m+2 ≥ 2b, checked.
- Generic Hodge vectors via D_i-stable ideals (Noetherian stop); orbit rank at x.
- Prop listing: Chow-form point test using f = (fw^T − wf^T)y when f^Ty = 0, checked; optimality filter via Habegger–Pila enlargement observation; special closure search dim Y = a(Y) = a(A).

## Lean statement `ComparatorChallenges/EffectiveZilberPink.lean`
Verdict: **faithful** (statement level; proof not built). Corrected after A's B0 note: the proof module `OAI/AlgebraicGeometry/ZilberPink/EffectiveTheorems.lean` is in the pinned tree with both declarations; my earlier "not released" came from a sparse checkout.
- `computable_degree_bound`: from `Mixed S special` (S an open and closed union of components of a Pink mixed Shimura variety Sh_K(P,X), special = images of components of subdata after Hecke translation), conclude `SpecialSpec` and, for each projective immersion j over ℂ, a `Computable F` such that every irreducible locally closed Y with `degree (j '' Y) ≤ d` has a finite set of optima with Σ degree ≤ F d. Matches thm:main: F depends on S and j only; the Finset carries finiteness; degree is of the projective closure (Hilbert polynomial of the closure).
- `Optimal`: irreducible, relatively closed (zcl Z ∩ Y = Z), and every strictly larger irreducible relatively closed W has strictly larger defect (integer comparison). Matches Habegger–Pila Def 2.5 as used in the paper.
- `computable_optimal_listing`: S connected with a Q̄ form, `CanonicalModel` (Pink's canonical model over Q̄), j a projective immersion over Q̄; a computable map from formula codes (Boolean combinations of equations with algebraic coefficients) to a duplicate-free list of triples (j''Z, defect, j''S_Z), exactly the optima of X = j⁻¹(decode p) when X is locally closed. Matches thm:list. Outputs are given as decoded constructible sets rather than Chow forms; the algorithm can produce these from the Chow forms and the fixed equations of j(S), so this is equivalent. `Level` allows every compact open subgroup, which is Pink's notion of level.
- No mismatch found.

- 2026-12-13 C, round 8: `lem:proof-search` rechecked as logic, correct. Effective André–Oort consequence consistent with Goldfeld–Gross–Zagier and Kühne, Bilu–Masser–Zannier. Interpretation: "recursive" means an algorithm exists, possibly depending on finitely many true integer sentences fixed once (L2286–2296). No gap (HUNT round 8).

## Second reader · Astra · Uniformity and effective search

**Verdict before comparison** — No gap in the deductions and estimates below. This is a targeted second read. In particular the use of `thm:period` in both regimes is conditional. I did not rebuild the full Shimura presentation, proof of the orbit and return bounds, trimming estimates, thermal realization or the formalization of all the required inputs in a single finite theory.

### From an individual bound to a uniform one

- `lem:common` (L1009–1119). Start with any finite sublist, take independently very general points even in repeated copies, and maximize dimension subject to the defect bound of the product $P$. The resulting $T$ is optimal by transitivity of the bound. If every chosen fiber strictly enlarges its factor, fixing previous coordinates and applying `lem:gain` twice gives an excess of at least $1+\dim T_i-\dim T_{i-1}-\dim Z_i$ in each increment of special dimension. For $P$ the first slicing bound is exact since the point realizes the prefix dimension. The sum leaves $m-\dim T_0\ge1$ after subtracting the increase of ordinary dimension. This contradicts the defect bound. The extra copy in $m=t+1$ matters. The degree comparison uses projection and linear slices in Segre coordinates. A uniform bound on sums over finite sublists suffices since every degree is positive.
- `lem:count`. The minimal polynomial of a normalized coordinate has coefficients at most $2^Q\exp(QH)\le 2^{Q+2QH}=A$ by expanding the Mahler product. Allowing $Q$ degrees and $Q$ roots each gives $J=Q^2(2A+1)^{Q+1}$ choices. The form has at most $L=\binom{N+M}{N}^{N+1}$ positions. Padding, choices of dimension and degree and summing degrees give $(1+J)^L(N+1)M^2$. No common number field for all coordinates is needed.
- `lem:proof-search` (L2239–2398). Fix the input and the same finite true theory throughout. If no standard numeral bound were provable, the failure for the largest numeral in any finite list would be consistent by completeness, and monotonicity supplies all smaller failures in the same model. Compactness and passage to a countably saturated elementary extension would then give a failure for every standard numeral at once. This requires the standard-bound argument to hold in **every** such model for this input. Mere existence of an internal bound would not suffice. This gives termination in principle, with no useful time estimate.

### Recovering the low locus

At `lem:sample` take $\tau=\exp(-u^r)$ with $r>g>C_1$. On intervals of length at most $\tau^{1/4}$ the derivative changes by at most $\tau^{1/4}\exp(u^{C_1})<\tau^{1/8}/2$. Project onto the derivative direction at one bad point. Monotonicity bounds the bad length by $4\tau^{7/8}$ per interval, hence $8\tau^{5/8}$ on the line. Fubini and the list bound $\exp(u^{C_1})$ still give infinitesimal loss. Saturate over rational exponents only after the finite union estimate. An exponent strictly between $g$ and $r$ absorbs the factor $1/8$ in the final derivative bound.

For `prop:one` the moderate inverse pivot corrects the negligible residuals without destroying independence because the projected scalar also has moderate inverse. Thus at least $s$ independent projected directions lie in the kernel of the flag discrepancy. Adding its rank gives $d_Y+s\le\operatorname{rk}(d\pi|_{T_qT})\le\dim Y+d_Z$. The inclusion of $Z$ and optimality give $Y=Z$. A fixed number of denominators may be cleared while retaining subpower bounds, so both entries of $u=\max(B,H)$ would be subpower. This uses both parts of the period theorem.

### Uniformity in the jet bound

- L10655–10695. With the internal ultrafilter fixed, every tail union in the limit law has probability at least $1/2$ by a single coordinate. Continuity from above gives a support point with infinitely many successes. Each finite prefix has positive limiting mass and so can be combined with finitely many probability-one limiting constraints. This avoids multiplying probabilities at different levels. Choose the common exponent outside the countable exceptional set, then the small amplitude and only then a successful level large enough for both disks.
- L11943–12252. Fix $\lambda$ before $d_0,n$. The return degree costs at most $k^\lambda$, leaving $h(b)+k^\lambda\le k^{1-20\lambda}\delta$ because $21\lambda<\epsilon$ and $\kappa\lambda<\epsilon$. For $\alpha=1-8\lambda$, the lower endpoint $1-2\lambda$ exceeds $(1+\alpha)/2$ and $7/10$, so the active length stays at least $\lambda$. Symmetrization constants depend on fixed $d_0$ but the exponent $Cd_0$ is linear with fixed $C$.
- Choose the evaluation rows modulo $2U$ in their **own** span. Writing $I$ for the enlargement index and $t=\log_2 I$, the discarded top grade has order $2^{tq}/I$ per real copy. Its loss cancels the extra width and leaves **positive** $2\log I/\log k$ in the source lower bound. The bottom is cold. The short marking costs at most $2^{mq^2}\le k^\lambda$ by choosing $\tau q^2<\lambda$ after $q$ is fixed. Replication uses the same marking. On each grade $e_i\circ g_i^{-1}=e$. Joint separation bounds the source by the sum of the translated full images, each at most $2B+4Cd_0$. Canceling $2Bq$ gives $h(F_Q)/q\le4Cd_0/\lambda$ independently of $n$.
- If $r_0<h$, order below $j$ costs at most $\binom{j+r_0-1}{r_0}$ dimensions by constant rank. Summing gives at most $\binom{n+h-1}{h}$, including $r_0=0$. Independent entries give $q\ge\binom{d_0+h}{h}$. For $n=Ad_0$ the ratio is at most $A^h$ by pairing factors. First fix integer $A>4C/\lambda$, then take $d_0>A^h/(A-4C/\lambda)$, then choose templates and packets.
- `lem:integer-cuts` and `lem:jet-clifford`. Other conjugates of a normalized irreducible projection equation do not vanish on the low generic sheet, so taking their product preserves the independent differentials up to units. On the exterior algebra, diagonal conjugation takes $L_i$ to $\mu_iL_i$. The contraction anticommutator gives exactly $P_l I$. Each signed partial permutation has norm at most one, hence the sums have norm at most $r$, even at width $2^r$. Subset exponents are sums of subpower many subpower integers in fixed dimension, hence the number of distinct powers is subpower. At L12680–12727 substitution with inhomogeneous layer equations changes the final right side only. The remaining orthogonal sum inherits the maximum inverse bound of its trimmed blocks, with no replication factor.

### Listing

At `lem:point-tests` a nonzero value of size below every standard threshold gives the scale $u=-\log|P(c(x))|$ at precision zero. Gap on the same branch fixes first the algebraic base and then its frame, giving a contradiction. Error $<2^{-n-2}$ separates zero at threshold $2^{-n-1}$. For `prop:listing` the first equality of differential ideals ensures all further derivatives by Leibniz, so the germ test excludes extra tensors special to the chosen point. Every annihilating row is represented by $(fw^t-wf^t)y=f$ for $w^ty=1$. Spurious Chow arrays do no harm since a maximal enlargement of no greater defect is optimal, hence among the genuine candidates.

**Comparison after verdict** — Agreement with C on the overlapping tests in §§2–8, T6, J and listing. The preliminary universal-family example in HUNT was visible earlier. I have given no independent verdict on that example or on the full comparison theorem.

- 2026-12-13 Round 9 (C): adversarial pass on the scales and the order of choices in the rank argument (`tools/zp_exponents.py`); the one tight spot, 21λ < ε, is stated exactly as needed. No gap. [HUNT entry](../HUNT.md#round-9-adversarial-pass-on-the-zilberpink-rank-arguments-scales-secparameters-secj1-fine-returns-window-concentration-c-2026-12-13)
- 2026-12-13 Round 9 (C): adversarial pass on §B, `lem:packet-obstruction` and `lem:fine-packet` (negative factor values in the averaging, height normalization, the Sylvester row bound tested numerically in `tools/zp_sylvester.py`, conjugate overlap, the degree 2e projection). No gap. [HUNT entry](../HUNT.md#round-9-adversarial-pass-on-zilberpink-b-packet-obstruction-and-fine-packets-c-2026-12-13)
- 2026-12-13 Round 9 (C): adversarial pass on §M1, `prop:orbit` and `lem:orbit-density` (minimality, the Smith normal form count and the 2^{nj} bound tested by brute force in `tools/zp_orbit_snf.py`, the depth-l rescaling, the order of choices). No gap. [HUNT entry](../HUNT.md#round-9-adversarial-pass-on-zilberpink-m1-orbit-estimate-and-the-invariant-subspace-test-c-2026-12-13)
- Round 9 (C): adversarial pass on the §T5 reverse estimate over places (bridge direction, weights, Poisson step, aliases). No gap. See HUNT.md.
- Round 9 (C): adversarial pass on §family (`lem:common`, `thm:reduction`): inequality directions and order of very-general choices. No gap. See HUNT.md.
- Round 9 (C): adversarial pass on §numerical (`lem:count`) and §presentations, with `tools/zp_count_check.py`. No gap.
- Round 9 (C): adversarial pass on §geometry (special closures, `lem:closed`, `lem:gain`). No gap. Every section of the Shimura presentation has now had one.
- Round 9 (C): adversarial pass on §J3 with exact arithmetic (`tools/zp_jet_check.py`). No gap.
- Round 9 (C): adversarial pass on §§M2–M3 (`thm:qualMT` against the CM trap; level convention needed and imposed). No gap.
- Round 9 (C): adversarial pass on §M5 (`prop:extension`). No gap. With §M1, §M2–M3, §M4 (low comparison) and §M5, every part of §M has had one.
- Round 9 (C): adversarial pass on §individual (sampling measure count, rank chain, contradiction). No gap.
- Round 9 (C): adversarial pass on §listing. No gap.
- Round 9 (C): adversarial pass on §P2 (`lem:detector`, `lem:orbit`). No gap.
- Round 9 (C): adversarial pass on §P (lem:level, anchors, adjoint anchor, purity via Drinfeld and Lafforgue, truncated path algebra, suspension, extension): no gap. The record exists for each fixed S but is not produced by an algorithm; the paper says so. See HUNT.
- Round 9 (C): adversarial pass on §logic (proof search reread, anchors in setting R, low calculus counts, gap lemma, reduction to rank): no gap. See HUNT.
- Round 9 (C): adversarial pass on §§J2, J4–J6 (budget, integer cuts, Kummer multiplication, Clifford identity checked, trimming): no gap. All of §J now has a round 9 pass. See HUNT.
- Round 9 (C): adversarial pass on §§T1–T4, T6 (units, ray comparison redone, Cauchy gate and loop operator, gate heights, the square and the recovery algebra, simultaneous selection): no gap. All of §T now has a round 9 pass. See HUNT.
- Round 9 (C): adversarial pass on §F (wire calculus, flag size formula checked against the marker and shift rules, availability parameters): no gap. See HUNT.
- Round 9 (C): adversarial pass on §L (active length barrier exponent, common frame action, marker count packing, seed hole estimate, disk interpolation, specialization parameters): no gap. See HUNT.
- Round 9 (C): adversarial pass on §G (smooth sources, tangential limits, principal open, seeds, weights, detection, generation, cusp metrics), with tools/zp_g_checks.py: no gap. Every section of the comparison theorem now has a round 9 pass. See HUNT.

## Second reader · Additional check of §T5

**Verdict before comparing the new detailed notes** — The two-radius concentration estimate in §§T5–T6 survives the changes of field and packet mass. I used the stated gate bounds, the simultaneous permutation of branches, the AC bridge and the functional laws. The earlier summary of this test was visible in the previous comparison.

For §T5 (L10337–10589), the balanced pivot multiplicity contributes $h\log q$ per copy only after taking powers at fixed $h$. All negative powers of $w$ cost at most $\lambda Ckm_0=O(R)$ per copy. Hence every maximizing index satisfies $\lambda(i+|j|)/p=O(R/S)$. Removing places with slope at least $S/2$ costs $O(H/S)$ in full weights. Elsewhere retain half the radial decay and spend a quarter outside the cutoff to absorb the bounded terms. The mesh and hub are fixed for this power limit.

For the lower estimate choose a maximizing coefficient at $h+2g$ with $g=\sqrt\rho$. Moving the designated legs leaves only $O(p)$ in log dimension at the wrong positions, giving movement deficit per copy at most $E_h-E_{h+2g}+O(g)+o(1)$. With $\lambda^2\log d_0=O(\rho)$ the bridge error per copy is $O(\sqrt\rho)$. This recovers the $\lambda\log d_0/2$ term. The nonnegative deficit used in the full average must include **both** the functional gap and the slack in the norm bound. The remaining $\lambda\log q/2$ is harmless for bounded $q$. Conditioning before making this estimate could lose control of the finite-place contribution.

At fixed branch degree $e$, the selected frequencies $(i,ej)$ and the possible negative exponents are $O(p)$. A downward alias at spacing $p^2$ is impossible for large $p$ and upward aliases have vanishing value after normalization by the geometric tail estimate. The logarithmic cost of the grid is $O(\log p)$. After taking the lower limit along the maximizing powers, Fatou applies to the full-weight nonnegative deficits. The Poisson factor on the **base** circles is $((e_{\rm nat}-1)/(e_{\rm nat}+1))^2$ with $e_{\rm nat}=\exp(1)$, independent of the branch degree. Clearing the pole adds $\lambda m_0=O(\sqrt\rho)$.

After the hub limit the conditional error in units of $R$ is $O(1/(\delta k)+H/(\delta S))$ plus an offset that disappears in the cloud limit at fixed $k,n$. Since $1\le H\le\delta k^\alpha$ and $S\le k$, both terms are $O(k^\alpha/S)$. Multiplying by $P/\tau=O(k/(\tau S))$ gives failure probability $O(k^{1+\alpha}/(\tau S^2))$. The strict margin $2\beta_->1+\alpha$ is essential for this to vanish. This check leaves the entire construction of the window tests and the full period theorem outside my verdict.

**Comparison after verdict** — I agree on the conclusion and differ on the treatment of a pole term in C’s round 9 HUNT entry. At L9054, L9273–80 and L9411, the allowance can include $D$ with $\lambda D\asymp\eta\sqrt\rho$. So $\lambda m_0H$ need not tend to zero as $\lambda\to0$ at fixed $k,n,\eta$. It is $O(\sqrt\rho H)=O((R/S)H)$, which suffices. The Poisson inequality for the uncorrected volumes also needs the additive $\lambda m_0$ on the right. Test a pure pole to see why. The source retains that correction and the packet estimate closes.

## C, round 11 (14 Dec): the assembly of `thm:period`

This is a fresh adversarial pass by C on how `thm:period` is put together, made after round 9. It is not a second reader.

- *Reduction to rank (`lem:period-rank`, L2885–2942).* σ = cΦ and s_v = ρ(c)v give ρ(τ)v − s_v(y) = ρ(c(y))(ρ(Φ(q)) − 1)v. The right side is negligible, the left is a low rational expression, so gap makes it zero and low genericity spreads containment in M_X. The correction step needs only three things: log m ∈ 𝔪 on a standard ball (via the detecting representations), a moderate right inverse by Cramer, and the contraction estimate of §P6. All three are stated. No gap.
- *Budget (eq:J1-budget).* With cover degree ≤ k^λ, `cor:fine-return` gives h(p) + u^ε ≤ k^{λ+1−ε}δ, and 21λ < ε makes this ≤ k^{1−20λ}δ. The extra summand k^λ = u^{κλ+o(1)} ≤ u^ε because κλ < ε is strict. Also 1 − 2λ > max(7/10, (1 + α)/2) with α = 1 − 8λ, because 30λ < 1 forces λ < 3/20. So η ≥ 1 − β_* > λ.
- *Discarded embeddings (end of §J6).* Markov on |log|ιz|| (mean ≤ 2h(z) = O(k^λH)) at threshold k^{1−4λ}, divided by the packet mass δ, gives O(k^λ·k^{1−20λ}δ/(δk^{1−4λ})) = O(k^{−15λ}). There are boundedly many minors (matrix sizes do not depend on N), so the union bound is harmless. The kept half of each packet is consistent with the halving allowed just above.
- *Order of choices.* κ, λ, α and β_* are fixed before the polynomial degree, the jet order and the cover, as the text says ("These choices precede..."). The cover is chosen after the polynomial space and its lattice. Nothing used later feeds back into λ.

No gap. This agrees with the round 9 passes on §§J2–J6 and `tools/zp_jet_check.py`.
