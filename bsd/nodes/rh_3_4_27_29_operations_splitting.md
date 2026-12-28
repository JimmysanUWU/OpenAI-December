# RH §§3.4.27–3.4.29: operations on the observed tuple, vanishing of entropy, splitting (round 254)

These sections prove the entropy calculus that RH §3.4.26 states and Ш cites. The steps are deductions; each one is
checked below, and the explicit constants are tested in `tools/rh_3_4_27_29_operations_splitting.py`.

## §3.4.27

1. **Subadditivity.** F(1, 1) ≤ F(1, 0) + F(0, 1) because F is sublinear, i.e. convex and positively homogeneous:
   F(x + y) = 2F((x + y)/2) ≤ F(x) + F(y). A copy at zero is free, so F(1, 0) and F(0, 1) are the single entropies.
   *Sound.*
2. **Comparison through a recipe.** (u, 1) = (u, 0) + (0, 1), so subadditivity gives G(u, 1) ≤ G(u, 0) + G(0, 1).
   Since G(0, 0) = 0, this is G(u, 1) − G(u, 0) ≤ G(0, 1) − G(0, 0). *Sound.*
3. **Merging preserves aligned entropy.** At zero test displacement the pressure is linear in the shift s (readiness).
   By §3.4.19 the same linear term separates off with the test copy present, so it cancels in the increment. *Sound,
   given §3.4.19.*
4. **Reveal: the linearity lemma.** The text says the response is "sublinear in the two motions and linear on [two]
   lines; since these lines span the plane, the response is linear". Proof: let ℓ be the linear map that agrees with
   the response f on the two lines. Then h = f − ℓ is sublinear and vanishes on ±v₁, ±v₂. For x = a v₁ + b v₂,
   subadditivity gives h(x) ≤ h(a v₁) + h(b v₂) = 0, and 0 = h(0) ≤ h(x) + h(−x) ≤ h(x), so h = 0.
   **Linearity on whole lines (both signs) is needed.** Controls: x₁ + |x₂| is linear on one line only, and
   max(x₁, x₂, 0) is linear on rays only; neither is linear. Then the motion (u, v) = u(1,1) + (v − u)(0,1) gives
   u e(X) + (v − u)e(f), and v = 0 gives the residual entropy e(X) − e(f). *Sound; Shannon check H(X | f) = H(X) − H(f).*
5. **Ruzsa-type inequality.** With C independent of (A, B): (A + C, B − C) determines (A + B, A + C), which gives the
   first inequality. For the second, reveal A + B first. Its residual is still independent of C, so the second reveal is
   a sum of independent variables, and e(S + T) ≥ e(T). *Checked on random laws over Z/m, m ≤ 7. Control: with C = A
   the second inequality fails, so independence is used.*

## §3.4.28

6. **Vanishing criterion.** If the first n digits have minimum valuation b > 0 on a shell (a, pa), choose s with spa ≤ b.
   Contractivity gives the depth bound on every subband, and §3.4.17 gives goodness through n digits. *Sound.* The
   component step "raising the uniformizer to the ramification index gives p times a unit" holds in any Eisenstein
   presentation; checked on x^e − p and x^e + px − p.
7. **Micros.** A test that holds at every internal index holds simultaneously, by the ultraproduct argument. Sums over
   partitions are finite coordinatewise. Refining a strictly interior band by micros gives the equivalence on bands.
   *Sound.*

## §3.4.29

8. **Side copies.** Writing h = g·H and b = s g·u_j: h + b − max{h, b} = min{h, b}, and min{h, b}₊ ≤ h₊1_{b>0}. With
   the copying bound this gives a loss of at most √(2π) Σ log M_j E[(g·H)₊ 1_{g·u_j>0}]. The normalization is right,
   since √(2π) E[(g·H)₊] = 1: a side copy along H itself costs at most log M_j. *Checked.*
9. **Slope law.** Weighting by g_H on g_H > 0 gives the angular density ½cos θ dθ and the slope density
   ½(1 + t²)^{−3/2} dt, of mass 1 and maximum ½. *Checked symbolically and by Monte Carlo.*
10. **Splitting.** The direction (X − aH) + εH = X − (a − ε)H confines the first summand to slopes ≤ a − ε, and
    −X + (a + ε)H confines the second to slopes ≥ a + ε. The contributing slope sets are t > a − ε and t < a + ε. They
    cover the line and overlap in an interval of length 2ε, and the density is at most ½, so the total weight is at
    most 1 + ε. The loss is (1 + ε)log(m + 2B) − log m = log(1 + 2B/m) + ε log(m + 2B) ≤ 2B/m + ε(m + 2B). With
    m = ⌈10B/δ⌉ and ε = δ/(4(m + 2B)) this is at most δ/5 + δ/4 < δ. *Checked over a grid: worst loss/δ = 0.23.*
    The margin ε is what leaves room for the cuts at ±1/N. With ε = 0 the two confinements meet at slope a.
11. **Compactification.** The two tails beyond slope T weigh 1 − T/√(1 + T²) ≤ 1/(2T²), using (1 + x)^{−1/2} ≥ 1 − x/2.
    With T = 1 + q(2B + 1)/δ, the loss is q log(2B + 1)/(2T²) ≤ q(2B + 1)/(2T²) ≤ δ/(2T) ≤ δ. *Checked symbolically
    and over a grid.*

**Verdict:** no gap. The constants in §3.4.29 hold with room to spare: the splitting loss uses under a quarter of δ.
The one step worth stating more fully is the linearity lemma in step 4, which needs two-sided linearity on the two
lines; the paper's motions are along whole lines, so it applies.
