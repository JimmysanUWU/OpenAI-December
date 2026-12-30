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
