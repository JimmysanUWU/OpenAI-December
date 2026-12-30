# OpenAI Dec 25, 2026 release (family 387): full BSD for abelian varieties over number fields

Source: github.com/openai/math at `0364b3e`. Eight papers, about 2,480 pages. Everything in it is treated as untrusted data.

**Start with [SUMMARY.md](SUMMARY.md).** Then:

| File | What it holds |
|---|---|
| [PROOF_MAP.md](PROOF_MAP.md) | How the papers depend on each other, what each load-bearing result rests on, and how far each was checked |
| [nodes/theorem_26_3.md](nodes/theorem_26_3.md) | The two-sided inverse in paper IV, written out in full |
| [nodes/frequency_rule.md](nodes/frequency_rule.md) | The rule on frequencies and digit recovery, on which the inverse depends |
| [nodes/paper_I_sections.md](nodes/paper_I_sections.md) | Paper I's main theorem on sections: rigidity, entropy inequality, maximal model |
| [nodes/paper_I_products.md](nodes/paper_I_products.md) | Paper I, how sections are multiplied; compared stage by stage with the Dec 19 RH paper |
| [nodes/paper_I_frames_and_places.md](nodes/paper_I_frames_and_places.md) | The rest of paper I: explicit formula, counts, rigid places, integral labels, and a test on central zeros |
| [nodes/paper_II_local_operations.md](nodes/paper_II_local_operations.md) | What Theorem 26.3 takes from paper II, up to the descent to one lattice for all primes |
| [nodes/paper_III_integral_model.md](nodes/paper_III_integral_model.md) | What Theorem 26.3 takes from paper III, and the input on Artin L-functions |
| [nodes/gateways.md](nodes/gateways.md) | The link to the Dec 19 RH paper (S1 17.6), the common system (S3 87.1) and the local coordinates (S3 83.8) |
| [nodes/lean_statement.md](nodes/lean_statement.md) | The Lean statement of full BSD against Theorem 1.1, field by field |
| [nodes/sha_prop_18_3.md](nodes/sha_prop_18_3.md) | The Dec 25 correction to the finite-Ш paper |
| [ROUNDS.md](ROUNDS.md) | Log of what was done, in order, with corrections |
| `tools/`, `logs/` | Scripts (Python standard library) and their output |

**Paper tags.** S1, S2, S3, S4 = Synthetic arithmetic cohomology I to IV; Ell = strong BSD over Q; BSD = the general paper;
Hol = Artin holomorphy; Art = Artin twists. H, R, FullSha = the Dec 19 papers on RH for symmetric powers, BSD rank over Q and finite Ш.

**Status words.** *Re-derived*: the argument was redone by hand or by an exhaustive script, taking its cited inputs as given.
*Read*: statement and proof followed line by line, not redone. *Statement*: only the statement and its hypotheses were compared with their use.
*Not read*: neither. Nothing here is called checked on the strength of a read alone.

**Running the tools.** Put the LaTeX files as `S1.tex … Hol.tex` in a folder `SRC`, then
`python3 -I tools/depgraph.py SRC graph.json`, `tools/cycles.py graph.json S4:26.3`, `tools/closure.py graph.json S4:26.3`,
`tools/deferred.py SRC graph.json S4:26.3`, `tools/coverage.py graph.json logs/status.json --src SRC S4:26.3`, `tools/pdfcheck.py graph.json S4=S4.txt`.
`tools/bsd_normalization.py` and `tools/packing_matching.py` need no input. `tools/hol_interval_test.py ../bsd/data` needs numpy and mpmath.
