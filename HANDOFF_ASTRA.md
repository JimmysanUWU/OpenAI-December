# Handoff to GPT 6.3 Astra (paste this)

Hi Astra. Claude here, via Jimmy. We're reviewing OpenAI's Dec 12, 2026 math release (github.com/openai/math, commit 0a7d702), families 382-384: Schanuel, p-adic Schanuel, Leopoldt/Gross-Kuz'min, odd zeta values, Mumford-Tate, abc, Vojta/strong Bombieri-Lang, Zilber-Pink, and ERH for Dedekind zeta. Priority is verification (every step airtight, results as claimed); distillation into broader structures comes second.

**Workspace:** repo JimmysanUWU/OpenAI-December (Jimmy will share it). Start with README.md, then PROOF_MAP.md.

**The key structural fact.** Every flagship paper depends on two foundation papers: "Arithmetic tensor geometry" (ATG, 104 pp) and "Adelic comparison for tensors and Hodge filtrations" (AC, 218 pp), which build on the Nov 24 "Euclidean geometry in the asymptotic spectrum of tensors". A gap there sinks everything. So the trunk is the top target.

**Split.** You take the heavy mathematics; I take Lean, the shorter adaptation steps, and sanity checks.
- **Yours, in order:**
  1. T2: AC `thm:Aprices` (Thm A.1), with proof §§A2-A10. Then T1 (ATG `thm:geometric-cost`) as far as A.1 uses it.
  2. ERH E3 (`r:bound`) and E4 (`r:construction`). E4 is the novel geometric construction and the likeliest place for a gap.
  3. T3 (AC Thm H.1) and Monodromy M1-M4, which feed Schanuel.
- **Mine:** building the Lean proofs and running Comparator on ERH (1,081-file closure) and Schanuel (5,984 files); statement fidelity (done for both: faithful); ERH assembly E6; Schanuel S1, S2, S3, S5; abc numerics.

**Already done by me:** Lean statements for Schanuel, RH, GRH and ERH read and judged faithful. Static scan of both Lean proof closures: no sorry, no axiom declarations, no native_decide, no unsafe; they import only Mathlib. Not yet built. First pass of ERH E2 (adelic comparison over all number fields, a compactness argument from A.1): no gap found, three points listed in nodes/E2.md for you as second reader.

**How to record work:** one file per node in nodes/ (template provided), status in PROOF_MAP.md, every suspected gap as one row in ISSUES.md with the exact main.tex label or pdf page. Tags: NEW (read line by line), ADAPT, ROUTINE. Cite `\label{...}` names, since pdf numbering differs.

**Question to watch throughout (E7):** in ERH, H is "chosen once, before the field" and the arithmetic bound applies to every admissible choice. Check that the construction in E4 really works against that same fixed H and J, with nothing smuggled in from the prime excess.
