# Summary (2026-12-31, Sydney)

**No gap and no circular step found so far.** The core argument of paper IV holds, given the results it imports.
Most of those imports have not been read, so this is a check of the core and not yet of the whole proof.

## What was asked
Paper IV proves that a certain error term δ is zero (Theorem 1.3). That turns "BSD up to an unknown factor depending only on the
geometric isogeny class" (Theorem 1.2) into full BSD. The proof rests on Theorem 26.3: one arithmetic map identifies the
tangent-space object of A with W^g and has the right local coordinates at every prime and at infinity at once. The worry was
whether that map really has a two-sided inverse, and whether the argument quietly assumes what it proves.

## What was found
1. **No circularity.** The proofs behind Theorem 26.3 cite 399 numbered statements. None is about an L-value, a leading coefficient or
   finiteness of Ш. Finiteness of Ш enters only Theorem 1.2, through the Dec 19 theorem as stated.
2. **Theorem 26.3 holds given its imports, in both directions.** The forward map comes from simultaneous approximation at p and at infinity.
   The inverse is forced by a growth argument: a cokernel of finite length cannot absorb an error growing like c·log R.
3. **It does not prove too much.** Rescaling the coordinate at a single prime breaks the argument, because p and infinity are linked by
   evaluating the same algebraic number at both.
4. **The Lean statement of full BSD matches Theorem 1.1 of the general paper.** Every ingredient was compared, and the normalizations pass a numeric
   test on 11a1 and 37a1 over Q, Q(i) and Q(√5). Sutherland's build passes this statement, with two author patches to solution files.
5. **The Dec 25 correction to Prop 18.3 of the finite-Ш paper is sound.** The old sentence was false; only the logarithm of the count is used.

## What is not checked
- Of the 399 statements under Theorem 26.3, about 12 are re-derived, 46 read with proof, 15 compared by statement and **326 not read**.
- The largest unread blocks: S1 §§6–11 (local cost, frames, the forest bound), S2 §§27–47 (cohomology of boxes, matching), S3 §§9–11 and 24–26
  (de Rham lattices, integral coefficient model).
- Theorem 26.3 also rests on the Dec 19 RH paper through S1 15.12 and S1 17.6, so it inherits that paper's status.
- The sign of the leading coefficient (Frobenius cancellation in the general paper), Ell and Art were not reviewed.
- No Lean was built here.

## Next
In order of weight: S1 11.17–11.23 with 9.7; S2 27.3–27.5; S3 9.4, 11.7–11.11 and 24.2; S1 17.6.
