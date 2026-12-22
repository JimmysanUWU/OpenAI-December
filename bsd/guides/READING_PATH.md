# How to read the BSD release, assuming no prior context

This is a route through about 2,500 pages: the BSD paper (896 pp), the RH paper (988 pp), the Ш paper (606 pp) and,
for one analogy, the Tate paper (79 pp). It says what to read, in what order, what to skip on a first pass, and
where this repo has a script or a round that lets you check a step as you go. Page numbers are the papers' own.

Companion pages: `GLOSSARY.md` (the terms that recur, with where each is defined), `KEY_RESULTS.md` (the
load-bearing theorems, where each is proved and used, and how far this review checked it), and `../DEPENDENCIES.md`
(who cites what, and which chapters had no round).

## 0. What is claimed, in one paragraph

For every elliptic curve E over Q, the Mordell–Weil rank equals the order of vanishing of L(E, s) at s = 1 (weak
BSD). The BSD paper proves r_alg ≤ r_an (its Thm 1.2, "Vanishing from points") and r_an ≤ r_alg (Thm 1.3, "Points
from vanishing"). It rests on two companion papers of the same release: the RH paper, which proves that all zeros of
L(E, s) and of every L(Sym^m E, s) lie on the critical line and supplies the restriction systems BSD works in; and the
Ш paper, which proves that Tate–Shafarevich groups of abelian varieties over number fields are finite and supplies the
calculus of flags that BSD uses on almost every page. Both companions stand on the Dec 11–14 "trunk" (Arithmetic
tensor geometry, Adelic comparison, ERH for Dedekind zeta functions, and the Nov 24 Euclidean asymptotic spectrum),
which this repo reviewed earlier (see `../../PROOF_MAP.md`). The theorems (not the papers' routes) are also proved in
Lean, and an outside build reported no failures; the Lean proves RH for L(E, s) by a different route.

## 1. Background you will need

- Elliptic curves at the level of Silverman's AEC: heights, the canonical height, torsion, reduction, L-functions,
  the Hasse bound. The papers cite AEC by section number.
- Arakelov-style degrees: lattices with metrics, degree as minus log covolume, slopes, Harder–Narasimhan
  filtrations. RH Ch. 5 and Ш Ch. 6 set these up in their own generality.
- Strassen's asymptotic spectrum of tensors and the idea of a monotone, additive, multiplicative functional on
  tensors. The trunk papers (ATG, AC) build "arithmetic" versions; RH Thm 3.5 extends them to every dimension.
- Metric geometry: CAT(0) spaces, Busemann functions, barycenters (Bridson–Haefliger; Sturm). Flags live in such
  spaces, and many steps are convexity arguments there.
- Nonstandard scales: the papers fix an infinite scale G, call quantities moderate or negligible relative to it, and
  pass to the residue field. Ш §§7.3.1–7.3.3 (countable saturation, legal families) is the cleanest statement of
  the rules.
- The explicit formula for Dedekind zeta functions, and ERH (all zeros on the line), used as a black box.

## 2. Orientation (half a day)

1. In this repo: `../SUMMARY.md` (verdict, odds), `../METHODS.md` (how the proofs work, in plain terms), then
   `../DEPENDENCIES.md` (what rests on what).
2. BSD §1 (pp. 1–13): the two directions, the history, and the plan of the paper.
3. RH §1 (pp. 1–17): Theorems 1.1, 1.3, 1.10, and §§1.1–1.3, which explain the "arithmetic square" Spec Z ×_{F1}
   Spec Z picture and how the order of vanishing is recovered as a limit of degrees.
4. Ш §1 (pp. 1–16): the strategy for finiteness in plain words, with the rows-and-columns picture of Figure 1 and the
   comparison with the function-field proof of the Tate conjecture (Tate paper §1.3, which you may read alongside).

## 3. The classical frame (one day)

Read these first because they are short, classical and checkable by hand, and everything else feeds into them.

| Read | What it does | Check it with |
|---|---|---|
| BSD Ch. 2 (pp. 13–21), Thm 2.8 | the analytic rank as a limit of weighted prime sums | `tools/bsd_ch2_crossterm.py`, round 5; RH Cor 1.4 numerically, `tools/rh_cor14_explicit.py`, round 4 |
| RH Lemma 3.20 and §§3.7–3.8 | ERH for ζ_F as a black box, with θ(x) = x + O(x^{3/5}) | round 20; Lean (Sutherland) |
| RH Ch. 11 (pp. 967–979), Lemmas 11.9–11.15, Thm 11.17 | from a one-sided bound on sums of Frobenius traces to the critical line | rounds 5–6, 14, 38, 208 |
| RH Ch. 12 (pp. 979–984) | the analytic rank from prime sums, with Gaussian clipping | round 167 |

After this you should be able to say exactly what inequality the long chapters must deliver: RH needs Lemma 11.15's
bound (A ± B ≤ C), and BSD needs Thm 2.8's score bound in both directions.

## 4. The language of flags (two days, the most reused material)

Almost every later step is stated in this language. Read slowly, with the scripts open.

| Read | What it gives you | Check it with |
|---|---|---|
| Ш Ch. 3 (pp. 42–51) | pairings and distances between flags; the joint law of two scores; Lemma 3.12 (the four-point estimate) | rounds 17 (Lemma 3.12), 179 (Def 3.20, Lemma 3.22) |
| Ш Ch. 4 (pp. 51–72), Thms 4.2, 4.4 | the sharp packing theorem (also BSD Thm 14.26) | rounds 22, 101–104 |
| Ш §§7.3.1–7.3.5 (pp. 129–138) | countable saturation, local answers and Thm 7.6, legal families, coarsening and strictification | rounds 211, 213, 214 |
| Ш §§7.3.6–7.3.9 (pp. 138–151), Defs 7.17–7.36 | flags with score lists, apartments, pair laws, degree, leakage, clipping, hinge, pooling | rounds 168–171, 212 |
| Ш §§7.5.3–7.5.6 (pp. 155–166), Defs 7.45–7.55 | bundles on a weak curve, HN cuts, degree tails, weighted tests, modification at places | rounds 168, 195–196 |

A good exercise: run `tools/sha_7_5_5_rebate.py` and `tools/sha_7_3_9_pooling.py` and read their docstrings; they
realize the axioms in honest models (lattices in Qⁿ reduced mod p; subspaces of F₂ⁿ), which makes the abstract
statements concrete.

## 5. RH Part I as a toolbox (statements first, proofs later)

On a first pass read the statements and the paragraphs right after them; skip the proofs.

- RH §2.1 (ranks, depths, heights) for the vocabulary; Lemma 2.15 is cited by both companions.
- RH Thm 3.5 (arithmetic tensor product formula, p. 114) and Defs 3.1–3.4: the "every dimension" extension of AC
  Thm A.1. Proof §§3.2–3.3 (pp. 125–180).
- RH Defs 3.7–3.23 and Thm 3.24 (localized packet estimate, p. 122): the arithmetic input in the form both
  companions use. Its proof, §§3.4–3.9 (about 150 pages), is the most-cited part of the whole release (the Ш paper
  cites §3.4 151 times) and had no round until round 216 (its leading term); rounds 219–221 then rebuilt §§3.4.1–3.4.2, 3.4.26 and 3.4.34 in
  honest models, which is a good way in: read those sections with the three scripts open. Skip it on a first
  read; come back to it last.
- RH Thm 4.41 (simultaneous approximation, p. 339), with §§4.45–4.49 (Prop 4.130): where the separating flags come
  from. This is the paper's one non-classical step (ASTRA_QUEUE item 1a).
- RH Ch. 5 (pp. 487–546): arithmetic vector bundles, Thms 5.29, 5.39, 5.62, 5.65. BSD cites §§5.1–5.3, 5.9, Thm 5.62
  and Lemma 5.24 about 40 times, so read the definitions and statements carefully.

## 6. RH Part II and III: the synthetic intersection theory (one week)

Read in order; each chapter's first section states what it proves.

1. Ch. 6 (pp. 546–713): evaluation on frequency bands and at points of E; Thms 6.50 (existence of a system with
   restrictions), 6.58, 6.66 (local evaluations). §6.1's rules 1–9 are the interface everything later uses.
2. Ch. 7 (pp. 713–818): Thm 7.2 (elliptic action from separating flags). This is where the separating flags of
   Thm 4.41 are used.
3. Ch. 8 (pp. 818–873): Thm 8.2 (auxiliary elliptic families, quaternionic forms).
4. Ch. 9 (pp. 873–932): Thm 9.1 (Frobenius phases), with the Sato–Tate/Haar input of Prop 9.40.
5. Ch. 10 (pp. 932–967): Thm 10.19 (translation of cuts and transposition of kernels) and Cor 10.20. BSD cites these
   about 35 times. This review has read but not rebuilt them.
6. Back to Ch. 11 to see Lemma 11.15 assembled.

## 7. BSD itself (one to two weeks)

**Part I, r_alg ≤ r_an (Thm 1.2).** Ch. 3 (Prop 3.1 and the restriction theorems 3.80–3.85), Ch. 4 (Thm 4.16,
translated flags; long and only partly checked here), Ch. 5 (insertion machinery, rebuilt here), Ch. 6 (Thm 6.8,
local motion), Ch. 7 (§7.8 proves Prop 3.1). Where the rationality of the points enters: Def 4.2 and §3.4.2 (round
16's proves-too-much test).

**Part II, r_an ≤ r_alg (Thm 1.3).** Ch. 8 (Thm 8.21, joint volume), Ch. 9 (Thm 9.6, variation), Ch. 10 (auxiliary
curve), Ch. 11 (Thm 11.16), Ch. 12 (Thms 12.1, 12.6, a basis compatible with Frobenius), Ch. 13 (Thm 13.6,
simultaneous translation), Ch. 14 (Thm 14.3, recurrence and comparison; uses the packing theorem), Ch. 15 (Thm 15.1,
extraction of points). Chs. 8, 9, 11–15 are rebuilt section by section here, so this half is the better one to read
with the scripts.

## 8. Optional: the Ш paper's own proof of finiteness

The existence theorem for the arithmetic square (Ш Ch. 7, Thm 7.2) is proved in Chs. 2, 5–6, 8–20; the descent that
uses it is Chs. 21–30. This review rebuilt the descent (Chs. 21–28) and the parts of Chs. 13–18 that BSD imports, but
Chs. 2, 5, 8–12 and 19–20 had no round. Finiteness itself is Lean-checked.

## What to skip on a first read

- The ultralimit, ultrafilter and legal-family bookkeeping at the end of most proofs (it is uniform and the rules are
  in Ш §7.3).
- Explicit constants (e.g. ε = 10⁻³⁰⁰ in BSD Ch. 15), unless you are checking them; this repo's scripts did.
- The proofs of RH Thm 3.24 (§§3.4–3.9) and of most of RH Ch. 4: read the statements, trust them provisionally, and
  return at the end.
- RH Ch. 2 beyond §2.1.

## How to check as you go

Each row of `../PROOF_MAP.md` names the rounds that checked it; each round in `../ROUNDS.md` names its script in
`../tools/`, and every script prints PASS or FAIL lines, most against a control that is meant to fail. All 200
scripts that take no arguments passed on the final commit of 20 Dec (`../logs/third_full_rerun_1920.txt`).
