# Summary (2026-12-31, Sydney)

**No gap found so far, and no circular step in the citations.** The core argument of paper IV holds, given the results it imports.
Every statement the core rests on inside this release has now been read: papers I, II and III, and the paper on Artin L-functions. Most of that is a reading, not a re-derivation.
It also rests on the Dec 19 RH paper and on the parts of full BSD outside the core, so this is not yet a check of the whole proof.

## What was asked
Paper IV proves that a certain error term δ is zero (Theorem 1.3). That turns "BSD up to an unknown factor depending only on the
geometric isogeny class" (Theorem 1.2) into full BSD. The proof rests on Theorem 26.3: one arithmetic map identifies the
tangent-space object of A with W^g and has the right local coordinates at every prime and at infinity at once. The worry was
whether that map really has a two-sided inverse, and whether the argument quietly assumes what it proves.

**How light a "read" is.** Of the 556 statements under Theorem 26.3, 488 were only read, about 400 of them in one short stretch. "Read" means that no error was noticed in one pass.
It is not a check, and "none unread" must not be taken for "checked". Only the 68 re-derived statements were redone, and those take their cited inputs as given.

## What was found
1. **No circular step in the citations.** Theorem 26.3 rests on up to 556 numbered statements (the first version said 399, see below). None is about the L-function of A, its leading coefficient or
   finiteness of Ш. Finiteness of Ш enters only Theorem 1.2, through the Dec 19 theorem as stated. This comes from parsing explicit citations.
   It cannot see a result used without a citation, or an assumption carried by a definition or a standing convention. A search for those
   found two, neither circular: see [Hidden inputs](PROOF_MAP.md#hidden-inputs).
2. **Theorem 26.3 holds given its imports, in both directions.** The argument is [written out in full](nodes/theorem_26_3.md). The forward map comes from simultaneous approximation at p and at infinity.
   The inverse is forced by a growth argument: a cokernel of finite length cannot absorb an error growing like c·log R. That growth argument
   depends on a [rule on frequencies](nodes/frequency_rule.md): an operation with slope θ can only move scale s to s' if θs/s' is a power of p. Its proof was redone too.
3. **It does not prove too much.** Rescaling the coordinate at a single prime breaks the argument, because p and infinity are linked by
   evaluating the same algebraic number at both.
4. **The core of paper I holds given its inputs.** Its main theorem builds one category containing the sections at every pole. The top layer, S1 §§50–53, is [written out](nodes/paper_I_sections.md):
   rigidity of the jet laws, the entropy inequality, and independence from a maximal model. No gap. Everything below it has been read too:
   [products of sections](nodes/paper_I_products.md), and [frames, counts, rigid places and integral labels](nodes/paper_I_frames_and_places.md). No gap there either.
   **An outside test:** its energy formula and its convolution inequality together imply that an irreducible orthogonal Artin L-function has no simple zero at 1/2, while a symplectic one may.
   That is what is known from root numbers (Fröhlich–Queyranne; Armitage, Serre). A wrong constant in either result would have failed this test.
5. **What the core takes from paper II holds, given its inputs.** Its high point is a [descent to one lattice](nodes/paper_II_local_operations.md): the values that sections take at infinity are, at every prime power, the reduction of a single lattice.
   That is how a calculation at 2 can bound one at every odd prime. The descent itself was re-derived. No gap.
6. **What the core takes from paper III holds, given its inputs.** One coefficient is made integral, then all words at once, then the recurrence on stars. The steps that carry the weight were [redone](nodes/paper_III_integral_model.md). No gap.
   The same page covers the input on Artin L-functions. Its proof reduces to one arithmetic inequality, and that inequality comes from the Dec 19 RH paper.
7. **The Lean statement of full BSD matches Theorem 1.1 of the general paper.** Every ingredient was compared, and the normalizations pass a numeric
   test on 11a1 and 37a1 over Q, Q(i) and Q(√5). Sutherland's build passes this statement, with two author patches to solution files.
   **A numerical test of that inequality** ([script](tools/hol_interval_test.py), [output](logs/hol_interval_test.txt)): for Q(i), Q(√5) and an S₃ field with a 2-dimensional Artin representation, the two sides of the
   explicit formula agree within the truncation bound for every label, and the inequality holds on 200,000 lists for each quadratic field with a small constant. Three controls fail as they should: a forgotten Frobenius label, a zero moved off the line, and a pole in place of a zero.
   This tests the normalizations and shows which hypotheses matter. It does not test the proof, because the zeros used are already known to lie on the line.
8. **The Dec 25 correction to Prop 18.3 of the finite-Ш paper is sound.** The old sentence was false; only the logarithm of the count is used.

## What is not checked
- Of the 556 statements under Theorem 26.3, 68 are re-derived and **488 are only read with proof**. None is unread. A reading can miss an error that a re-derivation would catch.
  *Correction:* the first version counted 399. Some theorems are proved in running text, with no proof environment, and the parser had skipped those proofs. The main one is S1 53.1, which brings in most of paper I.
- Full BSD needs more than the core: 483 of the 1,071 statements under it are not read. They sit in S2 §§12–23 and 51–66, S3 §§53–91, Ell and the general paper.
- Theorem 26.3 rests heavily on the Dec 19 RH paper: 29 statements of paper I cite its proofs, not only S1 15.12 and 17.6 as the first version said. The paper on Artin L-functions depends on it too, through H §§3.4–3.6. So the core inherits that paper's status.
- The sign of the leading coefficient (Frobenius cancellation in the general paper), Ell and Art were not reviewed.
- No Lean was built here.

## Next
The planned re-derivation of the 15 or so heaviest read-only statements has **not** been done. The session that began it was stopped early, and nothing from it is counted here.

What full BSD needs outside the core, by weight: S2 13.7 and 23.6, S3 86.4, 33.3 and 66.10, S2 66.4, S3 58.8, then the list in `logs/coverage.txt`. Before that, a re-derivation of the parts of paper III that are only read would add the most to the core.
