# Load-bearing results: where each is proved, where it is used, how far it was checked

"Used" counts are citations in the other papers' bodies that are not "compare" citations (`../logs/dep_*.txt`).
Status as in `../DEPENDENCIES.md`: rebuilt / partly / read / outline / unexamined. Rounds are in `../ROUNDS.md`.

## The headline theorems

| Result | Statement in brief | Proved in | Status |
|---|---|---|---|
| BSD Thm 1.2 (Vanishing from points), p. 2 | r_alg(E) ≤ ord_{s=1} L(E, s) | BSD Chs. 3–7, via Prop 3.1 ⇒ Thm 2.8 | partly: Ch. 2, Ch. 5, §7.8 rebuilt; Chs. 3, 4, 6, 7 largely outline |
| BSD Thm 1.3 (Points from vanishing), p. 2 | ord_{s=1} L(E, s) ≤ r_alg(E) | BSD Chs. 8–15, ending in Thm 15.1 | rebuilt section by section except parts of Ch. 10 |
| RH Thm 1.1, p. 1 | all zeros of the completed L(E, s) on the critical line | RH Chs. 2–11, assembled in Ch. 11 | partly (see below); also Lean, by another route |
| RH Thm 1.3, p. 2 | the same for every L(Sym^m E, s), m ≥ 1 (with the CM poles described) | same route, m ≥ 2 in §11.5 | paper only; rounds 14, 38 |
| Ш Thm 1.1, p. 1 | Ш(A/K) finite for every abelian variety over a number field | Ш Chs. 2–30 | descent rebuilt; existence theorem chapters largely unexamined; Lean-checked |

## Results the papers lean on most

| Result | What it says | Proved in | Used by | Status, rounds |
|---|---|---|---|---|
| Ш §7.3, §7.5 (flag calculus) | legal families, flags with score lists, pair laws, leakage, degree inequalities with rebate, modification at places | Ш pp. 129–166 | BSD ≈130 | rebuilt: 168–171, 194–196, 211–214 |
| Ш Thm 4.4 = BSD Thm 14.26 (packing at finite scales) | many flags with large pairwise distance cannot pack into a small region | Ш §§4.1–4.7 | BSD 5, Ш §22 | rebuilt: 22, 101–104 |
| Ш §16.1, §16.3 (degrees on subquotients; lengths in the Witt ring) | compute degrees of subquotients from local data | Ш Ch. 16 | BSD 21 | partly: 172, 184 |
| Ш §17.1, Thms 17.5, 17.15 (averaging over arrays; packing; matrix invariance) | the elementary tests for matrix invariance | Ш Ch. 17 | BSD 17 | rebuilt: 173, 185–187 |
| Ш Def 13.3 (ray certificate) | a Gaussian score certificate with c = √(log 2) (read from the page image) | Ш §13.1 | BSD 6 | 179, 199 |
| Ш Thm 9.27 (simultaneous arithmetic realization), Thm 8.19 | the arithmetic realizations of Chs. 8–9 | Ш Chs. 8–9 | BSD 3 | unexamined (they rest on RH §3.4) |
| RH Thm 10.19(i)–(iii) and Cor 10.20 | translation of cuts and transposition of kernels; (i) is the translation rule used for uniformity | RH §§10.1–10.11 | BSD ≈35 | read (rounds 8, 9, 14); reversal, widths and volume bookkeeping rebuilt in a curve model (244); §§10.3–10.11 read only |
| RH Ch. 5 (Thms 5.29, 5.39, 5.62, 5.65; Lemma 5.24) | arithmetic vector bundles: realization, extension of the degree, limits of bundles, splitting after tensoring | RH pp. 487–546 | BSD ≈40 | every section with arithmetic rebuilt (218, 240–243); ultraproduct and extension machinery read only |
| RH Lemma 3.20 | ERH for every ζ_F, and θ_F(x) = x + O(x^{.6}) | RH §§3.7–3.8, from [ERH] | BSD 5, RH | checked (round 20); Lean (Sutherland) |
| RH Thm 3.5 (arithmetic tensor product formula) | AC Thm A.1 in every Euclidean dimension | RH §§3.2–3.3 | RH, Ш 5 | read with steps scripted: 21, 55–65, 71 |
| RH Thm 3.24 (localized packet estimate) | packets of entropy ≥ Du − ml − εDm and height ≤ u + B_K + ½mR_K + … in a sector | RH §§3.4–3.9 | RH, Ш ≈155 (mostly §3.4) | leading term checked (216); most of the proof checked, with actual zeros, fields and primes where the text has arithmetic (219–237); §§3.4.9–3.4.13, 3.4.27–3.4.29, 3.5.4–3.5.7, 3.6.6–3.6.9, 3.6.16–3.6.17 and §3.9 left |
| RH Prop 3.154 (two-wire estimate) | the Gaussian law for two wires that feeds the separating flags | RH §§3.10–3.11 | RH | rebuilt: 133–135 |
| RH Thm 4.41 / Prop 4.130 (simultaneous approximation; separating flags) | a single generic system with separating flags of positive mixed term | RH Ch. 4, §§4.45–4.56 | RH Ch. 7 | partly: 29, 31, 39–50, 66, 67, 134–135; the paper's non-classical step |
| RH Thm 6.50, 6.66 | existence of an arithmetic system with restrictions; local evaluations | RH Ch. 6 | RH, BSD 2 | partly: 23, 68–83, 115–119 |
| RH Thm 7.2 | elliptic action from separating flags | RH Ch. 7 | RH | partly: 136, 176–180 |
| RH Thm 8.2, Thm 8.7 | auxiliary elliptic families; section functors | RH Ch. 8 | RH, BSD 4 | partly: 28, 70, 164–166 |
| RH Thm 9.1 | Frobenius phases: the phase γ ↦ γh_p^j at every crossing | RH Ch. 9 | RH, BSD 3 | partly: 7, 24, 25, 54, 209 |
| RH Lemma 11.15 and Thm 11.17 | A ± B ≤ C on short bands implies RH for Sym^1..n | RH §§11.2–11.5 | RH | rebuilt: 5, 6, 14, 38, 208 (round 51: "implies", not "equivalent") |
| RH Lemma 2.15 | (ranks, depths, heights) | RH §2.1 | BSD 2, Ш 3 | unexamined |
| BSD Thm 2.8 | uniform lower bound for the score: the analytic rank as a limit of prime sums | BSD Ch. 2 | BSD | rebuilt: 5 |
| BSD Thm 15.1 | extraction of independent rational points from translations | BSD Ch. 15 | BSD Thm 1.3 | rebuilt: 18, 19, 72 |

## Trunk results (reviewed in the Dec 12 pass, repo root)

| Result | Used by | Where reviewed |
|---|---|---|
| ATG Thm 5.8 (cube exclusion; flats in every dimension) and Cor 5.9 | RH Thm 3.5 | Dec 12 rounds 12, 45; Dec 14 HUNT 26–27; here 108–109. One reader above the plane (ASTRA_QUEUE item 0) |
| AC Thm A.1, Thm B.12, §§B3, D1–D6 | RH | every AC subsection has a round; two readers (Astra and Claude) |
| ERH Thm 1.1 | RH Lemma 3.20 | Dec 12 review; Lean (Sutherland) |
| Nov 24 ET Thms 1.1, 4.1, 5.3, Prop 5.2 | RH | Dec 12 rounds 143–148 |
