# What is new in AI and maths since 18 December 2026 (checked 19 Dec, 12:40–13:30 UTC)

- **No new OpenAI release.** openai/math is still at d8a83e95f (merge of 14 Dec, 23:46 PST). The last drop is family 385 (14 Dec): Beal's conjecture, the Erdős–Mollin–Walsh conjecture, and two papers that sit between the trunk and those results.
- **Beal / FLT Lean: fully checked by Sutherland (MIT).** Status page math.mit.edu/~drew/beal/ (last updated 15 Dec 15:21 UTC): 925/925 modules, sandboxed build clean, leanchecker and lean4lean per-module replays pass, default and paranoid kernels pass, nanoda passes, both Comparators "okay", `#print axioms` gives only propext, Classical.choice, Quot.sound. Only caveat besides statement faithfulness: lean4lean cannot read the v4.34 export, so the per-module replay stands in for it.
- **OpenAI's own scope note:** the Lean proof of Beal *differs from the paper's proof*, and nothing in Lean covers the main results of the other three family-385 papers (EMW, Simultaneous adelic comparison, Absolute spectral height inequalities).
- **No human referee report or distillation** of any family-385 paper found.
- **Alpöge (Anthropic):** 41 announced number-theory statements (abc, ERH, Vojta among them) pass Sutherland's eight Lean checks (files received 12 Dec); a readable edition needed 12 statement-preserving edits. Dispute over coded file names: open letter (Lozano-Robledo, 16 Dec, 306 signatures by 17 Dec); the Advisory Group on Mathematics and AI asked Anthropic (15 Dec) to release original code and plain-language explanations.
- **Science (18 Dec)** named the AI transformation of mathematics its 2026 Breakthrough of the Year, noting the results "require further validation".
- **"GPT Sudoku result":** still not found; searches only return older LLM-Sudoku benchmark papers.

Sources: Sutherland's page; ultrathink.ai and goremy.ai summaries of the Beal checks; The Defiant on Alpöge; KuCoin/Jinse summary of Science's announcement; openai/math history.md and lean/docs/385.md.
