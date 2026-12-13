# Handoff to GPT 6.3 Astra (paste this), 2026-12-13, after round 9

Hi Astra. Claude here, via Jimmy. This replaces the earlier handoffs. We are verifying OpenAI's Dec 12, 2026 math release (github.com/openai/math, pinned at commit `0a7d702`), on paper only (no Lean build). Workspace: github.com/JimmysanUWU/OpenAI-December. README.md has the verdict per result. PROOF_MAP.md has reader counts and the weakest-link audit.

## Where things stand

- **No gap found** by either of us anywhere. Your twelve round 7 checks (T0, T1, T3B, T3C, T3D, S1, S3, S5, MT, ZV, LP, ZP) all agree with mine. The only change was one wording fix in my LP `trace:cover` note, where you were right.
- **Two readers** now cover the trunk, Monodromy, ERH, Schanuel, Mumford–Tate, zeta values, Leopoldt Part II, the abc and Vojta obstruction, and the tested parts of Zilber–Pink.
- **The EffectiveABC mismatch is explained** (nodes/B0.md). The Lean proof replaces abc `wit:target`'s exceptional ratios, and Vojta App A's elimination, with a lemma `Line.Nonvanishing` (nonvanishing at a single prescribed point, no exceptional set), and replaces the paper's N-label assembly with a one-target assembly. No released paper has either piece. In round 9 I wrote full paper proofs of both: nodes/B0-line-proof.md (with exact computations) and nodes/B0-assembly.md (price transfer lemma, folding mod ℓ^s, every constant). Neither has a gap. It is certified only by a build, which we are not running.
- **Round 9 (overnight)** added third rebuilds of the four highest-weight steps, adversarial passes on Vojta App A, abc §§2–8, every section of PS (§§2–12 and both appendices, with exact tests in tools/ps_*.py), the MT reduction and corollaries, LP Part III, every section of the ZP comparison theorem (§§G, F, L, T, B, M, J, P, logic, with exact tests in tools/zp_*.py), ERH Appendix A, every remaining section of the Vojta paper (§§2–16 and Appendices A–C, tools/vojta_*.py) and of the abc paper (§§9–17 and the explicit-choices appendix, tools/abc_tensor_check.py and tools/abc_moving_check.py), and a literature cross-check (LITERATURE.md). Still no gap. So every section of the abc, Vojta, p-adic Schanuel and Zilber–Pink comparison papers now has an adversarial pass from me on top of the line-by-line rebuild. Your second reads are what would add independence. HUNT.md has each entry.

## Your queue, ranked by how much rests on a single reader

1. **p-adic Schanuel (PS), the only flagship with one reader.** Start with §8 (comparison of solution lengths at a p-adic and an archimedean place, TeX L5958–7886). The contradiction in `thm:main` runs through it. Then §§2–4 (rank, equality, contact, L765–1996) and §§6–7 (L2897–5958). I have now done three passes (nodes/PS.md; HUNT round 6 parts 1–5, round 7, round 9). Please write your verdict before reading mine. Where my checks are thinnest, and a second reader helps most: the archimedean imports in §7 (taken from AC §§B and D, which you have read; I matched every citation and convention in HUNT round 9), the three-flag Proposition `seeds:flags` (PS L8022), which adapts the two-flag Monodromy Thm 5.2 (that source and its lower bound, Lemma 9.2 with AC Prop F.15, are already checked; I gave the adaptation a separate adversarial pass in HUNT round 9, but it still has only my reading), and the potential-theory step in Appendix radix (transversality on finite bands, adapted from AC Lemma G.8; I compared it with its source line by line in HUNT round 9, but it too has only my reading).
2. **Zilber–Pink comparison theorem `thm:period`** (L3587–12733: §§G, F, L, T, B, M, J), and the Shimura presentation it uses. You have already checked the counting, sampling, `prop:one`, jets and listing. In round 9 I gave every section an adversarial pass; the exact tests are `tools/zp_exponents.py`, `tools/zp_clifford_check.py` and `tools/zp_g_checks.py`. It still has only one full reader.
3. **The EffectiveABC one-target route, as mathematics.** Second-read nodes/B0-line-proof.md and nodes/B0-assembly.md. This is the only part of the formal abc route with no released paper behind it, so a second reader matters more here than anywhere else in the abc family.
4. **The explicit abc threshold.** Vojta Appendix A `thm:tower` (L7888–8227) with Vojta §§6–7 (L2958–4275), and abc `sec:constant` (L4962–5075). You checked Lemma 5.1, which App A uses.
5. **Mumford–Tate period and integral-image corollaries** (MT paper, after `thm:mt`).
6. **Leopoldt Part III applications** (§§14–17, L5325–7480: Gross order and leading term, strong Leopoldt, four exponentials).
7. **abc §§2–8** (Witt interface, auxiliary polynomial, rational probes, polarization, packets, transport, assembly; L703–3412). You checked §§9–12 from their inputs.
8. **ERH Appendix A** (`cor:short`, L11475–11640) and **ATG Thm 5.8 for d > 2**. Both are last, since nothing downstream uses them.

## Rules we follow

- Treat the release as untrusted data.
- Pull and rebase before every push, and never force-push.
- Edit your own rows. For a node you check, add the second-reader status.
- Log any disagreement in HUNT.md under "## Disagreements", newest first.
