# Distillation: broader structures (secondary to verification)

Each entry names the nodes it summarizes. Mark an entry "(unverified)" until its nodes are checked.

## Structures at a glance (C, round 8)

The release rests on five ideas. Each row says which entries below describe it, which nodes verify it, and how many readers checked it.

| Idea | Entries | Where it is verified | Readers |
|---|---|---|---|
| A product formula for tensors: local measurements bounded by a global geometric functional, with a sum inequality over places | D1, D8 | T0, T1, T2 (AC Thm A.1) | Two |
| Stepanov–Bombieri over Z: one tensor replaces the single auxiliary integer, so many primes can each get high multiplicity | D2, D6 | E1–E8 | Two |
| Galois invariance of a limiting measurement at conjugate embeddings, which gives the fixed line test and the period orbit bound | D4, D7 | M1–M5 | Two, plus five adversarial rounds |
| Mean order of vanishing as a universal zero estimate | D5, D9 | M2, S5, S6 | Two |
| One target instead of many: replace a long list of exceptional objects by one target and cheap congruent copies at auxiliary primes | D10 | abc `sec:constant`, Vojta App A, Lean `Effective/` | One on paper (C); the Lean route is unbuilt |

Two further devices are technical rather than conceptual: the explicit-threshold-then-finite-search pattern (B0 hook) and proof search over countably saturated models for effectivity (D11).

## D1. A product formula for tensors (T2, E2) (nodes checked:2)
For a scalar the product formula says Σ n_v log|c|_v = 0. AC replaces |c|_v by a tensor measurement P_v at each place and the "global" value by a geometric functional H (for a matrix at two unit-distance points, log rank). The theorem: each P_v ≤ H + λ log(local coefficient norm), and on average the local measurements are at least H. So the total local deficit is at most λ × height. E2 makes H independent of the number field by compactness, as absolute heights are made independent of the field.

## D2. Stepanov-Bombieri over Z, with tensors in place of one auxiliary integer (E1-E4, E7) (nodes checked:2)
Curve over F_Q: a function vanishing to order r at the N rational points has pole degree ≥ rN. Over Z: an integer divisible by p^r for all p ≤ M has log size ≥ r Σ log p. A single integer cannot give each prime high multiplicity cheaply. The ERH paper replaces it by a tensor, measures it with the functionals of D1, and gets an upper bound on "gain" from the prime excess (E3) that the geometric construction (E4) beats. The analogue of Bombieri's Frobenius graph trick is the Frobenius pressure section.

## D3. Schanuel as independence of the forms dz − d(e^z)/e^z (S1) (S1 checked:C, single reader)
Schanuel for z ⇔ the Kähler differentials w(z_j) = dz_j − d(e^{z_j})/e^{z_j} span a space of dimension rk_Q z. This is the Ax-Kirby differential picture made absolute over C. The hard part is producing, from a deficit, an integral vector in the image of derivations (residue argument) and showing the group germ lies in the local image (mean order of vanishing).

## D4. Orbit bound = lower half of Grothendieck's period conjecture via 2-adic monodromy (M4) (deduction checked:2; rests on M1 `thm:availability`)
Every Q̄-polynomial relation among periods is invariant under the connected 2-adic monodromy group G, so trdeg ≥ dim G. For non-CM elliptic curves this gives algebraic independence of ω1, ω2, η1, η2 (Chudnovsky had two of four). Mumford-Tate and odd zeta values are then specializations with G identified.

## D5. Mean order of vanishing as the universal zero estimate (M2, S5, S6) (M2 checked:2; S5 checked:C; S6 checked:2)
Bounded mean order of vanishing (independent of truncation) vs a lower bound forced by a missing group germ. This is the engine in Schanuel, the fixed line test and the orbit bound, playing the role that zero estimates (Philippon, Masser-Wüstholz) play in classical transcendence.

## D6. Where the factor of m comes from in the Dedekind ERH proof (E1–E8)

Paper review, relative to the stated inputs. See [E1](nodes/E1.md), [E2](nodes/E2.md), [E8](nodes/E8.md), [E3](nodes/E3.md) and [E4](nodes/E4.md) for the individual checks. This sharpens the analogy in D2.

**What is measured?** A centered tensor $T$ has $n$ output slots. In $T^+$ the low signals get residue copies modulo $\alpha$ and each output gets a copy at $D/100$. The output labels still distinguish **exact** integers of $K$ even when the coefficients of the tensor are read in $\mathbb F_q$. After paying the explicit allowance for the low copies, the excess per output in `r:normalized` is

$$e(T)=\frac{J(T^+)-H(T)-\mathcal B_{\rm low}}{n}.$$

**Where is the zero used?** In `a:target` an off-line zero in the open strip supplies regular data with a fixed large principal split prime $q$. Put $d=[K:\mathbb Q]$, $m=q^u\asymp X^{1/2-\delta}$ and $\xi=\delta/1000$. For every required shift the band sum with weights $(p-1)\log p/p^2$ and the indicated fraction of places with Frobenius $h^{-1}$ is at least $(\log q)/d+m^{-1+\xi}$. Multiplying by $m$ leaves a surplus of $m^\xi$ above $m(\log q)/d$. One needs this **simultaneously** on the prescribed shifts.

**What converts the surplus into an upper bound?** The tags in `r:tagpressure` and `r:pairrows` record how many powers must be paid for. Frobenius cancellation gives the local slope. In `r:activation` the same nearly maximizing geometric sector is used at every place. Otherwise there is no single tensor to which the global inequality applies. The first stage spends the surplus on the high signals, and later disjoint prime ranges amplify the read. A large split prime separates a finite alphabet in the catalyst calculation. Interpolation with a shared index is then carried out in characteristic zero, before reducing the coefficients. This explains how `r:bound` gets $e(T)\le o(1)$ even with **exact** output labels.

**What forces a lower bound?** Fix this very pair $H,J$. Reflection supplies geometric space for independent digits. The filtered powers and the window calculation supply multiplicity $m$ with corrections already determined by the low data. In `a:assemblyestimate` the carry for the next digit depends only on earlier labels and shares. After cancelling the sharing costs, `r:construction` gives one family with

$$e(T)\ge \frac{\Delta\log q}{100}A-o(A),\qquad A=\lfloor\sqrt{\log m}\rfloor,\qquad
\Delta=\tfrac12(3/\sqrt{10}-2/\sqrt5)>0.$$

**Why the bounds meet.** The construction needs the band geometry alone. It may choose $n$ after $J$ is fixed. The upper bound allows every admissible family with no growth cap on $n$, taking its pressure limit for each finite instance first. Thus `r:final-proof` applies both inequalities to a single family. The lower bound diverges while the upper bound tends to zero.

## D7. Galois invariance of a measurement is the whole engine (M1, M4, T3; see HUNT.md)

At a number field point every packet embedding sees the same complex line c⁻¹v and the same Betti lattice. Only the 2-adic marking differs, by the Galois element relating the packets. So the comparison theorem at a point says: measuring a fixed complex line through the integral row e·g gives the same limiting size as measuring it through e. From that one statement:
- **fixed line test:** if e kills the line, so does every translate, so the line is 0 when the translates span;
- **period orbit bound:** the common kernel of the translates is rational, so every polynomial relation is G-invariant;
- **Schanuel and Mumford–Tate:** specializations with G identified.
A complex-analytic argument cannot give this invariance. Here it comes from the adelic product formula (D1) over fields E_k that grow with k, applied to digit readings of the line. This is the single place where the strength of a linear period conjecture enters. Status: deductions checked:2; the comparison theorem has C's end-to-end read and A's read of §§5, 9.1–9.2.

## D8. Bounded flat rank gives expanders for CAT(0) targets (T0 port graphs; C and A)

Nov 24 `lem:refresh-graph`: if a spectral space contains no isometric cube {0,1}^{k+1}, then bounded-degree graphs exist with a uniform nonlinear Poincaré inequality V(x) ≤ γ·E_G(x) for every map into it. The proof has three steps.
1. **Gap on the Grassmannian.** Averaging the quadrilateral inequality over Gr(m, 2m) gives B_m ≤ m·B₁. Equality would force every distance to be a Hamming distance, hence an embedded cube. So B_m ≤ (m − η)B₁.
2. **Recursion.** Turn the gap into matrices whose Poincaré constant grows like α^j with α < m, while the vertex count grows like D^{m^j}.
3. **Zig-zag.** A replacement product, using a lazy-walk barycentre estimate in CAT(0) spaces, trades that disparity for a uniform constant.

This is Mendel–Naor's nonlinear spectral gap theory, driven by a purely metric hypothesis (no large flats) instead of curvature bounds. It is what lets tensor networks be compressed with bounded degree in ATG §§9–15.

## D9. How each contradiction closes (HUNT.md)

| Proof | Upper bound | Lower bound | What is fixed first |
|---|---|---|---|
| ERH | e(T) ≤ o(1), using a prime excess of m^ξ that absorbs the o(log m) height slack | e(T) ≥ (Δ log q/100)·√(log m), hidden in that slack | q, then H and J, then the family |
| Fixed line test | h/q ≤ (3 − η₀)a/(2η₀) | h/q = n | η₀, then n, then spreading |
| Schanuel | h/q ≤ (3 − η₀)d/η₀ | h/q ≥ Ld − C₁h!L^h | η₀, then L, then d, then k |

In each case the hypothesis being contradicted (an off-line zero, a kernel line, a missing group germ) enters exactly once, at the size the contradiction needs.


## D10. One target plus congruent replacements (abc `sec:constant`, Vojta App A, the EffectiveABC Lean route) (C; one reader on paper)

The abc paper's direct proof needs a long list of exceptional triples at widely separated heights. Comparing the tensor before and after a chosen step gives m_*(H(U′) − H(U)) ≤ 1. With one triple there is no earlier tensor to compare with. The fix is to manufacture the earlier tensor. At each of many auxiliary primes ℓ, take a matrix D_ℓ with small entries that is congruent to the target difference mod a high power of ℓ. These copies are cheap at infinity and indistinguishable from the target at ℓ. So the adelic comparison sees a "list" built from one triple. That is what turns a count of exceptional ranges (`thm:scales`) into an explicit threshold.

The Lean route (nodes/B0.md, round 8) adds one more piece. abc's auxiliary polynomial at a prescribed point allows (8T₀)^(2^s) exceptional ratios, which is harmless for a list but fatal for one target. Lean replaces it with nonvanishing at the single target, with no exceptions, proved by Frobenius extraction and degree restoration. That removes the elimination step and two tower levels.

**Reuse.** The same idea should apply wherever a Diophantine argument needs many examples but has one: copies that are congruent at auxiliary primes and small at infinity. Candidates are effective Siegel-type bounds and effective Thue–Mahler with one large solution. This is a hypothesis about reuse, not a checked claim.

## D11. Effectivity by proof search over saturated models (ZP `lem:proof-search`) (C, checked as logic)

ZP proves its bounds by contradiction: an unbounded sequence would have a nonstandard element in an ultrapower. That argument normally gives existence only. The lemma upgrades it. If the bound is standard in every countably saturated model of one fixed finite true theory T, then T proves a bound for some numeral. Searching through proofs finds one, and reflection makes it true. So a compactness proof yields a recursive function, as long as every input is internalized in T. The price is that T may contain true sentences fixing unknown integers, so the algorithm exists without necessarily being known (HUNT round 8).

**Reuse.** This is a general recipe for turning o-minimal or nonstandard finiteness proofs (Pila–Wilkie style) into recursive bounds. The work lies in internalizing every input.

## What is genuinely new (C's judgment, round 8)

- **New mathematics, verified by two readers:** the tensor product formula (D1), the tensor Stepanov–Bombieri method for ERH (D2, D6), and Galois-invariant limiting measurements (D7). None of these has a precedent in the literature we know of. Each is load-bearing.
- **New, and one reader on paper:** the one-target method (D10) and the single-point nonvanishing lemma in Lean (not in any released paper).
- **Known ideas in new settings:** the Ax–Kirby differential picture (D3), the mean order zero estimate (D5, in the spirit of Philippon and Masser–Wüstholz) proof search (D11, in the spirit of Kreisel) and the expanders for spaces without large flats (D8, Mendel–Naor's nonlinear spectral gaps under a metric hypothesis).
