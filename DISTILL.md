# Distillation: broader structures (secondary to verification)

Each entry names the nodes it summarizes. Mark an entry "(unverified)" until its nodes are checked.

## Part 1. The three new structures (C, round 9 write-up)

This part is a write-up for a reader who has not opened the papers. It describes the three ideas that carry the release and how each is proved. It then lists the known results each one recovers or implies, which serve as consistency checks, and what each might be reused for. Every claim about the papers is backed by a node or a HUNT entry. Ideas about reuse are marked as hypotheses. Part 2 summarizes the supporting devices, and Part 3 keeps the original entry catalogue (D1 to D11), which both readers edit.

### 1. A product formula for tensors

**What it says.** For a nonzero number c in a number field, the product formula says Σ_v n_v log|c|_v = 0. Its integral form gives Liouville's principle: a nonzero integer cannot be small at every place. Adelic comparison Theorem A.1 (node T2) carries this over from numbers to tensors. It has three ingredients.
- A **global value H(T)** of a tensor placed at points of the plane. H does not depend on the number field (E2 makes it field-independent by compactness, as for absolute heights). It behaves like a rank: for a matrix at two points at unit distance, H is log rank.
- A **local measurement P_v(T)** at each place v. These are random tensor functionals, translation invariant, with P_v(c) = λ log|c|_v on scalars.
- **Two inequalities.** Locally, P_v(T) ≤ H(T) + λ log F_v(T), where F_v is the coefficient norm. Globally, Σ_v n_v(E P_v(T) − H(T)) ≥ 0.

So the total local shortfall is at most λ times the height. On average, the places see at least as much "rank" as the global geometry allows.

**How it is proved.**
1. ATG (T1) builds a geometric theory of tensor networks in Euclidean space and proves a two-error assembly bound. It rests on Nov 24's CAT(0) spectral geometry and expanders (T0, D8).
2. AC §A characterizes a blocked comparison preorder by spectral points, via Strassen's duality.
3. It builds a minimal homogeneous plane functional H by geodesic extension.
4. It proves a height estimate by amplifying the tensor on a grid. Block maps are lifted to a large extension with random entries, and the unnormalized trace is taken, as in a Siegel's lemma argument.
5. A minimax step selects one local functional per place.
Two readers have rebuilt this line by line (T1, T2, T3B to T3H).

**Known results it recovers.** On 1×1 tensors both inequalities reduce to the scalar product formula; the diagonal example diag(1, p^m) in T2a checks the λ-twist numerically. Strassen's spectral theorem is an input, not an output. Classical results come back only through the downstream papers (Structures 2 and 3).

**What is new.** A local-to-global inequality for an invariant that is not multiplicative in any classical sense (asymptotic tensor rank), with one global value for all places. We know of no earlier version (round 8 literature check).

**Possible reuse (hypotheses).**
- **Auxiliary tensors in place of auxiliary integers.** Many Diophantine proofs (Thue–Siegel–Roth, Baker, Stepanov) build one auxiliary number or polynomial whose size is forced up by vanishing. A tensor can carry independent multiplicities at many primes at once, which is how ERH uses it (Structure 3).
- **One target with congruent copies** (D10). The inequality sees copies that are small at infinity and congruent to the target at auxiliary primes. That turns one example into a list and makes bounds explicit.
- **Arithmetic constraints on tensor degenerations.** The inequality limits how a tensor over a number field can degenerate p-adically compared with archimedean places. This may be relevant to asymptotic-rank questions in algebraic complexity. It is speculative.

### 2. One Galois-conjugate engine

**What it says.** Take a motive U over a number field with comparison c from Betti to de Rham, and one fixed complex line ℓ = ℂ·c⁻¹v, with v an algebraic de Rham vector. At a number field point, every packet of embeddings used in the proof sees the same line ℓ and the same Betti lattice. Only the 2-adic marking changes, by a Galois element g. The comparison theorem (`thm:availability`, M1) then says one thing: measuring ℓ through the integral row e·g gives the same limiting size as measuring it through e. This is a Galois-invariance statement about one complex line, with the strength of a linear period conjecture. No complex-analytic argument could give it. Here it comes from the tensor product formula (Structure 1), applied over number fields E_k that grow with the 2-adic level k, to digit readings of ℓ (AC Thm H.1, node T3).

**What follows from that one statement.** Each step below is checked by two readers and, from round 9, a third pass by a second route (HUNT).
1. **Fixed line test** (`cor:fixedline`). If an integral row e kills ℓ and the Galois translates of e span the dual over ℚ₂ after every finite extension, then v = 0. The proof: assign the line a large order n in a flag. The mean order bound (`prop:P34mean`) caps the mean order at (3 − η₀)a/(2η₀), and n beats it.
2. **Period orbit bound** (`thm:period-orbit`). Every Q̄-polynomial relation among the periods c_U⁻¹ is invariant under the connected 2-adic monodromy group G, which descends to ℚ. So trdeg Q̄(c_U) ≥ dim G. This is the lower half of Grothendieck's period conjecture.
3. **Applications.**
   - Schanuel's conjecture: Kummer 1-motives of z and e^z, through the mean jet order and a residue argument.
   - The Mumford–Tate conjecture for abelian varieties: G identified, plus a normalizer criterion.
   - Algebraic independence of odd zeta values: the path-pair realization of mixed Tate motives.
   - Effective Zilber–Pink.

**Known results it recovers or implies (all true, so none is a contradiction).**
- U = ℚ(1): trdeg ≥ dim 𝔾_m = 1, so π is transcendental (Lindemann).
- CM elliptic curves: trdeg = 2 = dim of the CM torus, which is Chudnovsky's theorem (round 8 checked that the relation ω₂ = τω₁ is torus-invariant).
- The fixed line test for an elliptic curve: ω_γ and η_γ are Q̄-linearly independent (Masser). For Kummer 1-motives it lies in the direction of Baker's theorem and Huber–Wüstholz's linear period theorem for 1-motives. I have not written out the reduction, so take this as consistency, not a derivation.
- Through Schanuel: Lindemann–Weierstrass, Gelfond–Schneider and Baker's Q̄-linear independence of logarithms are all implied, and all known.
- The function-field analogue is Ax's theorem, which is true.
- **New, not previously known:** algebraic independence of ω₁, ω₂, η₁, η₂ for non-CM elliptic curves (dim G = 4; Chudnovsky had two of four), Schanuel itself, Mumford–Tate, and odd zeta values.

**Why the hypotheses are the right ones** (HUNT, fixed line test entry). For an Artin motive the translates do not span, and the conclusion would be false. For ℚ(1)² with a non-spanning row there is a genuine relation. A K-rational eigenrow for a CM curve kills an algebraic vector, but it is not rational. Each hypothesis is necessary, and the proof uses it.

**Possible reuse (hypotheses).**
- **Other cohomology theories.** The engine needs only a compatible Betti, de Rham and 2-adic presentation, plus the product formula over growing fields. A p-adic version (crystalline periods in place of complex ones) is the natural next target. The p-adic Schanuel paper (PS) already runs a related comparison between a p-adic and an archimedean place.
- **Quantitative transcendence.** The mean order bound is a zero estimate whose constant (3 − η₀)/(2η₀) does not depend on the truncation order. Making η₀ explicit would give transcendence measures.
- **Upper half of the period conjecture.** The engine gives trdeg ≥ dim G. The matching upper bound, that all relations come from geometry, is a separate statement, which the engine does not touch.

### 3. The contradiction pattern: one quantity, measured twice

**What it is.** Each flagship proof ends the same way. One quantity is bounded above by an arithmetic argument that holds uniformly over every admissible object. It is bounded below by a geometric construction of one object, built after the arithmetic data are fixed. The hypothesis being refuted enters exactly once, at the size the contradiction needs (table D9).
- **ERH.** The excess per output e(T) is at most o(1) for every admissible family; this uses the prime excess m^ξ that an off-line zero forces. One family, built after fixing the functionals H and J, has e(T) ≥ (Δ log q/100)√(log m), with Δ = (3/√10 − 2/√5)/2.
- **Fixed line test and orbit bound.** The mean order is at most a constant times the weight bound a, while the proposed kernel line forces mean order n, with n chosen after η₀.
- **Schanuel.** The mean jet order is at most (3 − η₀)d/η₀, while a missing group germ forces at least Ld − C₁h!L^h. Here L > (3 − η₀)/η₀ is fixed first, then d.

**Why the order of choices is the whole proof.** The upper bound must allow every admissible object, with no cap on the number of outputs n. Otherwise the constructor could not choose n after J. The lower bound must use only data fixed before the arithmetic side. Round 9 checked the ERH order (q, then H and J, then the family), the Monodromy order (η₀, then n, then the ranges and spreading) and the Schanuel order (η₀, then L, then d, then k) with actual numbers. For Schanuel, L must be strictly greater than (3 − η₀)/η₀: at equality the d terms cancel and no d works.

**Known results it recovers.**
- Over a finite field this is the Stepanov–Bombieri proof of the Riemann hypothesis for curves. An auxiliary function vanishes to order r at N rational points, so its pole degree is at least rN. Over ℤ a single auxiliary integer cannot give every prime a high multiplicity cheaply, and the tensor of Structure 1 is what replaces it (D2, D6).
- In transcendence theory it is the auxiliary function method: an arithmetic upper bound from a Siegel lemma against an analytic lower bound from a zero estimate. Here the zero estimate is the mean order bound.

**Possible reuse (hypotheses).**
- **Other L-functions with an Euler product.** The Euler product enters at E1, where the off-line zero becomes a prime excess, and nowhere else (round 8). Functions without one, such as Davenport–Heilbronn, have off-line zeros, and the proof correctly fails for them. So the natural extensions are Hecke and Artin L-functions, which the paper's Cor 1.2 already handles through Brauer induction. Automorphic L-functions with a Chebotarev-type prime distribution are next. This would need its own E1.
- **Any statement of "uniformly over all objects" versus "one object built afterwards" type.** The pattern is general. Its delicate part is always the order of choices, which should be the first thing checked in any reuse.

## Part 2. Supporting devices

- **Mean order of vanishing as a universal zero estimate** (D5): the engine of Structure 2, in the spirit of Philippon and Masser–Wüstholz.
- **Expanders for spaces without large flats** (D8): what lets ATG compress tensor networks with bounded degree.
- **One target plus congruent copies** (D10): turns a list argument into an explicit threshold (abc, Vojta App A, the Lean route).
- **Effectivity by proof search** (D11): turns a compactness proof into a recursive bound (Zilber–Pink).

## Part 3. Entry catalogue

The original entries, kept as written by both readers. Each names the nodes it summarizes.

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
