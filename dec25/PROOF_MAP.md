# Proof map

Counts come from `tools/depgraph.py` (citations read from the LaTeX) and `tools/cycles.py` (citations made inside proofs of numbered
statements). Statement numbers were compared with the PDFs: 2,461 of 2,479 numbered statements in the eight papers match
(`logs/pdfcheck.txt`); every miss in S1 to S3 is a layout effect as far as seen, and numbers in Hol after §2 may be off.

## Shape of the argument

```
Dec 11–12 trunk ─┬─ Dec 19 H (RH, symmetric powers) ── S1 15.12, S1 17.6 ─┐
                 └─ Dec 19 FullSha (Ш finite) ── S3 4.5, 5.3 ──┐          │
                                                               │   S1 ─ S2 ─ S3 (sections, comparison, periods)
                                                               │          │
 Ell (Q, elliptic) ──────────► S4 Thm 1.2: log(|L*|/B)/[K:Q] = δ(Ā)      S4 Thm 26.3: J(A) ≅ W^g at all places
                                        (δ additive, isogeny-invariant)   │
                                                               └────► S4 Thm 1.3: δ = 0 ◄── S2 7.10 (product formula)
                                                                          │
 BSD Thm 1.3 (Frobenius cancellation) ── sign ──────────────► BSD Thm 1.1: full BSD over K
```

## Size of what each result rests on (proof citations only)

| Result | Statements | S1 | S2 | S3 | S4 | Ell | BSD | Hol | L-value or Ш input |
|---|---|---|---|---|---|---|---|---|---|
| S4 26.5 simultaneous approximation | 246 | 81 | 97 | 50 | 13 | 0 | 0 | 5 | none |
| **S4 26.3 arithmetic Lie coordinates** | **399** | 85 | 139 | 150 | 20 | 0 | 0 | 5 | **none** |
| S4 1.2 error is δ | 776 | 86 | 261 | 355 | 6 | 62 | 0 | 6 | FullSha Thm 1.1 at S3 4.5, 5.3; Kato's zeta elements |
| S4 1.3 δ = 0 | 882 | 135 | 262 | 362 | 28 | 69 | 20 | 6 | as 1.2, with H Thm 1.1 and R Thm 1.1 |
| BSD 1.1 full BSD | 887 | 135 | 262 | 362 | 30 | 69 | 23 | 6 | as above |

## Cycles
Three among all proof citations, none a circular argument in this closure:
- **S3 64.5 ↔ 64.8.** 64.5 only announces that vanishing in Q itself needs 64.8.
- **S1 2.9 ↔ 53.4.** 2.9 is the introduction's statement of 53.1. The proof of 53.4 cites it for a length formula that 53.1 gives; 53.4 is not used for 53.1.
- **Art 7.2 → 7.11 → 7.9.** Outside this closure. Not looked at.

Forward citations: S4 3.1 cites BSD 1.2, 1.4 and §1.1 for continuation and nonvanishing. That part of BSD does not use Theorem 1.2 or 1.3 of S4.

## Status of the load-bearing results

| Node | What it says | Status |
|---|---|---|
| S4 26.3, 27.2, 27.5, 28.2, 28.3, §29 | Arithmetic isomorphism with local Lie coordinates | re-derived given imports; [details](nodes/theorem_26_3.md) |
| S4 26.5, 31.2–31.8, 30.12 | Integral maps close to the coordinates at p and at infinity | re-derived given imports |
| S4 27.3 | Moving-leg estimate | interval arithmetic re-derived, rest read |
| S4 30.6, 30.13, 30.17–30.19, 14.4 | Interpolation tables, bounded lifts | read |
| S4 §§1–5 | Theorem 1.2 and the reduction of 1.3 to 26.3 | read |
| S3 28.2, 28.3 | Packing idempotents into a unit | re-derived; its matching tested exhaustively (`tools/packing_matching.py`) |
| S3 28.5, 29.2, 30.7 | Packing at all places, filtered projectives, transport | read |
| S3 3.1, 3.4, 3.6, 82–84, 69.5, 70, 92 | Local lifts, division formula, visibility, digit recovery, λ_v | read; constants of 70.4–70.7 and the sign in 3.6 redone |
| S3 5.2, 5.3 | Punctured volumes; where FullSha enters | read; the index at 2 for the norm-one circle redone |
| S2 2.4, 2.5, §§4, 5, 7, 8.11–8.14, 9.1–9.20 | Capacity, product formulas, rank from reduction, the lattice W | read |
| S2 25.11, 39.2, 47.3, 8.3, 8.4; S3 24.2, 26.5, 27.3, 87.1; S1 47.4, 47.6, 53.1, 54.6, 54.13 | Supports, matching, integral operations | statement |
| S1 15.12 | Extends H Thm 10.19 to finite Galois levels. A new proof on H's pattern, not a quotation | read |
| S1 17.6 | Second gateway to H (§§6.9–6.40) | not read |
| everything else in the closure | | not read; ranked in `logs/coverage.txt` |

The Dec 19 imports at S1 15.12 and 17.6 (H Thm 10.19, Cor 10.20, Lemmas 5.24, 6.55, 6.85–6.135, Thm 6.66, Props 6.111, 9.46) have the status
given in `bsd/PROOF_MAP.md`. H Thm 10.19 is modelled there only in the split case.
