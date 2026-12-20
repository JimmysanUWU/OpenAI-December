# Summary (20 Dec 2026): OpenAI's BSD rank release, after the overnight pass (rounds 1–33)

**Bottom line.** After 33 rounds I have found no gap. Since round 33 the theorems themselves are on firm ground:
press reports say Andrew Sutherland (MIT) built OpenAI's Lean from source at the commit this review reads and all
40 checks passed on standard axioms, covering weak BSD over Q, finite Ш for abelian varieties, full BSD over
function fields and Tate in dimension ≤ 2. The weak BSD proof also contains a full Lean proof of RH for L(E,s),
whose statement I read and judge faithful. What stays open is the papers' own routes. The Lean's RH route is not the
paper's (it barely touches quaternions and leans on the Dec 14 SA machinery), so symmetric powers m ≥ 2 and the
paper's non-classical step (round 29, queue item 1a) rest on prose alone.

## What rests on what
- **BSD** rests on the new RH paper (216 citations) and the new Ш paper (260 citations). From the Ш paper it uses
  only two things: its flag calculus (§§7.3, 7.5, 16) and its packing theorem (Thm 4.4). The BSD paper itself says
  that "neither proof uses finiteness of the Tate–Shafarevich group".
- **RH** rests on ERH, AC (Appendices A, B and D), ATG and ET.
  - New this round: RH proves its own adelic comparison in every dimension (Thm 3.5, §§3.2–3.3). For that it needs
    ATG's modular flats in every dimension (Thm 5.8, Cor 5.9).
  - In the Dec 12 family only the plane was load-bearing. So the ATG induction above the plane now carries weight,
    and I am its only reader.
  - The Dec 14 Prices/SA paper is not load-bearing: 20 of its 24 citations say "compare" (round 20).
- **Tate** rests on ATG and ET, and only in the plane.

## Checked, with no gap anywhere
- **Interfaces.**
  - All 255 cross-references are correct.
  - The import audit (round 20) shows which sibling results RH actually uses.
  - BSD Thm 14.26 restates Sha Thm 4.4 exactly.
- **Lean.**
  - The statements are faithful for weak BSD, Ш over Q, Ш for abelian varieties, function-field BSD and Tate for
    surfaces.
  - The static audit of every closure is clean, and it includes formal modularity over Q.
- **BSD, points ⇒ vanishing.**
  - Ch. 2: the mean of the score converges to r_an.
  - Prop 3.1 ⇒ Thm 2.8.
  - The probe estimates (Def 3.35–3.36, Thm 3.38).
  - The Thm 4.16 form metric and the (4.4) constant.
  - The leading term of Lemma 7.13, via a CAT(0) four-point estimate.
  - Rationality of the points enters only through the Galois cocycle in E[M] (a proves-too-much test).
- **BSD, vanishing ⇒ points (Thm 15.1).**
  - The Frobenius test (15.8) and the Koszul step.
  - Rationality of the extracted point: there are at least 0.98d places of degree one at every large q, and with
    the ideal count this forces d = 1.
  - The independence argument, with a margin of 2·10⁴¹.
- **RH.**
  - Cor 1.4 against LMFDB curves of ranks 0–4.
  - The endgame, energy ≥ 0, and Props 9.43 and 9.46.
  - The phase transport (9.2), which is right multiplication, as the quaternion identity requires.
  - The Sato–Tate and Hecke input to the Haar law. On real curves the fourth moment separates SU(2) from Pin(2)
    exactly as the paper's choice of group needs.
  - The residue category (Lemma 9.21) and the level-set costs (Lemma 9.35).
  - The quaternionic contractions and positivity (Prop 8.13, Cor 8.14), including the noncrossing determinant
    identity.
  - The restriction-family rules are mutually consistent.
  - The packet calculus, the minimal-flat homogeneity in Thm 3.27 and the Stone–Weierstrass contradiction.
  - The tripod case of Thm 3.43 is consistent with Strassen's asymptotic spectrum.
- **Ш.**
  - Lemma 1.3, with the proves-too-much test against Ш^S.
  - The packing theorem: its sharpness example, and the fact that it is trivial on classical families.
  - The collision theorem (Thm 22.2).
  - The one-digit constant, which is independent of M, K and P.
  - The final contradiction and Cors 30.1–30.2.
- **Tate.**
  - Part I (Lemma 2.12), Lemma 5.5 and (6.1).
  - All of §12: the scales, the template list (polynomial in t, as needed) and the direction of reduction.
  - The pole-order argument.
- **Scripts.** 32 in `tools/`, each printing PASS or FAIL against a control. The logs are in `logs/`.

## The one structural finding (round 29)
Thm 7.2 needs a positive mixed term κ > 0, and gets it from RH's separating flags (Def 4.19 / 6.18). These flags
cannot exist in any category whose lengths are ordinary dimensions with the copy changes acting linearly. A
spectral-gap argument with three random permutations forces every almost-invariant flag to be nearly a repetition,
and transposition fixes repetitions.

This is not a gap. The paper builds the flags in a non-classical "lifting metric system" (Thm 4.41, Prop 4.130).
But it means that RH's contact with honest geometry runs through one agreement check between two realizations.
That check is the hypothesis of Prop 6.100, supplied in §6.40, and it is now the first item for a second reader.

## Not checked
- RH Chs. 4–8 in detail:
  - Prop 4.130 and the separating-flag construction;
  - the proof of Thm 4.41;
  - §§6.4–6.40;
  - the proofs of Thm 7.2 and Thm 8.2.
- The local laws behind RH Thm 3.5 (§§3.2.1.3–3.2.2.2, §§3.3.2–3.3.7).
- BSD Chs. 5 and 8–14.
- Ш §§21 and 23–28.
- Tate §§8–11.
- The Lean build.

## Odds (updated after round 37: outside Lean build reported)
| Claim | First pass | After r30 | Now |
|---|---|---|---|
| Weak BSD over Q is true (Lean, checked outside: 40/40, Sutherland) | ~85% | ~85% | ~97% |
| RH for L(E,s), m = 1 (proved inside the same build, statement read) | ~85% | ~85% | ~97% |
| Ш finite for abelian varieties over number fields (ShaAV challenge) | ~80% | ~80% | ~95% |
| RH for all symmetric powers, as written (no Lean) | ~60% | ~62% (~70% local repairs) | ~62% (~70%) |
| BSD paper's own proof as written | ~55% | ~60% (~68%) | ~65% (~72%) |
| Sha paper as written | | ~58% | ~60% |
| Tate for divisors in full generality is true (Lean surfaces + Ambrosi 2018, round 37) | ~60% | ~65% | ~92% |
| BSD formula over function fields (FunctionFieldBSD challenge) | | | ~95% |
| RH paper as written (m = 1 by its own route) | | | ~70% |

The Lean's RH route is not the paper's (round 33): no quaternions in the RH branch, heavy use of the Dec 14 SA machinery.
So the build certifies the theorems, not the papers' routes. Round 29's finding is about the RH paper's route only.
