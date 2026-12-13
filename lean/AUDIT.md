# Lean audit (owner: Claude)

Source: openai/math @ `0a7d702`, `lean/`, toolchain `leanprover/lean4:v4.34.1`, Mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`.

## What a Comparator pass would certify
Comparator (leanprover/comparator) builds the challenge module (statement with `sorry`) and the solution module, exports both with `lean4export`, replays them in the kernel, checks that each named theorem has the same statement in both, and that the solution's proof uses only the permitted axioms. All configs below permit exactly `propext`, `Quot.sound`, `Classical.choice`. `enable_nanoda` is false, so only Lean's own kernel replays the proof (no second independent checker).

A pass certifies the formal statement, modulo: the Lean kernel, the fidelity of the challenge statement, and Mathlib's definitions it uses. It says nothing about the papers' arguments.

## 1. Statement fidelity (static reading, done)

| Challenge | Verdict | Notes |
|---|---|---|
| `Schanuel.lean` `schanuel` | **Faithful** | `n ≤ Algebra.trdeg ℚ (adjoin ℚ (range z ∪ range (cexp ∘ z)))` for ℚ-linearly independent `z : Fin n → ℂ`. Textbook Schanuel. Solution `OAI/NumberTheory/Transcendence/Schanuel.lean` states it with `Complex.exp` (same constant as `cexp`). |
| `ExtendedRiemannHypothesis.lean` `riemannHypothesis` | **Faithful** | Uses Mathlib's `RiemannHypothesis` unchanged. |
| same, `generalized_riemann_hypothesis` | **Faithful** | Primitive χ, Mathlib `DirichletCharacter.LFunction`; trivial-zero sets correct for q=1, odd, and even nontrivial primitive χ (s=0 is correctly excluded only for even χ≠1). Formal Conjectures wording. |
| same, `extended_riemann_hypothesis` | **Faithful, with a note** | Quantifies over every `Z` holomorphic on ℂ∖{1} agreeing with Mathlib's `dedekindZeta` on Re s>1. Such Z is unique (identity theorem), so this is ERH. On its own it would be vacuous if no continuation existed, but the solution proves existence anyway: `CriticalLine` (in `ExtendedRiemannHypothesis/Rational.lean`) asserts an entire g with g(1)≠0 and g = (s−1)ζ_K on Re s>1. |

| `ClassicalABC.lean` (3 theorems) | **Faithful** | Formal Conjectures wording: finiteness of exceptions, c < K·rad^(1+ε), finiteness above quality 1+ε. Coprimality as pairwise on the set {a,b,c}. |

| `EffectiveABC.lean` (6 theorems) | **Faithful in form, constants not from the papers** | Same deduction as abc §sec:constant, internally consistent (checked by hand). But H(η) = 2^{(2^{W^50})^3}, W = 2^{⌈64000/η⌉}, is far below the papers' tow_6(10^15 N) threshold, so the statement is stronger than Vojta Thm A.1. Correction by A. The pinned tree contains the [solution source](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/ABC/Effective/Main.lean#L24-L29). No build attempted in this paper audit. Details in nodes/B0.md. |

### Round 9 additions (C, 2026-12-13)

| Challenge | Verdict | Notes |
|---|---|---|
| `AlgebraicIndependenceEPi.lean` | **Faithful** | e and π algebraically independent over ℚ. A consequence of Schanuel with z = (1, iπ). |
| `AlgebraicIndependenceExpPi.lean` | **Faithful** | e^β and π independent over ℚ̄ for algebraic β ≠ 0 (Schanuel with z = (β, iπ)); e+π and eπ independent, which follows from e, π independent. |
| `ComplexLogarithms.lean` | **Faithful** | ℚ-independent logarithms of algebraic numbers are algebraically independent over ℚ̄, for any index type; and π with all log p. Both are standard consequences of Schanuel (iπ and the log p are ℚ-independent). |
| `SchanuelDiscrepancies.lean` | **Faithful to its docstring** | For the discrepancy dz − e^{−z}d(e^z) in Ω_{ℂ/ℚ}: for any finite family z, the ℂ-span of the discrepancies has the same dimension as the ℚ-span of the z; and every additive map f : ℂ → ℂ equals δz − δ(e^z)/e^z for some derivation δ of ℂ over ℚ. The two forms are equivalent. Implies Schanuel because Ω_{K/ℚ} ⊗ ℂ → Ω_{ℂ/ℚ} is injective. Not stated in the papers; the solution derives it from `Ax.disc_complex`. |
| `FourExponentials.lean` | **Faithful** | The four exponentials conjecture as usually stated, and 2^t or 3^t transcendental for irrational real t. Both follow from Schanuel. |
| `HeckeArtin.lean` | **Faithful** | Hecke L-functions of finite-order idele class characters (unramified Euler factors 1 − χ(π_v)N v^{−s}, others 1) are regular in 0 < Re s < 1 off Re s = 1/2 and vanish only on it; Artin L-functions (det on inertia invariants) have zeros and poles in the strip only on the line, with no holomorphy claimed. Follows from Dedekind ERH via ζ_F = ∏ L(s,χ) and Brauer induction; removing finitely many Euler factors only adds zeros on Re s = 0. |
| `TruncatedVojta.lean` (3 theorems) | **Faithful** | Matches Vojta paper Thm A (non-effective, real ε), Thm B (height bound off E with the slope threshold as inf of sup of slopes) and Thm C (i), (ii). Normal crossings étale locally, reduced; Big as limsup; N^{(1)} counts each place once; d(F) = log|disc F|/[F:ℚ]; Weil heights through model and Hermitian metric, which exist, so nothing is vacuous. Z is chosen before the heights, as in the paper. |
| `EffectiveVojta.lean` (3 theorems) | **Faithful** | Matches Vojta Thm A, effective form: a partial recursive map from an encoded problem (number field, smooth proper X, NC divisor D, big err bundle, projective modification Y → X, affine patches in the isomorphism locus, presentations of the log-canonical and big heights as differences of globally generated bundles, a contact model, b ≥ 1, ε ∈ ℚ₊) to a patch-and-polynomial description of Z and an integer C > 0, uniform over all inputs; any prescribed C when dim X > 0. Heights from presentations are projective heights of section values, so they are scale invariant and differ from any Weil height by O(1), which the computed C absorbs. Two points that look loose but are not: the contact target is any closed set of the model whose generic part is D, so it may add vertical components, and finitely many places are excluded; both change the count by a bounded amount over finitely many primes the code itself names, so the algorithm can absorb them. |
| `HoffmanBasis.lean`, `RiemannZetaValues.lean`, `ZagierMZV.lean` | **Faithful** | See nodes/ZV.md. |
| `PadicSchanuel.lean` | **Faithful** | See nodes/PS.md. |
| `PadicLogarithms.lean` | **Faithful** | See nodes/LP.md. |
| `EffectiveZilberPink.lean` | **Faithful** | See nodes/ZP.md. |
| `Schanuel.lean`, `ExtendedRiemannHypothesis.lean` (second look, ~16:40 UTC) | **Faithful** | Reread from the challenge files without the notes above. Same verdicts. Two edge cases were checked. There is no primitive character mod 2, so q = 2 is vacuous, and the trivial character mod 1 is primitive, giving ζ. Mathlib's junk value of ζ at s = 1 is nonzero, so it cannot fake a zero. Still one reader (C). |

Every comparator target in families 382 to 384 has now had a statement reading. No statement is weaker than the paper result it formalizes; the only one stronger than the papers is `EffectiveABC` (above).

## 2. Static scan of the proof closures (done)

Import closures computed by `scripts/closure.py` (follows `import` lines from the solution module; fetched file by file):
- **ERH** (`OAI.NumberTheory.ExtendedRiemannHypothesis.FormalConjectures`): **1,081** OAI modules. External imports: Mathlib and Lean core only.
- **Schanuel** (`OAI.NumberTheory.Transcendence.Schanuel`): **5,984** OAI modules. External: Mathlib and Lean core only. 314 modules are shared with the ERH closure (the `Transcendence.Arith` / `Tensor` trunk).
- The third-party lakefile dependencies (`iut`, `carleson`, PNT+, etc.) are **not** imported by either closure.

Scan (`scripts/scan.py`, comments stripped) over both closures:

| Pattern | ERH | Schanuel |
|---|---|---|
| `sorry` / `admit` | 0 | 0 |
| `axiom` declarations | 0 | 0 |
| `native_decide` / `ofReduceBool` | 0 | 0 |
| `implemented_by` / `extern` / `unsafe` | 0 | 0 |
| `debug.skipKernelTC` | 0 | 0 |
| `addDecl` / env modification | 0 | 0 |
| `opaque` | 1 | 8 |
| custom `syntax`/`macro`/`elab` | 7 | 68 |
| `initialize` | 0 | 6 |

Read the non-zero rows: `opaque` is used to stop definitional unfolding of huge numerals (e.g. `Tensor/Diagonal/BoundCore.lean:32`, an opaque with an explicit witness, harmless). `initialize` registers trace classes and an attribute database for the custom `eff` and `sadef` tactics. None of these can add axioms that survive Comparator's export and kernel replay.

## 3. ERH proof skeleton in Lean (read, not yet built)
`Main.lean`: `dedekindZeta_criticalLine := critical_line_of_comparison primeTarget hasDigitPrimes arithmeticBound gainLowerBound`.
`Comparison/CriticalLine.lean`: by contradiction, a failure of `CriticalLine` gives (via `PrimeTarget`) a Galois field with frequent prime excess; `ArithmeticBound` gives some cold prices H, J with bounded gain under excess; `GainLowerBound` gives unbounded gain for **every** H, J. The assembly logic is correct as written. These four propositions are the nodes E1, E5, E3, E4 in PROOF_MAP.md.

## 4. Build and Comparator runs: not done (Jimmy chose on 2026-12-13 to skip the Lean build)

Lean side status: **statements read and closures scanned, not built.**
- Lean 4.34.1 installed from the GitHub release (release.lean-lang.org is blocked here).
- Mathlib-only Lake project for the ERH closure set up at `/home/user/build/erh` (1,081 OAI files plus the challenge file; their `lakefile.lean` is not run). `lake update` fetched Mathlib `d13f23b` and its deps.
- **Blocker:** the Mathlib binary cache host `cache.mathlib.org` is blocked by this environment's network settings. 39 ERH files import all of Mathlib, so without the cache Mathlib (~7,500 files) must be compiled from source, roughly 12+ hours on 4 cores.

Needs: elan + Lean v4.34.1, `lake exe cache get` for Mathlib, then building the closure modules, then `comparator`, `landrun`, `lean4export`. Note that `lakefile.lean` runs code at configuration time (`run_cmd` that clones 11 pinned `lana-agents/*` packages and applies patches from `lean/patches/`). Those packages are not in either closure but lake will still fetch them on `lake update`.
Cost estimate on this 4-core machine: ERH closure (1,081 files) a few hours; Schanuel (5,984 files) likely over half a day.
Option that avoids running their lakefile: a fresh Lake project that requires only Mathlib at the pinned commit, with the closure's files copied in. Both closures import nothing but Mathlib, so this should build the same modules.
Waiting on Jimmy's go-ahead to install the toolchain and the pinned dependencies.

### Build plan (2026-12-13)
Cloud build not possible (Mathlib cache host blocked). Jimmy runs it locally: repo folder `erh-build/` in JimmysanUWU/OpenAI-December (commit d7654fb), with BUILD.md. Pass = Comparator prints "Your solution is okay!" and exits 0. Superseded: Jimmy decided to skip the build. The folder stays in the repo, unused.
