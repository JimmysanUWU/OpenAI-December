# Queue for a second reader (ranked by load and by how little has been checked)

Each item: where, why it carries weight, what a second read should test. Status at the end of each line.

## Start here: the ranking after round 215's dependency audit

Round 215 (`DEPENDENCIES.md`) found that about half the pages of each long paper had no round, and that the most
cited of those parts had none at all. This is the order I suggest for a second reader's first hours. Numbered items
further down keep their old numbers.

1. **NEW: RH Thm 3.24 (localized packet estimate) and its proof, RH §§3.4–3.9 (about 150 pp).** The Ш paper cites
   §3.4 151 times (mostly from its Chs. 8–9), and RH's own route uses Thm 3.24 for the arithmetic input. Only the
   leading term is checked (round 216: the explicit formula on 1500 zeros of ζ, with the band cap below log 2 keeping
   prime powers out). Test: the flow theorem's rules (§3.4.34, Defs 3.104–3.105: Q ≥ 0, convex in starts and depths,
   Q_v ≤ Q and Σ n_v(Q − Q_v) ≤ Σ h(X_i)) against a Shannon-entropy model; the sharp half-space excess estimate of
   §3.6; the sector partition and Hall injections of §3.9.2. Status: leading term checked (216); §§3.4.1–3.4.2, 3.4.26 and
   3.4.34 rebuilt in honest models with a control for each hypothesis (219–221: planar width model, Shannon model,
   classical cut model with ready witnesses). Rounds 222–237 then checked the paper's own arithmetic across the
   proof: §§3.7–3.8 on five fields with primes to 10⁷, Q_D on zeros of three Dedekind zeta functions (the ½mµR
   coefficient measured), the Gaussian gauges, the power and token lemmas, the parameter bookkeeping of §§3.6.10–3.6.15,
   the matroid and graph steps of §§3.4.3–3.4.5, and the branch order in an S₃ field. No gap. Round 253 checked the algebra of
   signals (§§3.4.9–3.4.13) step by step. Round 254 checked §§3.4.27–3.4.29 and rounds 255–256 all of §§3.5.4–3.5.7 the same way. What is left for a second reader:
   §§3.6.2–3.6.3, 3.6.6–3.6.9, 3.6.16–3.6.17. §3.9.2's sector partition and Hall step were rebuilt in
   rounds 238–239.
2. **Item 1a below: RH Thm 4.41 / Prop 4.130 / §6.40**, the paper's non-classical step. Status unchanged.
3. **NEW: RH Ch. 5 (Thms 5.29, 5.39, 5.62, Lemma 5.24) and RH Thm 10.19 / Cor 10.20.** BSD's two heaviest RH imports
   (about 40 and 35 citations). Lemma 5.24 (loss of degree on reduction, (5.7)–(5.8)) is the RH form of Ш §7.5.5's
   separation with rebate, which round 195 checked in a lattice model; Thm 10.19 was read in rounds 8, 9, 14 only.
   Status: Lemma 5.24 rebuilt (218); every Ch. 5 section with arithmetic or finite combinatorics rebuilt (240–243);
   Thm 10.19's reversal, widths and volume bounds rebuilt in the classical curve model (244). Left for a second reader:
   the ultraproduct and extension machinery (§§5.4–5.7, Thm 5.62's proof, §§5.10.2–5.10.4) and Cor 10.20 / §§10.3–10.11.
4. **NEW: Ш Chs. 8–9 (Thms 8.19, 8.40, 8.45, 8.64, 9.6, 9.9, 9.27).** The consumers of RH §3.4 and part of the
   existence theorem for the arithmetic square; BSD uses Thms 8.19 and 9.27. Status: rounds 245–252 checked Thms 8.19, 8.40, 8.45, 8.64, 9.6 and Thm 9.27's units,
   plus the arithmetic of §§8.2.5–8.2.6, §8.6.1 and Lemma 8.63's proof; no gap. Left for a second reader: §§8.6.2–8.6.3, Thm 9.9,
   Thm 9.27's realization and the RH §3.4 imports.
5. **Item 0 below: ATG Thm 5.8 above the plane** (one reader). Status unchanged.
6. **NEW: BSD Chs. 4 and 6 (Thms 4.16, 4.45, 4.74, 4.121, 6.8).** The comparison of translated flags in the
   r_alg ≤ r_an direction, about 245 pages mostly in outline. Status: outline.
7. Then items 2, 4, 1, 9 below, and Ш Chs. 2, 5, 10–12, 19–20 (the rest of the existence theorem).

**Round 33 note.** The theorems (weak BSD, RH for m = 1, Ш finite, function-field BSD, Tate in dim ≤ 2) are now
reported kernel-checked by an outside build (Sutherland: no failures; weak BSD 8/8 per write-ups, round 46). The Lean proves RH m = 1 by its own route, so every item below
is now about the papers' routes, and items 0, 1a, 1, 2 matter most for symmetric powers m ≥ 2, which have no Lean.
Item 7 (SA, Dec 14) is not load-bearing for the RH paper but appears to be for the Lean route.

0. **NEW, round 20: RH Thm 3.5 (arithmetic tensor product formula in every dimension, §§3.2–3.3, ~60 pp) and
   ATG Thm 5.8 for k + 1 ≥ 3.** In the Dec 12 family only the plane was load-bearing (HUNT round 26), and Astra's
   check of ATG §§6–15 covered d = 2 only. RH needs "a single choice of functionals on the union of apartments of
   arbitrarily large dimension" (RH L5911), via ATG Cor 5.9 (Hilbert-space functionals from flats in every
   dimension). So the induction step above the plane is now load-bearing for RH, BSD and Ш, with one reader (C,
   Dec 12 rounds 12 and 45). RH Thm 3.5 is a new all-dimension analogue of AC Thm A.1 (planar), proved inside RH and
   not read by anyone. Test: the d-dependence of every constant in ATG §§9–15 (Astra noted "h^{O(1)} load bins at
   fixed dimension"); Cor 5.9's frame/cluster-point step needs no uniformity in d, but RH Thm 3.5(2) claims an
   O_S(log m) bound "uniformly in the dimensions". Check where that uniformity comes from. Then (3.1) on a two-leg
   matrix test, where H = s log rank. Status: statement checked (round 20); RH §§3.2–3.3 read by C with scripted
   steps (rounds 55–65, no gap; Thm 3.27 is over Q̄). Still one reader, ATG above the plane still only C's Dec 12
   rounds. Round 71 traced the uniformity in d of Thm 3.5(2): it is the spanning-tree bound of §3.3.8, intrinsic to
   S, and ATG's d-dependent constants never reach RH (only existence of a flat for each d is used). What is left:
   ATG Thm 5.8's existence above the plane. *Rounds 108–109 (with Dec 14 HUNT rounds 26–27):* the two places where
   the missing (k + 1)-flat is spent directly, the Grassmannian port graphs of §10.3 and the coordinates of Thm 12.1,
   now have C passes at general k; the rest of §§9–15 uses k only through Θ_k constants fixed before h → ∞. A second
   reader would add most by following one full pass of §§13–15 at k = 2 (the first dimension that matters only for RH).
1a. **NEW, round 29: RH Thm 4.41, Prop 4.130 (§§4.45–4.46) and §6.40, where the system becomes non-classical.**
   **Round 47 correction:** the impossibility argument below is valid for a Hilbert–Schmidt metric only; for the
   paper's rank metric it is open whether honest separating flags exist (a Poincaré-inequality question for the
   rank-metric Grassmannian). Read the rest of this item with that in mind; the pointers to §4.47 and §6.40 stand.
   Separating flags (Def 4.19 / 6.18), needed for Thm 7.2's κ > 0, cannot exist in any rank category whose lengths
   are normalized dimensions of vector spaces with copy changes acting linearly (round 29: three random
   permutations already force near-repetition by a spectral-gap argument). So the RH system's generic category is
   necessarily exotic, and the honest geometry (Riemann–Roch counts, Taylor coefficients, Frobenius graph lengths)
   enters it only through the metric embedding of Thm 4.41 and the agreement check of §6.40. Test: that every rank,
   degree or length used in Chs. 9–11 (Prop 9.23's graph quotient length d(Ap^j + B), the packet lengths, (9.22))
   is one that §6.40 proves agrees between the two realizations. Status: unread, highest value per page.
   *Round 34 addition:* Lemma 6.101 lands the separating flags in Thm 5.29's abstract neutral category, which is
   consistent. Round 29's obstruction is uniform in dim U, so it also rules out ultraproducts, continuous geometries and
   finite von Neumann algebras: G must be non-Hilbertian. Check that no step of Chs. 6–11 picks a basis, inner product,
   Gram determinant or trace on the bare register or its copies, or realizes the register inside spaces of sections.
   (Round 45: a phrase audit of Chs. 6–11 finds no such use; what remains is an implicit honest model in Ch. 6's realization functors.)

   *Round 35 addition (open question, possible simplification):* Thm 7.2 needs only Lemma 7.12's three fixed tests
   (Walsh shear, bit-string permutation, parity signs), not all of (4.16). Can an honest vector-space flag pass them
   with transposition displacement ≥ 0.01? If yes, Thm 7.2 does not need the non-classical system at all.

   *Round 39 pointer (most specific):* RH §4.47 (L24126–24296), where (4.178) is supplied. For every rank-type
   volume the bracket in (4.178) is ≤ log 2, so the bound is vacuous classically; the paper needs a gain growing like √m
   on concatenated tensor powers. Check that the functional of Prop 4.115 really has it.

   *Rounds 66–67:* every section of Thm 4.41's proof (§§4.45–4.56) now has a C round (39–44, 50, 66, 67), no gap.
   Still one reader. What is left in this item is Prop 6.123 / §6.40's agreement check.

   *Rounds 68–69, 74–83:* Props 6.123 and 6.128 and §6.40 now read by C with their classical and probabilistic steps
   checked (some on real data). Every proof step of item 1a has a C round; it still has one reader, and the round 47
   question (honest separating flags in the rank metric) is open. A second reader should start at §4.47 and Prop 6.128.

   *Rounds 133–135:* the elementary content of Lemma 3.150, Lemma 3.152 and Prop 3.154 (the Gaussian two-wire law
   that gives the √m gain) is now checked numerically: (3.26), the block sign, the halving induction for (3.29) with
   C₀ = 2C₁, the logistic scale mixture, and the final O(w) error uniform in d and s (constant ≤ 0.33 on d ≤ 10⁶).
   The one input not rechecked there is [AR, Thm B.1], the scored exterior-power formula. [AR] is ATG (Dec 11), and
   that theorem is node T1d of the Dec 12 review, read by both C and Astra (nodes/T3B.md, checked:2).

1. **RH Chs. 5–8, existence of the restriction system for E (Thms 5.62, 6.50, 6.66, 7.2, 8.2; Section 6.1 rules 1–9).**
   Every later step is formal once a system with these rules exists: energy ≥ 0 (Thm 10.19) and the local savings
   (Prop 9.46) are derived from the rules. Test: does the system built from E really satisfy rule 4 (two-prime radix
   isomorphism), rule 9 / (6.4) (crossings through duration log p·ν₀δ) and fullness (6.3) at every good prime at once?
   Look for a definition that makes "length" or "degree" multiplicative or semistable by fiat in an ultralimit.
   Status: read in outline only. *Rounds 164–166:* Thm 8.2's checkable steps (Prop 8.35's conjugation average, Prop 8.37's
   paths, Prop 8.39's positive-sum lengths, §8.8's recovery of quaternions from traces) now have C scripts, no gap; the
   construction's ultralimit and diagram steps (§§8.1–8.6, the path limit (8.25)) are still read only. *Rounds 176–178, 180:*
   Thm 7.2's checkable steps beyond Lemma 7.12 (§7.11's volume determinant, Lemmas 7.71 and 7.32, Def 7.34's Lorentz
   form and the direction independence of B(p), Thm 7.37's L^j bound) have C scripts with controls, no gap; Thm 7.37's
   coupling argument is read only.
2. **RH Thm 9.1 / Section 9.5–9.7: crossing rule (9.2), phase γ ↦ γh_p^j at every crossing.** The only place E's
   Frobenius enters. Prop 9.23 (graph of π^j) is classical and checked; the passage from the special-fibre graph to
   the transport of projections at all evaluations simultaneously (Props 9.29, 9.30, Lemmas 9.35–9.39) is not.
   Test: a proves-too-much check, e.g. whether the same steps go through with h_p replaced by the Frobenius of a
   different curve. Status: read only.
   Round 24: Props 9.29, 9.30 and the Sato–Tate part of 9.40 rebuilt (identity for g′ = gh^j, fourth-moment check of
   SU(2) vs Pin(2) on real curves). What remains for a second reader: Lemma 9.21's residue category and Lemmas
   9.35–9.37.
   Round 209: Lemma 9.39's frame-independence step is exactly the modular law (exhaustive over F₂⁴; fails in the
   pentagon lattice, as a control). Round 54 had covered Lemma 9.37. Still for a second reader: Lemma 9.21's residue
   category, Lemmas 9.35–9.36, and the proves-too-much test above (another curve's Frobenius in place of h_p).
3. **RH Lemma 11.11 (11.5): position-uniform bound for short-band costs A(1_J R⁻¹ H).** Lemma 11.15 needs it uniform
   in the interval's position; a hidden dependence on log frequency would break RH. Status: statement read.
   Round 14 reduced the uniformity to Thm 10.19(i)'s translation rule; round 208 scripted the sorting bounds, the step
   from submodularity to subadditivity (a supermodular control fails every time) and the positivity of f. Still for a
   second reader: the integral representation of R⁻¹H by translates of U and (11.6).
4. **BSD row and column estimates: Thms 3.85, 4.16, 6.8, Lemma 7.13, Prop 7.51–7.52 (proof of Prop 3.1, §7.8).**
   The whole "points ⇒ vanishing" direction. Test: where exactly r_alg enters (translation by points, height
   pairing) and that the 2r from the auxiliary register is not double counted with the column's r term.
   Status: deduction and weights checked (round 16); Ch. 5's insertion machinery rebuilt (rounds 110–114) and §7.8's
   numbers, column bound and final chain rebuilt (rounds 120–121). Thms 3.85, 6.8 and Props 7.51–7.52 still outline.
   Second-reader value: low to medium.
5. **BSD Thm 15.1 core (Lemmas 15.9–15.17): vanishing ⇒ independent rational points.** Test: rationality of P*
   (Lemma 15.15) and independence from the Gram condition (15.1). Status: every lemma of Thm 15.1 rebuilt with
   exact constants (rounds 11, 18, 19, 72). Second-reader value: low.
6. **Sha paper, §4 packing theorem (Thm 4.4, also BSD Thm 14.26 — shared by Ш and BSD, round 22), §22 packing step and §§26–29 increment bound δ_e ≥ c/P (with Prop 2.4).** The contradiction
   |δ_e| ≤ P⁻⁴ vs δ_e ≥ c/P. Test: that c is independent of M and of the auxiliary field K, and that every use of
   local solubility is at a good place (round 15's proves-too-much test). Lean Comparator exists.
   Also Sha §7.3 (flag calculus on internal score lists: Def 7.22 specialization, CAT(0) completion, four-point
   estimate): the BSD paper imports its whole flag calculus from here ([34, §§7.3, 7.5, 16]), so a gap there hits
   BSD and Ш at once (round 17). The CAT(0) and Reshetnyak steps are classical; the internal/legal-family and
   strictification parts are new.
   *Rounds 84–92:* C has now rebuilt the increment machinery §§24–28 (Taylor packets on a real curve, simultaneous
   paths on a ramified 7-adic example, bins and the descent inequality, Pascal blocks, block counting and Thm 27.6 in
   a linear model, Lemma 28.5 with reduction mod 3 as the test) and Lemma 21.12. No gap. Still one reader. A second
   reader would add most at §§25.1–25.4 (the complex places) and §§26.1–26.4 (one flag for all changes of center).
   *Rounds 93–96:* C has since rebuilt §25.3 (localization on actual theta sections), §25.4 (colors), §§26.1–26.4
   (switches, degree integral, one flag); no gap. *Rounds 101–104:* C rebuilt the whole proof of the packing
   theorem Thm 4.4 (§§4.1–4.7: center, bookkeeping, Lemma 4.22 coupling, Lemmas 4.25, 4.27, 4.28 and Lemma 4.19);
   no gap. *Rounds 97–100, 105–107:* the BSD side, Ch. 14 §§14.2–14.10 (Thm 14.3's proof, including the Gaussian
   limit in Lemma 14.24 that feeds Thm 14.26), rebuilt; no gap. Everything in this item now has one C pass and no
   second reader. Best single place for a second reader: the passage to Gaussian pair laws and the common rank
   lattice in BSD §14.6 (read, not scripted), then Sha §4.3 (grading at the center, ultrafilter limits).
9. **NEW, rounds 122–124: BSD Ch. 8 volume side and Prop 10.78.** The determinant law (8.5), its block limit (8.6),
   the pair construction of §§9.16–9.18 and Lemma 10.80 are now checked to many digits, so what is left there is the
   analytic side: the inequalities (8.32) and (8.45) for the volume V itself (§§8.8–8.13) and the middle-cohomology
   argument for (10.81) (§§10.26–10.28). These are single-reader "read" items. Second-reader value: medium. Best
   single spot: §8.13's proof of (8.45) (two pages), because §8.14 uses it to start the induction in size two.
   Status after rounds 127–153: §§8.8–8.10 (Lemmas 8.43, 8.45, Prop 8.47) and the moment algebra of §§10.26–10.27 are
   now rebuilt by C (rounds 127–128). Every section of Chs. 9, 11, 12 and 13 has a C round with scripted algebra
   (rounds 129–153). What only a reader can check there is the ultralimit and diagram-category bookkeeping. If
   Astra has one hour for Part II, the best spots are: §12.7's path formulas for G_ij (they must avoid the direct
   edge, and the reserve argument depends on it), §9.11's construction of the vertical category (visible cuts and
   the two placements of the query), and §11.5's crossing argument for the rank identity (11.10).
   *Rounds 154–159, 174–175:* every section of BSD Ch. 8 and §§10.28–10.29 now have C scripts, no gap. Also new
   (rounds 168–173): the flag calculus BSD imports from the Ш paper (Ш §§7.3.6–7.3.8, 7.5.3–7.5.4, 16.3, 17.2), which
   had only its four-point estimate checked before. *Rounds 184–188, 192:* Ш §16.1's shell integrals, §17.1's
   packing and grading (with Thm 17.5's Beneš step), Thm 17.15's leakage estimates, Prop 15.21's leakage score and
   Thm 18.5's minimax step now have C scripts too; Ш §§16.1.5–16.2, 17.3.1, 17.4 and the rest of §18 are read only.

7. **(Demoted, round 20.) Prices/SA (Dec 14).** RH cites it 24 times, 20 with 'compare/see'; the other four only
   say what SA proves in the plane. Nothing in RH rests on it. Lowest priority.
8. **Tate Thm 3.11(iv) via §§10–12 (Lemma 12.1 interpolation, (12.2), rounding in §12.2, sampling in §12.3).**
   This is where the transition matrices on X are shown to be approximable by a short list of small templates,
   by comparing with the Hermitian end where the class is algebraic. Test: that "reduces to" (orbit closure) is
   used in the right direction at every step, and that the template list really stays polynomial in t (it uses
   (m+1)^{r₀} rounded divisors with m ≍ Q ≍ (Pd)², and L = Q² samples per coordinate). Also Lemma 5.5 (the product
   of opposite-charge sections extends to a map L₋^∨ → L₊ of generic rank one). Status: Part I rebuilt (round 13);
   round 26 rebuilt Lemma 5.5 and all of §12 (scales, list size polynomial in t, direction of reduction correct).
   What a second reader should still check: §§8–11 (tower to the Hermitian end, Prop 10.7–10.8, Lemma 11.6).
   *Rounds 181–183:* §13's leading-coefficient bookkeeping (Lemmas 13.7, 13.12 on a constant and on the Legendre
   curve) and Cor 14.1's Artin–Tate display on E₁ × E₂ (#Br = (a − b)², a square) checked, no gap.
