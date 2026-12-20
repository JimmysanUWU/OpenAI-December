# Glossary: the terms that recur, where each is defined, and a plain gloss

The three papers share one vocabulary, introduced in slightly different generality in each. The gloss is mine and
is meant as orientation; the definition in the paper governs. "Ш", "RH", "BSD" name the papers.

## Ranks, lengths and flags

| Term | Defined in | Gloss |
|---|---|---|
| Length on a modular lattice; rank lattice | RH Defs 2.2, 2.8; Ш Def 3.1 | an additive, nonnegative "dimension" on a lattice of subobjects; normalized so that copies of an object add |
| Filtration, flag | RH Def 2.9; Ш Def 3.3; Ш Def 7.17 (with internal score lists) | a decreasing family of subobjects indexed by real scores; the score of a vector is the largest level containing it |
| Joint law of two scores, pair law, cell masses | Ш Def 3.3; Def 7.20 | for two flags on one object, the distribution of the pair of scores, measured by length; it exists when the two flags have a common splitting |
| Apartment | Ш Def 7.19 (on a short poset); RH Def 3.1 (for placed tensors) | a common splitting in which two (or more) flags are both diagonal; inside it, distances are Euclidean |
| Distances for scores and laws | Ш Def 3.10 | L¹ and L² distances between flags through their pair law; flags form a CAT(0)-type space |
| Layer cost | RH Lemma 2.15; Ш Def 3.15 | ∫ g(F(t)) dt for a function g on subobjects; subadditive in the flag when g is submodular (round 217) |
| Degree of a flag | Ш Def 7.21 | the score-weighted sum of the degrees of its graded pieces |
| Leakage (at a cut, integrated, truncated) | Ш Defs 7.24, 7.26, 7.27; BSD Def 3.62 (under a matrix) | how much of a cut of one flag fails to lie in the matching cut of another |
| Clipping, hinge, squared excess, descending quantile | Ш Defs 7.30–7.34 | Lipschitz operations on score differences used to compare flags |
| Pooling | Ш Def 7.36 | realizing a mixture of pair laws in one category by averaging lengths (round 212) |
| Gaussian family; Gaussian flags | Ш Def 3.20; RH Thm 7.37; BSD Thm 4.45 | flags whose pair laws are those of correlated Gaussians; the papers' standard test objects |
| Ray certificate | Ш Def 13.3; BSD Defs 3.63, 4.41 | a certificate that a flag has Gaussian scores, with the constant c = √(log 2) (read from the page image) |

## Families, scales and strictification

| Term | Defined in | Gloss |
|---|---|---|
| Infinite scale G, moderate, negligible, residue field at G | Ш §7.3.1 (used throughout all three papers) | quantities are measured against a nonstandard scale; "moderate" means at most a standard power of G, and statements are read in the residue field |
| Countable saturation; local answers; simultaneous selection | Ш Defs 7.4–7.5, Thm 7.6; BSD Thm 3.26 | how answers to many queries (lengths of kernels and images) are chosen consistently on every short list; Helly's theorem does the work (round 213) |
| Legal scalar families; family axioms | Ш Defs 7.8, 7.10 | which internally indexed families of numbers, objects and arrows count as single objects, so that sums over infinitely many indices make sense |
| Coarsening the length scale; strictification | Ш Defs 7.13, 7.15, Lemma 7.16; BSD Def 3.66 | read lengths at a smaller scale, then take the Serre quotient by objects of length zero (round 211) |
| Projection deficit on a bar; pole of a map | BSD Defs 3.67, 3.68; Ш Def 7.47 | the local correction terms in degree inequalities: how far a reduced image falls short, and how far a map is from integral |
| Harder–Narasimhan cuts | Ш Def 7.49; RH §5.2 | the slope filtration of an arithmetic bundle |
| Modification at a family of places | Ш Def 7.55 | changing the integral lattice at finitely many places; the degree changes by the index (round 196) |

## Sections, slots and restriction systems

| Term | Defined in | Gloss |
|---|---|---|
| Section V[w] of width w | BSD Def 3.30, Thm 3.85(1); Ш Def 16.3 | the space of sections at "width" w (an arithmetic stand-in for degree); length w, degree zero |
| Band, slot S_I[w], thickness | BSD Def 3.30, (3.12); Ш Def 16.3 | for a frequency band I = (a, b) with log(b/a) ≤ .54 and thickness t: a restriction object of length µ = t·log(b/a) whose bundles have degree wν + Δ with ν = t(1/a − 1/b) |
| Restriction family, arithmetic system with restrictions | RH Thm 6.50, §6.1 rules 1–9 | the ambient category in which evaluation maps on bands and at points of E exist and obey nine rules |
| Arithmetic square | RH §1.2; Ш Ch. 7, Thm 7.2 | the putative Spec Z ×_{F₁} Spec Z on which Frobenius graphs are imitated; Ш builds an "initial square" for an abelian variety |
| Translation operator; translated flags | BSD Def 4.2, Thm 4.16 | translation by a rational point acting on flags; where the rationality of the points enters (round 16) |

## Arithmetic input

| Term | Defined in | Gloss |
|---|---|---|
| Tensor functional; Gaussian width | RH Defs 3.25, 3.4 | functionals on placed tensors; w(S) = √(2π)·E max⟨G, x⟩, the first intrinsic volume (round 20) |
| Sensor, pressure, frequency cells | RH Defs 3.8, 3.9, 3.11 | the quantities §3.4 manipulates: a sensor reads a signal on an interval; pressure is a normalized supremum of tensor-functional values over block powers |
| Entropy and readiness; potential and feasible height | RH Defs 3.18, 3.19 | the entropy of a symbol and the height budget it must satisfy |
| Packet; pressure system | RH Defs 3.21, 3.22; Ш Def 13.2 | a tuple of algebraic integers in a box with prescribed tags; one choice of functionals and ultrafilters shared by all configurations |
| Sector, mass, aperture | RH Def 3.23 | a polyhedral cone of frequency directions, its Gaussian mass (the half-space has mass one), and vanishing on cells where a sector inequality fails |
| R_K, B_K | RH §3.1.6, before Def 3.23 | R_K = log|disc K|/[K:Q]; B_K measures the distortion of the chosen integral basis |
| Witt algebra and evaluation | RH Def 3.13 | the p-adic tool for divisibility conditions on frequency projections |

## The route to RH and BSD

| Term | Defined in | Gloss |
|---|---|---|
| Separating flags; mixed term κ | RH Def 4.19, Def 6.18, Thm 7.2 | flags that distinguish copies under permutations; Thm 7.2 needs κ > 0. They cannot exist for a Hilbert–Schmidt metric; for the rank metric the question is open (round 47) |
| Frobenius graph; Frobenius phase | RH Ch. 9, Thm 9.1 | the analogue of the graph of Frobenius on the special fiber, and the phase γ ↦ γ·h_p^j it induces at every crossing |
| Translation of cuts, transposition of kernels | RH Thm 10.19, Cor 10.20 | the symmetry between the two factors of the square that gives the global degree bound |
| r_an, r_alg, s_ℓ | BSD §1 | analytic rank ord_{s=1} L(E, s); Mordell–Weil rank; Z_ℓ-corank of the ℓ^∞-Selmer group |
