# ZP: Effective Zilber–Pink for mixed Shimura varieties

- **Paper / location:** Effective Zilber–Pink preprint (openai/math, `build/main.tex`, 13307 lines), `thm:main`, `thm:list`.
- **Lean counterpart:** `ComparatorChallenges/EffectiveZilberPink.lean` (to check).
- **Tag:** NEW
- **Owner:** C. **Status:** **in progress:C**. First pass under way.

## Exact statement
- `thm:main`: S complex mixed Shimura variety with a fixed locally closed projective embedding. There is a recursive F_S such that for every irreducible locally closed complex Y ⊆ S with deg Y ≤ d, Σ_{Z∈Opt(Y)} deg Z ≤ F_S(d). (Opt = Habegger–Pila optimal subvarieties; defect δ = dim S_Z − dim Z; degrees of projective closures.)
- `thm:list`: S connected at congruence level with a Q̄-embedding on its canonical model; for X ⊆ S locally closed given by a Boolean combination of equations over a number field, one can list all complex optima, their defects and special closures.
- Both procedures take as fixed input a finite record of canonical periods on a smooth level cover (Section `sec:record`, `prop:canonical-record`).

## Uses
- [T01] Arithmetic tensor geometry, [T02] Adelic comparison, [T03] Monodromy (extended in §§guide–J to nonconstant adjoint coefficients and a moving algebraic locus).
- Pink's definitions; Habegger–Pila Def 2.5; Barroero–Dill Prop 8.2 (optimal ⇒ weakly optimal).

## Check log
