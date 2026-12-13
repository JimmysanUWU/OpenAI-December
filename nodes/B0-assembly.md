# B0 assembly: the one-target route of the Lean effective abc proof, rebuilt on paper

Round 9, Claude, 2026-12-13. Companion to [B0-line-proof.md](B0-line-proof.md), which proves the lemma `Line.Nonvanishing`. This note covers the rest of the Lean route that no released paper contains: `Effective/Criterion.lean`, `Assembly.lean`, `Price/` and `Fold/` (about 2,300 lines in all, release pinned at 0a7d702). Everything here was read as untrusted data and rebuilt by hand. Nothing was compiled; Jimmy asked for paper verification only.

**Verdict.** No gap. The one-target route is a sound replacement for the paper's many-label assembly (abc paper `sec:assembly`, L3090). The two new arguments, a price transfer lemma and a folding of the transport modulo ℓ^s, each close on paper with room to spare in every constant. Fifteen scale inequalities were reduced to integer comparisons and pass at the smallest admissible parameters (`tools/b0_assembly_constants.py`). The route uses six released library inputs whose paper counterparts we had already checked (§7).

## 1. Where this sits and why it matters

The Lean main theorem reads

```
Main := Rational.log_radical_bound_of_nonvanishing Line.nonvanishing one_target
one_target := Assembly.criterion_of_transport Fold.simultaneous_transport Price.obstruction
```

The released abc paper reaches its effective bound through `sec:assembly`: it needs N = ⌈exp(1000nB)⌉ labels whose heights grow geometrically (h_{i+1} ≥ Λh_i with Λ = 1 + 64m_*/ζ). Those N separated heights are what costs the extra tower levels: the paper's threshold is about five exponentials, the Lean statement's about three (the one mismatch logged in HUNT, round 5).

The Lean route keeps one genuine label, the **target** (label `none`, height T·H), and replaces every other label by a **replacement** indexed by an auxiliary prime ℓ in [H^50, H^100] (label `some ℓ`, height T·X^995). A replacement is built from the target's own data reduced modulo ℓ^s, so it costs nothing new arithmetically. The N separated heights are no longer needed, because the pigeonhole over N steps (§4) only ever inserts the one target.

## 2. Parameters

From `Params.lean` and `ABC/Scale.lean` (Scale σ with S = s, n = k^6):

| symbol | value | role |
|---|---|---|
| s | ≥ 10^10 | Witt length, scale base |
| k | 2^l ≥ exp(s^300) | |
| X | ≥ exp(k^10000) | |
| H | X^1000 | |
| q | H^3 ≤ q ≤ H^4 | multiplicity |
| T | k^6 q / s^3 | so γ·n·q = T with γ = s^−3 |
| Q | k^3 | axis bound |
| primes | ℓ prime in [H^50, H^100] | at least H^90 of them (`primes_card`; corrected from H^99 after Astra's note, 14 Dec) |
| B, m_*, N | s^200, ⌈exp(100nB)⌉, ⌈exp(1000nB)⌉ | as in the paper |
| ζ, λ, κ, c_mask | 1/s, s^−5, s^11, s^20 | |
| height(none), height(some ℓ) | T·H, T·X^995 | |

## 3. The one-target criterion (Criterion.lean)

An `Example` is the paper's loose probe data (released `ABC.LooseProbeData`) with label set {none} ∪ primes, plus integer vectors z_i on an axis set of size at most Q, subject to `Controlled`:

1. z_none ≤ exp(2H/k) and z_{some ℓ} ≤ exp(X^5) entrywise;
2. ℓ^s divides z_none − z_{some ℓ} entrywise;
3. heights T·H (target) and T·X^995 (replacements), and log rows and log columns at most X^5 (corrected after Astra's note: the X^5 cap is only for the log row and column counts); the target saves (its height inequality has the saving ζh); the probes at none and some ℓ are congruent mod ℓ;
4. polynomial certificates hold for infinitely many p.

`Criterion` says no `Example` exists. `log_radical_bound_of_nonvanishing` builds an `Example` from an exceptional abc triple, using `Line.Nonvanishing` for the saving (that step is B0-line-proof.md). So the work is to refute an `Example`.

## 4. The price obstruction (Price/RepeatedTarget.lean, Price/Transfer.lean)

**Setting.** `Price.Obstruction` assumes, besides the `Example`, a network size bound log|D| ≤ H^3, residues agreeing modulo ℓ (`hr`), and a decoding for every list f: Fin N → Label (`dec f`). For a list f, write U_n(f) for the stacked tensor of the first n positions and cost(n, f) for its cold price, measured in one fixed layout (the layout of the all-target list; `restrict` uses the same layout and benchmark for every f).

**Claim.** These data are contradictory.

**Step 1: exhaustion (`exhaust`).** For a list of replacements only, f = cheap(e) with e: Fin N → primes, the released bound spec gives benchmark − 3nS^120 ≤ cost(n, f) ≤ benchmark for 0 < n. Suppose that for every position i ≥ 1 and every e there is e′ agreeing with e before i such that cost(i+1, cheap e′) > cost(i, cheap e) + 1/(2m_*). Starting from any e and applying this N − 1 times gives a chain whose cost rises by more than (N−1)/(2m_*) in total. That exceeds the window 3nS^120, since (N−1)/(2m_*) ≥ exp(900nB)/3 ≫ 3n s^120 (check 13 in the script). So it suffices to produce e′ at every step.

**Step 2: the target wins at position i.** Given i and e, let f put the target at i and cheap(e) elsewhere. Then

- `wins`: position i Wins in the paper's sense, which has two parts. (a) Separation from every earlier position: Λ·height(some ℓ) ≤ height(none), that is (1 + 64 s m_*)·T·X^995 ≤ T·X^1000, which is `height_gap` (it needs 1 + 64 s m_* ≤ X^5; check 1). All earlier positions are replacements, so this is the only comparison needed; the paper's geometric chain h_{i+1} ≥ Λh_i over all N labels is not. (b) The target Saves, which is the `saving` field of `Controlled`.
- *A trap checked.* In the paper, heights grow geometrically, so the total height of all predecessors is a small multiple of the last one. Here up to N − 1 predecessors all have the same height T·X^995, and N = exp(1000nB) is far larger than the separation Λ. If the jump argument needed the **sum** of predecessor heights, Λ-separation from each one would not be enough. It does not: the stack U_i is a direct sum over labels (`Cost/Stack.lean`, `stack`: each entry carries one label index), so an entry bound is a maximum over labels, and `old_abv` (`Cost/MarkedResult.lean`) only uses Λ·h_j ≤ h_i for each j separately to get entries of U_i at most exp(ζh_i/(4m)) at every place; the m − 1 tensor copies in X_m then cost at most ζh_i/4 in total. The paper's outline (abc L640–643, "even repeated m − 1 times, the sum of the earlier heights is negligible") refers to those m copies, not to a sum over labels. So per-predecessor separation is exactly the hypothesis needed, and the one-target route meets it.
- `tall`: every position is Tall for the threshold, since T·X^995 ≥ k^6 X^3995/s^3 ≥ threshold (Budget.lean, rechecked).
- `consistent`: cost(i, cheap e) = cost(i, f), because the first i positions agree.
- The released `Cost.price_jump` (paper `sec:activation`) then gives cost(i, cheap e) + 1/m_* < cost(i+1, f).

**Step 3: move the jump to a replacement (`transfer`).** Put rep(ℓ) = e with position i changed to ℓ. The stacks U_{i+1}(f) and U_{i+1}(cheap rep(ℓ)) agree except in the block of position i, where one has the target and the other the ℓ-replacement; `congruent` shows the difference is divisible by ℓ entrywise: the transport matrices at none and at some ℓ agree mod ℓ (hypothesis `hr`, which the assembly gets from `leg_cong` in §5), and both stacks are built from them by the same ring operations. The transfer lemma below gives some ℓ with cost(i+1, cheap rep(ℓ)) ≥ cost(i+1, f) − 1/(2m_*) > cost(i, cheap e) + 1/(2m_*). So e′ = rep(ℓ) works, and Step 1 finishes the proof. ∎

**Transfer lemma.** Let P be a cold price with a placewise menu (released `HeightPrice.Menu`, paper `prices:menu`, L3661). Let U ≠ 0 be an integral tensor and V_ℓ (ℓ in a set of primes) integral tensors with ℓ | U − V_ℓ entrywise. Suppose |U|_v ≤ exp(arch_v(4A)) at every place, 16 + 8 log|X| ≤ A, and #primes ≥ (1 + 300(w+1)/c)·10A, where w is the width of the site set. Then some ℓ has real(U) ≤ real(V_ℓ) + c.

*Proof, one fee (`coarse`).* Let M = ∏ℓ. Apply the menu with gauge g_v = log|M|_v + arch_v(−A). By the product formula its mean is −A. At an infinite place, take 0 as the approximant: |U − 0|_v ≤ exp(4A) ≤ M·e^{−A} because log M ≥ #primes/2 ≥ 5A. At a finite place w, at most one ℓ is a nonunit, so |M|_w = |ℓ|_w for some ℓ, and V_ℓ approximates U to within |ℓ|_w = |M|_w. The menu then bounds val(U) by max_ℓ val(V_ℓ) plus the fixed fee 300(w+1).

*Amplification.* Suppose real(V_ℓ) < real(U) − c for every ℓ. Take n = ⌊fee/c⌋ + 1, so fee < nc. Tensor powers keep everything: val(L^n, U^{⊗n}) = n·val(L, U) (released `val_tpow`), ℓ | U^{⊗n} − V_ℓ^{⊗n} (a difference of products congruent factor by factor), the place bounds scale to 4nA, and the size condition holds with nA (16 + 8n log|X| ≤ n(16 + 8 log|X|) ≤ nA). The prime count is exactly what the hypothesis supplies for 10nA. So `coarse` gives n·real(U) ≤ n(real(U) − c) + fee, that is nc ≤ fee, a contradiction. ∎

The fee does not grow with n: the power is taken in the layout `L.pow n`, whose support lies inside that of L (`Layout.supp_pow`), so the width of the sites is unchanged (HUNT, round 9, price transfer trap). The Lean comment calls this a specialization of an unreleased `lem:price-transfer`. The proof above is complete without it. The count hypothesis in use is (1 + 600(w+1)m_*)·10·T·H ≤ #primes, which holds with enormous room: with w + 1 ≤ s^21 and m_* ≤ X the left side is at most X^5030, dominated by T·H ≤ k^6X^5000, against #primes ≥ H^90 = X^90000 (check 14, now with the source inequalities; corrected after Astra's note, 14 Dec).

## 5. Simultaneous transport by folding (Fold/)

The price obstruction needs a decoding for every list f, which means a network carrying every label's input to its output with controlled height and leakage. Building a separate network per label would bring the N-fold cost back. `Fold.SimultaneousTransport` builds **one** network that serves the target and all replacements at once.

**5.1 The plan (NetworkConstruction.lean).** Boxes at log-scales start = 512s^196, hub ∈ [s^214, 2s^214], far ∈ [10H/k, 20H/k], pad ∈ [X^100, 2X^100]. The target travels start → hub → far; replacements ride along through folded copies. Costs, all rechecked:

- target leg: q·far·exp(hub) ≤ qH/(48s^4) needs k ≥ 960 s^4 exp(2s^214), true since log k ≥ s^300 (check 2);
- replacement leg: q·X^610 ≤ qX^995/(48s^4) (check 3);
- leakages: hub 2exp(−s^213/64) ≤ exp(−s^211)/7, via 2exp(−8s^195) ≤ exp(−s^195), connectors 2X^−50 ≤ exp(−s^211)/7 (checks 5–7);
- box sizes (s(s+1)/2)(512s^196 + 1) ≤ s^200 and (s(s+1)/2)(2s^214 + 1) ≤ s^220 (check 8);
- log|D| ≤ X^1200 + X^200 ≤ H^3; inputs y_none ≤ k^3 exp(2H/k) ≤ exp(3H/k) (checks 9–10).

**5.2 The pad (Padding.lean, CongruenceBridge.lean).** A pad is a list of masks (a repeated box at log-scale L ∈ [X^100, X^101]) with two properties.

- *match_small*: for x with entries at most exp(X^10), the lists (box_i) and (box_i·x) match up to leakage X^−50. This is the released box boundary estimate (paper `sec:transport`, L2950): right translation by a tiny element moves only a boundary strip of relative size about exp(X^10 − X^100).
- *repair*: if x, y are tiny and x ≡ y mod ℓ^s, then (box_i·x) and (box_i·y) are joined by an IdTrip, a transport whose matrix reduces to the identity mod ℓ, of height q·X^200 and leakage X^−50.

*Proof of repair.* (IntegralWord.lean) Since x^−1y ≡ 1 mod ℓ^s in the unitriangular group, it is a word of at most wordLength(s) simple letters e_r(t) with ℓ | t: peel off the roots in order of step; a root of step w enters with parameter scaled by ℓ^w, and w ≤ s, which is exactly why the congruence is taken mod ℓ^s and not mod ℓ. (A word in ℓ-divisible simple letters always has its step-w entries divisible by ℓ^w, so an element only ≡ 1 mod ℓ is in general not such a word; checked in `tools/b0_fold_check.py`.) (HermiteBridge.lean) Each letter is realized by a Hermite block whose matrix(t) has integer polynomial entries in t, so ℓ | t gives matrix(t) ≡ matrix(0) mod ℓ. matrix(0) is invertible mod ℓ because its m nodes 0,…,m−1 are distinct mod ℓ (m ≤ 12s^2X^160 < H^50 ≤ ℓ, check 12). Multiplying by a block lift of matrix(0)^−1 mod ℓ with entries below ℓ makes the letter ≡ identity, at extra height log(1 + ℓ·card). Composing the letters (`IdTrip.rematch` removes the node offsets) gives the bound. ∎

**5.3 Encoding and wrapping (FoldableTransport.lean, Encoding.lean, PaddedPath.lean).** A FoldRide is a ride on the target's masks together with, for every left multiplier u, a family trip on the encoded lists enc(f, u, x)_i(j, b) = f_i(u·x_j)_b, where the replacement scenario uses rep(some ℓ), the entrywise reduction mod ℓ^s with least residues. The same permutation serves every scenario, so one network carries all labels. `Pad.wrap` turns a ride realizing a central translation x ↦ central(y_none)·x into a trip from the pads to central(y_i)·pads for every label i, by `start` (match_small then encode), the folded path, and `stop` (decode, then match_small again, using that central(y_i) commutes with everything so the same match works at the far end). It needs ℓ^s | y_none − y_{some ℓ} and |y_{some ℓ}| ≤ exp(X^6), both supplied by `Controlled` and check 11.

**5.4 Elementary moves and expansion (ElementaryMove.lean, BoxExpansion.lean, ExpansionBounds.lean).** An elementary move multiplies by simple_k(t). In scenario some ℓ it uses the shift t mod ℓ^s instead of t (`shift`), with a Hermite matrix that is congruent mod ℓ to the original because a Hermite matrix is determined mod ℓ by its shift mod ℓ (`shift_red`). Its cost in the replacement scenario is 10mν log(2 + m + |t mod ℓ^s|) ≤ q·X^570, because m ≤ exp(X^2) and t mod ℓ^s ≤ exp(X^2) (`affordable`); the pad repairs at both ends add 2qX^200 and 2X^−50, giving the move budget qX^600 and leakage X^−40 (`padded`, `move`, `canMove`). The target scenario keeps the paper's cost exactly.

`expand` runs the paper's expansion schedule (released `scheduled_with_lower_bound`, paper `sec:transport`). The number of steps j satisfies (1 + 1/(8s))^j ≤ H, so j ≤ X^2 (`step_count`). Each step is a word of length at most X (`wordLength_le`). So folding adds at most j·X·qX^600 ≤ qX^603 ≤ qX^610 in replacement height and j·X·X^−40 = X^−37 ≤ exp(−A/(64s)) in leakage (A ≤ s^220, so exp(A/(64s)) ≤ X), and the network size is (j+1)·X^2·H ≤ X^1005 ≤ X^1100. These are exactly the bounds in `CanExpand`. ∎

## 6. The assembly (Assembly.lean)

`criterion_of_transport` takes an `Example`, picks signs A_j(x) = ±1 with the moment property by the released `Polar.signs` (paper `sec:polar`; the channels y_i(j) = Σ_x A_j(x) z_i(x) then satisfy |y_i(j)| ≤ Q·max|z_i|), takes the released strong decoder P for Scale σ (`Decoder.decoder`, paper `sec:decoder`), builds the folded network from §5 for the channels y, and checks `Fits σ T q` from γnq = T. The decoding of every list f then exists, the size bound log|D| ≤ H^3 holds, and `Price.obstruction` gives the contradiction. The congruence of channels mod ℓ^s is linear in z, so it follows from the congruence of the z.

## 7. Released inputs used, and their paper counterparts

| Lean (released, outside Effective/) | paper | our earlier check |
|---|---|---|
| `Transport.BoxMain`, `BoxBoundary`, `ExpansionSchedule`, `Match` | abc `sec:transport` (L2638–3089) | rounds 3–4, round 9 adversarial pass |
| `Decoder.decoder`, `PacketStrong`, `choose_parameters` | abc `sec:decoder` (L2312) | rounds 3–4 |
| `HeightPrice.Menu`, `ColdPrice.val_tpow` | abc `sec:prices`, `prices:menu` (L3412, L3661) | rounds 3, 9 |
| `Cost.price_jump`, `Cost.boundSpec` | abc `sec:stack`, `sec:activation` | rounds 3–4 |
| `Polar.signs` (sign choice with moments) | abc `sec:polar` (L1863) | rounds 3–4 |
| `ABC.LooseProbeData`, `Rational.log_radical_bound_of_nonvanishing` | abc `sec:interface`, `sec:rational` | rounds 3–4, plus B0-line-proof.md |

At every call site we read, the hypotheses passed are the ones the paper statement asks for (for example `Fits σ T q`, the decoder's a ≤ 1/4 and s^3 ≤ σq, and the menu's ζ = 1 and h = A).

## 8. Numeric check

`tools/b0_assembly_constants.py` reduces fifteen inequalities to integer comparisons of logarithms and log-logarithms (exact big integers, no floats where it matters) and checks them at s = 10^10 and s = 10^12 with k and X at their lower bounds. Each is monotone in s, so the smallest case decides. Result: ALL PASS. Four of the fifteen (network size, reduce tiny, m < ℓ, and the exponent comparison inside the replacement leg) are immediate by inspection and are recorded as such in the script rather than computed.

## 9. Limits

- This is a paper reconstruction of the Lean route, not a build. It says the mathematics closes; it does not say the Lean compiles.
- The released library pieces in §7 are trusted to match their paper statements, which we read; we did not re-derive their Lean proofs line by line.
- The unreleased paper that the Lean comments cite (`lem:price-transfer`, "paper §2") was not available; the proofs above do not depend on it.
