# Summary (20 Dec 2026): OpenAI's BSD rank release, after the overnight pass (rounds 1–43)

**Bottom line.** After 43 rounds I have found no gap. Since round 33 the theorems themselves are on firm ground:
Andrew Sutherland (MIT) checked OpenAI's Lean exports at the commit this review reads, on standard axioms. His
page, as I could fetch it (04:15 UTC), showed 31/40 checks passed and none failed, with Ш over Q complete (8/8);
later write-ups report the weak BSD challenge 8/8 and the family at 38/40 or 40/40 with no failure (round 46). The
five challenges are weak BSD over Q, finite Ш (over Q and for abelian varieties), full BSD over function fields and
Tate in dimension ≤ 2. The weak BSD proof also contains a full Lean proof of RH for L(E,s),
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
  - Prop 4.130 (the separating flags) read through, §§4.45–4.49, with its constants: the Gaussian two-wire law gives
    a √m gain (2 − √2)√m/√(2π), hence d(G, τG) ≥ 0.46, then 0.46² − 0.002 ⇒ 0.45 ⇒ 0.1125 > 0.10 (rounds 31, 39–43).
  - Lemma 6.101 lands the flags in Thm 5.29's abstract neutral category, consistent with round 29 (round 34).
  - Lemma 7.12's counts and Walsh identities (round 35); the m ≥ 2 path and its representation theory (round 38).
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
  - Everything above surfaces is published reduction: Morrow/de Jong, Ambrosi Cor 1.2.3 (smooth proper over finitely
    generated fields), Kummer (round 37).
- **Lean route (round 33).** RH for L(E,s) is proved inside the weak BSD build (statement read, faithful), by a route
  with no quaternions and heavy use of the Dec 14 SA machinery.
- **Scripts.** 44 in `tools/`, each printing PASS or FAIL against a control. The logs are in `logs/`.

## The structural finding (rounds 29, 34, 39–42)
Thm 7.2 needs a positive mixed term κ > 0, and gets it from RH's separating flags (Def 4.19 / 6.18). These flags
cannot exist in any Hilbertian model: ordinary dimensions with linear copy changes, their ultraproducts, or finite
von Neumann algebras. Three random permutations have a spectral gap that forces near-repetition, and transposition
fixes repetitions (rounds 29, 34).

This is not a gap. The paper builds the flags from tensor functionals whose two-wire switch volume grows like
w√(log d) (a Gaussian-width law, the Euclidean asymptotic spectrum of ATG/ET), which gives a √m gain on concatenated
tensor powers; every rank functional gains at most log 2 (rounds 39–42). Lemma 6.101 then realizes them in an abstract
category, never in honest bundles (round 34). What a second reader should check is that no step of Chs. 6–11 quietly
treats the band variable as honest (a basis, inner product or trace on it), and Thm 4.41's proof (§§4.50–4.56).
## Not checked
- RH: the proof of Thm 4.41 (§§4.50–4.56); §§6.4–6.39 and Prop 6.123; the proofs of Thm 7.2 (beyond Lemma 7.12) and
  Thm 8.2; the local laws behind Thm 3.5 (§§3.2.1.3–3.2.2.2, §§3.3.2–3.3.7); Lemma 3.150 and Prop 3.154 (used as
  stated).
- BSD Chs. 5 and 8–14 (beyond rounds 22, 32).
- Ш §§21 and 23–28.
- Tate §§8–11 (now covered by the Lean surface theorem, if one trusts the build).
- The Lean build myself (cache blocked here; Sutherland's reported build covers it).

## Odds (updated after round 43)
| Claim | First pass | After r30 | Now |
|---|---|---|---|
| Weak BSD over Q is true (Lean, checked outside by Sutherland: BSD challenge 8/8 per write-ups) | ~85% | ~85% | ~97% |
| RH for L(E,s), m = 1 (proved inside the same build, statement read) | ~85% | ~85% | ~97% |
| Ш finite for abelian varieties over number fields (ShaAV challenge) | ~80% | ~80% | ~95% |
| RH for all symmetric powers m ≥ 2 (paper only; same route as m = 1, round 38) | ~60% | ~62% (~70% local repairs) | ~66% (~74%) |
| BSD paper's own proof as written | ~55% | ~60% (~68%) | ~65% (~72%) |
| Sha paper as written | | ~58% | ~60% |
| Tate for divisors in full generality is true (Lean surfaces + Ambrosi 2018, round 37) | ~60% | ~65% | ~92% |
| BSD formula over function fields (FunctionFieldBSD challenge) | | | ~95% |

The Lean's RH route is not the paper's (round 33): no quaternions in the RH branch, heavy use of the Dec 14 SA machinery.
So the build certifies the theorems, not the papers' routes. Round 29's finding is about the RH paper's route only.
The Sym^m row rose after rounds 39–43 rebuilt Prop 4.130, the step where the paper's route is least classical. Since
m ≥ 2 uses exactly the m = 1 machinery (round 38), that row is also my estimate for the RH paper's route as written.
