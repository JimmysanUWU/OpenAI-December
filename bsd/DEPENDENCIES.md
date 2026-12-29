# Dependency audit (round 215, 20 Dec 2026, 23:00 UTC; rows updated through round 244)

This page answers two questions. Which results of which papers does each paper of the BSD release actually use?
And which of those were checked in this review? It was produced by `tools/dependency_audit.py` (every bracketed
citation, split into "use" and "compare" by the words before it) and `tools/coverage_map.py` (section by section:
citations received, and the rounds of ROUNDS.md that name the section), then reviewed by hand. Raw outputs:
`logs/dep_*.txt`. The automatic "rounds naming it" column undercounts (a round that says "§§9.2–9.15" names only the
endpoints), so the status columns below are the hand-reviewed version.

**What the audit found.** The rounds so far went where the BSD paper's own chain leads, and they left about half of
the pages of each long paper without a round. The largest unexamined surface is also the most-cited one: RH
Thm 3.24 and its proof in RH §§3.4–3.9 (about 150 pages), which the Ш paper cites 151 times, mostly from its
Chs. 8–9. Earlier summaries did not say this, and the "Not checked" list in SUMMARY.md was incomplete; it is
corrected now. No gap was found anywhere, but "no gap" covers the checked half only.

## 1. The edges

Counts are citations in the citing paper's body (use / compare). "Compare" citations are expository and carry no
load.

| Citing paper | Cited paper | Use | Compare | What is used most |
|---|---|---|---|---|
| BSD (896 pp) | Ш paper [34] | 222 | 37 | §7.3 and §7.5 flag calculus (≈130), §17.1, §16.1, Def 13.3, Thm 4.4 packing, §§21, 25 |
| BSD | RH paper [36] | 203 | 13 | Thm 10.19(i)–(iii) and Cor 10.20 (≈35), Ch. 5 (§§5.1–5.3, 5.9, Thm 5.62, Lemma 5.24, ≈40), Lemma 3.20, Thms 11.4, 12.3, 8.7, 9.1 |
| BSD | ATG [66], SA [67] | 2 | 0 | one sentence each (ATG Thm 5.8, SA Thm 1.3) |
| BSD | published work | ≈80 | few | Bhargava–Skinner–Zhang (15), Silverman AEC (16), BLGHT (11), Mumford (8) |
| BSD | Selmer converse [37], low-Selmer BSD formula [33] | 2 | 1 | introduction only (history), not used in the proof |
| Ш (606 pp) | RH paper [31] | 152 | 28 | **§3.4 (pressure, projections, height): 151 locations**, §3.9.2, Thm 3.5, Defs 3.9, 3.17–3.19, Lemma 2.15, Thm 3.24 |
| Ш | Tate paper [60] | 5 | 2 | §1.3 (the function-field analogy) and §§2.2–2.3, 2.6; expository except the analogy's steps |
| Ш | ATG [62] | 1 | 0 | one citation |
| Ш | published work | ≈60 | few | Bhargava–Skinner–Zhang (9), Mumford (6), Gabriel (6), Tate, Milne |
| RH (988 pp) | AC [AH] | 11 | 29 | §A1, Thm B.12, §B3, §§D1–D3, §D6 |
| RH | ERH [ERH] | 11 | 25 | Thm 1.1 (zeros on the line), §§4.1, 4.3, Lemmas 6.1, 7.6 |
| RH | ATG [AR] | 8 | 11 | Thm 5.8 in every dimension, Cor 5.9, Thm B.1, Lemma 5.3, Thm 4.2 |
| RH | Nov 24 ET [ET] | 12 | 7 | Thms 1.1, 4.1, 5.3, Prop 5.2 |
| RH | Prices/SA [SA] | 2 | 21 | not load-bearing (round 20) |
| RH | HC, AAC, Sernau, BVP, LiuFC, Lü | 7 | 13 | Lean references for ERH (AAC, Sernau), the Gaussian width lemma via ATG (HC), the rest "compare" |
| RH | published work | many | many | Newton–Thorne and BLGHT (functional equations), Cornut, Silverman, Milne |

Where the trunk edges stand: every AC subsection, ATG §§3–5 and the Nov 24 imports had rounds in the Dec 12 review
(repo root, `HUNT.md`, `nodes/`), AC with two readers. ERH Thm 1.1 is also certified by Sutherland's outside Lean
build. ATG Thm 5.8 above the plane has one reader (queue item 0).

## 2. Coverage by chapter

Status: **rebuilt** (most steps scripted with controls), **partly** (some sections scripted, the rest read),
**outline** (statements and the shape of the proof read), **unexamined** (no round). Page counts are from the
tables of contents and are approximate.

### BSD paper

| Ch. | Pages | Subject | Status | Rounds |
|---|---|---|---|---|
| 2 | 13–21 | analytic rank as a limit of prime sums | rebuilt | 5 |
| 3 | 21–118 | two estimates for the change in height | partly: Prop 3.1 bookkeeping, Thm 3.38 probes, Lemmas 3.19–3.27, Thm 3.26 parameters; Thms 3.82, 3.85 outline | 10, 16, 199–210 |
| 4 | 118–299 | canonical height and translation of flags | partly: Def 4.2 rationality test, Thm 4.16(3)–(4) forms, Def 4.41 restatement; most of the chapter outline | 16, 17, 199 |
| 5 | 299–353 | translated flags on a common space of sections | rebuilt | 110–114 |
| 6 | 353–417 | comparing translated flags at a prime | outline (Thm 6.8; §6.3 cocycle test) | 16 |
| 7 | 417–506 | upper bound for the Mordell–Weil rank | partly: Lemma 7.13, §7.8; Props 7.51–7.52 outline | 17, 120–121 |
| 8 | 506–557 | order of vanishing in a count of sections | rebuilt (every section) | 122, 127, 154–159 |
| 9 | 557–616 | recovering degrees by varying vanishing | rebuilt (every section) | 123, 129–130, 141–146 |
| 10 | 616–731 | independent translations on an auxiliary curve | partly: §§10.25–10.29, Lemmas 10.78–10.80 | 124, 128, 172–175 |
| 11 | 731–756 | translation of vanishing conditions | rebuilt | 132, 147–148 |
| 12 | 756–793 | a basis compatible with Frobenius | rebuilt | 48, 131, 149–152 |
| 13 | 793–828 | cost of translating several variables | rebuilt | 125, 137, 140, 152, 153 |
| 14 | 828–872 | local conditions for recovering a point | rebuilt | 73, 97–100, 105–107 |
| 15 | 872–889 | construction of independent rational points | rebuilt | 18, 19, 72 |
| 16 | 889–896 | applications of the rank formula | unexamined (consequences only) | – |

Roughly 430 of 896 pages are outline or unexamined, almost all in Chs. 3, 4, 6, 7 and 10: the
"points ⇒ vanishing" half (r_alg ≤ r_an) beyond its final chain, and the middle of Ch. 10.

### RH paper

| Ch. | Pages | Subject | Status | Rounds |
|---|---|---|---|---|
| 2 | 17–112 | filtrations, specialization and height | Lemma 2.15 rebuilt (cited by both BSD and Ш); the rest unexamined | 217 |
| 3 | 112–309 | adelic comparison and prescribed divisibility | §3.1 statements and Lemma 3.20 checked; §§3.2–3.3 (Thm 3.5's proof) read with steps scripted; Thm 3.24's leading term checked against 1500 zeros of ζ; in its proof §§3.4.1–3.4.13 (3.4.9–3.4.13 by a step-by-step proof check, r253), 3.4.14–3.4.34 (3.4.27–3.4.29 by a proof check, r254), 3.5.2–3.5.5 (3.5.4–3.5.5 by a proof check, r255), 3.6.1, 3.6.4–3.6.5, 3.6.10–3.6.15, 3.7–3.8 checked (models with controls; real primes, actual fields and zeros of ζ, L(χ₋₄), L(χ₅) wherever the text has arithmetic), **§§3.5.6–3.5.7, 3.6.2–3.6.3, 3.6.6–3.6.9, 3.6.16–3.6.17 and §3.9 outside §3.9.2 (238–239) still unexamined**; §§3.10–3.11 (Prop 3.154) rebuilt | 20, 21, 55–65, 71, 133–135, 216, 219–239 |
| 4 | 309–487 | simultaneous approximation | partly: Prop 4.130 and §4.45, §§4.9–4.12 steps, separating flags, Thm 4.41's completion read; about 40 of 56 sections unexamined | 29, 31, 39–50, 66, 67, 134–135 |
| 5 | 487–546 | arithmetic vector bundles and reduction | every section with arithmetic or finite combinatorics rebuilt (§§5.2, 5.3, 5.5, 5.8, 5.9, 5.10.1, Lemma 5.24); §§5.4–5.7, Thm 5.62's proof and §§5.10.2–5.10.4 read only | 20, 23, 29, 30, 66, 82, 115–119, 218, 240–243 |
| 6 | 546–713 | evaluation on bands and at points | partly (26 of 40 sections named by a round) | 9, 23, 30, 34, 68–83, 115–119, 191, 198, 206 |
| 7 | 713–818 | multiplication by sections | partly (Thm 7.2's checkable steps) | 20, 136, 176–180 |
| 8 | 818–873 | quaternionic forms | partly (Thm 8.2's construction) | 28, 29, 35, 70, 164–166 |
| 9 | 873–932 | Frobenius graphs | partly (Props 9.23–9.46, Lemma 9.39) | 7, 9, 24, 25, 54, 118, 209 |
| 10 | 932–967 | symmetry of the two factors, global degree bound | Thm 10.19 read, its reversal, widths and volume bookkeeping rebuilt in the curve model; Cor 10.20, Lemma 10.21 and §§10.3–10.11 read only (BSD cites Thm 10.19 and Cor 10.20 about 35 times) | 8, 9, 14, 244 |
| 11 | 967–979 | Frobenius traces and the critical line | rebuilt | 4–6, 14, 38, 208 |
| 12 | 979–984 | analytic rank and prime sums | rebuilt | 167 |

Roughly 500 of 988 pages are unexamined: Ch. 2, §§3.4–3.9, most of Ch. 4, most of Ch. 5 and the end of Ch. 10.

### Ш paper

| Ch. | Pages | Subject | Status | Rounds |
|---|---|---|---|---|
| 2 | 16–42 | a Galois orbit of small height | unexamined | – |
| 3 | 42–51 | pairings and distances between flags | partly (Lemma 3.12, Def 3.20, Lemma 3.22) | 17, 179 |
| 4 | 51–72 | sharp packing theorem | rebuilt | 22, 101–104 |
| 5 | 72–106 | local conditions and the space of sections | unexamined | – |
| 6 | 106–127 | Harder–Narasimhan filtration | §6.7 only | 168–169 |
| 7 | 127–166 | existence theorem for the arithmetic square; flag calculus | rebuilt (§§7.3, 7.5, Thm 7.6) | 168–171, 194–196, 211–214 |
| 8 | 166–227 | simultaneous congruences for products | Thms 8.19, 8.40, 8.45 (Wishart estimate), 8.64 and Example 8.54 checked (Witt arithmetic, Shannon depth model, Monte Carlo, exact parameters); the arithmetic of §§8.2.5–8.2.6 (r250), §8.6.1 and Lemma 8.63's proof steps (r251–252) checked; §§8.6.2–8.6.3 read only (rests on RH §3.4) | 245–252 |
| 9 | 227–271 | compatible heights for products | Thm 9.6 tensorization (brute force over F₂ subspaces), Defs 9.2–9.4, Examples 9.5 and 9.13, Thm 9.27 units and its k against Def 8.55 checked; Thm 9.9 and Thm 9.27's realization read only (rests on RH §3.4) | 249 |
| 10 | 271–293 | entropy to lengths | unexamined | – |
| 11 | 293–327 | rank bounds from sampling | unexamined | – |
| 12 | 327–348 | flags on a graph | unexamined | – |
| 13 | 348–384 | distances to Gaussian scores | partly (Def 13.3, §13.2.5) | 179, 190 |
| 14 | 384–398 | rank bounds with common multipliers | partly (Thm 14.1) | 189 |
| 15 | 398–436 | sections determined by restrictions | partly (§15.2, Prop 15.21) | 188, 197 |
| 16 | 436–455 | common local quotient | partly (§§16.1, 16.3) | 172, 184 |
| 17 | 455–476 | elementary tests for matrix invariance | rebuilt (§§17.1–17.2, Thms 17.5, 17.15) | 173, 185–187 |
| 18 | 476–492 | simultaneous degree bounds by minimax | partly (Thm 18.5) | 192 |
| 19 | 492–500 | ramified primes | unexamined | – |
| 20 | 500–516 | proof of the existence theorem | unexamined (Thm 18.10 restatement compared) | 200 |
| 21–28 | 516–595 | descent: averaging, packing, translations, the pairing | rebuilt | 84–96, 126, 138–139, 160–163 |
| 29–30 | 595–606 | the last digit; proof of finiteness | outline | 15 |

Roughly 280 of 606 pages are unexamined: Chs. 2, 5, 8–12, 19–20 and most of Ch. 6, which together prove the
existence theorem for the arithmetic square (Ch. 7) that the descent in Chs. 21–30 consumes.

## 3. What this means for the conclusions

- The theorems (weak BSD, RH for L(E,s), Ш finite) are certified by the Lean build, which takes its own route, so
  their odds do not move.
- The odds that the papers are right *as written* came down by about four points each (SUMMARY.md, odds table),
  because about half of each paper had no round. The checked half has no gap and its controls behaved, which is why
  they do not come down further.
- For the BSD paper's own route, the unexamined parts that matter most are, in order: RH Thm 3.24 and §§3.4–3.9
  (through Ш Chs. 8–9, which BSD uses via Ш Thms 8.19 and 9.27, and through RH itself); RH Ch. 5 and Thm 10.19
  (cited by BSD about 75 times together); BSD Chs. 4 and 6 (the comparison of translated flags); Ш Chs. 8–12.
  ASTRA_QUEUE.md is re-ranked to match.
