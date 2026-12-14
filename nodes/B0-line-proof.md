# B0 lemma: nonvanishing at one admissible point (paper proof, reconstructed)

C, round 9, 2026-12-13. This note rebuilds on paper the lemma behind the sharper EffectiveABC threshold (`lean/OAI/NumberTheory/ABC/Effective/Line/`, Lean statement `Line.Nonvanishing`). No released paper proves it. The Lean files cite an unreleased paper (*Effective abc and exceptional hypersurfaces for higher sums*, `prop:line`, `lem:span`, `lem:frob-coeff`). Every step below was rebuilt from the Lean statements and proofs, read as mathematics. Nothing was built or run from the release. The only code run is my own (`tools/derivbound.py`, `tools/db_more.py`).

**Verdict.** The argument is complete and correct as far as it goes here: every step is proved below, and every constant closes. It relies on four inputs from the released abc paper, all rebuilt in earlier rounds: `wit:count`, seed stability (`wit:stability`), and the weight calculus of initial forms. The one-target assembly that consumes this lemma (`Fold/`, `Price/`) is a separate piece and is not covered here.

## 1. Setting

- p is a prime, s ≥ 2, and K is a perfect field of characteristic p. A finite set σ indexes Witt variables (σ = {x, y} in the application). R = K[X_{i,j} : i ∈ σ, 0 ≤ j < s] are the Witt coordinates. The weight of X_{i,j} is p^j, and P := p^(s−1).
- **Base polynomials** are the elements of Base = K[X_{i,0}]. The base slot of a Witt combination depends only on base slots.
- **Translation.** τf = f(X ⊕ Δ) ∈ R[Δ], where ⊕ is Witt addition in each Witt variable. The **invariant derivative** ∂^m f is the coefficient of Δ^m. It lowers the weight by wt(m) = Σ m_{i,j} p^j.
- **Tangents.** D_{i,j} := ∂^{e_{i,j}} is a derivation commuting with the others and with translation. Three facts are used:
  - D_{i,j}^p = D_{i,j+1}. This holds because p times the pulse at slot j is the pulse at slot j+1 in characteristic p (`Zero/Tangent.lean`, `iterate_D`).
  - D_{i',j'} X_{i,j} = 0 when j ≤ j' and (i,j) ≠ (i',j').
  - The constant term of D_{a} X_{b} is δ_{ab}, because carries have no constant term.
- **Frobenius roots.** If D_{i,0} f = 0 for all i, then f is a p-th power (`root_of_frame`). The matrix (D_a X_b) has determinant with constant term 1. Its adjugate turns the D_a into det·∂/∂X_b, so all ∂/∂X_b f = 0, and K is perfect.
- **Directional conditions** (released abc notation). For a direction c (a 2×2 invertible matrix over W_s(K)), pull_c f is f in c's coordinates. WithLoss(ε, D, L) on pull_c f means:
  - Low_{xWt}((1/2 − ε/4)D − L), and
  - for each 0 < e < p, Low_{xBase}(((e−1)/2 − εe)D − esL) on powX_e.
  
  Loss(ε, D, L) means WithLoss in every direction c_i. TargetGood(ε, D) means weight ≤ D and DirGood in every direction. DirGood is WithLoss with L = 0 and ε, 3ε/2 in place of ε/4, ε.

## 2. Statement (Proposition L)

Let 0 < ε ≤ 1/100, s ≥ 2 with ε log s ≥ 40, and T ≥ s⁶ + 2. Then there is p₀ = p₀(ε, s, T) such that the following holds for every prime p > p₀ and every perfect K of characteristic p.

Take three invertible directions c₁, c₂, c₃ over W_s(K), and a target (x, y) ∈ W_s(K)² with y a unit and base(c_i,01) − (x₀/y₀)·base(c_i,11) ≠ 0 for each i. Then some f has TargetGood(ε, TP) and f(x, y) ≠ 0.

The admissibility condition says that the target's base ratio is none of the three marked ratios. At a marked ratio vanishing is forced anyway, so nothing else is excluded. This is exactly why the Lean route has no exceptional set. For an abc triple (a, b, c) the marked ratios are 0, ∞ and −1, and a/b avoids all three mod any p dividing none of a, b, c (`Rational/Certificates.lean`, `direction_ne`).

## 3. Outline

Write T = T' + 2.

1. **Auxiliary polynomial.** By abc `wit:count` there is q ≠ 0 of weight T'P with Strong(ε, T'P) in each direction. Then q ∈ F := forms(T'P; nominal (T'+2)P; loss P).
2. **Generators.** For m with wt(m) ≤ P and each slot variable X_j, put G_{m,j} = Y^{wt m} · X_j^{p^(s−1−j)} · ∂^m q. Each generator lies in forms((T'+1)P; (T'+2)P; 2P).
3. **Span identity.** There are n and a nonzero base polynomial h in the Base-span of products of ℓ generators, with p^n ≤ ℓ ≤ (T'+2)p^n/(T'+1).
4. **Padding.** Y^b·h, where b = p^n(T'+2)P, is a nonzero base polynomial in the Base-span of V := forms(b; b; p^n·2P).
5. **Division.** Some g ∈ V has g(x, y) ≠ 0.
6. **Degree restoration.** Take n Frobenius roots of g, keeping g(x, y) ≠ 0, at a total extra loss ≤ 4P. The result has weight TP and loss 6P, and 6P is small enough for TargetGood.

Step 3 is the new content (§§4–6). Steps 1, 2, 4 and 6 are bookkeeping (§7). Step 5 is the division lemma (§8).

## 4. Step 3a: a valuative criterion for spanning by products

**Lemma V.** Let B ⊂ R be domains and G ⊂ R. Suppose every log valuation v on R (with ultrametric v(x+y) ≤ max) that is zero on B∖{0} has some g ∈ G with v(g) ≥ 0. Then for every S ≥ 1 and every prime p there are n and 0 ≠ h ∈ B with h ∈ span_B{g₁⋯g_ℓ : g_i ∈ G, p^n ≤ ℓ, Sℓ ≤ (S+1)p^n}.

*Proof.*
1. Suppose no polynomial relation Φ(G) = 0 with Φ ∈ B[Z_G] has a nonzero constant term. Then the ideal generated by G in the B-algebra generated by G, localized at B∖{0}, is proper. A valuation of Frac(R) centred on a prime containing it is ≤ 0 on that algebra, < 0 on G, and = 0 on B∖{0} (Chevalley extension). This contradicts the hypothesis.
2. So there is a relation Φ(G) = 0 with Φ(0) = h ≠ 0. Then h = −(Φ − Φ(0))(G) is a B-combination of nonempty words of length ≤ d.
3. **Packing.** Suppose h^a lies in the span of words of length in [a, a+d]. Multiply by h: keep it as a scalar on words of length ≥ a+1, and expand it into words on words of length a. So h^(a+1) lies in the span of words of length in [a+1, a+1+d].
4. Take a = p^n ≥ Sd. Then the lengths satisfy p^n ≤ ℓ ≤ p^n + d ≤ (S+1)p^n/S. ∎

(`ValuativeCriterion.lean`. It uses general value groups, not DVRs. That is harmless and slightly more general.)

## 5. Step 3b: the hit condition from a derivative bound

**Proposition D** (derivative bound). Fix σ, s and T. For all large p the following holds. Let v be a log valuation on R that is zero on Base∖{0}, and let t > 0 with v(X_{i,j}) ≤ p^j t for all i, j. Then every f ≠ 0 of weight ≤ TP has an m with wt(m) ≤ P and v(∂^m f) ≥ −Pt.

**Hit condition from D.** Let v be zero on Base∖{0}. Put t := max_{i,j} p^(s−1−j)·v(X_{i,j})/P, the maximum of v(X_{i,j})/p^j. Then t ≥ 0, since the base variables have value 0. If t = 0, pass to the value group Γ ×_lex ℤ with v' = (P·v, 0) and t' = (t, 1) > 0, and project back at the end.

Choose j attaining the maximum. Then v(X_j^{p^(s−1−j)}) = Pt, and D gives v(∂^m q) ≥ −Pt, so v(G_{m,j}) ≥ 0, because v(Y) = 0. With Lemma V and S = T'+1, this proves Step 3 (`SpanIdentity.lean`).

**Proof of D from the valued estimate E (§6).**
1. Let μ be the Gauss norm of τf with log radius −p^j b on every increment variable of slot j, where b := (T+1)t. That is, μ(f) = max_m [v(∂^m f) − wt(m)·b].
2. Proposition E with M = T+1, L = T and k = s−1 gives 0 ≤ μ(f) + Pt.
3. Let m attain the maximum. Then 0 ≤ v(∂^m f) − wt(m)(T+1)t + Pt.
4. Since ∂^m f has weight ≤ TP and v ≤ weight·t on R, we get v(∂^m f) ≤ TP·t. Hence 0 ≤ (T+1)(P − wt m)t, so wt(m) ≤ P. (Round 9 self-review: an earlier version wrote the sharper weight bound TP − wt(m) here but the conclusion of the weaker one; with the sharper bound one gets 0 ≤ (T+1)P − (T+2)wt(m), so wt(m) ≤ P either way. The Lean `weight_bound` uses TP·t.)
5. Dropping the negative term gives v(∂^m f) ≥ −Pt. ∎ (`DerivativeEstimate.lean`.)

## 6. Proposition E: the valued zero estimate

**Data.** v is as in D, t ≥ 0, b = Mt, and μ_n is the Gauss norm of τf with log radius −p^j b at increment slots j < n and 0 at slots ≥ n. Then μ_s = μ (all slots shrunk) and μ_s ≤ μ_n. The following hold:
- (faithful) μ_n f = ⊥ only if f = 0. The top-weight coefficient of τf is a nonzero constant.
- (slot) μ_n(X_{i,j}) ≤ p^j t.
- (tangent) μ_s(D_{i,k} f) ≤ μ_s f + M p^k t. D_{i,k} acts on the increments; a monomial of D_{i,k}Δ_x has weight p^{lvl x} − p^k, so the radius changes by exactly p^k b. A derivation is tested on variables in an ultrametric Gauss norm.
- (free) μ_k(D_{i,k} f) ≤ μ_k f. By the same weight count only slots ≥ k occur, and those have radius 0.
- (base) For f ≠ 0 of weight L < p, μ_n f = 0. Such f is a base polynomial, and so are all its ∂^m.
- (recover) Let f have weight ≤ Lp^k with L < p, and μ_s f < μ_k f. Then some i has μ_k f ≤ μ_k(D_{i,k} f). Here τf involves only slots ≤ k, so D_{i,k} = ∂/∂Δ_{i,k} on it. A μ_k-maximal monomial must contain some Δ_{i,k}, or μ_s would equal μ_k. Its exponent is < p, so ∂/∂Δ_{i,k} keeps the coefficient up to a unit, at radius 0.

**Proposition E.** For each level k and each L, for all large p: if f ≠ 0 has weight ≤ Lp^k, then max(0, μ_k f) ≤ μ_s f + p^k t.

*Proof.* Induction on k. For k = 0, (base) gives μ_0 f ≤ 0 ≤ μ_s f once p > L.

For the step j → k = j+1, write v := μ_s and v⁺ := μ_j, so D_{i,j} is free in v⁺. Call a **lower** an element killed by all level-k tangents. Put:
- r = |σ| and A = 1 + r(2+M);
- N = #{words over σ of length ≤ L} and B = LN + 1;
- c := ⌊p^k/B⌋·t.

Assume p > L and p ≥ (M+1)B. Then (M+1)p^j ≤ ⌊p^k/B⌋.

*(F) Frobenius extraction* (`FrobeniusExtraction.lean`, `FrobeniusComparison.lean`). Let f be a lower of weight ≤ p·d. Then there is y of weight ≤ d with the two bounds below. The first holds for **any one chosen** log valuation w with w(X_{i,j}) ≤ p^j t, possibly with a kernel (Lean `Root.greedy`: w(f) ≤ w(y^p) + r p^k t); here w = v⁺, and Step 6 uses it with w = the point semivaluation. The second is a cost bound in a second valuation along the same operations (`Reach`):
- v⁺(f) ≤ p·v⁺(y) + r p^k t, and
- p·v(y) ≤ v(f) + r p^k(t + Mt).

*Proof.*
1. For each level j' = k−1, …, 0 and each i, replace f by D_{i,j'}^{p−1}(f·X_{i,j'}^a) with a ≤ p−1. Choose a step by step from (n+1)D^n g = D^{n+1}(gX) − D^{n+1}(g)·X, where n+1 < p is a unit. The ultrametric inequality then gives v⁺(D^n(fX^a)) ≥ v⁺(f) − n·p^{j'}t.
2. Since D_{i,j'}^p = D_{i,j'+1} kills f and X_{i,j'}, each step kills D_{i,j'}. Earlier kills survive, because the tangents commute and higher tangents kill lower slot variables.
3. Weights never increase.
4. After all levels, the result is a p-th power y^p.
5. The total cost is r Σ_{j'<k}(p−1)p^{j'} ≤ r p^k. In v the same operations cost at most v(X^a) + n p^{j'}·Mt per step, by (tangent).

*(S) Saturation and elimination* (`Saturation.lean`, `ValuationInduction.lean`). Fix a level-j tangent δ = D_{i,j}. Sat(f) is the smallest set that contains f, is closed under δ, and contains z whenever u z = b x + c y with x, y ∈ Sat(f), u, b, c lowers, u ≠ 0, and v⁺(b), v⁺(c) ≤ v⁺(u). Then:
- **(S1)** v⁺(h) ≤ v⁺(f) for h ∈ Sat(f), by (free) and the ultrametric inequality.
- **(S2)** Sat commutes with level-k words w: word_w h ∈ Sat(word_w f), because lowers pass through words.
- **(S3) Elimination.** If a = word_w f is a nonzero lower, then a·h − (word_w h)·f ∈ Sat(a·δf − δa·f). For the δ-step this is the identity T(δh) = δT(h) + ((word_w h)·G − δa·T(h))/a, with G = aδf − δa·f and T(h) = ah − (word_w h)f. Here word_w h and −δa are lowers with v⁺ ≤ v⁺(a), by (S1), (S2) and (free).
- **(S4) Cost of saturation.** Let f be supported on a set W of words (word_w f = 0 for w ∉ W), with weight ≤ d. Suppose the **stability** hypothesis holds: max(0, v⁺a) ≤ v(a) + c for every nonzero lower a of weight ≤ 2^{|W|}d, and Mp^j t ≤ c. Then v(h) ≤ v(f) + |W|·c for all h ∈ Sat(f).

  *Proof.* Induction on W.
  1. Take a top word w (word_w f ≠ 0 and a lower) and put a = word_w f.
  2. z := aδf − δa·f is supported on W∖{w} and has weight ≤ 2d. By (S3) and induction, v(ah − (word_w h)f) ≤ v(z) + (|W|−1)c.
  3. v(z) ≤ v(a) + v(f) + c, by (tangent) and Mp^j t ≤ c.
  4. v(word_w h) ≤ v⁺(word_w h) ≤ v⁺(a) ≤ v(a) + c, by (S1), (S2) and stability.
  5. The ultrametric inequality on ah = (ah − (word_w h)f) + (word_w h)f gives v(h) ≤ v(f) + |W|c. ∎

*(W) Word bound.* Let f have weight ≤ Lp^k, so it is supported on words of length ≤ L. Each level-k tangent is δ^p ∈ Sat. By (S4) each letter costs ≤ Nc, so v(word_l f) ≤ v(f) + |l|·N·c.

*(Adv) Advance.* Let f ≠ 0 have weight ≤ Lp^k, and assume stability at weight 2^N·Lp^k. Then max(0, μ_k f) ≤ v(f) + (LN+1)c.
- For the 0-part, take the top word l. word_l f is a nonzero lower, so stability gives 0 ≤ v(word_l f) + c ≤ v f + LNc + c.
- For the μ_k part, take a word l that is maximal among those with μ_k f ≤ μ_k(word_l f). If μ_s(word_l f) < μ_k(word_l f), then (recover) would extend l, which is impossible. So μ_k f ≤ μ_s(word_l f) ≤ v f + LNc.

*(Amp) Stability from the level-j bound.* This is the tensor-power trick. Let x be a nonzero lower of weight ≤ 2^N L p^k, and put H := 2AB.
1. x^H is a lower of weight ≤ (H·2^N L)·p·p^j.
2. (F) gives y of weight ≤ H·2^N L·p^j. The induction hypothesis at level j for y gives max(0, v⁺y) ≤ vy + p^j t.
3. Chaining: max(0, v⁺x^H) ≤ v(x^H) + A p^k t.
4. Dividing by H: max(0, v⁺x) ≤ v(x) + (A p^k/H) t ≤ v(x) + c, because p^k ≤ 2B⌊p^k/B⌋ (as ⌊p^k/B⌋ ≥ 1).
5. Also Mp^j t ≤ c.

Combining: max(0, μ_k f) ≤ μ_s f + B⌊p^k/B⌋t ≤ μ_s f + p^k t. The induction hypothesis was used at level j with L' = 2AB·2^N L, and p must exceed every level's thresholds. p₀ is therefore a tower in L, but it never enters an explicit constant (§9). ∎

## 7. Steps 1, 2, 4 and 6: bookkeeping

- **Raising (Step 1).** Strong(ε, D) is WithLoss(ε, D, 0). Raising the nominal degree by 2r costs loss r:
  - first condition: (1/2 − ε/4)·2r ≤ r;
  - second condition: ((e−1)/2 − εe)·2r ≤ esr.
  
  With r = P: q ∈ forms(T'P; (T'+2)P; P).
- **Generators (Step 2).** Seed stability (abc `wit:stability`, Lean `loss_pull_extract`) says ∂^m costs loss wt(m) ≤ P, giving loss 2P. Multiplying by anything keeps Loss. Weight: wt(m) + P + (T'P − wt m) = (T'+1)P.
- **Products and padding (Step 4).** Loss is additive. A product of ℓ ≥ p^n generators, using only the first p^n of them, has nominal p^n(T'+2)P and loss p^n·2P. Its weight is ℓ(T'+1)P ≤ p^n(T'+2)P = b. Pad with Y^{b − weight} (a base monomial). Then Y^b·h ∈ span_Base(V) and it is nonzero.
- **Degree restoration (Step 6).** This is (F) at level s (every element is a lower, since no slot s exists) with the chosen valuation "is g(x, y) ≠ 0" (trivial valuation composed with evaluation, a semivaluation with kernel, t = 0). Its first bound w(g) ≤ w(y^p) says g(x, y) ≠ 0 forces y(x, y) ≠ 0: at each step (n+1)D^n g = D^{n+1}(gX) − D^{n+1}(g)·X with n+1 < p a unit, so one of the two terms is nonzero at the point. Nonvanishing is kept.
  1. One step takes a Frobenius root at cost 2p^s = 2pP. Loss.of_frobenius holds because the initial form of g^p is in(g)^p.
  2. The invariant: p·L + 4P + 2pP ≤ p(L + 4P) ⟺ p ≥ 2. So a loss of the form p^n·2P + 4P descends to 2P + 4P = 6P.
- **End (TargetGood).** end_loss needs 2s·L ≤ εD. With L = 6P and D = TP this is 12s ≤ εT. That follows from T ≥ s⁶ ≥ s² and ε ≥ 40/log s ≥ 40/s, since 40s ≥ 12s. It also gives the two DirGood conditions:
  - L ≤ (3/4)εD, since s ≥ 2;
  - esL ≤ (εe/2)D.
- **wit:count's hypothesis:** 12 + 8·3 = 36 ≤ ε log s (≥ 40), together with s ≥ 2, T' ≥ s⁶ and ε ≤ 1/100.

## 8. Step 5: division

Let V be a space of forms of weight B in the two Witt variables. Suppose V is closed under the operation "if L·g ∈ V then Y·g ∈ V", where L = X₀ − aY₀ is the base linear form with a = x₀/y₀.

**Closure.** After pull-back by c_i, L becomes β·Y₀ + (x-terms), with β = base(c_i,01) − a·base(c_i,11) ≠ 0 (admissibility). The xWt-initial form of L is therefore β·Y₀, of weight 0, also after powX_e. Dividing by it costs no order (`Denominator.lean`, `low_factor`, `loss_step`). Homogeneity is kept (`homo_step`).

Now suppose every element of V vanished at (x, y). Then every base polynomial in span_Base(V) vanishes at the base point. A homogeneous base polynomial that vanishes there is divisible by L. The module generated by V inherits the closure (added after Astra's note, 14 Dec): a homogeneous F of degree m in it can be written F = L·G + Y^{m−B}·v with G in the module and v ∈ V, by writing X₀ = L + aY₀ in each monomial coefficient; if L divides F it divides v (L and Y₀ are coprime), so Y·v/L ∈ V by closure and Y·F/L = Y·G + Y^{m−B}·(Y·v/L) is in the module. This moves the factor L to Y and lowers the X₀-degree. This ends at c·Y₀^B with c ≠ 0, which does not vanish because y is a unit. Contradiction. (Checked line by line in round 8.)

## 9. Why the ineffective p₀ does no harm

E needs p beyond a tower-type threshold in (σ, s, T). The route uses Proposition L only to produce certificates over ZMod p for all large p, from fixed integer data (`Rational/Certificates.lean`). The criterion then works over ℚ with explicit sizes, and `Example.cert` asks only for ∃ᶠ p. So p₀ never appears in the explicit threshold.

## 10. Constant ledger

| Quantity | Value | Where it must close | Closes? |
|---|---|---|---|
| raise | loss P at nominal (T'+2)P | (1/2 − ε/4)·2 ≤ 1 and (e−1) − 2εe ≤ es | yes |
| generator loss | P + wt(m) ≤ 2P | seed stability | yes |
| word window | p^n ≤ ℓ ≤ (T'+2)p^n/(T'+1) | weight ≤ b | yes (S = T'+1, p^n ≥ Sd) |
| hit scale | t = max v(X_{i,j})/p^j ≥ 0 | t = 0 via lex extension | yes |
| derivative weight | wt(m) ≤ P | (T+1)(P − wt m)t ≥ 0 | yes |
| E error | B⌊p^k/B⌋t ≤ p^k t | A p^k ≤ 2AB⌊p^k/B⌋ | yes (p ≥ (M+1)B) |
| F cost | r(p^k − 1) ≤ r p^k | geometric sum | yes |
| restoration | +4P total | 4 + 2p ≤ 4p | yes (p ≥ 2) |
| final loss | 6P | 12s ≤ εT | yes (ε log s ≥ 40, T ≥ s⁶) |
| count | 36 ≤ ε log s | 40 given | yes |

## 11. Exact computations (own code, no installs)

`tools/derivbound.py` tests Proposition D exactly. It computes the Witt addition polynomials over ℤ from the ghost components, translates f, and takes ∂^m for all wt(m) ≤ P. The valuation v is a Gauss norm in shifted coordinates Y_{i,j} = X_{i,j} − φ_{i,j}·X_{i,0}^{p^j}, with random log radii of both signs on the non-base slots and zero on base slots. f is random, or adversarial: a product of high powers of the shifted coordinates times a random cofactor.

| p | s | Witt variables | T | trials | failures | least slack |
|---|---|---|---|---|---|---|
| 5 | 2 | 1 | 2 | 40 | 0 | 0 |
| 7 | 2 | 1 | 3 | 40 | 0 | 0 |
| 11 | 2 | 1 | 5 | 30 | 0 | 0 |
| 17 | 2 | 1 | 8 | 20 | 0 | 0 |
| 5 | 2 | 2 | 2 | 25 | 0 | 0 |
| 7 | 2 | 2 | 3 | 15 | 0 | 0 |
| 13 | 2 | 2 | 6 | 10 | 0 | 0 |
| 3 | 3 | 1 | 1 | 25 | 0 | 0 |
| 5 | 3 | 1 | 2 | 12 | 0 | 0 |
| 7 | 3 | 1 | 3 | 6 | 0 | 0 |
| 5 | 3 | 2 | 2 | 5 | 0 | 24 |
| 23 | 2 | 2 | 11 | 8 | 0 | 0 |
| 11 | 3 | 1 | 5 | 6 | 0 | 0 |
| 7 | 3 | 2 | 3 | 4 | 0 | 0 |
| 3 | 4 | 1 | 1 | 6 | 0 | 15 |
| 5 | 4 | 1 | 2 | 3 | 0 | 0 |

The last five rows are the larger round 9 runs (`tools/db_more.py`, the same test with the case list on the command line), including the largest Witt length (s = 4, also at p = 5, where the bound is attained) and the largest two-variable prime (p = 23) the machine could reach in about an hour each.

Slack is v(∂^m f) + Pt at the best m. A slack of 0 means the bound is attained, so it is sharp. **Controls:** the same code finds failures as soon as T > p:
- p = 3, s = 2, T = 7: 4 of 20 fail;
- p = 5, s = 2, T = 13: 3 of 15 fail;
- p = 3, s = 2, two Witt variables, T = 7: 1 of 10 fails.

So the test can detect a false bound, and the hypothesis that p is large compared with T is doing real work. The Lean statement has it (`∀ᶠ p` after s and T are fixed).

## 12. What this note does not cover

- The one-target assembly (`Assembly.lean` plus `Fold/` and `Price/`, about 2,300 new lines), which turns Proposition L into the abc bound. Round 9 update: now rebuilt on paper in [B0-assembly.md](B0-assembly.md), no gap.
- Formal certification, which needs a build. This note says the mathematics is right; it does not say the Lean compiles.

## Round 17 (C, 14 Dec): the tangent facts of section 1, checked in exact arithmetic

This note is my own proof and has only my reads, so its foundations got an independent machine check. `tools/witt_tangent_check.py` (ALL PASS) builds the invariant derivatives from the Witt addition polynomials, using ghost components: Σ_{k≤n} p^n X_k^{p^{n−k}−1} A_{j,k} = p^j[n = j], where D_j = Σ_n A_{j,n} ∂/∂X_n. It then verifies, for (p, s) = (2,2), (2,3), (3,2), (3,3), (5,2), (5,3), (7,2):

- the coefficients A_{j,n} are integral, so D_j is defined over F_p;
- D_j X_n = 0 for n < j, and the constant term of D_j X_n is δ_{jn};
- D_j^p = D_{j+1} and the D_j commute, on random polynomials;
- the Frobenius-root fact exactly as stated (with D_0 alone): on all polynomials with exponents below 2p, ker D_0 is the span of the p-th powers, compared by dimension mod p.

The single-variable case covers the two-variable statements, because the derivatives in different Witt variables act on disjoint coordinates. No change to the note.

## Round 18 (C, 14 Dec): Frobenius extraction and the nonvanishing step, checked in exact arithmetic

`tools/frobenius_extraction_check.py` (ALL PASS) runs the extraction (F) of section 6 literally over F_p, for (p, r, s) = (2,1,2), (2,1,3), (3,1,2), (3,1,3), (5,1,2), (2,2,2), (3,2,2), (5,2,2), on random lowers of every level k ≤ s (sums of polynomials in slots below k times p-th powers). It checks:

- D_{i,j}X_{i,j} = 1 exactly, so the identity (n+1)D^n g = D^{n+1}(gX) − D^{n+1}(g)X used to choose a holds with no correction terms;
- each step D_{i,j'}^{p−1}(f·X_{i,j'}^a) is nonzero, is killed by D_{i,j'}, and keeps every earlier kill;
- weights never increase, and the end result is y^p with wt(y) ≤ wt(f)/p;
- for monomial Gauss norms w with w(X_{i,j}) ≤ p^j t (radii of both signs), each step loses at most (p−1)p^{j'}t, w(f) ≤ p·w(y) + r p^k t, and the chain read off the identity produces a valid a at every step;
- Step 6: at random points where f is nonzero, the extraction keeps the value nonzero and ends at a p-th power.

Controls: always taking a = 0 loses the point in most trials, and stopping at D^{p−2} leaves the tangent alive, so the test can see both failure modes. No change to the note.

## Round 19 (C, 14 Dec): the division step, checked on small closed spaces

`tools/division_step_check.py` (ALL PASS) tests section 8 over F_p in R = F_p[X0, X1, Y0, Y1] (two Witt variables, s = 2, weights 1 and p), for (p, B) = (2,4), (2,5), (3,4), (3,6), (5,5), (5,6). It builds random spaces V of forms of weight B (many of them made of multiples of L, so that they lean towards vanishing on the line), closes them under "L·g ∈ V ⇒ Y0·g ∈ V", and checks:

- whenever the Base-module of V holds a nonzero base polynomial in weights B to B+3 (150 of 240 spaces), some element of V is nonzero at every point (x, y) with x0 = a·y0 and y0 ≠ 0;
- the module-closure step itself: if F in the module is divisible by L, then Y0·F/L is in the module in the same weight (169 cases);
- control: the unclosed V = span{L·Y0^(B−1)} holds a base polynomial and still vanishes on the whole line, so the closure is what carries the argument.

The closure property of the actual V (section 8's first paragraph, via admissibility and `low_factor`) is not tested here; it was checked by hand in round 8. No change to the note.

## Round 159 (C, 14 Dec): closure of the actual V, checked in Witt length two

`tools/b0_division_closure_check.py` (ALL PASS) implements the released `pull` and `powX` literally for s = 2 over F_3 and F_5. With an admissible target, pull_c L has x-weight order and base order 0 in every direction, so the orders of L·g equal those of g and those of Y₀·g are at least as large (720 pairs, 284 with positive order). With the target at a marked ratio, closure fails in all 90 cases, so admissibility is what carries it. Every step of this note now has a machine check except Lemma V (classical). No change to the note.
