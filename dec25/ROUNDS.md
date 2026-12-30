# Round log

**1. Dependency map.** Parsed the eight LaTeX files into 4,017 nodes and 11,536 internal citations. Closures, cycles and external citations are in `logs/`.
Result: no circular step; Theorem 26.3 has no L-value or Ш input. *Corrections:* the parser first counted `\section*` as numbered, and then missed the general paper's explicit counter
changes, so its numbers for that paper were off by one. After both fixes all 95 of its numbered statements match the PDF. The count for S4 1.3 rose from 822 to 882.

**2. Theorem 26.3.** Steps of §§26–29 and 31 re-derived, §30 partly. See `nodes/theorem_26_3.md`. No gap.

**3. Imports.** Read with proofs: S2 §§2, 4, 5, 7, 8.11–8.14, 9; S3 §§3, 5, 28, 29.2, 30.7, 64.5, 64.8, 69.5, 70, 82–84, 92; S4 §§1–5, 14.4; S1 15.12, 53.4.
Packing theorem S3 28.2: the matching rule was tested on every pattern of up to 13 bits for seven pairs (N, M), with no clash; coloring by the wrong modulus clashes. No gap.
Coverage of the 399 statements is in `logs/coverage.txt`. The list behind it, `logs/status.json`, is kept by hand.

**4. Lean statement.** NumberFieldBSD.lean and StrongBSD.lean read in full against Theorem 1.1, plus a numeric test of normalizations. They match.

**5. Prop 18.3 of the finite-Ш paper.** The correction is sound and nothing else depended on the old sentence.

**6. Theorem 26.3 written out.** `nodes/theorem_26_3.md` now carries the argument and not only its claims, with a status line for each part. Writing it out lowered three statuses from re-derived to read:
the transport of coefficient lattices in S4 27.3, the support step in S4 §29, and the interpolation tables behind S4 26.5. No gap.

**7. Hidden uses.** The closure was rebuilt with statements, definitions and section text. Two standing inputs were missing from the citation count: S3 §2 (finiteness of Ш, stated but not used for 26.3) and
S1 §5.1 (Artin holomorphy and RH for Artin L-functions, used throughout). *Correction to round 1:* "no L-value input" is right for L-functions of A only. Artin L-functions are an input.

**8. Imports, second batch.** S1 17.6, 9.7, §11, 5.13, 47.9; S2 27.3–27.5, 35, 37.3, 38.5, 43.5, 43.10, 55.3; S3 9.4, 11.7–11.15, 42.5, 69, 70, 87.1. The frequency rule (S3 69.7) and digit recovery (S3 70.7) were redone, because the inverse in 26.3 depends on them. No gap.

**9. Correction to the counts.** S3 24.2 has no proof environment: its proof is the running text of its section. A search found 34 such results in the eight papers. The parser had skipped their proofs, and it also credited proofs titled
"Proof of Theorem …" to the wrong statement when the title used a plain reference. After both fixes, and with Hol's own environment names read, the count for Theorem 26.3 went from 399 to between 417 and 556. Most of the increase is S1 53.1, which rests on most of paper I.
New cycles appeared. Those under 26.3 were read, and none is circular.

**10. Integral operations.** S3 24.2 to 24.7, 26.5 and 26.6 read. Two steps redone: the scaled inverse Σ q^{m−1−j}(−JN)^jJ in 24.3 telescopes to q^m, and in 24.2(4) two rational inverses with coprime denominators agree, so their common value is integral. No gap.

**11. Paper I's main theorem.** S1 §§50–53 worked through and written out in `nodes/paper_I_sections.md`. The counting in 50.12, the packing in 51.8, the maximality step in 52.6 and the assembly were redone. No gap.
*Correction:* earlier rounds named S1 15.12 and 17.6 as the two routes to the Dec 19 RH paper. There are 29 statements in S1 that cite it. The largest unread ones are 38.2 and 39.3, which use its Theorem 4.41.

**12. Products of sections.** S1 §§36–49 read, with the rank criterion, the window estimate, the grid law and the algebra without nilpotents redone. The list of construction stages in S1 38.2 was compared with the proof of H Thm 4.41: complete. No gap. See `nodes/paper_I_products.md`.

**13. The rest of paper I.** S1 §§2–7, 12–33 and 54–56 read, so every numbered statement of the paper is now covered. Redone: exact frames, detection at one place (20.2), the convolution inequality, the energy formula, rigidity of the archimedean density,
the lower bound uniform in the Galois level, and the integral labels. No gap. New outside test: the energy formula with the convolution inequality forbids simple central zeros of orthogonal Artin L-functions, in agreement with root numbers. See `nodes/paper_I_frames_and_places.md`.

**14. Paper II.** Every statement of S2 under Theorem 26.3 read with its proof (§§3–11, 24–31, 34–50, 53.4, 55, 56, 69, 72, 73). Re-derived: the loss of a covering equation, descent by digits, gluing across seams, integral descent of a cutoff,
the block inverse of a long product, the descent to one lattice, and the bound for measures on inertia. No gap. See `nodes/paper_II_local_operations.md`.

**15. Paper III and Artin L-functions.** Every remaining statement of S3, S4 and Hol under Theorem 26.3 read with its proof, so the closure has no unread statement: 68 re-derived, 488 read. Re-derived: S3 18.3, 20.8, 34.4. Key steps of about twenty others were redone.
Also read: the seven subsections of H §3.6 that Hol's inequality uses and that had no earlier reading. No gap. A numerical test of that inequality was planned and not carried out. See `nodes/paper_III_integral_model.md`.

**16. Numerical test of Hol's arithmetic inequality.** The test planned in round 15 was run. The pair terms were computed from primes up to about 2.3·10⁷ and from zeros of ζ, L(χ₋₄), L(χ₅), L(χ₋₂₃) and the 2-dimensional S₃ representation of conductor 23; they agree within the truncation bound.
The inequality was tested directly on lists meeting the stated hypotheses (smallest ratio about −0.017). Three controls fail as expected. The summary now says how light a "read" is. No status in the proof map changed. The re-derivation of the heaviest read-only statements was started and stopped; nothing from it is recorded.
