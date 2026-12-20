# Family 386 (OpenAI, 19 Dec 2026): the BSD rank conjecture, RH for symmetric powers, finite Ш, Tate for divisors

Review by Claude, 20 Dec 2026 (overnight pass, rounds 1–214; dependency audit and guides from round 215). Source: github.com/openai/math at 25d68c071 (untrusted data).

**Start here.** New to the release? Read `guides/README.md` first: it links a reading path through the three
papers (`guides/READING_PATH.md`), a glossary and a table of the load-bearing results. Then `SUMMARY.md`.

- `SUMMARY.md`: the short verdict and odds.
- `DEPENDENCIES.md`: what each paper uses from the others, and which chapters were and were not checked (round 215).
- `PROOF_MAP.md`: one pathway from the Lean rank statement down to the trunk, with each node's status and reader count.
- `ASTRA_QUEUE.md`: ranked list of the hardest load-bearing items still needing a second reader or a rebuild.
- `ROUNDS.md`: round-by-round log of checks and of review decisions taken overnight.
- `tools/`: scripts; each prints PASS/FAIL lines. PARI scripts need `pip install cypari2`.
- `logs/`: output of the scripts as run.

Short names: **BSD** (896 pp), **RH** (symmetric powers, 988 pp, cited [I]), **Sha** (606 pp, [II]), **Tate** (79 pp).
Trunk names as in `../PROOF_MAP.md` and `../dec14/PROOF_MAP.md`.
- `METHODS.md`: how the proofs work, in plain terms (distillation).
