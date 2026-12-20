# How the family 386 proofs work (distillation, 20 Dec 2026)

This is the secondary half of the ask: what the methods are, in plain terms, as far as the overnight review
(rounds 1–43) reconstructed them. Claims marked *(reading)* are my interpretation, not the papers' words.

## The one idea behind everything: intersection theory where there are no points

Over a function field, a rational point on an elliptic curve is a curve on the elliptic surface, and you can count
points over finite fields by intersecting with graphs of Frobenius. Independence of points then shows up as a
nonsingular intersection matrix. Over Q there is no surface. The papers build a *synthetic* replacement: an abstract
arithmetic category in which "evaluation at a frequency band" plays the role of a curve, and in which ranks of
restriction maps behave like intersection numbers (BSD Example 1.4: prescribing restrictions to two transverse curves
costs exactly C₁·C₂ conditions).

## RH for L(E, s) and Sym^m (the 988-page paper)

1. **Part I builds the arena.** Arithmetic lattices with real rank and degree (Ch. 2), adelic comparison in every
   dimension (Ch. 3, Thm 3.5, which needs ATG's modular flats in every dimension), simultaneous approximation into
   one *lifting metric system* (Ch. 4, Thm 4.41), and a realization as an abstract coherent arithmetic category
   (Ch. 5, Thm 5.29).
2. **The separating flags are the non-classical heart.** (4.16) asks for a flag on D copies that short integral
   coordinate changes barely move but that the D × D transposition moves by ≥ 0.10.
   - Whether honest linear algebra can carry them is open. My round 29 argument (a spectral gap for three
     random permutations forces near-repetition) works for a Hilbert–Schmidt metric but not for the paper's rank
     metric (round 47).
   - The paper gets them from tensor functionals whose two-wire switch has volume E(w√(log d)·G − s)₊, a
     Gaussian-width law (Prop 3.154). Concatenating tensor powers then gains of order √m (§4.47:
     (2 − √2)√m/√(2π)), and (4.178) turns that gain into a transposition displacement. Every rank functional gains at
     most log 2, so for it (4.178) is vacuous (round 39). *(reading)* The separating flags are the Euclidean
     asymptotic spectrum of tensors (ATG, Nov 24 ET) put to work.
3. **Part II manufactures a diagonal.** Thm 7.2 uses the flags to get, on paired axes, ranks
   Δ([[A, √κ I], [√κ I, B]]) with κ > 0. On one pair that is (ab − κ)₊, which is exactly h⁰ of
   a f₁ + b f₂ + c(Δ − f₁ − f₂) on E × E with κ = c² (round 36). *(reading)* The separating flags are the paper's way
   of producing a diagonal for a variable (the frequency band) that has no points. Ch. 8 adds quaternionic Hermitian
   forms from an auxiliary curve; Ch. 9 pairs the band variable with an ordinary copy of E through torsion labels
   ("a thickening of the diagonal") and reads off a phase γ ↦ γh_p^j that rotates by the normalized Frobenius
   trace at each prime, with Haar law SU(2) (non-CM) or Pin(2) (CM).
4. **Part III is a classical-looking endgame.** Local savings (Prop 9.46) plus a global degree bound (Thm 10.19) give
   a two-short-interval bound (Lemma 11.15) for any mean-zero bounded polynomial test function on G. Summing over an
   orthonormal basis of matrix entries of Sym^m (Peter–Weyl) turns it into bounded triangle-weighted prime sums
   (11.12), and a Laplace transform turns boundedness into "no zeros right of the line". The lemma is stronger than
   these trace bounds, not equivalent to them (round 51). All m come from the same machinery; m only sets the
   polynomial degree in (11.5) (round 38).

## BSD rank over Q (the 896-page paper)

- **Upper bound r_alg ≤ r_an (Part I).** Translate flags by rational points using the canonical height (Chs. 3–5),
  compare translated flags at primes with the Frobenius recurrence (Ch. 6), and interpolate to bound a total degree
  decrease (Ch. 7). The two principal terms are r_alg (from translating on global sections) and the normalized prime
  sum, which RH turns into the order of vanishing (Ch. 2, with RH's analytic estimates).
- **Lower bound r_an ≤ r_alg (Part II).** Vanishing to order r gives multiplicity space of quaternionic rank r
  (Ch. 10). Each quaternionic axis carries four marks 1, i, j, ij, but only the real direction can be translated by
  the torsion matching ±g + τ, and a CM i-direction would produce a point of E(K) that Lemma 15.15's degree-one-place
  count rejects. So one rational point per axis (round 32). Thm 15.1 then extracts the point: rationality from the
  Galois cocycle σ⁻¹y − y ∈ E[M] and ≥ 0.98 of places being degree one, independence with a margin of 2·10⁴¹.

## How Part II counts r_an directions (BSD Chs. 8–12, rounds 122–132)

- **Volumes are determinants.** The normalized rank of a section cut out by conditions between n restriction
  families is the polynomial V(D) = [u₁⋯uₙ] det(I + diag(u)D)^{r_an} in a Hermitian matrix D: widths divided by r_an
  on the diagonal, mixed degrees of the coupling waves off it (Thm 8.21). For integer r_an it is a sum over
  r_an-colourings of products of principal minors, which is why it is nonnegative and monotone. r_an enters only as
  the exponent, and it got there through the RH paper's degree estimate (energy of a wave = r_an|q|²).
- **Spreading.** Replacing an index by many copies with block I/r_an + (c − 1)[u] makes the copies neutral and turns
  the index into a factor c^{r_an}; a Schur complement then passes to the rest (8.6). The critical exit lengths
  (9.8) are first-order approximations to (p_{s+1/n}/p_s)^{r_an}, chosen so that the pivot vanishes exactly.
- **One pair of positions.** With S = 3I + diag(θ) + Z and A = [[1, ½], [½, 1]] the rank of the pair interval is
  ∝ det(S + A⁻¹)^{r_an}, so its slope law concentrates at r_an x*(3I + A⁻¹)⁻¹x and q → r_anΠ, Π = (1/55)[[13, 2],
  [2, 13]]; the second variation is C(q)(x, y) = q(x)q(y) − r_an⁻¹|x*Qy|², the two-vertex volume again (§§9.16–9.18).
- **Counting directions.** A random real Gram matrix built from these degrees has rank ≤ 4r_an, and a second-moment
  bound forces its trace to spread evenly over 4r_an eigenvalues (Lemma 10.80); random sign matrices, whose trace sits
  on one eigenvalue, are exactly what that bound rules out. So rank 4r_an occurs with positive probability, a fixed
  choice of rows gives a basis, and two commuting quaternion actions cut the space into four isometric pieces, one of
  which carries the r_an real directions (round 48).
- **Where the non-classical input enters (RH §3.11).** The two-wire switch has volume E(w√(log d)G − s)₊ + O(w):
  a logistic law conditioned on a rare event, written as a normal scale mixture, turns the exterior-power count into
  a Gaussian of variance log d (Prop 3.154). This √(log d) growth is the source of the √m gain in Prop 4.130 that no
  rank functional can give.

## Ш finite (606 pages) and Tate (79 pages)

- **Ш:** a sharp packing theorem for flags (Thm 4.4, shared with BSD), Harder–Narasimhan pieces, an existence theorem
  for the "arithmetic square", and a contradiction from an increment bound δ_e ≥ c/P. Parity (Dokchitsers) follows.
- **Tate:** the real work is surfaces over finite fields (rank tests at the intersection of two curves on a pencil,
  Parts I–II). Everything above surfaces is published classical reduction: Morrow/de Jong over finite fields,
  Ambrosi (2018) for finitely generated fields, Kummer for integral coefficients (round 37).

## What the Lean does differently

The Lean proves RH for L(E, s) (m = 1) inside the weak BSD proof, but along its own route: no quaternions in that
branch, and heavy use of the Dec 14 SA machinery (Bose law, taps, windows, probes), which the RH paper only cites
as "compare" (round 33). The point construction (Lean BSD/, chapter folders C02–C16) does use quaternions heavily and
mirrors the BSD paper's chapters by name. So the Lean certifies the theorems; the papers' Part II route for RH, and
hence Sym^m for m ≥ 2, has only prose behind it.

## Open leads for a simplification

Can honest linear algebra carry separating flags in the paper's rank metric? For "twisted repetitions" this is
whether expander Schreier graphs map into the rank-metric Grassmannian with short edges and long average pairs
(round 47). Separately, Thm 7.2 needs only Lemma 7.12's three fixed tests (a Walsh shear, a bit-string permutation, parity signs), not all of
(4.16). If an honest vector-space flag can pass those three tests with transposition displacement ≥ 0.01, Thm 7.2
would not need the non-classical system at all (round 35). Unsettled.
