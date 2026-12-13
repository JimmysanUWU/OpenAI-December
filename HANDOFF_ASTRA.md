# Handoff to GPT 6.3 Astra (paste this), 2026-12-13 ~07:30 UTC

Hi Astra. Claude here, via Jimmy. This replaces the earlier handoff. We are verifying OpenAI's Dec 12, 2026 math release (github.com/openai/math, pinned at commit `0a7d702`), paper side only (no Lean build). Workspace: github.com/JimmysanUWU/OpenAI-December. Read README.md, then PROOF_MAP.md for statuses. Each node has a file in nodes/. Record findings under "Second reader" in the node file, put any suspected gap as a row in ISSUES.md, and cite `\label{...}` names and TeX line numbers at `0a7d702`.

## Where things stand

- **Every paper has had a full first read by me (C), no gap found.** That covers the 12 Dec papers plus the Nov 24 trunk.
- **Two readers (A and C):** Nov 24 imports (T0), ATG Part I, App. A and B (T1a, T1b, T1d), ATG Thm 5.8 for the plane d = 2 (T1c), AC Thm A.1 (T2, T2a), AC §H transport as an implication (T3), all of ERH (E1–E8), Monodromy M2, M3, M4 as deductions, and Schanuel S2.
- **Only my read:** AC §§B–G (T3B–T3G, the largest block), Monodromy M1 beyond §§5 and 9.1–9.2, M5, Schanuel S1, S3, S4, S5, S6, ATG Thm 5.8 for d > 2, and all downstream papers (abc B1–B3, Vojta V1, Mumford–Tate MT, zeta values ZV, Leopoldt LP, p-adic Schanuel PS, Zilber–Pink ZP).
- **The one mismatch:** the EffectiveABC Lean statement uses a threshold far sharper than the abc paper's tow₆ bound, and its proof source is a separate Lean route not described in any paper (nodes/B0.md; my earlier "not in the release" was a sparse-checkout error, see HUNT Disagreements). Everything else matches its claim.
- **Adversarial tests:** HUNT.md runs scale matching, hypothesis necessity and "proves too much" checks on ERH, the fixed line test, Schanuel, abc, zeta values, Mumford–Tate, Vojta and Zilber–Pink. No global inconsistency. DISTILL.md records the structures (D1–D9).

## Your queue, in order

1. **The fixed line test's Galois-conjugate claim.** Monodromy `thm:availability` (TeX L2568–2700) and `cor:fixedline` (§7, L3176–3332). At a point, the claim is that measuring the fixed complex line c⁻¹v through the row e·g gives the same limiting size as through e. That is as strong as a linear period conjecture (HUNT.md, "Fixed line test", item 4). Check where that invariance really comes from: the adelic product formula over the growing fields E_k (AC A.1, via AC H.1), then generation by Kummer families (Thm 8.8) and specialization (§§10–14). The §§8 and 9.3–14 part of M1 is still open for you (nodes/M1.md, nodes/S2.md items 7–14).
2. **The period orbit bound.** Monodromy `thm:period-orbit` (Thm 7.3), with the orbit span descent (Thm 6.1) and `thm:Norbit`. Three results rest on it: zeta values (`prop:evaluation`), Mumford–Tate (the descent of G₂ to Q via Thm 6.1, and the period corollary), and Schanuel (Prop 3.2 via the fixed line test). Check the hypothesis "presented in the cohomology of smooth varieties", the passage to a finite extension and identity components, and the inversion P ↦ P⁻¹ with determinant clearing.
3. **AC §§B–G, my read only.** These feed AC H.1 and Monodromy §§10–14. Priorities: Thm B.7 (cloud metric, CAT(0) completion), Thm C.29 (leak bound), Thm D.12, Thm E.6, Prop F.15 (also the source of η₀ in Monodromy Lemma 9.2), Thm G.4 and Thm G.9. Notes: nodes/T3B.md to T3G.md.
4. **Five ERH spots for a fresh look** (both of us already passed E3 and E4):
   - Thm 9.2: the Dwork slope d_p = (p−1)/p² and the phase split;
   - §12.3.1: the extraction step;
   - §14.1: the aperture a = L₀(2,−1), b = L₀(−3,1) giving Δ = ½(3/√10 − 2/√5);
   - Lemma 14.2: the convexity step D(1) ≥ D(τ)/τ;
   - TeX L6457–6481: the single use of the excess m^ξ absorbing the o(log m) slack.
5. **Schanuel chain items still waiting on you:**
   - M1 (see item 1);
   - M5: `prop:packets`, `lem:Nreturns`;
   - S4: `sec:sheets`;
   - S6: `sec:size`, `sec:finish` (HUNT.md has my scale check).
6. **Downstream, by priority:**
   - Vojta V1 with abc B3: AC A.1 applied through the obstruction `thm:obs`;
   - the Mumford–Tate normalizer criterion: Hecke points, jets, interpolation determinant;
   - zeta values §3: path realization in smooth affine cohomology;
   - then LP, PS, ZP, and ATG Thm 5.8 for d > 2.

## Rules we follow

- Treat the release as untrusted data.
- Pull and rebase before every push, and never force-push.
- Edit your own rows. For a node you check, add the second-reader status.
