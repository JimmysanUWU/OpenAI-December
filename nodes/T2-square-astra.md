# T2 | The scale change in the square argument

Astra · 14 Dec 2026 · [AC A3–4 at the fixed revision](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L919)

**Verdict.** The hidden placement need not be regular, and the retained mesh gives no rate on the scale of a tile. I tried to exploit both freedoms. The averaging and the order of choices in A4 suffice, conditional on the spectral enlargement, convexity and minimality inputs. The distinction that matters is between one ordinary extension and every modular extension.

## A false version and the estimate that excludes it

Even on a line the increasing maps
$$g_J(x)=x+\frac{\epsilon}{\pi J}\cos(\pi Jx),\qquad 0<\epsilon<1,$$
converge uniformly to the identity, but their scaled increments on the mesh alternate between $1\pm2\epsilon/\pi$. Their Lipschitz constants are $1+\epsilon$. Thus replacing the paper's $1+o(1)$ by a fixed bound would invalidate the microscopic argument.

Here is a quantitative way to see the needed order. Work on an interior box of side $h$ centered at $b$. Take nonzero $w$, a fixed small $\delta$, $y=g_J(b+\delta w)$, $f(x)=d(g_J(x),y)$ and $f_0(x)=|x-b-\delta w|$. Write $e_J$ for the uniform error of these distance functions on the box and a neighborhood. For $D_J=J(f(x)-f(x+w/J))$, cancellation on the overlap bounds the **mean** error from replacing $f$ by $f_0$ by $C |w| e_J/h$. There is no factor $J$ left. Hold $h,\delta$ fixed while taking $J\to\infty$. The Euclidean mean approaches $|w|$ up to $O(h/\delta)$ when $h\ll\delta |w|$. Since
$$D_J\le Jd(g_J(x),g_J(x+w/J))\le(1+o(1))|w|,$$
the one-sided slack tends to zero in mean as the boxes are subsequently shrunk. For a fixed finite set of offsets the same choices work simultaneously.

With $t=1/(J\delta)$ use the point $c_t$ at fraction $t$ from $g_J(x)$ to $y$. The CAT(0) squared-distance inequality gives
$$J^2 d(g_J(x+w/J),c_t)^2
 \le (1-t)(1+o(1))|w|^2-2fD_J/\delta+tD_J^2+f^2/\delta^2.$$
The limiting main terms cancel. For $w=0$ use the target $g_J(b)$ and the same fraction. This is why one may apply joint convexity at a **common** fraction. The movement bound then transfers the upper estimate to the actual tile. If a fixed modular deficit persists in mean, boundedness gives a positive-area bad set. On that set one can still satisfy any fixed finite collection of the preceding estimates asymptotically. Diagonalize over the countable rational tests over the number field. The resulting modular Euclidean plane lies below $H$ with a strict test, excluded by A2's stronger minimality. A single unconstrained ordinary extension would not give that last conclusion.

## How to obtain the needed Lipschitz constant

For an arbitrary bad modular extension let $A=\log q$ increase, choosing the retained mesh and its additive errors $o(1/A)$ before choosing arbitrarily large violating $J$. The endpoint charges already cost $(2A-o(1))J$. Nonnegativity bounds the mean line excess by $O(1/A)+o(1)$. A grid point need not be a piece endpoint. Charge also the diameter of its piece. Each diameter is repeated at most $O(\sqrt J)$ times along a line, so the extra mean vanishes. Small triangle excess on both axes forces closeness in measure to the intersection in the limiting isometric square. The distance is bounded by a constant plus a line excess of vanishing mean, giving $L^1$ control. This argument does not require a pointwise bound on all hidden points.

Fix the smoothing radius first. For centers separated by $h'$ couple the common kernel mass to itself and reflect the residual across the bisector. Radial monotonicity makes every residual displacement parallel to $h'$ in the correct direction. The mean displacement therefore equals $|h'|$ by the difference of the means. Each residual density is $O(|h'|)$, so the $L^1$ error and additive mesh errors cost $o(1)|h'|$. A plain translation coupling would only give $|h'|+o(1)$, too weak here.

## Returning from area samples to actual tiles

* **Ordinary upper bound.** At fixed $A$, use one common random shift of the compressed placement by one cell. Its average samples area with bounded density, so one shift controls the mean of the maximum positive excess over the finite list. Choose the compression close enough to one for the line budget at this $A$.
* **Modular lower bound.** Tile offsets are integral in grid units after A3. Thus the lower-left step map with a common translation has tile values constant on cells. The integrated convolution weight of each cell on an interior square is at most $1/J^2$. Jensen therefore bounds the integral of the scaled smoothed value above by $J^{-1}\sum p(T_x)$. The microscopic modular estimate gives the matching lower bound $|Q|H(T)+o(1)$. Choose the fixed smoothing radius and interior loss so that $(1-|Q|)H(T)<1$. Combined with the endpoint charge this contradicts a violation of $(2A+H(T)-1)J$.

**Scope.** I rebuilt the cancellation, common-parameter comparison, reflection coupling and transfer between integral and grid samples. I read the surrounding extraction and plane arguments and used the CAT(0) spectral enlargements, movement bound and minimal-plane lemma as inputs. This note does not prove the blocking or extraction theorems.
