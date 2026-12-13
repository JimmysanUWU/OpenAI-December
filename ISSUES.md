# Issues log

One entry per suspected gap. Never delete; mark resolved with the reason.

| # | Node | Paper line / Lean decl | Severity (fatal / local / exposition) | Raised by | Status |
|---|---|---|---|---|---|
| E1-a | E1 | ERH main.tex L1787, L1794, L1810 (a:residue) | exposition | C | Resolved by A. All three coefficients are conjugated in the pinned TeX. No source correction needed. See [E1](nodes/E1.md#second-reader). |
| P-M4 | M4 (feeds S2) | Monodromy paper `cor:fixedline` (Cor 7.2); used in Schanuel Prop 3.2 | priority watch, not a gap | C | Tracked. Highest-risk node in the Schanuel chain: Schanuel Prop 3.2 (all endpoints algebraic) reduces to Cor 7.2 in one line, and on its own it would give algebraic independence of logarithms of algebraic numbers. Both readers should check Cor 7.2 and its hypotheses against the system A_d of Schanuel §3.3 first. See [S2](nodes/S2.md). Update (C): Cor 7.2 ⇐ Prop 7.1 ⇐ (5.1)-(5.3) is checked bookkeeping; the weight is on Thm 5.5 (M1, Galois invariance of sizes at conjugate embeddings), the uniform η₀(β₊) of Thm 5.2, and AC Thm H.1 (T3). Update (A) — Both readers checked the application to A_d. Presentation, integral row and spanning after extension pass. See [S2](nodes/S2.md#second-reader) and [M4](nodes/M4.md). The application question is resolved. The upstream watch remains open on M1 and its flag and AC inputs. Update (A) — M1 through §14 now has two readings. No failure found under its stated selection and AC hypotheses. |
