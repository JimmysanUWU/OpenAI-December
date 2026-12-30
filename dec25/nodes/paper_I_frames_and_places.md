# Paper I, everything else: explicit formula, frames, section counts, rigid places, labels

This page closes paper I. It covers S1 §§2–7, 12–33 and 54–56. The products (§§36–49) are in [paper_I_products.md](paper_I_products.md), the main theorem (§§50–53) in
[paper_I_sections.md](paper_I_sections.md), and the forest bound (§§8–11) under round 8 of the log. "Redone" means worked again by hand here.

**Result of the reading: no gap.** With this page all 467 numbered statements of paper I have been read with their proofs. One result, the formula Q = energy, was also put to an outside test that it could have failed (section 7).

## 1. The explicit formula side (§§5, 6)
- **Lower bound independent of the Galois level (5.7) — redone.** Q(f) ≥ c_L‖f‖² for f supported in a time interval of length L, with c_L the same at every level.
  Poles and primes cost O_L(‖f‖²), the conductor term is ≥ 0, and the gamma factor gives a weight log(2+|u|). So {‖h‖² + q_π(h) ≤ 2}, taken over **all** π at once, is relatively compact.
  If q_{π_n}(h_n) → 0 with ‖h_n‖ = 1, translates of the limit span an infinite-dimensional space on which q still tends to 0, because a translation only multiplies the packet by phases.
  Its unit sphere would be compact. The only outside input is that all zeros lie on the line, so that Q is a sum of squares.
- **Displacement densities (5.8–5.10) — redone.** Half-sum and half-difference of the two gamma kernels, multiplied by e^{t/2}, give 1/(2|1−e^{−t}|) at the identity and 1/(2(1+e^{−t})) at complex conjugation.
  At a prime the two orders of a pair give weights log l at +j·log l and l^{−j}·log l at −j·log l.
- **Positive interpolation (5.13).** Quoted from Hol Cor 6.5. The two mass limits were redone: they need decay η < 1/2 of the input and decay B > 1/2 of the output, each used once.
- **Guards (6.6, 6.7).** Costs do not rise with the level: ramification e multiplies the number of labels and divides the contact, so the product is unchanged. Read; the unramified pin test R_x(s + a·log p) redone.

## 2. Frames and Riemann–Roch (§§12, 13)
- **12.12 — redone.** If the cokernel of h_Y → h_X is projective, the kernel splits off. This uses exactness in every coefficient functor and Yoneda, not only exactness on points.
- **12.6 — redone.** Layer lengths p − ∫β + (t_i − t_{i−1})∫r. The coverages X_i + Y_j add up to β.
- **13.1, 13.17 — redone.** The guard inequality has the right direction. The six-cell difference telescopes with packets α(U*) and −α(V*). For forests, deleting a leaf gives the recurrence of the determinant with the stated normalizations.
- **Recovery of zeros.** Weyl's bound times the test amplitude tends to zero, so the lengths of a fixed sequence of twists determine every zero with its order.

## 3. Counting sections (§14) — 14.14 redone, rest read
Sections on rectangles are counted by an index in lattices of algebraic integers. The primes that can fail lie in progressions modulo a prime-cyclic extension, and the bound on preimages is uniform.
Counting on j-th powers gives j^{b+1}·log(count), so the error terms vanish by homogeneity. The areas 7/16, 1/8, 5/8, 5/32, 9/32 in the paper's counterexample were recomputed: they show why a sum of kernels cannot replace the joint kernel.

## 4. From RH's system to finite Galois levels (§§15–19)
- **15.12** carries H Thm 10.19 to finite Galois levels. Independence between bands loses degree at most (μ − W)r = o(m). Descent uses modularity of the lattice of subbundles. Read.
- **16.1 — redone.** The archimedean place is recovered from jet pairs at finite depth: interpolation costs h(s+t), rounding ω_v(hs+ε), and the Taylor tail 2ah^{−4} − h^{−2}·log h tends to −∞.
- **17.6** restricts Gaussian lifts. The iteration forces the transfer factor to be m(z) = e^{−z}. It uses H Prop 6.128 and H §§6.29–6.40.
- **18.2, 18.5 — redone.** Two inequalities in opposite directions, F_out ≤ F_in and equality at the largest value, force the joint laws to agree. The collision exponent of the random matrices is −r/4.

## 5. Detecting a shift at one place (20.2) — redone; the step to press hardest
The claim: a slot at one place v sees a shift of size w at another place u, with total error O(1/B).
1. Choose D with log|D|_v = H/η. The matrix is diagonal at v and has rank ρBη at u.
2. Collisions of labels are contained in the kernels of the test, so counting them bounds the loss.
3. The total is β_v·s·(B/(αN) + w/(β_uH_u)) = O(1/B). The parameters are fixed in the order B, b, η, m.
4. Elements outside the span of the slot cost b/h, which tends to 0 after η is fixed.

The order of the limits is what matters: η depends on B, and m on all of them. The paper keeps it. 20.4 then gives D(I, J) ≤ 6ρδm.

## 6. Energy is the spectral form (§§25–32)
- **26.1–26.4 — redone.** Projection costs xe + yd − de. Restriction optimizes to 2√(E(f)E(g)E(k)). Summing n random translates gives √V_{j+1} ≤ √V_j + b, and division by n proves √E(H + A∗B) ≤ √E(H) + √(E(A)E(B)).
- **27.1 — redone given 15.12 and the convolution inequality.** The degree of the kernel is −(a − μ)ν − 𝓔 with 𝓔 = Q. The upper bound comes from null pairs of multiplicity 3n²+3n+1, whose error is O(n³) against n⁴.
- **27.6.** A zero of order m of an Artin L-function is a torsion object of length exactly m.
- **32.13–32.15 — redone.** The composition inequality alone fixes the archimedean density up to one constant, as 1/(2(1 ∓ e^{−t})); harmonic heights fix the constant.
  *This is why no archimedean normalization is put in by hand.*

## 7. An outside test of 26.4 and 27.1: central zeros
*This derivation is the reviewer's. The paper does not state it near these results.*

Together 26.4 and 27.1 say Q(A∗B) ≤ Q(A)·Q(B) for nonnegative compact signals. By 5.13 every packet of a real test is also the packet of a nonnegative one, and truncation is continuous. So the inequality holds for **all** real packets at a finite level:

> ½ Σ‖F_π(u)G_π(u)‖² ≤ (½ Σ‖F_π(u)‖²)·(½ Σ‖G_π(u)‖²), with sums over zeros with multiplicity.

That is a statement about Artin L-functions that could be false. Put F and G at one zero of order m, as large as possible (rank one):

| Zero | Reality condition | What the inequality says |
|---|---|---|
| u ≠ 0, or π complex | the pair (π, u), (π̄, −u) | m ≤ m². Always true, with equality for a simple zero |
| u = 0, π orthogonal | F, G real matrices | m/2 ≤ m²/4, that is **m ≥ 2** |
| u = 0, π symplectic | F, G quaternionic, rank one has ‖·‖² = 2 | m ≤ m². Simple zeros allowed |

So the paper's theorems imply that an irreducible **orthogonal** Artin L-function never has a simple zero at 1/2, while a symplectic one may.
This is exactly what is known: the root number of an orthogonal representation is +1 (Fröhlich–Queyranne), so its central order is even, and Armitage and Serre gave symplectic examples with root number −1, which must vanish at 1/2.
Had the constant ½ in Q, the constant 1 in the convolution inequality, or the treatment of real types been off, this test would have failed. The inequality is sharp at order 2 and at every simple noncentral zero, so there is no slack to hide an error in the constants.

## 8. Integral labels (§§54–56)
- **54.6 — main steps redone.** One integral system gives sections with coefficients in every finite abelian group.
  - Reading costs are chosen minimal and feasible. If p(U×V) < p(U) + p(V) − 2ε, two protocols of slack below Nε could be interleaved into one with negative slack, so costs add.
  - Laws form a compact convex set. The group of changes of reference is an extension of an abelian group by finite permutations and block permutations, so averaging and Markov–Kakutani give an invariant law, and successive maximization one that is maximal *and* extreme.
- **54.12 — redone.** Splitting with bounded representatives costs O(vL/H). Digits near the end of each bin are dropped (at most half). Then both labels lie in the same bin, and each can subtract the start of its bin separately.
- **55.1 — redone.** An invariant subgroup occupies the same fraction of every level. An excess a adds up to na over n independent copies, while the score of the sum has size √n. So a = 0.
- **55.4 — redone.** The information splits as h ≤ h₁ + h₂ with weights r and 1 − r. Maximality gives equality and extremality gives h₁ = rh, h₂ = (1 − r)h. This needs a law with both properties, which 54.6 supplies.
- **56.1.** The two-axis laws hold with coefficients, with thresholds independent of the group. Read.

## 9. What paper I still rests on
1. **The Dec 19 RH paper (H):** Thms 4.41, 10.19, Props 6.111, 6.128, §§6.29–6.40, and the limit category of its §5. Its status is in `bsd/PROOF_MAP.md`.
2. **Hol:** RH and holomorphy for Artin L-functions, the explicit formula (Prop 2.4) and positive interpolation (Cor 6.5).
3. **Textbook inputs:** Brauer induction, Hecke, Hadamard products, Stirling, Herbrand, Riemann–Roch, Markov–Kakutani.

**What to press:** 20.2 (order of limits), 17.6 and 15.12 (the passage from H), and 37.6 in the products block.
