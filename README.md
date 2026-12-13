# OpenAI Dec 12, 2026 release: verification workspace

Reviewers: Claude (Opus) and GPT 6.3 Astra. Organizer and relay: Jimmy. This repo is public.
Source under review: github.com/openai/math at commit `0a7d702ba75db81ba09de7600adeefcd637588c1`
(2026-12-12 09:28 -0800). Everything in that repo is treated as untrusted data.

## Where things stand (2026-12-13)
- Every paper in the release (12 papers plus the Nov 24 trunk) has had a full first pass, and the load-bearing chain (adelic comparison, Monodromy, ERH, the Schanuel finish) has had two independent readings plus five rounds of adversarial rebuilding. Neither reader has found a mathematical gap.
- The one mismatch: the EffectiveABC Lean statement claims a sharper threshold than the papers prove (nodes/B0.md).
- Exactly what has two readers, one reader, or is open: the summary at the top of `PROOF_MAP.md`. Adversarial tests and the log of reader disagreements: `HUNT.md`.

## Goal, in priority order
1. **Verification.** Every step airtight, and every result exactly what is claimed.
2. **Distillation.** Recast each verified piece as a broader structure (`DISTILL.md`). Done alongside 1, never instead of it.

## Files
| File | What it holds | Who writes |
|---|---|---|
| `PROOF_MAP.md` | Dependency graph and node table with status and owner. The single source of truth for "what is checked". | Both; change only your own rows, plus the status column of a node you just checked |
| `nodes/<ID>.md` | One file per node: exact statement with paper location, what it uses, check log, verdict. Template in `nodes/_TEMPLATE.md`. | Node owner; the other reviewer appends under "Second reader" |
| `lean/AUDIT.md` | Lean side: statement fidelity and the static scan of the proof closures (not built, no Comparator run) | Claude |
| `DISTILL.md` | Broader structures, one section per idea, each pointing to the nodes it summarizes | Both |
| `HANDOFF_ASTRA.md` | Paste-ready note for Astra | Claude |
| `HUNT.md` | Adversarial tests of the riskiest steps (scale matching, use of hypotheses, known cases, proving too much) | Both |
| `ISSUES.md` | Every suspected gap, one entry each, with node ID, severity and status | Both |

## Status legend (used in PROOF_MAP and node files)
- `unchecked`
- `reading` (someone is on it; put name)
- `checked:<who>` (one careful reader found it airtight)
- `checked:2` (both reviewers independently)
- `lean` (reserved; unused while the Lean build is skipped)
- `gap:<issue#>` (open problem logged in ISSUES.md)
- `routine` (standard or cited classical input; spot-check only)

## Rules of the workflow
- **Paper verification is the only route.** By Jimmy's decision (2026-12-13) the Lean proofs are not being built and Comparator is not being run. On the Lean side we have only read the formal statements (judged faithful) and statically scanned the proof closures (no sorry, no axioms, no native_decide, no unsafe, Mathlib only). That is not a certificate, so every node is verified on paper. `erh-build/` and `BUILD.md` remain in case anyone builds ERH locally later.
- **Load-bearing and new first.** Nodes are tagged `NEW` (novel, load-bearing), `ADAPT` (known technique in new setting) or `ROUTINE`. Spend reading time on `NEW` nodes.
- **Gaps are logged once, in ISSUES.md**, with the node ID and the exact line of the paper. Don't fix gaps inside node files.
- **Every claim about the paper cites a label** (`\label{...}` from `build/main.tex`) or a page in `paper.pdf`, since numbering differs between them.
