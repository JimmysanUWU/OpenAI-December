# Summary (2026-12-31, Sydney)

**No gap found so far, and no circular step in the citations.** The core argument of paper IV holds, given the results it imports.
About three quarters of those imports have not been read, so this is a check of the core and not yet of the whole proof.

## What was asked
Paper IV proves that a certain error term δ is zero (Theorem 1.3). That turns "BSD up to an unknown factor depending only on the
geometric isogeny class" (Theorem 1.2) into full BSD. The proof rests on Theorem 26.3: one arithmetic map identifies the
tangent-space object of A with W^g and has the right local coordinates at every prime and at infinity at once. The worry was
whether that map really has a two-sided inverse, and whether the argument quietly assumes what it proves.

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
4. **The Lean statement of full BSD matches Theorem 1.1 of the general paper.** Every ingredient was compared, and the normalizations pass a numeric
   test on 11a1 and 37a1 over Q, Q(i) and Q(√5). Sutherland's build passes this statement, with two author patches to solution files.
5. **The Dec 25 correction to Prop 18.3 of the finite-Ш paper is sound.** The old sentence was false; only the logarithm of the count is used.

## What is not checked
- Of the 556 statements under Theorem 26.3, 22 are re-derived, 88 read with proof, 18 compared by statement and **428 not read**.
  *Correction:* the first version counted 399. Some theorems are proved in running text, with no proof environment, and the parser had skipped those proofs. The main one is S1 53.1, which brings in most of paper I.
- The largest unread blocks: S3 §§24–26 and 30–51 (integral coefficient model, bundles over the matching), S2 §§3, 8, 28–31 and 41–47 (rank, markers, matching),
  S1 §§8, 13–52 (counting sections, the full grid, spectral laws).
- Theorem 26.3 also rests on the Dec 19 RH paper through S1 15.12 and S1 17.6, so it inherits that paper's status. Both are now read; no gap seen.
- The sign of the leading coefficient (Frobenius cancellation in the general paper), Ell and Art were not reviewed.
- No Lean was built here.

## Next
In order of weight: S1 53.1 with 6.3, 3.9, 4.3, 14.6 and §§41–52; S1 47.4, 54.6; S3 27.3, 21.3, 30.4, 40.5, 45.5; S2 25.11, 39.2, 47.3, 31.2–31.4.
