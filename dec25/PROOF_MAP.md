# Proof map

Counts come from `tools/depgraph.py` (citations read from the LaTeX), `tools/cycles.py` (citations made inside proof environments) and `tools/deferred.py`
(also proofs that stand in running text). Statement numbers were compared with the PDFs: 2,487 of 2,493 numbered statements in the eight papers match
(`logs/pdfcheck.txt`), and the six misses are layout effects as far as seen.

## Shape of the argument

```
Dec 11–12 trunk ─┬─ Dec 19 H (RH, symmetric powers) ── S1 15.12, 17.6, 38.2 …┐
                 └─ Dec 19 FullSha (Ш finite) ── S3 4.5, 5.3 ──┐          │
                                                               │   S1 ─ S2 ─ S3 (sections, comparison, periods)
                                                               │          │
 Ell (Q, elliptic) ──────────► S4 Thm 1.2: log(|L*|/B)/[K:Q] = δ(Ā)      S4 Thm 26.3: J(A) ≅ W^g at all places
                                        (δ additive, isogeny-invariant)   │
                                                               └────► S4 Thm 1.3: δ = 0 ◄── S2 7.10 (product formula)
                                                                          │
 BSD Thm 1.3 (Frobenius cancellation) ── sign ──────────────► BSD Thm 1.1: full BSD over K
```

## Size of what each result rests on

| Result | In proof environments | With proofs in running text | S1 | S2 | S3 | S4 | Ell | BSD | Hol | L-function of A, or Ш |
|---|---|---|---|---|---|---|---|---|---|---|
| S4 26.5 simultaneous approximation | 256 | 401 | 217 | 103 | 56 | 13 | 0 | 0 | 12 | none |
| **S4 26.3 arithmetic Lie coordinates** | 417 | **556** | 220 | 140 | 164 | 20 | 0 | 0 | 12 | **none** |
| S4 1.2 error is δ | 827 | 1,029 | 220 | 311 | 381 | 37 | 68 | 0 | 12 | FullSha Thm 1.1 at S3 4.5, 5.3; Kato's zeta elements |
| S4 1.3 δ = 0 | 933 | 1,066 | 221 | 311 | 384 | 39 | 75 | 24 | 12 | as 1.2, with H Thm 1.1 and R Thm 1.1 |
| BSD 1.1 full BSD | 938 | 1,071 | 221 | 311 | 384 | 41 | 75 | 27 | 12 | as above |

The per-paper columns are for the larger count. That count follows every citation in the rest of the section for the 34 results that have no proof environment, so it is an upper bound.
The first version of this page gave 399 for S4 26.3. It skipped those proofs, and credited a few proofs to the wrong statement.
Both counts come from explicit citations. See *Hidden inputs* below for what that misses.

## Cycles
Cycles under S4 26.3, all read, none a circular argument:
- **S3 24.2 → 24.7 → 24.3 → 24.2.** Part (4) of 24.2 uses 24.7 and 24.3. These use only part (2) of 24.2, which is proved first.
- **S1 53.1 → 56.1 → 53.1.** 53.1 comes first. The citation of 56.1 is an outlook at the end of its section.
- **Hol 6.4 ↔ 6.11.** 6.11 is one step of the proof of 6.4 and refers to 6.4 only for the shape of its estimates.

Further cycles under S4 1.2 and full BSD:
- **S3 64.5 ↔ 64.8.** 64.5 only announces that vanishing in Q itself needs 64.8.
- **S2 1.5, 1.6 and 23.4 with 29 others.** 1.5 and 1.6 are the introduction's statements and point to applications in S3 and S4; 23.4 mentions 52.9 as an outlook. Without these three citations there is no cycle.
- **Ell 16.3 with 17.2, 17.6, 17.8, 18.1, 1.7.** 16.3 has no proof environment. The citations seen are remarks after the result. *Not checked further.*
- **S1 2.9 ↔ 53.4.** Outside these closures. 2.9 states 53.1 in the introduction; 53.4 cites it for a length formula that 53.1 gives.
- **Art 7.2 → 7.11 → 7.9.** Outside these closures. Not looked at.

Forward citations: S4 3.1 cites BSD 1.2, 1.4 and §1.1 for continuation and nonvanishing. That part of BSD does not use Theorem 1.2 or 1.3 of S4.

## Hidden inputs
A citation graph cannot see a result used without a citation, or an assumption that sits in a definition or a standing convention. A second closure
of S4 26.3 followed the statements, definitions and section text as well (660 items and 117 sections), and the sections were searched for outside results. Found:

1. **S3 §2, standing convention.** "Throughout the arithmetic calculation let A/Q be an abelian variety of dimension g and rank r … The whole group is finite by [FullSha]." Proofs under 26.3 cite S3 §2 (from 3.1, 3.6, 7.2, 83.7).
   What they take from it is the Bloch extension, bounded lifts, maximal compact subgroups and Betti paths. That needs finite generation of A(Q), not finiteness of Ш. **Harmless, and not a circularity:** the Dec 19 theorem is independent of this paper in any case.
2. **S1 §5.1, standing input.** "We take [Hol, Theorem 1.1] as our input for all irreducible types": Artin holomorphy with the Riemann hypothesis for Artin L-functions. It is stated in the text, not cited in the proofs, so the first count missed it. **Theorem 26.3 rests on it fully.** It concerns Artin L-functions, never that of A.
3. **S3 87.1 → 86.4.** For elliptic samples of positive rank, 86.4 assumes full marks at one prime and a nonzero real period determinant. No point marks are placed on G in 26.3, so it does not enter.
4. **S3 83.8.** The definition of c_v uses only G over Q_v and one rational basis of Lie(G). It does not assume that the c_v come from one map.

All statements under 26.3 have since been read, and no further hidden use was seen. Details on 3 and 4 are in [nodes/gateways.md](nodes/gateways.md).

## Status of the load-bearing results

| Node | What it says | Status |
|---|---|---|
| S4 26.3, 27.2, 27.5, 28.2, 28.3, §29 | Arithmetic isomorphism with local Lie coordinates | re-derived given imports; [details](nodes/theorem_26_3.md) |
| S4 26.5, 31.2–31.8, 30.12 | Integral maps close to the coordinates at p and at infinity | re-derived given imports |
| S4 27.3 | Moving-leg estimate | bands, single ratio, frame change and retraction re-derived; transport of lattices read |
| S3 69.7–69.11, 70.7; S2 35.6, 35.9, 38.5 | Frequency rule, digit recovery, agreement of scalars across a contact | cores re-derived, rest read; [details](nodes/frequency_rule.md) |
| S4 30.6, 30.13, 30.17–30.19, 14.4 | Interpolation tables, bounded lifts | read |
| S4 §§1–5 | Theorem 1.2 and the reduction of 1.3 to 26.3 | read |
| S3 28.2, 28.3 | Packing idempotents into a unit | re-derived; its matching tested exhaustively (`tools/packing_matching.py`) |
| S3 28.5, 29.2, 30.7 | Packing at all places, filtered projectives, transport | read |
| S3 3.1, 3.4, 3.6, 82–84, 69.4, 69.5, 69.13, 70, 92 | Local lifts, division formula, visibility, extension of operations, λ_v | read; the sign in 3.6 redone |
| S3 5.2, 5.3 | Punctured volumes; where FullSha enters | read; the index at 2 for the norm-one circle redone |
| S2 2.4, 2.5, §§4, 5, 7, 8.11–8.14, 9.1–9.20 | Capacity, product formulas, rank from reduction, the lattice W | read |
| S1 9.7, 11.19, 11.21, 47.6; S2 27.4, 27.5 | Splitting by width, propagation constants, cost of a cut, grid detection | re-derived |
| S1 11.9–11.23, 5.6, 5.13, 47.9; S2 3.2, 8.4, 27.3, 35, 37.3, 43.5, 43.10, 55.3; S3 9.4, 11.7–11.15, 42.5 | Forest bound, explicit formula, lengths, windows, jets, legs | read; ranges of integrals and valuations redone |
| S3 87.1, 83.8 | One system for everything; the local coordinates | read; [details](nodes/gateways.md) |
| S3 24.2, 24.3, 24.7, 26.5, 26.6 | Lifting operations to integral ones; one model for all primes | read; the scaled inverse in 24.3 and the coprime-denominator step in 24.2(4) redone |
| S2 6.4, 25.9, 28.4, 47.4, 49.4, 50.3, 72.2 | Covolume, digits, gluing across seams, integral descent of a cutoff, inverting a long product, one lattice for all primes, continuity in the ramification quotient | re-derived given imports; [details](nodes/paper_II_local_operations.md) |
| everything else in S2 under 26.3 | | read; [details](nodes/paper_II_local_operations.md) |
| S3 18.3, 20.8, 34.4 | Integral vanishing, integral limit of projectors, dimension of a band | re-derived given imports; [details](nodes/paper_III_integral_model.md) |
| S3 21.3, 22, 27.3, 36.8, 37.9, 45.5, 52.2 | All words at once, cutoff intervals, time multipliers, division, recurrence, residues | read, key steps redone; [details](nodes/paper_III_integral_model.md) |
| Hol 1.1, §6 | Artin holomorphy with RH, and positive interpolation | read; rests on H §§3.4–3.6 |
| S1 50.4, 51.2, 52.6, 53.1 | Rigidity, entropy inequality, maximal model, one category of sections | re-derived given imports; [details](nodes/paper_I_sections.md) |
| S1 36.7, 37.11, 38.2, 38.8, 38.11, 44.1, 45.3, 47.4 | Tensor functionals, one Gaussian functional for all sections, products by restriction to a diagonal | re-derived given imports; [details](nodes/paper_I_products.md) |
| S1 37.6, 39.3, 40.1, 41, 48.4, 49.1 | Moment formula; algebra of sections with exact bounds and no nilpotents | read, estimates redone |
| S1 12, 13, 16, 18, 20, 26, 27.1, 32.13–32.15 | Frames, Riemann–Roch, detection at one place, energy = spectral form | key results re-derived, rest read; [details](nodes/paper_I_frames_and_places.md) |
| S1 5.7–5.10, 54.6, 54.12, 55.1, 55.4 | Lower bound at every Galois level, displacement densities, integral labels | re-derived given imports |
| everything else in S1 | | read |
| S1 15.12 | Extends H Thm 10.19 to finite Galois levels. A new proof on H's pattern, not a quotation | read |
| S1 17.6 | Second gateway to H. Redoes H §§6.29–6.40 for pencils | read; [details](nodes/gateways.md) |
| everything else in S3, S4 and Hol under 26.3 | | read |

29 statements of S1 under Theorem 26.3 cite H, eleven of them more than three times: 15.12 (49 citations), 17.6 (36), 38.2 (15), 48.8 (10), 19.6 (8), 39.3 (6), 15.15 and 22.8 (5 each), and 20.2, 27.4, 52.6 (4 each). The list is in `logs/h_citations.txt`.
The imports (H Thms 4.41, 5.29, 5.62, 10.19, Cor 10.20, Lemmas 5.24, 6.55, 6.85–6.135, Thm 6.66, Props 6.111, 9.46) have the status
given in `bsd/PROOF_MAP.md`. H Thm 10.19 is modelled there only in the split case.
