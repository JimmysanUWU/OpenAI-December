# RH §§3.4.9, 3.4.11–3.4.13: the algebra of signals, checked step by step (round 253)

These sections build the frequency projections e_U and prove the rules of Def 3.63 that the rest of §3.4 uses. They are
deductions, so this note checks the logic first. `tools/rh_3_4_9_13_algebra_of_signals.py` tests each step in a
classical model: Laurent polynomials with the 3-adic Gauss norm, frequency = exponent, e_U = truncation to a cell.

## §3.4.11: construction of e_U

1. **Cut masks (Example 3.73 and its general form).** For each strict sign pattern of the cutting forms g_i, the clause is
   t·max g_i + t^{1/3}. It tends to +∞ off its cell, including on the cell's boundary, because max g_i ≥ 0 there and the
   t^{1/3} term survives. The minimum of the clauses is at most t^{1/3}. It exceeds a fixed b only within
   (t^{1/3} − b)/t of a cutting hyperplane, and the excess integral across one hyperplane is exactly (t^{1/3} − b)²/t,
   which is O(t^{−1/3}). With bounded projected density, the mask costs nothing in the limit. *Checked symbolically.*
2. **Uniqueness of the summands.** Suppose x has read lower bound b on cell U. Every other summand is read high on U, so
   subtracting them keeps the bound there. Off U the U-summand is itself read high. So the U-summand has a centre tap at
   every intercept below b, and in particular it is evaluable with valuation ≥ v(x). For two decompositions, apply this
   to their difference, which is 0 and so has arbitrarily large bounds on every cell: the summands agree in A. *Sound.*
   It uses that high reads hold *on* the cutting planes as well, which is the point stressed in the text.
3. **Idempotence, orthogonality, independence of description.** A summand read high off U projects to 0 on every
   other cell, so e_U fixes it. Grouping finer summands gives the coarser decomposition, so the projections are
   additive under refinement with no boundary terms. Two descriptions of one cell share the same nonempty cells in a
   common refinement. *Sound; model check 1.*
4. **Product rule.** The product of two clause-read summands is read to the infimal convolution of their profiles
   (RH §3.4.3). A frequency outside the open Minkowski sum has, in any decomposition, a component outside its own cell.
   That component is read high and the others are bounded below by centre taps, so the product is read high off the
   sum. *Sound; model check 1.*
5. **Common subspaces and rays.** For a common ray the summand has its defining tap on the positive ray, so it is read
   high off the half-space in both apartments. This gives e′e = e and ee′ = e′, hence equal ranges, and these identities
   pass to limits. *Sound.*

## §3.4.12: transport between centres

6. **The LP step, with the threshold made explicit.** If d(q) = ⟨q, d⟩ is bounded above on U = {g_i < 0}, LP duality
   gives d ≤ C + Σ c_i g_i with all c_i ≥ 0. Off U, since c_i ≥ 0 and g_i ≤ max g, we have
   Σ c_i g_i ≤ (Σ c_i)·max g. So t·max g − d ≥ (t − Σ c_i)·max g − C ≥ −C as soon as **t ≥ Σ c_i**, because max g ≥ 0
   off U. The paper writes "for large t"; the threshold is t ≥ Σ c_i. *Checked on 209 random polygons. Control: a
   direction unbounded on U has no certificate.*
7. **Valuation loss.** Combine step 6 off U with a centre tap inside U: v_dest(y) ≥ v_source(y) − sup_U d. Applying the
   same argument to −d gives the slab estimates v_source − b ≤ v_dest ≤ v_source − a. On slabs, two representatives
   coincide at one centre if and only if they coincide at the other, so transport extends by continuity. It agrees
   under inclusion of slabs, intertwines projections and preserves products, since a product of slab pieces lies in a
   larger slab. *Sound; model check 2.*
8. **Outer limits.** Banach ultraproducts: the quotient norm is the ultralimit of the norms, and the uniform bounds of
   step 7 pass to the limit. *Standard.*

## §3.4.9.2: Witt lifts and branches

9. **Ghost characterization.** θ_i e_U = e_{p^i U} θ_i is a consequence of two facts: θ intertwines the projections on W
   and on A, and Frobenius scales cells, φe_V = e_{pV}φ. Then θ_i e_U = θφ^i e_U = θe_{p^iU}φ^i = e_{p^iU}θ_i. Joint
   injectivity of the ghosts then pins the lift down. It is compatible with intersections since p^i(U ∩ V) = p^iU ∩ p^iV.
   *Sound; model check 6.*
10. **Branch generators.** Example Z_p[√p] = Z_p[T]/(T² − p) with compatible roots t of √p, so [t]² = [p♭]. Then
    ξ = p − [p♭] = T² − [t]² = (T − [t])(T + [t]). So ξ_σ = T − [t] divides ξ, and the conjugate branch has T + [t],
    as Def 3.66 says. That ker θ = (ξ) is Fontaine's theorem (cited). *Checked symbolically.*

## §3.4.9.3 and §3.4.13: costs

11. **One Frobenius shell suffices.** Under r ↦ pr with v ↦ pv, the integrand (sr − v(r))₊ dr/r² is unchanged. So every
    shell (a, pa) contributes the same amount, which is why the paper estimates the copy on one interval.
    *Checked symbolically, and numerically with an equivariant step profile.*
12. **Mask bound.** The bound Σ_U ∫_U (f − v(e_U x))₊ dΛ can only decrease when the arrangement is refined, since
    U′ ⊂ U gives v(e_{U′}x) = v(e_{U′}e_U x) ≥ v(e_U x) by contractivity. So taking the best arrangement is consistent.
    *Model check 5.*
13. **Probing a word.** The cost is at most Λ(U)(b − v(word))₊, and the order of two probes doesn't matter: whichever
    runs first forces its condition, which persists under contractive extension, so c₁₂ = c₁ + 0 = c₂ + 0. *Sound.*

**Verdict:** no gap. One threshold is implicit in the text (step 6: t ≥ Σ c_i). Two inputs are cited, not re-derived
here: Fontaine's ker θ = (ξ) and the infimal-convolution read of RH §3.4.3.
