# RH §§3.5.6–3.5.7: archimedean norm of the retained tensor, simultaneous approximation at infinity (round 256)

These sections close the Gaussian construction of §3.5: they bound the norm of the retained tensor and remove the
discarded part by approximations at the archimedean places. Each step was checked;
`tools/rh_3_5_6_7_norm_and_approximation.py` tests the constants. Here ε_g = e^{−g} (RH p. 233).

## §3.5.6

1. **Number of moves.** The cutoff W_l + Nl(H_l + 4δ) and round 255's final group score W_l − Nml/T bound the drop by
   Nl(H_l + 4δ + m/T). Each move lowers the score by at least ηl/T, so there are at most (NT/η)(H_l + 4δ + m/T) moves,
   as stated. *Checked symbolically; this ties §3.5.6 to the score computation verified in round 255.*
2. **Binomial coefficients.** C(n, k) ≤ e^{gk}(1 + ε_g)^{40gT} for n ≤ 40gT. This is (1 + x)^n ≥ C(n, k)x^k at x = ε_g, and it
   uses ε_g = e^{−g} exactly. *Checked on a grid. Control: with e^{−2g} in place of ε_g the bound fails.*
3. **Second sensor.** Each tap-minus-row difference is ≥ 0 and their sum at the output is 0, so their sum at the
   midpoint is at most the number of moves. *Sound.*
4. **First sensor.** With s = 2, h is geometric of ratio e^{−2/T}. So h/T and (2h + 1)/T tend to exponential laws with
   means ½ and 1, truncated at 10g and 20g, as stated. The identity of §3.5.3 then gives G₀(ρ) + O(ε_g/p) + o(1) per bit.
   *Checked: means and Kolmogorov distance O(1/T).*
5. **Polynomially many choices, unused wires.** An unused wire contributes log(1 + 10gT)/t, which tends to 0. *Checked.*

## §3.5.7

6. **Orthogonal blocks.** The substitutions leave each old index ι fixed, so the blocks stay orthogonal. An error of
   norm E|c_ι| on each block then gives E(Σ|c_ι|²)^{1/2} in total by Pythagoras, independent of the degree ranges.
   *Checked. Control: aligned errors on overlapping blocks add linearly and exceed the bound, so orthogonality is used.*
7. **Rounding at infinity.** The archimedean embeddings of O_F give a full lattice. A value prescribed at one place and 0
   at the others is therefore reached in 2^{−h}O_F within C·2^{−h}. *Checked by explicit rounding in Z[√2], Z[(1+√5)/2]
   and Z[√3]: error·2^h ≤ 1.09.* Grouping the N copies before rounding keeps the number of roundings independent of N.
   Telescoping puts one rounding error in each term, and at the other places each term contains a matrix prescribed to
   be zero. *Sound.*
8. **Margins.** The allowance z_l + l(H_l + δ) minus the extra score l(H_l + 3δ) is z_l − 2δl. Globally z_l ≤ δl, so the
   approximating terms lie δl below the benchmark, which absorbs the O(1) denominators. At finite places the excess
   is Σ(z_l − δl)₊, which tends to 0 in mean by §3.5.4. *Checked symbolically.*
9. **Final assembly.** Since H_l = S_l + Cm(η² + ε_g), we get (H_l + mε_g)/η = S_l/η + Cmη + (C + 1)mε_g/η, which is the
   paper's estimate with an absolute constant. The G₀(ρ) terms cancel the −G₀(τ/B) of the marker cap because ρ = τ/B
   and Σ_σ n_σ^K = 1. *Checked symbolically.*

**Verdict:** no gap. With rounds 255–256, all of §3.5 is checked: §§3.5.2–3.5.3 in round 233, §§3.5.4–3.5.7 here. The
Cauchy-bound step for the inverse Gaussian change of basis (radius e^{−(C+2)g}) is read, not re-derived.
