# Paper II, what Theorem 26.3 takes from it (S2)

Paper II compares calculations made with coefficients at different primes. Theorem 26.3 uses its operations: maps defined over the integers that act correctly at every prime power and at infinity at once.
This page covers every statement of paper II that lies under Theorem 26.3. Status words are those of the proof map.

**Result of the reading: no gap.** Seven statements were re-derived. For the rest the proofs were read, and the numbers named below were redone.

## The chain
1. **§§3–8:** real-valued length, covolume, and rank for maps of arithmetic lattices. Ranks that decay fast enough sum to a limit map (8.8).
2. **§§24–26:** an operator that commutes with enough tests depends on few axes (support). Rounding turns it into an integral one.
3. **§§27–31:** refined phases at a prime; gluing across seams; integral lifts of local projectors.
4. **§§34–42:** one operator acts on a leg as a scalar; fields of norms; transport of the Tate lattice along an edge.
5. **§43:** the same for sections with Tate or Kummer coefficients.
6. **§§44–50:** from roots of unity to **one** lattice J whose reduction is the space of Betti readings at every prime power.
7. **§§55–56:** infinite matrices at infinity and exponentials of time operators.
8. **§§69, 72, 73:** ramification fixes the local scale of depth, so the scalar action is unique.

## 1. Lengths and ranks
- **6.4, loss of a covering equation — re-derived.** Solving qy = u on boxes costs b(q(R+C)τ) + b(u) − b(Rτ) − b(qu) = d·log(1 + C/R), which tends to 0. This is the only place where the box size enters, so the covolume is exact and not only bounded.
- **8.2 and 8.8.** D(f) ≤ D(mf) + r(f) log m. A map of rank e^{−ci} therefore costs a summable amount even if its denominator grows like e^{poly(i)}. This is what makes the limit in step 6 exist.
- **10.7.** Finite tests pass to rational rank along powers of one prime first, and to infinite intersections second. The other order would fail. The paper has the right one.

## 2. Support
- **25.9, descent by digits — re-derived.** Take a subgroup Q and scale m, with k digits, k ~ log m/(2 log q), for an auxiliary prime q not dividing m. Outside growth gives k·δ(Z mod qQ) ≤ b_m + O(1). Inside growth gives the reverse cost (h log q − ½ log m + a_m + O(1))/h → 0.
  So the graph modulo q is standard. The passage back uses H = ∩ (inverse images of H/pⁿH).
- **25.11** is an induction on pairs of expressions. A countability condition is needed, and the paper gives the example that shows it (a projection onto half the width).

## 3. Phases, gluing, integral lifts
- **27.8, constants redone.** A replacement seam has mass ∫f, and the colength bound ≤ Cε gives distance ≤ 2Cε.
- **28.4, gluing — re-derived.** For a seam of width w against a cut of width b: if 0 < w < b, I(D) = I(D+U) ∩ I(D+V) with h = b − w. If w > b, I(D−U) + I(D−V) works with h = w/2. In both cases the joint decrease has width 0, where there is no cohomology.
- **31.2.** Compatibility with single-axis squares alone is not enough. A null seam gives a counterexample, so the seam condition in the hypothesis is needed.

## 4. From a leg to a cutoff
- **47.2.** On a leg of parameter q, moving the exponent by q multiplies by the label z at every algebraic point z. Interpolating at 0, 1, …, p−1 then gives any scalar on a chosen interval of q (47.3). Checked: those points stay distinct modulo every prime ≥ p, and the output interval has room, since inf E + δa/2 + (p−δ)a < inf E + pa.
- **47.4, integral descent — re-derived.** An operator that vanishes on the leg after inverting p vanishes integrally. If p^r kills it at all levels, then ι∘u_n∘π = p^r u_{n+r} = 0. Here π is reduction from level n+r (onto) and ι is inclusion back (injective), so u_n = 0. The point is that one r works for all n.

## 5. Sections with coefficients (§43)
- The Tate line adds exactly c to the width: the average of Q e^{−t}·log p/(p−1) over phases is c/(p−1) · ∫₀^{log p} e^u du = c. Redone.
- **43.14, transport along an edge.** The pole at p is attained and not only approached, because the comparison map factors through windows of width ε for every ε > 0 and their length tends to 0.
- **43.21.** All of this passes to wide sections as split projective presentations, so it can be tested on one faithful object.

## 6. One lattice for all primes (§§44–50)
This is the part that lets a calculation at 2 bound one at every odd prime.

1. **44.2, 44.3.** Projectors onto any subset of n equally spaced roots of unity, with cost at infinity independent of n. Two moments must vanish on blocks of eight points. Checked: each half cut out by the parity of two or of three binary digits has four points with sum 14, and four such parities separate all eight points.
2. **45.5.** Two grids shifted by coprime amounts give labels Δ, Δ′ with tΔ + t′Δ′ = 1, so no prime can kill both. The leftover part must be far off in all k pairs, a fraction (2/k²)^k. The n^m input tuples cancel the factor n^{−m}. Redone.
3. **46.1.** An operator that preserves images of seams commutes with the whole period ring. The key bound is ℓ(im T^a) − ℓ(im T^b) ≤ ℓ·(b−a)/a, because successive losses decrease. Redone.
4. **48.3.** A short piece of arbitrary data at infinity extends to a section, up to e^{−u}. The error after removing the second axis is d^{−1/4}·√c·d^{3/2}·d^{−1} = √c·d^{1/4}. Redone.
5. **49.4, inverting a long product — re-derived.** M = ∏(1 − g_i) is inverted in blocks, with n+1 possible positions j for the walls. At step i the bad intervals start at the walls and have length T₀c_i. For fixed i the walls of the n+1 choices are spaced T₀c_i apart, so each step excludes at most one j. With n steps, some j is always left. Then ΣP_jMQ_j = 1.
6. **50.3, descent — re-derived.** See below.

**50.3 in full.** We have integral R_i and D_i such that P_i = R_i/D_i is nearly a projection onto V_m, for m in a growing list. Two projections onto the same image can have different kernels, so P_i need not converge. The recurrence is

  Q_i = P_iQ_{i−1} + P_i(1 − Q_{i−1})P_i.

- If P, Q are exact projections onto one image, PQ = Q and QP = P, so the right side is Q + P − QP = Q.
- Q_i factors through P_i on the left, and Q_i − 1 = (1 + P_i(1 − Q_{i−1}))(P_i − 1). Expanding confirms it.
- With a_i = ∏D_j², both a_i²(Q_i² − Q_i) and a_{i+1}(Q_{i+1} − Q_i) are sums of products in which one factor lands in V_m and the next kills V_m. Their normalized length is O(e^{−2i}).
- Reduction loses little rank (50.1). So the ranks of Q_{i+1} − Q_i are summable, and Q = lim Q_i is an idempotent of rank ν_p, **for every p**. That ν_p does not depend on p is a conclusion here, not an assumption.
- Put J = L ∩ ker(1 − Q). To get J/m ⊆ V_m when p divides a_i, multiply by a_i, which embeds (L/m)/V_m into (L/m′)/V_{m′} with m′ = m·p^{ord a_i}. This needs V_{m′} ∩ L/m = V_m, which follows from exactness of 0 → V_m → V_{m′} → V_{m′/m} → 0 inside the same sequence for L.
  The image of the part of J fixed by all later Q_i has raw length O(e^{−2i} log m′) → 0, since log m′ grows only polynomially in i. So it is zero. Equal lengths give equality.

*Where it could have failed.* If the readings at p and at q had different normalized lengths, no such R_i could exist, because R_i is one integral matrix for the whole list. So the content lies in 50.2, which builds R_i from 48.3 and 49.6 with one arrow for the whole modulus N. That uniformity was followed through each step.

## 7. Infinity (§§55–56)
- **55.6.** Delay intervals add, and rate budgets compose as max(K₁, e^{−inf I₁}K₂). Redone from the Lipschitz bound for s_I.
- **56.1.** Adding one binary digit at a time gains 2^{−r} at step r. Keeping a fixed extra length η in every interval is what stops the derivative bound from cancelling that gain.
- **56.3.** The coefficients of exp(−t g(w)) decay like exp(−c k^{1/4}). The paper also shows that 1/4 is best possible.

## 8. The local scale (§§69, 72, 73)
- **69.15.** Restricting a seam to its branches loses Σ_{i<j}(I(P_i,P_j) − r_ir_j). With C(u) = ux − u²/2, C(r+s) − C(r) − C(s) = −rs. Redone. The loss is zero exactly when the branches are separated already in tame inertia. The example at p = 3 (values 3 and 1, total (1+2θ)rs) was rechecked from the lower breaks of Q₃(ζ₉).
- **72.2, a measure on inertia has a well-defined ideal — re-derived.** Add a uniform mass a/(1+u) to the larger of the two measures. The mean similarity against the uniform measure is exactly 1 + u, because each term ∫[I:I^v]·1[same coset]dv averages to 1. So the gain is exactly a, and the distance is at most a·‖P_u − Q_u‖ + 2a²/(1+u).
- **72.6.** The scale is the valuation p/(p−1) of the cyclotomic parameter. At level pⁿ this is 1/φ(pⁿ), which matches the index of the wild subgroup in inertia.
- **73.4.** Teichmüller lifts are recovered exactly from approximations modulo p. In (A+D)^{p^j} the binomial coefficients vanish modulo p^m unless v_p(u) ≥ j − m + 1, and D^u moves far to the right. Redone.

## What it still rests on
- **From paper I:** frames, disjointness, propagation, forests, energy formula (all read, see the paper I pages).
- **Not read here:** the parts of paper II that Theorem 26.3 does not use (§§12–23, 32–33, 51–54, 57–68, 70–71, apart from single statements). The two theorems on the local scale that use §§70–71 (72.6 and 73.5) were read, but Theorem 26.3 does not need them. It uses only the lemmas 72.2, 72.3, 72.5, 73.2 and 73.3.
- **Classical inputs used as cited:** fields of norms, tilting modulo p, upper numbering and Herbrand's theorem, Auerbach bases, Hermite interpolation.
