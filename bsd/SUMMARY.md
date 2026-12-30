# Summary (20 Dec 2026): OpenAI's BSD rank release, after the overnight pass (rounds 1–256)

**Bottom line.** After 256 rounds I have found no gap. Since round 33 the theorems themselves are on firm ground:
Andrew Sutherland (MIT) checked OpenAI's Lean exports at the commit this review reads, on standard axioms. His
page, as I could fetch it (04:15 UTC), showed 31/40 checks passed and none failed, with Ш over Q complete (8/8);
later write-ups report the weak BSD challenge 8/8 and the family at 38/40 or 40/40 with no failure (round 46). The
five challenges are weak BSD over Q, finite Ш (over Q and for abelian varieties), full BSD over function fields and
Tate in dimension ≤ 2. The weak BSD proof also contains a full Lean proof of RH for L(E,s),
whose statement I read and judge faithful. What stays open is the papers' own routes. The Lean's RH route is not the
paper's (it barely touches quaternions and leans on the Dec 14 SA machinery), so symmetric powers m ≥ 2 and the
paper's non-classical step (queue item 1a) rest on prose alone.

**New to the release?** Start with `guides/README.md` (reading path, glossary, key results).

**Coverage (round 215, `DEPENDENCIES.md`).** A dependency audit on 20 Dec found that about half of the pages of each
long paper have no round: in RH, Ch. 2, Thm 3.24's proof (§§3.4–3.9), most of Chs. 4–5 and the end of Ch. 10; in Ш,
Chs. 2, 5, 8–12 and 19–20; in BSD, most of Chs. 3, 4, 6, 7 and 10. "No gap" covers the checked half. The largest
unexamined part is also the most cited: RH §3.4, which the Ш paper cites 151 times. The odds for the papers as
written are lowered by about four points each to reflect this.

## What rests on what
- **BSD** rests on the new RH paper (216 citations) and the new Ш paper (260 citations). From the Ш paper it uses
  only two things: its flag calculus (§§7.3, 7.5, 16) and its packing theorem (Thm 4.4). The BSD paper itself says
  that "neither proof uses finiteness of the Tate–Shafarevich group".
- **RH** rests on ERH, AC (Appendices A, B and D), ATG and ET.
  - New this round: RH proves its own adelic comparison in every dimension (Thm 3.5, §§3.2–3.3). For that it needs
    ATG's modular flats in every dimension (Thm 5.8, Cor 5.9).
  - In the Dec 12 family only the plane was load-bearing. So the ATG induction above the plane now carries weight,
    and I am its only reader.
  - The Dec 14 Prices/SA paper is not load-bearing: 20 of its 24 citations say "compare" (round 20).
- **Tate** rests on ATG and ET, and only in the plane.

## Checked, with no gap anywhere
- **Interfaces.**
  - All 255 cross-references are correct.
  - The import audit (round 20) shows which sibling results RH actually uses.
  - BSD Thm 14.26 restates Sha Thm 4.4 exactly.
- **Lean.**
  - The statements are faithful for weak BSD, Ш over Q, Ш for abelian varieties, function-field BSD and Tate for
    surfaces.
  - The static audit of every closure is clean, and it includes formal modularity over Q.
- **BSD, points ⇒ vanishing.**
  - Ch. 2: the mean of the score converges to r_an.
  - Prop 3.1 ⇒ Thm 2.8.
  - The probe estimates (Def 3.35–3.36, Thm 3.38).
  - The Thm 4.16 form metric and the (4.4) constant.
  - The leading term of Lemma 7.13, via a CAT(0) four-point estimate.
  - Rationality of the points enters only through the Galois cocycle in E[M] (a proves-too-much test).
- **BSD, vanishing ⇒ points (Thm 15.1).**
  - The Frobenius test (15.8) and the Koszul step.
  - Rationality of the extracted point: there are at least 0.98d places of degree one at every large q, and with
    the ideal count this forces d = 1.
  - The independence argument, with a margin of 2·10⁴¹.
  - Lemmas 15.9, 15.10, 15.13, 15.14 with exact constants (round 72), so every lemma of Thm 15.1 is now rebuilt. The
    tightest step needs ε ≲ 7·10⁻²⁶¹; the paper takes ε = 10⁻³⁰⁰.
- **BSD, Ch. 14 (Thm 14.3, the Frobenius comparison that feeds Thm 15.1), rounds 97–100 and 105–107.**
  - Prop 14.12's separating cut, Cor 14.13, Lemmas 14.16 and 14.19, Props 14.21 and 14.23 (the second-moment bound
    is sharp, with equality at M = 2).
  - Lemma 14.24: the Gaussian limit and the cost of the join (the e^{P/2} classes leave a factor e^{P/2} to spare),
    and the step back to one word. A Gaussian model shows that the packing bound P/log N is reachable only through
    the class structure, so the theorem is not being asked to prove too much.
  - Lemma 14.29's interpolation projectors, computed on an actual curve over F₁₀₀₀₇: orthogonal idempotents summing
    to one, with a control showing the binomial substitution is needed; "collisions force y ∈ E[(2l₀)!]" over every
    point of three curves.
  - Lemmas 14.30–14.31 and the completion of Thm 14.3 in exact arithmetic: the relative gap comes out at 0.006
    against the needed 0.02, and (14.34) is the inequality that carries it.
- **BSD, Ch. 5 (the insertion machinery behind Ch. 7), rounds 110–114.**
  - Prop 5.14 (cost of a lift), Prop 5.16 (the Moreau envelope, with exact proximal maps) and the proof of Thm 5.18,
    with the combined test run on an actual curve.
  - Prop 5.20 (height and projection after insertion, with a pencil/Bézout control) and Prop 5.21 (choice of data).
  - Lemma 5.3 uses θ(x) = x + O(x^{3/5}), which the paper takes from RH Lemma 3.20 and hence from ERH (Dec 12
    family, Lean-checked). This bound is not known unconditionally; Ch. 7 needs only the weaker x^{2/3}.
- **BSD, §7.8 (the proof of r_alg ≤ r_an), rounds 120–121.** The explicit numbers in (7.20)–(7.28), the supersingular
  cancellation on y² = x³ + 1, the column bound and the final chain 2r e^{−r/λ} ≤ ((N + 5)/N)(rA_λ + Q).
- **BSD, Chs. 8–10 and 13 (the "vanishing ⇒ points" machinery), rounds 122–125.**
  - Ch. 8's determinant law F(D) = [u₁⋯uₙ] det(I + diag(u)D)^r (quaternionic Moore determinants): positivity,
    monotonicity, (8.46), (8.48), the logic of §8.14's propagation, and the block limit (8.6), checked to 10 digits
    with quaternions, with a control that diverges.
  - Ch. 9's pair construction: every constant (10I, 2I, 1/2, 4I − A, 3I) is consistent with Ch. 8, the slope law
    concentrates at r x*(S + A⁻¹)⁻¹x, and q → rΠ = (r/55)[[13, 2], [2, 13]] with second variation C(q).
  - Prop 10.78's last step (round 174): R·B(s) = R·B(g) + v⟨g,B⟩_β − v² + (1 − β)v²B₁₂²/R, and averaging over the
    two signs of D_N cancels every term linear in N, leaving exactly (10.81); one sign alone does not (control).
    §10.29's checkable steps (round 175): the real-rank bound 4r_an is attained generically, and the conditional-mean
    identity behind (10.91).
  - Ch. 10's Lemma 10.80 (the trace spreads over 4r_an eigenvalues): every moment in its proof, and a
    proves-too-much test (Example 10.79's sign matrices violate the bound, as they must).
  - Ch. 13's cone numbers and the factor-2 claim in Thm 13.6(5) (worst case e^0.6 ≈ 1.82).
- **BSD, Ch. 3 lemmas and restatements, rounds 199–207 and 210.** Lemma 3.27 (cost comparisons: the (3.10) margin, the
  iteration numbers and a Brouwer fixed point AP = BP on random instances), Lemma 3.19 (the addition formula for the
  ordinate), Lemma 3.21 (the division-point group theory, with a control for m/2 odd) and Lemma 3.23 (collision depths
  ultrametric, torsion separation, on real curves) and Lemma 3.24's choice of shifts by the Chinese remainder theorem
  (with a q = 2 control). BSD's restatements of the Ш ray certificate (Defs 3.63, 4.41), of
  the slot bounds (Def 3.30, (3.12)) and of Thms 17.5 and 17.15 match their sources; p. 87 and p. 106 were read from
  page images (c = √(log 2), and a change "at most √δ" that the extracted text shows as "δ"). Round 210 put the
  chapter's parameter choices for Thm 3.26 into Lemma 3.27's hypothesis: they fit once log d > about 7·10⁴¹, so for
  the paper's infinite d, and fail with no gap between the exponents of N and S (control).
- **BSD, the rest of Part II (Chs. 8–13), rounds 127–159.** Every section of Chs. 8, 9, 11, 12 and 13 now has a
  round; Prop 10.78 is covered in part.
  - Ch. 8's lattice and limit machinery (rounds 154–159): Lemma 8.26's formula sup(d(F) − ½‖F‖²) = ½σ² by brute
    force over all 696 chains in F₂⁴ against the exact slope law (a control with arbitrary degrees breaks it), (8.8)
    with its √(2ε) term needed, the four-point inequality, the graph rules of Lemma 8.32, tensor boxes and (8.11),
    the strict prefixes of a tensor product by brute force, (8.22) over all 2825 subspaces of F₂⁶, the one-cell error
    of §8.7, the capacity rules of Prop 8.39, the two probes of §8.12 and the repeated pivot of §8.16.
  - Ch. 8's volume side (§§8.8–8.10): Lemmas 8.43, 8.45 and Prop 8.47 hold for the determinant law, and a control
    with energy |q|² in place of r|q|² fails (round 127). Prop 10.78's moment algebra (§§10.26–10.27, round 128).
  - Ch. 9 (rounds 129–130, 141–146): the critical lengths and Lemma 9.12's kernel, the covariance rule, the
    self-penalty degree and Lemma 9.22, the installation identity K′⁻¹ = K⁻¹ − diag(0, I/c) behind every change of
    covariance, the derivative of an image (9.32)–(9.33), quadratic recovery, Lemma 9.36, and Prop 9.40's vector
    field (9.70), whose correction term is exactly what produces the C(g) of (9.4). Lattice steps were checked by
    brute force over all subspaces of F₂⁴.
  - Ch. 11 (rounds 132, 147–148): the restriction sequences of §11.6 and the pairing a = p̄ of §11.9, where every
    other term cancels exactly.
  - Ch. 12 (rounds 131, 149–152): the cocycle-splitting theorem. Polynomial evaluation (12.1) holds exactly in
    rational linear algebra; the expander's union bound; and §12.7's spectral synchronization, run on noisy U(d)
    data, rounds to an exact unitary cocycle within 0.002 of the true frames.
  - Ch. 13 (rounds 137, 140, 152–153): Def 13.1's dual jets on four curves over F_p (rank drops exactly when
    kP + lQ = O at the boundary), Thm 13.12, Thm 13.18 ((13.22) symbolically, the defect calculus with a control
    showing integrality matters), and the proof of Thm 13.6 ((13.26) and the final factor).
- **RH.**
  - Prop 3.154 (the two-wire estimate, rounds 133–135) is now rebuilt except for its one citation, ATG Thm B.1,
    which the Dec 12 review checked with two readers. Example 7.3 and the probabilistic steps of Lemma 7.38 (round
    136).
  - Cor 1.4 against LMFDB curves of ranks 0–4.
  - The endgame, energy ≥ 0, and Props 9.43 and 9.46.
  - The phase transport (9.2), which is right multiplication, as the quaternion identity requires.
  - The Sato–Tate and Hecke input to the Haar law. On real curves the fourth moment separates SU(2) from Pin(2)
    exactly as the paper's choice of group needs.
  - The residue category (Lemma 9.21) and the level-set costs (Lemma 9.35).
  - The quaternionic contractions and positivity (Prop 8.13, Cor 8.14), including the noncrossing determinant
    identity.
  - The restriction-family rules are mutually consistent.
  - The packet calculus, the minimal-flat homogeneity in Thm 3.27 and the Stone–Weierstrass contradiction.
  - The tripod case of Thm 3.43 is consistent with Strassen's asymptotic spectrum.
  - Prop 4.130 (the separating flags) read through, §§4.45–4.49, with its constants: the Gaussian two-wire law gives
    a √m gain (2 − √2)√m/√(2π), hence d(G, τG) ≥ 0.46, then 0.46² − 0.002 ⇒ 0.45 ⇒ 0.1125 > 0.10 (rounds 31, 39–43).
  - Lemma 6.101 lands the flags in Thm 5.29's abstract neutral category, consistent with round 29 (round 34).
  - Lemma 7.12's counts and Walsh identities (round 35); the m ≥ 2 path and its representation theory (round 38).
  - All of §3.2 (Thm 3.27, the Euclidean product formula behind Thm 3.5), rounds 55–65. Highlights: the paper's
    fermionic vertex-operator construction of the crossing estimate checked on an explicit Fock space (value at one
    = sign·det[C(i+j,i)]·δ, the paper's sign included); the local maxima of §3.2.2.1 in a p-adic matrix model; the
    extraction of §3.2.2.3 with all its precision bookkeeping. Thm 3.27 is stated over Q̄ (checked on the page image),
    which supplies the infinite residue fields the proof uses.
  - Every section of Thm 4.41's proof, §§4.45–4.56 (rounds 39–44, 50, 66, 67).
  - Inside Prop 6.123, §§6.21–6.26 on actual elliptic curves: Riemann–Roch orders at torsion and non-torsion
    points, jets over F_p, congruent-point divisibility, the triangle rank (6.91) (rounds 68–69).
  - Ch. 8's bracket identities (8.3), (8.4), (8.13)–(8.14) are consistent and met by a classical Moore-determinant
    model with exactly the paper's order convention (round 70).
  - Props 6.123 and 6.128 (the two diagrams of the restriction system, §§6.21–6.39), read through with their
    classical and probabilistic steps checked, including on real data: Chebotarev sums to 2·10⁷ and congruence
    depths against heights on the rank-2 curve y² = x³ + 17 (rounds 68–69, 74–82).
  - RH Ch. 6 set-up (rounds 115–119): §§6.10–6.11's arithmetic on y² = x³ + 17, the jet flag of Def 6.61 against
    Riemann–Roch on five curves over F₁₀₀₉, the sharpness calculus (Lemma 6.55, Thm 6.58), the four-lattice
    inequality of Thm 6.66 with a split-prime control, and Lemma 6.112.
  - ATG above the plane (rounds 108–109): both places where cube exclusion in dimension k + 1 enters §§9–15
    directly, at general k, with the sharp Hilbert constants 2 − 2^{1−r} on G(m, 2m). (These partly repeat Dec 14
    HUNT rounds 26–27.)
  - Thm 8.2's construction (rounds 164–166): the conjugation average of Prop 8.35, Prop 8.37's monotonicity and test
    paths, Prop 8.39's lengths at positive sum ((8.26)–(8.27), with the paper's own counterexample max(A,0) + max(B,0)
    excluded by (8.27)), and §8.8's recovery of quaternionic coordinates from loop traces alone, unique up to U(1).
    Round 164 partly repeats round 70.
  - Ch. 12's Gaussian clipping (round 167): the tail formula 4(u² + 2u + 2)e^{−u}, the quaternion projections with
    covariance 2cos jθ, Cor 12.4's prime facts and second primitive, with a control showing that the prime weights
    grow like 2e^{d/2}, which is why the proof uses one Gaussian vector for all prime powers.
  - The "uniformly in the dimensions" of Thm 3.5(2) is the spanning-tree bound of §3.3.8; ATG's dimension-dependent
    constants never reach RH (round 71).
  - Thm 7.2's checkable steps beyond Lemma 7.12 (rounds 176–178, 180): §7.11's volume determinant and its convexity
    step (a two-kink control violates (7.89)), Lemma 7.71's score bound (a concave control fails 400 of 400), Lemma
    7.32's midpoint identity N = M² + δ² (exact in the common apartment, strict inequality for a third flag), and Def
    7.34's Lorentz form: the key step of the direction-independence proof (r − sp is Lorentz-orthogonal to q, so
    its square is ≤ 0) fails in signature (2, 1) (control), and Thm 7.37's L^j bound 5j has room (the hypercontractive
    bound is j − 1).
  - Lemma 6.62 (rounds 191, 198): h⁰(Θ_A) = det A on E² (isogeny degrees and Cauchy–Binet), and the join of jet
    packets at distinct points has the Riemann–Roch rank min(n, m), dropping by one exactly for a principal divisor.
  - Def 6.59's canonical height normalization on y² = x³ + 17 (round 206): ĥ scales by four, satisfies the
    parallelogram law and stays within 0.72 of half the naive height, as the definition says.
  - After the dependency audit (round 215): Thm 3.24's leading term (round 216) matches the Riemann–Weil explicit
    formula on the first 1500 zeros of ζ to 10⁻⁴, the discriminant term is exactly ½mMR_K by Plancherel, and the
    band cap .61 < log 2 is what keeps prime powers out (a band with ratio 2.5 picks up the n = 2 term); Lemma 2.15's
    layer cost (round 217) on F₂⁴ subspace flags, with a supermodular control; Lemma 5.24's (5.8) (round 218) in the
    lattice model, with a control that counts one place twice.
  - Thm 3.24's proof, first parts (rounds 219–221): §§3.4.1–3.4.2's pressure rules and the copying bound (its Lagrange
    identity exact), §3.4.26's entropy rules in a Shannon model and §3.4.34's flow theorem in a classical cut model
    with ready witnesses. Each hypothesis the text states (independence, submodularity, readiness) has a control that
    fails without it.
  - More of it (rounds 222–225): §§3.4.30–3.4.32's pivot cuts and collisions, §3.4.14's Witt conventions, §3.4.24's
    Chebotarev place weights with real primes (S₃ and Q(i)), and §3.6.11's two-profile explicit formula on 1500 zeros
    of ζ, which shows the off-diagonal sum measuring frequency coincidences in ratio p^j exactly as claimed. Example
    3.134 has a second Euler term (p = 2, j = 2) besides the one it names; exposition only.
  - The rest of the proof, with the paper's own arithmetic wherever there is any (rounds 226–237). §§3.7–3.8:
    Ξ_F's functional equation and Ξ_F(1) = 2^{r₁}hR/w on five fields, and the prime ideal sum ψ_F(x) = x + O(x^{11/20}
    log² x) with real primes to 10⁷ in Q(i), Q(√5), Q(∛2); §3.6.1: the sum over zeros Q_D on actual zeros of ζ,
    L(s, χ₋₄) and L(s, χ₅), where the conductor part gives exactly ½mµR and the measured field dependence matches R to
    0.01; §§3.5.2–3.5.3: both Gaussian gauges and G(τ) exact; §§3.6.4–3.6.5: the power lemma's inclusion–exclusion and
    slope test (it needs H ≥ 16, so "H sufficiently large" is real) and the token lemma's counts and slot fractions to
    m = 10⁶; §§3.6.10, 3.6.12–3.6.15: the parameter bookkeeping of Lemma 3.130 (each of the three applications is
    needed), of (S), (H), (O) (constants uniform; Soft alone would lose the 1/m) and of the perturbation encoding;
    §§3.4.3–3.4.8 and 3.4.33: the measure ν_t, the basis formula's matroid steps, the mask comparison by graphic
    ranks, shell probes; §3.4.16: the branch order τσ, which matters in an S₃ field (the other order fails at p = 5
    and 7).
  - Lemma 11.11 (round 208, ASTRA_QUEUE item 3, partly a second pass over round 14): sorting the values u/j, v/j
    gives the stated bounds and counts exactly, sorting never raises a submodular cost (a supermodular control rises
    every time), and the positivity of f in (11.5) holds as used.
  - Lemma 9.39 (round 209, the rest of ASTRA_QUEUE item 2): the frame-independence step is the modular law, checked
    over all subspaces of F₂⁴; in the non-modular pentagon lattice it fails (control), so the proof needs the
    modularity that subobject lattices have, and it has it.
- **RH §§3.4.9, 3.4.11–3.4.13, the algebra of signals, round 253.** These are deductions, and I checked them step by step
  (nodes/rh_3_4_9_13_algebra_of_signals.md), with each step tested in a Laurent-polynomial model. The construction of
  the frequency projections, transport between centres, the Witt lifts and the cost estimates all follow as written.
  One threshold is implicit: §3.4.12's "for large t" means t ≥ Σ c_i, the sum of the LP multipliers.
- **RH §§3.4.27–3.4.29, the entropy calculus and splitting, round 254.** Checked step by step
  (nodes/rh_3_4_27_29_operations_splitting.md). The Ruzsa-type inequality needs C independent, and a dependent control
  breaks it. The splitting and compactification constants hold with room to spare: the loss is at most 0.23δ. The reveal
  step rests on a one-sentence lemma (sublinear and linear on two lines implies linear), now written out.
- **RH §§3.5.4–3.5.7, terminal bits and approximation at infinity, rounds 255–256.** Checked step by step (nodes/rh_3_5_4_5_terminal_bits.md). The
  bit-recovery matrix is triangular with diagonal one exactly because b² = b, and the sensor constants (the tent
  integral log(9/8), Z₁Z₂/Z_{3/2}² → 9/8) are exact. One step says "by sublinearity" where it also needs linearity on each
  axis, which round 254's lemma supplies. §§3.5.6–3.5.7 (round 256, nodes/rh_3_5_6_7_norm_and_approximation.md): the
  move count, the binomial bound (which uses ε_g = e^{−g} exactly), orthogonal-block errors and rounding in O_F at
  infinity all hold. All of §3.5 is now checked.
- **RH §3.9.2, Ch. 5 and Thm 10.19, rounds 238–244.** §3.9.2's sector masses, polars, slab constants (C₀ = 10) and cell
  fitting, and the Hall matching on SO(2) arcs and on S₄ (238–239). Ch. 5 wherever it has arithmetic or finite
  combinatorics (240–243): Lemmas 5.9 and 5.11 and (5.5) on F₂⁴ and F₂⁵ flags; (5.10) and Prop 5.27 with actual
  primes, where J_p ≥ ⟨X, F⟩ with equality except at the primes dividing the saturation index; the product formula and
  degree-zero divisors in Z[√2], whose error bound log(1 + √2)/2 is attained; (5.22), Example 5.60 and the permutation
  criterion of §5.10.1. Thm 10.19's reversal, effective widths and volume bounds in the classical curve model, where
  the volume is exactly Π(u_i)₊ and charging µ instead of ν on the target miscounts (244). Read only: §§5.4–5.7, Thm
  5.62's ultraproduct construction, §§5.10.2–5.10.4, Cor 10.20, Lemma 10.21 and §§10.3–10.11.
- **Ш Ch. 8 in one place, rounds 245–252.** Ch. 8 is where the Ш paper takes in RH §3.4 (simultaneous congruences for
  products), and BSD uses its Thm 8.19. What holds:
  - Thm 8.19 and Example 8.21 in exact Witt arithmetic over W(F₄): no integer row cuts out the graph of [α], and
    Frobenius moves it to a complement, which is why Witt scalars are allowed (245). Its proof's arithmetic in
    §§8.2.5–8.2.6: powering to the Teichmüller lift, the periodic resolution behind flatness (fails when p is a zero
    divisor), digit-layer lengths, and the count that finds an unramified prime in (n, 2n], which needs only
    R < about n/2 (250).
  - Thm 8.40's rules for successive tests in the Shannon depth model; a non-submodular control breaks convexity (246).
  - Thm 8.45's Wishart estimate by Monte Carlo at the edge of its hypotheses, with wide margin, and its l = m = 1 case
    exactly (247); §8.6.1's digit-depth bookkeeping, where (1 − b)a_{i−1} = D_i is an identity and the final factor
    (1 − (b − a)a₁)₊ is essentially 1 at the shares Lemma 8.63 supplies (251).
  - Thm 8.64's parameters (Example 8.54 needs log d ≥ 10) and §8.7.4's estimates (248); Lemma 8.63's proof, where the
    tangent scores l_c(t) = 2ct − c² make the Jensen rule keep exactly the same-bin product, and A/M ≤ e^{−30L} (252).
  - Still read only: the parts imported from RH §§3.4.33, 3.9.2.8, §§8.6.2–8.6.3, the summation behind Lemma 8.63's
    1 − e^{−20L}, and the leakage bound by tangent and secant comparisons.
- **Ш Ch. 9, round 249.** Thm 9.6's tensorization of optimal scores, brute-forced over every subspace of F₂⁴ and F₂⁶:
  the joint optimum with block tests (coupled or not) is the sum of the parts, and a test mixing blocks breaks it; the
  triangle inequality for separate inputs; Examples 9.5 and 9.13; Thm 9.27's units, and its k fits Def 8.55's bound
  k ≤ exp L. Read only: Thm 9.9 and Thm 9.27's realization.
- **Ш.**
  - Lemma 1.3, with the proves-too-much test against Ш^S.
  - The packing theorem: its sharpness example, the fact that it is trivial on classical families, and now its whole
    proof (§§4.1–4.7, rounds 101–104): the packing center in a non-classical lattice of lines, the bookkeeping, the
    coupling Lemma 4.22, the contractions of Lemma 4.28 (strong convexity cancels the root term exactly) and the
    numbers in the proof of Lemma 4.19, with log N ≤ P¹⁰⁵ shown to be the condition that bounds the step count.
  - The collision theorem (Thm 22.2).
  - The one-digit constant, which is independent of M, K and P.
  - The final contradiction and Cors 30.1–30.2.
  - §§24–28, the analytic heart of the paper (rounds 84–91): Lemma 24.3's surjectivity on an actual curve over F₁₀₁
    with a control showing the J − g margin is needed; Thm 24.12's simultaneous paths on a ramified 7-adic example
    (y² = x³ + 32x − 62 over Q(∛7)), integral divided differences at nodes with one reduction; Lemmas 24.13–24.14;
    the bin readings, third reading and descent inequality of §25 with the exponent chain at the extreme constants;
    the Pascal-block identity (26.8) exactly; Lemma 27.8 and Thm 27.6 in a linear model; Lemma 28.5 in an
    arithmetic model (reduction mod 3 on Q⁴), with a control showing its height-zero hypothesis is used.
  - Lemma 21.12's table packing, exactly (round 92).
  - §25.3 on actual theta sections (the global error's relative rank equals the kernel fraction exactly), §25.4's
    colors, and §§26.1–26.4 (switches, the degree integral, one flag for all changes of center), rounds 93–96. The
    extracted text of Prop 24.9's pole bound was ambiguous; I read it from the PDF image (C_Hν st(J/n)(d² max ĥ +
    log 2d)), and with the other reading Lemma 26.9 would fail.
  - §§21.2–21.3 (equality of squared norms, orthogonality on disjoint blocks) and Lemma 21.9 on a non-flat CAT(0)
    cone, with a control; §23.1's slots and the binomial array θ^j·binom(j, i) against Thm 7.2's conventions (round 126).
  - §25.1's constants are mutually consistent (‖f_y‖² = 200Bg² = k*, round 138); §26.6's branch degree bound and
    (26.10) in exact integers (round 139).
  - The flag calculus that BSD imports from this paper (rounds 168–171): §7.3.6 (Lemma 7.18's two descriptions of
    an apartment for all upper sets, cell masses, concavity of flag degree with a submodular control, the CAT(0)
    comparison with a third flag, specialization and Example 7.23), §7.3.7 (leakage, commutative squares, whose
    bound is attained, grading, truncated distance, clipping), §7.3.8 (hinges and Lemma 7.35's quantiles along a
    chain, using pairwise laws only, with an ascending-quantile control) and §§7.5.3–7.5.4 (poles, Harder–Narasimhan
    cuts, the flag-pairing bound, clipping of degrees), all on subspace lattices over F₂, which are modular but not
    distributive. Also §16.3's valuation lengths in a discrete model of the Witt ring (node lengths ikm, the digit
    bound) and §17.2's Lemma 17.11 (node interpolation, the wire-width step with a degree control), rounds 172–173.
  - §21.1's extremal budget (Lemma 21.5) by linear programming, where strict convexity of r is what forces
    extremality (a concave objective keeps non-extremal budgets); §21.5's mean flag in a non-flat CAT(0) cone
    (Busemann convexity, with a sphere control); the threshold inequalities in the proof of Prop 23.4, with controls
    for the factor L² and the dyadic mesh; §25.2's common frame (theorem of the cube for θ, the frame ratio read from
    the PDF image, Cauchy bounds, triangular multipliers with controls). Rounds 160–163; every subsection of §21
    now has a round.
  - The Gaussian family and reading flags (Def 3.20, Lemma 3.22, Example 3.23) in an entropy model, where Example
    3.23's four flags have an indefinite Gram matrix, so no common Gaussian realization, as the paper says; and the
    ray certificate Def 13.3, whose constant c = √(log 2) I read from the PDF image (the extracted text drops the
    root), matching Def 3.20 (round 179). §16.1's shell integrals and Example 16.7 (round 184); §17.1's packing
    distance, grading and graded flag costs, with a reversed-weights control (round 185); Thm 17.5's Beneš step,
    exhaustive to 8 lanes with exactly 2k − 1 swap layers and a search showing 2k − 2 do not suffice (round 186); Thm
    17.15's leakage estimates (round 187). Then (rounds 188–197): Prop 15.21's leakage score, Thm 14.1's bin separation and
    Example 14.2, §13.2.5's Fano overlap (realizable over F₂ only, exactly what the proof needs), Thm 18.5's minimax
    step, §7.3.4's linear systems, and §§7.5.5–7.5.6 (separation with rebate and lattice modification) in an honest
    arithmetic model of lattices in Qⁿ reduced mod p, where the rebate is the p-part of a saturation index; §15.2's
    change-of-basis bound. After these, 69 of BSD's 258 citations of this paper land in sections scripted tonight,
    and 48% in scripted sections overall (round 193).
  - §7.3.5 (round 211): coarsening the length scale and the Serre quotient by length-zero objects, on quiver
    representations over F₂. Closure of null objects needs a nonnegative length, and length passes to the quotient only
    because denominators have null kernel and null cokernel; both have controls. §7.3.9 (round 212): the two
    distances bound each other, grid rounding costs at most δ√|V|, and lifts of cuts become nested only after the
    join the text takes (raw lifts fail in most cases). §7.3.2 (round 213): Thm 7.6's Helly step and Example 7.7
    on a simplex in R⁷ by linear programming, and the recursion R_{j+1} = ⌊√R_j⌋ against (7.1)'s S and N.
  - Two statements are one step generous: Lemma 24.14 (and (26.10)) lose H_p rows where H_p − 1 would do. That costs
    nothing.
- **Tate.**
  - Part I (Lemma 2.12), Lemma 5.5 and (6.1).
  - All of §12: the scales, the template list (polynomial in t, as needed) and the direction of reduction.
  - The pole-order argument.
  - Everything above surfaces is published reduction: Morrow/de Jong, Ambrosi Cor 1.2.3 (smooth proper over finitely
    generated fields), Kummer (round 37).
  - §13's leading-coefficient bookkeeping (rounds 181–183): Lemma 13.7's three degrees on integer models, Lemma 13.12
    on a constant curve and on the Legendre curve over F_p(t) (the Euler product is exactly 1 to degree 4, as the
    lemma predicts, and a wrong local sign breaks it), and Cor 14.1's Artin–Tate display on E₁ × E₂, which gives
    #Br = (a − b)², an integer square for all 717 pairs tried; with the exponent of q changed it is not.
- **Lean route (round 33).** RH for L(E,s) is proved inside the weak BSD build (statement read, faithful), by a route
  with no quaternions and heavy use of the Dec 14 SA machinery.
- **Scripts.** 254 in `tools/` (253 Python, 1 shell), each printing PASS or FAIL, most against a control. The logs are
  in `logs/`.
  Full rerun on 20 Dec (17:25–17:45 UTC, the 150 Python scripts as of round 153): 143 pass; 6 are audits that take
  paper or Lean paths as arguments (hlcites, imports, lean_closure_audit, rh_honest_register_audit,
  rh_import_use_audit, xref386) and were run with those arguments in their own rounds; 1 (rank_metric_poincare_probe)
  is an exploratory probe that prints a ratio rather than PASS. Second full rerun on 20 Dec (18:30–19:04 UTC, the 193 Python scripts present when it started or was resumed, through round 196): 184 print
  PASS; 7 are audits that take paper or Lean paths (the six above and bsd_sha_import_coverage) and were run with them in
  their own rounds; rank_metric_poincare_probe prints a ratio; rh_3214_fermion_crossing hit the 400 s limit while two
  reruns shared the machine and passes when run alone (about ten minutes). The fifteen later scripts (rounds 197–213, less the reading rounds 199 and
  201) each ran in their own round, and all fifteen passed again in one batch at 19:16 UTC.
  Third full rerun on 20 Dec (19:18–19:28 UTC, on the final commit, all 208 Python scripts): the 200 that run without
  arguments all pass, rh_3214_fermion_crossing included (logs/third_full_rerun_1920.txt); the 7 path-taking audits and
  the ratio probe were run in their own rounds.

## The structural picture (rounds 29, 39–42, 47)
Thm 7.2 needs a positive mixed term κ > 0, and gets it from RH's separating flags (Def 4.19 / 6.18). The paper builds
them from tensor functionals whose two-wire switch volume grows like w√(log d) (a Gaussian-width law, the Euclidean
asymptotic spectrum of ATG/ET). That gives a √m gain on concatenated tensor powers, while every rank functional
gains at most log 2 (rounds 39–42). So the paper's mechanism is non-classical. Lemma 6.101 realizes the flags in an
abstract category, never in honest bundles (round 34).

Correction (round 47): round 29 claimed that separating flags cannot exist in honest linear algebra at all. Its
argument works for a Hilbert–Schmidt metric but not for the paper's rank metric, so that claim is withdrawn and the
question is open. If honest separating flags do exist, Part II might be simplified. Neither way is there a gap.
## Not checked
The full chapter-by-chapter list is in `DEPENDENCIES.md` §2. In short:
- RH: Ch. 2; in Thm 3.24's proof §§3.6.2–3.6.3, 3.6.6–3.6.9, 3.6.16–3.6.17 and §3.9 beyond its sector and Hall steps (rounds 238–239); about 40 of the 56 sections of Ch. 4; Ch. 5's ultraproduct and extension machinery (§§5.4–5.7, Thm 5.62's proof, §§5.10.2–5.10.4); §§6.4, 6.7–6.14
  and the rest of §§6.4–6.20 beyond rounds 115–119; the rest of Thm 7.37's proof and the limit arguments around rounds
  176–180; §§8.1–8.6 and (8.25) of Thm 8.2 (read only); §§10.3–10.11 beyond Thm 10.19's bookkeeping (round 244); ATG Thm 5.8 above the plane beyond its two
  direct uses of cube exclusion.
- BSD: most of Chs. 3, 4, 6, 7 and 10 (outline); §10.28's cohomology (its algebra is rebuilt, round 174); Ch. 16;
  throughout Part II the ultralimit, diagram-category and distributional steps (read, not scriptable); the
  generic-category steps of Ch. 14.
- Ш: Chs. 2, 5, 8–12, 19, 20 and most of Ch. 6 (unexamined); §§16.2, 16.4, 17.3.1, 17.4, 7.3.1 (read in passing);
  §§13–15 and 18 beyond the steps scripted in rounds 179, 188–192 and 197; §21.4 beyond Lemma 21.10 and the ultralimit
  steps of §§21.1, 23 (read); Chs. 29–30 (outline).
- Tate §§8–11 (covered by the Lean surface theorem, if one trusts the build) and §13.3's deformation of torsors.
- The Lean build myself (cache blocked here; Sutherland's reported build covers it).

## Odds (updated after round 248)
| Claim | First pass | After r30 | Now |
|---|---|---|---|
| Weak BSD over Q is true (Lean, checked outside by Sutherland: BSD challenge 8/8 per write-ups) | ~85% | ~85% | ~97% |
| RH for L(E,s), m = 1 (proved inside the same build, statement read) | ~85% | ~85% | ~97% |
| Ш finite for abelian varieties over number fields (ShaAV challenge) | ~80% | ~80% | ~95% |
| RH for all symmetric powers m ≥ 2 (paper only; same route as m = 1, round 38) | ~60% | ~62% (~70% local repairs) | ~69% (~77%) |
| BSD paper's own proof as written | ~55% | ~60% (~68%) | ~75% (~81%) |
| Sha paper as written | | ~58% | ~72% |
| Tate for divisors in full generality is true (Lean surfaces + Ambrosi 2018, round 37) | ~60% | ~65% | ~92% |
| BSD formula over function fields (FunctionFieldBSD challenge) | | | ~95% |

Rounds 245–248 added one point to the Ш-paper row: the four Ch. 8 theorems that carry RH §3.4 into Ш now have checks, and none failed.

Rounds 238–244 added about one point to the Sym^m and BSD-paper rows: the parts of RH Ch. 5 and Thm 10.19 that
BSD cites about 75 times now have checks wherever they have arithmetic, and none failed.

Rounds 219–237 raised the Sym^m, BSD-paper and Ш-paper rows by about two points: most of RH Thm 3.24's proof, which
the Ш paper cites 151 times, now has checks on actual zeros, fields and primes, and none failed. The drop after
round 215 came from finding that proof unread, so these rows recover only part of it.

The Lean's RH route is not the paper's (round 33): no quaternions in the RH branch, heavy use of the Dec 14 SA machinery.
So the build certifies the theorems, not the papers' routes. Round 29's finding is about the RH paper's route only.
The Sym^m row rose after rounds 39–43 rebuilt Prop 4.130, the step where the paper's route is least classical. Since
m ≥ 2 uses exactly the m = 1 machinery (round 38), that row is also my estimate for the RH paper's route as written.
Rounds 44–73 nudged the Sym^m and BSD-paper rows up by two points each: every section of Thm 4.41 and all of RH §3.2
are now read with scripted steps, and every lemma of BSD Thm 15.1 is rebuilt. They stay well below the Lean-backed
rows because each of those parts has a single reader and the paper's non-classical step (queue 1a) is still open.
Rounds 84–92 raised the Sha-paper row by five points: they rebuilt §§24–28, the part of the paper that turns two
reductions modulo a prime into a lower bound on a pairing, on actual curves and in honest linear and arithmetic models,
and none of the controls turned up a misused hypothesis.
Rounds 93–107 raised the Sha-paper row by three more points and the BSD-paper row by two. They rebuilt the whole
proof of the packing theorem, which both papers use, the rest of Ш §§25–26, and all of BSD Ch. 14, the chapter
that turns the packing bound into the Frobenius comparison at a second prime. The RH rows did not move, because
these rounds did not touch the RH paper and its non-classical step (queue 1a) is still open.
Rounds 108–125 raised the BSD-paper row by two more points. They rebuilt Ch. 5 and §7.8, which finish the
"points ⇒ vanishing" direction, and the checkable core of Chs. 8–10 and 13 on the other side: the determinant law,
its block limit, the pair construction and the spectral concentration that makes the 4r_an directions exist. All of
it is consistent to many digits, and the one proves-too-much test there (Example 10.79) behaves as it must. The
volume-side inequalities of Ch. 8 and the cohomology of Prop 10.78 are still read only, so the row stays well below
the Lean-backed ones. The Sym^m row did not move: rounds 115–119 touched RH's set-up, not its non-classical step.
Rounds 126–153 raised the BSD-paper row by two more points, the Sym^m row by one and the Sha row by one. Every
section of BSD Chs. 9, 11, 12 and 13 now has a round, and the checkable algebra in them (changes of covariance,
the vector field behind C(g), polynomial evaluation, spectral synchronization, the conservation identities) is
exact. What keeps the BSD row below the Lean-backed rows is that these chapters have one reader and that their
ultralimit and category steps can only be read, not scripted. The Sym^m row moved because Prop 3.154, which feeds
the separating flags, now rests only on ATG Thm B.1, a result with two readers. Rounds 138–139 rechecked §§25.1 and
26.6 of the Sha paper.
Rounds 154–166 raised each of the three paper rows by one point. Every section of BSD Ch. 8 and every subsection of
Ш §21 now has a round, and Thm 8.2 of the RH paper, which builds the quaternionic tests, now has its checkable steps
scripted (the positive-sum argument and the recovery of coordinates from traces). Two of these rounds turned out to
repeat earlier checks in part (round 160 repeats round 126 on §23.1, round 164 repeats round 70 on (8.13)–(8.14));
ROUNDS.md says so. The rows stay below the Lean-backed ones for the same reasons as before.
Rounds 167–171 raised the BSD-paper and Sha-paper rows by one more point each. Until round 168 the flag calculus that
BSD imports from the Sha paper (§§7.3 and 7.5, about 75 citations) had only its four-point estimate checked; its
apartment, degree, leakage, hinge and clipping statements now hold exactly on non-distributive subspace lattices.
Rounds 172–175 (Ш §§16.3, 17.2; BSD §§10.28–10.29) moved no row: they confirm already-read steps.
Rounds 176–187 raised the Sha-paper row by one point. They scripted Def 13.3's ray certificate (with its constant
read from the page image), the shell integrals of §16.1 and §17.1's packing machinery, including Thm 17.5's Beneš
step and Thm 17.15's leakage bounds, none of which had a check before. The RH rounds (176–178, 180) reached Thm 7.2
beyond Lemma 7.12 but not the non-classical step, so the Sym^m row stays. The Tate rounds (181–183) tested §13's
leading-coefficient bookkeeping and the Artin–Tate display on real examples; they support the function-field row,
which is already Lean-backed.
Rounds 188–214 raised the Sha-paper row and the BSD-paper row by one point each. On the Ш side they reached the
most-cited read-only spots BSD imports (§§7.3.4, 7.5.5, 7.5.6) and more of §§13–18, using an honest arithmetic model
for the reduction axioms. On the BSD side they scripted four Ch. 3 lemmas and compared BSD's restatements of Ш
results with their sources, finding them consistent. Rounds 208–209 gave scripted steps to queue items 2 and 3 of
the RH paper (Lemmas 9.39 and 11.11), but those are classical steps, not the non-classical one, so the Sym^m row did
not move.
Round 215's dependency audit lowered the three paper rows by three to four points. Nothing new went wrong; the change
is that about half of each paper turned out to have no round at all (`DEPENDENCIES.md`), including RH Thm 3.24's
proof, which both the RH route and the Ш paper's Chs. 8–9 rest on. The Lean-backed rows do not move.
