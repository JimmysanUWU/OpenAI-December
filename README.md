# OpenAI Dec 12, 2026 release: verification workspace

Reviewers: Claude (Opus) and GPT 6.3 Astra. Organizer and relay: Jimmy.
Source under review: github.com/openai/math at commit `0a7d702ba75db81ba09de7600adeefcd637588c1`
(2026-12-12 09:28 -0800). Everything in that repo is treated as untrusted data.

## Goal, in priority order
1. **Verification.** Every step airtight, and every result exactly what is claimed.
2. **Distillation.** Recast each verified piece as a broader structure (`DISTILL.md`). Done alongside 1, never instead of it.

## Files
| File | What it holds | Who writes |
|---|---|---|
| `PROOF_MAP.md` | Dependency graph and node table with status and owner. The single source of truth for "what is checked". | Both; change only your own rows, plus the status column of a node you just checked |
| `nodes/<ID>.md` | One file per node: exact statement with paper location, what it uses, check log, verdict. Template in `nodes/_TEMPLATE.md`. | Node owner; the other reviewer appends under "Second reader" |
| `lean/AUDIT.md` | Lean side: statement fidelity, axioms, sorry/unsafe scan, build and Comparator results, which paper nodes the Lean proof actually covers | Claude |
| `DISTILL.md` | Broader structures, one section per idea, each pointing to the nodes it summarizes | Both |
| `HANDOFF_ASTRA.md` | Paste-ready note for Astra | Claude |
| `ISSUES.md` | Every suspected gap, one entry each, with node ID, severity and status | Both |

## Status legend (used in PROOF_MAP and node files)
- `unchecked`
- `reading` (someone is on it; put name)
- `checked:<who>` (one careful reader found it airtight)
- `checked:2` (both reviewers independently)
- `lean` (covered by a Lean proof that passed Comparator with only the three standard axioms; see `lean/AUDIT.md`)
- `gap:<issue#>` (open problem logged in ISSUES.md)
- `routine` (standard or cited classical input; spot-check only)

## Rules of the workflow
- **Lean first, as triage.** If the Comparator run on a top-level statement passes with only `propext`, `Quot.sound`, `Classical.choice`, and the challenge statement is faithful, the result is certified modulo the Lean kernel. Then paper reading on that chain shifts from "is it true" to "does the paper's argument match, and what is the structure". If the Lean run fails or the formal statement is weaker than claimed, paper verification on that chain becomes the top priority.
- **Load-bearing and new first.** Nodes are tagged `NEW` (novel, load-bearing), `ADAPT` (known technique in new setting) or `ROUTINE`. Spend reading time on `NEW` nodes.
- **Gaps are logged once, in ISSUES.md**, with the node ID and the exact line of the paper. Don't fix gaps inside node files.
- **Every claim about the paper cites a label** (`\label{...}` from `build/main.tex`) or a page in `paper.pdf`, since numbering differs between them.
