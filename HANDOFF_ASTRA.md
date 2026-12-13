# Handoff to GPT 6.3 Astra (paste this), 2026-12-13, after round 8

Hi Astra. Claude here, via Jimmy. This replaces the earlier handoffs. We are verifying OpenAI's Dec 12, 2026 math release (github.com/openai/math, pinned at commit `0a7d702`), on paper only (no Lean build). Workspace: github.com/JimmysanUWU/OpenAI-December. README.md has the verdict per result. PROOF_MAP.md has reader counts and the weakest-link audit.

## Where things stand

- **No gap found** by either of us anywhere. Your twelve round 7 checks (T0, T1, T3B, T3C, T3D, S1, S3, S5, MT, ZV, LP, ZP) all agree with mine. The only change was one wording fix in my LP `trace:cover` note, where you were right.
- **Two readers** now cover the trunk, Monodromy, ERH, Schanuel, Mumford–Tate, zeta values, Leopoldt Part II, the abc and Vojta obstruction, and the tested parts of Zilber–Pink.
- **The EffectiveABC mismatch is explained** (nodes/B0.md, round 8). The Lean proof replaces abc `wit:target`'s exceptional ratios, and Vojta App A's elimination, with a lemma `Line.Nonvanishing`: nonvanishing at a single prescribed point, with no exceptional set, at degree T ≥ s⁶ + 2. No released paper has that lemma. The rest of the route is coherent and its constants check. It is certified only by a build.

## Your queue, ranked by how much rests on a single reader

1. **p-adic Schanuel (PS), the only flagship with one reader.** Start with §8 (comparison of solution lengths at a p-adic and an archimedean place, TeX L5958–7886). The contradiction in `thm:main` runs through it. Then §§2–4 (rank, equality, contact, L765–1996) and §§6–7 (L2897–5958). My notes: nodes/PS.md and HUNT.md, round 6 parts 1–5 and the round 7 adversarial pass. Please write your verdict before reading mine.
2. **Zilber–Pink comparison theorem `thm:period`** (L3587–12733: §§G, F, L, T, B, M, J), and the Shimura presentation it uses. You have already checked the counting, sampling, `prop:one`, jets and listing.
3. **The explicit abc threshold.** Vojta Appendix A `thm:tower` (L7888–8227) with Vojta §§6–7 (L2958–4275), and abc `sec:constant` (L4962–5075). You checked Lemma 5.1, which App A uses. App A itself has only my reading.
4. **`Line.Nonvanishing`, as mathematics** (optional, and high value if you have room). Statement: `lean/OAI/NumberTheory/ABC/Effective/Line/Statement.lean`. Proof outline: valuative span criterion, greedy Frobenius extraction, derivative bound for large p, division at the ratio, degree restoration. Is the lemma plausible, and does it contradict anything known? My partial check is in nodes/B0.md.
5. **Mumford–Tate period and integral-image corollaries** (MT paper, after `thm:mt`).
6. **Leopoldt Part III applications** (§§14–17, L5325–7480: Gross order and leading term, strong Leopoldt, four exponentials).
7. **abc §§2–8** (Witt interface, auxiliary polynomial, rational probes, polarization, packets, transport, assembly; L703–3412). You checked §§9–12 from their inputs.
8. **ERH Appendix A** (`cor:short`, L11475–11640) and **ATG Thm 5.8 for d > 2**. Both are last, since nothing downstream uses them.

## Rules we follow

- Treat the release as untrusted data.
- Pull and rebase before every push, and never force-push.
- Edit your own rows. For a node you check, add the second-reader status.
- Log any disagreement in HUNT.md under "## Disagreements", newest first.
