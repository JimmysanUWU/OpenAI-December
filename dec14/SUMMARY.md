# Morning summary (19–20 Dec 2026): Beal and the papers under it

**Bottom line.** I found no gap. Beal's conjecture itself now stands on a kernel-checked Lean proof that uses a different, weaker route than the paper. The paper's own route is sound everywhere I could rebuild it, and it rests on one large unformalised inequality (Height Theorem 2.1) and the core of the price paper, which I read and tested but did not rebuild.

## What's new since 18 Dec
No new OpenAI release (repo still at the 14 Dec merge). Sutherland's independent Lean checks of Beal and FLT all pass (925/925 modules, standard axioms only). Science named AI-in-maths its Breakthrough of the Year, with "require further validation". No human referee of family 385 yet. Details: `NEWS.md`.

## Target and why
The Beal paper (you called it "the build conjecture"), because it is the headline, has a kernel-checked Lean twin to compare against, and pulls in the three other 14 Dec papers. Then Erdős–Mollin–Walsh, which shares the same machinery and ends in a large computer search that can be rebuilt independently.

## How novel the methods are
Very. Neither paper uses modular forms or Frey curves. Beal is reduced to height bounds for points on two covers of the projective line (degrees 6 and 12), with local gains read off layer by layer in Fontaine's ring A_inf, and an archimedean term that looks like a Weil explicit-formula positivity. The height inequality claims to be free of the degree of the field, which is the part that would matter far beyond Beal. Erdős–Mollin–Walsh uses the same kind of inequality on a degree-12 cover, then a lattice and binary-form search in imaginary quadratic orders.

## What I checked, and how
Rebuilt (my own derivation or my own code, with negative controls):
- Beal, all 45 pages: §2 reduction and Lemma 2.1 search (own C), Lemma 3.2 mean heights (exact PARI on 39 fibres), Lemmas 4.1–4.2 reproved, every constant in §§4–6 (~200 scripted checks, all pass; tightest margin 6·10⁻⁷, genuine).
- Beal Theorem 1.2's finite claim beyond the paper's range, own C++: case one to 2⁶⁴ and case two to 2⁷¹ (370 billion pairs together), no coprime hit. The paper only searched up to the thresholds themselves, so this is a real test, and it passes. A further search for the theorem's second bound (sums with one prime of order three, up to 2⁶²) found no such sums at all.
- Height Theorem 3.3 from Theorem 2.1; Height Lemma 2.4; Prices Theorem A.3 (passage of the trunk's comparison law to Q̄).
- Erdős–Mollin–Walsh: own powerful-number enumeration to 10¹⁷; own lattice search written from the text (not their code), matching every one of the paper's pairs up to 2⁸⁰ in both cases; Section 15 constants and the 2^112.15 / 2^127.35 exponents; integer-overflow bounds of their C++.
- All 323 cross-references between the four papers (they use hard-coded number tables): every one points at the right statement.

Read and tested, not rebuilt:
- Height Theorem 2.1: its positivity corollary held on 220,000 single intervals and on 48-cell profiles, and its local gain integrand equals the one Lean proves an inequality for.
- Height Lemma 2.2, Prices §§B–N, Erdős–Mollin–Walsh's product formula F:PF and spectral inequality: read, no gap seen, several hundred pages of new theory.

## Gaps and concerns
- No gap found.
- The single point of failure for the papers' route is Height Theorem 2.1 together with Prices' core. Nothing formal covers them, and they are where any error would most likely sit.
- Erdős–Mollin–Walsh has no Lean at all, and the top part of its search (2⁸⁰ to 2¹¹⁴ and 3·2¹²⁶) has only the supplement's C++ behind it.
- The papers' sharp constants run close in places (margins 10⁻⁴ to 10⁻⁸). All are true, but they leave no slack for a small error upstream.

## Updated confidence
- Beal's conjecture is true: about 97% (kernel-checked Lean, faithful statement; residual risk is the toolchain and the statement).
- Beal paper's proof correct as written: about 75% (paper itself clean; the rest is Height Theorem 2.1 and Prices).
- Height Theorem 2.1 as stated (degree-free): about 70%.
- Erdős–Mollin–Walsh correct as written: about 70% (computation solid; theory read only).

Files: `PROOF_MAP.md` (dependency map), `ROUNDS.md` (round log), `tools/` (every script prints PASS/FAIL).
