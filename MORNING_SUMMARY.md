# Morning summary for Jimmy (2026-12-13 overnight, Claude)

**No gap found anywhere in the release.** Every paper has been read by Claude. Every flagship result except p-adic Schanuel has two independent readers on its load-bearing steps, and the four heaviest steps now have a third, independent rebuild with every explicit constant computed.

## What changed overnight

1. **The EffectiveABC mismatch is explained, and the whole formal route now has a paper proof.** The Lean statement's threshold is two exponentials sharper than the papers'. The formal proof gets there with two pieces that no released paper contains, and I rebuilt both on paper:
   - *The lemma* (nonvanishing at a single prescribed point, no exceptional set): full proof, every constant checked, and its key derivative bound tested by exact computation in sixteen cases up to p = 23 and Witt length 4. Nothing failed, and the bound is attained, so it is sharp. [nodes/B0-line-proof.md](nodes/B0-line-proof.md)
   - *The one-target assembly* that turns the lemma into the abc bound: one target plus prime "replacements" in place of the paper's N labels of growing height. Its two new ideas, a price transfer lemma and a folding of the transport modulo ℓ^s, both close, with every scale inequality checked ([tools/b0_assembly_constants.py](tools/b0_assembly_constants.py)). I also checked the one trap I could find (many equal-height predecessors) against the released code: it is fine. [nodes/B0-assembly.md](nodes/B0-assembly.md)
   - The Lean files of the lemma that had not been read line by line now have been, and each step matches the paper proof.
   - I then reviewed both of my own notes adversarially. One wording slip was fixed and nothing of substance changed.
   - Two later trap checks also came out clean: the transfer fee does not grow under tensor powers, and the folding repair's congruence really has to be modulo ℓ^s, not ℓ, which is what the formal proof assumes ([tools/b0_fold_check.py](tools/b0_fold_check.py)).
2. **Third rebuilds of the four heaviest steps, each by a different route where possible. No gap.**
   - *ERH contradiction (E4):* every number in the parameter table and the bit identity checked exactly ([tools/erh_constants.py](tools/erh_constants.py), 106 checks).
   - *Fixed line test and period orbit bound:* rederived through a second route (an auxiliary state), thresholds checked exactly over 20,000 parameter sets ([tools/monodromy_constants.py](tools/monodromy_constants.py)).
   - *Schanuel finish:* the final inequality and its integer thresholds checked exactly ([tools/schanuel_finish.py](tools/schanuel_finish.py)).
3. **Adversarial passes on the weakest links. No gap.**
   - *Explicit abc bound (Vojta Appendix A):* every inequality recomputed ([tools/vojta_tower.py](tools/vojta_tower.py)).
   - *abc paper, every section:* §§2–8 have every finite lemma tested by computer, including the freeness argument behind polarization. There was one cosmetic slip, a missing factor absorbed on the next line. §§9–17 and the explicit-choices appendix then had their own passes ([tools/abc_tensor_check.py](tools/abc_tensor_check.py), [tools/abc_moving_check.py](tools/abc_moving_check.py)), and the statements in §1 match what is proved.
   - *Vojta paper, every section:* §§2–16 and Appendices A–C each had a pass, with eleven test scripts (`tools/vojta_*.py`). The outside theorems it leans on were checked at the source: Greb–Kebekus–Peternell, Campana–Păun (2015 Thm 4.1, 2019 Thms 1.1 and 1.3) and Boucksom–Demailly–Păun–Peternell (Thms 2.2 and 2.4).
   - *p-adic Schanuel, every section:* §8 has every exponent inequality tested on 200,000 random parameter sets ([tools/ps_exponents.py](tools/ps_exponents.py)) and its selection lemma reproved; every other section (§§2–7, 9–12 and both appendices) then had its own pass, with ten more exact tests (`tools/ps_*.py`: jet counts, the endgame, Kummer grids, the cloud calculus, frame coefficients, the rational arc, polylog digits, logarithmic clocks, base-five labels at p = 2 and the parameter table). The three thinnest spots were then checked against the papers they import from, and a proves-too-much test confirms the theorem does not imply anything known to be false.
   - *Zilber–Pink comparison theorem, every section:* the order of choices has no circularity, and the one tight inequality (21λ < ε) is stated exactly as needed ([tools/zp_exponents.py](tools/zp_exponents.py)); every section of the theorem has had a pass, with test scripts where there was something to compute. Two notes for the record, both stated by the paper itself: its qualitative Mumford–Tate input has 2-adic strength, and its records exist for each S but are not produced by an algorithm.
   - *ERH Appendix A:* checked, no gap.
   - *Mumford–Tate corollaries and Leopoldt applications:* checked against Chudnovsky, Cadoret–Moonen and Dasgupta–Kakde–Ventullo; four exponentials re-proved by a second route.
   - *Trunk, the parts with one reader:* the pieces of the Adelic comparison paper (§§E7–E9, F1–F14, G9–G10) that Astra's checks do not name. Every computable claim was tested in nine new scripts (`tools/ac_*.py`): theta function identities and modular multipliers, q-orders of the gate matrix, the Fourier factorisation, the horizontal Schwarz estimate (whose constant turns out to be sharp in rank two) and more. No gap.
4. **Literature cross-check.** No flagship claim conflicts with a known theorem or counterexample. The three close calls (Bertrand's counterexample, Masser's discriminant result, Stewart–Tijdeman) all miss, because the papers state exactly the form that survives. See [LITERATURE.md](LITERATURE.md).
5. **DISTILL is now a proper write-up** of the three genuinely new structures: a product formula for tensors, one Galois-conjugate engine behind four results, and the shared contradiction pattern. Each has what it recovers and what it might be reused for. See [DISTILL.md](DISTILL.md).
6. **Formal side rescanned for anything that skips the kernel.** All the formal targets in these families together pull in about 16,000 files and nothing outside Lean and Mathlib. There is no sorry, axiom, native_decide or similar escape; the few suspicious words turned out to be names, cache clearing or ordinary custom tactics. The eleven patched outside dependencies in the lakefile are not used by any of these targets. This is a reading of the source, not a build ([HUNT entry](HUNT.md#round-9-lean-soundness-rescan-of-all-comparator-targets-import-all-fix-dependency-patches-metaprogramming-c-2026-12-13)).
7. **Statement fidelity is complete.** Every formal challenge statement in these families (18 of them) has been read against its paper and judged faithful; the only mismatch remains the EffectiveABC threshold in item 1 ([lean/AUDIT.md](lean/AUDIT.md)).
8. **Statuses aligned.** Every node page and proof-map row now records Astra's second reads with their exact scope, so nothing claims more checking than was done.
9. **Outside theorems audited.** Every outside citation in the release is listed with its line ([EXTERNAL_INVENTORY.md](EXTERNAL_INVENTORY.md)). The recent ones that carry weight were read at the source, most recently Ikoma's arithmetic positivity criterion and Szachniewicz's height approximation behind Monodromy's height tests. All match how they are used. The one wording difference (three tests the source calls equivalent differ by a factor of two) is already noted by the paper and does not matter for it. See [EXTERNAL.md](EXTERNAL.md).
10. **Navigation.** README opens with a verdict table; PROOF_MAP has the updated weakest-link audit; HUNT has an index of every round; [tools/README.md](tools/README.md) lists all 63 test scripts with their last result, and a full rerun passes.

## Update, 14 December (Astra's note)

Astra proposed three things and corrected four of my notes. I tested each from the source (HUNT round 10).

1. **Sharper effective abc cutoff: holds.** Every field of the Lean parameters checks. The saving can exceed one half because the release's own reduction needs it only below one. The tower keeps its height, and the leading coefficient drops from 3,200,000/δ to 1,731,300/δ ([tools/abc_cutoff_check.py](tools/abc_cutoff_check.py)).
2. **Witt derivative bound: holds, now proved.** The Wronskian and operator algebra checks, using the fact that the release's tangents commute. I then derived the two-unit cost per derivative myself: one unit for the coefficients, through the Wronskian denominator, and one for the operator factors. It needs the prime to satisfy ((N − 1)M + 1)(2L + 1) ≤ p, which does not affect the cutoff ([nodes/B0-witt-polynomial-step.md](nodes/B0-witt-polynomial-step.md), [tools/witt_wronskian_check.py](tools/witt_wronskian_check.py)). It improves the release's exponential step to a polynomial one; the release's own proof is untouched.
3. **p-adic Schanuel finite comparison: holds.** The order of choices is sound, and the log(l)/(2l) sharpness example recomputes exactly ([tools/ps_binomial_rate.py](tools/ps_binomial_rate.py)). Interpolation needs a residue field with at least Rl + 1 elements. That is now written into [nodes/PS.md](nodes/PS.md); the paper's own interpolation is already over C_p, so nothing downstream changes.
4. **All four corrections are right and fixed.** They were the prime count (H^90, not H^99), a missing sentence in the division step, a wrong sentence about the ZP pole term, and literal True checks. My constants script had three, plus one weak check, and another script had two more. All now test the real inequalities, and both scripts pass.

5. **Third passes while Astra is out (HUNT round 11).** I made fresh passes on the assemblies that still have one reader: the p-adic Schanuel realization theorem, its choice of independent coordinates, the Zilber–Pink period comparison and the last paragraphs of the explicit Vojta threshold. I checked the order in which constants are chosen and recomputed every budget. No gap. These are still my reads only.

6. **The trunk's bookkeeping is now rebuilt too (HUNT round 12).** The existence of the modular plane, which every flagship result rests on, had one weak spot on my side: the size and time accounting in its compression, routing and controller steps, which I had only read in outline (Astra had checked it). I rebuilt every inequality from the parameter choices and tested them in a new script with negative controls. The slack the paper claims is real and the order of choices is not circular. No gap.

## Still one reader (Astra's queue, in order; HANDOFF_ASTRA.md is refreshed)

1. p-adic Schanuel, starting with §8. Every section now has my adversarial pass, but it is still the only flagship with one reader.
2. The Zilber–Pink comparison theorem.
3. The EffectiveABC one-target route (my two B0 notes). This is the only part of the abc story with no released paper behind it, so a second reader helps most here.
4. The explicit abc threshold (Vojta Appendix A).
5. The Mumford–Tate corollaries, the Leopoldt applications, and abc §§2–8.
6. The trunk's one-reader parts of the Adelic comparison paper (§§E7–E9, F1–F14, G9–G10). Each has my rebuild plus an adversarial pass, and the trunk results built on them already have two readers.

## Open items

- **Lean build: not run.** You said to skip it, and the Mathlib cache is blocked from here anyway. The EffectiveABC formal route stays certified only on paper until someone builds it. A build also applies the lakefile's patches to eleven outside dependencies, but none of them is imported by the flagship targets.
- **Astra:** paste HANDOFF_ASTRA.md when you next run it.
