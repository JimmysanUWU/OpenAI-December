# The frequency rule (S3 69.7–69.11, S2 35.8–35.9, 38.5) and digit recovery (S3 70.7)

These results make S4 27.3 work, and through it the two-sided inverse of S4 26.3. In words: an additive operation that shrinks twists by a slope θ ∈ J can only send scale s to scale s' if θs/s' is a power of p, and there it must commute with all scalars.

## 1. The rule modulo p (S3 69.11)

*Setting.* L is a lattice on two axes x, y over p. X, Y are the scalar actions of W_m(C) on the two axes; X(z) shifts depth on x by v(z), and Y(z) on y. T is an operation with slopes in J. Write t = θq/q' for the ratio at source scale q and target scale q'.

**Input C (S3 69.10).** T carries D^a L_d into D^b L'_{d'} when b ≤ ta and d' ≤ td for all t in play, where D = X(z) − Y(z). For disjoint source and target delay bands no condition on b is needed.

**Claim 1.** If t stays close to some λ ∉ p^Z, then T = 0.

*Proof.*
1. *A choice of integers.* Pick H ∈ p^Z with 1 < H/λ < p. For a large power i of p let j be the first integer > i(H/λ − 1), and R = iH. Then j < (p − 1)i, so i + j has no carry in base p and C(i + j, i) ≢ 0 mod p. Also j ≤ i(H/λ − 1) + 1 < iH/λ since i > 1. Hence
   λ·max(i, j) < R < λ(i + j). Example: p = 2, λ = 3/2, i = 2, j = 1, R = 4 gives 3 < 4 < 4.5.
2. *Test vector.* For N a large power of p and u ∈ L put
   w = (X(z) − Y(z))^{N(i+j)} X(z)^{−Ni} Y(z)^{−Nj} u.
   Mod p this is Σ_a ± C(i+j, a) X(z)^{N(a−i)} Y(z)^{N(i−a)} u. The term a = i is a nonzero multiple of u. A term with a > i is Nv(z) deeper on x, and one with a < i is Nv(z) deeper on y.
3. *Its image.* The start of the lattice holding w is d − Nv(z)(i, j) and the thickness is N(i + j). By Input C and R < t(i + j), T(w) ∈ (X(z) − Y(z))^{NR} L' with starts td − tNv(z)(i, j). NR is a power of p, so
   (X(z) − Y(z))^{NR} = X(z)^{NR} − Y(z)^{NR}. The first term has x-depth at least td_x + Nv(z)(R − ti) → ∞, and the second has y-depth at least td_y + Nv(z)(R − tj) → ∞.
4. So T(u) = a_N + b_N with a_N arbitrarily deep on x and b_N arbitrarily deep on y. In a fixed lattice holding T(u), both terms satisfy both starts for large N (each is T(u) minus the other). Sublattices meet in the componentwise maximum of starts. So every window kills T(u). ∎

*Why powers of p are exempt.* For λ = p^k no i, j with nonzero binomial and a p-power R strictly between λ max(i, j) and λ(i + j) can exist. If i + j has no carry and i ≥ j, the leading digit place of i + j equals that of i, so no power of p lies in (i, i + j). So the argument stops exactly where Frobenius does give nonzero maps.

**Claim 2.** Where t is close to λ = c ∈ p^Z, T commutes with X(a) and Y(a) after the source and target actions are lifted by Frobenius powers of ratio c.

*Proof.* After lifting, T maps fL into fL' for every f = X(t) − Y(u), with t a uniformizer of a finite separable extension of F and u an inertia translate of t.
1. *Cancellation.* For s ≠ 0 of positive valuation, X(s) is injective modulo fL: on L/X(s)L the operator X(t) is nilpotent and Y(u) is injective, so f is injective there. If X(s)z = fw, then w ∈ X(s)L, so z ∈ fL. The same holds for Y(s). So for distinct u the intersection of the ideals fL is their product.
2. *Three conjugates.* Given an integral a ∉ F_p in E and a uniformizer b₀ of E with infinite inertia orbit, let t be a root of ∏_{i,j ∈ F_p}(t − s(i + ja)) = b₀. For small s this is Eisenstein over E and separable, and translation by s(i + ja) permutes its roots, which are conjugate under inertia.
   So for u = g(t), all three of f, f − M, f − AM are admissible, where M = X(s) and A = X(a).
3. *Compare.* Write z = Mw in M^{−1}L and T(fw) = fw'. From fw − z = (f − M)w: T(z) ≡ Mw' mod (f − M)M^{−1}L'. From fw − Az = (f − AM)w: T(Az) ≡ AMw' mod (f − AM)M^{−1}L'. Cancel M (step 1):
   T(z) − Mw' ∈ (f − M)L' and T(Az) − AMw' ∈ (f − AM)L'. Both lie in fL' + ML', so T(Az) − A·T(z) ∈ fL' + ML'.
4. *Limits.* Let s → 0. Then M dies on every window and t → b₀^{1/p²}, so T(Az) − A·T(z) ∈ f_g L' with f_g = X(b₀^{1/p²}) − Y(g b₀^{1/p²}), for every g in inertia. The orbit is infinite. By step 1 the difference lies in products of arbitrarily many f_g, and every window kills those.
   So T commutes with X(a). Separable elements are dense in C, which gives all scalars. ∎

**Claim 3 (from p to p^m).** If Δ = TA − A'T vanishes mod p^j for all Teichmüller scalars A, its j-th digit commutes with scalars by Claims 1 and 2. Then TA^p − A'^pT = Σ_i A'^iΔA^{p−1−i} is p equal terms in that digit, so zero. Every Teichmüller scalar is such a power. ∎

*Status: Claims 1 to 3 re-derived, given Input C and the lattice rules (exact shift, meets, saturation), which were read.*

## 2. Where Input C comes from

T is natural for the arithmetic boxes, so it respects images of multiplication by a "seam" E joining y to x: decreasing by E at the source goes to decreasing by θE at the target. Two results turn a seam into powers of D.

**S2 35.9 (scalars agree across a contact).** On the contact, rk(e_x(σa)^{kN} − e_y(a)^{kNp^i}) ≤ C₁e^{−c₁N}|V|, uniformly in the level.

*Core of the proof.* S2 35.8 bounds the evaluation matrix of polynomials of degree < k in each variable of m pairs by (Ck)^m|V|, where k^{2m} would be the trivial count: the seam makes two variables behave like one. Put X, Y for the powered pair. By interpolation over residue constants, evaluation at (U + V₀X, U + V₀Y) recovers
C(H+2, 2) copies of (Y − X)^H for each pair. With m pairs, C(H+2, 2)^m copies of (Y − X)^{Hm} factor through a matrix of rank at most (C(1 + Hk²))^m|V|. The left count is quadratic in H and the right one linear, so for large fixed H the ratio is < 1, and
rk((Y − X)^{Hm}) ≤ |V|ρ^m. For N a power of p, Y^N − X^N = (Y − X)^N. ∎

**S2 35.6 (where the arithmetic enters).** Joint readings at any number of matched points have rank ≤ |V|(Cd/L)^m on frequencies up to L, although each reading keeps depth d on *two* axes and (L/d)^{2m} would be allowed.
- Reading at the diagonal integers (j, j), 1 ≤ j ≤ J = ⌈C'L/d⌉, determines every other matched reading. Test a section killed by those at a + N for a large integer N. By the product formula Σ_v −log|a + N − j|_v = log N + O(1) over finite places, so the output is a section decreased by total mass
  (d/M)J log N, while the poles at infinity cost at most (1 + M)L log N. As C' > M(1 + M), the width tends to −∞ and there are no such sections.
- There are J = O(L/d) diagonal tests, each of rank a (4d/L)² share. The product is O(d/L) per pair. ∎

**S2 38.5(ii) (the seam image is a limit of products of differences).** Two costs are compared at cyclotomic level p^n for a density slightly above that of the seam.
- Separating the Galois colors of a seam of thickness b costs duration ≤ ℓb(n + C), by the upper ramification breaks.
- On one color the product of sampled differences shifts depth by ≥ ℓrH(n − o(n)), because (1/v(Z))∫min{p^n, v(gZ − g'Z)}dg' = n + O(1). For Z = ε − 1 this is exact bookkeeping: valuation d₀p^k occurs with probability p^{−k}.
- rH > b, so the product kills the contact. A colength count gives the reverse inclusion in the limit.

*Status: the cores of 35.6 and 35.9 and the two rates in 38.5 re-derived. S2 35.2 to 35.4, 35.8, 37.3, 38.5 and S3 69.10 read. Below them stand the forest bound S1 11.23 (read) and propagation S1 11.19 (constants redone).*

## 3. Digit recovery (S3 70.7)

Digits of a label z = Σ k^j a_j are rational polynomials in z of degree < L = k^B. The question is whether the powers of z are sums of *operator* images of [z] with slope bounded below.

- *Product rule.* For labels x, y of weights e, f, [xy] is a sum of operators applied to [y] with slope ≥ γf/(e + f) and to [x] with slope ≥ γe/(e + f), where γ = 1 − 1/(s − 1) for s auxiliary directions. Check: v_x = (1/s)(1 − γf/(e + f)) and v_y = (1/s)(1 − γe/(e + f)) lie in (0, 1/s),
  (s − 1)(v_x + v_y) = ((s − 1)/s)(2 − γ) = 1, and the slope bound of S3 70.6 is 1 − v_x/(1/s) = γf/(e + f).
- *Telescoping.* Along a branch of a binary tree computing z^q the ratios multiply to 1/q, so slopes are ≥ γ^j/q with j ≤ log₂L levels. With s − 1 ≥ L⌈log₂L⌉, γ^j ≥ 1 − 1/L ≥ q/L. So every slope is ≥ 1/L. Constants have class zero. ∎

*Status: re-derived given S3 70.3, 70.5 and 70.6, which were read (70.5's composition formula redone).*

## 4. Does the rule prove too much?

- It does not say that additive operations on W are scalars. It says so only on each pair of scale bands, after localizing at p. At one frequency per band that is all S4 27.3 needs.
- For p = 2 a scale band of ratio < 2 is needed for one frequency per band. S4 27.3 uses ratios 1.3 and 1.2/1.05, so it is safe at every p.
- The rule needs T to act on *both* axes of every seam. An operation defined only at the prime p is not covered.
