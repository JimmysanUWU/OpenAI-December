# Family 386 proof map (OpenAI release of 19 Dec 2026)

Short names: **BSD** = "On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q" (896 pp),
**RH** = "The Riemann hypothesis for elliptic curves over Q and their symmetric powers" (988 pp; cited as [I]),
**Sha** = "Finiteness of Tate–Shafarevich groups of abelian varieties over number fields" (606 pp; [II]),
**Tate** = "The Tate conjecture for divisors in positive characteristic" (79 pp).
Trunk names as in `../PROOF_MAP.md` and `../dec14/PROOF_MAP.md`: ATG, AC, ERH, ET (Nov 24 Euclidean geometry),
HC (Nov 24 circuit lower bounds), Prices = SA (Dec 14 simultaneous adelic comparison).

## What is claimed
- BSD Thm 1.1: rank E(Q) = ord_{s=1} L(E,s) for every E/Q (Clay "weak BSD"). Leading coefficient NOT determined
  except Selmer corank 0/1 (October LowBSD/Selmer0 papers).
- RH Thms 1.1, 1.3: all zeros of Λ(Sym^m E, s) on Re s = (m+1)/2 for every m ≥ 1.
- Sha Thm 1.1: Ш(A/k) finite for every abelian variety over every number field.
- Tate: Tate conjecture for divisors over finitely generated fields of char p; full BSD + finite Ш over global function fields.

## Dependency tree (citation counts from tools/imports.py, tools/hlcites.py)
```
BSD Thm 1.1 = Thm 1.2 (points ⇒ vanishing) + Thm 15.2 (vanishing ⇒ points)
 ├─ Ch. 2 reduction: mean score → r_an            uses RH Thm 12.3, Cor 12.5, Lemma 11.13 (classical given RH)
 ├─ Thm 2.8 uniform score ≥ r_alg (Chs. 3–7)       uses RH Thm 10.19, Cor 10.20, Thm 5.62 (216 cites to RH in all)
 │                                                 uses Sha §§7.3, 7.5, 16, 17 (260 cites)
 ├─ Chs. 8–15 points from vanishing                uses RH Thm 1.10, Thm 11.4; Sha §§13–18
 └─ ATG Thm 5.8 (1 cite), ERH Thm 1.1 (1 cite)
RH (m = 1 and all m)
 ├─ Thm 11.17 ⇐ Lemma 11.15 (|B| ≤ C, two short intervals) ⇐ Lemma 11.9 (11.4) + Lemma 11.11 + energy ≥ 0
 │     ⇐ Thm 9.1 (Frobenius phase h_p, crossing rule (9.2))  ← the arithmetic heart; no outside reader
 │     ⇐ Thm 10.19 (translation of cuts, transposition of kernels: global symmetry ⇒ energy ≥ 0)
 ├─ Lemma 11.13 (11.8): scalar bound ⇐ RH for ζ = ERH Thm 1.1 (Lean-checked by Sutherland, Dec 12 family)
 ├─ ERH internals: Lemmas 4.3, 6.1, 7.6, 11.1, 16.3–16.8, 19.3; Thms 7.8, 7.12, 8.2 (35 cites)
 ├─ AC appendices A, B, D (38 cites; reviewed in rounds 1–165)
 ├─ Prices/SA Thm 10.6, Cor 15.21, Thm 15.5, §§11.1, 15.3, 15.6 (21 cites; core §§B–N read only in dec14)
 ├─ ATG Thms 5.8, B.1, §§3, 5 (17 cites; trunk, checked) ; ET Thm 4.1, Props 3.3, 5.2 (13) ; HC (3)
 └─ outside: modularity (BCDT), Newton–Thorne symmetric power transfer, Harron–Lei (CM), Suzuki explicit formula
Sha ⇐ RH (lattice estimates), ERH, ATG
Tate ⇐ ATG (+ external arXiv 2611.38525, H. Zhou, cited once)
```

## Node status
| Node | Status | Where |
|---|---|---|
| Release scope and claims | read | round 1 |
| Cross-references into OpenAI papers | 255 numbered refs resolve to the right statement kind and number (2 false alarms: an equation tag, a bib-window slip) | round 2 |
| Lean Comparator statement, weak BSD | faithful: Mathlib `WeierstrassCurve.LSeries` (minimal model, split/nonsplit/additive local factors), any meromorphic continuation, `meromorphicOrderAt = finrank ℤ E(Q)` | round 3 |
| Lean Comparator statement, Ш (E/Q and AV/k) | faithful: kernel into H¹(G_v, E(K̄)) equals kernel into H¹(G_v, E(K̄_v)) (proof in ROUNDS r3) ; AbVar = proper geometrically integral group scheme | round 3 |
| Lean closure (static) | 14,694 files / 2.09M lines for weak BSD; no sorry, axiom, extern, implemented_by, native_decide, unsafe, kernel-skip; 31 `opaque` defs (harmless, Comparator checks axioms); formal modularity over Q inside (RankCircuits) | round 3 |
| RH Cor 1.4 (weighted prime sum → r_an, with linear constant) | numerically confirmed ranks 0–4 to ±0.01 at x = 16 | round 4 |
| BSD Ch. 2 (mean of score → r_an) | rebuilt by hand: Lemmas 2.10, 2.13, Prop 2.16 constants, (2.9) sign and normalization, final limit | round 5 |
| RH Lemma 11.13 (11.9) far-apart rectangles ≈ r|I||J| | numerically confirmed ranks 0–3, separations 6–13; Sato–Tate random control fails (shows the bound is not automatic) | round 5 |
| RH Thm 11.17 deduction from (11.12) | rebuilt (Laplace transform, sinh zeros imaginary) | round 6 |
| RH Prop 9.23 (h = π/√p, graph of π^j) | read, classical, no gap | round 7 |
| RH Lemma 9.21 length bookkeeping, Prop 9.46 area inequality (9.43) | rebuilt; toy and random checks pass | round 7 |
| RH Thm 10.19(iii) energy ≥ 0 from (10.44) | formal step checked; positivity traced to semistability + Lemma 10.23 + (10.7) | round 8 |
| RH (10.7)/Prop 9.43, crossing rule (9.2)/(6.4), Thms 5.62, 6.66, 8.2 (existence of the system) | NOT rebuilt; now the narrowest point | open |
| RH Prop 9.43 / Lemma 6.55(2) shape | matches classical Hermite interpolation (confluent Vandermonde) exactly | round 9 |
| BSD Prop 3.1 ⇒ Thm 2.8 deduction and Section 3.1.1 weights | rebuilt, scripted | round 10 |
| BSD Ch. 15 point packets (Def 15.3) | classical, correct | round 11 |
| BSD Thms 3.85, 4.16, 6.8, Lemma 7.13 (the row and column estimates), Thm 15.1 core | NOT rebuilt | open |
| Sha paper | outline only | open |
| Tate paper | not read | open |
