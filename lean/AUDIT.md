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

To do: `HoffmanBasis`, `PadicSchanuel`, `TruncatedVojta`.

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
