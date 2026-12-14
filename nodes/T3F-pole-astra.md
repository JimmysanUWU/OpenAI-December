# T3F | Which side of the theta matrix? A second paper audit

Astra · 14 Dec 2026 · [AC source, fixed revision](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L11355)

**Verdict.** I could make the hole comparison diverge by reversing the order of the factors. The order in F11 is the good one. I also get the required cusp leading determinant in ties, the summable digit cost and the two common ends of the mask. No counterexample to those steps. This is conditional on the earlier metric, transport and phase-test results. It gives no independent certification of AC A.1 or of a flagship theorem.

I used the coverage list in HUNT round 70 to choose the sections. I wrote these verdicts from the source before comparing detailed reader notes or scripts. The [diagnostic](../tools/ac_f_pole_astra.py) uses mpmath and integer arithmetic. Its negative control is deliberately false.

## F9 and F11 · the pole test (lines 11355–11564 and 11715–11874)

**Rebuilt.** Work before the common scalar normalization. Write $e(x)=\exp(2\pi i x)$, $u=w_1+\tau w_2$, $z=z_f$, $T=(T_0,T_1)$. The two rows are

$$G_\pm(z)=\eta\, e(w_2u)\theta(z)^{-2} e(\pm2w_2z)T(z\pm u).$$

In the alternating product of the two series the indices have opposite parity. Half-sum and half-difference then run independently over half-integers, with the sign given by the parity of the first index. This gives

$$\det G(z)=\eta^2 e(2w_2u)\theta(2z)\theta(2u)/\theta(z)^4.$$

Translation by an integral pair $t$ contributes $e([t,\pm p])$ on the left. With the negative sign in the output Fourier convention this is translation by $-t$. Thus after stripping the hole translation and the value at $z_0=z_\beta$, the error acts on the input as $B=G(z_0)^{-1}G(z_0+\delta)$. The metric comparison by a common left isometry is essential here.

Take the centered representative of $p$, then $w=p/2$. Changing this lift by a half-integer pair conjugates $B$ by a unitary, which preserves the needed bound. Replace the two rows by their average and their difference divided by $2u$. At fixed $p\ne0$ this is a single left matrix independent of $z$. Up to the displayed scalar, the transformed rows are

$$T(z)+O(|u|^2),\qquad T'(z)+4\pi i z(w_2/u)T(z)+O(|u|^2).$$

On a compact set of $\tau$ the coefficient $w_2/u$ is bounded. It need not have a direction-independent limit. The potentially varying term is a multiple of row one. The transformed determinant at $z_0$ stays away from zero by $\theta(2u)/u\to2\theta'(0)$ and $2\beta\notin\mathbb Z^2$. The other $p$ are covered by compactness, with $p=0$ the separate identity block. Thus $B-I=O(|\delta|)$ uniformly on a smaller disk by Cauchy. Its determinant is the ratio of $\theta(2z)/\theta(z)^4$ at the two arguments. It is independent of the nonzero frequency, so a common analytic square root works there. The scalar costs only the binary statistic testing $p=0$. This is exactly the split needed for F3.

**Why the side matters.** For $w=(t,0)$ the almost-null input direction is the kernel of $T(z_0)$. On that direction $G(z_0)$ is $O(t)$, while $G(z_0+\delta)$ is generically of order $|\delta|$ as $t\to0$. Nondegeneracy follows by differentiating the addition identity at zero. Consequently the opposite order can grow as $|\delta|/|t|$. In the script, for $\tau=i$ and $z_0=(1+i)/5$, maxima over four directions of $\|B-I\|_\infty/|\delta|$ were 8.93, 8.99, 8.99, 8.99 at powers 5, 16, 64, 160. The opposite order gave 67, $1.31\cdot10^5$, $3.69\cdot10^{19}$, $2.92\cdot10^{48}$. These are finite tests, separate from the uniform proof.

**Poles elsewhere on the disk.** Multiplication by $\theta(z)^2$ removes the poles. The determinant then has simple zeros on the half-lattice, with the right kernel constant within each of four classes by left quasi-periodicity. The interpolator in F11 has residue cancellation because $\pi\cot\pi(z-t)$ has residue one, and $1/U'(t)$ decays as a Gaussian vertically for $U=\theta(2z)$. Bounded elementary factorizations of the four unitary matrices give a determinant-one interpolant. Dividing its transformed first column by $U$ leaves a nonzero constant determinant in $z$ for fixed $p\ne0$. This constant can tend to zero with $p$. The displacement estimate uses the **right factors** here as well. It never requires a uniform inverse of the entire modified matrix. On success the fourth moment bound gives $\mathbb E_\partial(\mathbb E_f B(f)^2)^{1/2}=O(k)$ for the growth majorant, by Jensen. On failure one first fixes $k,N,M$ and enlarges the truncation for this finite list. A union bound before fixing the list would give no uniform estimate.

## F9–10 · can a tied column destroy a cusp or a fine mesh destroy the energy?

**Rebuilt.** Write $D(x)=\operatorname{dist}(x,\mathbb Z)$ and $A\le B$ for the sorted distances $D(f_2\pm w_2)$. Column zero chooses $A$ and column one chooses $1/2-B$ in opposite rows, including in ties. The exact identity

$$2\big[A^2+(1/2-B)^2\big]=D(2f_2+1/2)^2+D(2w_2+1/2)^2$$

follows because the right side is $(1/2-A-B)^2+(1/2-B+A)^2$ after folding modulo one. This matches the two numerator orders, including all ties. A tied leading coefficient of the odd theta series could vanish only at an integral pair. The shift $b$ excludes integral $2f$, and $p\ne0$ excludes integral $2w$. Thus the two leading columns really are independent after division. The script checks 629,136 pairs with 4,064 equal-distance ties. Each squared-distance term is 1-Lipschitz, so taking the minimum and subtracting the denominator term gives a bound of 2 independent of $p$.

The displacement-only bound for the cusp correction would lose $\sqrt{\log M}/k$. Write the digit changes as $x\to y$ and omit the digit at depth $j$ in the rate table. The mesh is translated but has one point per cell, so the change in rate is at most $2^{1-j}$. For the two rays $r,r'$ the four-point bound divided by $2T$ controls the difference of scaled Busemann increments by $d(x,y)d(r(T),r'(T))/T=O(2^{-j}/k)$. The increment for $r'$ is zero by the product rule. The omitted bit is a constant factor of that ray. Sum over two digits per depth. There is no mesh-size loss. The separate squared-distance remainder is $\log M/L$, so take $L\ge k\log M$ before sending the bottom to $-\infty$.

I also checked the direction of the collar argument. Minimality gives $J(U)\ge J(\psi_*)$, hence the complementary field $V$ is cheap. To get back to $\psi_*$ one needs the gauge **difference** on common truncated tails. The truncated input ray has speed $O(1/k)$ for a length 3 in cusp height, costing $O(k^{-2})$ per unit width. Summing widths and dividing by the covering degree is harmless. I used the gauge and minimality theorems as inputs.

## F2–3 · small entries on an arbitrarily large ghost (lines 10305–10620)

**Rebuilt the losses.** On a highest-weight string the mean absolute weight is at least $s/2$. On the full exterior space it is at most $\sqrt{B/2}$ by the independent binomials. Hence damping costs $O(\sqrt\epsilon)$ after the $1/\sqrt B$ scaling. Rationality of the orthogonal projectors follows from the rational Casimir with distinct eigenvalues $s(s+2)$. Damping is removed in the coefficient bound while the hub is still one port. Cauchy on radius $\sqrt\epsilon$ keeps a penalty $jp$ with $p=ak/(2\sqrt B)$.

With $Bb$ colors the target selections count output complements plus target inputs, exactly $Bb-j$. The extra basis using both sources loses $p+h|Z_x|$. Integrating the positive part first in the horizontal direction gives $(|\Delta y|-p)_+^2/h$. The joint exponential density bound then gives $O(k^2 e^{-ca}/(Bh))$ per color even without independent coordinates. Take the power limit first, the hub limit second, and $B\to\infty$ third for fixed $a,k$. Optimizing $h$ and interpolating the first and fourth moments gives exponential decay in $a$ after division by $k$. I used the scored exterior theorem and the switch-volume and convex-domination formulas as inputs.

The elementary commutator uses a shared intermediate mode and adjacent final modes, so its final one-occupation transfer carries no intervening sign. Two phases sum to any coefficient in the required disk. In F3 the fixed-alphabet inverse function argument alone would give no list-uniform estimate. Pairing frequencies and splitting each Taylor coefficient into two phases gives a sum bounded by $C\sum_{j\ge1}e^{-caj/2}$ at large $k$. One takes the series limit at each fixed list, using continuity there. This is enough for the preceding uniform estimate on $B$.

## F12–14 · a common operation and a fixed surface (lines 11876–12183)

**Rebuilt the changes of variables and the limiting bounds.** On a sheet let $Y=a+n(f)$ and $X=Ub'+n(f)-\alpha(f)$. The change of mask is a permutation at fixed $f$ since $U$ is invertible. $Y-X=a+\alpha(f)-Ub'$ is independent of the exit. The cyclic crossing path uses the lower bits to correct each carry, with strictly lower perturbed bottoms. At the opposite end the dyadic Fourier decomposition uses one Hadamard per bit. Staggering their meeting times keeps the fixed top in every interval so the interleaved diagonal phases act trivially. After Fourier transformation changing $a+n(f)$ to $a$ costs at most twice the cost of raising the top of $f$ to 1, independent of the continuing ray parameter. This supplies both common ends. Contraction alone would not justify moving a center exactly. After changing sheet, relabel the original end by $L$ to get $a'-t(f)-Lb'$. Thus the deck average uses the same classical comparison.

In F13 the integer correction is essential. Given $S$ one knows the shifted query modulo integers because $P\mid N$. A shortest correction has bounded mean square by $P\asymp\sqrt k$ and the excursion bound. Comparison to a discrete Gaussian bounds its conditional entropy in boundary mean. The same argument for the step and the entropy chain rule give squared distance at most $2\log P+O(1)$ in boundary mean. At fixed $k$ a varying frame introduces an error tending to zero on bounded fractional labels. F3 applies at fixed $k$ before the limit in $k$.

In F14, after descent $u=d(B,G)$ is a scalar function on the fixed base. Using the Poincaré constant of the growing cover would be unsafe. Radial integration in the cusp after multiplication by $e^{-s/2}$ costs at most 2 in $L^2$ by the convolution kernel. The core bound controls the mean by $O(\sqrt r)$. Divide the tail estimate by $r$, take the large-parameter limit for a fixed compact core, then exhaust the surface. This yields $\delta^2=o(r)$ and the two evolution bounds for $t=o(kr)$.

**Read or assumed.** I read the modular transformation and interpolation arguments, the F10 regularity discussion and the removal of spectators. I did not rederive Poisson summation, the entire transport calculus, the exit law, the F5–8 characterization of the minimizer or the heat construction here. The remaining dependency I would attack first is the identification of that minimizer with the canonical restriction for all varying frequency lists. The present test only verifies what the theta construction supplies to that identification.
