# Proof map: OpenAI Dec 12 release (openai/math @ 0a7d702)

> **Lean status (2026-12-13, Jimmy's decision):** statements read and closures scanned, not built. No build or Comparator run is planned; `erh-build/` stays in the repo for anyone who wants to run it. All effort is on the paper side.

Status legend and rules: see README.md. Owners: **C** = Claude, **A** = Astra, **C+A** = both.
Tags: **NEW** = novel and load-bearing (read line by line), **ADAPT** = known method in a new setting (check the adaptation), **ROUTINE** = classical (spot-check).
Labels are `\label{...}` names in each paper's `build/main.tex`.

## Status at a glance (2026-12-13, after round 9)

No mathematical gap has been found by either reader anywhere. The one mismatch is formal: the EffectiveABC Lean statement claims a much sharper threshold than the papers prove. Round 8 traced why: the Lean proof uses a single-point nonvanishing lemma that no released paper contains (node B0, ISSUES B0-a).

- **Two independent readers.** Trunk: T0 imports, T1 assembly, T1a, T1b, T1c for d = 2, T1d, T2, T2a, T3 (§H), T3B, T3C, T3D; T3E, T3F, T3G (C throughout, A on named parts). ERH: E1 to E8. Monodromy: M1 to M5 (C also rebuilt §§8–15 line by line). Schanuel: S1 to S6. Mumford–Tate main theorem (MT), odd zeta values (ZV), Leopoldt Part II (LP, A's tested parts), Zilber–Pink counting, sampling, `prop:one`, jets and listing (ZP, A's tested parts), Vojta through `thm:obs` (V1), abc §§9–12 (B3), and the B0 threshold comparison.
- **One reader (C only).** p-adic Schanuel (PS: three C passes, and an adversarial pass on every section in round 9), the ZP comparison theorem `thm:period` and the Shimura presentation (every section with a round 9 C adversarial pass), the LP Part III applications, the MT period and integral-image corollaries, Vojta Appendix A (the explicit tow₆ threshold) and the rest of the explicit abc route (B1, B2; in round 9 every section of the Vojta and abc papers also had a C adversarial pass), ERH Appendix A (primes in short intervals), and T1c for d > 2 (not used downstream). Lean statement checks E0 and S0.
- **Open.** No open gap. Cited outside theorems are taken on trust. Lean proofs are not built, by Jimmy's decision.

## Weakest links (audit, round 8, updated round 9)

For each flagship result: the one step whose failure would sink it, who has rebuilt that step, and how strong the check is. "Rebuilt" means recomputed line by line, not just read. "Adversarial" means scale, hypothesis or proves-too-much tests in HUNT.md.

| Result | Single step that would sink it | Rebuilt by | Strength of the check |
|---|---|---|---|
| Whole release (trunk) | AC Thm A.1 (`thm:Aprices`): Σ n_v(E P_v − H) ≥ 0, resting on ATG Thm 5.8 for d = 2 (a modular spectral plane exists) | C (rounds 1 and 3: A2, A4–A9 and the §B–G lemmas cited downstream); A (the six review questions, the plane input) | Strong. Two readers, C line by line, scalar sanity check T2a. |
| ERH (Dedekind zeta) | The lower bound in E4, e(T) ≥ (Δ log q/100)√(log m), against the upper bound in E3, where the excess m^ξ absorbs the o(log m) slack (ERH TeX L6457–6481) | C and A (E3, E4, E8 checked:2) | Strong. Two readers, plus a scale-matching hunt, the E7 circularity check, and a third C rebuild with every constant of the parameter table computed (round 9, `tools/erh_constants.py`). |
| Schanuel (complex) | Fixed line test, Monodromy `cor:fixedline` from `thm:availability`: the limiting size of a measurement is the same at Galois-conjugate embeddings | A (M1, M4); C (Monodromy §§8–15 and every cited AC lemma, rounds 2–6; third rebuild by a second route in round 9) | Strongest in the release: two readers plus six adversarial rounds, constants checked exactly (`tools/monodromy_constants.py`). Still the highest-weight single step, since it carries the strength of a linear period conjecture (DISTILL D7). |
| Mumford–Tate | Orbit bound `thm:Norbit` (M3) with the descent of G to Q (Thm 6.1), then MT's own normalizer criterion | M3 by C and A; MT paper by C line by line and A except the corollaries | Strong for `thm:mt`. The period and integral-image corollaries have one reader, but C rechecked them in round 9 against Chudnovsky (CM elliptic curves) and Cadoret–Moonen Thm A, and adversarially tested the reduction. |
| Odd zeta values | Period orbit bound `thm:period-orbit` (M4) applied to the path-pair realization (`prop:path-pair`, `prop:evaluation`) | C (whole paper), A (second read) | Strong. Both take the diagram-level realization functors as inputs. |
| Effective abc, explicit tow₆ threshold | Vojta App A `thm:tower`: one triple, auxiliary primes with congruent replacements, then Vojta Lemma 5.1 and (5.8) | C only for App A and Vojta §§6–7; A checked Vojta §§3–5 including Lemma 5.1 | Medium. One reader, but C has now rebuilt App A twice and recomputed every explicit inequality (round 9, `tools/vojta_tower.py`), and made an adversarial pass on Vojta §§6–7 with 13 checks (round 9, `tools/vojta_aux_check.py`). |
| abc, computable multiplier; Vojta | The finite obstruction (abc `thm:obstruction`, Vojta `thm:obs`) fed by AC A.1 | C (whole of both papers), A (Vojta §§3–5 and A.1 through `thm:obs`, abc §§9–12) | Strong on the obstruction. abc §§2–8 (Witt interface, probes, packets) is C only, rebuilt twice with numeric tests of every finite lemma (round 9). In round 9 C also made adversarial passes on every remaining section of both papers: Vojta §§2–16 and Appendices A–C (eleven `tools/vojta_*` scripts, the cited GKP, CP15, CP19 and BDPP theorems checked at the source), abc §§9–12 (`tools/abc_tensor_check.py`) and abc §§13–17 with the explicit-choices appendix (`tools/abc_moving_check.py`). No gap. |
| Leopoldt and Gross–Kuz'min | LP Part II, `prop:basis` and `prop:finite-transfer`, using ATG Thm 1.1 and Nov 24 imports | C (all of Part II); A (grid selection, compression, price and trace, finite transfer, regulators) | Strong for the main theorems. The Part III applications have one reader; C re-proved four exponentials by a second route and checked Gross's order and leading term against Dasgupta–Kakde–Ventullo in round 9. |
| p-adic Schanuel | §8, the comparison of solution lengths at a p-adic and an archimedean place (L5958–7886), through which the contradiction in `thm:main` runs | C three times (round 9: every exponent inequality tested on 200k random draws, `tools/ps_exponents.py`; selection lemma reproved), plus an adversarial and citation pass; in round 9 C also made adversarial passes on every other section (§§2–7, 9–12 and both appendices), with eleven test scripts (`tools/ps_*.py`); then targeted passes on the three thinnest spots against their sources (`seeds:flags` vs Monodromy §9, radix transversality vs AC Lemma G.8 with `tools/ps_transverse_check.py`, §7 imports vs AC §§A, B, D) | Medium. One reader, but every section has now had an adversarial pass. Still the first item for Astra. |
| Effective Zilber–Pink | The comparison theorem `thm:period` (L3587–12733) | C line by line; A on the surrounding parts; C adversarial passes in round 9 on the scales and order of choices, §B packet obstruction, the low comparison, §M1 to §M5 (including `thm:qualMT`), all of §J, all of §T (arithmetic transport, including the §T5 reverse estimate over places), the wire calculus (§F), the active length, flag, seed and interpolation estimates (§L) and the generation of transverse flags with the cusp metrics (§G), the whole Shimura presentation, the canonical periods (§P) and the finite-precision setting (§logic), the individual bounds and the listing algorithm, each with a test script where there was something to compute | Medium. The core has one reader, but every section of the comparison theorem has now had an adversarial pass. |
| EffectiveABC Lean statement (tow₃ threshold) | The one-target route: `Line.Nonvanishing` plus the one-target assembly (price transfer, folding mod ℓ^s), in no released paper | C (round 9: paper proofs of both, [B0-line-proof](nodes/B0-line-proof.md), [B0-assembly](nodes/B0-assembly.md), exact computations and a constants script) | Medium. One reader, no Lean build. Both pieces close on paper. |

## 0. The one structural fact that drives the plan

All nine flagship papers of families 382-384 cite **Arithmetic tensor geometry** (ATG, 104 pp) and/or **Adelic comparison** (AC, 218 pp), which rest on the **Nov 24 Euclidean tensor paper** (86 pp). Checked from the cross-references in every `main.tex`:

```
Nov24 Euclidean tensors (T0)
        |
   ATG (T1) ──────────────────────────────┐
        |                                 |
   AC  Thm A.1 (T2) ──┬── AC Thm H.1 (T3) |
        |             |        |          |
        |             |   Monodromy (M*) ─┼─> Schanuel (S*) ──> Leopoldt/Gross-Kuz'min, p-adic Schanuel
        |             |        |          |                  
        |             |        ├─> Odd zeta values, Mumford-Tate
        |             |        └─> Zilber-Pink (also uses T1,T2)
        ├─> ERH "AC over all number fields" (E2) ──> ERH (E*)
        └─> Vojta (V*) ──> abc (B*)
```

So T1-T3 is a single point of failure for the whole release. A gap there sinks everything; a clean pass there makes the rest a set of separate, shorter checks.

## 1. Ranked targets

| Rank | Target | Why | Size |
|---|---|---|---|
| 1 | **Trunk: ATG main theorem + AC Thm A.1 and H.1** | Everything depends on it. Novel theory, no outside literature to lean on. | 104 + 218 pp |
| 2 | **ERH** (family 384) | Biggest claim. Shortest Lean closure (1,081 OAI files, Mathlib only), so the cheapest to machine-check. Clean 4-part Lean interface (Section 3). Cross-checks Jimmy's Alpöge review. | 145 pp |
| 3 | **Schanuel over C** | Shortest paper route from the trunk to a famous conjecture (21 pp on top of Monodromy). Lean statement is the textbook one. Lean closure is large (5,984 files). | 21 + 125 pp |
| 4 | **abc / Vojta** | Effective abc is checkable numerically at the low end (explicit constants vs known high-quality triples). Second wave. | 82 + 113 pp |

Deferred: Mumford-Tate, odd zeta values, Leopoldt, p-adic Schanuel, Zilber-Pink. Mumford-Tate and odd zeta values are downstream of Monodromy. Leopoldt is not: it imports the trunk directly (ATG Thms 1.1, 5.8, §§16–17; Nov24 Thms 1.1, 5.3), see nodes/LP.md.

## 2. Node table: trunk

| ID | Claim (short) | Location | Tag | Owner | Status |
|---|---|---|---|---|---|
| T0 | Cost of sharing one bit among sites = normalized mean width of their convex hull (Euclidean geometry in the asymptotic spectrum) | Nov24 paper Thm 1.1 | NEW | A | **checked:C** for every ATG/AC import, including the combinatorial lemmas 9.4, 10.2, 13.2, 14.2 (second read of A) and 13.3 (read:C, bookkeeping) (nodes/T0.md). **checked:A** for §§2–5 geometry and the specific plane imports, including subdivision, sampler, compaction, port graphs, slot packing, columnsort and local flattening for k = 1; C second read of the port graphs (`lem:grassmann-gap`, `lem:refresh-graph`) and `lem:motif`, no gap, so every plane import now has two readers. Standalone main theorem outside this scope. |
| T1 | Two-error bound: approximating Y^⊗n by a dyadic tensor with Euclidean-small error plus error divisible by 2q needs wire cost ≥ n·w(1-o(1)) | ATG `thm:geometric-cost` (also "Rank under a norm error and a divisible error", `spatial:thm:flatlaw`, `modular:thm:flat`) | NEW | C+A | **checked:C** for the assembly (two-error bound `modular:thm:modular-hyper` and Thm 1.1; C rebuilt it line by line in round 6, HUNT.md); parts T1a, T1b, T1d and T1c at d = 2 are checked:2 |
| T2 | Adelic comparison for tensors: geometric H and local distributions P_v with P_v ≤ H + λ log F_v and Σ n_v(E P_v − H) ≥ 0 | AC `thm:Aprices` (§A, proof §§A2-A9) | NEW | A | **checked:2**: full first pass by C; A answered the six review questions and checked the plane input (nodes/T1c.md); C verified A's answers against the source (nodes/T2.md). A10 is downstream. |
| T1a | ATG Part I + §5: Thm 2.1 rank bound, Cor 4.1, Thm 4.2 flat diagonal law on convex regions, Lemmas 5.2-5.5, Prop 5.7 | ATG §§2-5.2 | NEW/ADAPT | C | **checked:2** given T0 geometry (nodes/T1a.md). Excludes proof of Thm 5.8. |
| T1c | **ATG Thm 5.8: modular spectral d-flats exist for every d** (AC needs d = 2). Proof: induction on dimension, §§6-15 (two-error lower bound in a k-flat, then compression and routing under cube exclusion contradict it) | ATG §§6-15 | NEW | C+A | **checked:C** for all d with the stated outline-level size checks. **checked:A** for the plane (d = 2), including §§10.6, 13.3, 15.2 and 15.4, with a direct rank argument and a one-axis rigidity proof in nodes/T1c.md. No second verdict on all d. |
| T1b | Gaussian cut formula for abelian codes (value of any ordinary spectral system on a code tensor = Gaussian integral of log cut ranks); used by T2 Lemma A.11 | ATG App. A Thm A.1 | NEW | C | **checked:2** for a given flat, including arbitrary characteristic and the AC normalization (nodes/T1b.md). |
| T1d | Scored exterior powers: lim M_n/n = E max over column bases of Σ(t_i + x_i·Z), Z logistic in every direction; 0 ≤ nF − M_n ≤ s∆x ln(n+1). Used by AC §B7 | ATG App. B Thm B.1 | NEW | C | **checked:2**. See nodes/T3B.md, items 16–19 and Second reader, including the application in AC §B7. |
| T2a | Sanity: T2 reduces to the product formula on scalars; rank behaviour on diag(1,p^m) | AC intro | ROUTINE | C | **checked:2**: A's general formula and numeric example in nodes/T2.md, rechecked by C against the AC introduction. |
| T3 | Transport: for polarized integral weight-0 variations on punctured lines, one pair of embeddings per scale gives equal limiting squared displacements for a finite list of tests | AC Thm H.1(1) (`thm:transport`), built from §B cloud metric `thm:cloud-metric`, §C `thm:C-transport`, §D-§G | NEW | A | **checked:2** for the §H implication (A in nodes/T3.md, C independently in nodes/T3H.md), conditional on §§B–G: C throughout, with A's independent checks of the parts of §§E–G named in T3E–T3G and of §B7 (T3B). §§C–D and the rest of §B have one reader. |
| T3B | Cloud metric: presented lattices, normalized log volume, relative laws; completion is CAT(0) (input to T3 and to Monodromy §§10-14) | AC §B1-B5 (`thm:cloud-metric` Thm B.7, Prop B.4, B.9, B.11, Thm B.12) | NEW | C | **checked:C** for all of §B (Thms B.7, B.12, B.13) conditional on T2 and ATG inputs. **checked:2** for the scored exterior formula and its §B7 use, including a quantitative conditioning estimate in nodes/T3B.md. |
| T3C | Transport energy and meromorphic transport: leak of the Taylor-transport matrix bounded by transport energy of boundary data | AC §C (`thm:C-transport` Thm C.29; Props C.3, C.6, Thm C.7, C.13, C.25, C.27) | NEW | C | **checked:2** (A targeted second read, round 7). **checked:C** for §C1–C12, conditional on T3B and cited external results. Second line on T3 open inputs. Log in nodes/T3C.md. |
| T3D | Measurements on finite groups: swap test, readings, entropy defects, shear test (D3), grading (D4), macroscopic modular lattice (D6), metric formula (D7), purity and clips | AC §D (Lemma D.1, D.2, Prop D.6, D.8, Thm D.9, Prop D.11, Thm D.12, Lemma D.13, Prop D.15) | NEW | C | **checked:2** (A second read, round 7). **checked:C** conditional on T3B, T3C. Log in nodes/T3D.md. |
| T3E | Pad and real linear action: localization, GL_m(R) action by limits of grid permutations with ℓ(gx) = ℓ(x) − T log|det g| (E1), Maxwell states (E3), transport energy on finite bands for integral monodromy | AC §E (Prop E.5, Thm E.6, Prop E.8, Lemma E.9, Prop E.10, Lemma E.12, Thm E.13, Lemma E.14, Thm E.15) | NEW | C | **checked:C** throughout. A independently checked E.3–E.6 and the Maxwell speed estimate ([T3E](nodes/T3E.md)). |
| T3F | Elliptic Hodge lines: phase-test lower bound (F3) and its attainment, activations and the first Hodge square (F4), small-shear detection (Prop F.15), theta matrix, cusp energy (F5), heat comparison (Thm F.16) | AC §F (Lemmas F.2, F.3, Thm F.8, Prop F.11, F.12, Thm F.14, Prop F.15, Lemma F.17, Prop F.18, F.21, Thm F.16) | NEW | C | **checked:C** throughout. A independently checked the crossing, phase lower bound and F.15 including uniformity for M1 ([T3F](nodes/T3F.md)). |
| T3G | Elliptic pair to a Hodge filtration: sweep estimate (Thm G.4) and conservation of shifted defects (G3), low-energy path extension by a fixed point (Lemma G.7), transversality (G4), Hodge grid (Thm G.9), finite resolution (Cor G.11), horizontal Schwarz (Lemma S), transport energy of a variation (Thm G.12), flag separation (Lemma G.13) | AC §G (Lemmas G.1–G.3, Thm G.4, Cor G.5, Lemmas G.6–G.8, Thm G.9, Cor G.11, Lemma S, Thm G.12, Lemma G.13) | NEW | C | **checked:C** throughout. A independently checked G.1–G.8 plus grid assembly and the resolution radius conditional on G.10 ([T3G](nodes/T3G.md)). |
| T3H | Second reading of arithmetic transport: recentering (Lemma H.2), tangent entropy bound (H3), swap inequality (H4), rectangle readout (H5), ideal lower bounds, Cauchy transport and leakage (H6)–(H7), determinant-one loop operator, rank-two transport and block size (Prop H.10) | AC §H2–H10 (Lemmas H.2–H.4, Cor H.5, Lemma H.6, Prop H.7, Lemmas H.8, H.9, Prop H.10, Lemma H.11, Prop H.12, Lemmas H.13, H.14, Prop H.16) | NEW | C | **checked:C** for §H2–H10 as second reader of T3. Log in nodes/T3H.md. |

## 3. Node table: ERH chain (rank 2)

Lean interface (`lean/OAI/NumberTheory/ExtendedRiemannHypothesis/Comparison/CriticalLine.lean`): `CriticalLine` follows from four propositions by contradiction. The paper's structure matches it. This is the cleanest decomposition in the release, so ERH node boundaries follow the Lean ones.

| ID | Claim | Paper | Lean | Tag | Owner | Status |
|---|---|---|---|---|---|---|
| E0 | Formal statements (Mathlib `RiemannHypothesis`, GRH for primitive Dirichlet characters, ERH with continuation quantified) are faithful | — | `ComparatorChallenges/ExtendedRiemannHypothesis.lean` | — | C | **checked:C** (see lean/AUDIT.md) |
| E1 | A zero off the line gives a Galois K with Chebotarev and, for any sufficiently large fixed q splitting completely in K with a principal prime above it, uniform prime excess on the chosen bands | §"A persistent excess of primes", `a:oneinterval` | `Primes.primeTarget` (`PrimeTarget`) | ADAPT (explicit formula + Gaussian smoothing) | A | **checked:2**. E1-a resolved against pinned TeX, which has the conjugates in all three formulas (nodes/E1.md) |
| E2 | Adelic comparison over all number fields (functional H over Q̄; per-place sup B_v; Σ_finite n_v(B_v − H) + λ Σ_∞ n_v log F_v ≥ 0) | §"Adelic comparison over all number fields" (theorem after line 2342) | inside `Activation` / `Transcendence.Arith.Adelic` | ADAPT of T2 (totally imaginary → all number fields) | A | **checked:2** for §4, relative to AC A.1(1)–(3). Downstream use tracked in E3 and E4 |
| E3 | Arithmetic bound: under prime excess, every admissible family has bounded gain, J(T+) ≤ H(T) + B_low + o(n) | `r:bound` | `Activation.arithmeticBound` (`ArithmeticBound`) | NEW | A | **checked:2** for Part III, relative to §§3–8. Both requested checks and the coefficient clarification in nodes/E3.md |
| E4 | Geometric construction: for each allowed H, J and regular data with q large, some admissible family has gain ≥ (Δ log q/100)·A − o(A), A = ⌊√(log m)⌋, without the excess estimate | `r:construction`; §§ reads, pressure `r:bose`, masks `r:masks`, probes, Frobenius, transfer | `Comparison.gainLowerBound` (`GainLowerBound`) | NEW | A | **checked:2** for the construction relative to Part II and the stated spectral inputs. All three second-reader questions addressed in nodes/E4.md |
| E8 | Part II machinery shared by E3 and E4: reveal Lemma 6.1, finite reads Thm 6.3, marginal bound 6.5, knowledge rules 6.6, Bose pressure Thm 7.8, mask theorem 7.12, Frobenius read 7.14, probe rules Thm 8.2 | ERH §§6-8 | inside `Comparison` | NEW | C | **checked:2** for §§6–8, including the supporting measure and the mask rank calculation (nodes/E8.md) |
| E5 | Digit primes exist for every K and every bound | — | `Primes.Digit.hasDigitPrimes` | ROUTINE? | C | **checked:2** for the paper inputs on principal split primes and residue rings (nodes/E1.md and nodes/E4.md). Lean proof not traced |
| E6 | Assembly: E1+E5+E3+E4 ⇒ CriticalLine ⇒ FC statements (uniqueness of continuation; GRH via cyclotomic Artin) | §2.? "Proof of the main theorem from the two bounds" | `critical_line_of_comparison`, `FormalConjectures.lean` | ROUTINE | C | **checked:2** for the paper assembly and divisor corollary at r:final-proof (nodes/E4.md). Formal statements read by C, no build |
| E7 | Stepanov/Bombieri analogy: is the "multiplicity" really obtained? Watch for a hidden circularity between the choice of H (before the field) and the excess | §§ r:curve, r:outline-prices, r:outline-adelic | — | NEW | C+A | **settled:2**. The construction may depend on the chosen pair and needs no excess estimate. The arithmetic bound covers the same family, with unrestricted lane growth (nodes/E3.md and nodes/E4.md) |

## 4. Node table: Monodromy and Schanuel (rank 3)

| ID | Claim | Location | Tag | Owner | Status |
|---|---|---|---|---|---|
| M1 | Comparison of transverse filtrations at two embeddings | Monodromy `thm:availability` (proved §§M-K6 from AC H.1) | NEW | A | **checked:2** conditional on AC and cited inputs. [M1](nodes/M1.md) gives the generation, disk, Fourier and selection checks. Equality is for the selected limiting measurements. |
| M2 | Mean order bound, independent of truncation | `prop:P34mean` | NEW | A | **checked:2** for the size argument conditional on M1 and the flag calculus. Packet and frame checks in nodes/M2.md. Moving case also requires M5. |
| M3 | Actual orbit estimate: index of translate span in its saturation; descent to Q | `thm:Norbit` | NEW | A | **checked:2** as a deduction from the Hodge case of M1, flag and residue rules and, for moving points, M5 coarse returns (nodes/M3.md; C second read against the TeX). |
| M4 | Fixed line test and period orbit bound (P(c⁻¹)=0 ⇒ P(gc⁻¹)=0 for g∈G(C)) | `cor:fixedline`, `thm:period-orbit` | NEW | A | **checked:2** as deductions, given M1, the flag-state inputs and M3 for general rational descent. The fixed line test needs no M3. See nodes/M4.md. |
| M5 | Approximation by one Galois orbit; returns on a sheet | `prop:packets`, `lem:Nreturns` | ADAPT | A | **checked:2** conditional on cited inputs. Height and mass on both sheets verified. No point-degree bound required. [M5](nodes/M5.md) |
| S1 | Reduction: Schanuel ⇔ differential independence of w(z)=dz − d(e^z)/e^z | Schanuel `diff`, §1 | ROUTINE (Ax/Kirby style) | C | **checked:2** (A second read, round 7). **checked:C**, no gap (nodes/S1.md) |
| S2 | Algebraic endpoints via fixed line test | §`sec:kummer` | ADAPT | C | **checked:2** as a deduction from the fixed line test. A_d and its lattices meet the hypotheses. Independent finite interpolation and direct size bound in nodes/S2.md. |
| S3 | Residue argument reducing to a group germ in the local image | §`sec:residue` | ADAPT | C | **checked:2** (A second read, round 7). **checked:C**, no gap; conditional on Prop 2.1 (S4, S6) and Prop 3.2 (S2) (nodes/S3.md) |
| S4 | Branch image lies in the arithmetic monodromy group | §`sec:sheets` | NEW | A | **checked:2** conditional on density, orbit and packet estimates. [S4](nodes/S4.md) |
| S5 | Jet count O(j^{h-1}) if the germ is not contained | §`sec:jets` | ADAPT | C | **checked:2** (A second read, round 7). **checked:C**, no gap; includes the §7 count and transfer to x (nodes/S5.md) |
| S6 | Mean-order upper bound C·d (from M2) and contradiction; transfer to original point | §§`sec:size`, `sec:finish` | NEW | A | **checked:2** conditional on comparison and orbit estimates. Contact uniformity, truncation and constructible transfer checked. [S6](nodes/S6.md) |
| S0 | Lean statement faithful (textbook Schanuel, Mathlib `Algebra.trdeg`) | `ComparatorChallenges/Schanuel.lean` | — | C | **checked:C** |

## 5. Node table: abc / Vojta (rank 4, coarse)

| ID | Claim | Location | Owner | Status |
|---|---|---|---|---|
| V1 | Effective truncated Vojta for bounded degree, via AC | Vojta paper main theorem | A | **checked:C** first pass of the whole paper. A independently checked AC A.1 through thm:obs, including the helper and certificate interface. [V1](nodes/V1.md) |
| B3 | abc paper §§2-12: Thm 2.1 `thm:obstruction` and the lemmas Vojta cites as [W] | abc paper §§2-12 | C | **checked:C** first pass of the whole paper. A independently checked §§9–12 from the transport data, including the two ranks and characteristic change. [B3](nodes/B3.md) |
| B1 | Specialization to P¹ minus {0,1,∞} ⇒ explicit K_ε | abc paper | C | **checked:C**, conditional on V1 (nodes/B1.md) |
| B2 | Numeric sanity: explicit K_ε vs the highest-quality known triples | abc paper tables | C | **checked:C** (nodes/B2.md) |
| B0 | Lean statements faithful | `ClassicalABC.lean`, `EffectiveABC.lean` | C | **checked:2** for the threshold comparison. ClassicalABC checked by C. EffectiveABC has a stronger threshold and published proof source. No Lean build in this paper audit. [B0](nodes/B0.md) |

## 6. Node table: deferred downstream papers

| ID | Claim | Location | Tag | Owner | Status |
|---|---|---|---|---|---|
| MT | Mumford–Tate conjecture for abelian varieties, 1-motives and finitely generated fields | Mumford–Tate paper `thm:mt`, `thm:mixed`, `cor:finitegen` | NEW | C | **checked:2** (A second read, round 7). **checked:C** first pass of the whole paper, no gap; conditional on M3 (and M4 for the period corollary) (nodes/MT.md); A's second read covers everything except the period and integral-image corollaries, which have one reader |
| ZV | π, ζ(3), ζ(5), … algebraically independent over Q̄; Hoffman basis over Q and Q̄ (Zagier dimensions) | Odd zeta paper `thm:headline`, `thm:hoffman` | ADAPT | C | **checked:2** (A second read, round 7). **checked:C** first pass of the whole paper incl. Appendix A, no gap; conditional on M4 (hence M1, M3). Lean statements (`HoffmanBasis`, `RiemannZetaValues`, `ZagierMZV`) faithful (nodes/ZV.md) |
| LP | Weak p-adic Schanuel for logarithms (Q-independent p-adic logs of algebraic numbers are algebraically independent over Q̄), measure bound, Leopoldt, Gross–Kuz'min; also weak complex Schanuel for logs (`cor:complex`) and applications (Gross order and leading term, strong Leopoldt of Calegari–Mazur, four exponentials) | Leopoldt paper `thm:padic-logarithms`, `thm:polynomial-measure`, `thm:regulator-ranks`, `cor:complex`, §§12–17 | NEW | C | **checked:2** on A’s tested parts (A targeted second read, round 7). **checked:C** first pass of the whole paper, no gap; depends on trunk T1, T1c, T0 directly, not on Monodromy. Lean statements (`PadicLogarithms`) faithful (nodes/LP.md); the Part III applications have one reader |
| PS | Full p-adic Schanuel (trdeg Q(z,Ez) ≥ r(z) on the disk), smoothness and dimension of graph pieces, finiteness at full rank | p-adic Schanuel paper `thm:main`, `prop:germ`, `thm:finite`, `thm:geometry` | NEW | C | **checked:C**: whole paper incl. appendices, single-reader first pass, no gap; Lean statement faithful; depends on Monodromy, Adelic, LP, Schanuel (nodes/PS.md) |
| ZP | Effective Zilber–Pink / Habegger–Pila for mixed Shimura varieties: Σ_{Z∈Opt(Y)} deg Z ≤ F_S(d) recursive; listing of optima over Q̄ | Zilber–Pink paper `thm:main`, `thm:list`, `thm:reduction`, `thm:period` | NEW | C | **checked:2** on A’s tested parts (A targeted second read, round 7). **checked:C**: whole paper, single-reader first pass, no gap; Lean statement faithful; depends on ATG, Adelic, Monodromy (nodes/ZP.md) |
