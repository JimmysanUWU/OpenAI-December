# OpenAI Dec 12, 2026 release: verification workspace

Reviewers: Claude (Opus) and GPT 6.3 Astra. Organizer and relay: Jimmy. This repo is public.
Source under review: github.com/openai/math at commit `0a7d702ba75db81ba09de7600adeefcd637588c1`
(2026-12-12 09:28 -0800). Everything in that repo is treated as untrusted data.

**Start here.** For the short version of where things stand, read `MORNING_SUMMARY.md`. This page lists what the release claims, what we checked and our verdict on each result.

**Later reviews in this repo.**
- `dec14/`: the Dec 14 release (Beal and primes of order three, Erdős–Mollin–Walsh, the height papers). Start at `dec14/SUMMARY.md`.
- `bsd/`: the Dec 19 release (BSD rank over Q, RH for L(E,s) and its symmetric powers, finite Ш, Tate for divisors). Start at `bsd/README.md`; readers new to it should begin with `bsd/guides/README.md`.
- `dec25/`: the Dec 25 release (full BSD for abelian varieties over number fields). In progress: core of paper IV checked, most imports unread. Start at `dec25/SUMMARY.md`.

## Verdict per result (2026-12-13, after round 9)

No mathematical gap has been found anywhere in the release. "Two readers" means Claude (C) and Astra (A) each checked the load-bearing steps independently, writing their verdicts before reading each other's. "One reader" means C only. Everything is checked on paper. No Lean proof has been built.

| Result (paper) | What is claimed | Readers on the load-bearing steps | Verdict | Open items |
|---|---|---|---|---|
| Trunk: Euclidean tensors (Nov 24), Arithmetic tensor geometry, Adelic comparison | A product formula for tensors (AC Thm A.1) and transport for Hodge filtrations (AC Thm H.1). Every flagship result depends on these. | Two | No gap | ATG Thm 5.8 for d > 2 has one reader (not used downstream). The parts of AC §§E–G that Astra's checks do not name have one reader, with a round 9 adversarial pass and nine test scripts |
| Monodromy and algebraic relations among periods | Fixed line test, period orbit bound, orbit span descent | Two, plus five adversarial rounds by C | No gap | None |
| Extended Riemann hypothesis for Dedekind zeta functions | ERH for every number field, hence GRH for Dirichlet L-functions and RH | Two | No gap | Appendix A (primes in short intervals) has one reader |
| Schanuel's conjecture | trdeg Q(z, e^z) ≥ rank of z, over C | Two | No gap | None |
| Mumford–Tate for abelian varieties | MT for abelian varieties, 1-motives, finitely generated fields | Two | No gap | Period and integral-image corollaries have one reader |
| Odd zeta values | π, ζ(3), ζ(5), … algebraically independent; Hoffman basis | Two | No gap | None |
| Leopoldt and Gross–Kuz'min | Weak p-adic Schanuel for logarithms, Leopoldt, Gross–Kuz'min | Two (main theorems) | No gap | Part III applications have one reader |
| p-adic Schanuel | Full p-adic Schanuel on the disk, rank formula | One (three passes, and in round 9 an adversarial pass on every section) | No gap | Needs a second reader |
| Vojta and strong Bombieri–Lang | Effective truncated Vojta for bounded degree | Two on the obstruction; C adversarial pass on every section in round 9 | No gap | Appendix A (explicit tower) has one reader |
| abc | Effective abc with c ≤ max{tow₆(10^15 N), rad(abc)^(1+ε)}; least multiplier computable | Two on the obstruction; C adversarial pass on every section in round 9 | No gap | Explicit-threshold route has one reader. The Lean statement is sharper than the paper (see below). |
| Effective Zilber–Pink for mixed Shimura varieties | Recursive bound on degrees of optimal subvarieties; listing over Q̄ | Two on counting and listing; C adversarial pass on every section of `thm:period` in round 9 | No gap | Comparison theorem `thm:period` has one reader |

**The one mismatch.** The EffectiveABC Lean statement needs log c ≥ 2^((2^(s^50))^3), three exponentials, while the papers prove five. The Lean proof gets there by a single-point nonvanishing lemma that appears in no released paper; it cites an unreleased paper. We read the route, scanned its import closure (no sorry or axioms), and in round 9 rebuilt both new pieces on paper: the lemma ([B0-line-proof](nodes/B0-line-proof.md)) and the one-target assembly that uses it ([B0-assembly](nodes/B0-assembly.md)). Neither has a gap. It is certified only if the Lean build succeeds, which we have not run. See `nodes/B0.md`.

**Where to look next.** `PROOF_MAP.md` has the node table, the reader counts and the weakest-link audit. `HUNT.md` has every adversarial test, with an index at the top. `HANDOFF_ASTRA.md` has Astra's ranked queue.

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
| `LITERATURE.md` | Literature cross-check: what each flagship claim implies, checked against known theorems and counterexamples | Claude |
| `HANDOFF_ASTRA.md` | Ranked queue for Astra's next session, paste-ready | Claude |
| `MORNING_SUMMARY.md` | Short state of play for Jimmy, verdict first | Claude |
| `tools/` | 208 self-written test scripts (exact and numeric checks of constants and finite lemmas, the citation resolver, the Lean scanners); [tools/README.md](tools/README.md) lists each with its last result | Claude |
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
