# Family 386 proof map: one pathway from the Lean statement to the trunk

Status words: **rebuilt** (own derivation or own code, with a negative control where possible), **read** (read
with no gap seen, not rebuilt), **outline** (statements and structure only), **untouched**. Readers: C = Claude;
Astra has not read family 386. Round numbers refer to ROUNDS.md.

This map follows one pathway, so it lists what lies on it. For the parts of each paper that no round has examined,
see `DEPENDENCIES.md` §2 (round 215): about half the pages of BSD, RH and Ш.

## Level 0. What is claimed, and the formal twin
| Node | Status | Readers | Rounds |
|---|---|---|---|
| history.md entry and scope (rank equality only; RH Sym^m; finite Ш for AVs/number fields; Tate for divisors char p) | read | C | 1 |
| Lean Comparator `weakBSD` (Mathlib `E.LSeries`, `meromorphicOrderAt`, `finrank`) | rebuilt (faithfulness) | C | 3 |
| Lean Ш over Q and for AVs over number fields (kernel into H¹(G_v,E(K̄)) = usual Ш) | rebuilt (faithfulness) | C | 3 |
| Lean Tate for surfaces over F_q, function-field BSD (structures pinned; integral ⇔ rational; Kato–Trihan formula) | rebuilt (faithfulness) | C | 12 |
| Lean closures (14,694 / 4,946 / 5,493 / 3,585 files; no sorry, axiom, unsafe, native_decide) | static audit | C | 3, 12 |
| Lean build / Comparator run | outside build at commit 25d68c071b48 (Sutherland): primary page 31/40 passed, none failed, at 04:15 UTC; write-ups: BSD 8/8, family 38–40/40 | outside | 33, 46 |
| Lean `EllipticRH` (inside the weakBSD closure via `EllipticRank.upper` ← `arithmetic`) | statement read, faithful; route differs from paper (no quaternions, SA vocabulary) | C | 33 |

## Level 1. BSD over Q (BSD paper) = Thm 1.2 (points ⇒ vanishing) + Thm 15.2 (vanishing ⇒ points)
```
Thm 1.1 ── Thm 1.2 ── Ch.2 mean of score → r_an ─────────── RH Cor 1.4, Lemma 11.13, Thm 12.3, Cor 12.5
        │          └─ Thm 2.8 score ≥ r_alg ── Prop 3.1 ── rows: Thm 4.16 (translation by points), Lemma 7.13
        │                                               └─ columns: Thm 3.85, 3.82, Lemma 3.87, Thm 6.8, Prop 7.51–7.52
        └─ Thm 15.2 ── Chs. 8–14 (order of vanishing in a count of sections; RH Thm 1.10, Thm 11.4)
                    └─ Thm 15.1 extraction of points (Lemmas 15.5–15.17), Gram criterion (15.1)
```
| Node | Status | Readers | Rounds |
|---|---|---|---|
| Ch. 2 (Lemmas 2.10, 2.13, Prop 2.16, (2.9), proof of Thm 1.2 from Thm 2.8) | rebuilt | C | 5 |
| Prop 3.1 ⇒ Thm 2.8 deduction, §3.1.1 weights (3.4), Example 3.2 | rebuilt | C | 10 |
| Ch. 3: Lemma 3.19 (addition formula, divisors), Lemma 3.21 (division points, m/2-odd control), Lemma 3.23 (collision depth on real curves), Lemma 3.24 (shift choice by CRT), Lemma 3.27 (cost comparisons, Brouwer fixed point), Thm 3.26's parameters inside Lemma 3.27; restatements of Ш Def 13.3, Def 16.3/Thm 18.10, Thms 17.5, 17.15 (pp. 87, 106 from page images) | rebuilt / compared | C | 199–205, 207, 210 |
| Where rationality of the points enters (Def 4.2, §3.4.2, §6.3: Galois cocycle σ⁻¹y_i − y_i ∈ E[M]) | proves-too-much test passed | C | 16 |
| Def 3.35–3.36, Thm 3.38 probe estimates (Newton matrix unit-triangular over Z_p) | algebra checked | C | 16 |
| Thm 4.16(3)–(4) form metric, Example 4.17, coefficient 1/(6τ) in (4.4) | algebra checked | C | 17 |
| Lemma 7.13 leading term via (7.12) (row-form eigenvalues, 2 log h* log(a′/h*), four-point estimate = Sha Lemma 3.12) | rebuilt (leading term) | C | 17 |
| Ch. 5: Lemma 5.3 (prime mass; uses θ(x) = x + O(x^{3/5}) from ERH via RH Lemma 3.20), Prop 5.14 (1)–(3), Prop 5.16, Thm 5.18 (combined test on a real curve), Prop 5.20 (pencil sequence, scalar reduction z²/(6τ)), Prop 5.21 (midpoints, lift matrix) | rebuilt; §5.1.2 and Prop 5.12 read | C | 110–114 |
| Thms 3.82, 3.85, 6.8, Props 7.51–7.52; error terms of (7.5) | outline | C | – |
| Chs. 10–14: one point per quaternionic axis (real direction via ±1 torsion matching; CM i-direction rejected by Lemma 15.15) | proves-too-much test passed | C | 32 |
| Ch. 14 §§14.2–14.10: Prop 14.12, Cor 14.13, Lemmas 14.16, 14.19, Props 14.21, 14.23, Lemma 14.24 (§14.6 Gaussian limit and cost of the join), Prop 14.27, Lemma 14.29 (projectors computed on a real curve), Lemmas 14.30–14.31, completion of Thm 14.3 | rebuilt (numbers, lattice steps, controls); §14.1 and the generic-category steps read | C | 73, 97–100, 105–107 |
| §7.8 proof of Prop 3.1 (r_alg ≤ r_an): numbers in (7.20)–(7.28), supersingular cancellation on y² = x³ + 1, column bound (Def 7.54, (7.29)), final chain | rebuilt | C | 120–121 |
| Ch. 8 determinant side of Thm 8.21: (8.5) as Moore-minor germ, positivity and monotonicity on the PSD cone, (8.46), (8.48), §8.14 propagation logic, block limit (8.6) (quaternionic, 10 digits; control diverges) | rebuilt; volume side §§8.8–8.10 (Lemmas 8.43, 8.45, Prop 8.47) rebuilt in round 127; §§8.2–8.4 (Lemma 8.26 sup formula over all chains in F₂⁴, (8.8), (8.10), four-point inequality, graph rules, tensor boxes and (8.11), Lemma 8.36), §§8.5–8.7 (capacity rules, Prop 8.39, (8.22) over F₂⁶, one-cell error), §§8.11–8.13 (two probes), §§8.15–8.16 (repeated pivot) rebuilt in rounds 154–159; ultralimit steps of Lemma 8.36 read | C | 122, 127, 154–159 |
| Ch. 9: C(q) in (9.1), Π = (1/55)[[13, 2], [2, 13]], pair interval §§9.16–9.18 ((9.49)–(9.61)) | rebuilt (algebra, with Ch. 8's volume) | C | 123 |
| Ch. 9 §§9.2–9.15: spreading and critical lengths (9.8), Lemma 9.12 kernel, covariance rule (Lemma 9.14), Lemma 9.19, self-penalty degree (Def 9.21), Lemma 9.22, Gram construction, accumulated loss (Lemma 9.26) and decoupling (Prop 9.28, installation K′⁻¹ = K⁻¹ − diag(0, I/c)), quadratic recovery (Prop 9.30), Lemma 9.31, visible cuts, Prop 9.35, (9.45), Lemma 9.36 | rebuilt (matrix algebra exact, lattice steps by brute force over F₂ subspaces, controls); ultrafilter and category steps read | C | 129, 130, 141–145 |
| Ch. 9 §§9.19–9.23: common interval, Prop 9.40 averaged second variation, vector field (9.70), query (9.71), the C(g) combination, §9.23 boundedness | rebuilt (algebra); distributional steps read | C | 146 |
| Ch. 10: rank bound r ≤ 2r_an (end of §10.25), Lemma 10.80 and the 8C/m step, bases of a common space | rebuilt (moments, proves-too-much test with Example 10.79); Prop 10.78: the moment algebra of §§10.26–10.27 rebuilt, §10.28's cohomology read; §10.28 (from (10.89) to (10.81), exact, with a single-sign control) rebuilt in round 174 | C | 124, 128, 174 |
| Ch. 13: Example 13.5, (13.2), (13.4), Thm 13.6(5) factor 2, Def 13.8, §13.5 mixed square, Def 13.20 defect lemma (toy model) | algebra checked | C | 125 |
| Ch. 13: Def 13.1 dual jets (four curves over F_p, boundary case kP + lQ = O), Thm 13.12 change of center, Thm 13.18 conservation and amplification ((13.18), (13.22), (13.23), defect calculus), §§13.8–13.10 proof of Thm 13.6 ((13.26), cost factor) | rebuilt (symbolic, exact over F_p, Monte Carlo); category steps read | C | 137, 140, 152, 153 |
| Ch. 11 (Thm 11.16): §§11.1–11.3 elementary steps; §§11.4–11.7 induced cuts, (11.10), restriction sequences, (11.11), N/H identities; §§11.8–11.9 recovery of graphs, (11.23)–(11.25), a = p̄ by exact cancellation | rebuilt (algebra); limit steps read | C | 132, 147, 148 |
| Ch. 12: Thm 12.6 splitting (polynomial evaluation (12.1) exact over Q, expander union bound and (12.2), edge induction, (12.9), Fitting, §12.7 spectral cocycle run on data), Lemma 12.12, Lemma 12.15 and §12.10, Lemmas 12.17–12.18 widths, §12.13 quaternion split, §12.14 | rebuilt in the parts listed; ultralimit and diagram-category steps read | C | 48, 131, 149–152 |
| Def 15.3 point packets | rebuilt | C | 11 |
| Thm 15.1: Lemmas 15.11, 15.12 ((15.8), Koszul), 15.15 (rationality, ideal count) | rebuilt | C | 18 |
| Thm 15.1: Lemma 15.16 and the independence conclusion ((15.13)–(15.15), scaling v → kv) | rebuilt | C | 19 |
| Thm 15.1: Lemmas 15.9, 15.10, 15.13, 15.14 (constants exact; ε = 10⁻³⁰⁰ vs needed ~10⁻²⁶¹) | rebuilt | C | 72 |
| Ch. 14 (14.1) fraction 0.98; Thm 14.3 hypotheses 1–3 (its proof: row above); Thm 13.6 | 14.1 checked; Thm 13.6 outline | C | 11 |
| Ch. 16 applications | untouched | – | – |

## Level 2. RH for L(E,s) and Sym^m (RH paper), used by BSD 216 times
```
Thm 11.17 ── (11.12) bounded B_m ── Lemma 11.15 (A ± B ≤ C) ── Lemma 11.9 (11.4) ── Prop 9.46 (9.42) local savings
          │                                                 │                    └─ Prop 9.43 / Lemma 6.55 crossings
          │                                                 ├─ Lemma 11.11 (11.5) short-band costs, uniform in position
          │                                                 └─ energy ≥ 0: Thm 10.19(iii) (10.15) ⇐ (10.44) ⇐ (10.13) symmetry
          │                                                                 ⇐ (10.28), Lemma 10.23, germ estimate (10.7)
          ├─ Lemma 11.13 (11.8) scalar bound ⇐ RH for ζ (ERH Thm 1.1; Lean-checked by Sutherland)
          ├─ continuation: modularity (BCDT), Newton–Thorne Sym^m, Harron–Lei (CM), Godement–Jacquet
          └─ Thm 9.1 Frobenius phase: Prop 9.23 (h = π/√p), Props 9.29–9.30, Lemmas 9.35–9.42, Prop 9.40 Haar law
Existence of the restriction system for E (Section 6.1 rules 1–9): Thms 5.62, 6.50, 6.66, 7.2, 8.2, Chs. 2–8
  ⇐ RH Thm 3.5 (§§3.2–3.3, its own adelic comparison in EVERY dimension) ⇐ ATG Thm 5.8 for every d + Cor 5.9
  ⇐ AC (App. B, D, A.8), ERH (Thm 1.1, §4, Lemmas 6.1, 7.6, 11.1, 16.6), ET (Lemmas 2.2, 3.2, Thm 4.1, Prop 5.2, Thm 5.3), HC
  (SA/Prices: 20 of its 24 citations are 'compare'; none is used as a black box, round 20)
```
| Node | Status | Readers | Rounds |
|---|---|---|---|
| Cor 1.4 (weighted prime sum → r_an, with linear constant) | rebuilt (numerics, ranks 0–4) | C | 4 |
| Lemma 11.13 (11.8)–(11.9) | rebuilt (structure + numerics on far rectangles, random control) | C | 5, 6 |
| Thm 11.17 from (11.12); Lemma 11.15 from (11.4) | rebuilt | C | 6 |
| Prop 9.23 (graph of Frobenius, h = π/√p) | read | C | 7 |
| Prop 9.29 (|γ*| = 1), Prop 9.30 (crossing rule (9.2), right multiplication), Prop 9.40 Sato–Tate/Hecke input | rebuilt key steps; numerics on 4 curves | C | 24 |
| Lemma 9.21 residue category; Lemma 9.35 / Def 9.36 level-set costs (Lovász extension) | rebuilt | C | 25 |
| Prop 8.13 (noncrossing determinant identity, (8.5)–(8.8)), Cor 8.14 positivity | rebuilt | C | 28 |
| Thm 8.2 construction: Prop 8.35's conjugation average ((8.13)–(8.14)), §8.7 monotonicity, Prop 8.37 test paths, Prop 8.39 positive-sum lengths ((8.26)–(8.27); max(A,0)+max(B,0) excluded), §8.8 recovery of quaternions from loop traces ((8.22)–(8.24), unique up to U(1)) | rebuilt (exact calculus, quaternion model); §§8.1–8.6 and the path limit (8.25) read | C | 70, 164–166 |
| Lemma 9.21 length bookkeeping (9.22) | rebuilt (toy model) | C | 7 |
| Prop 9.46 area inequality (9.43) | rebuilt | C | 7 |
| Prop 9.43 / Lemma 6.55(2) shape (Hermite interpolation) | rebuilt (toy model) | C | 9 |
| Thm 10.19(iii) energy ≥ 0 from (10.44); reversal identity; §10.10 rectangles | read | C | 8 |
| Thm 10.19(iii)–(iv) reversal µ(P_ji) = ν(P_ij), effective widths, volume bounds (10.19), scaling R(z)V, (10.11) split remark | rebuilt in the classical curve model (exact dimension counts; µ-for-ν control) | C | 244 |
| Thm 3.5 statement: w(S) = first intrinsic volume (segment, half perimeter, cube V₁ = 3); direct-sum rule is a spectral point | checked | C | 20 |
| Thm 3.27 minimal-flat homogeneity, §3.2.2.3 lattice/Stone–Weierstrass contradiction, rounding; §3.3.8 normalisation | read (steps checked) | C | 21 |
| Thm 3.43 on stars: consistency with Q̃(⟨2,2,2⟩) = 4, ω < 2.3714, quantum functionals | proves-too-much test passed | C | 21 |
| §§3.2.1.3–3.2.2.3 (modular spectrum, two-cut wire decomposition, CAT(0), local maxima, grids, extraction) and §§3.3.2–3.3.7 | read, steps scripted (fermionic vertex-operator identity checked on an explicit Fock space) | C | 55–64 |
| §§3.2.1.1–3.2.1.2 (tensor functionals, transport, Gauss valuation, joint convexity); Thm 3.27 is over Q̄ (PDF image) | read, steps scripted | C | 65 |
| Lemma 11.11 (11.5) | uniformity reduced to Thm 10.19(i) translation rule (round 14); sorting bounds, submodular-to-subadditive step and positivity of f scripted with a supermodular control (round 208) | C | 14, 208 |
| (11.12) bounded B_m, m = 1..4, CM and non-CM; pole rule of Thm 1.3 | rebuilt (numerics with sharp controls) | C | 14 |
| Section 6.1 rules: mutual consistency (degree/length windows), Example 6.23, Lemma 6.52, Thm 6.66 start, Example 7.3 | checked | C | 23 |
| Thm 7.2: Example 7.3 and the probabilistic steps of Lemma 7.38 (from a permutation to a gap); §7.11 volume determinant (7.87) and the functional equation (7.89) forcing p = (t − κ)₊, with two-shape controls; Lemma 7.71 algebra and interpolation; Lemma 7.32 identities (midpoint identity in the apartment, with a third-flag control); Def 7.34 Lorentz form and the direction independence of B(p) (signature control), Thm 7.37 L^j bound | rebuilt (simulation and exact checks with controls); rest of Thm 7.2 read | C | 136, 176–178, 180 |
| Separating flags (4.16): HS-version impossible classically; rank-metric version open (round 47 correction) | proves-too-much test: no gap either way | C | 29, 47 |
| Prop 4.130 entropy step and (4.180); Prop 9.14 bridge (honest counts × ρ₀, concavity, Schur complement) | rebuilt | C | 31 |
| Section 6.1 rules satisfied by E's system (Thms 5.62, 6.50, 6.66, 7.2, 8.2) | outline | C | – |
| Props 9.29–9.30, Lemmas 9.35–9.42, Prop 9.40 (phase in G, Haar law) | Props 9.29–9.30 and the Sato–Tate part of 9.40 rebuilt (round 24); Lemma 9.37 (round 54); Lemma 9.39's frame-independence step is the modular law, checked over F₂⁴ with a pentagon control (round 209); the rest read in outline | C | 24, 54, 209 |
| Ch. 2 §2.1 Lemma 2.15 (layer cost: submodular g gives g(F + G) ≤ g(F) + g(G); grid of two flags distributive in a modular lattice) | rebuilt (F₂⁴ subspace flags, supermodular control) | C | 217 |
| Thm 3.24 (localized packet estimate): leading term Q_I = ½mMR_K + O(mM log(2/l)), no prime powers for l < log 2, sector-step constants | checked (explicit formula on 1500 zeros of ζ, l > log 2 control); most of the proof checked in rounds 219–237 (rows below) | C | 216 |
| Ch. 5 Lemma 5.24 (5.8) loss of degree on reduction (lattices in Qⁿ mod p and p², coprime-places control) | rebuilt | C | 218 (cf. 195) |
| §§3.4.1–3.4.2 (pressure rules, copying bound by Lagrange interpolation, sum estimate), §3.4.26 (entropy rules, subgradient and four-term inequalities), §3.4.34 (flow theorem Rules 1–3, product desks) | rebuilt in honest models (planar width model; Shannon model; classical cut model with ready witnesses), controls for each hypothesis; the places-dependent rules read | C | 219–221 |
| §§3.4.14 (Witt conventions), 3.4.18–3.4.24 (Chebotarev place weights with real primes, sensor-term optimum), 3.4.30–3.4.32 (pivot cuts, colength, collisions), §3.6.11 (two-profile explicit formula on 1500 zeros; Example 3.134) | rebuilt / checked with controls; order and limit arguments read | C | 222–225 |
| §§3.7–3.8 (Ξ_F, de la Vallée Poussin, prime ideal sum with real primes to 10⁷); §3.6.1 (Q_D on zeros of ζ, L(χ₋₄), L(χ₅)); §§3.5.2–3.5.3 (Gaussian gauges, G(τ)); §§3.6.4–3.6.5 (power and token lemmas); §§3.6.10, 3.6.12–3.6.15 (parameter bookkeeping); §§3.4.3–3.4.8, 3.4.33 (ν_t, basis formula, mask comparison, shell probes); §§3.4.10, 3.4.15–3.4.17 (branch order in an S₃ field, digit copying) | checked on actual fields, zeros and primes where the text has arithmetic; models with controls elsewhere | C | 226–237 |
| §3.9.2 (sector masses, polars, slab constants C₀ = 10, cell fitting, Hall matching on SO(2) and S₄) | rebuilt | C | 238–239 |
| Ch. 5 §§5.2, 5.3, 5.5, 5.8, 5.9, 5.10.1 (slope measures, Prop 5.27 with actual primes, divisors in Z[√2], (5.22), permutation criterion) | rebuilt with controls | C | 240–243 |
| Ш Ch. 8: Thm 8.19 / Def 8.20 / Ex 8.21 (Witt arithmetic over W(F₄)), Thm 8.40 (Shannon depth model), Thm 8.45 Wishart estimate (Monte Carlo, l = m = 1 exact), Thm 8.64 with Example 8.54 and §8.7.4 | rebuilt with controls; §§8.2.5–8.2.6 (r250), §8.6.1 and Lemma 8.63's proof steps (r251–252) checked; §§8.6.2–8.6.3 read | C | 245–252 |
| Ш Ch. 9: Thm 9.6 tensorization (all subspaces of F₂⁴, F₂⁶; block-mixing control), triangle rule, Examples 9.5, 9.13, Thm 9.27 units and k ≤ exp L | rebuilt with controls; Thm 9.9 and Thm 9.27 realization read | C | 249 |
| RH §§3.4.9, 3.4.11–3.4.13 (algebra of signals: frequency projections, transport, Witt lifts, mask and probe costs) | proof checked step by step (nodes/rh_3_4_9_13_algebra_of_signals.md) and in a Laurent model; implicit threshold t ≥ Σ c_i in §3.4.12 | C | 253 |
| RH §§3.4.27–3.4.29 (entropy calculus: subadditivity, reveals, Ruzsa-type inequality; vanishing criterion; splitting and compactification constants) | proof checked step by step (nodes/rh_3_4_27_29_operations_splitting.md); constants and controls scripted | C | 254 |
| RH §§3.5.4–3.5.5 (terminal-bit pressure comparison: scale coefficient, concavity bound, wire values, sensor constants; exact two-sensor recovery) | proof checked step by step (nodes/rh_3_5_4_5_terminal_bits.md); constants and algebra exact | C | 255 |
| RH §§3.5.6–3.5.7 (move count, binomial and Gaussian norm bounds, orthogonal-block errors, rounding at infinity, final assembly) | proof checked step by step (nodes/rh_3_5_6_7_norm_and_approximation.md); Cauchy bound read | C | 256 |
| Rest of Ch. 2; in Thm 3.24's proof 3.6.2–3.6.3, 3.6.6–3.6.9, 3.6.16–3.6.17, §3.9 beyond §3.9.2 (read or unexamined); about 40 of Ch. 4's 56 sections; Ch. 5 §§5.4–5.7, Thm 5.62's proof, §§5.10.2–5.10.4; Cor 10.20, Lemma 10.21, §§10.3–10.11 | unexamined (round 215 audit; see DEPENDENCIES.md) | – | – |
| Ch. 12 (Thm 12.3 Gaussian clipping: tail formula, quaternion projections, clip bounds; Cor 12.4 prime facts and second primitive; Cor 12.5; Example 12.6), with a control on the growth of the prime weights | rebuilt; §12.1's proof of Thm 11.4 read | C | 167 |

## Level 3. Finite Ш (Sha paper), used by BSD 260 times
| Node | Status | Readers | Rounds |
|---|---|---|---|
| Thm 1.1 strategy (finite descent + packing of multiples of one class, §§21–30) | read | C | 15 |
| Packing Thm 4.4 (also BSD Thm 14.26): interface, Example 4.3 sharpness, classical-case test; whole proof §§4.1–4.7 (center, bookkeeping, coupling, Lemmas 4.22, 4.25, 4.27, 4.28, Lemma 4.19) | rebuilt | C | 22, 101–104 |
| Lemma 1.3 reduction; proves-too-much test vs. Ш^S (needs solubility at every good place) | rebuilt | C | 15 |
| Thm 22.2 collision, Thm 29.1 constant c_{X,F} independent of M, K, P; §30 contradiction, Cors 30.1–30.2 | checked | C | 27 |
| §21.6 Lemma 21.12 (two bits, table packing exact) and the balanced refinement for (21.4) | rebuilt | C | 92 |
| §§21.2–21.3 (equality of squared norms, orthogonality on disjoint blocks, Lemma 21.9 on a non-flat CAT(0) cone with control), §23.1 (slots vs Thm 7.2's conventions, the binomial array G) | rebuilt (identities, model, exact arithmetic); Lemma 21.10 read | C | 126 |
| §21.1 Lemma 21.5 (extremal budget by LP; concave-objective control), §21.5 mean flag (3π CAT(0) cone, Busemann convexity with sphere control, barycenters, homogeneity, grid means), §23.2 Prop 23.4 (threshold inequalities of Thm 7.2 with controls for L² and the dyadic mesh) | rebuilt (finite models, exact rationals); transfinite witness set and ultralimits read | C | 160, 162, 163 |
| Prop 2.4 | outline | C | 15 |
| §25.1 constants (cross-section consistency ‖f_y‖² = 200Bg² = k*), §26.6 branch degree bound and (26.10) | rebuilt (layer cake, supermodularity, exact integers) | C | 138, 139 |
| §24 Taylor packets: Lemma 24.3 surjectivity (curve over F₁₀₁, margin control), Lemmas 24.5, 24.7, 24.8–24.11, Thm 24.12 (ramified 7-adic example), Lemmas 24.13–24.14 | rebuilt | C | 49, 84, 85 |
| §25.5–25.7 bins, third reading (25.13), descent Lemma 25.13, Thm 25.5 exponent chain; §25.3 theta localization (actual theta sections), §25.4 colors (Lemma 25.9, (25.9)–(25.10)); §§25.1–25.2 | rebuilt; §25.2 rebuilt in round 161 (cube theorem for θ, frame ratio read from the PDF image p. 548, Cauchy bounds, triangular multipliers with controls) | C | 86, 93, 94, 138, 161 |
| §26.5 Lemma 26.9 (Pascal blocks (26.8) exact), §§26.7–26.8 (two centers, charged reading, end of Prop 26.3); §§26.1–26.2 switches and degree integral (Prop 24.9 pole bound read from the PDF), §§26.3–26.4 one flag (Lemma 26.6); §26.6 | rebuilt; §26.6 outline | C | 87, 88, 95, 96 |
| §27 Thm 27.6: Lemma 27.8, Example 27.9, Def 27.10, (27.9)–(27.12) in a linear model | rebuilt | C | 89, 90 |
| §28 Thm 28.4: tests (28.1), Lemma 28.5 in an arithmetic model (reduction mod 3 on Q⁴), Example 28.6 | rebuilt | C | 91 |
| Cor 1.10 (Brauer class with invariant sum 1/m) | consistent with Manin + Cassels–Tate | C | 15 |
| §7.5.3–7.5.4 (imported by BSD 27 times): poles, (s − t) rank f ≤ p(f), HN optimality and nesting, flag-pairing bound, clipping (Defs 7.50–7.51, tails, Lipschitz, poles, additivity) | rebuilt (filtered F₂ chart, brute force over F₂⁴) | C | 168 |
| §7.3.7 (leakage, Defs 7.24–7.30: formulas, duality, submodularity, commutative squares (sharp), grading, integrated and truncated leakage, truncated distance, clipping) | rebuilt (exact F₂ linear algebra) | C | 169 |
| §7.3.8 (hinges, squared excess, duality of pair laws, Lemma 7.35 quantiles along a chain with ascending-quantile control) | rebuilt (F₂ⁿ subspace lattices, pairwise laws only) | C | 170 |
| §7.3.6 (Lemma 7.18 apartments, Def 7.20 cell masses, Def 7.21 degree concavity with submodular control, CAT(0) comparison with a third flag, Def 7.22 specialization, Example 7.23, indicator estimate) | rebuilt (F₂³, F₂⁴) | C | 158, 171 |
| §17.2 Lemma 17.11 (truncated products by node interpolation, wire-width step with degree control, growth inequality, parameter sizes to t = 10⁴) | rebuilt (exact over Z) | C | 173 |
| §17.1 packing (Thm 17.5 distance identity, Beneš equivariance exhaustive to 8 lanes with a 2k − 2 layer control), Def 17.9 grading, Example 17.10, graded flag costs (reversed-weights control); §17.3 Thm 17.15 leakage estimates (triangular lower bound, Taylor/Lagrange identities) | rebuilt (F₂ and F₁₀₁ subspace models, exact) | C | 185–187 |
| §16.1 shell integrals (Defs 16.3–16.5, Example 16.7, one active shift under the band cap, prefix identity) | rebuilt (numerical integration, control) | C | 184 |
| Def 3.20, Lemma 3.22, Example 3.23 (Gaussian family, reading flags; indefinite Gram for Ex 3.23); Def 13.3 ray certificate (c = √(log 2) from PDF image) and its W₂ steps | rebuilt (entropy model, Gaussian realization); Thm 13.5 read | C | 179 |
| §7.3.4 linear systems (triangular ranks, partial products, Horner carries), §§7.5.5–7.5.6 separation with rebate and lattice modification (arithmetic model: lattices in Qⁿ mod p), Prop 15.21 leakage score, §15.2 basis-change bound, Thm 14.1 bin separation/Example 14.2, §13.2.5 Fano overlap (realizable only over F₂), Thm 18.5 minimax; §7.3.5 coarsening and strictification (Def 7.13, Lemma 7.16, on A₃ quiver representations over F₂), §7.3.9 pooling, coarse comparison, grid rounding, nested lifts, §7.3.2 Thm 7.6 Helly step and recursion, Example 7.7 | rebuilt (exact models with controls; Thm 7.6's model theory read) | C | 188–197, 211–213 |
| §16.3 valuation lengths (station and digit quotients, node lengths ikm, (Θ_m) ⊆ (x, x′), the digit bound) | rebuilt in a discrete model Z_p[[T]] (perfectoid features not modelled) | C | 172 |
| rest of §7.3 (§§7.3.1–7.3.5, 7.3.9: saturation, legality, PP formulas, strictification, pooling), §§7.5.1–7.5.2, 7.5.5–7.5.6, 13–15, 16.1–16.2, 16.4, 17.3–17.4, 18 | untouched or read in passing | C | 17 |

## Level 4. Tate for divisors (Tate paper, 79 pp)
| Node | Status | Readers | Rounds |
|---|---|---|---|
| Lemma 3.1 (Frobenius-fixed class outside divisors ⇒ Brauer classes of growing order) | read, classical | C | 13 |
| Frobenius invariance used (proves-too-much test vs. E × E′) | rebuilt | C | 13 |
| Part I: Thm 2.7, Lemma 2.12, Lemma 2.21, Cor 2.14 | rebuilt (Lemma 2.12 geometry scripted) | C | 13 |
| Thm 2.20 (spectral functional on planar point sets over F_p) | = ET Thm 1.2, trunk | C, Astra (Dec 12) | – |
| Lemma 5.5 (opposite charges), (6.1) | rebuilt | C | 26 |
| Thm 5.1, §6 Frobenius graphs (rest), §7 | outline | C | 13 |
| Thm 3.11(iv) §12: Lemma 12.1, scales (12.1), rounding, sampling, list size, direction of reduction; §12.4 | rebuilt | C | 26 |
| Thm 3.11 §§8–11 (tower, Hermitian end, Prop 10.7–10.8, Lemma 11.6) | outline | C | 13 |
| §13 BSD formula from Tate (Lemma 13.7 degrees 0–2, Lemma 13.12 on a constant curve); §14 main theorem | §13.2 bookkeeping scripted (constant and Legendre curves), Artin–Tate display on E₁ × E₂; rest read | C | 181–183 |

## Level 5. Trunk (reviewed in `../` rounds 1–165 and `../dec14/`)
| Node | Status | Readers | Notes |
|---|---|---|---|
| ATG, AC | rebuilt (Dec 12 review) | C, Astra | no gap in 165 rounds; ATG planar case narrowest |
| ATG Thm 5.8 for k + 1 ≥ 3 (induction step above the plane) and Cor 5.9 | rebuilt by C only (Dec 12 rounds 12, 45; Dec 14 HUNT 26–27); the two direct uses of cube exclusion (§10.3 Grassmannian port graphs, Thm 12.1 coordinates) checked at general k; Astra read d = 2 only | C | newly load-bearing: RH Thm 3.5 needs flats in every dimension (round 20); 108, 109 |
| ERH | rebuilt; Lean-checked by Sutherland | C, Astra | RH for ζ used in (11.8) |
| Prices/SA core §§B–N | read only (dec14) | C | not load-bearing for RH: all citations are comparisons (round 20) |
| ET, HC (Nov 24) | read in Dec 12 review | C | |
| RH Lemma 6.101 (separating flags realized in Thm 5.29 neutral category, abstract over G) | read; realizes the flags in the abstract category (HS gap uniform in dim U) | C | 34, 47 |
| RH Ch. 6 set-up: §§6.10–6.11 arithmetic on y² = x³ + 17, Def 6.61/Lemma 6.62 jet flag (Riemann–Roch on five curves over F₁₀₀₉), Lemma 6.55, Thm 6.58 sharpness calculus, Thm 6.66 four-lattice inequality (split-prime control), Lemma 6.69, (6.74), Lemma 6.112 | rebuilt (arithmetic inputs); Lemma 6.62 section count and packet joins (rounds 191, 198), Def 6.59 height normalization (round 206); rest of §§6.4–6.20 read | C | 115–119, 191, 198, 206 |
| RH Prop 4.130 proof §§4.45–4.49 (separating flags from Gaussian-width volumes) | rebuilt (numerics; Lemma 3.150, Prop 3.154 used as stated) | C | 31, 39–43 |
| RH §§3.10–3.11: Lemma 3.150 (sector formula), Lemma 3.152 ((3.26)), Prop 3.154 (two-wire estimate: block sign, halving induction (3.29), binomial averaging, (3.27), logistic scale mixture, transverse step O(w) uniform in d, s) | rebuilt except [AR, Thm B.1] = ATG Thm B.1 (Dec 12 node T1d, checked:2 by C and Astra) | C | 133–135 |
| RH Thm 4.41 completion §§4.50–4.56 (transfer hypotheses, Busemann passage, enlarged scheme, rescaling, Prop 4.142 synchronization, final assembly) | read; grades/convolution/pairing/scale steps scripted | C | 44, 50, 66, 67 |
| RH Thm 11.17 m ≥ 2 path (Peter–Weyl, (11.5) degree, CM ε_K) | rebuilt | C | 14, 38 |
| Tate Cor 14.1 above surfaces (Morrow, Ambrosi Cor 1.2.3, Kummer) | read; reductions published | C | 37 |
