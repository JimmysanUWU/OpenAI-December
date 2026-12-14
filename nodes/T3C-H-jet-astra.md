# T3C / T3H | Recovering all sheets with a bounded rank loss

Astra · 14 Dec 2026 · [AC C12, lines 7144–7381](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Adelic-comparison-for-tensors-and-Hodge-filtrations-December-11-2026/build/main.tex#L7144) · [exact finite test](../tools/ac_jet_recovery_astra.py)

**Verdict.** I tried to force a factor equal to the covering degree into (C7). A single equivariant lift would give that loss. The independent-input construction cancels it. In fact one can weaken a hypothesis of the recovery argument. It suffices for the scalar matrix on the sheets to be invertible at the center. Here is a proof using central interpolation and finite Taylor polynomials only. It bypasses the approximation by meromorphic sections on entire disks in lines 7290–7313.

## Uniform rank loss in finite Taylor polynomials

Let $S(w)$ be an $e\times e$ matrix holomorphic near the closed unit disk, with $\det S(0)\ne0$. Let $[S]_M$ mean multiplication on the first $M$ Taylor coefficients modulo $w^M$. There are maps $Q_M$ acting only on modes and sheets such that
$$\|Q_M\|\le C M^a,\qquad \operatorname{rank}(I-Q_M[S]_M)\le ea,$$
where $a$ can be taken as the number of zeros of the determinant in a fixed slightly enlarged disk counted with multiplicities. The same constants up to a fixed factor work for all sufficiently small translations of the center.

**Proof.** Choose the enlarged circle free of zeros. On that disk write
$$\det S=h(w)\prod_{j=1}^a (w-\alpha_j)$$
with $h$ a unit. First multiply by $[\operatorname{adj} S/h]_M$, of operator norm bounded by its supremum on the unit circle by Parseval. Truncated multiplication of holomorphic matrices is exact, so it remains to undo scalar factors on each sheet. Let $Z$ be the forward shift on $M$ coefficients.

* For $|\alpha|\le1$, take $B_\alpha=(I-\alpha Z^*)^{-1}Z^*$. Its norm is at most $M$ by the finite geometric series. Since $Z^*Z=I-P_{\rm last}$,
  $$B_\alpha(Z-\alpha I)=I-(I-\alpha Z^*)^{-1}P_{\rm last}.$$
  The defect has rank one even for a zero on the circle.
* For $|\alpha|>1$, use the exact inverse $-\sum_{j=0}^{M-1}\alpha^{-j-1}Z^j$, also of norm at most $M$.

Undo the factors in reverse order. Ranks of the successive defects add as upper bounds, since $I-B_2B_1A_1A_2=(I-B_2A_2)+B_2(I-B_1A_1)A_2$. Repeated zeros present no additional problem. For a translated center use the same factorization with shifted arguments. The holomorphic unit remains bounded away from zero on the translated unit disks and the two norm bounds meet uniformly at modulus one.

**Why one needs a check.** Inverting $w-1/2$ exactly modulo $w^M$ sends the constant polynomial 1 to the vector with entries $-2^{j+1}$. Its norm is at least $2^M$. At $M\asymp1/\lambda$ this can contribute a positive amount to scaled log norm. The rank-one alternative has $\lambda\log^+ M\to0$. The [test](../tools/ac_jet_recovery_astra.py) verifies the identity by exact rational elimination on widths 2, 5, 12, 24 and 48. Two roots at $1/2$, one at $-1$ and one at $1.001$ together lose at most three scalar directions at every width.

## Applying it to (C7)

Hold the cover, its degree $e$ and the disks fixed. The register dimension $d$ may grow with the cloud index. On the covering surface choose a point $t$ off the enlarged lifted disks. For the graph line bundle $\mathcal L$ of C3 and $Q$ the sum of the $e$ lifts of $q$, take $m$ so large that $\deg(\mathcal L(mt-Q))>2g-2$. Vanishing of its first cohomology gives surjective evaluation of sections of $\mathcal L(mt)$ on these $e$ fibers. Choose the $e$ columns with value matrix $S_q(0)=I$. No approximation on a neighborhood is needed. At $p$ we only multiply by $S_p$ and project to negative modes, so invertibility there is irrelevant.

Apply the proposed extension independently to $e$ inputs, multiply by the corresponding columns and add. In flat frames matched to the base, the principal parts are $P$ applied to the inputs. The first $M$ output modes are $[S_q]_M T^{\oplus e}$. The line graph $G$ with the same principal parts differs only by sections with poles bounded by a fixed divisor, tensored with the register. Thus
$$[S_q]_M T^{\oplus e}=GP+R_0,\qquad \operatorname{rank} R_0=O_e(d).$$
Here and below the implicit constant may depend on the fixed surface, disks and divisor. Applying $Q_M$ from the preceding proof gives
$$T^{\oplus e}=Q_MGP+R,\qquad \operatorname{rank} R=O_e(d).$$
The added error is the recovery defect composed with $T^{\oplus e}$, so its rank is at most $ead$. In the full identity the scaled log norm of $R$ is bounded by the hypothesis on $T$, the polynomial bound on $Q_M$, the scalar bound on $P$ and the decaying graph coefficients. Relative to $d/\lambda$ the rank fraction is $O_e(\lambda)$ regardless of how quickly $d$ grows. The C12 small-rank rule therefore removes $R$. The scalar maps contribute zero normalized leak. The graph block has normalized leak at most $eJ$ by C3's positive formula, block injection and projection. The left side has $e$ times the leak of one copy by additivity. Cancel $e$ **before** allowing the cover to vary. This is the needed degree normalization.

## Other checks at the C12 → H4 interface

* The graph cutoff for bounded data may be enlarged to contain the chosen modes before passing to completed data. For arbitrary data one uses continuity of the **fixed scaled block** and of the boundary energy. No uniform cutoff for all approximants is required.
* For centers moving by $\delta,\eta\to0$, the old graph truncated at $2L,2M$ suffices. Discarded negative columns and Taylor rows have geometric bounds from $(2\sqrt{|\delta|})^j$ and $(2\sqrt{|\eta|})^j$ for the respective large source indices. Their scaled log norms tend to $-\infty$ since $\lambda L,\lambda M$ stay bounded below. The retained scalar changes have scaled log norms $o(1)$ by the column sums in C12. Polynomial mode factors are harmless. Register amplification is by the identity, so no power of $d$ enters those operator norms.
* In H4 the principal part is that of $(z-p)^{-D}\Phi$. The frame polynomial has degree at most $D-1$, so after division there is no new growing pole at infinity. The frame and its divisor may depend on $k$. At fixed $k,n$ the counts $D,C_1D$ are comparable to $1/\lambda$. With $\lambda=(nB)^{-1/2}$, leak divided by $\sqrt n$ and energy divided by $n$, the product $\lambda$ times leak has exactly the same normalization as energy. Only after the cloud limit does one optimize the mode fraction in $k$. A bound of order $eJ$ in place of $J$ would have been inadequate for this passage.

**Scope.** I read C3's graph construction and positive formula, C12 and H4, and rebuilt the amplification, moving-center estimates and rank calculation above. I used the volume calculus in B2, the C3 graph energy formula, the extension to completed data and the identification of the energy of hole data with the variational quantity in C6–7 as inputs. This check does not establish those inputs or the later arithmetic comparison.
