# Proof map: family 385 (Beal, Erdős–Mollin–Walsh, two height papers)

Short names: **Beal** (45 pp), **Height** = "Absolute spectral height inequalities on the projective line" (207 pp), **Prices** = "Simultaneous adelic comparison and ATG" (162 pp), **Windows** = EMW, "Erdős–Mollin–Walsh conjecture and gaps in powerful progressions" (187 pp). **AC** and **ERH** are the Dec 11–12 trunk papers reviewed in `../` (rounds 1–165, no gap found).

## Dependency graph (load-bearing citations only)

```
AC Thm A.1 (trunk, Dec 12)                      ERH §4.3 (motivation only)
   │
   ▼
Prices Thm A.3  (one comparison law over Q̄; compactness + Prokhorov, rebuilt round 6)
   │   + Prices §§A–N (taps, probes, windows, Witt jets; Thm I.1 window rules, Thm N.1 jet windows)
   ├──────────────────────────────┐
   ▼                              ▼
Windows Thm F:PF (product formula)    Height Thm 2.1 (absolute spectral height inequality)
   │                              │      cites Windows 139 times (A_inf facts, jets, F:PF) and Prices 152 times
   ▼                              ▼
Windows Thm A:spectral            Height Thm 3.3 (W-stability)   Height Lemmas 2.2 (pivots), 2.4 (isolated layers)
   │                              │                                 │
   ▼                              └──────────────┬──────────────────┘
Windows Thm A:progression / A:cut                ▼
 (n s³ < 2^112.15, < 2^127.35)             Beal (4.4): one comparison per cover D, X
   │                                             │
   ▼                                             ▼
Windows §16 lattice search to 2^114, 3·2^126     Beal Thms 1.2, 1.3 → Beal §2 reduction → Beal's conjecture, FLT corollary
   │
   ▼
Erdős–Mollin–Walsh (no three consecutive powerful numbers), step-two analogue
```

Height also cites AC Thm A.1 directly; ERH is cited for motivation and "see also" only.

Link tables: these papers cite each other through hard-coded (label, kind, number) tables. All 323 entries were recomputed from the target sources and PDFs and are correct (round 5).

## What each node rests on, and how it was checked

| Node | Status here | How |
|---|---|---|
| Beal §2 (reduction, Lemma 2.1 search, descents, p ≥ 7) | rebuilt | own C search, 33 scripted checks (round 1) |
| Beal §3 (covers, Lemma 3.2 mean height) | rebuilt | exact PARI test on 39 fibres, controls (round 2) |
| Beal §4–6 (local lifts, gains, assembly, Thm 1.2/1.3 constants) | rebuilt | ~140 scripted checks, Lemmas 4.1–4.2 reproved (rounds 2–3) |
| Beal Thm 1.2 finite range | rebuilt | own C++ search reproduces paper's ranges exactly; extended runs (round 6) |
| Height Thm 3.3 from Thm 2.1 | rebuilt | derivation redone, Lemma 3.2 both directions (round 4) |
| Height Lemma 2.4 (isolated layers) | rebuilt | reproved from kernel bases (round 3) |
| Height Lemma 2.2 (pivots, order independence) | read | swap formula (E1swap) and exchange argument reread (round 6) |
| **Height Thm 2.1** | **read + tested** | positivity corollary (3.6) tested on 220,000 intervals and 48-cell profiles; agrees with Lean's gain integrand (round 4). Not rebuilt. |
| Prices Thm A.3 (passage to Q̄) | rebuilt | compactness, Prokhorov, closed-support domination, rescaling all checked (round 6) |
| **Prices §§B–N, Windows F:PF and A:spectral** | **read only** | the theoretical core of the new family; not rebuilt overnight |
| Windows §15 constants, A:cut exponents | rebuilt | 41 checks (round 5) |
| Windows §16 search | rebuilt independently | own lattice search from the text matches brute force to 2^56 and the paper's tables to 2^64/2^80 (round 5–6) |
| Windows tables (46 + 15 pairs, witnesses) | rebuilt | own enumeration to 10¹⁷ + row recheck (round 5) |

## Where the Lean proof differs

The kernel-checked Lean proof of Beal (Sutherland, all checks pass) does **not** go through Height Thm 2.1. It proves a degree-dependent spectral inequality (graph metric of the point's conjugates, extra term log(n·|R|/2)), gets weaker bounds (2^74, 2^112, 2^191, 2^206) and closes the gaps with formalized descents (`Edwards.exclude345`, `Mordell.exclude34`, `Klein.finite347`, `exclude33k`). So:

- **Beal's conjecture as a Lean theorem** rests on Lean, Mathlib and the statement's faithfulness (checked, round 1), not on any of these four papers.
- **The papers' route** (degree-free Height Thm 2.1, Prices, Windows' product formula) has no formal check. Its single points of failure are Height Thm 2.1 and Prices' core sections.
- No Lean exists for Windows (EMW) or the two height papers.
