# Literature cross-check (C, round 9, 2026-12-13)

**Question.** For each flagship claim of the release: which published theorems and conjectures does it imply, and does any of those implications run into a known counterexample or a known theorem?

**Answer.** None does. Every implication below is either already a theorem (so the claim recovers it), or an open conjecture with no known counterexample in the form the papers prove. Three places needed real care, because a known counterexample or a known sharpness result sits right next to the claim: the effective Zilber–Pink theorem (Bertrand's Ribet sections), effective abc over number fields (Masser's discriminant result), and abc itself (Stewart–Tijdeman lower bounds). In all three the papers state exactly the form that survives. Details below.

This is a consistency check, not a proof check. It can catch a claim that is false for a known reason; it cannot certify a claim. Line numbers refer to the `build/main.tex` of each paper at pin `0a7d702`.

## 1. ERH for Dedekind zeta functions (`r:main` L104, `r:divisors` L113)

**Claim.** Every zero of every Dedekind zeta function in the critical strip lies on Re s = 1/2. Corollary: the same for finite-order Hecke L-functions, and for zeros and poles of Artin L-functions (poles on the line are not excluded).

**What it implies (all standard consequences of GRH/ERH):**
- RH, and GRH for Dirichlet L-functions (take K cyclotomic: ζ_K is a product of Dirichlet L-functions).
- No Siegel zeros; effective class number lower bounds h(−D) ≫ √D / log log D.
- Effective Chebotarev with error O(√x log(dₖ x^{n})) (Lagarias–Odlyzko), Bach's bound 2(log m)² for the least non-residue and for generators, hence deterministic Miller primality.
- Artin's primitive root conjecture (Hooley's proof needs only ERH for the Kummer fields Q(ζ_k, 2^{1/k}), which is exactly Dedekind zeta).
- Weinberger: rings of integers with infinitely many units and class number 1 are Euclidean.
- Odlyzko–Serre discriminant bounds in their GRH form.

**Consistency.** All of these are believed and none contradicts a known result; numerical verifications (RH to 3·10¹², Dirichlet GRH for small moduli, Dedekind zeros for many small fields) cannot contradict a theorem that agrees with them. The corollary's careful wording on poles is right: the Artin holomorphy conjecture is not claimed. The paper itself cites earlier announcements of GRH/ERH proofs (Alpoge; Axiom and Liu for totally real and CM fields) as separate work.

## 2. Schanuel's conjecture (`sc` L155, `five` L227, `four` L281, `real` L354)

**Implies:** Lindemann–Weierstrass, Gelfond–Schneider, Baker's theorem (all known, recovered); the four exponentials conjecture (open; the paper proves it as `four`); algebraic independence of e and π, and of e, π, log π, e^π, π^e (open, proved as `five`); real Schanuel, hence via Macintyre–Wilkie decidability of the real exponential field.

**Consistency.** No known counterexample (Zilber's pseudo-exponential fields give a model of Schanuel's conjecture; the functional analogue, Ax's theorem, is known). Known results consistent: six exponentials theorem, Nesterenko's independence of π, e^π, Γ(1/4). The axiomatization in `real` (ordered field, definable completeness, exp′ = exp, exp(0) = 1) matches Berarducci–Gallinaro, [arXiv 2603.08365](https://arxiv.org/abs/2603.08365), whose abstract states exactly this axiomatization under Schanuel's conjecture. Additivity of exp is not listed as an axiom; it follows from exp′ = exp and exp(0) = 1 by uniqueness of solutions, which the mean value theorem in definably complete fields gives. Small point, not a gap.

## 3. Odd zeta values and the Hoffman basis (`thm:headline` L116, `thm:hoffman` L151)

**Implies:** irrationality and transcendence of every ζ(2k+1); Zagier's dimension conjecture (the weight-w space of multiple zeta values has dimension d_w with Σd_w x^w = 1/(1−x²−x³)), and Goncharov's grading by weight; so the full period conjecture for mixed Tate motives over Z.

**Consistency.** Known results all point the same way: Apéry (ζ(3) irrational), Ball–Rivoal (infinitely many odd ζ irrational), Zudilin (one of ζ(5),…,ζ(11) irrational), Brown's motivic basis and the upper bound dim ≤ d_w (Terasoma, Deligne–Goncharov). Large numerical searches (the MZV data mine, PSLQ to high weight) found no relation beyond the motivic ones. Nothing contradicts linear independence of the Hoffman family.

## 4. Mumford–Tate for abelian varieties and 1-motives (`thm:mt` L109, `thm:mixed` L164)

**Implies:** the algebraic Sato–Tate conjecture (Banaszak–Kedlaya derive it from MT), independence of ℓ for the ℓ-adic monodromy groups, and with Faltings: MT plus the Hodge conjecture for A gives the Tate conjecture for A.

**Consistency.** Known cases agree (Serre, Pink, Moonen–Zarhin in dimension ≤ 5, Vasiu, Noot for some Mumford fourfolds; Deligne's inclusion G_ℓ ⊆ MT, which the paper cites, L118). No counterexample is known. Mumford's fourfolds show the MT group is not determined by endomorphisms; the theorem makes no such claim. The 1-motive statement is consistent with Jossen's reduction of mixed MT to the abelian case.

**The corollaries (§1 of `sec:one`, L1272–1318), checked against their sources.**
- *Periods:* trdeg Q̄(P_A) = dim MT(A). Known cases agree: for a non-CM elliptic curve over Q̄ the claim is trdeg 4, the Grothendieck period conjecture, open (Chudnovsky proved ≥ 2); for a CM elliptic curve dim MT = 2 and Chudnovsky's trdeg Q̄(ω, π) = 2 is known, which matches exactly. For E × E′ (non-isogenous, non-CM) the claim is 7 = dim{(g, g′) ∈ GL₂ × GL₂ : det g = det g′}, the shared determinant reflecting the common Legendre value 2πi. Deligne's upper bound is the torsor bound (Hodge cycles on abelian varieties, Cor. 6.4), in the direction used.
- *Integral and adelic image:* I read Theorem A of Cadoret–Moonen ([arXiv 1508.06426](https://arxiv.org/abs/1508.06426)). Its only hypothesis is the MT conjecture for the variety. (i) bounded index in G(Z_ℓ) and, for almost all ℓ, the commutator subgroup and the integral homotheties in the image; (ii) adelic openness when the Hodge structure is Hodge-maximal (Def. 2.3: the Hodge cocharacter lifts through no nontrivial isogeny onto MT). The MT paper's paraphrase (L1308–1317) matches both parts, including the Hodge-maximal condition, which is necessary: without it the adelic image need not be open.

## 5. Effective truncated Vojta inequality and effective abc (Vojta `thm:vojta` L253, `thm:abc` L308; abc paper Thm A)

**Implies:** effective abc for integers (c ≤ C′(η) rad^{1+η}) and over number fields of bounded degree; via Elkies, effective Mordell (an explicit bound for the height of rational points on curves of genus ≥ 2); effective Roth, asymptotic Fermat, Szpiro; Lang's geometric conjecture and strong Bombieri–Lang (claimed in the same paper); Caporaso–Harris–Mazur uniformity follows from Bombieri–Lang.

**Consistency, three checks.**
- *Stewart–Tijdeman.* There are infinitely many triples with c > rad·exp((4 − ε)√(log rad)/log log rad), so the exponent 1 + η cannot be 1. The theorem keeps η > 0. Consistent.
- *Masser, "On abc and discriminants" (Proc. AMS 2002, [abstract](https://www.ams.org/proc/2002-130-11/S0002-9939-02-06589-9/)).* In uniform abc over number fields the discriminant D_K must appear with exponent μ > 1; μ = 1 fails, and arbitrarily large powers of log D_K are needed. The corollary has (1 + η)(N + d_E), so the discriminant carries the factor 1 + η, and Theorem A carries it through the εh_A term. This is exactly the form Vojta's Conjecture 2.3 was designed to have after Masser's example. Consistent.
- *Granville–Stark.* abc for number fields, uniform in the degree, would rule out Siegel zeros. The theorem's constant depends on the degree bound r, so it makes no uniform claim and implies nothing about Siegel zeros. (ERH gives that conclusion separately.)
- No known counterexample to Vojta's bounded-degree truncated conjecture turned up in my searches of arXiv and the survey literature; Masser's example above is the known obstruction, and the claimed form already accounts for it.

**The Lean EffectiveABC statement.** Its cutoff is a tower of height three in 64000/η (see [B0](nodes/B0.md)). Every known high-quality triple (Reyssat's, quality ≈ 1.6299, and the ABC@Home list, all with c < 10³⁰) lies far below any such cutoff, so no numerical triple can test it.

## 6. Effective Zilber–Pink for mixed Shimura varieties (`thm:main` L230, `thm:list` L240)

**Implies:** André–Oort for mixed Shimura varieties (known: Pila–Shankar–Tsimerman plus Gao), now in an *effective* form (listing all special points on a given subvariety); Manin–Mumford and Mordell–Lang for the abelian parts; Pink's Conjecture 1.3; finiteness of optimal subvarieties in the Habegger–Pila sense.

**Consistency.**
- *Bertrand's counterexample.* Bertrand ([arXiv 1104.5178](https://arxiv.org/abs/1104.5178)) showed that Ribet sections give a counterexample to relative Manin–Mumford in the form of Pink's Conjecture 6.2 for semiabelian schemes. His §2, Theorem 2, shows this is in full agreement with Pink's Conjecture 1.3 for mixed Shimura varieties, because there the Ribet sections lie in special subvarieties. The ZP paper proves the mixed Shimura form with Pink's definition of special subvarieties, so the counterexample does not apply. The paper does not cite Bertrand or Bertrand–Edixhoven; a sentence would help readers, but nothing is wrong.
- *Effectivity.* Unconditional effective André–Oort is known only in special cases (Kühne and Bilu–Masser–Zannier for Y(1)², Binyamini and coauthors for some curves), because the PST route uses Siegel's ineffective class number bound. The ZP route does not go through Galois orbit lower bounds of special points at all (it transfers a finite-precision period comparison, `thm:period` L2831), so it does not secretly imply effective Siegel; and ERH, claimed in the same release, would give effective Siegel anyway. Strong, but no conflict.
- The paper's own example (L250–257) that an optimal point need not be special agrees with Habegger–Pila.
- *An internal Mumford–Tate statement.* `thm:qualMT` (L11467) says the Zariski closure of the 2-adic arithmetic image is the generic Mumford–Tate group, which at a fiber is the 2-adic Mumford–Tate conjecture for these systems. That conjecture is open in general; the release's Mumford–Tate paper (§4 above) claims it for abelian varieties and 1-motives, and ZP needs it for the systems on any mixed Shimura variety, which is a wider class proved by the same method. The naive form fails for a CM elliptic curve over ℚ (the image closure is the disconnected normalizer of the torus); the paper's level convention (image in 1 + 4 over ℤ₂) makes the closure connected, so the stated form survives. See HUNT round 9.

## 7. Leopoldt, Gross–Kuz'min, weak p-adic Schanuel (Leopoldt paper L205 and abstract)

**Implies:** Leopoldt for every number field and prime (known for abelian fields: Ax–Brumer); Gross–Kuz'min (known for abelian over Q and imaginary quadratic: Greenberg, Kuz'min, Jaulent); p-adic four exponentials on the disc of convergence; Gross's order of vanishing and leading term for totally odd Artin p-adic L-functions.

**Consistency.** The known cases are recovered. Dasgupta–Kakde–Ventullo's work on the Gross–Stark conjectures for characters is consistent with the claimed Artin-representation formulas. No counterexample known.

**The Part III applications, checked against their inputs (round 9).**
- *Normalization.* The paper uses the Iwasawa logarithm, log_p p = 0, and states the theorem for logarithms that are Q-linearly independent, not for the numbers α_i. That is the right hypothesis: with independence of the α_i instead, α = p would give a counterexample. The corollary on {log_p ℓ : ℓ ≠ p} is then correct, since on Q^× the kernel of log_p is ±p^Z.
- *Four exponentials.* Serre (1966) proved the p-adic six exponentials theorem and left the 2 × 2 case open, as the paper says; the Waldschmidt–Masser zero-block theorem stops just short of rank one for 2 × 2. The paper's deduction is correct (HUNT round 9).
- *Gross's order of vanishing and leading term.* The order ≥ r is Wiles plus Snaith (odd p) and Spiess (Math. Ann. 2014). The leading-term identity [s^r]L_p = L(χ, 0)·Π(1 − χ(v))·det(λo⁻¹) for characters is Dasgupta–Kakde–Ventullo (Annals 188 (2018), [arXiv 1605.08169](https://arxiv.org/abs/1605.08169): "we prove Gross's conjecture"), which allows the regulator to be zero. The paper's new input is only the nonvanishing of that regulator, from its own regulator-rank theorem. So "order exactly r" is equivalent, given DKV, to the regulator nonvanishing that Gross conjectured. The structure matches the known state of the art; nothing is claimed that the literature already contradicts.

## 8. Full p-adic Schanuel (`thm:main` L239)

**Claim.** For z in the disc D_p^n, trdeg Q(z, Ez) ≥ r(z), and in fact the differentials ω(z_i) = dE(z_i)/E(z_i) − dz_i span a space of dimension exactly r(z).

**Consistency.** The statement is restricted to the disc of convergence, as it must be (outside it the p-adic exponential is not defined). The upper bound dim ≤ r(z) is formal, since ω is additive on rational relations. The weak form recovers Waldschmidt's observation (1981) and Calegari–Mazur Conjectures 3.7–3.10. No known counterexample.

## 9. Period orbit bound (Monodromy `thm:period-orbit` L3210)

**Implies:** trdeg of the period matrix ≥ dim of the Zariski closure of the Galois image. This is a lower bound in the direction of Grothendieck's period conjecture (which predicts equality with the dimension of the motivic Galois group); it reaches the full conjecture only where those two groups are known to agree.

**Consistency.** Known cases: Chudnovsky (elliptic curves with CM), Wüstholz analytic subgroup theorem (linear relations only). The bound is a lower bound only and is consistent with all of them.

## Not checked

- I did not read the cited external theorems themselves, beyond the abstracts named above; the release's own citations to them were checked for consistency of numbering in round 7 (131 references).
- The search for counterexamples is a literature search, not a proof that none exists in unpublished work.
