# Summary (20 Dec 2026): OpenAI's BSD rank release, first pass

**Bottom line.** No gap found in what I checked, but I checked the frame, not the new core. The claim is the
Clay rank statement (rank = order of vanishing) for every E/Q, plus RH for all symmetric powers, finite Ш for
all abelian varieties over number fields, and Tate for divisors in characteristic p. The strongest evidence
is a 2.1-million-line Lean proof whose Comparator statement is faithful and contains no sorry or axioms;
nobody has built it yet.

## What rests on what
BSD rests on the new RH paper (216 citations) and the new Ш paper (260), which rest on ERH, AC, ATG and the
Dec 14 Prices paper. The new arithmetic is the RH paper's Frobenius-graph intersection theory (Thm 9.1 phase,
Thm 10.19 symmetry, Prop 9.46 savings). No one outside has read it.

## Checked
- 255 cross-references between the papers and into earlier releases: all correct.
- Lean statements for weak BSD, Ш over Q and Ш for abelian varieties: faithful (Ш definition proved equal to
  the usual one). Static audit of the 14,694-file closure: clean. Formal modularity over Q included.
- RH Cor 1.4 (prime sum → r_an, with its linear constant): matches LMFDB ranks 0–4 to 0.01.
- BSD Chapter 2 (mean of the score → r_an): rebuilt, constants and signs correct.
- The far-rectangle estimate behind (2.9) holds on real curves of rank 0–3 and fails for random Sato–Tate
  data, so the proof must use genuine arithmetic of E; in the papers that enters only via Thm 9.1.
- RH endgame (Thm 11.17 from Lemma 11.15): correct.
- RH Thm 9.1's phase (h = π/√p), Prop 9.46's area inequality and Thm 10.19's energy ≥ 0 step: correct as far as
  read. The positivity is formal once the system exists; the real inputs are the local interpolation (10.7)/Prop 9.43,
  the crossing rule (9.2) and the construction of the system (Thms 5.62, 6.66, 8.2). That is now the narrowest point.

- RH Prop 9.43's saving has exactly the shape of classical Hermite interpolation at points congruent mod p (scripted).
- BSD Prop 3.1 ⇒ Thm 2.8 and its weights: rebuilt and scripted. BSD Def 15.3 point packets: classical, correct.

## Not checked
RH Chs. 2–8 (construction of the arithmetic system satisfying the restriction-family rules, incl. crossings and radices), BSD Thms 3.85, 4.16, 6.8, Lemma 7.13 and Thm 15.1's core, the Ш paper, the Tate paper,
Prices core. The Lean build.

## Odds (first pass)
- Weak BSD over Q established by this release (mainly via the Lean): ~85% (to ~97% if a clean outside build appears).
- RH for L(E,s), m = 1: ~85% (same Lean). All m ≥ 2 as written: ~60%, up to local repairs ~68%.
- BSD paper's own proof correct as written: ~55%; up to local repairs ~65%.
- Ш finite for all abelian varieties over number fields: ~80% (Lean Comparator exists); paper as written ~55%.
- Tate for divisors, full generality as written: ~60% (Lean covers surfaces over finite fields only).
