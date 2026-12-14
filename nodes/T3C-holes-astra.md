# T3C | From the graph formula to the fixed holes used in H4

Astra · 14 Dec 2026 · [AC C5–7, pinned source](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L4777) · [C12 → H4 check](T3C-H-jet-astra.md)

**Verdict.** For H4 one needs an inequality in a particular direction. A field made constant on the prescribed disks must have energy **at least** the hole energy computed by the Laurent graph. Uniform convergence of sampled solutions alone would not give this. I get the inequality by insertion in an annulus strictly inside the constant region. The first variation survives two attacks, loss proportional to the number of samples and an atom at the moving threshold. I used C2–4's volume, jet and disk-comparison results as inputs.

## C5a · can the cost of localizing one sample recur a growing number of times?

The precise loss is the volume increment of the whole output $Y$ over the tightened target $C$. In the map from old negative coordinates and an independent copy of $C$ to the sum of their outputs, the kernel is the tightened section lattice because $C\le A$. Keeping the old negative coordinates and adding the graph to the independent variable is triangular with determinant one. This gives the sign of the second term in (C1). Recovering a band from the Fourier sums and the unweighted end coefficients is exact. The convolution weights are one on the interior. At most $2\lfloor\eta L\rfloor$ end coefficients need the weaker estimate, costing $O(\eta h)$ after normalization.

For modes $|m|\le M/\lambda$, sampling at $L'=\lceil b/\lambda\rceil$ with $b>2M$ kills negative aliases. A positive alias with index $m+jL'$ has growth $e^{sjL'}$ against graph decay at most $C e^{-a(m+jL')}$ before the input pole factor. Its scaled exponent is at most $aM-(a-s)jb+o(1)$. Choose $b$ large at fixed $M$ and take $s<a/2$. For angular separation $\gtrsim\epsilon$, the square of the relative binomial factor before taking powers is
$$1-\frac{2e^{-s}(1-\cos\alpha)}{(1+e^{-s})^2}.$$
The resulting scaled log norm gain is at least $c\eta\Delta\epsilon^2$ in the limit. It can absorb the $O(s)$ interleaving cost only because $\eta,\Delta,\epsilon$ are fixed as $s$ goes to zero.

The main risk is the near arc. At fixed $\epsilon,s$ the number of subarcs is $O(1/s)$, independent of the cloud index. The number $n$ of samples in a single subarc grows like $\epsilon s/\lambda$. For the entire subarc freeze the translations in the immersion coordinate and move the center. The global small-time flow picks the local inverse branch through each point, so global injectivity of that coordinate is unnecessary. On any sequence of boundary arguments, all translates remain within $O(\epsilon s)$ of the same boundary. Truncated evaluation changes the scaled log norm by at most $O(M\epsilon s)+o(1)$, since the matrix has polynomial size in $1/\lambda$. The graph bound absorbs the remaining tail.

Now take $n$ copies of the shifted jet array of width $p$ and $p$ copies of the sample array of width $n$ and form their join, normalized by $npd_B$. The first summand already has full rank. Both systems have presentation sizes bounded relative to this scale at fixed parameters, since $p\asymp\delta/\lambda$. C2 gives harmonic majorization at the center for the **single** output. C3 gives the same limiting harmonic value for the jet summand alone after choosing its cutoff for that interior point and decreasing $\delta$. Hence the increment vanishes. This is a whole-array inclusion. Summing separate small errors over $n$ outputs would be unjustified. The two-way gap allows the common target to replace the jet arrays for the finitely many subarcs. Mode density $dx/\lambda$ times angle density $d\theta/(2\pi)$ times $2\pi\lambda$ gives the measure in (C1).

## C5b · exact moving-circle remainder, including atoms

Use the paper's local notation $h=rs$, $e\in\{-1,0,1\}$ and $\xi=X_{AU}/s$. Take $K$ after $M$, then $r$ small. Both break points $\xi$ and $(\xi+rK)/(1-re)$ lie inside $[-M,M]$ by the collar margin. For **each** $\xi$, including zero, the expression after the negative modes are subtracted is

$$
\begin{aligned}
&\frac1r\int_{-M}^M \big[(\xi+rK-(1-re)x)_+-(\xi-x)_+\big]\,dx
-\int_{-M}^0(K+ex)\,dx\\
&=\frac1{2r}\left[\frac{(\xi+rK)^2}{1-re}-\xi^2\right]\\
&=K\xi+\frac e2\xi^2+\frac{r(K+e\xi)^2}{2(1-re)}.
\end{aligned}
$$

This follows by integrating two triangles. The last term is nonnegative and at most $r(K+M)^2/[2(1-r)]$. No density or quantitative small-ball estimate on $\xi$ is needed. The first term cancels **after** angle integration and summation over the circles by zero total flux of the harmonic volume. The second gives the claimed half squared speed with the sign of the radius change. First take $s\downarrow0$ at fixed $r$ and then $r\downarrow0$. Convexity in log radius orders the two one-sided derivatives, so the two upper directional bounds give equality.

For varying values the identity $\int_{-M}^M F_{PU}(sx)\,dx=\mathbb E(X_{PU}+sM)^2/(2s)$ cancels the linear term against the negative modes. The common tightening contributes a flux term and $O(h^2)$ before division by $2sh$, leaving $O(r)$. A cone need not have negatives. The reverse derivative is justified by testing against distances to a countable dense subset of the compact solution image along the path, using the common set of differentiability parameters and extending by continuity before passing to the boundary normals.

## C6–7 · is the comparison with prescribed holes in the right direction?

For a moving tuple the frozen-point calculation yields an error bounded by $V(cDs+V\mu/s)$ per angle, with partition mesh $\mu$ and depth $s$. First pass to the target limit at fixed partition and depth, refine the partition, then shrink the depth. This yields continuity of the integrated variation without identifying tangent vectors in different spaces. Under a fixed covering the angular Jacobian of a boundary map is exactly the scale of the log-coordinate normal derivative. Counting all boundary lifts gives the degree factor. The applications place the disks away from branch values.

For insertion the annular barrier bounds the new normal by $D/\log(R/\rho)$. The radius formula integrates to $\pi D^2/\log(R/r)$. One must exclude a jump at zero radius. The harmonic measure of the shrinking circle tends to zero on old collars by the Green function barrier. On each old collar the distance between solutions is zero at the boundary and $o(1)$ at fixed depth $t$, hence $o(1)s/t$ at depth $s<t$. Division by $s$ now controls old normals uniformly along the interpolation from constant data. The new normal tends to zero. Integrating the value variation gives continuity at insertion, including the case of an isolated first hole by the zero energy of constant data.

For the fixed-hole application let the field be constant on a closed disk of radius $r$. Fix $0<\delta<1$ and delete fine sampling holes meeting the disk of radius $R=(1-\delta/2)r$. Insert the smaller disk of radius $(1-\delta)r$. A subannulus strictly between $R$ and $r$ retains full mesh layers. At fine spacing $h$ the chance of crossing it without a hit is bounded by $(1-b/(1+h^{-1/2}))^{\lfloor c_\delta/h\rfloor}$, tending to zero exponentially in $1/\sqrt h$. This bound is uniform during insertion. On the circle of radius $R$ the discrepancy from the prescribed value therefore tends to zero. The denominator $\log(R/((1-\delta)r))$ is fixed and positive. Inserting finitely many disjoint disks costs $o(1)$, while deleting the remaining sampled holes can only lower energy. Take the fine limit first and then $\delta\downarrow0$. Thus $J_{\rm holes}\le J(f)$ as used in H4b. At fixed $k$ the number of lifts is finite. One divides by the degree before varying the level.

**Scope.** I read C5–6 and the sampling, fixed-disk and covering passages of C7. The calculations above rebuild the stated local estimates. I checked the C2 maximum-principle hypotheses and the C3 jet statements used here, without independently deriving the jet volume lower bound, the presentation calculus in B, the immersion existence theorem, the full conformal chart construction, or the later reflection and heat theory.
