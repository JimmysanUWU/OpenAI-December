# Rounds (family 386 review)

Clone: openai/math at 25d68c071 (merge of 19 Dec, 17:19 PST). Mathlib pinned at d13f23b (24 Sep 2026).

**Round 1, release scope.** history.md entry of 19 Dec: four papers (family 386), ~2,570 pp. Claims as in
PROOF_MAP. The BSD paper proves the two inequalities separately (Thm 1.2 points ⇒ vanishing, Thm 15.2
vanishing ⇒ points). RH for L(E,s) is proved first and used for the explicit-formula limit.

**Round 2, imports and cross-references.** tools/imports.py, tools/hlcites.py list every citation of an
OpenAI paper with locator. tools/xref386.py checks 255 numbered references (Theorem/Lemma/Proposition/
Corollary/Definition) against the cited PDF's text: all resolve. Two flags were false alarms: "(11.8)"
is an equation tag after "Lemma 11.13", and the Tate paper's bibliography window mis-associated the
external arXiv item Zhou with a preprint path. The RH paper is the hub (216 cites from BSD); BSD cites ATG
and ERH once each. RH cites ERH internals 35 times, AC 38, Prices/SA 21, ATG 17, ET 13, HC 3.

**Round 3, Lean.** lean/docs/386.md lists six Comparator challenges. BSD.lean (Formal Conjectures text) asks
for some L meromorphic on ℂ agreeing with Mathlib's `E.LSeries` on Re s > 3/2 and with
`meromorphicOrderAt L 1 = finrank ℤ E.Point`. Mathlib's LFunction.lean (Browning) uses the minimal model at
each prime: 1 − aT + qT² good, 1 − T split, 1 + T nonsplit, 1 additive; |W(κ)| counts the point at
infinity. Order is independent of the continuation (identity theorem on connected ℂ, punctured-neighbourhood
definition). Faithful to Clay's weak BSD. ShaFiniteness/ShaAV define Ш as the kernel of
H¹(G_K, E(K̄)) → ∏_v H¹(G_{K_v}, E(K̄)) (module E(K̄), not E(K̄_v)). This equals the usual kernel: the
kernel of H¹(G_v,E(K̄)) → H¹(G_v,E(K̄_v)) is the image of (E(K̄_v)/E(K̄))^{G_v}; a class there is
represented by σ ↦ σx′ − x′ with n x′ = z ∈ E(K_v), i.e. the Kummer class of z, which dies in
H¹(G_v,E(K̄)) because E(K_v ∩ K̄) is dense and nE(K_v) is open, so z ≡ algebraic point mod n. Same argument
for abelian varieties. AbVar = proper, geometrically integral group scheme over k (smooth in char 0).
Static closure audit (tools/lean_closure_audit.py, logs/lean_closure_audit.log): weak BSD solution reaches
14,694 OAI files, 2.09M lines; Sha 4,946 files; ShaAV 5,493. No sorry/axiom/extern/implemented_by/
native_decide/unsafe/kernel-skip options. 31 `opaque` definitions (values supplied; Comparator's axiom list
would catch any axiom). The proof includes a formal modularity theorem for E/Q (RankCircuits.LT.modularity:
q-expansion matching all Euler factors, Fricke sign). Not built (Mathlib cache blocked; skip per Jimmy).
No outside build or human review found (web, 20 Dec 04:00Z).

**Round 4, RH Cor 1.4 numerically.** tools/rh_cor14_explicit.py with PARI ellap to 10^7: for 11a1, 37a1,
389a1, 5077a1, 234446a1 (ranks 0–4), (S(x) − (log(2π/√N)+γ)x)/(x²/2) at x = 16.1 is −0.011, 0.990, 1.995,
3.000, 4.006. Dropping the linear constant (negative control) spoils the fit by 0.14–0.47. PASS.

**Round 5, BSD Ch. 2 rebuilt; far rectangles numerically.** Checked by hand: Lemma 2.10 (θ_p/π irrational
for a_p ≠ 0, p ≥ 5; Cramér–Wold via dense directions); Lemma 2.13 (four-term cycle at trace zero, even lags
(−1)^{j/2}); (2.7)–(2.8) cut averages (E f = 2J, E g = βJ, mixtures ψ_k); Prop 2.16 coefficients 1, 4, 4η²/3;
(2.9) sign: self-overlap gives −r/2 via Cor 1.4, cross term I₁→I₀ gives −rP⁻¹ via (11.9) ⇒ (1+P⁻¹)²;
final E Q = r(1+P⁻¹)²(1+η²/3) + o(1). No gap. The ingredient that the cross term is r|I||J| however far
apart the intervals are is a strong consequence of RH; tools/bsd_ch2_crossterm.py confirms it on ranks 0–3
for separations 6–13 (W/L² = −r ± 0.1), while the same sum with random Sato–Tate angles wanders ±2.
So the RH and BSD arguments must use E's arithmetic beyond Hasse and Sato–Tate statistics: in the papers this
enters only through Thm 9.1's Frobenius phase h_p and crossing rule (9.2).

**Round 6, RH endgame.** Thm 11.17 from (11.12): bounded B_m ⇒ Laplace transform holomorphic on Re z > 0;
transform = −(2 sinh(hz/2)/z)²(L_m'/L_m − e_m ζ'/ζ)(1/2+z); sinh zeros imaginary ⇒ no zero/pole of L_m/ζ^{e_m}
in Re > 1/2; reflection. Lemma 11.15 from (11.4) with P = 0, energy ≥ 0 and scalar bound (11.8) (RH for ζ,
via ERH Thm 1.1 and the Lean proof cited as [AAC]/[Sernau]). Checked; no gap. What remains load-bearing and
unread: Lemma 11.9's savings (9.42)/Prop 9.46, Lemma 11.11's position-uniform short-band cost, Thm 9.1, and
Thm 10.19(iii) (energy nonnegativity from transposition symmetry).

**Round 7, RH Thm 9.1 (Frobenius phase) and Prop 9.46 (local savings).** Prop 9.23: h = π/√p for the
p-power Frobenius π of the reduction, viewed in End(Ē) ⊗ R ⊂ H; 2√p Re h = tr π = a_p, as (9.1) states. In
the CM case h ∈ T at split (ordinary) primes and h ∈ Tj at inert (supersingular) primes, so h² = −1 there,
matching π² = −p. The graph quotient is the graph of π^j on Ē × Ē lifted through the vanishing filtration
(I^i/pI^{i−1} ≅ O(−iZ), symmetric ample lines, Nakayama): classical, read, no gap. Lemma 9.21 (residue
category): the length bookkeeping (9.22) is the classical one for finite Z_p-modules; tools/rh_922_toy.py
checks ∫h = length, h_{X⊗Y} = h_X h_Y, the monotone first step and residue length = dim X/pX on 300 random
modules (PASS; additive rule rejected). Prop 9.46: the area argument for (9.43) re-derived and checked
(tools/rh_943_area.py, 500 random rows plus Figure 6: area 3, triangles 3/2 and 5/2, excess 1; with rates in
decreasing order convexity fails in 200/200, so the ordering by frequency is essential and is what the proof
uses). The first run of that script failed on my own junction-pairing bug, fixed. The inclusions
J_i(t,d) ⊆ J_j(t + d/η_i, d) are the arithmetic input; they rest on (6.4) and the crossing rule (9.2). Not
rebuilt.

**Round 8, RH Thm 10.19 (symmetry and energy ≥ 0).** The reversal identity R(x)P̌(xy⁻¹) = R(y)P(yx⁻¹) behind
"the same rectangles define D_ji(P̌)" checked (multiplicativity of R). Energy ≥ 0 (10.15) follows formally
from (10.44) H(K_w(P),v) = H(K_v(P̌),w) (ranks in (10.13)) plus convexity, vanishing at w = μ and the
(v−ν)-Lipschitz bound; checked. Also (10.28) H(K(F),ν(F)) = 0 already gives −d(K_w(F)) ≥ (w−μ)ν by testing
the whole kernel. So the global positivity is not where the real risk sits: it comes from semistability of the
neutral bundles (no subcut of positive degree), Lemma 10.23 and the germ estimate (10.7), which in turn comes
from Prop 9.43's local interpolation. The load-bearing unchecked inputs for RH are therefore: (10.7)/Prop 9.43,
the crossing rule (9.2) with (6.4), and the existence of the arithmetic system with tensor exactness (Thms
5.62, 6.66, 8.2). No gap found in what was read.

**Round 9, RH Prop 9.43 / Lemma 6.55 / crossing rule.** Prop 9.43's two inclusions are proved from exact
inclusions on aligned cells via the crossing rule (9.2) and Lemma 6.55(2), whose content is that two packets at
thicknesses a, b on bands a prime shift apart meet in length C_I·ab (an intersection multiplicity) and their sum
contains the triangle of level a+b. The classical model is Hermite interpolation at points congruent mod p:
tools/rh_hermite_toy.py checks on 200 random configurations that the cokernel of the joint jet map (a confluent
Vandermonde matrix) has length exactly Σ_{i<j} a_i a_j v_p(x_i − x_j), pairwise and with no triple
over-count, and that (T−x)^a(T−y)^c ≡ 0 mod ((T−x)^{a+c−b+1}, p^b) when x ≡ y mod p; points distinct mod p give
zero saving (control). So the shape of (9.43) and Lemma 6.55(2) matches the classical theory. The crossing maps
themselves, and the radix rule 4 of Section 6.1 ((p^s, q^w): T(w) ⊕ T(s) → T(w+s) an isomorphism), are axioms
of a restriction family; that E's system satisfies them is the job of Thms 6.50, 7.2, 8.2 and Section 9.5. Not
rebuilt.

**Round 10, BSD Prop 3.1 ⇒ Thm 2.8 and the weights of Section 3.1.1.** Checked against the LaTeX (pdftotext drops
the large parentheses in (3.2), which first made the deduction look off; the source reads
N W_j ≤ 2h_j(r A_λ + Q + O(L^{−2/25}))). tools/bsd_prop31_bookkeeping.py: 2Σh_j = N + 5; (3.3) follows (brute force
on random feasible data; the misparsed form would fail in 11 cases, control); A_λ → 1; Example 3.2's expected cost
(u + v − uv) log p; (3.4) gives the coefficient h²g(x)g(x + k log p)w_{p,k} and the gain coefficient h N ℓ (fs);
row main term 2 r e^{−r/λ} from ∫_I f = 2. One script failure was my own tolerance (A_λ at λ = 1000 is 1.001), fixed.

**Round 11, BSD Ch. 15 sample.** Definition 15.3's point packets: the Koszul sequence of the base-point-free
pencil, kernel degree (w − 2c + r)K > 0 for c < (w + r)/2, H¹ vanishing on genus one, common annihilator = jets
at rK[P]: classical, correct. Thm 15.1's criterion (Gram(μ) ⪰ 200a·diag(R) ⇒ a independent points) and the
point-rationality argument (Lemmas 15.14–15.17) read in outline only.

## Overnight decisions (20–21 Dec), taken under Jimmy's 12:11Z go-ahead
- 12:15Z: review lives in `bsd/` on `main` of OpenAI-December, as dec14 did; one commit per round. Project-files
  mirror at /mnt/project-files/openai-dec12/bsd kept in step.
- Order for the night: Lean statements of the two function-field / Tate challenges first (definition checks are
  cheap and high value), then RH construction (queue item 1–3), Tate paper, Sha, BSD estimates, symmetric-power
  numerics.

**Round 12, Lean statements for Tate (surfaces over F_q) and function-field BSD.** Both Comparator files build
their own étale cohomology from Mathlib's small étale site (`Sheaf.H` = Ext from the constant sheaf) and quantify
existentially over structures `Picard`, `Kummer`, `Adic`, `AdicOne`, `Restrictions`, `VolumeData`. I checked that
each axiom list pins its object up to unique isomorphism, so the existentials cannot be filled degenerately:
- `Picard`: surjective `cl` from transition-function line bundles, `cl L = cl M ↔ coboundary(L/M)`, group law via
  `sub`: Pic is H¹(X, O*) as a set and group.
- `Kummer`: `Gm` sections ≅ units, compatible with restriction (pins 𝔾_m); `incl : F n → 𝔾_m` mono with
  F → 𝔾_m →ℓⁿ 𝔾_m exact (pins F n ≅ μ_{ℓⁿ}); `Adic.limit` (∃! compatible lift) pins HZ = lim H²(μ_{ℓⁿ});
  `coeff` pinned by `canonical` because `incl` is mono; `InverseImage` is a left adjoint of pushforward (unique);
  `c1_proj` is the Kummer boundary of the class of the extension in `picIso_cl`. Sign conventions cannot change a
  range.
- Tate statement: range of Q_ℓ ⊗ Pic(X) (X over k, not X̄) in H²(X̄, Q_ℓ(1)) equals the geometric-Frobenius
  invariants, for smooth projective X over finite k of dimension ≤ 2. Frobenius invariants = Galois invariants
  (dense cyclic subgroup, continuous action). This is the Tate conjecture for surfaces over finite fields, an open
  problem before this release. The integral version is equivalent to the rational one: Hochschild–Serre and
  Br(k) = 0 give Pic X → (Pic X̄)^G onto; Lang gives NS(X̄)^G = image; flatness of Z_ℓ; and (T_ℓ Br X̄)^G = 0
  once (V_ℓ Br X̄)^G = 0. Faithful.
- Function-field BSD: Ш = ker H¹_ét(K, A) → ∏_v H¹_ét(K_v, A) over all closed points (= Galois H¹, A smooth);
  local polynomial det(1 − (t/q_v)Φ | H¹(A_K̄, Q_ℓ)^{I_v}) with Φ geometric Frobenius (σ acts as inverse q_v-power
  on residues), the same rational polynomial for every ℓ ≠ p; Euler factor at q_v^{-s}; leading coefficient
  |Ш|·Reg·q^{χ(Lie N)}·∏c_v/(|A(K)_tors||Â(K)_tors|) with c_v = Galois-fixed geometric components of the special
  fibre of the Néron model, Reg = |det| of the Néron–Tate pairing with natural-log degrees. This matches
  Kato–Trihan's formula; for E/K it reduces to Ulmer's τ = q^{1−g−deg ω}∏c_v since χ(ω⁻¹) = −deg ω + 1 − g, and
  natural-log heights match the s-variable (each derivative in s brings log q). Faithful.
- Static closure audit of `OAI.AlgebraicGeometry.FunctionFieldBSD.Comparator`: 3,585 files, 737k lines, no sorry/
  axiom/unsafe/native_decide; 4 harmless `opaque` definitions (logs/lean_closure_audit_ffbsd.log).
Consequence for odds: the Tate paper's main surface case and function-field BSD for all abelian varieties have a
Lean twin with a faithful statement. Like the Q side, it is unbuilt.

**Round 13, Tate paper: architecture, the proves-too-much test, Part I.** The paper (79 pp) proves Tate for
surfaces over finite fields by contradiction: a Frobenius-fixed non-algebraic class γ ∈ H²(X₀, Z_ℓ(1)) gives Brauer
classes β_t of order ≥ cℓ^t (Lemma 3.1, classical: Hodge index, numerical = algebraic up to torsion, ℓ-independence
by Deligne); a nonzero twist forbids sections of opposite charge on a thickened cross (Lemma 5.5), giving a rank
gap between "label = guess" and "label ≠ guess" (Thm 5.1); tensor powers amplify it (Section 2.3, using
Fazeli–Vardy–Yaakobi line codes on F_s²); and the result would let a bounded product of block operators exchange two
registers, which Lemma 2.12 forbids.
- *Proves-too-much test.* Many surfaces over F̄_p where Tate is known (e.g. E × E′ with E, E′ ordinary and not
  isogenous: b₂ = 6, ρ = 2) have T_ℓ Br(X_F̄p) ≅ Z_ℓ⁴ ≠ 0, so Brauer classes of unbounded order exist there. An
  argument that used only unbounded orders would refute Tate's theorem for them. The paper uses Frobenius
  invariance where it must: Thm 3.11 fixes a finite field F_q before t → ∞, takes α ∈ H²(X,H;Z_ℓ(1))^{Gal(k/F_q)},
  uses F_q* = qΦ on the pointed class (§3.5.1) and Frobenius pushforwards U_a = F_{P,*}T_a with P a power of the
  FIXED q, P ≍ t¹²d³. For a non-invariant class, γ mod ℓ^t is defined only over F_{q^{m_t}} with m_t growing
  like ℓ^{ct}, and no power of q^{m_t} is polynomial in t. Test passed.
- *Lemma 2.12 (exchange has no block approximation).* Rebuilt: Δ_v(h) = 4/m exactly for ε² = 4/m + 4/m², so
  H(exchange) = C₀ + 4; each block interval costs (u/2)Δ_v(2h/u) log w = o(1); the rank-error network costs
  C₀ + 12K − (1/3)log(ab/R) with log a ≤ Km, below C₀ once R/(ab) < 2^{−36K−1}; Lemma 2.21's tree has length 2 + ε,
  so C₀ + 4 ≤ C₀ + 2 + ε + o(1) is a contradiction (tools/tate_lemma212_geometry.py; first two runs failed on my
  own thresholds, fixed). It rests on Thm 2.20 = ET (Nov 24) Thm 1.2, spectral flats over every field including
  F_p, which was reviewed in the Dec 12 rounds.
- *Thm 2.7 sanity.* The natural attempts to satisfy both hypotheses fail for the right reason: scalar characters
  χ(a) need n = ℓ^t templates (not exp(o(t))), and a projector test needs D = n letters (not polynomial in t).
- Hermitian surfaces Σu_i^{a+1} = 0 have Br[ℓ^∞] = 0 (purely inseparable parametrisation by the plane, Shioda):
  classical, as used in §8.1.
- Not rebuilt (now queue item 8): Thm 3.11(iv) via §§10–12 (the interpolation of Lemma 12.1 between the X end and
  the Hermitian end, with the "reduces to" direction handled in (12.2); rounding of divisor coefficients; sampling
  of degree-zero lines), Lemma 5.5, and §6 (restriction to Frobenius graphs).

**Round 14, symmetric powers and CM numerically; Lemma 11.11's uniformity.** tools/rh_symm_bounded.py computes
B_m(d) of (11.12) with triangle width 2 (the paper notes any fixed width works) for 11a1, 37a1 (non-CM), 32a1, 27a1
(CM), m = 1..4, d = 6..14, from a_p to 10^7. All stay O(1) (|B| ≤ 10.4). The rank-one curve 37a1 has
B_1 ≈ −4 = −r·h² at every d, exactly the centre zero's contribution. The pole bookkeeping of Thm 1.3 is confirmed
sharply: for the CM curves at m = 4 one must subtract e_m = 1 (the ζ factor), and leaving it in makes B_4 grow like
e^{d/2} (≈ +5,050 at d = 14); for non-CM curves a spurious e_m = 1 blows up the same way. Lemma 11.11 (queue item 3):
uniformity in the position of J reduces to the translation rule of Thm 10.19(i): A(U_y) = e^y A(U) and
R⁻¹ picks up e^{−y}, so A(1_{J+y}R⁻¹H) = A(1_J R⁻¹H) exactly. The rest of the proof (averaging operator T on
degree-n polynomials in the quaternion coordinates, sorting argument for subadditivity) checked. So queue item 3
now reduces to item 1 (the translation action exists on the constructed system).
BSD Def 3.4 (jet evaluation on a torsion grid is an isomorphism): the kernel's divisor class is jd(b + da) up to
sign, nonzero by the order hypothesis; checked.

**Round 15, Sha paper: architecture and the proves-too-much test.** Strategy (§1.3): by finite descent pick
ξ ∈ Ш(A/k) of large order M (A geometrically simple, principally polarised after Lemma 1.3, classical); take the
2^{m₀} multiples ξ_u on a cube, labels q_v(u) ∈ A[D] at places above one prime p splitting completely, chosen
after M with log p ~ (log M)^{1/102} (Chebotarev); mean flags Z_u; a packing step gives two vertices whose
increment is |δ_e| ≤ P⁻⁴, while points H_{e,τ} of small height on the torsor T_e of class c_e ξ, with conjugates
meeting two prescribed reductions, force δ_e ≥ c/P for every e ≠ 0, which is a contradiction. Lemma 1.3 (reduction to
geometrically simple principally polarised A, Ш infinite over every finite extension) checked: restriction,
corestriction and isogeny kernels are killed by fixed integers, so they are finite by (1.1).
- *Proves-too-much test.* The weaker group Ш^S (classes locally trivial outside a fixed finite S) has elements of
  unbounded order whenever S contains a finite place: local duality makes H¹(k_v, A) ≅ A^∨(k_v)^*, which contains
  (Q_p/Z_p)^{g[k_v:Q_p]}, and Poitou–Tate leaves the global image large. An argument using only solubility above the
  auxiliary prime p would refute this. The paper uses solubility at every place outside the fixed bad set S (good
  models of the torsor at all good places, so the different and height bounds cost O(1) from the fixed primes in S;
  §§2, 25–26 "use a local point of the torsor to obtain a good model"). At a place where a class of order M is not
  soluble the torsor has no good model and the cost grows with the local order, i.e. with log M, which is fatal
  against the margin P ~ (log M)^{1/102}. Test passed structurally.
- Cor 1.10 (a single algebraic Brauer class with constant local evaluations and invariant sum 1/m) is what
  Manin's comparison with the Cassels–Tate pairing gives once Ш is finite (non-degeneracy, then choose
  β ∈ Ш(A^∨) pairing to 1/m), so it is consistent with known theory.
- Not rebuilt (queue item 6): the packing theorem (§22), the increment lower bound (§§26–29), Prop 2.4's height
  bound for H_{e,τ}.

**Round 16, BSD: where rationality of the points enters (proves-too-much test).** If the "points ⇒ order of
vanishing" half worked for points of E(K′), K′ a quadratic field, it would prove rank E(K′) ≤ ord_{s=1} L(E/Q, s),
which is false in general (rank E(K′) = rank E(Q) + rank E^χ(Q), while L(E/Q) sees only the first summand).
The paper uses rationality in exactly one structural way, in the translation operator:
- §3.4 (L2556): K contains the division points at all levels; the *branches* of every object are the elements
  of Gal(K/Q), and D = [K : Q] branches are averaged over.
- Def 4.2 (L6074): on branch γ ∈ Gal(K/Q), U applies the shear γ⁻¹|E[M] and translates marker i by
  γ⁻¹y_i − y_i, "these differences belong to E[M] since each My_i is rational". The marker translations "account
  for the change of labels under Frobenius".
- §3.4.2 (L2726) and §6.3 (L19665) use the same cocycle g_σ = (σ⁻¹|G, (σ⁻¹y_i − y_i)_i) ∈ End(G) ⊕ G^r as the
  permutation of the auxiliary lanes in the permuted probe (Def 3.35, Thm 3.38).
For My_i ∈ E(K′) \ E(Q), a branch γ that moves K′ gives γ⁻¹y_i − y_i ∉ E[M], so the shift is not in the torsion
grid and the permuted probe of Def 3.35 is not defined. The only way to rescue it is to restrict the branches to
Gal(K/K′), which changes the averaged analytic side to L(E/K′, s) = L(E, s)L(E^χ, s). So the argument, as
structured, proves rank E(K′) ≤ ord L(E/K′, s), which is consistent with known theory. Test passed structurally.
The Ch 6 text at L17539 ("shearing the signals by Frobenius before inserting the rational points") and L21574
("our elliptic curve is defined over Q, though we allow auxiliary vertical scalars in a larger field", with the
prime-sum estimate Σ_{p≤x} log p = x + O(x^{2/3}) from [36, Lemma 3.20]) are consistent with this.
Example 3.37 (binomial vs normalized Newton matrix over Z_2 for rows 0, 2) checked by hand: [[1,0],[1,2]] has
rank one mod 2, dividing column 2 by 2 gives [[1,0],[1,1]], unimodular. The triangular-unit-pivot claim in the
proof of Thm 3.38 follows from the minimal-valuation choice of i_j (Def 3.36), as for Bhargava's p-orderings.
Script: `tools/bsd_newton_matrix.py` (400 random row sets at p = 2, 3, 5: Newton matrix integral, lower triangular,
unit pivots in all; control choosing the max-valuation next row breaks 297/400; the plain binomial matrix is
singular mod p in 301/400, which is why the rescaling is needed). PASS.

**Round 17, BSD Thm 4.16(3)–(4) and Lemma 7.13 (cost of the terminal shear).**
- Thm 4.16(3), Example 4.17: the sheared unit form [[1+θ², θ], [θ, 1]] has det 1 and trace 2 + θ², so eigenvalues
  e^{±t} with cosh t = 1 + θ²/2 and δ² = 2t². The choice j = nearest integer to B√u gives θ = 1 + o(1) since
  B√u → ∞. Checked.
- (4.4): with x, y the decreases in log v and log(lᵀCl) and z = x + y, the weighted distance is at least
  x² + y²/2 = z²/3 + (3/2)(x − z/3)² (Rayleigh bound for each form), minimum z²/3 at x = z/3, attained by the rank-one
  change of C along C^{1/2}l; dividing by 2τ gives the z²/(6τ). Checked numerically on random competitors; with
  weight 1 on the column form the constant would be z²/2 (control).
- Lemma 7.13 is proved in §7.6.7 via (7.12): P_T(Z) − P_X(Y) ≥ r_alg avglog_s log(1 + e²/(sh*)) − jk. Rebuilt the
  leading term. (i) Strong convexity gives P_X(Z) − P_X(Y) ≥ λρ²(Z,Y)/2. (ii) Changing the comparator X → T costs a
  mixed difference ≥ −λρ(T,X)ρ(Z,Y): this is the four-point (Reshetnyak) estimate, Sha paper Lemma 3.12, whose
  proof (CAT(0) quadrilateral inequality from the curvature inequality at a diagonal midpoint, then subdividing the
  two segments into m × n rectangles, bound (n a²/m + m b²/n)/2 → ab) is the classical Berg–Nikolaev argument; Sha
  Prop 3.7 / §7.3.6 give the CAT(0) cone. Absorbing: λρ²/2 − λρ(Z,Y)ρ(T,X) ≥ −λρ²(T,X)/2. (iii) The row forms:
  X = (h*, v), Y = (1, v), T = h*x² + (y + ex/√s)²; relative to (h, v) the eigenvalues of T are a′/h and h*/(va′)
  up to relative O(1/v), a′ = h* + e²/s, the small one independent of h, so its log² cancels and
  ρ²(T,Y) − ρ²(X,Y) − ρ²(T,X) → log²a′ − log²h* − log²(a′/h*) = 2 log h* log(a′/h*). (iv) λ log h* = r_alg, and
  e⁻² log(1 + e²/(sh*)) = e^{−r_alg/λ}/s + O(e²/S²). This gives the leading term −r_alg e^{−r_alg/λ} avglog_s(1/s)
  of (7.5) with the right sign (the terminal objective is bounded below and subtracted). Checked numerically.
- Not rebuilt: the error terms in (7.5) (exchange in the paired category, coarser insertion with
  (b″)²/R ∈ [ζv₀, 4ζv₀], the bound preceding Lemma 6.12), and the existence half of Thm 4.16 (Ch. 5, §5.4.3).
  Observation: the BSD paper takes its whole flag calculus from the Sha paper ([34] = Sha, §§7.3, 7.5, 16), so Sha
  §7.3 is load-bearing for BSD as well as for Ш; it goes on the Astra queue with item 6.
Scripts: `tools/bsd_thm416_forms.py`, `tools/bsd_lemma713_shear.py` (includes the four-point estimate on SPD(3) with
the affine-invariant metric, which is CAT(0): max violation −0.57 over 3,000 quadruples; the ℓ∞ metric on R², not
CAT(0), violates it in 464/3,000). PASS.

**Round 18, BSD Thm 15.1 core: Lemmas 15.11, 15.12, 15.15 (vanishing ⇒ rational points).** The proves-too-much
question here is Galois: the construction finds a point P* ∈ E(Q̄) supporting the cuts (Lemma 15.14), and E(Q̄)
always has infinite rank, so the rationality step is load-bearing.
- Lemma 15.11 (alignment): m = least minimiser of t(j) − 0.01j on [1, 2N] lies in (N, 2N] since the value at 2N
  is ≤ (β − 0.01)2N < −0.01N; minimality gives t(m) − t(m − 3e) ≤ 0.03e; the margin 0.01 + 0.03e + βw < 0.9e holds
  with β = 10⁻⁴⁰ (L45402) and e = ⌊10⁻⁵w⌋, with a factor ~10³⁴ to spare. Checked.
- Lemma 15.12 (Frobenius test on the third marker): the identity behind (15.8),
  u(z)^q − u(z) = (u(y)^q − u(x)) + (u(x) − u(z)) + (u(z) − u(y))^q mod q, and
  [P(x), P(y)^q] = P₀(x)P₀(y)^q (u(y)^q − u(x)) on the chart P₀ ≠ 0, checked as polynomial identities over F_q.
  The exponent count needs 0.03n + e_n + e_{qn}/q + ρ < 0.05n; with e_w = ⌊10⁻⁵w⌋ and ρ < 10⁻⁴ it holds for every
  n ≥ 10⁵ (needed anyway for e_n ≥ 1) and every q. The Koszul step: on the common diagonal the bracket's zero set
  is the preimage of P¹(F_q), so the three powered divisors meet in dimension zero, form a regular sequence at
  each common zero (regular local ring of the smooth E³ mod q), and Koszul exactness lifts through the
  q-adic filtration by flatness; the twisted lines stay ample when w > max{2(e_n + e_{qn}), 0.15n(q+1)}, using
  (Z_i − Z_j)² ≤ 2Z_i² + 2Z_j² and 3 × 0.03 = 0.09; ample lines on abelian varieties have no higher cohomology
  (Mumford). Classical and correct.
- Lemma 15.15 (rationality): in sectors over places v | q with ᾱ ∉ F_q the scalar Φ_q(P(z)) is a unit on the jets,
  so the scalar kernel lives only over degree-one places, each of length weight [F_v : Q_q]/d = 1/d; with ≥ 0.98 of
  the length killed (Lemma 15.12) one gets ≥ 0.98d degree-one places at every large q. For d ≥ 2 that is ≥ 2
  primes of norm q; the ideals V_q ∏_{p|t} U_p^{ord_p t} (t ≡ 1 mod M₀, qt ≤ X) are distinct (exactly one factor
  is of V-type, since U_p ≠ V_p), giving ≫ X Σ_{q≤X} 1/q ideals of norm ≤ X against the linear bound O_F(X)
  (Minkowski-style box argument, checked). So d = 1. Correct; an elementary substitute for Chebotarev.
- Script control: for F = Q(i), Q(√2), Q(∛2), Q(ζ₃), the share of degree-one places is < 0.98 at 131–218 of
  the 262 primes in [1000, 3000], and never for F = Q. So a non-rational point really would violate the 0.98 bound
  at many primes; the test has teeth.
- Not rebuilt: Lemma 15.10 (propagation, (15.3) admissibility threshold 10⁻⁴¹), Lemma 15.14's projection argument,
  Lemmas 15.16–15.17 (bounded-cost factorisation, independence via (15.13)–(15.14)), and (14.1)'s length fraction
  0.98 for the bracket kernel (Ch. 14).
Script: `tools/bsd_lemma1512_15.py`. PASS.

**Round 19, BSD Thm 15.1 independence (Lemma 15.16 and the conclusion).** Suppose Σ v_iP_i = O with v ≠ 0.
- Column A (shortening by U = X₀(s)^{hK/2}, V = X₁(s)^{hK/2}, s = v·z) has image containing (0, B): since
  s(P₁, …, P_a) = O, s*I_O lies in the sum of the coordinate point ideals; div X₀ = 2[O] so U vanishes to order hK,
  which kills the product of the jets of depths d_iK once h > Σ d_i (monomial count: (Σ I_i)^N ⊆ Σ I_i^{n_i} for
  N ≥ Σ(n_i − 1) + 1, sharp). V is then a unit there and dividing by V gives the lift. Checked.
- Lemma 15.16: X_j([D]s)^h is a form of degree hK in X₀(s), X₁(s) because [D] commutes with −1 and descends to a
  degree-D² map of P¹ (Lattès; checked with division polynomials x([D]P) = A/B, deg A = D², deg B = D² − 1,
  coprime, on three curves for D = 2–5). Grouping monomials by which exponent is ≥ hK/2 gives
  c_D X_j([D]s)^h = H_{j0}U + H_{j1}V. The coefficient bounds come from the local lower bounds b_ℓ on the pencil
  (no common zeros, compactness), b_ℓ = 1 outside a fixed finite set, and Cauchy / Gauss-norm estimates. The cost
  C_E h does not depend on v because the metrics are pulled back by v·z. This independence is what the final
  scaling uses.
- Conclusion: the weighted Cauchy–Schwarz minimum at fixed displacement Y is ‖Y‖²/u, and
  min_Y ‖Y‖²/u + h‖Y + T‖² = h‖T‖²/(1 + hu) ≥ (4/5)h‖T‖² once hu ≤ 1/4. That inequality follows from
  N_i = ⌈L/R_i⌉ < m_i and h = ⌊L/(4V_R)⌋. Lemma 15.11 gives slope(B) ≥ −Σ R_iβm_i − O(1) ≥ −2aβL − O(1), the
  integral map (15.14) gives slope(B) ≤ −(4/5)h‖T‖² + C_E h, and L/h → 4V_R. Together:
  ‖T‖² ≤ 10aβV_R + (5/4)C_E. Replacing v by kv (still a relation) and letting k → ∞ removes C_E, and with
  β = 10⁻⁴⁰ this contradicts ‖T‖² = vᵀ Gram v ≥ 200aV_R. The margin is a factor 2·10⁴¹. Checked numerically.
- Proof of Thm 1.3 from Thm 15.1: apply with a = r_an, vectors µ_i = c_ie_i orthonormal up to scale, Gram diagonal
  c_i², and min c_i²/R → ∞ makes (15.1) hold. The real content is in Thms 13.6 and 14.3, which produce these
  translations (hypotheses 1–3). Those chapters are not rebuilt.
Script: `tools/bsd_thm151_independence.py`. PASS. The first run failed because my own script misused PARI's
ellmul on a symbolic point (y was not eliminated); I switched it to ellxn.

**Round 20, which trunk results RH actually rests on (import audit).** `tools/rh_import_use_audit.py` classifies every
citation of a sibling paper in RH by the words before it ("compare/see/as in/also" vs plain use) and prints the
plain uses, which I then read by hand. Counts (compare / use): SA 20 / 4, ATG 10 / 10, ET 5 / 15, HC 5 / 2,
AC 27 / 14, ERH 23 / 14.
- **SA/Prices (Dec 14) is not load-bearing for RH.** The four non-"compare" mentions are the guide sentence ("the
  simultaneous comparison we need in arbitrary dimension is known in the plane [SA, Thm 1.3]"), the same remark
  before RH Thm 3.5 ("For the plane, Theorem 1.3 of [SA] gives… Here we need a single choice of functionals on
  the union of apartments of arbitrarily large dimension"), a "following [ERH, Lemma 11.1] and [SA, §11.1]"
  method remark, and the bibliography line. Thm 10.6, Cor 15.21 and Thm 15.5 appear only after "compare". Queue
  item 7 is demoted.
- **New load-bearing surface: dimensions above two.** RH proves its own Thm 3.5 (arithmetic tensor product formula
  in every dimension, §§3.2–3.3, L6406–9066), an all-dimension analogue of AC Thm A.1, which is planar (AC Lemma
  A.5 starts from ATG Thm 5.8 at d = 2). It uses ATG Thm 5.8 "in every dimension" (3 citations) and Cor 5.9
  (Hilbert-space functionals assembled from the flats of every dimension by Nov 24's frame construction and a
  cluster point). In the Dec 12 review only the plane was load-bearing (HUNT round 26), and Astra's T1c check
  covered d = 2 only. So the ATG induction step k → k + 1 for k ≥ 2 now carries RH, and through RH, BSD and Ш.
  It has one reader (C, Dec 12 rounds 12 and 45). The Tate paper stays planar (its Def 2.19 is a functional on
  finite sets in the Euclidean plane). The BSD paper says the same about its own route (L568): "The restriction
  families of [36, 34] use arithmetic tensor geometry [66, Theorem 5.8], [67, Theorem 1.3]… Neither proof uses
  finiteness of the Tate–Shafarevich group." It cites the Sha paper only for its flag calculus.
- RH Thm 3.5 statement checks: w(S) = √(2π) E max⟨G, x⟩ is the first intrinsic volume. It gives length for a segment
  and half the hull perimeter in the plane (Monte Carlo on random sets), and V₁ = 3 for the unit cube. The
  direct-sum rule value = w log Σ exp(h_i/w) makes F = exp(value/w) additive under ⊕ and multiplicative under ⊗,
  with F(⟨n⟩) = n, so (2) describes a spectral point of Strassen's asymptotic spectrum, and its w → 0 limit is the
  max. Example 3.6: w({x, y}) = |x − y|, and (3.1) on a scalar is the product formula. All checked
  (`tools/rh_thm35_width.py`; the first run failed on my own exp overflow in the w → 0 control, fixed).
- AC and ERH imports used plainly by RH: AC §§A1, A5 (Lemma A.8), B1, B3 (Lemmas B.5–B.6, Thm B.7), B.4, B7,
  B.12 (and its proof's metric), B.14, D1–D3 (Lemma D.4), D6 (Thm D.9); ERH Thm 1.1 (5×), §§4.1, 4.3, Lemmas 6.1,
  7.6, 11.1, 16.6. All of these sections have Dec 12 rounds with two readers (C plus Astra's §§B–D second read).
- Ranking change: new queue item 0 (RH Thm 3.5 and ATG Thm 5.8 above the plane) goes above item 1.

**Round 21, RH Thm 3.5's proof: Thm 3.27 (every Euclidean dimension) and Thm 3.43 (products of stars).** These are
queue item 0. The proof runs as follows.
- §3.2.2 starts, for each d, from a rational modular d-flat (ATG Thm 5.8). It checks that ATG's notion of supply (an
  entry error in 2^{cn}Z plus one of size ≤ 2^{−cn}, dyadic height O(n), 2^{εn} copies) agrees with RH §3.2.1.3; I
  read this and agree. It then takes a minimal flat H. The modular flats over K form a nonempty compact space, and
  chains have lower bounds by the finite intersection property. Minimality forces homogeneity, by the convexity
  argument: f(r) = H(T; rx) is convex with f(0) = 0, so f(r)/r is monotone, the rescaled flats decrease as r ↓ 0,
  and their limit is dominated by H, hence equal to it. Correct.
- §3.2.2.3 is the contradiction step, modelled on AC §A5 Lemma A.8 (Dec 12 rounds: two readers). Rational
  combinations of tensor values form a lattice dense in C(spectrum), since
  max(P(U), P(V)) ≤ m⁻¹P(U^m ⊕ V^m) ≤ max + W/m is exactly the direct-sum rule (log₂(2^a + 2^b) ≤ max(a, b) + 1).
  The lattice Stone–Weierstrass theorem then gives C, D, Y with D ⪯ Y but s_D(H) > s_Y(H). The grid bundle
  (Def 3.39), the division into words of negative weight, discarded through the scalar product formula, and the
  final dyadic rounding (error 2·2^{−(c+2)nM} + 2·2^{−(c+1)nM} < 2^{−cnM}) are read; the precision arithmetic is
  right, including the general exponent nM + j with (c + 1)nM − c(nM + j) = nM − cj → ∞.
- Ordinary sums: folding the blocks is integral, so an ordinary sum of m terms is at most max + w log m. For a set S
  in no common apartment, w(S) ≤ the length of any spanning tree on S, by restricting a product of binary
  diagonals. That is the stated uniformity in the dimension. Correct.
- Thm 3.43 (products of countably many finite stars, points of finite support). *Proves-too-much test.* Example 3.42
  (three points at distance one on a tripod, three binary wires, value 6) forces the width w of {a, b, c} to satisfy
  4 = Q̃(⟨2,2,2⟩) ≤ 2^{6/w} ≤ 2^ω, i.e. w ∈ [6/ω, 3] ≈ [2.53, 3]; otherwise the functional would contradict Strassen's
  asymptotic subrank of matrix multiplication or the bound ω < 2.3714. The paper's own bounds give w ≤ 3 (restrict
  GHZ on {o, a, b, c} by a functional at o; tree length 3). And the quantum functional with weights
  θ_x = r_x/Σr, θ_o = 0 reproduces every wire value of a star with one point per ray, with width Σr; for the tripod
  that is w = 3. So the star case is consistent with known spectral points. Two points on one ray are not of this
  form, so the general case needs the paper's own construction (§§3.3.3–3.3.7: cube tensor, adding a star by
  permuting tensor copies on pages). The complete-graph network on k ray points gives Σd/w = k − 1 = mincut(K_k),
  inside the [mincut, maxcut] window of Dec 12 round 49. No contradiction found.
- Not rebuilt: §3.2.1.3–3.2.1.4 (modular spectrum over number fields, CAT(0) for placements), §3.2.2.1–3.2.2.2
  (local maxima, translated grids), §§3.3.2–3.3.7.
Script: `tools/rh_thm343_stars.py`. PASS.

**Round 22, the packing theorem (Sha Thms 4.2 and 4.4; BSD Thm 14.26 cites Sha Thm 4.4).** One theorem now carries
both Ш (queue item 6) and BSD's vanishing ⇒ points chapter.
- *Interface.* BSD Thm 14.26 restates Sha Thm 4.4 with H = P: N ≤ exp(P^{105}) ↔ log N ≤ P^{105}; Σw_j² ≤ P^{3000}
  ↔ B_max = P^{3000}; |d(R, F) − 1| ≤ P^{−10000}; E e^{|U|/P} ≤ 3; conclusion (2 + 10/P)P/log N ↔ (2 + 10/P)H/log N.
  H = P lies in [P⁻¹, P]. BSD's "cuts in a distributive sublattice" is Sha's "classical list" (Lemma 3.9 describes
  classical lists by finite distributive lattices). The application has log N = P^{100} log 2 ≤ P^{105}. Match.
- *Sharpness example 4.3.* Two distinct lines in a plane have opposite scores in their pair law. So with
  R = (1 − x)D₀ and F_i = xD_i one gets d(R, F_i) = 1 and d(F_i, F_i′) = 2x = 2H/log N, and the Hölder step
  E e^{J−R*} ≤ (E e^{J_D})^x (E e^{−D₀*})^{1−x} ≤ e^{B/2 + x log N} follows from ∏cosh w_j ≤ e^{B/2} and
  E e^{A∨B} ≤ E e^A + E e^B. The last inequality is tail subadditivity, |A[t] + B[t]| ≤ |A[t]| + |B[t]|, checked on
  random flags of subspaces of R¹². All checked.
- *Proves-too-much test.* Could a classical (jointly distributed) family beat the bound? For jointly Gaussian
  endpoints at unit distance from the root, log E e^{J−R*} − B/2 → log N as B grows (Cameron–Martin computation:
  0.693/1.609/2.991 against log N = 0.693/1.609/2.996 at B = 100). So (iii) forces H ≥ log N, the conclusion
  2H/log N ≥ 2 is trivial, and the paper's own remark (at most e^H distinct endpoints in the classical case) is
  consistent with this. The theorem has content only for non-classical subspace families, where Example 4.3 shows
  it is sharp. No contradiction.
- Not rebuilt: the proof of Thm 4.4 (§§4.1 onwards: intermediate flag, entropy deficit (1 + O(P⁻¹))H/θ, coupling
  across chains of cuts), and BSD §14.6's Gaussian limit lattice construction (read; the CLT and completion steps are
  standard).
Script: `tools/sha_packing_checks.py`. PASS. The first run failed: my naive Monte Carlo of a heavy-tailed exponential
at B = 36 was wrong. I replaced it with the exact Cameron–Martin reweighting.

**Round 23, RH Section 6.1 rules and Ch. 6 algebra (queue item 1, first pass at the axioms themselves).**
- *The nine rules of a restriction family (Def 6.25) are mutually consistent at the level of degrees and lengths.*
  Rules 6–7 force the loss of p^s on a slot to be about ρM_B s. Sharpness with depths
  [(s − hP)₊ν₋, (s + hP)ν₊] (rule 5) then needs ρm_Bν₋(s − hP)₊ ≤ ρM_B s ≤ ρm_Bν₊(s + hP), which holds for every box
  because ν₋ ≤ ν̄ = M_B/m_B ≤ ν₊. With ν₋ and ν₊ swapped, the window fails in 2,000/2,000 random boxes (control).
  Rule 4 is compatible with tapes being neutral (degree 0). Rule 8 at width hP matches the mass hP of bands covering
  one period P = log p (the classical analogue is interpolation at points distinct mod p, round 9).
- Example 6.23 (1[−a] → 1 has cokernel length min(a, D) on duration D, sharp with depths [a, a]): checked.
- Lemma 6.52 (packet calculus), read in full:
  - the length-additivity ⇒ proportionality step (Cauchy with nonnegativity, rational spans and walls);
  - the decomposition argument: intersections of a fixed packet with a point partition on another axis have total
    length ≥ the packet's and form a direct sum, so they fill it;
  - commuting projectors give the product formula;
  - wall multiplication: length min(a + s, s + b) − s = min(a, b);
  - the marker pencil: commuting s, t with Q = sQ + tQ ⇒ Q = sⁿQ + tQ ⇒ t is onto, hence bijective, on Q/sⁿQ, so
    the common kernel lies in ker s ∩ sⁿQ, of length ≤ |sⁿQ| − |sⁿ⁺¹Q| → 0.
  All correct. The pencil argument was brute-forced on (Z/4)² with 196 commuting spanning pairs (no common kernel).
- Thm 6.66 (evaluations): the displacement law from the concave Lipschitz function t ↦ L(XR_t), its first moment,
  reflection under reversal, the additive initial derivative L′_Y (supremum over filtrations) and (6.23)
  L′_Y(J) = h_Y(0)L(J) by subdivision, read to L30700. The multiplicativity h_{XY} = h_X h_Y is the classical
  tail-count identity for modules over a DVR (round 7's toy). Correct.
- Example 7.3: (1/ε)[(κ/ε + s)(ε + ε²r/κ) − κ]₊ = (s + r + εsr/κ)₊ → (s + r)₊. Checked.
- Still not reached: whether the system built for E (Thm 6.50's proof, §§6.4–6.40, and Chs. 7–8) satisfies rules 4, 5
  and 9 at every good prime at once. That is the real content of queue item 1 and needs Astra or many more rounds.
Script: `tools/rh_rules_consistency.py`. PASS.

**Round 24, RH §9.6–9.9: the phase, its transport at a prime and its Haar law (queue item 2).**
- Prop 9.29 (|γ*| = 1 a.e.): positivity (Cor 8.14) gives |V₀| ≤ √ν D₀ for the conditional mixed entry. Then
  E|V₀ − √ν D₀γ*|² ≤ νD₀² − 2νD₀² + νD₀² = 0 by (9.28). This is the equality case of Cauchy–Schwarz, and it forces
  V₀ = √ν D₀γ* and |γ*| = 1. The continuous-threshold extension is a subdivision with inner and outer
  approximations. Read; correct.
- Prop 9.30 (the crossing rule (9.2)). The proof has three parts.
  1. Commuting projector systems on the two bands of a crossing, built in the residue category of Lemma 9.21 with
     thickness gap ∆ = b/(ν₋ log p) from Lemma 6.55.
  2. A joint measure, by Carathéodory with continuity from above on compact rectangles.
  3. Three factorisations of the triple-packet map, through the two paired cones and through the special-fibre
     graph quotient of Prop 9.23, with P̄ = π^jP̄′.
  The key identity is u₁ + √B g u₃ − u₂ = p^{j/2}√B (g′ − gh^j) z₀′, with u₁ = y − √B g z₀,
  u₂ = y − p^{j/2}√B g′z₀′ and u₃ = z₀ − (√p h)^j z₀′ (left multiples). Off the graph g′ = gh^j the row y is a
  bounded combination of the three rows. Lemma 9.16 then bounds the growth of image length by C′(A₁ − A₀)ε², which
  contradicts the forced growth CA₁η − CA₀cc′ > 0 as ε → 0. So g′ = gh^j a.s. The phase moves by *right*
  multiplication, as (9.2) states. Checked with random quaternions; the left-multiplied rule fails the identity
  500/500 (control). The extension from the residue category to intervals of positive duration (apply the
  idempotent twice, f′f = ιf, grade by pieces of duration 2⁻ⁿ, o(b) per grade by Lemma 9.21) is read and correct.
- Prop 9.23: h = π/√p is a unit with 2√p Re h = a_p for Weil numbers π (checked). The lifting of the vanishing
  filtration (I^i/pI^{i−1} ≅ O(−iZ), symmetric ample lines, Nakayama) was read in round 7.
- Prop 9.40 (Haar law (9.38)). Sato–Tate for non-CM E/Q (BLGHT) gives the semicircle real-part law. For CM, Hecke
  equidistribution at split primes and Re h = 0 at inert primes, each of density 1/2, give exactly the real-part
  marginal of Haar on Pin(2) = T ∪ Tj. Partial summation turns prime counting into the log p/p weighting. Numerical
  check on primes in (e¹², e^{13.5}]: the weighted mass is 1.498 (window length 1.5). E(Re h)² = 0.249–0.251 on all
  four curves. E(Re h)⁴ = 0.1245 and 0.1253 for 11a1 and 37a1 (SU(2): 1/8), and 0.1873 and 0.1870 for 32a1 and
  27a1 (Pin(2): 3/16). The fourth moment separates the two groups, so the paper's choice G = Pin(2) in the CM case
  is right. The "propagation of vanishing" argument (bumps near 1 ∈ supp σ, positive words dense in the closed
  subgroup, O_P H = G ⇒ K_w(P) = 0) was read to L48010 and is sound as far as read.
- Still not rebuilt: Lemma 9.21's residue category itself, Lemmas 9.35–9.37 and the identification of the averaged
  law with dκ (rest of Prop 9.40).
Scripts: `tools/rh_prop930_quaternion.py`, `tools/rh_prop940_haar.py`. PASS.

**Round 25, RH Lemma 9.21 (residue category) and Lemma 9.35 (continuous separation of phases).**
- Lemma 9.21, the normalized length ℓ_ω(X) = lim L(X_b)/b over b = 2⁻ⁿ. For a system,
  - the first step of the triple L(X_b)/b, 2L(X_b ⊗ R_{b/2})/b, 2L(X_{b/2})/b cannot decrease (the average of a
    nonincreasing h over the first half is at least its average over the whole);
  - the second step loses at most the normalized kernel length, which is summable;
  - so the bounded sequence converges.
  The deviation identity ∫₀^b |h − h(b/2)| = ∫₀^{b/2}h − ∫_{b/2}^b h is exactly b times the first-step increase,
  which makes the tensor error summable. Kernels and cokernels of morphisms stay systems by snake-lemma bounds.
  Localization is at the Serre subcategory ℓ_ω = 0 (Gabriel). Tensoring after localization is exact because length
  is multiplicative: ℓ(im) = ℓ(B)ℓ(Y) − ℓ(B/A)ℓ(Y) = ℓ(A)ℓ(Y), so the kernel has length zero. All checked; the
  inequalities were sampled on 2,000 random profiles. Each evaluation selects one place above p (components at
  distinct places have zero tensor product). p acts invertibly since its valuation is o(K), so the residue category
  has characteristic zero. The jet comparison via Riemann–Roch on the good model was read. Correct.
- Lemma 9.35 / Def 9.36. The cost of an upper-level-set integral C(X) = ∫ c({X > s}) ds is the Lovász/Choquet
  extension of the submodular cost c. It is positively homogeneous and subadditive (sorting argument), and
  C(X1_E) ≤ C(X) + ‖X‖∞ c(E). Checked on random concave-of-modular, coverage and cut functions on six points; a
  supermodular control breaks subadditivity in 299/300. The phase-recovery step (thresholds near 100M₀h and
  100M₀Nh, λ = 2N ≥ ν₊, the cone smallness up to e = 4M₀Nh, Fatou along a subsequence) was read to L47782. The
  quadratic bound ξ(P) ≤ Cν₋h² (cost O(ν₋h) per unit of level times the profile height h) is consistent with
  the "cost of the transition is quadratic in the thickness" that §9.8 announces.
Scripts: `tools/rh_lemma921_residue.py`, `tools/rh_lemma935_lovasz.py`. PASS.

**Round 26, Tate paper Part II: Lemma 5.5, (6.1), and §§11–12 (Thm 3.11(iv), queue item 8).**
- Lemma 5.5 (opposite charges cannot both have sections on D = AH₁ + AH₂). The pieces:
  - restriction to mH₁ (m = c + 1) is injective, by degree −m on H₂ and degree −A on H₁ (this uses H₁² = 0, "the
    conormal line has degree zero");
  - two nonzero sections have leading normal coefficients of order ≤ m − 1, so their product has order
    ≤ 2m − 2 < A;
  - for opposite signs the product extends to σ on X (H⁰ = H¹ = 0 for J(−D));
  - σ ⊗ σ is swap-invariant on D (there σ is a pure tensor), hence on X (H⁰(J^{⊗2}(−D)) = 0), so all 2 × 2 minors
    vanish and σ has generic rank one;
  - the double dual of its image is a twisted line of charge b with bβ_t ≠ 0 in Br, which is impossible.
  All checked; the swap-invariance ⇔ rank ≤ 1 equivalence was tested on random matrices.
- (6.1): rk d₁ = Σ_{j≤1} (−1)^{1−j} dim C^j + h⁰ − h¹ for complexes with H^{<0} = 0. Checked on random complexes, and
  so is the paper's example where h⁰ and h¹ drop together (which is why §6 must show that h⁰ − h¹ drops).
- §12, the reduction to a polynomial template list.
  - Lemma 12.1 (general L ∈ Pic^e(B): the bounds hold at L = O(D_i), are open by semicontinuity, and two nonempty
    opens meet in the irreducible Pic^e; kernels in H⁰(F ⊗ L(−D_i)), cokernels in H¹). Correct.
  - Comparison errors: 2c per arrow; meromorphic arrows v⁻¹u through a common target.
  - Scales (12.1): J = Q, (Pd)² ≤ Q < q(Pd)², Q ≤ m < ℓQ, L = Q², P = least power of q ≥ t¹²d³. The first
    interpolation error gb(Pd)³/(P²Jgb) ≤ d/P, the sampling error is exactly d/P, the rounding error
    Q‖A₀/n − A₁/m‖ ≤ Q/(2m)Σ‖D_i′‖ = O(1), and η_t = O(d³/P) = O(t⁻¹²) ≤ t⁻¹⁰.
  - The list has (m + 1)^{r₀}L^u = O((Pd)^{2r₀+4u}) entries of dimension P²Jm^κ = O(P²(Pd)^{2+2κ}), polynomial in t
    as queue item 8 asked. The memory is P²gJbL^u = exp(O(t)).
  - In the proof of Thm 1.1 (d = t¹⁴, R ≥ t¹³, s ∈ [t², 2t²)), qAR ≤ d holds once t ≥ q²A ("eventually"), and
    Cs/R = O(t⁻¹¹).
  All verified in exact integer arithmetic.
- The *direction of reduction* (queue item 8's test): the paper's remark that J₂(1) specialises to I (conjugate by
  diag(1, ε)) but I cannot specialise back is right, and (12.2) uses the left jet's associated graded in the right
  direction ("ua^{⊕Jb} reduces to ⊕ v_{a,w}"); the right jets are rounded, not graded. Correct.
- Pole order: Frobenius acts through a finite group on the algebraic span (semisimple), and surjectivity rules out
  fixed vectors on the stable complement, hence also generalised 1-eigenvectors there (if (F − 1)²v = 0 then
  (F − 1)v is fixed, so it is 0). So the multiplicity of 1 equals ρ_S. Correct.
- Exposition nit (not a gap): §12.1 displays the first interpolation error as O(d/P), then calls it "relative
  codimension O(d³/P)" two lines later; d/P ≤ d³/P, so the weaker statement is still true.
Scripts: `tools/tate_lemma55_61.py`, `tools/tate_section12_scales.py`. PASS. The first runs failed on my own float
overflow and on taking t below the "eventually" threshold; both fixed (exact fractions; t ≥ q²A).

**Round 27, Sha paper endgame: Thm 22.2 (collision), Thm 29.1 (one-digit lower bound), §30 (queue item 6).**
- Thm 22.2 applies the packing theorem to the 2^m vertex mean flags Z_i (log N = m log 2 ≤ P^{105}, as Thm 4.4
  requires). There are at most |Γ| tags per place, which gives H = max(1, log|Γ|) ≤ √P, and translating by
  x ← x − bj turns the near pair Z_i, Z_j into Z_{i−j} ≈ Z₀. With m ≥ P^{99} the bound (2 + 11/P)H log r/(m log 2)
  is far below P⁻⁴ (an exponent margin of about 95). Read; the constants check.
- Thm 29.1: δ_e ≥ c_{X,F}/P. The test here is that c depends only on X/F and not on M, the auxiliary field K or P;
  otherwise §30's contradiction c/P ≤ P⁻⁴ would be empty. The constants:
  - k* = 200Bg² (digits per symbol), h = .01L/g with L = log P, G_y = k* log r, so √(hG_y)/L → .01√k*/g;
  - η = .04/(n_F|I|k*), where |I| is chosen from k* alone and n_F = [F : Q] is for the fixed field F, not K;
  - the local weights [K_v : Q_p]/[K : Q] are normalised.
  So c_{X,F} = (η/2k*)(.01√k*/g) depends on B, g and n_F only. Checked numerically across P = 10⁵⁰ to 10²⁰⁰. The
  order of choices in the completion (N, then the cutoff A′, then P) is sound: 2/√N < η/4, 2k*τ₂(A′) < η/8,
  k*A′ε_P < η/8.
- §30: c/P ≤ |δ_e| ≤ P⁻⁴ ⇒ c ≤ P⁻³ → contradiction as M → ∞ (P → ∞). Cor 30.1 (stabilisation in descent) checked
  on a toy group; Cor 1.8 is the standard Selmer/Tate module sequence. Cor 30.2 (parity) correctly cites
  Dokchitser–Dokchitser (Ш[6^∞] finite over k(E[2]) suffices).
- Not rebuilt: §§26–28 (transport of flags, counting common sections, the gain from repeated translations), §§21,
  23–25.
Script: `tools/sha_final_constants.py`. PASS. The first run failed on my own float overflow with P^99; I switched to
logarithms.

**Round 28, RH Ch. 8: quaternionic contractions and positivity (Prop 8.13, Cor 8.14), used by Prop 9.29.**
- Prop 8.13's core is a determinant identity. All 5 × 5 determinants of the pairing
  ((x, y), (x′, y′)) ↦ e(x, x′)e(y, y′) vanish as operators. The proof adapts Lehner's noncrossing basis:
  - signed products of 2 × 2 determinants (sign (−1)^{#crossings}) satisfy the three-term relation (8.3) by Plücker,
    since only the middle of the three matchings of four points crosses;
  - resolving crossings strictly lowers the crossing number, so noncrossing matchings span;
  - leading-monomial independence makes the representation faithful, so any identity of signed determinant products
    holds for brackets with (8.3);
  - for determinant products the pairing factors through R² ⊗ R², so 5 × 5 minors vanish.
  Checked: Plücker and the sign rule; for 2n = 4, 6, 8, 10 points the signed noncrossing products have rank
  Catalan(n) = 2, 5, 14, 42, and adding all crossing matchings does not raise the rank; the 5 × 5 matrices
  det(x_i, x′_j)det(y_i, y′_j) have rank exactly 4 (the 4 × 4 control is nonsingular).
- Contraction against four tests labelled by the real basis Q = {1, i, j, ij}: a match of two tests contributes
  −2Re(q̄′q) = −2·1_{q=q′}. Only the identity and the four transpositions with the last index survive, which gives
  16 e(x, x′)e(y, y′) + 8 Σ_q w_q w_q = 0, i.e. (8.5) with the factor −1/2. Sign bookkeeping checked. The
  Hermitian-form construction (8.8): with H = h₀ + h₁i + h₂j + h₃ij the values for q = 1, i, j, ij are −2h₀, 2h₁, 2h₂,
  2h₃, so the trace pairing is nondegenerate. Hermitian symmetry comes from (8.6), left scalar action from (8.7),
  and ι is unital and multiplicative by the composition rule. Read; correct.
- Cor 8.14 (positivity of H_D). Linking b to qx is done with u(x − a) = u(x) + u(a) + e(x, a); the odd term cancels
  under simultaneous negation. Nonnegativity of P along forward rank-one rays in the PSD cone passes to the linked
  polynomial, and any quaternionic combination becomes a real row of one type, whose diagonal value is a rank-one
  derivative ≥ 0. Correct. This is the positivity that gives |V₀| ≤ √ν D₀ in Prop 9.29 (round 24).
- Not rebuilt: Thm 8.7 (section functors), Props 8.18 onwards (transfer of an elliptic action), Thm 8.21
  (existential closure), the comparison at inert primes (§§8.6–8.9).
Script: `tools/rh_prop813_noncrossing.py`. PASS. The first run failed on my own over-tight absolute threshold for
the 4 × 4 control; I replaced it with a relative rank test.

**Round 29, RH separating flags (Def 4.19 / 6.18, used in Thm 7.2): they are impossible in ordinary linear algebra.**
This is a proves-too-much test on queue item 1.
- *What is required.* For every ε = 1/j there is a threshold D₀(ε) such that for all D ≥ D₀ and *every* list of at
  most log D pairs (k, g), g ∈ GL_{kD}(Z), there is a flag X on D copies of an object of rank 1/D with scores in
  [−20, 20], d(X^{⊕k}, gX^{⊕k}) ≤ ε + 2√(log k/log D) for each listed pair, and d(X^{⊕D}, τX^{⊕D}) ≥ 0.10, where τ
  transposes the D × D array.
- *Claim (mine).* No such flag exists in a rank category whose lengths are normalized dimensions of vector spaces
  over Q (or an ultraproduct of such) with the copy changes acting linearly. The argument:
  1. List three permutation matrices s₁, s₂, s₃ of the copies with k = 1 (the k = 1 bound is just ε). For random
     permutations the action on ordered pairs is, with high probability, 2-transitive with a uniform spectral gap
     γ. So conjugation on End(R^D) has invariants span{I, J} and gap γ (computed: γ = 1.38, 1.61, 1.57, 1.27 at
     D = 12, 16, 24, 32).
  2. For a cut V of U ⊗ R^D with projection P, ‖sPsᵀ − P‖²_HS ≤ 2(dim V − dim V ∩ sV). Integrating over the levels,
     d(X, sX) ≤ ε bounds Σ_s ∫‖[s ⊗ 1, P_t]‖² by O(ε)·dim.
  3. The gap then puts P_t within O(ε/γ) (normalized HS) of span{I, J} ⊗ End(U). The J part has rank at most
     dim U = dim/D, so X is O(√(ε/γ))-close to a repetition Y^{⊕D}.
  4. Repetitions are τ-invariant, so d(X^{⊕D}, τX^{⊕D}) = O(√(ε/γ)) < 0.10 for small ε. This contradicts (4.16).
  The script checks the gap, the projection inequality on random projections, and that τ fixes repetitions and
  moves non-repetitions.
- *What this means.* It is not a gap. The paper's generic category is an abstract Q-linear abelian category with
  real rank (Def 6.2, Def 6.27), and it builds the separating flags in a non-classical realization: §4.45,
  Prop 4.130, from "equality of two volumes on one tensor" of a tensor functional, and Thm 4.41's lift into
  Gaussian flags, which "can change the law even of an indicator function" (§6.4 guide). The paper never says
  that the property is classically impossible. My claim shows it must be, so the step from honest geometry
  (Riemann–Roch dimension counts, Taylor coefficients, Frobenius graphs, all in ordinary linear algebra) to the
  system carrying separating flags cannot be an exact rank-preserving functor. It has to be the metric embedding
  of Thm 4.41 plus the agreement check of §6.40 ("the two realizations agree on all the rank, degree and local
  comparisons needed"). By Prop 4.21 the flags are preserved by exact length-preserving functors, so no such
  functor can take the system back to vector spaces.
- *Consequence for the queue.* The weight in RH's existence claim sits on Thm 4.41, Prop 4.130 and §6.40: whether a
  non-classical category with these flags can at the same time carry every honest rank, degree and length used in
  Chs. 9–11. This sharpens queue item 1 and is the first thing I would ask Astra to read.
Script: `tools/rh_separating_flags_vect.py`. PASS.

**Round 30, RH Thm 4.41 (simultaneous approximation) and Prop 6.100 (assembly): where the two realizations meet.**
- Thm 4.41 has three parts.
  1. At each measured place, an exact length-preserving functor from the model category of §4.5 to the local
     predicate category of §4.4.
  2. A single generic predicate of codimension ρµ and height ≤ B(w) = ρω[w + t(R_F/2 + C₀ log(2/ℓ))], whose
     reductions lie in the local kernels.
  3. A *lifting metric system* carrying the integral matrix graphs, the separating flags and the binary
     permutations.
  So the separating flags sit in the lifting metric system, and honest local lengths enter through exact functors at
  each place. Local reduction R_v is a norm-preserving contraction (§4.1), not an exact functor out of the lifting
  system, so Prop 4.21's transfer does not apply and round 29's obstruction does not bite. This is consistent.
  Example 4.42 (one band at two primes, codimension 1/4, height ≤ (1 − e^{−1/4})(1 + C₀ log 8), reduction equal to the
  kernel at 2 since log 2 < 1 and only contained in it at 3): checked against (4.34).
- Prop 6.100 assumes the finite-height cuts of the second ambient are realized in neutral bundles of full
  arithmetic systems, preserving ranks, lattice operations and, in every sector and duration, the lengths of
  lattice expressions in reduced cuts. These are exactly the comparisons round 29 asks about, and the paper states
  them as a hypothesis to be supplied by Prop 6.123 and Lemma 6.101 (§6.40). That is where a second reader should
  look (queue 1a).
- Triangle condition in the proof: rank of U(s) ∩ V(s′) = w[det A − det(A − s[v]) − det(A − s′[v′]) +
  det(A − s[v] − s′[v′])] = c*ss′, because the determinant is affine in each rank-one decrement. Here
  c* = w det A[(vᵀA⁻¹v)(v′ᵀA⁻¹v′) − (vᵀA⁻¹v′)²] ≥ 0 (Cauchy–Schwarz), and it vanishes iff v, v′ are dependent,
  which primitivity of v + v′ excludes. The mesh argument (region area → T²/2) gives (6.61). Both checked.
Script: `tools/rh_prop6100_det.py`. PASS.

**Round 31, RH Prop 4.130 (separating flags, start) and Prop 9.14 (the bridge from honest counts).**
- Prop 4.130, §§4.45–4.46. The comparison tensor P devotes a fraction δ = 1/⌈R³⁰⌉ of its rows to the
  displacement tests A_{g,s} = B_k ∗ (gB_k − s), one per retained pair (k, g) with log k ≤ 400R and per strike on a
  mesh of [0, H]. The rest of the rows are copies of G = B_D ∗ (τB_D − H). The scales are R = log D, h = R^{−1/2},
  M = 10√R, H = (log R)³.
  - The entropy step: 0 ≤ v′ − v ≤ (h/2p)H(p, 1 − p) ≤ (h/2)log(e/p), where p = δ/#tests and
    #tests ≤ 2(R + 1)(2 + HR). Since log(1/p) = O(log R), this is o(1/H) (checked; the decay sets in for
    log R ≳ 35, so the "D above an absolute threshold" in the statement is genuinely large).
  - The concatenation triangle inequality (4.180), δ_v(A, C) ≤ δ_v(A, B) + δ_v(B, C) + O(h), by the block
    manipulation shown: read and correct.
  - The rest (§§4.47–4.49: transposition moves G a definite distance via (4.178), clipping, literal rays) is not
    read.
- Prop 9.14 is how honest geometry enters the system (and BSD Ch. 15 transfers every ordinary inclusion through it).
  In a mixed family, with the auxiliary block varied and the ordinary multipliers fixed, all ranks and local
  lengths of positive primitive constructions equal ρ₀ times the honest normalized counts of the ordinary marker
  factors, and |L[Q]| = ρ₀ det A. So the exotic part is a tensor factor of rank ρ₀ and honest ranks multiply. This
  partly answers round 29's question: honest section counts reach the system through tensoring with an auxiliary
  module, not through a functor out of it. The proof:
  - image length is concave along a progression of forms (pencil exact sequences);
  - a nonnegative concave sequence on Z is constant;
  - a cross term 2cZ_iµ_j is reached by the steps (Z_i/n + ncµ_j)² and −(Z_i/n)², each changing the length by a
    factor 1 + O(n⁻²) because 0 ≤ F₁ − F₀ ≤ F₀/N with N ≍ n²;
  - the slope formula (9.20) uses the Schur complement det(A)(C − BᵀA⁻¹B)_{ij} = det[[A, B_j], [B_iᵀ, C_{ij}]].
  All checked.
Script: `tools/rh_bridge_checks.py`. PASS. The first runs failed on my own overflow at R³⁰ and on a monotonicity
check that only holds asymptotically; both were fixed (logs; the monotone test applies for log R > 30).

**Round 32, BSD Chs. 10–14: why one rational point per quaternionic axis and not four (proves-too-much test).**
- *Setup.*
  - Ch. 10 bounds the multiplicity space by complex rank 2r_an (r ≤ 2/β with β = 1/r_an, L36910), i.e.
    quaternionic rank r_an and real dimension 4r_an (d = 4r_an, L37354).
  - Thm 12.1 builds r_an quaternionic axes, each with four horizontal marks representing 1, i, j, ij (Def 11.18),
    with real Gram matrix the identity on all 4r_an marks, and every external product semistable (Thm 13.6(1)).
  - Thm 15.1's hypothesis (15.1) and its hypothesis 1 would therefore hold for all 4r_an marks.
  - If Chs. 13–15 worked for every mark, the paper would extract 4r_an independent rational points. That is false:
    37a1 has r_an = 1 = rank.
  So some step has to use the first mark (the "real direction") specially.
- *Where the asymmetry is.* Thm 13.6(2) (L41204) translates horizontal markers only along µ₁, through the bundles
  c_i(z_i − t_iµ₁)², and the matched cones of Def 13.3 pair a vertical label g ∈ E[2^∞] with the horizontal label
  ±g + τ. So the matching is realised by Z-endomorphisms of E (±1, plus a translation), which is the real direction
  1 ∈ H, since the vertical/horizontal pairing is s_j = Re(s ē_j). For a non-CM curve, End E = Z, so the marks i, j, ij
  have no torsion-label matching and the translation machinery of Ch. 13 does not exist for them. For a CM curve
  D = C, and i is the CM endomorphism (embedded by the tangent action, RH Ch. 8). A translation along i would
  produce αP ∈ E(K) \ E(Q), and Lemma 15.15's count of degree-one places (round 18) rejects such a point: only half
  the primes split in K. So the argument as written extracts exactly one rational point per axis, which is
  consistent. Test passed structurally, though I have not read Thm 13.6's proof line by line to confirm that nothing
  else would let the i-direction through.
- Algebra checked:
  - Example 13.5 (rank density linear in the two widths);
  - Def 13.4's simplex probability s^d/(d!∏H_i) (Monte Carlo);
  - (13.2) ⇒ e < H_i(ν) for ν ≥ ν₋;
  - the match between (13.12) and (13.4): a = b + (r₀ + 1)β = g + nh′, and the deficit factor ≤ (1 + .3/d)^{2d} < e^{0.6} < 2;
  - the bracket identity in (14.1).
- Not rebuilt: the proofs of Thm 13.18 (conservation and amplification), Thm 14.3 (recurrence via packing of subset
  sums, Lemma 14.29), and Chs. 10–12 beyond the rank bound.
Script: `tools/bsd_ch13_14_checks.py`. PASS.

**Round 33, the Lean route and the outside build (~13:05Z).**
- *Outside build.* Two press write-ups (i10x.ai, superpowerdaily.com, read ~13:05Z; secondary sources, not Sutherland's own page)
  report that Andrew Sutherland (MIT) checked commit 25d68c071b48, the same commit this review reads, on 20 Dec at 05:24 CET:
  40 of 40 checks passed across the five comparator challenges (BSD, ShaFiniteness, ShaAV, FunctionFieldBSD,
  TateDivisorsSurface), each built from source with no cache, four kernels plus Comparator, axioms only propext,
  Classical.choice and Quot.sound. The BSD challenge statement is the Formal Conjectures `weakBSD` (read in round 1).
- *RH m = 1 is inside that build.* `weakBSD` ← `RADCOM.independent` ← `EllipticRank.upper` ←
  `upper_of_arithmetic _ arithmetic`, and `Arithmetic` is `RankBound ∧ EllipticRH ∧ Radial` for every E/Q. So the
  kernel checks of the BSD challenge recheck a full proof of `EllipticRH`. I read the statement (RankCircuits/Arithmetic.lean
  L37–56): Λ = N^{s/2}(2π)^{−s}Γ(s)L(s) on Re s > 0, entire, Λ(2−s) = ±Λ(s), L the entire continuation of the true Euler
  product (Mathlib local polynomials), conclusion every zero of Λ has Re s = 1. It quantifies over all such completions, so it is
  at least as strong as RH for L(E,s). Faithful. It is OAI-written, not a Formal Conjectures statement, and was not its own
  challenge, so it rests on my reading of six lines.
- *The Lean's RH route is not the paper's.* (`tools/lean_route_audit.sh`, log `logs/lean_route_audit.log`.)
  - The RH branch (EllipticRank 2124 files + RankCircuits 4691) imports nothing from BSD/. It reuses the ERH and Schanuel Lean
    price and tensor libraries (the trunk in Lean).
  - It uses Mathlib's `Quaternion` in one file (in the modularity part), while the paper's critical line (Thm 11.17, uniform in m,
    m = 1 included) runs through Ch. 8 (quaternionic forms) and Ch. 9 (Haar laws on the quaternion unit groups). Quaternions in
    the Lean live in BSD/ (814 files, the point construction). Caution: ℍ is also the upper half plane, so I counted only
    `Quaternion`.
  - It is full of SA (Dec 14) vocabulary: `Bose` 88 files, taps, windows, probes, momentum. The RH paper only says "compare" for
    SA (round 20). So the Lean seems to prove RH m = 1 along an SA-style route, as the Schanuel and Beal Lean did.
  - This is from names and imports, not a proof-by-proof map. Not confirmed.
- *What this changes.*
  - Weak BSD over Q and RH for L(E,s) (m = 1) are now kernel-checked by an outside party, on standard axioms, against
    statements I have read. Odds ~97% each.
  - Ш finite for abelian varieties over number fields (ShaAV), full BSD over function fields, Tate in dimension ≤ 2: also
    reported passed. ~95% each, the residue being the statements (ShaAV statement not re-read tonight; it was read in round 1).
  - The papers are a separate question. The Lean does not certify the RH paper's Chs. 4, 6, 8–9 (queue items 1a, 0, 1, 2),
    nor symmetric powers m ≥ 2, nor Tate beyond dimension 2. Round 29 stands for the paper, not for the theorem m = 1.
  - BSD/C02–C16 mirror the BSD paper's 16 chapters by name (C10 auxiliary curve is quaternion-heavy, C15 `Independent`,
    C16 `Analytic`), which suggests the point construction follows the paper's own Part II. Small upward nudge for the BSD
    paper as written: 60% → 65%.

**Round 34, RH Lemma 6.101 (realization and change of system, §6.40): where the separating flags land.**
- *What the lemma does.* It realizes each array of the second ambient (a dense metric system from Thm 4.41(3), with
  integral matrix graphs, separating flags and binary permutations) by Thm 5.29, restricts to a saturated subbundle at a
  cut of finite height, and passes to an ultralimit; "every weak level of a flag of height zero has height zero. Thus
  such flags are realized in the neutral category with their ranks unchanged, giving the separating and binary data by
  Proposition 4.21."
- *Test against round 29.* If "the neutral category" were honest arithmetic bundles, separating flags would sit on D
  copies of an honest space with linear copy changes, which round 29 rules out, and the lemma would be false. It is
  not: Thm 5.29's category is a "full coherent arithmetic category" built over the generic category G by the abelian
  envelope (Prop 5.32), and its neutral objects (semistable bundles of slope zero) have generic fibres in G, which
  comes from the metric system and is abstract. So the lemma is consistent with round 29. Smaller checks: the
  1/3–2/3 level argument (rank error ≤ 9 × squared distance, Chebyshev) and the slope integral (nonpositive slopes,
  so ∫|slope| = −degree → 0, uniform integrability with unbounded ranks) are right.
- *Sharper statement of round 29 (new script).* The spectral gap behind round 29 is the gap of the permutation
  superoperator on End(R^D) alone; tensoring with End(U) leaves it unchanged for every dim U (checked n = 1, 2, 3 at
  D = 8: gap 0.6710 each time, kernel exactly span{I,J} ⊗ End(U)). So the obstruction also covers ultraproducts of
  normalized-dimension subspace lattices over subfields of R, continuous geometries over Q, and projection lattices
  of finite von Neumann algebras M ⊗ M_D. In plain terms, G must be genuinely non-Hilbertian: no trace-normalized
  inner-product model of the bare register can carry the separating flags.
- *What a second reader should check (added to queue 1a).* That nothing in Chs. 6–11 treats the bare register or its
  copies as honest, for instance by choosing a basis, an inner product, a Gram determinant or a trace on the register,
  or by realizing it inside the spaces of sections. 17 occurrences of "bare register" (all in Chs. 4, 5, 17–18-thousand
  lines, 27k, 32–33k); I found none of these moves, but have not read all uses in Chs. 7–9.
- The Lean (round 33) proves RH m = 1 without this machinery, so this concerns the paper's route and m ≥ 2 only.
Script: `tools/rh_separating_flags_uniform.py`. PASS.

**Round 35, RH Thm 7.2's actual hypothesis and Lemma 7.12 (separating permutations).**
- *Thm 7.2 needs less than (4.16).* Its "weaker hypothesis" asks only for three integral unimodular tests fixed before
  the flag (Lemma 7.12: a Walsh shear on two repeats, a permutation of bit-string copies, a direct sum of parity signs),
  with D = 2^{n r0}, displacement ≤ 10/√n + 10√(log j/log D) and transposition displacement ≥ 0.01. Round 29's
  obstruction used three *random* permutations, which are not among these tests. So round 29 shows [round 47: only in an HS metric] that the full
  (4.16) is non-classical, not that Thm 7.2's hypothesis is. Whether an honest vector-space flag can pass the three
  structured tests is open (I could not settle it tonight). If it can, the non-classical step could be bypassed for
  Thm 7.2, which would be a real simplification; if it cannot, nothing changes. Logged for Astra under queue 1a.
- *Checked by computation* (`tools/rh_lemma712_checks.py`):
  - H² = D·I (so H⁻¹ = H/D) while the shear [[1, H], [0, 1]] is integral and unimodular;
  - the transposition of F₂^m × F₂^m is three additions, and conjugating an addition by H on the changed index gives
    the diagonal sign (−1)^{a·b} (m = 1, 2, 3), which is the step "10⁻⁴√n/42 ≤ 3d + O(1)";
  - the greedy choice of D = 2^{n r0} block-preserving permutations pairwise differing on ≥ r0/2 positions:
    available 2^{4n r0 − log₂(e) r0 + o}, each excludes ≤ 2^{r0 + 2n r0}, which works once 4n − 1.44 > 3n + 1, so for
    n ≥ 3 (n = 2 fails, as a control; the lemma says "sufficiently large n");
  - close Gaussian pairs: exact χ² probability below the density-times-ball-volume bound (C δ)^n, with effective
    C → √(e/2) ≈ 1.166, so the union over 2^{8n} pairs in a block is small once δ < 1/(256 C) ≈ 0.0033.
- Not rebuilt: the rest of Lemma 7.12 (the sign identity of Lemma 7.10 and condition 3, L = O(√(n/R))).
Script: `tools/rh_lemma712_checks.py`. PASS.

**Round 36, a classical model for Thm 7.2's conclusion (distillation, and a sanity check on round 35's question).**
- On E × E take L = a f₁ + b f₂ + c(Δ − f₁ − f₂), with f₁, f₂ the fibres and Δ the diagonal. Then L² = 2(ab − c²),
  L·f₁ = b, L·f₂ = a, and (Δ − f₁ − f₂)² = −2 with the class orthogonal to both fibres. By Riemann–Roch on an abelian
  surface, h⁰(L) = ab − c² for ample L. So Thm 7.2's target rank (ab − κ)₊ on one pair of axes (Example 7.3) is
  exactly the section count of a line bundle twisted by the diagonal, with κ = c². Example 7.3's boundary limit
  (1/ε)[(κ/ε + s)(ε + ε²r/κ) − κ] = s + r + εsr/κ → s + r also checks.
- *What this says.* The conclusion of Thm 7.2 has an honest geometric model: the diagonal of E × E. The paper cannot
  use it directly because one of its two variables is the abstract frequency-band coordinate of the restriction
  family, not a curve; Ch. 9 then pairs that variable with an ordinary copy of E through torsion labels, "a subobject
  analogous to a thickening of the diagonal". So the separating flags are the paper's way of manufacturing a
  diagonal for a variable that has no points. This is the clearest one-line description of RH Part II I have found,
  and it goes in SUMMARY's method section. It does not settle round 35's question: a classical model of the
  conclusion is not a classical flag meeting the hypothesis.
Script: `tools/rh_thm72_classical_model.py`. PASS.

**Round 37, Tate in every dimension: the step above surfaces is published classical work.**
- Tate §14 (Cor 14.1, L3830–3897) gets the Main Theorem from Thm 1.1 (smooth projective surfaces over finite fields,
  not necessarily geometrically connected, Q_ℓ, plus the pole order) by three classical steps:
  1. finite fields, dimension ≥ 3: Morrow's account of de Jong's reduction (Lefschetz pencil member with minimal
     multiplicity of 1 − QT via Deligne's lcm theorem, Katz–Messing, crystalline weak Lefschetz, Morrow's lifting
     criterion, then hyperplane sections in dimension ≥ 4, Kahn's induction);
  2. finitely generated fields: Ambrosi, Pure Appl. Math. Q. 14 (2018), Cor. 1.2.3. I read its statement (ar5iv,
     ~13:20Z): hypothesis = Tate for divisors on every smooth projective surface over every finite field of
     characteristic p; conclusion = T(k, 1, ℓ) for every finitely generated k, where T is defined for smooth *proper*
     varieties. So "smooth proper" in the Main Theorem is covered by Ambrosi, with no separate alteration step
     needed in the text. The paper supplies the equivariant splitting Ambrosi uses (§2.3.4) from its own index
     argument; read, fine;
  3. integral Z_ℓ over finite fields: Kummer, Lang's theorem, Br(F_q) = 0. One-cycles by hard Lefschetz. Artin–Tate via
     Milne (characteristic 2 via Illusie, as the text explains).
- Thm 1.1 for surfaces is exactly the Lean challenge TateDivisorsSurface ("dimension at most two over a finite field",
  Q_ℓ and Z_ℓ), reported passed. So the Tate conjecture for divisors over finitely generated fields of
  characteristic p rests on a checked Lean theorem plus refereed published reductions. Odds for "Tate in full
  generality is true": ~65% → ~92%. Function-field BSD is its own Lean challenge (reported passed).
- So after round 37 everything in the release except RH for Sym^m, m ≥ 2, has either a checked Lean proof or a
  checked Lean proof plus published classical reductions.

**Round 38, what is specific to symmetric powers m ≥ 2 (the one claim with no Lean).**
(Round 14 already checked (11.12) numerically on 11a1, 37a1, 32a1, 27a1 for m ≤ 4; not redone.)
- *The m ≥ 2 path.* Thm 11.17 ← (11.12) ← Lemma 11.15 applied to the real and imaginary parts of the matrix entries of
  Sym^m on the complement of the invariants ← Lemma 11.11 (11.5) in degree 2m + Lemma 11.9 ← Prop 9.46. Automorphy
  for m ≥ 2 is imported from published work: Newton–Thorne (non-CM) with Godement–Jacquet, Harron–Lei and Hecke
  theory (CM), Carayol for the local parameters. Nothing in Chs. 4–10 depends on m: the same restriction family,
  phase and Haar law serve every m. The degree enters only through (11.5).
- *(11.5)'s degree dependence, read.* The averaging operator T preserves the finite-dimensional space of restricted
  polynomials of degree ≤ n (quaternion multiplication is bilinear); translation is continuous in operator norm
  there, so shrinking the support of U gives ‖T⁻¹ − 1‖ < c/(2C) and f = M⁻¹T⁻¹H ≥ c/2 > 0. The change of variables
  (u, v) = z(t′, v′)⁻¹, t′ = t − u, v′ = v⁻¹γ, gives e^{−t}M(Tf)(γ). Fine; the constant depends on n, which is allowed
  (C_{E,n,h} in (11.11), O_{E,m,h}(1) in (11.12)).
- *Representation theory, checked* (`tools/rh_thm1117_reps.py`): invariants of Sym^m have dimension e_m (0 for SU(2);
  for Pin(2), 1 iff 4 | m); j acts on the middle monomial by (−1)^{m/2}; the pointwise identity
  Σ_u u(γ)u(γα) = Re tr U(α) on the complement; Re tr Sym^m(h^j) = b_m(p^j), m ≤ 6, j ≤ 3.
- *Two consequences.*
  1. [Corrected in round 51: "equivalent" should read "implies".] By Peter–Weyl, Lemma 11.15 for all mean-zero polynomials of degree ≤ n is equivalent to (11.12) for m ≤ n,
     hence to RH for Sym¹, …, Sym^n. So the paper's m ≥ 2 stands or falls with its route for m = 1. Since the Lean
     certifies m = 1 by a different route, the odds for m ≥ 2 are the odds of the paper's Part II route as such.
  2. For a CM curve and m ≡ 2 (mod 4) the middle line is the quadratic character ε_K, so Thm 11.17 includes GRH for
     L(s, ε_K). That also follows from ERH for ζ_K = ζ·L(ε_K), which the ERH paper proves and Sutherland's build
     checked. Consistent, not circular (the RH paper uses ERH only in Ch. 3's interpolation and Lemma 11.13 for ζ).
- Odds unchanged: RH for Sym^m as written ~62% (~70% with local repairs).
Script: `tools/rh_thm1117_reps.py`. PASS.

**Round 39, RH Prop 4.130 hypothesis 2, (4.178): exactly where the separating flags stop being classical.**
- Prop 4.130 (§4.45) builds the separating flags from one comparison tensor P and a row permutation S = S⁻¹, under
  three hypotheses on the shifted lattice of a tensor functional. Hypothesis 1 says, among other things, that every
  invertible rational copy change fixes a repetition and that a point fixed by signed permutations is a repetition, so
  the flag must be far from a repetition. Hypothesis 2, (4.178), is the lower bound
  d(P, SP) ≥ liminf_m (2/√m)[v(P^{⊗m} ∗ (SP)^{⊗m}) − m v(P)], with v′ ≥ v and equality on P.
- *Classical test.* For any rank-type volume (log rank of the center flattening, or sup_u [u + log rank of the span of
  center slices of score ≥ u]) concatenation obeys v(A ∗ B) ≤ max(v(A), v(B)) + log 2, and S preserves v. So the
  bracket is at most log 2 and the right side of (4.178) is 0. Checked on 30 random tensors, m ≤ 3: worst gain
  exactly log 2. So (4.178) only bites for a volume whose gain on concatenated tensor powers grows like √m, the
  Gaussian (pressure) scale of §§4.43–4.47 (h = R^{−1/2}, R = log D, the variance term in the proof of (4.172)).
- *What this adds to round 29.* Round 29 showed separating flags cannot live in any Hilbertian rank model; here is
  the mechanism the paper uses instead: a √m fluctuation gain that no rank functional has. A second reader should
  check §4.47 (L24126–24296), where (4.178) is supplied for the actual functional of Prop 4.115. This is now the most
  specific pointer in queue item 1a.
- No gap; consistent with rounds 29, 34.
Script: `tools/rh_4178_classical_gain.py`. PASS.

**Round 40, RH §4.47: the √m gain that makes transposition move (bare-wire case) and the score lowering (4.185).**
- *The mechanism, rebuilt.* Prop 3.154 gives the volume of a two-wire switch at separation w with d rows as
  E(w√(log d)·G − s)₊ + O(w), G standard normal. This is a Gaussian-width law; a rank functional would give at most
  w log 2 (the proposition's own sharpness example). In §4.47, with h√R = 1 (R = log D), the midpoint switch has
  size D^m and volume √m/√(2π); the second endpoint has size D^{2m} and volume √(2m)/√(2π); convexity in the four
  transverse coordinates gives the original volume ≥ 2·mid − end = (2 − √2)√m/√(2π), the constant of (4.184).
  Monte Carlo at R = 50, 400 and m = 4, 16 agrees to three decimals. The PDF text extraction drops the radical in
  "2/√2π at the second endpoint"; the value must be √2/√(2π) (with 2/√(2π) the bound would be 0). Confirmed from the PDF
  bounding boxes (page 462: radicals at x = 489.8 before "2/" and at x = 509.8 before "2π"), so it reads √2/√(2π);
  an extraction artefact, not an issue (checked in round 51).
- *So the separating flags come from the ATG spectral points.* The "geometric tensor functionals" of RH §3.10 have
  switch volumes growing like √(log d), the Gaussian behaviour of the Euclidean asymptotic spectrum (Nov 24, ET).
  That √(log d) is what round 39 showed no rank functional has, and what round 29 showed no Hilbertian model can carry.
  The three rounds fit together.
- *(4.185), checked:* for q ≥ M = 10√R, h D²(2 + q)⁸ e^{−q/h} is decreasing (8/(2 + q) < 1/h) and is e^{−7.9R} or
  smaller at q = M; (2 + M)⁸ = O(R⁴). Walsh interpolation: Hoeffding radius √b·log b leaves exceptional probability
  ≤ 2e^{−2(log b)²}; polynomial degree O(√b log b), so at most e^{O(√b (log b)²)} product maps (≈ 2.0·√b(log b)² at
  b = 64…1024), i.e. e^{O(√R (log R)²)} as stated.
- Not rebuilt: the passage from U to P (lowering the extra scores step by step, so that the per-copy error does not
  grow linearly in m), §4.48 clipping and interpolation, §4.49 literal rays.
Script: `tools/rh_447_transposition.py`. PASS.

**Round 41, RH §4.47 continued: from the bare wires U to the comparison tensor P, and (4.188).**
- *Why the passage is delicate.* A fixed volume error per copy would cost m·f(0) on the m-th power, which divided by
  √m blows up; the gain to be kept is only of order √m. So the extra scores are lowered along a mesh and each step's
  error is charged through the gain triangle inequality (4.180).
- *Checked:*
  - the product subgradient (4.186): −p(q) is a subgradient of the convex f, so 0 ≤ p(q) ≤ f(q − 1) ≤ η_D(1 + q)⁻⁸
    (u = −1 in f(q + u) ≥ f(q) − u p(q), with f ≥ 0) and p is nonincreasing;
  - (4.187) from (4.180) with the pointwise-minimum intermediate tensor: the Bernoulli deviation gives Δ√(m p(q)), and
    f(q) − f(q′) ≥ Δ p(q′) gives the drift term mΔ(p(q) − p(q′));
  - the mesh (b = ⌈√m⌉, (1 + q)⁻¹ from 1 to 1/b in steps 1/b): Δ ≤ 2(1 + q)²/b and 1 + q′ ≤ 2(1 + q) at every step;
    ΣΔ√p ≈ 0.33√η and ΣΔ(p − p′) ≈ 1.33 η/b for the worst admissible p = η(1 + q)⁻⁸ (m up to 10⁶); the last-point term
    m f(b − 1) and the O(bh) step errors; total over √m stays below √η + η + h;
  - 2(2 − √2)/√(2π) = 0.4674 > 0.46, so (4.178) gives d(P, SP) ≥ 0.46 − o(1), and the tests occupy a fraction δ of the
    rows at cost ≤ δM², giving (4.188) d(G, τG) ≥ 0.46 − o(1).
- With rounds 39–40 this closes §4.47 except Lemma 3.150's scored sector formula (used, not rebuilt). No gap.
Script: `tools/rh_447_mesh.py`. PASS.

**Round 42, RH §4.48 (the separating segment): from d(G, τG) ≥ 0.46 to the 0.10 of (4.16).**
- *Checked:*
  - 4∫₀^∞ C(a, s) ds = 2E(aZ)₊² = a², C(a, s) = E(aZ − s)₊;
  - the gate bound: with a = 2h√(log k) and h = R^{−1/2}, the squared displacement is 4 log k/R, i.e. distance
    2√(log k/log D), exactly the slack allowed in (4.16);
  - (4.190): 4(40C(2, 10) + ∫₁₀^∞ C(2, s) ds) = 1.7·10⁻⁵ < 0.002, and C(2, 2z) ≤ e^{−z²/2};
  - "2∫₀^H L_s(Z₁) ds ≥ 0.462" is 0.46², not 0.462: the PDF bounding boxes show a raised small "2" (page 465,
    height 7 pt against 14 pt, baseline 6 pt higher). With 0.46² the chain closes: 0.46² − 0.002 = 0.2096, so the
    clipped swap distance is ≥ 0.4578 ≥ 0.45; then 2r ≥ 0.45, and (4.191) gives t⁻¹d ≥ r/2 ≥ 0.1125 > 0.10;
  - the barycenter step: X₀ minimizes the mean squared distance to the signed-permutation orbit (CAT(0)), every orbit
    point is at distance r from X₀, so some πX is at distance ≥ r from X_t, and the triangle inequality gives
    d(X_t, πX_t) ≥ tr; realizing π on the active index as τUτ with UY_t = Y_t gives tr ≤ 2d(Y_t, τY_t).
- Only §4.49 (finite joins of literal rays) remains of Prop 4.130's proof. No gap.
Script: `tools/rh_448_segment.py`. PASS.

**Round 43, RH §4.49 (finite joins of literal rays): Prop 4.130 now read through.**
- *Checked* (scalar model: scores as vectors, join = max, meet = min, valuation = mean, as in (4.1)–(4.2)):
  - the interpolation formula max_u[min(0, z − u) + tu] = tz on [−20, 20], with mesh loss ≤ tρ (2000 random cases);
  - the shift bookkeeping (diagonal ray s = t(u + 20), secondaries +40t, final −20t gives J₀ + tu on primaries and
    C + 20t on secondaries), and that u = −20 returns the primary block because clipping keeps X₁ ≥ X₀ − 20;
  - the valuation increment s/2 of (A ⊕ C) ∨ Δ((A ∧ C) + s) for equal blocks, which with (4.179) identifies the
    literal ray;
  - displacement of the regrouped array = primary displacement × √(primary fraction), since secondaries are fixed;
  - discarded gates have 2√(log k/R) > 40, i.e. k > D⁴⁰⁰, where the scalar bound 40t suffices.
- With rounds 31 and 39–42, every section of Prop 4.130's proof (§§4.45–4.49) has now been read by C, with the
  numerical steps checked. Not rebuilt: Lemma 3.150's scored sector formula and Prop 3.154 itself (used as stated).
  Queue item 1a narrows to Thm 4.41's proof (§§4.50–4.56: transfer along scales, Busemann limits, adjoining the tests)
  and §6.40's Prop 6.123.
Script: `tools/rh_449_joins.py`. PASS (first run overflowed in the D⁴⁰⁰ check; fixed by working in logs, 8e320e7).

**Round 44, RH §4.54 (rescaling along arithmetic scales, the end of Prop 4.136's proof).**
- *What it does.* Separating rays proved for times 0 < t ≤ 1 are pushed to the whole ray by rescaling distances by λ_i
  (λ_{i+1}/λ_i → 0) and taking time λ_i t for time t; two-point interpolation keeps the displacement laws fixed, so
  the rescaled families are tight. Then (4.194), the Busemann bounds B_x(m(t)) ≤ ct and E(ct − B_x(m(t))) ≤ F₀/W.
- *Checked:*
  - (4.202): B_{i+1} ≤ b_i + λ_iF₀/W makes b_i + (F₀/W)Σ_{j≥i}λ_j nonincreasing, so b = lim b_i exists;
  - c = inf_u b(u)/u is the right derivative at 0 (b convex, b(0) = 0), and b(λ_i t) ≥ cλ_i t;
  - the mean bound ct − b_i(λ_i t)/λ_i ≤ (F₀/W)Σ_{j≥i}λ_j/λ_i, with the tail ratio ≤ 1/(1 − η_i) → 1. For λ_i = e^{−i²}
    the ratio is 1.05 at i = 1 and 1 + 10⁻⁸ by i = 14. Control: λ_i = 2^{−i} (ratio not tending to 0) gives tail ratio
    2, so the hypothesis λ_{i+1}/λ_i → 0 is exactly what makes the constant F₀/W rather than 2F₀/W.
- Not rebuilt in Thm 4.41's proof: §4.51 (Busemann limits and projections), §§4.52–4.53 (adjoining the tests,
  comparing all products), §§4.55–4.56 (common generic space, finitely many places). No gap in what was read.
Script: `tools/rh_454_rescaling.py`. PASS.

**Round 45, audit: does RH Chs. 6–11 ever give the band register honest linear structure? (queue 1a check)**
- Rounds 29 and 34 showed the separating flags cannot sit on an honest (Hilbertian) object, so a step that picks a
  basis, inner product, Gram matrix or trace on the band register or its copies would be fatal.
  `tools/rh_honest_register_audit.py` lists every such phrase in Chs. 6–11 (L28000–52000): 94 hits. By the object
  named within two lines: 19 on spaces of sections (honest Riemann–Roch spaces, legitimate), 33 on real parameter
  spaces (widths, tangent spaces, axes, Gaussian test columns in R^m), 10 flag traces (Def 6.81, an integral of
  ranks, intrinsic), 6 quaternion/Frobenius coordinates, 2 number-field lattices, 24 other.
- I read the 24 others. They are: Ch. 7's random-matrix moment computations (Gaussian columns, L39011–39151);
  Example 7.69, an illustration in a tensor product of vector spaces, not used in a proof; Ch. 8's Gram kernels
  (8.11), which are Gram matrices of unitary representations π_l of the compact group evaluated on edge labels, i.e.
  on the law of the labels; rational bases of symmetric matrices and of relations; and §11.5's orthonormal basis of
  Sym^m. None is a basis, inner product or trace on the band register, and no hit mentions the register or the band
  within one line.
- So the check that rounds 29/34 asked a second reader to make finds nothing at the level of a phrase audit. It cannot
  rule out an implicit use, so queue 1a keeps it, worded as "read the realization functors of Ch. 6 for an implicit
  honest model".
Script: `tools/rh_honest_register_audit.py`. (Lists and counts; the reading of the 24 is by hand.)

**Round 46, correction to round 33: what the outside build page itself shows (~13:25Z).**
- Sutherland's own page (math.mit.edu/~drew/openai-bsd/, the copy my fetch tool returned was stamped 04:15 UTC, page
  updated 04:03 UTC) shows commit 25d68c071b48, Lean v4.34.1, axioms propext/Classical.choice/Quot.sound, and "31 of 40
  checks passed so far", none failed: ShaFiniteness 8/8; BSD 5/8; ShaAV, FunctionFieldBSD, TateDivisorsSurface 6/8 each,
  with Comparator and Lean paranoid still running. A dev.to write-up (updated 13:12 UTC) says BSD reached 8/8 by 04:28
  UTC and the family stood at 38/40 with zero failures; the i10x/superpowerdaily pieces say 40/40. I could not see the
  final state on the primary page. So round 33's "40 of 40" is the press figure, not something I read at the source.
  What I can say is: weak BSD 8/8 (secondary, consistent with the primary page's partial state), Ш over Q 8/8 (primary),
  the other three at least 6/8 with no failure (primary). The same write-up mentions a separate compile of BSD.lean by
  a third person (24 minutes); not checked.
- Odds: unchanged for weak BSD and RH m = 1 (~97%; the BSD challenge, which contains EllipticRH, is the one reported
  8/8). ShaAV, function-field BSD and Tate surfaces stay at ~95% but rest partly on the secondary reports.
- SUMMARY and METHODS wording corrected accordingly.

**Round 47, CORRECTION to round 29 (and to the parts of rounds 34, 45 that lean on it): my impossibility argument
for honest separating flags has a hole.**
- *The hole.* Round 29's chain was: rank-near-invariance under three random permutations ⇒ (HS inequality, fine)
  the projections nearly commute in Hilbert–Schmidt norm ⇒ (spectral gap, fine) P is HS-close to the commutant, i.e.
  to a repetition ⇒ (step 4) the transposition moves X^{⊕D} by O(√(ε/γ)) in the paper's metric. Step 4 is wrong as
  argued. The paper's flag distance is the RMS of score differences in the *joint law*, which in a vector space is
  given by dimensions of intersections of levels, i.e. a rank metric. HS-closeness does not give rank-closeness: two
  generic small perturbations of the same half-dimensional subspace are HS-close yet meet in 0, so their rank
  distance is maximal. The script `tools/rh_separating_flags_vect.py` checks only the HS steps and that repetitions
  are τ-fixed, so it does not cover step 4 either.
- *What is left.* The HS steps are right, and they do prove the statement for the Hilbert–Schmidt version of the
  metric. For the rank metric the question becomes a rank-stability question. For "twisted repetitions"
  V = ⊕_a Y_a (a subspace Y_a in copy a) it is exactly this: the near-invariance tests measure the average rank
  distance d(Y_a, Y_{s(a)}) along the edges of the Schreier graph of the three permutations, and the transposition
  measures the average over all pairs. So honest separating flags exist in this family iff expander Schreier graphs
  admit maps into the rank-metric Grassmannian with edge lengths ≤ ε and average pair distance ≥ 0.1, i.e. iff a
  Poincaré inequality fails for that metric. For coordinate subspaces (an L¹ metric) it holds, so those cannot work;
  for general subspaces I do not know. So whether honest linear algebra can carry the separating flags is OPEN, not
  settled as round 29 said.
- *What changes.*
  - The "structural finding" in SUMMARY and METHODS is withdrawn as stated. What stands: the paper builds the flags
    from Gaussian-width volumes whose concatenation gain grows like √m, while every rank functional gains at most
    log 2 (rounds 39–42). That shows the paper's *mechanism* is non-classical; it does not show that no classical
    construction exists.
  - Round 34's consistency check of Lemma 6.101 is no longer needed for consistency (there is no proved obstruction
    to be consistent with); its readings of the lemma stand. Its uniform-gap script is still correct, for the HS
    statement only.
  - Round 45's audit loses its motivation as a gap hunt, but its result (no basis, inner product or trace on the band
    register in Chs. 6–11) stands as a description.
  - Round 35's question (can an honest flag pass Lemma 7.12's three tests?) and the round-29 question are now the same
    kind of open question. If honest separating flags exist, the non-classical part of RH Part II might be avoidable,
    which would be a genuine simplification.
  - No effect on any verdict or odds: round 29 never found a gap in the paper, and the paper does not claim the
    impossibility.
- Also corrected: SUMMARY's structural section, METHODS bullet 2, ASTRA_QUEUE item 1a, PROOF_MAP row 78.
- *Addendum (same round).* One natural route to rescue round 29 for twisted repetitions would be an L¹ embedding
  of the rank metric (L¹ metrics satisfy the expander Poincaré inequality). It fails: in R², the three lines, 0 and R²
  have d(L_i, L_j) = 2, d(L_i, 0) = d(L_i, R²) = 1, d(0, R²) = 2, a K_{2,3} pattern; in L¹ three points between a and b
  at |a − b| = 2 have pairwise distances summing to at most 4, not 6. So the rank metric is not L¹-embeddable and the
  question stays open.

**Round 48, BSD Ch. 12's quaternion split (from 4r_an coordinates to r_an directions).**
- BSD L26233 and §12.13: once the space carries the right H-action from Thm 10.14 and the left action from Frobenius
  (after enlarging it if necessary), it is a module over H ⊗_R H^op ≅ M₄(R); the four diagonal matrix units split it
  into four isometric summands, and the projection onto the first is z ↦ (z − izi − jzj − (ij)z(ij))/4 = Re z. So
  the first summand has dimension ≥ r_an and gives the r_an translation directions.
- *Checked* (`tools/bsd_ch12_quaternion_split.py`): the 16 maps L_aR_b are linearly independent and the two sides
  commute, so H ⊗ H^op = M₄(R); the projection formula on 100 random quaternions (it is the conjugation average
  (1/4)Σ ū z u, an idempotent of rank 1 on H); on H³ the four idempotents L_u P L_uᵀ are orthogonal, of rank 3 each,
  and sum to the identity. This is the same "real direction" that round 32 found to be the only one Ch. 13 can
  translate, which is why exactly r_an points come out.
- Not rebuilt: the realization of the two actions in the ultralimit (§12.13's diagram category, Lemma 12.18).
Script: `tools/bsd_ch12_quaternion_split.py`. PASS.

**Round 49, Sha §24.1: Taylor packets on the torsion grid (Def 24.1, Example 24.2, Lemma 24.3's counts).**
- *Checked* (`tools/sha_24_taylor_packets.py`, exact arithmetic):
  - |I_J| = e·C(J − 1, g) by brute force (g ≤ 3, J ≤ g + 5, e ≤ 3), so the evaluation matrix has m = d^{2g}e·C(J − 1, g)
    rows over the d^{2g} grid points;
  - N = h⁰([d]*H^J) = d^{2g}eJ^g/g! (Riemann–Roch on an abelian variety) and m/N = Π_{i≤g}(1 − i/J) exactly, so the
    kernel has dimension N(1 − Π) ≈ g(g + 1)N/(2J) = O_g(N/J), as §24 says ("length zero after normalization");
  - Example 24.2 (g = 2, J = 4): the packet is u₂^j (j < 2e), u₁u₂^j (j < e), 3e monomials; for e > 1 swapping the
    parameters would trade the retained u₂² for the omitted u₁², as remarked.
- Not rebuilt: Lemma 24.3's surjectivity proof (Koszul restriction along the Bertini flag, the isogeny x ↦ t_x*H^b ⊗ H^{−b},
  vanishing by pullback along [l]); it is standard in shape. Ш is in any case covered by the Lean check.
Script: `tools/sha_24_taylor_packets.py`. PASS.

**Round 50, RH §4.52 (adjoining the separating tests in an enlarged scheme of registers).**
- *What it does.* Prop 4.130's rays are placed in every outer sample with the same Y* and finite list. To take
  products with them one must interchange extra legs on single copy blocks, which Prop 4.123 only allows on a whole
  tensor; so registers are enlarged by words of extra leg types, with copies indexed by assignments of occurrences to
  named indices, arrows required to be equivariant, and the new origin o_initial ⊗ P* (4.198).
- *Checked* (`tools/rh_452_enlarged.py`): Example 4.138's trick (on points fixed by the joint swap σ, the copy exchange
  equals the factor exchange, and the blockwise exchange commutes with σ); faithfulness, i.e. an arrow commuting with a
  simply transitive action is a sum over matchings and is recovered from one column of blocks (S₃ on itself); the
  reversed (4.179) via annihilators, which exchange sums and intersections. All standard; read the rest
  (associativity, distributivity, local lattice operations on the fixed-point spaces) without finding a problem.
- Remaining unread in Thm 4.41's proof: §4.51 (Busemann limits), §4.53 (comparing all products), §§4.55–4.56.
Script: `tools/rh_452_enlarged.py`. PASS.

**Round 51, CORRECTION to round 38's consequence 1 (found on re-reading my own claims after round 47).**
- Round 38 said that, by Peter–Weyl, Lemma 11.15 in degree ≤ n is *equivalent* to (11.12) for m ≤ n. Only one
  direction holds. Summing u = v over an orthonormal basis of matrix entries turns (11.11) into the trace sums (11.12),
  so Lemma 11.15 implies RH for Sym¹, …, Sym^n. The converse fails in general: for fixed u, v the integral
  ∫u(γ)v(γα)dγ is a matrix coefficient of α = h_p^j in the regular representation, not a class function, so bounds on
  traces do not control it. Lemma 11.15 is therefore at least as strong as RH for those symmetric powers, not
  equivalent to it.
- What stands: the proof of Lemma 11.15 is uniform in the degree, and the only m-dependent input is (11.5) in degree
  2m, so the paper's m ≥ 2 rests on the same machinery as m = 1. What is withdrawn: the phrase "stands or falls
  together" in the strict sense; in principle the lemma could hold in degree 1 and fail in degree 2, though nothing in
  the proof distinguishes them. Odds unchanged. METHODS.md corrected.

**Full rerun (~13:40Z).** All 45 scripts in `tools/` rerun from scratch: every check script prints PASS (summaries in
`logs/rerun_20dec_1340Z_part1.txt` and `_part2.txt`; four scripts that take a numeric or directory argument were
rerun with their own usage). `xref386.py` now checks 277 references (round 1 had 255, with fewer papers in the text
folder) and raises the same two false alarms as round 1 (a "(11.8)" equation read as Lemma 11.8, and the external
item Zhou); log in `logs/xref386.log`.

**Round 52, exploratory probe of round 47's open question (no verdict).**
- On one Schreier graph (3 random permutations of 12 points), the best ratio (average pair distance)/(average edge
  distance) that hill climbing found for maps into 3-dimensional subspaces of F₂⁶ with the rank metric was 1.71,
  below the exact L¹ cut maximum 1.80. So on this small case the rank metric did not beat the L¹ Poincaré bound.
  This says nothing about the asymptotic question (D → ∞, large subspaces), which stays open; logged only so that
  a later reader does not redo it. Script: `tools/rank_metric_poincare_probe.py` (exploratory, no PASS line).

**Round 53, RH Ch. 8: the reference object B and the edge law on invariant intervals (L43700–43830).**
- *What it does.* Among neutral objects B carrying an extension of the edge cocycle, maximize
  E(B) = Σ_l (c_l/d_l) Re tr E π_l(Z_BB) over a countable family of unitary representations (8.10); show every invariant
  rational interval then has the same edge law as B (Gram vectors and convexity), and condition two copies of B on
  E_ε = {dist(Z_{B₁B₂}, 1) < ε}, which has positive probability.
- *Checked* (`tools/rh_ch8_edge_laws.py`, model Z_ij = g_i⁻¹g_j with g_i in SU(2), representations Sym¹–Sym³):
  - the kernel (8.11) (distinct positions on the diagonal) is positive semidefinite, as the pointwise Gram argument
    says (min eigenvalue ≥ 0 up to Monte Carlo error);
  - ‖v(V)‖² ≤ 1 by unitarity, with equality only at a coincident position (a first version of my script used the same
    sample on the diagonal and got exactly 1; fixed to distinct positions);
  - the variance identity Σt_i‖v_i − v̄‖² = Σt_i‖v_i‖² − ‖v̄‖², which forces every piece to carry v(B) once the mean
    is maximal;
  - the pigeonhole step: with more edges from a common position than cells of an ε/2-net, two labels share a cell
    and their ratio, the edge between the two copies, is within ε of 1 (bi-invariant metric).
- Not rebuilt: attainment of the maximum (Consequence 2 of §8.4, Theorem 5.62 trimmed limits) and Theorem 8.21.
Script: `tools/rh_ch8_edge_laws.py`. PASS.

**Round 54, RH Lemma 9.37 (excess vanishing at distant bands; queue item 2's remainder).**
- *Checked* (`tools/rh_lemma937_checks.py`, sieve to e^16.2): the weights ρ_p = log p/p over primes with Y − L_p in a
  fixed window [a, b] have uniformly bounded sum (for [0, 1]: between 0.981 and 1.000 for Y = 6…16; for [0.5, 2.5]:
  1.85…2.00, the deviation shrinking as Y grows), which is the "uniformly bounded sum" the proof takes from the prime
  number theorem. My first version demanded deviation < 0.12 at every Y and failed at Y = 6 for the wider window; the
  lemma needs only a uniform bound, so the check was loosened to that plus convergence at Y = 16.
- The closing step r′(w + ε/2 − e^l(w + O(h))) ≤ o(h) + O(e^{−Y}): choosing e^l w ≤ w + ε/8, then h with
  e^l C h ≤ ε/8, gives coefficient ≥ ε/4 (checked for two parameter sets), hence loss of rank ≤ 4(o(h) + O(e^{−Y}))/ε.
- Read, not rebuilt: the duration formula e^Y ρ_p (P(Y − L_p, gh_p⁻¹) − 2δ − h)₊ via crossing (6.4) and the sharp depth
  bound of Lemma 6.55 (round 9 checked Lemma 6.55's shape).
Script: `tools/rh_lemma937_checks.py`. PASS.

**Round 55, RH §3.3.5 (a tensor on the vertices of a cube), part of Thm 3.5's proof (queue item 0).**
- *What it does.* Builds V = Σ_c e_c ⊗ ⊗_i v_ic with one leg at the origin and legs at the N = 2ⁿ cube vertices
  u_i ∈ {±1/√n}ⁿ, with log D = o(N log d) yet H(V) ≥ (1 − o(1))N log d: a short common index nearly saturates the
  transport bound. Via a minimax over spectral points it reduces to (3.16), a·w({o, y_i}) + bΣd(y_i, u_i) ≤ M, and
  then to the width-decrease bound (3.18).
- *Checked* (`tools/rh_335_cube_tensor.py`, Γ(S) = √(2π) E max⟨g, x⟩):
  - Γ(cube) = √(2π) E Σ|g_j|/√n = 2√n (n = 4, 9, 16 by Monte Carlo);
  - given that a vertex maximizes ⟨g, x⟩, E[g | event] has length √(2n/π) and covariance ≤ I (half-normal variance
    1 − 2/π); hence E[(−⟨g, v⟩)₊ | event] ≤ |v|(√(2n/π) + 1), with one extra coordinate allowed (200 random v per n);
  - times √(2π) and the selection probability 1/N this gives (3.18)'s coefficient (2√n + √(2π))/N;
  - with b/a just above it, M ≥ 2a√n = (1 − o(1))bN and a/(bN) → 0 (2√n/(bN/a) = 0.72, 0.89, 0.96, 0.99 at
    n = 10, 10², 10³, 10⁴);
  - log(1 + 2^z) is strictly convex, which is what forces Z to be almost surely constant in the measure step.
- Read, not rebuilt: the CAT(0) limit argument that the moved vertex and the flat span a Euclidean set (Ps(z)
  construction) and the minimax/strict-comparison step producing µ.
Script: `tools/rh_335_cube_tensor.py`. PASS.

**Round 56, RH §3.3.6 (adding a star by permutations of tensor copies), the combinatorial step behind (3.21).**
- *What it does.* To get t(F) = r(r − 1) for the product F of binary wires between the r pages of a star, it folds each
  page onto the cube flat, uses the cube tensor of round 55 along each folded bundle, and permutes bundles by masks
  so that the two ends of every edge land on positions with the same symbol.
- *Checked* (`tools/rh_336_star_masks.py`): for r = 3 pages, oriented K₃, two symbols and random words of one type,
  the rule "flip Q(e, c) for every edge e entering the page, and send the j-th occurrence of c in the fixed word to the
  j-th occurrence in the prescribed word" is a bijection on (mask, position) on every page, and in the row of each
  edge the masks at its two ends differ exactly at (e, c), as the text says ("reversed at the head alone"). The growth
  condition (3.20): with m = NBJL, log M₀ ≤ rBJ(r − 1)log D and the bundle term m·N log(1 + L)/L, both ratios to m
  tend to 0 as d → ∞ at fixed N (shown for N = 8, 16 with log D = √(N log d)). A first version of my script used a
  fixed numeric threshold at one modest d and failed; the statement is asymptotic, so the check is now that the ratios
  decrease to 0.
- Not rebuilt: Example 3.49 onward, the type-restriction bound H_n(V*) ≥ J(r − 1)H_n(V) − o(JN log d) via at most
  (1 + J)^{|A|} types (the ordinary sum bound).
Script: `tools/rh_336_star_masks.py`. PASS.

**Round 57, RH §3.3.7 (from the subadditive bound t to an additive functional, and the product metric).**
- *What it does.* Replaces t one tensor at a time by b_Y(X) = lim(b(Y^m X) − m b(Y)), which is monotone, subadditive,
  homogeneous on powers and additive on Y; along an enumeration this decreases to an additive p; putting F first
  forces the distance 2 between radius-one points on distinct pages, hence lines, hence the product metric; then
  H(T) = lim p(T_α)/α gives homogeneity; finally (3.23) for one common auxiliary tensor A.
- *Checked* (`tools/rh_337_additive.py`, a toy on the monoid N² with a non-Euclidean norm as the bound): the bracket
  decreases in m and stays below b; b_Y(Y + X) = b(Y) + b_Y(X); b_Y is still subadditive; the resulting p is additive
  and keeps the first element's value. Also the two metric facts used: projection onto a line is nonexpanding (the
  CAT(0) argument via d(a, b′)² ≥ d(a, a′)² + d(a′, b′)²), and a convex function bounded above on R is constant.
- Read: the passage of (3.22) through each successive bound and the log(number of summands) excess bound from binary
  splitting; (3.23)'s monotonicity in q via p′((X_i)₀) = 0 and convexity. No gap.
- With rounds 55–57, §§3.3.5–3.3.7 of Thm 3.5's proof are read with their computations checked; §§3.3.2–3.3.4 and
  the local laws of §3.2 remain (queue item 0).
Script: `tools/rh_337_additive.py`. PASS.

**Round 58, RH §3.3.2 (the height condition (3.13)–(3.14)): a proves-too-much test with the rank functional.**
- *Test.* Take H = log rank on matrices. For integral T with p-adic Smith exponents e₁…e_r, a decomposition
  T^{⊗k} = B + G with log rank B ≤ k(log r − δ) and p^{ka} | G forces B to carry every diagonal product of valuation
  < ka, so it exists for large k iff a < mean(e). The best a_p is then (1/r)ord_p(det T)·log p, and (3.14) becomes
  (1/r)log|det T| ≤ log‖T‖_F, true by AM–GM on singular values (|det|^{2/r} ≤ ‖T‖²_F/r).
- *Checked* (`tools/rh_332_height_condition.py`): for e = (0, 2) the forced rank fraction decays exponentially for
  a = 0.8 (7.7·10⁻², 4.4·10⁻³, 1.6·10⁻⁷ at k = 40, 160, 640) and tends to 1 for a = 1.2; the determinant inequality on
  2000 random integer matrices (worst margin −0.35); the intro example diag(1, p). My first threshold (fraction
  < 10⁻¹⁰ at k = 640) was too strict for the decay rate; the check is now exponential decay.
- *What it says.* The classical rank functional satisfies the height condition too, so the condition is a product
  formula that both classical and Euclidean functionals obey; it is not where non-classicality enters. Consistent with
  the text, which derives it for the Euclidean functional by the same domination-plus-product-formula argument.
Script: `tools/rh_332_height_condition.py`. PASS.

**Round 59, RH §§3.3.3–3.3.4 (metric extension for integral restrictions; recovering all the wire distances).**
- *Checked* (`tools/rh_333_334_checks.py`):
  - the Pascal Gram matrix C(i + j, i) = (LLᵀ)_{ij} with L_{ij} = C(i, j) unit lower triangular, on every leading block
    (the energy cutoff), so the inverse at the final pairing is integral, which is what the crossing over the valuation
    ring needs;
  - the midpoint-insertion arithmetic: variants at 1/(8d)…1/(4d) of the target plus one unit stay below a target of
    prescribed value > 2 (the text takes > 4);
  - the resampling step: with a local metric dominated by the product metric (toy: a Euclidean contraction along one
    direction), the single-coordinate deficits sum to at most the all-coordinate deficit (10.79 ≤ 11.13 by Monte
    Carlo), as superadditivity from E_{I∪J} ≤ E_I + E_J gives;
  - the bound D₀λ√m/n_v for the total deficit, hence a mean single-coordinate deficit O(m^{−1/2}).
- Read: the strict-comparison localizer argument (1/n ≤ S⁻¹ ≤ 1, extremal functionals multiplicative), and the
  residue-field ultralimit giving uniqueness of segments. No gap. With rounds 55–59 all of §3.3 is read; §3.2's local
  laws remain for queue item 0.
Script: `tools/rh_333_334_checks.py`. PASS.

**Round 60, RH §3.2.1.3 (modular comparison over a number field): rank is monotone under supply.**
- The argument: if I_R supplied I_r with r < R, then I_{R^n} minus a 2-divisible error equals a matrix of rank
  ≤ 2^{εn}r^n plus an archimedean error of norm ≤ R^n 2^{−cn}; the left side is ≡ I mod 2, so its determinant is a
  nonzero algebraic integer, while Weyl's inequality makes all but 2^{εn}r^n singular values tiny, so the product of
  absolute determinants is < 1 for large n.
- *Checked* (`tools/rh_3213_rank_monotone.py`): det(I + 2M) odd for random integer M; singular values beyond the rank of
  A are ≤ ‖E‖ and log|det(A + E)| obeys the bound; with r = 2, R = 3, 2^ε r < R and c > log₂ R the bound is negative
  from n = 20 on (still positive at n = 10, as "for large powers" allows; my first version required every n and failed).
  Example 3.32 (8 + 1/16 is an error through 3 bits) is immediate.
- Read: the compatibility of ⪯ with sums and products (word expansion with ηn copies, bit budget O(n)). No gap.
Script: `tools/rh_3213_rank_monotone.py`. PASS.

**Round 61, RH §3.2.2.2: barycenters in CAT(0) spaces (Sturm), as used to compare the grid and mesh scales.**
- *Checked in a genuinely curved model* (`tools/rh_3222_barycenters.py`, hyperboloid model of H², curvature −1):
  the variance inequality (3.6) E d(z, Z)² ≥ E d(b, Z)² + d(z, b)² on 40 random configurations × 20 test points
  (smallest slack 1.4·10⁻⁵ ≥ 0); Sturm's inductive means converge with E d(S_J, b)² ≤ 2Var/J at J = 400, matching the
  recursion (1 − 1/j)²E d(S_{j−1}, b)² + Var/j²; Jensen for the distance to a point. My first runs failed for my own
  numerical reasons (Karcher step too large for spread points; a log map that divided by a rounding-level norm when
  the two points coincided); fixed (step 0.1, |u| = sinh d), then PASS.
- Read: Definition 3.37 (boundary and hidden parties, scaffold of bit rate A/J), the claim's two assertions, and the
  smoothing estimate ∫ d(f(x), q(x)) dx = O(A⁻¹). No gap.
Script: `tools/rh_3222_barycenters.py`. PASS.

**Round 62, RH §3.2.2.3: extracting the tensor that violates modular comparison (pp. 149–156).**
- The argument: choose C, D, Y, k with the boundary tests (sD < h−1, sY > h−5 on U; sD < 0, sY > AW off U;
  sD(H) > sY(H)), bundle kJ grids to get D^M ⪯ B (3.8), show products of closed chunks of nonnegative weight are
  exact restrictions of Y^{nM}, then remove the words of negative weight by precision bookkeeping (independent size and
  divisibility cutoffs (3.10), sparse errors, random signed digits (3.11), coefficients from a fractional ideal by
  Minkowski (3.12), CRT separation of the finite places), giving D ⪯ Y, a contradiction.
- *Checked* (`tools/rh_3223_extraction.py`, 11 groups, with controls):
  - the lattice step max ≤ P(U^m ⊕ V^m)/m ≤ max + W/m (equality at P(U) = P(V));
  - one common C and one k realise both rational combinations; the interpolation pairs survive 1/4-approximation
    (control: an error past the unit margin breaks sD < 0 off U);
  - the chunk upper bound from (3.5): margin mδ − 8 − 2L log r* > 13 against the N/(kJM) → 1 error;
  - the monoid of nonnegative-weight vectors is generated by axes, balancing rays and bounded integral remainders
    (exact rationals, 400 weight vectors);
  - the order of choices in the sparse-error step closes only because b₀ is independent of q (control: b₀ growing
    like 2αq admits no q);
  - (3.11): signed binary digits with random signs have conditional mean zero and the second moment identity holds
    exactly by full enumeration; deterministic digits fail mean zero (control); the chunk product bound with
    C₃β < 1/2, (log C₂)/(2ℓ) < 1/2;
  - CRT separation over Q (z = z₀ + Σ z_v), the final error budget, the general exponent nM + j, and that (3.9) is
    reachable for large J and leaves a margin ~nM in Minkowski's volume comparison for (3.12).
- Read: the strictness of (3.8) when the boundary collapses (a scaffold wire must carry positive value), and the
  integrality of 2^{b₀u}E_u⁻. No gap. §§3.2.2.2–3.2.2.3 are now read; §3.2.2.1 (local maxima) is next.
Script: `tools/rh_3223_extraction.py`. PASS.

**Round 63, RH §3.2.1.4: the two-cut decomposition of two crossing wires, rigidity, midpoint inequality.**
- This is the paper's own construction of the crossing estimate (log r± ≤ n√(S ± δ)) from fermionic vertex operators
  Y_I(z) = :∏ ψ^{(i)}(z)/i!: on the exterior algebra, followed by the [ET]-style rigidity of a normed-plane patch and the
  sector argument for the CAT(0) midpoint inequality.
- *Checked on an explicit truncated Fock space* (`tools/rh_3214_fermion_crossing.py`):
  - the state count log₂ N(H)/(c√H) → 1 with c = 2√(π²/12)/ln 2 = 2.617 (0.83, 0.90, 0.94, 0.96, 0.97 at H = 50 … 4000);
  - divided derivatives of the contraction kernel give (−1)^i C(i+j,i)/(1−z)^{1+i+j};
  - for every pair of first-wire states I, J and second-wire states in, out (one and two fermions, H ≤ 6, B ≤ 3), the
    series (1−z)^{h+h′}⟨out|Y_I(1)Y_J(z)|in⟩ is a Laurent polynomial supported in |s| ≤ B + H, and its value at one is
    exactly (−1)^{Σi + k(k−1)/2} det[C(i+j,i)] δ(in,out), the paper's sign included;
  - the pairing matrix over states of energy ≤ H equals UUᵀ with U unit lower triangular in energy order, det 1
    (up to 83 states); a family that is not closed downward gives det 2368325 (control);
  - controls: one power of (1−z) too few breaks the support bound; the plain (not normal-ordered) product carries a
    contraction that diverges with the number of modes. A first control I wrote (plain products in a truncated model)
    did not fail, and that was my error: (1−z)^{h+h′} kills a single block's Laurent polynomial at z = 1, so truncated
    plain products leave the value at one unchanged. Replaced by the two controls above.
- *Checked* (`tools/rh_3214_rigidity_midpoint.py`): the gradient inequality ‖tf+ug‖*² + ‖tf−ug‖*² ≤ 2S holds with
  equality for the Euclidean norm and fails for ℓ^p, p = 1.2, 1.5, 3, 4, so the crossing estimate does force the
  parallelogram law; the right derivative −(tf ± ug)(z) (gradient at −y is −g); the cosine step (triangle inequality at
  all large radii ⇔ c_a + c_b ≤ 0); the quadrilateral and midpoint inequalities in H² (equality in R², failure in ℓ^∞).
- Read: the factorization across the two cuts by intermediate energy (≤ B+H+s displayed, ≤ B+H−s reversed), the
  sector parametrization and equal speeds on parallel lines. No gap.
Scripts: `tools/rh_3214_fermion_crossing.py`, `tools/rh_3214_rigidity_midpoint.py`. PASS.

**Round 64, RH §3.2.2.1: local maxima (Definition 3.35, (3.3)) and the simultaneous choice of laws (3.4).**
- *Checked in a computable model* (`tools/rh_3221_local_maxima.py`): matrices over Q at p = 3 with H = t log₂ rank.
  The paper predicts the optimal short-decomposition rate is attained by a multiplicative, monotone, subadditive
  function; here it is F(A) = Σ|s_i(A)|_p^{λ/t} over the Smith invariants. Verified: F ≤ e, F subadditive, monotone
  under p-integral maps and multiplicative on Kronecker products (three values of λ/t); grouping by valuation class
  realises r(D) = F(D); F(T^m)^{1/m} = F(T) = 1 + 3^{−2α} for T = diag(1, 9), below the single-summand bound 2.
  Also: words of one histogram share H and v-norm; the shift identity L_T g_s = s(g_s − r) with g_s(1) → ∞ as s ↓ ρ
  and the normalized limit an eigenvector with eigenvalue ρ; the stationarity argument (deficits add along concatenated
  segments, bound λ/(2n_v) independent of length, h∞ of a binary wire = 1/2); minimality ⇒ homogeneity.
- Read: Schauder–Tychonoff for the commuting normalized shifts, the separation argument for (3.4) (nonnegative
  integer weights, the product tensor U = ∏T_i^{m_i}), and the inverse limit over number fields. No gap.
  With rounds 55–64, RH §§3.2.1.3–3.2.2.3 and §§3.3.2–3.3.7 are all read with scripted steps; §§3.2.1.1–3.2.1.2 remain.
Script: `tools/rh_3221_local_maxima.py`. PASS.

**Round 65, RH §§3.2.1.1–3.2.1.2: tensor functionals, restriction and transport, rational functions, joint convexity.**
- *Checked from the PDF*: Theorem 3.27 is stated "over Q̄" (the bar is lost in the text extraction; seen on the page
  image of p. 125). This matters: the rational-function extension and the copying-a-label argument use an infinite
  residue field, which F̄_p supplies.
- *Checked* (`tools/rh_3211_functionals.py`): Gauss valuation multiplicative with real weights; C(nD+d, d) monomials;
  interpolation by points whose residues give a basis exists over a large residue field and fails over F₃ in degree 3
  (control for the infinite-residue-field hypothesis); the direct sum rule recovered from multinomial maxima
  ((1/n)max → w log Σ2^{p_j/w}); Gaussian width monotone, at most the spanning-tree length in R³, equal to the distance
  for a binary wire; in the joint convexity proof, k ≈ Q/(1+2^{nc/d}) gives log(b_{k±1}/b_k) = ±nc/d + O(1), both
  realizations meet at (ΣN_ij)/4 for a = 1/4, and the corner swap adds exactly aD/2, which is the bound with a/2. My
  first version of the binomial check used floating point for k near Q = 5³⁶ and failed on rounding; redone in
  120-digit decimals, PASS.
- Read: compactness (Tychonoff on closed conditions), independence of the residue lift (a lift of zero has quotient
  → −∞), the ultrafilter specialization. No gap. With this round all of RH §3.2 has been read with scripted steps.
Script: `tools/rh_3211_functionals.py`. PASS.

**Round 66, RH Thm 4.41: §4.51 (passage to Busemann functions), §4.53, §4.55 (Prop 4.142), §4.56 (completion).**
- *Checked* (`tools/rh_451_grades.py`):
  - successive grades T_j = pr_{I_j}{z ∈ T : pr_{I_h} z = 0, h < j}: dimensions add up to dim T, and for a tensor
    product with lexicographically ordered blocks the grades are exactly T_j ⊗ U_k (150 random subspaces over F₇);
    a non-lexicographic order breaks this (control), so the paper's "ordering its blocks lexicographically" matters;
  - every projection with zero conditions on disjoint rows is a grade once the vanishing rows come first;
  - the stationary-factor convolution E(Z+Y)² − EZ² = 2EZEY + EY², leaving only the cross term after division by 2u;
    clipping error η(A) → 0; gaps Au/3 > 2B; strings missing a grade have weight (1−p)^n;
  - Definition 4.141 in H²: d(x(t), m(t))/t nondecreasing, [x(s), m(t)]/(st) nonincreasing in s (constant in R², the
    equality case), and the diagonal limit equal to ½(|x(1)|² + |m(1)|² − lim d²/t²) (→ −v₁v₂ for distinct rays in H²).
- Read and checked by hand: in §4.56 the weights match: (4.194) bounds E[ct − B] by F₀/W with place weights n_v/W,
  which is Σ n_v E_v[c − B] ≤ F₀ as (4.203) needs; B_x(m(t)) ≤ ct gives ⟨x, m⟩∞ ≥ −c, hence I ≥ −c.
  λ_i = exp(−i²) has λ_{i+1}/λ_i → 0. §4.53's factorization (4.199) by induction on the test operations, the triple
  indexing of rows, and replacing separating rays by asymptotic literal rays (Busemann differences unchanged).
  The Stone-space/Riesz argument in §4.51 and the mean-square closure in Prop 4.142. No gap.
- With rounds 39–44, 50 and this one, §§4.45–4.49 and §§4.51–4.56 of Thm 4.41's proof are read; §4.50 (transfer
  along successive arithmetic scales, Prop 4.136's statement) is next.
Script: `tools/rh_451_grades.py`. PASS. (Round 63's full log `logs/rh_3214_fermion_crossing.log` is now complete: ALL PASS.)

**Round 67, RH §4.50 (transfer along successive arithmetic scales: the hypotheses of Prop 4.136) and the start of its proof.**
- Read: the initial scheme (array symmetries imply bare symmetries), the common functional, aligned rays with a common
  displacement law with all exponential moments, Definition 4.135 (nonconstant and constant contractions and their
  subtractions), boundedness of Φ via conversions at the center, the joint convexity requirement, (4.193), the
  identity hypothesis of Lemma 4.117 (C(I) = P(P) + M − a log r, excess in [0, M] independent of a), (4.195), the
  infimum over repeated occurrences (ε/m each), and convexity of the adjusted value in L for fixed J.
- *Checked* (`tools/rh_450_transfer.py`): with λ_i = exp(−i²) the later costs Σ_{j>i} λ_j/λ_i → 0 (1e−10 at i = 10),
  so in units of λ_i only the first comparison's error (F₀+δ)/W survives, as the proof of Prop 4.136 says; geometric
  scales 2^{−i} would leave a tail ratio 1 (control: the super-geometric choice is needed and is what §4.56 makes).
  My first toy measured the excess from i = 1, where λ₂/λ₁ = e^{−3} is not small, and failed; the claim is
  asymptotic in the starting scale, and measured that way the excess falls to 1e−8 by i = 10.
- §4.50 is set-up and bookkeeping; no gap. With this round every section of Thm 4.41's proof (§§4.45–4.56) has a round.
Script: `tools/rh_450_transfer.py`. PASS.

**Round 68, RH §§6.24–6.26 inside Prop 6.123 (first diagram): wall sections, tests at a grid, the triangle rank (6.53).**
- These sections are classical algebraic geometry on E^g, so they can be checked concretely
  (`tools/rh_624_sections.py`):
  - (6.86): for A > 0 and primitive A⁻¹-orthogonal v_i, A = Σ a_i[v_i] and b∏a_i = det A, exactly, 200 cases;
    the isogeny y ↦ (v_iᵗy) has degree det(V)² (kernel counted on E[N]^g); the multiplier b∏(na_i − m₀)/n^g → det A
    (my first tolerance ignored that a_i can be ~10⁻⁹ for long primitive vectors; with the correct error bound
    2m₀Σ1/(na_i) it passes);
  - the Riemann–Roch claim behind Def 6.126 ("leading orders agree with the indices except for a possible difference
    of one at the last index") on actual curves: on y² = x³ − 2 at P = (3, 5) (infinite order) the orders of sections
    of O(N·O) are 0, …, N−1; on y² = x³ + 1 at P = (0, 1) (order 3) the last order jumps to N exactly when 3 | N
    (N = 2 … 8, exact power series);
  - Lemma 6.125's grid count (more than 2gc/ε points, jets of length ⌊εn/g⌋) beats the degree nc while using only
    Taylor orders < εn; weighted order is additive on products;
  - (6.91): det(A − s[v] − t[v′]) is affine in each variable with mixed coefficient k₀ = det A · Gram_{A⁻¹}(v, v′), so
    the rank of U(s) ∩ V(t) is exactly wk₀st; (6.93)'s monomial divisibility; both area estimates → T²/2; and the
    simultaneous-splitting count (excluded coordinates = k′ × area of the union of rectangles, Monte Carlo 0.279 vs 0.280).
- Read: wall divisors (6.87) as disjoint unions of L² fibres, the norm bound (6.88) and the countable diagonal choice
  of k(L), the sum wall containing the intersection by the group law, H¹ vanishing for the kernel line bundle.
  No gap.
Script: `tools/rh_624_sections.py`. PASS.

**Round 69, RH §6.21 (Lemma 6.118: Taylor coefficients under Frobenius and changes of point; digit flags) and §6.22 to (6.84).**
- *Checked* (`tools/rh_621_frobenius_jets.py`):
  - case 2's divisibility: for P₁ ≡ P₂ mod p^k, a section vanishing to order j at P₂ has l-th Taylor coefficient at
    P₁ divisible by p^{k(j−l)} (the entries of J₁J₂⁻¹ above the diagonal); control: at a point not congruent mod p the
    low coefficients are not divisible;
  - (6.79): k d′ − δ ≥ kB(s−t) from δ ≤ h(d′/B − (s−t)), d′ > B(s−t) and h ≤ B (so k ≥ 1 ≥ h/B);
  - the Riemann–Roch input "simultaneous jets of total length < N at points with distinct reductions have full rank"
    on actual reduced curves (y² = x³ + 1, x³ − 2, x³ + 2x + 3 over F₁₁ … F₁₉, up to three points, N ≤ 8): always full
    rank; at total length N the rank can drop (a torsion relation), exactly the boundary the lemma excludes;
  - simplex-flag thickness grows by h(s − t) between levels (case 1's containment).
- Read: case 1 (Frobenius on color and labels together, so vertical points on matched components coincide), the
  comparison of specializations via the join of generating reductions, the colength bound by cost/n_v with
  n_v ≥ 1/[K₀:Q], digit flags (6.80) by a period of boxes; §6.22 through (6.84): (6.81) by replication over cells
  (Fatou plus a common relative sampling position), (6.82) from the radix kernel length, and the monotone bounded
  difference D_w (0 ≤ D_w(B′) ≤ D_w(full box) = O(1)). No gap.
Script: `tools/rh_621_frobenius_jets.py`. PASS.

**Round 70, RH Ch. 8 brackets and quaternionic test identities (Def 8.9, (8.3), (8.4), Prop 8.35's (8.13)–(8.14)).**
- *Checked in a classical model* (`tools/rh_ch8_brackets.py`), with lengths = determinants of width matrices:
  - for P = det W (affine along rank-one directions), u(x)²P = 0 and the polarized identity (8.3) hold exactly;
  - Prop 8.35's computation: at A + B = I the mixed real derivative of det(A+B) is −2 ((8.13)); for det(A+B) alone the
    mixed derivative in the imaginary direction is also −2, so (8.14) fails (control), and averaging with the
    realization whose second block is conjugated, as the proof does, makes it 0 while keeping (8.13) at −2;
  - (8.4) for cycles of length 1, 2, 3: in the model "test i = vector with 1 at a_i and q_i at b_i, joint polynomial =
    Moore determinant of the Gram matrix", Π e(b_i, a_{i+1}) P(0) = −2Re(q_m ⋯ q_1) for 150 random rational
    quaternion labels each, with exactly the paper's order (last label leftmost); Re(q₁q₂q₃) ≠ Re(q₃q₂q₁) for some
    labels (control), so the convention is not cosmetic; reading a test backwards with its label conjugated leaves
    (8.4) unchanged.
- What this shows: the identities Ch. 8 demands of a quaternionic test family are mutually consistent and are met
  by a classical model with the stated conventions. It does not check that the paper's construction (§§8.6–8.9, via
  Thm 7.2 and Thm 8.21) produces them; those sections remain read-only.
Script: `tools/rh_ch8_brackets.py`. PASS.

**Round 71, queue item 0: where "uniformly in the dimensions" in RH Thm 3.5(2) comes from.**
- Traced in the text: §3.3.8 (L9017–9025). For a finite set S in no common apartment, the width is bounded by the
  length of a spanning tree (product of binary diagonals on its edges, restricted to equal indices), and folding a
  direct sum bounds an ordinary sum of m tensors by the largest summand plus (tree length)·log m. Inside an
  apartment the coefficient is the Gaussian width. Both constants depend only on the metric on S.
- *Checked* (`tools/rh_thm35_uniformity.py`): the Gaussian width is intrinsic (pathwise identity
  max⟨G, shift + Vx⟩ = ⟨G, shift⟩ + max⟨VᵗG, x⟩ with VᵗG standard, 50 random embeddings into up to 23 dimensions),
  w(S) ≤ spanning-tree length, a segment's width is its length, and w log Σe^{h_i/w} ∈ [max, max + w log m].
  My first version compared two Monte Carlo estimates and failed on noise (a 4% difference); the pathwise identity
  is the right test.
- Consequence for the queue: the d-dependence of ATG's internal constants (Astra's "h^{O(1)} load bins at fixed
  dimension") does not reach RH. RH uses ATG Thm 5.8 only for the existence of a rational modular d-flat for each d
  (§3.2.2), proves the constant-free inequality (3.4) in each dimension (rounds 61–64), and passes to products of
  stars by consistency and compactness (§3.3). What remains for a second reader in item 0 is ATG Thm 5.8's existence
  above the plane itself.
Script: `tools/rh_thm35_uniformity.py`. PASS.

**Round 72, BSD paper Thm 15.1: Lemmas 15.9, 15.10, 15.13, 15.14 (the four lemmas of the extraction not yet rebuilt).**
- *Checked* (`tools/bsd_15_9_15_10.py`, exact rationals where it matters):
  - Def 15.7's mean: (1/w)Σi_j(i_j − i_{j−1}) = w/2 + (1/2w)Σ(step)² ∈ [w/2, w/2 + η] for any mesh ≤ η;
  - Lemma 15.9: the form b₁(Z₁−A₁)² + b₂(Z₂−A₂)² − e(Z₁−Z₂)² + M(A₁−A₂)² is PSD for M = e/(1 − e/b₁ − e/b₂), exact
    principal minors; when e/b₁ + e/b₂ > 1 no M up to 10⁷ works (control, so (15.4) is the right condition); the
    monomial step and the edge case i = w₁;
  - Lemma 15.10's constants close exactly with ε = 10⁻³⁰⁰, δ = 10⁻¹³⁰, β = 10⁻⁴⁰. The tightest step is
    (1−δ)e − 6εW ≥ (1−10δ)b, which needs 6ε ≤ 4δ² + 50δ³, i.e. ε ≲ 7·10⁻²⁶¹; the paper's ε has 40 orders of
    magnitude to spare (control: ε = 10⁻²⁵⁹ fails). The area argument (β²/8 > 12δ + η/w) also checked on step functions;
  - Lemma 15.13: the congruence lattice has index q^{(q+1)r²} (exact Hermite-form determinants for five (q, r, h)),
    r_q = h/(bq) is integral, and the pigeonhole count gives log‖F‖ ≤ 2hS/b²;
  - Lemma 15.14: block exponents add to r_q·bnqK/(2h) = nK/2; nK/2 − ⌈ρK⌉ > 0.05nK since ρ < 10⁻⁴;
    0.98ρb/n − 1 ≥ 2.92 with b = ⌈4n/ρ⌉; min_Z m(Z−A)² − ℓZ² = −mℓA²/(m−ℓ); and S = Σ log q/q diverges (Mertens),
    which is what lets the primes break the inequality.
- Read: the point identification (kernel = ⊕ packets J_{P′}(r_{P′}) with thicknesses summing to one, the projection
  argument, uniqueness since 4e_n < n). No gap. With rounds 11, 18, 19 and this one, every lemma of Thm 15.1 has a C round.
Script: `tools/bsd_15_9_15_10.py`. PASS.

**Round 73, BSD Ch. 14: Thm 14.3's statement and §14.5 (Lemma 14.24's tools), a light pass.**
- Read: Thm 14.3 (recurrence in all r_an real directions; comparison at a second prime q through the bracket (14.1)),
  §14.5's set-up (N = 2^{P^100}, ε = P^{−12000}, classes of diameter ε), the call inequalities, convexity of the call to
  a join, the minimum-norm flag K_c in a closed geodesic hull and its homogeneity, near additivity, and the arrays of
  Def 14.25 (d²(A_i, A₀) within ε of one).
- *Checked* (`tools/bsd_ch14_calls.py`, light): the bracket [U, H^q] vanishes exactly when U₁/U₀ is the Frobenius image
  of H₁/H₀ (over F₉, F₂₅, F₂₇); the call triangle inequality and subadditivity over joins in the score model; the
  near-additivity chain d²(K_b, Σt_ℓK_c) ≤ ‖K_b‖² − Σt_ℓ²‖K_c‖² ≤ δ²‖b‖² on constructed Hilbert-space instances;
  N = 2^{P^100} within the packing theorem's range exp(P^{10⁵}).
- These checks are thin: they confirm the stated inequalities, not the construction of the comparison flag
  (Props 14.12, 14.23) or the passage to Gaussian pair laws (§14.6). Ch. 14's proofs stay at "read" for those parts.
  No gap seen.
Script: `tools/bsd_ch14_calls.py`. PASS.

**Round 74, RH §§6.27–6.28: the end of Prop 6.123's proof (profiles, weighted orders under the injection, independence).**
- *Checked* (`tools/rh_627_weighted_orders.py`):
  - ord s ≤ ord(Ms) ≤ ord s + ord(det M) for 3000 random polynomial matrices with real weights (upper bound via the
    adjugate); over Z/4 the upper bound fails (control), so the paper's appeal to lowest-weight forms multiplying in a
    polynomial ring over a field is what makes it work;
  - a smooth divisor with a nonzero linear term has weighted order ≤ the largest weight;
  - in k[t]/(t^ℓ) a germ of order e has multiplication kernel of dimension min(e, ℓ) (the (6.95) loss of nd/L² per label);
  - imposing wall thickness d on column i makes det linear in d, vanishing exactly at d = a_i (independence of the
    wall cuts through d = a), exact.
- Read: lifting profiles to the original coordinates (signed coordinate columns versus a single noncoordinate column
  tested on a grid by Lemma 6.125), the first relation of §6.14 via the joint fibre lying in the sum fibre, the third
  and fourth relations via Lemma 6.118's two cases (contact depth D = kP), and the reduction after adding walls. No gap.
  With rounds 68, 69 and this one, Prop 6.123's proof (§§6.23–6.28) has been read with the classical steps checked.
Script: `tools/rh_627_weighted_orders.py`. PASS.

**Round 75, RH Prop 6.128 set-up (§§6.29–6.30): small simplices, auxiliary scales, high Gaussian levels.**
- *Checked* (`tools/rh_6128_gaussian_levels.py`): (6.104) τF = V/(D+1)! and ‖F‖² = 2m/(D+2) exactly (Beta integrals,
  D = 1…11); (6.105) K_i = TΛ/(σv_i) = (D+2)T²/(2v_i); the high level U(F, z) has rank (1+o(1))qe^{−z} uniformly for
  |z| ≤ 2 (deviation 0.14, 0.04, 0.01, 0.003 at T = 5, 10, 20, 35); √(v₀⋯v_g) ~ N^{−2−g/2} as (6.101) says; and the
  scales s_i = ε^{−4j_i} are N^{o(1)}. That last o(1) is real but slow: log s_i / log N ≤ 4 log log N/√(log N) is
  still 0.86 at log N = 10³ and 0.06 at log N = 10⁶. Nothing in the proof needs a rate, so this is not a gap, but any
  numerical illustration of Prop 6.128 at a feasible N would not be in the asymptotic regime. (My first version of
  this check used N up to 10³⁰⁰ and a threshold that assumed faster decay; it failed for that reason.)
- Read: Lemma 6.129 (simultaneous scores on a common flat = Lemma 2.54), the joint centered Gaussian law of lifted
  scores in a Euclidean cone, rank of a join of threshold cuts = probability of the union, and the ultrafilter on
  (N, scales) containing every sequence of events of probability → 1 (union bound). No gap.
Script: `tools/rh_6128_gaussian_levels.py`. PASS.

**Round 76, RH §6.30 continued: the score on a high level (6.107), groups of bands, (6.108) and the threshold shift.**
- *Checked* (`tools/rh_631_group_tilt.py`): the conditional mean E[Hf | GF/σ = X] = ⟨f,F⟩X/(σΛ) = ⟨f,F⟩X/(Tm);
  a group's covariance (1 − |Δx|/ℓ)₊ is realized by unit intervals in [0, 2], whose union gives the extra variable Z
  (variance 2, covariance 1 with every score); the change of measure by exp(−zZ/T − z²/T²) shifts every standardized
  score by −z/T, so P(max X_i ≥ T + z/T) = E[1{max X_i ≥ T}·exp(−zZ/T − z²/T²)] exactly. On a 21-band white-noise model
  the two sides agree (3.39e−3 vs 3.46e−3 at T = 3; 4.95e−9 vs 4.87e−9 at T = 6), and the ratio to P(max ≥ T) is
  0.349 at T = 3 and 0.367 at T = 6, against e^{−1} = 0.368 as (6.108) predicts.
  My first Monte Carlo used a uniform drift on every cell as importance sampling; its likelihood ratio has variance
  e^{2c²}, and it gave nonsense (a factor of 2 off at T = 4). A mixture of single-band drifts fixed it.
- Read: the lower bound for p* via ε³T² well-separated bands (pair correlations ≤ 1 − cε⁻³/T², pairs negligible by the
  averaged-score tail), the list sizes over K_i being N^{o(1)} and ≫ 1/ε, the height of P₀(0) made small by moving the
  groups left, and Lemma 6.132's statement. No gap.
Script: `tools/rh_631_group_tilt.py`. PASS.

**Round 77, RH §6.31 (moving the comparison levels one coordinate at a time), checked on real arithmetic data.**
- *Checked* (`tools/rh_631_chebotarev_heights.py`):
  - (6.113) by Chebotarev in prime-counting form: for a prescribed Frobenius in Q(ζ_m) (p ≡ a mod m, m = 4, 5, 7, 12),
    Σ e^{a₀} log p over primes with a₀ + log p ∈ x + I₀ matches (1/φ(m))∫_{x+I₀} e^u du to within 0.8% (primes to 2·10⁷);
  - (6.114)'s endpoint interval gives 1 − e^{−ℓ} up to O(ℓ*), and (N−1)(1 − e^{−1/N}) = 1 + O(1/N) for the ramp;
  - moving a point, on y² = x³ + 17 (rank 2, Q₁ = (−2, 3), Q₂ = (−1, 4)), with P′ = nQ₁ and P = Q₂, exact rational
    arithmetic to n = 18: the summed congruence depths Σ_p j_p log p (= ½ log of the denominator of x(P′ − P) at good
    primes) over ĥ(P′) is 1.48, 1.20, 1.14 at n = 6, 12, 18, i.e. 1 + O(1/n) as the height pairing predicts, and they
    differ from ½h(x(P′ − P)) by at most 2.84 (bad primes plus the archimedean part), bounded as the step needs.
    My first test asked for 2% agreement at n = 18, which ignores the O(1/n) cross term ⟨Q₁, Q₂⟩; the paper's limit
    ĥ(P′ − P_i)/ĥ(P′) → 1 is exactly this slow.
- Read: the comparison lists (6.112), retaining simplex tests below each comparison, the auxiliary ramp whose predicted
  score goes from 0 to 1 + O(N^{−c}), the choice of P′ avoiding the comparison points in the omitted local groups, and
  the height bounds (6.116). No gap.
Script: `tools/rh_631_chebotarev_heights.py`. PASS.

**Round 78, RH §6.32: comparing ranks before and after moving a level ((6.117)–(6.123)).**
- *Checked* (`tools/rh_632_rank_comparison.py`): the Mills-ratio step in (6.119) (density over tail at T + z/T is
  T(1 + O(T⁻²)); T²·deviation → 3 = 1 + z at z = 2, as the expansion y + 1/y predicts); the off-grid center in step zero
  (correlation ≥ 1 − ε⁶/T² gives mean excess ≥ ε/(2T) and residual sd ≤ 2ε³/T, so falling below the grid threshold
  has probability far below every N^{−a}; done in floating point with care, since 1 − ρ² underflows if computed
  naively, which my first version did); the interval algebra σ(r−z−ε)v_i/(TΛ) = (r−z−ε)/K_i; and the endgame (6.123):
  e^{−z} is its own tail integral, and a strict excess of a nonincreasing m_i on an interval forces a strict excess of
  ∫_z^∞ m_i, hence of m_{i+1}, so the chain from m₀ ≥ e^{−z} to m_D = e^{−z} forces equality throughout.
- Read: the excess-intersection bound (6.117)–(6.118) from (4.13) via the triangle inequality for directed gaps and
  contraction of directed gaps under specialization, the lower height bound on subcuts via the auxiliary ramp, (6.120)
  by submodularity, and (6.121) by adjoining old levels in descending order with telescoping decreases. No gap.
Script: `tools/rh_632_rank_comparison.py`. PASS.

**Round 79, RH §§6.33–6.34: recovering the law of a test score (6.125)–(6.128) and then the pair laws.**
- *Checked* (`tools/rh_633_test_laws.py`): averaging over [u, u + 1/V] is a uniform increment, and the iterated bound
  (6.127) has the stated form: Pr{u + ΣU_i/V_i < 1} = V₀E(1 − u − ΣU_iR/B_i)₊ (Monte Carlo agreement to 0.002 on six
  random configurations), whose ratio to the original upper tail is exactly (1 − e^{−ℓ})/ℓ (6.128), and subdividing the
  band drives it to one; B (the tail integral in z) fixes e^{−z}; call superadditivity on nonnegative tests;
  2∫(s − a)₊ da = s₊²; the parallelogram identity that turns the two one-sided second-moment inequalities into
  equalities; Lemma 6.135's Chebyshev step.
- Read: split flags (Def 6.134: digit flags via complemented radix kernels, simplex flags via disjoint boxes and
  reverse prefixes), Lemma 6.135's construction reaching the upper flag by a bounded number of nonnegative additions,
  the one-step inequality (6.126) (the coefficient −1 + (1/V_i)Σn_vα_v/M = o(1) cancels the intersection term), and the
  induction over joins (monotonicity, marginal laws, then pair laws from all positive combinations). No gap.
Script: `tools/rh_633_test_laws.py`. PASS.

**Round 80, RH §6.35: Lemma 6.132's set-up (decision trees on chains, success, the bound on the test score).**
- *Checked* (`tools/rh_635_decision_trees.py`): in the Brownian model of lifted nested indicators, increments are
  independent with variance (|B|−|A|)/r, X = Σξ·increment has variance Σξ²(|B|−|A|)/r, and Cov(X, Gf) = Σξ ΔJ_f/r;
  the tilt exp(TX/σ′ + Y − (T²/2 + (Tm′/σ′)Q + ‖f‖²/2)) has mean one (Monte Carlo; my first run used T up to 3, where
  the estimator's variance is e^{T²} and the sample mean was off; at T ≤ 1 it agrees); on the exceptional event the
  exponent is ≥ T²/2 + Λδ − O_z(1); and max(Q_f, Q_g) ≥ min(Q_f, a) + (Q_g − a)₊.
- Read: replacing small simplices by step flags on age grids of mesh ≤ e^{−T²}, J_f(B) = τ(f|_B), the path law and
  mass, successful paths (Def 6.138: the witness's score equals X almost surely, variance zero), the bound of total
  success mass by the rank of the join via grading and the directed-gap inequality, grouping by witness to avoid a
  loss per path, and the sufficiency of (6.134). No gap.
Script: `tools/rh_635_decision_trees.py`. PASS.

**Round 81, RH §§6.36–6.37: chains of tests for different labels, and selecting labels by truncated Wald tests.**
- *Checked* (`tools/rh_637_sprt.py`): the Dirichlet integral ∫_{[0,1]^{D−1}}(1 − Σt_j)₊² dt = 2/(D+1)! behind (6.138);
  S − I/r is the log-likelihood-ratio increment for mean 0 versus 2I/r; the truncated SPRT (select at +ε⁻², drop at −ε,
  allowance rε⁻⁴/I factors) selects a true candidate with probability (e^ε − 1)/(e^ε − e^{−ε⁻²}) ~ ε, which is the
  factor ε per axis in (6.141), and a wrong one with probability ≤ e^{−ε⁻²}; the allowance never bound in the
  simulations. Discrete steps overshoot the lower boundary (0.468, 0.442, 0.415 against 0.398 at ε = ½ as the step
  variance falls from 0.04 to 0.0025); in the paper the step variance is 2I/r ≤ 2/T⁴ with T = N^{100D}, so the
  Brownian limit applies. My first run used ε = 0.2 with a coarse step and read the overshoot as a mismatch.
  Probe and candidate bookkeeping (probes exist since ε²v₀ ≫ N⁻⁶; candidates per block (1 + O(ε))K_i/(kε)).
- T = N^{100D} (6.96) makes every "negligible" claim in §§6.30–6.37 comfortable: e.g. two retained centers in distinct
  bins hit together with probability ~ q·exp(−cε¹³T²), and ε = 1/⌈log N⌉.
- Read: prefixes for different labels in one chain and their independence (total relative mass ≤ 1), completing a
  chain with reserved non-torsion points in lexicographic order of decreasing ages, bins and (6.135), probes
  (Def 6.141), positions and the quantity I (6.137), completing the chains after a selection, choosing the bin,
  target cells (Def 6.144). No gap.
Script: `tools/rh_637_sprt.py`. PASS.

**Round 82, RH §§6.38–6.39: selection probabilities, the success mass (6.143), probe lists and the trace bound.
With rounds 75–82, Prop 6.128 (§§6.29–6.39) has been read through with its computable steps checked.**
- *Checked* (`tools/rh_638_selection_mass.py`): (6.143)'s bookkeeping (bins × (6.141) × candidates =
  e^{−z}p*((k−1)/k)^D∏K_i); under the null law Wald's identity gives the expected duration (ε + E overshoot)r/I (172
  steps simulated against 168 predicted), so the ⌊(1−ε)I/ε⌋ candidates use at most a fraction 1 − ε on average; the
  change of measure Pr_shifted(drop) = E_null[1_A e^{LLR}] (0.722 vs 0.713), selection ≈ 1 − e^{−ε}; (6.145)'s
  telescoping bound; (6.146)'s weights 1/(k(k−1)); (6.147)'s mean error k^{k+1}/⌊√log N⌋ → 0; and the layer-cake step
  after (6.149) (11476 admissible random instances).
- An observation, not a gap: everything in Prop 6.128 is asymptotic with very slow rates. ((k−1)/k)^D with
  k = ⌊√(log log N)⌋ is 0.66 at log log N = 100 (D = 4); k^{k+1}/√(log N) only starts to vanish around
  log log N ≈ 10; s_i = N^{o(1)} (round 75). The proof needs no rates, but no numerical instance of the
  construction could be in its regime.
- Read: the reduction to one probability space for prescribed choices, conditioning on a hit (the bin is correct and
  totals are 2I + O(√I log N) except with super-polynomially small probability, using T = N^{100D}), the
  total-variation comparison of the conditioned and shifted sequences, averaging over label permutations,
  Def 6.145–6.146 (values of histories, costs of multisets, the supermodularity argument), and averaging the trace
  increments from the last axis back to the root. No gap.
Script: `tools/rh_638_selection_mass.py`. PASS.

**Round 83, RH §6.40 (completion of Thm 6.50: evaluation maps).**
- Read: the combined filter (outer prime L, inner (N, scales)), the two changes of units (first side × WR^g, giving
  R^g/[K₀:Q]; second side distances ÷ Λ and total units × WR^g/|C|, so C's new height WR^g h_old(C)/(Λ|C|) → 0 by
  (6.101)), preservation of minimizers (the minimizer among first flags has scores in [−A − ωB, A + ωB], independent
  of the number of places, hence a test, lifted to a minimizer by Thm 4.41; the unit changes multiply the objective of
  Prop 6.87 by positive constants since heights, charges (4.5), pairings and squared norms all scale by the same squared
  factor), clipping and identification of combined with iterated limits, preservation of traces ((6.102) at a = 0 gives
  (6.48)), and the restriction maps via Prop 6.128(2), Prop 6.123, Lemma 6.101 and Prop 6.100. One cofinite set of good
  primes (omitting 2, 3 and bad primes) works throughout. No gap.
- Also compared Def 7.1 with Thm 7.2's weaker hypothesis: Def 7.1 asks transposition displacement ≥ 0.10, scores in
  [−20, 20] and displacement ≤ ε + 2√(log j/log D); Thm 7.2 needs only 0.01, [−21, 21] and 10/√n + 10√(log j/log D)
  for Lemma 7.12's three tests. Consistent (the definition is the stronger).
- With rounds 34, 47, 66–69, 74–83, every part of queue item 1a (Thm 4.41, Prop 6.123, Prop 6.128, §6.40) has been read
  by C. What remains there is not a proof step but the open structural question of round 47 (whether honest separating
  flags exist in the rank metric), and a second reader.

**Round 84, Sha §§24.1–24.3: surjectivity on the torsion grid (Lemma 24.3), clearing denominators (Lemma 24.5),
truncated paths (Lemma 24.7).** Round 49 had checked only the counts in Lemma 24.3; this round tests the surjectivity
itself on an actual curve.
- *Checked* (`tools/sha_243_surjectivity.py`, exact arithmetic mod p and over Q):
  - g = 1, d = 2, H = O(e·O) on y² = x(x − 1)(x − 4) over F_101 (#E = 120). The sections of [2]*H^J = O(eJ·ΣE[2]) are
    spanned by y^b·Π(x − a_i)^{n_i} with the pole bounds, and the span has dimension 4eJ = N. The evaluation of the
    packets (jets of order < e(J − 1)) at the four points t + E[2] has full rank m = 4e(J − 1) for e ≤ 3, J ≤ 4 and t of
    order 60, 3, 4, 5. This is the lemma "for every t", here on a good fibre.
  - Control: with jets of order < eJ (no margin J − g) the rank is 4eJ − 1 exactly when 4eJ·t = O (t of order 4 at
    J = 2; order 3 at J = 3; order 5 at J = 5) and full otherwise. The kernel is L of a degree-0 divisor whose sum is
    −4eJ·t. So the margin is what makes surjectivity hold for every t, which the proof needs (degree eg > 2g − 2).
  - Lemma 24.5's height step on y² = x³ + 17, P = (−2, 3), frame b = X + Y + Z of H = O(3O):
    Σ_v n_v log(1/min(1, ‖b([d]P)‖_v)) − d²ĥ_H(P) stays in [−0.77, 1.58] for d ≤ 64 (ĥ_H(P) ≈ 0.6819). The
    truncation at one and the finite places are handled by the product formula, as in the proof.
  - Scalar Minkowski over Q(√10) (two real places, class number 2): for 213 boxes |a|_v ≤ exp(B − λ_v + C_K) with
    random λ_v at both real places, over 71 split prime ideals (43 non-principal), a nonzero a ∈ I always exists with
    C_K = ½ log √disc. Control: boxes of area below covolume miss for some ideal, so C_K is genuinely needed.
  - Lemma 24.7: the formal group law of y² = x³ + 17 in t = −x/y has integer coefficients to degree 13, so the
    substitution u(δ(Y) + ξ(X)) is integral wherever the model is. With a parameter rescaled by 3 the denominators are
    powers of 3 with exponent ≤ degree − 1, i.e. log size O(J + k) from a fixed set of primes, as stated. Control: the
    formal logarithm has denominators at 5, 7, 13, 19, 31, so the lemma relies on Def 24.1's étale (algebraic)
    parameters, which it has.
- *My errors:* the first Minkowski run used the constant for the norm-form body (√disc/2) instead of the box
  (covolume √disc), and 53 boxes failed. That was my bookkeeping, not the paper's. My first control for the formal
  logarithm used too few terms.
- No gap.
Script: `tools/sha_243_surjectivity.py`. PASS.

**Round 85, Sha §§24.4–24.6: specialization (Lemma 24.8), the transfer (Prop 24.9, Def 24.10), integral inverses
(Lemma 24.11), simultaneous paths (Thm 24.12), one polynomial for all substitutions (Lemma 24.13), loss of rows at p
(Lemma 24.14).**
- *Checked* (`tools/sha_2412_interpolation.py`, exact arithmetic in Q(ω, ∛7) and p-adically):
  - Thm 24.12 on an actual ramified example. E: y² = x³ + 32x − 62 over Q (good at 7) has the point
    a₀ = (π, 1 + 2π − 2π²) over Q(∛7); inertia at 7 acts by π ↦ ωπ (ω ∈ Z₇), and θ = 1 + π generates. For a₀, 2a₀,
    3a₀ the parameters t_i of γ^i a₀ − a₀ (computed by the exact group law) sit at nodes c_i = γ^iθ − θ that all
    reduce to zero (v = 1/3), yet both first and the second divided differences are integral (v ≥ 0). This is the
    content of the proof's construction over O ⊗_{O₀} O: the values come from one polynomial over O in the node.
    Control: values π², π at the two nodes, each divisible by its node, give a second divided difference of
    valuation −1/3. So the integrality really uses the torsor structure, not just the size of the values.
  - Lemma 24.13: the representative of an integral series modulo Π(T − c_σ)^k (nodes in 5Z₅, also with two equal
    nodes) reproduces every substitution T = c_σ + h_σX modulo X^k, and the tail Tⁿ in the quotient tends to zero
    5-adically (T nilpotent mod m), as the proof says. Pascal rows (h^j C(j, i)) and the shift j ↦ j + m checked.
  - Lemma 24.14: for 30 random integral 2×2 matrix series, A_{<k}(X + p) ≡ A(X + p) mod p^{H_p} on output degrees
    < k − H_p, for every H_p ≤ k. In fact degree k − H_p also agrees (the tail at degree i is divisible by p^{k−i}), and
    degree k − H_p + 1 fails. So the stated loss of H_p rows is one row generous. That costs nothing.
  - Def 24.10 block elimination rk[[U, B], [−V, A]] − rk U = rk(A + VU⁻¹B) (40 random cases over F₁₀₁), and replacing z
    padding rows of the pivot moves the rank by at most z.
  - Prop 24.9 set-up: N/d^{2g} = eJ^g/g! is an integer (e = g!·h⁰(H)), and the unused coordinates with a dyadic M in
    [J^{g+2}, 2J^{g+2}) are a fraction ≤ (e/g!)/J² (worst ratio 0.91).
- Read: Lemma 24.8 (scalar division via Assumptions 5.31–5.32 and Prop 5.68, CRT choice of a unit denominator at the
  vertical place), Prop 24.9 (graph as a positive primitive formula, independence of the column basis by the join
  argument, pole bound from Lemma 24.5 branchwise), Lemma 24.11 (completing rows complementary to a unit minor give
  GL_N(O[[T]])), and Thm 24.12's degree reduction modulo D(T) with the integer multiple of D for a nonzero tangent.
  No gap.
- *My error:* my first sharpness control for Lemma 24.14 expected failure at degree k − H_p; it agrees there, so the
  control moved to degree k − H_p + 1.
Script: `tools/sha_2412_interpolation.py`. PASS.

**Round 86, Sha §§25.5–25.7: bin readings, the third reading (25.13), the descent inequality (Lemma 25.13) and the
exponent chain of Thm 25.5.**
- *Checked* (`tools/sha_25_bins.py`):
  - Bin readings on (R/Z)² are balanced: each cube of side 1/m holds (D/m)^{2g} points of X[D] (m = 4, 8, 16;
    D = 64, 128).
  - Face fraction: over 60 random settings (grid level d* ≤ 256, offsets u* ≤ 1/64, second translation varying point by
    point), the fraction of points changing bin is at most 0.80·m(u* + 1/d*), inside the O_g(m(u* + 1/d*)) of the text.
  - The third reading: for 50 random joint tables with diagonal ≥ (1 − p*)/M, reserving that mass and drawing the
    rest uniformly gives both pairs the table (1 − p*)/M·1{i=j} + p*/M², exactly, independent of the conditioning, and
    H(b | a) ≤ H₂(p*) + 2g·p* log m. In (25.13) the implied constant is at most 100g(B + 3), using
    log(1/p*) ≤ (B + 2)L and h = .01L/g. It depends only on B and g, so p* → 0 is all that is needed.
  - (25.14) in a split model: 2000 random cases with T fixing R₀ satisfy
    d(Y₊, X₀)² + 2(1 − η)b + ¼d(TL₀, L₀)² ≤ d(Y₀, X₀)² + (2d(L₀, X′) + ε)ε, which is the O(H₀ε) term made explicit.
    I re-derived the proof's expansion d(Y + R₀, X′)² = d(Y, X₀)² + (1 − η)²‖R₀‖² + 2(1 − η)(⟨Y, R₀⟩ − ⟨X₀, R₀⟩) and
    the cancellation. Control: η > 1 would flip the sign of the b term, which is why the lemma takes η ≤ 1 (it uses ½).
  - Exponent chain at the extreme allowed constants (A* ∈ {10, 50, 1000}, C = 10⁴A*, 3·10⁴A*, B = 10C, 20C,
    g ≤ 5): block diameter P^{200A − C/2} ≤ P^{−1000A}; p* ≤ P^{−400A}; the block forward cost sLP^{C−2B} is far below
    sL^{10}θ/2 with θ = P^{−180A}; (25.12) gives mean displacement O(P^{−180A}), RMS O(P^{−90A}) ≤ P^{−80A}; each
    correction lowers the squared distance by ≥ P^{−42A}/5, so at most P^{43A} moves; replacing R by an offset
    within P^{−25A} keeps the displacement ≤ P^{−20A}. §25.6: O(L) bits at cost O(sL^{−4}) each; p* = L^{73}/L^{100};
    T₀/n = O(sL^{16}), O(sL^{26}) inside a = sL^{30}; tapering slope sL^{10} over [−C₀, C₀] fits in [a, 2a].
  - The coarse-test step "P^{−.04/g} · m|β| = O(P^{−.025/g})" is exact at g = 1 (−.04 + .005 + .01 = −.025). It only has
    to tend to zero, and the true diameter L^{68}P^{−.05/g} leaves room, so this is fine.
- *My error:* the first run overflowed computing m = e^{h/2g} for large L; I worked with log m.
- No gap.
Script: `tools/sha_25_bins.py`. PASS.

**Round 87, Sha §26.5: the degree loss at ramified primes (Lemma 26.9).**
- *Checked* (`tools/sha_265_pascal_blocks.py`, exact rationals):
  - (26.8): with the probe's Pascal array (h^j C(j, i)), blocks G₀, …, G_{n_K} and a polynomial of degree < k·n_K in
    W = h(1 + X), G·B·G⁻¹ = Σ_r D_r G_r G⁻¹ holds exactly (12 random cases), where row j of D_r carries the coefficient
    of degree m in column j + m − rk. The D_r have the polynomial's (integral) coefficients as entries, and G⁻¹ is
    integral up to powers of h. Control: one more degree would need a block G_{n_K+1} that the probe does not have,
    which is why Lemma 24.13's degree bound k|C| ≤ k·n_K matters.
  - Last step: with r₀ = 64C₀ the first 1/64 of the columns have −C₀ ≤ R ≤ 0, and I′ − R contains I = [−2C₀, 2C₀]
    for I′ = [−3C₀, 2C₀], so the integral is at least 1/64 of the one for J on I, as stated.
  - Exponents: the coarse term sL⁵(P^{.6−.3/g} + L) is O(sP^{.6−.18/g}) for every g, with room P^{.12/g} for the
    L-powers; the ordinary terms sP^{A*+C}(P^{−B/2} + L/D²) are negligible when B ≥ 10C.
  - Assumption 26.1: D = r^{100Bg} with r = 2^{⌊h/log 2⌋}, h = .01L/g gives log D/(B log P) → 1 and G_y/h → k* =
    200Bg² (0.9995 at L = 10⁵).
- Read: the lower bound D(GΩ) ≥ −O(sL⁴) from Lemma 26.6 and superadditivity, the gain comparison g_L(M_out) −
  g_{L′}(M_in) per ramified place (2R_q µ at exceptional places with Σ R_q ≤ L²; constant paths on components where
  the centers agree; Thm 24.12 paths elsewhere, with the surjection from the input image mod L′ onto the comparison
  image mod L), the P^{−2A*} distance via Lemma 26.8, and the removal of G and the offset by grading. No gap.
Script: `tools/sha_265_pascal_blocks.py`. PASS.

**Round 88, Sha §§26.7–26.8: one path expanded at two centers (26.10) and the charged reading (26.11)–(26.13); end of
Prop 26.3.**
- *Checked* (`tools/sha_2678_two_centers.py`):
  - V_p (X ↦ X + p) and V_p⁻¹ = V_{−p} are integral and inverse; modulo p^{H_p} a monomial loses at most H_p − 1 in
    degree (the text says H_p, one generous, as found for Lemma 24.14 in round 85).
  - The midpoint step of §26.8: for a 1-Lipschitz map ρ, d(ρ(mid), mid(ρH, ρF))² ≤ ¼(d(H, F)² − d(ρH, ρF)²) (3000
    random linear contractions of R³; the CAT(0) inequality of Prop 3.7 in the flat case). So preserved distance gives
    preserved midpoints, which is how Y# ≃ H* + F₋ survives reduction.
  - Hx ∩ Ax′ = 0: power costs 5sP apart give depth (5e^{−.1} − 1)P = 3.52P > P. A threshold window of width 6/L has
    Gaussian mass O(1/L) at variances ½, 1, 2.
  - (26.12): b_S/(fPµ) with b_S ≤ sL⁴ (Assumption 26.1), µ = .1s, f = P^{−.4} is exactly 10L⁴/P^{.6}. It is only below
    one for P ≳ 10¹², so this step is asymptotic only, like the rest.
  - The layer-cake identity behind the last paragraph: ∫ Pr(1{F₊ ≥ x} ≠ 1{−F₋ ≥ x}) dx over the clipping interval equals
    E|clip F₊ − clip(−F₋)| (0.0401 vs 0.0400 in a simulation), so vanishing disagreement gives ‖F₊ + F₋‖ → 0.
- Read: (26.10) via the ring map mod p^{H_p} (as Lemma 24.14), conjugation by V_p and the rank bound on
  displacement, d(T(z)⁻¹W, T(t)⁻¹W) = o(1); the criterion (26.11) with H* = Y# + F₊ in an isometric Euclidean plane,
  the inclusions (26.13) from Assumption 5.33 and Prop 5.68, the leakage of B_x outside the invariant cut H_x bounded by
  the defect, and the final discrepancy |H_x| − |B_x| + 2(|B_x| − |H_x ∩ B_x|). No gap.
Script: `tools/sha_2678_two_centers.py`. PASS.

**Round 89, Sha §§27.1–27.3: the neutral reference flag (Lemma 27.4), counting by the last digit (Lemma 27.8,
Example 27.9) and the flag of a mask (Def 27.10, (27.9)).**
- *Checked* (`tools/sha_278_block_counting.py`, an honest linear model over F₃: digits are coordinates, lengths are
  dimensions):
  - 25 random window-constraint families X[w] (every length-l window of the zero-padded sequence in a random subspace)
    have the block property of Def 27.7 exactly; the sum-zero family of Example 27.9, which is not of window type, has
    it too (checked directly).
  - (27.6) ℓ(G_t) = x(t) + (T − t)(x(t) − x(t − δ))/δ holds for every t ≤ T = 14 digits, by computing the span of the
    translates. (27.7) holds for every R with the stated 2Rx(R)/T (the proof's two sums each give Rx(R)/T, so the
    bound is generous by a factor two).
  - The fill-up step behind (27.9): whenever x is affine from t − δ on, the join of the translates is all of X[T].
    Control: in Example 27.9 at t = δ (x not affine from 0) the join is zero while X[T] has dimension T − 1. That is
    why Def 27.10 adjoins the reference cuts with m = δ⌈µ/δ⌉ + δ, one mesh step late.
  - Example 27.9 itself: x(jδ) = (j − 1)δ, two digits fill the whole solution space, one digit gives nothing.
- Read: Lemma 27.2 (realization preserves laws and geodesics; equality for height-zero cuts by Prop 5.71), Lemma 27.4
  (d₁ ≤ e₊e/T), (27.1) from Thm 5.59, Def 27.5 and Thm 27.6's statement, the computation EF_M = −Eτ − µ(1 − k) + o(1)
  from ℓ(X[R]) = R − Eτ − µ(1 − k). No gap.
- *My errors:* the first control looked only at t ≥ 2, where random families are already affine; and I had written a
  placeholder check for Example 27.9's block property that tested nothing. I replaced it with the real check before
  committing.
Script: `tools/sha_278_block_counting.py`. PASS.

**Round 90, Sha §§27.4–27.7: the pairing bound (27.3), Lemma 27.11, the joint height bound (27.10) and the comparison
after reduction (27.12), (27.5); end of Thm 27.6.**
- *Checked* (`tools/sha_2747_mask_flags.py`, reusing round 89's linear model):
  - The endgame of (27.10): for 200 random joint laws of (τ, m₀) with τ ≤ e, the Riemann sum
    deg(S_Q[R]/M) − δΣ_{t≤R} ν_{t−m}, with ν_r = ν·Pr(m₀ = 0, τ ≤ r), the quotient slope ν(1 − k) and
    deg S_Q[µ] = b_S − νEτ, equals C(M) = b_S − deg M − νE[m₀τ] to within 6·10⁻⁶ at T = 2·10⁴. Control: without the
    delay m the subtracted sum grows by ν(1 − k)m, so the bound comes out as C(M) only because the reference cuts enter
    at t − m.
  - The penalties: (27.10) and (27.12) give (27.4), the factor 2 on the join losses in (27.12) being absorbed by the ½.
  - §27.7: inverse images under a linear map, even one losing rank, have discrepancy at most that of the targets (300
    random cases). This is the step "even if evaluation loses rank on specialization".
  - The (27.5) mechanism in the model: G_t(X ∩ Y) ⊆ G_t(X) ∩ G_t(Y), and (1/T)Σ_t Δ(G_tX, G_tY) ≤ Δ(X[R], Y[R]) + 8R²/T
    for random pairs of block families.
- Read: the pairing count via (6.5) (ℓ(B[R] ∩ Z[R]) ≥ Rz + E_v⟨Q_v, 1_Z⟩, the mask costs at most µ(z − ⟨1_M, 1_{Z_S}⟩)),
  the extension to finite-step and then centered height-zero states; Lemma 27.11 (the two maps a, f into
  Y = L_r[T]/K_t[T], β(πf) ≥ (T − t)ν_r from Prop 5.68, β(πa) bounded by the rebate, elimination of β(π) by
  β(πf) ≤ β(π) + β(f), β(πa) ≥ β(π)); (27.11) with the join rebate; X* has the block property because degree-zero cuts
  commute with reduction under the join rebate and the digit power is prime to p. No gap.
Script: `tools/sha_2747_mask_flags.py`. PASS.

**Round 91, Sha §28: tests on cuts (Def 28.1–28.2), Lemma 28.5, Example 28.6, Thm 28.4.**
- *Checked* (`tools/sha_28_tests_pairings.py`) in an honest arithmetic model: the lattice of subspaces of Q⁴ with
  length dim/4, the test ρ = reduction mod 3 of the saturated lattice A ∩ Z⁴ (order and length preserving; my own
  integer saturation code), and height ht(A) = log covol(A ∩ Z⁴)/(4 log 3), which is ≥ 0 and zero at both ends.
  - (28.1) holds on 400 random pairs of cuts (positive excess up to 1/2 occurs): excess + ht(A ∨ Z) + ht(A ∧ Z) ≤
    ht(A) + ht(Z). This is the covolume identity for Λ_A + Λ_Z ⊆ Λ_{A∨Z} with the p-part of the index bounding the
    excess, i.e. the arithmetic content of (5.2) in this model.
  - (28.7) |⟨X − Y, F − G⟩| ≤ R·d₁(X, Y) for 361 random flags X, Y and interleaved height-zero F, G, with pairings
    computed from the pair laws ℓ(X_s ∧ F_t) by inclusion–exclusion.
  - (28.8) |⟨ρX, ρF − ρG⟩ − ⟨X, F − G⟩| ≤ 2R·ht(X) under the reduction, in 167 cases where reduction changes the
    difference. Control: with a cut of positive height in F, G (span(e₁ + 3e₂)) and X on span(e₁) of height zero,
    the change is 0.70 > 0 = 2R·ht(X). So the height-zero hypothesis on F, G is used, as in the proof (the functions
    w₁, w₂ are increasing only on the height-zero sublattice).
  - Example 28.6 exactly: ⟨A, A − C⟩ = 2, ⟨B, A − C⟩ = 0, A and B opposite, midpoint zero, so differences of pairings
    are not concave. This is why the proof interpolates the comparison flags and uses joint convexity of c_ji.
  - τ₂(R) = (E(|G| − R)₊²)^{1/2} (closed form against Monte Carlo) is the distance of a reading from its clip.
  - §29.1: the digit map [r]^{k*} → X[D] is bijective (small instances), and k* = 200Bg² is 2g coordinates times
    100Bg digits.
- Read: the submodularity of the cut cost with coefficient 4 compensating 2e_ρ(A, A′) + 2e_ρ(Z, Z′) from both tests,
  the clipping C_ℓ relative to A_j, the tail cancellation via V_ji fixing H and A_j (so d(X, H) ≤ 1 replaces ‖X‖), the
  block sum D_{jk*} + S_y = T_j from bijectivity, and the four-point bound (1 + δ)√N. No gap.
- *My error:* my first control (same cuts, shifted scores, random X) never violated (28.8); the explicit example above
  does.
Script: `tools/sha_28_tests_pairings.py`. PASS.

**Round 92, Sha §21.6: Lemma 21.12 (two bits with small disagreement) and the balanced refinement behind (21.4).**
- *Checked* (`tools/sha_2112_two_bits.py`):
  - The table packing, exactly in integers: with ρ = 2^{−a}, n the largest even integer ≤ 1/(4√ρ), M = 2^a and
    S = M^{n/2}, the squares of side ⌈√c_D⌉ for the nonzero disagreement vectors D (c_D = (ρM)^j((1 − ρ)M)^{n−j})
    have total side 0.27–0.28 S ≤ S for every a = 6, …, 20, inside the text's bound
    2S((√(1 − ρ) + √ρ)ⁿ − √(1 − ρ)ⁿ) → 2(e^{1/4} − 1)S = 0.568S.
  - The gate identity: A (h ← h + I) and B (x ← x + h·g(row)) applied as A, B, A, B take (h, x) to (h, x + I·g) =
    (h, x + D) for 2000 random bit vectors, restoring the auxiliary bit.
  - The distance bookkeeping: one sign flip moves a chamber by 2√log 2, so B moves the original by ≤ 4√log 2 and the
    composite by ≤ 8√log 2; the one-bit distance 8√(log 2/n) is 13.3·ρ^{1/4} for n ≍ ρ^{−1/2}/4, i.e. O(ρ^{1/4}).
  - Bookkeeping only: for balanced readings of equal size (21.4) reduces to d ≤ 2√H(Y | X), the form (25.1) uses.
- Read: the typical-set rounding to multiples of 2^{−k} (loss e^{−nε/2} on likely outcomes, exponential Markov for the
  rest), restoring both marginals by pairing missing units, Lemma 21.12 applied bit by bit with
  d(P + Z, Q + Z) ≤ d(P, Q), and the triangle inequality through F[K] with the nested formula. This is the balanced
  refinement argument of [31, Prop 4.23], cited. No gap.
- *My error:* the first run overflowed converting the huge integer S to a float; I computed the bound in units of S.
Script: `tools/sha_2112_two_bits.py`. PASS.

**Round 93, Sha §25.3: approximating jets at a complex place, (25.6)–(25.8), on an actual elliptic curve.**
- *Checked* (`tools/sha_253_theta_localization.py`, numpy): sections of a degree-n line bundle on E = C/(Z + iZ) with
  the canonical (Gaussian) metric, built as in the paper's reproducing-kernel paragraph: the Fock kernel for the
  weight e^{−2N|ζ|²}, periodized by magnetic translations (2N·covol = πn, n even), with jet functionals in the unit
  Gaussian frame e_x. Self-check: 18 jet functionals on a degree-8 bundle give a Hermitian Gram matrix of rank exactly
  8, so the model is the space of sections and not an artefact.
  - (25.6): on a 6×6 torsion grid with J = 8 jets (n = 324, N = πn/2) every Gram block satisfies
    |G_xy| ≤ exp(3J − N·dist(x, y)²/2).
  - (25.8) globally: for a translation t off the grid, V − QG₊⁻¹U has relative rank 0.125 above e^{−6} in norm, which
    is exactly the kernel fraction (n − m)/m of the source evaluation (and 0.250 = 0.250 on a 12×12 grid with J = 4).
    So the "kernel of infinitesimal relative dimension" is the whole error, as the proof says.
  - Localization on the 12×12 grid with cells c×c: the extra relative rank is 0.75, 0.50, 0.41, 0.33, 0.23, 0 for
    c = 1, 2, 3, 4, 6, 12. It is below the fraction of points with a neighbour in another cell, and c × excess is
    nearly constant (1.23, 1.30, 1.35 for c = 3, 4, 6), i.e. a boundary layer of fixed width (about a third of a grid
    spacing). That is the O(perimeter/area) behaviour the proof uses when it takes cells of side ρ/ε.
  - Translation by a grid vector permutes the jet rows (up to frame phases), the last clause of Prop 24.9.
  - Honest limit: in this instance the source Gram matrix is well conditioned (no eigenvalue below 2e^{−25}), so the
    regularization G₊ and the bound (25.7) are not stressed; this model only shows that they are harmless here.
- Read: (25.7) from the product formula on a nonzero integral minor plus the exterior-power inequality, and its
  transfer from the average to every embedding (the full source grid makes the left side constant above each
  embedding of F); the identity QG₊⁻¹ − B* = (Q − Q̌)G₊⁻¹ + Q̌G₊⁻¹(Ǧ₊ − G₊)Ǧ₊⁻¹ (re-derived); min-max for Ǧ₊ − Ǧ.
  No gap.
- *My errors:* a first version had a diagonal self-check that could not fail and a weak 3×3-cell check on a 6×6 grid
  where every point is a boundary point. I replaced both before committing (the diagonal check now reports the
  lattice tail, 1.4·10⁻³ at N = 4π, and the cell sweep runs on a 12×12 grid).
Script: `tools/sha_253_theta_localization.py`. PASS.

**Round 94, Sha §25.4: compression by colors (Lemma 25.9) and the comparison of forward maps (25.9), (25.10).**
- *Checked* (`tools/sha_259_colors.py`) in a finite model of the motion calculus: the register is functions on the
  circle Z/(20W) with W = 12, a matrix has motion in [lo, hi] if it moves positions only by amounts in [lo, hi], the
  colors are the twenty arcs of length W, I(x) the initial segments of length x, [A] = Σ_j P_jAP_j.
  - A matrix of motion in [−8w, −4w + a] has zero bracket, which is why the bracket is independent of the rounding.
  - The bracket is multiplicative on matrices of motion in [−4w, 0] (20 random pairs). Control: with forward motion
    w/2 it is not.
  - For E of motion ≤ 0 (a place indicator) and B of motion ≤ a: [EB] = [E][B] on I(w − a), and [BE] = [B][E] modulo
    I(a), exactly the two one-sided statements in the proof of e_v[B_v] = [B_v] and [B_v]e_v = [B_v] mod I(a).
    Control: both fail without the restriction to I(w − a), resp. the quotient by I(a).
  - rank[E] ≤ 20·rank E.
  - (25.9): with U of motion [0, c], V of motion [0, a], B = B₀ + B_neg (B_neg a rounding error of motion in
    [−8w, −4w]) and V = B₀U + E₁ with E₁ of small rank, V − [B]U = [E₁] holds exactly on I(w − a − c), with no
    commutation between U and the projections, as the proof says.
- Read: Def 25.6–25.8 (colors, growth, rounding over q₀⁻⁴O_K with error of growth −4w), the escape count in (25.10)
  ((2a + c)/w of the rank, then d² ≤ 2H₀d₁). No gap.
- *My error:* my first model of (25.9) gave B backward motion and built V from it, which is not the paper's
  configuration (V is a forward evaluation with motion [0, a]); the corrected model separates B's forward part from
  its rounding error.
Script: `tools/sha_259_colors.py`. PASS.

**Round 95, Sha §§26.1–26.2: switches (Def 26.2, Prop 26.3), the degree integral D (Def 26.4) and Lemma 26.5.**
- *A possible problem, resolved from the PDF.* In the text extraction of Prop 24.9 the pole bound reads as either
  C_Hν·st(J/n)·d²(max ĥ + log 2d) or C_Hν·st(J/n)(d²·max ĥ + log 2d). With the first reading the ordinary terms of
  Def 26.2 (d = D, J/n ≍ sP^C/D², up to P^{A*} terms) would cost sP^{A*+C}·BL, far over the budget sP^{.6−.18/g} of
  Lemma 26.9. I rendered printed page 542 of the PDF: it is the second form, d² on the height only, matching
  Lemma 24.5's J(d²ĥ + log 2d). Then the ordinary terms cost sP^{A*+C}(P^{−B/2} + BL/D²), negligible, and the coarse
  term sL⁵(P^{.1/g} + P^{.6−.3/g} + P^{201+.1/g}/D² + L) = O(sL⁵(P^{.6−.3/g} + L)) because .1/g ≤ .6 − .3/g for every
  g ≥ 1. Lemma 26.9's count is right.
- *Checked* (`tools/sha_262_degree_integral.py`, the arithmetic model of round 91 with deg = −log covol):
  - deg is supermodular on subspaces of Q⁴ (200 pairs).
  - Superadditivity of D for the cone sum: for 120 random pairs of flags with integer scores, the sum's cuts
    ∨_{i+j=k}(A_i ∧ B_j) have total length equal to the sum of lengths and D(H₁ + H₂) ≥ D(H₁) + D(H₂) (strict in 109).
    Control: with the sign of the degree flipped (submodular) superadditivity fails, so it rests on supermodularity,
    which is the sorting argument of §26.2.
  - Lemma 26.5: p^{H_p} with H_p = ⌈4ns⌉ has depth (4e^{−.1} − 1)P = 2.62P > P, so it acts by zero on [0, P]; and
    H_p/k = 4/L² (k ≍ nsL²) is the O(L⁻²) rank loss of (26.10) (round 88). The last two are arithmetic remarks.
- Read: Assumption 26.1, Def 26.2, Prop 26.3's four parts, (26.3), the d₁ facts (join contracts, two transports
  differ by at most twice the range times the relative rank, a shift by ε moves d₁ by ≤ 2ε), Lemma 26.5's proof. No gap.
Script: `tools/sha_262_degree_integral.py`. PASS.

**Round 96, Sha §§26.3–26.4: one flag for all changes of center (Lemma 26.6) and the floor on the coarse packet
(Def 26.7).** Mostly bookkeeping, recorded because §§26.1–26.4 were the outline-only part of the Sha queue item.
- *Checked* (`tools/sha_263_one_flag.py`):
  - Lemma 26.6's descent: with threshold P^{−8A*} on the displacement and error O(P^{−20A*}) in (25.14), each move
    lowers the squared distance to the comparator by ≥ P^{−16A*}/5, so fewer than P^{17A*} moves, which is exactly
    the ⌈P^{17A*}⌉ spare marker words reserved at the start of §26.3.
  - The per-move pole: an entry raising the degree by m costs O((J_O + m)L/n) ≤ sL⁴ΔR + sP^{−21A*}, using
    J_O/n ≍ sP^{C−2B}, kL/n ≍ sL³ and m/k ≤ ΔR/r₀ + δ (exponent comparison). Over < P^{17A*} moves the errors total
    O(sP^{−4A*}), and the width change contributes sL⁴ν⟨H, R⟩, whose increments are the bounded b's of Lemma 25.13,
    giving D(Z) ≥ −O(sL⁴).
  - Def 26.7: with r₀ = 64C₀ the floor score C₀ − (r₀/k)(j − w(α)) is below −C₀ outside a weight strip of width
    k/32 = O(k + 1). By brute-force count over packets (g ≤ 3, e ≤ 6) a strip of weight width W occupies at most
    1.5·g(W + 1)/J of the packet (worst ratio 0.77), so O(L⁻³) with k ≍ nsL², J_F ≍ nsL⁵.
- Read: the construction of Z on spare words with fresh factors, the interchange with the actual marker word after a
  test needing no move, the temporary widths µ + sL⁴R (integral identity since R ≤ 0), the products T(z) of conjugated
  transfers and their commutation over K[X]/(X^k). No gap.
Script: `tools/sha_263_one_flag.py`. PASS.

**Round 97, BSD §14.2: Prop 14.12 (a separating cut) and Cor 14.13 (rare shifts).** Round 73 gave Ch. 14 only a light
pass; this is the first full read of §14.2.
- *Checked* (`tools/bsd_1412_separating_cut.py`): every numerical claim in the proof.
  - E|clip₁ G| = 2(φ(0) − φ(1)) + 2(1 − Φ(1)) = 0.6313 > 0.5, and E|clip G − clip G′| = 0.825 for an independent copy
    (conditional Jensen), so the combined flag moves by ≥ 0.3 and one generator t by ≥ 0.15.
  - Grid enlargements: with H ≍ m/(log₂ m)¹⁰⁰ and n₀ ≥ m (so (log n₀)¹⁰⁰/n₀ decreasing, l₀ > 145): disagreement
    ≤ l₀⁻⁹⁸, conditional entropy ≤ 5l₀⁻⁹⁷, flag distances ≪ l₀⁻⁴⁰, block means ≪ l₀⁻³⁰, and the h(a*) = O(l₀⁻³) losses
    sum to 2.4·10⁻⁵ from l₀ = 146 on, uniformly in D.
  - Controlled shifts: at most four new bins, so the displacement is ≤ 2√(log 4)/β → 0.
  - (14.9) by the Vitali covering: violating centers have measure ≤ 10·Σradii ≤ 0.001, and some level then loses
    ≥ (0.05 − 0.001)/2 = 0.0245 of the rank (the text needs only 0.001). Also tested on an atomic law.
  - The tree summation: η ≤ Σs_k + Σ2^{2d′(k+1)}exp(−2^{k/4}A′^{0.2}) ≤ 13A′^{−0.08} for d′ = A′^{0.01}; strike
    s_k against RMS σ_k = 2^{−k/4}A′^{−0.2} gives the call bound exp(−2^{k/4}A′^{0.2}) once A′^{0.04} ≥ 2
    (A′ ≥ 2²⁵), and disagreement 2^{−k}A′^{−0.48} gives that RMS from about A′ = 10²⁰. These are the "for large A′"
    of the text; the actual A′ is a power of P far beyond this.
  - Part 1's trim error is O(L⁻²) by (14.9); (14.4)'s exponents give d, M ≤ A^{0.01}, D ≥ A and dA/D² → 0; Cor 14.13's
    entropy h₂(1/P) + log D²/P = O(L/P).
- Read: combining archimedean flags by Harder–Narasimhan of the modified bundle (monotone, mean-preserving, contracts
  calls), the jet inclusion (14.7) with the allowance divisor and the vanishing on distant blocks, (14.8) on a full
  coset via Lemma I.6.62, the midpoint–grade–subtract modification with the max-recursion
  D_j(U) ≤ max{D_{j−1}(U), D_{j−1}(S_j⁻¹U)}, the choice of s′. No gap.
- *My errors:* my first numerics used natural-log H in the grid step (off by (1/ln 2)¹⁰⁰, a constant the O absorbs)
  and tested the tree bounds at A′ = 10⁶, below where "large A′" starts.
Script: `tools/bsd_1412_separating_cut.py`. PASS.

**Round 98, BSD §14.3 (first part): stable cuts (Def 14.14–14.15), Lemma 14.16 (a cut on the tape), Lemma 14.19
(equality for substring conditions).**
- *Checked* (`tools/bsd_1419_substrings.py`, linear models over F₃ and real primes):
  - Families supported through N (H_N closed under the left shift with zero fill, prefixes below N, zero padding
    above): l₀ is nondecreasing, concave and 1-Lipschitz, and (14.12) |G(t, w)| = l₀(t) + (w − t)r₀(t) holds in all
    1236 tested cases. Control: without closure under substrings (14.12) fails (300 cases), so the proof's use of
    substring compatibility is essential.
  - Def 14.15's crossing durations: Σ log ℓ/ℓ over primes in (X, Xe^c] is 0.9984, 1.0001, 1.9998, 1.0000 for
    (X, c) = (10⁵, 1), (10⁶, 1), (10⁶, 2), (10⁷, 1), so the total duration over v_high tends to
    (h_low − h_high)(l_low − l_high) as stated.
  - Lemma 14.16's upper bound: for stable (stationary) cuts I, |I_j| − |I_{j−1}| ≥ |I₁| for the parts supported on
    the first j blocks, hence |I₁| ≤ |I|a′/w (15 families).
- Read: the lower bound (14.13) (high slots of total mass w, kernel lengths at p from the flag and the prefix, at p′
  from the suffix, at the crossing primes for the H⁺ tests; Σ t_j d_j ≥ m′(f₁ − o(1)) after the full-width terms
  cancel), the rigidity in the equality case (derivatives agree a.e., distance o(w) at every t, linear growth
  γ⌊w/(t + m)⌋ if inclusion failed), and the proof of Lemma 14.16 (Cauchy net of approximate solutions, the
  weak crossing estimate (1 + ε/2)wv₊k − o(1) ≤ wv₊k + O(1) forcing k → 0). No gap.
Script: `tools/bsd_1419_substrings.py`. PASS.

**Round 99, BSD §14.3 (second part) and §14.4 (start): Def 14.20 (early cut), Prop 14.21 (lifting a translated
condition, (14.15)–(14.17)), Def 14.22 (balanced readings on torsion orbits).**
- *Checked* (`tools/bsd_144_balanced_readings.py`, exact fractions):
  - The second-moment bound of §14.4, exactly: for x ∈ [M]^d and r ∈ Λ_D^d with Λ_D = (Z/D)²,
    E_r Σ_y (p_r(y) − D⁻²)² ≤ 2^{−d}(1 − D⁻²). For D = 4, M = 2, d = 3 (all r enumerated) it is an equality, and the
    collision probability is exactly 2^{−d} + (1 − 2^{−d})D⁻² (= 71/512 for D = 8, d = 3), so the bound is sharp. For
    larger D, M, d (1500 random r) the mean square and mean total variation sit inside the bound and D2^{−d/2}/2.
  - Markov at the paper's scale (d = P¹⁰⁰, log D = O(L)): the exceptional fraction D2^{−d/2}e^{d/100} ≤ e^{−d/100}
    (exponent/d = −0.337), so E_r Pr(ψ_r(x) ≠ x·r) ≤ 2e^{−d/100}.
  - (14.18): Pd²A/D² = P^{201 + C₁ − 2C₂} → 0 under 2C₂ > C₁ + 201.
  - (14.17)'s Riemann step: the left sum of t ↦ r(V ∩ [Λ ≥ t − m]) exceeds m·r(V) + ⟨Λ, V⟩_r by at most Δ·r(V).
- Read: the early cut (14.14) satisfies reception and has eventual rank the mean of F (equality in Lemma 14.19); the
  sector construction and weak crossings via [36, Lemma 5.24]; Prop 14.21's levels [λ ≥ t] (zero-prefix extensions,
  rank Δr₀(t)) and [Λ ≥ t] (rank m·r₀(t) by (14.11)); the inclusions (14.16); the filtration of V by successive
  tests with integral generic isomorphisms onto Y_i/L_i; the local loss count |V′| ≥ T|V| + ⟨J, V⟩_r and its
  vanishing after undoing g and projecting off X; the final d₁ bound 2Σb_i/T + mθ − |V| + Δ. No gap.
- *My error:* an overflow evaluating d = P¹⁰⁰ directly; I compared exponents divided by d.
Script: `tools/bsd_144_balanced_readings.py`. PASS.

**Round 100, BSD Prop 14.23 (a common comparison for all the shifts): boxes, age bins, score gains, the rank and
pairing bookkeeping.**
- *Checked* (`tools/bsd_1423_common_comparison.py`), at the parameters (14.4):
  - The box choice: v₀ ∈ [10cdA, 20cdA], 5dv₀ ≤ Δ₀ ≤ 10dv₀, A′ = A(1 + 1/(4d)) give 1/v₀ < (1/A − 1/A′)/c and
    v₀/Δ₀, A′/A − 1 ≤ 0.3/d; I evaluated the actual (13.4) factor Π n_i(g_i + h′_i)(c_i + δ_i)/(a_i c_i) (read from
    Thm 13.6(5)) for d up to 10⁶ and j up to 1000: at most 1.57 ≤ 2, as the proof needs. (1 + cA′/a₀)^d ≤ e^{1/40}.
  - The translation error e^{b*}/2 = 0.61 < 1; (1/(Pb*) + s₀)·log₂(d(a₀/c + A′)/s₀) → 0 (6·10⁻²² at P = 2²⁰⁰).
  - Age bins: n′τ = 2/P = o(s₀); the second inclusion of (14.22) gains cPs₀/4 ≥ cTL⁵; (14.21)'s P^{−1/10} ≤ L⁻⁵ holds
    from P = 2⁴⁰⁸ on (another "for large P", harmless since P → ∞).
  - (14.23): (W′/W₀)^d ≤ 1 + 3η and the three-bin shift adds ≤ 3η; ηH ≤ c reduces to Pd²A/D² = o(1), which is (14.18).
  - (14.24)'s set-up: B₁ = 2cT ≥ cT + h log p, Δ/m ≤ 1/(b*P) → 0, r(V) ≤ e^{b*}|V|/c ≤ 2m/c.
- Read: the cut (14.20) with cone thresholds e ∈ [s₀, 2s₀], the vertical depth-bin splitting with an auxiliary
  point of E[2^∞] per packet (nested complements give commuting projectors), the scores z₀ by depth, the inclusions
  (14.22) via Lemma I.9.8(3) transported by Thm 13.6, grading before intersecting for the upper bound and the
  cancellation of the mean of g₀ within each age bin, and the replacement of I by I_r at average d₁ error o(cT) via
  Prop 14.12(1) and Cor 14.13. No gap.
- *My errors:* a float overflow at P = 2^{10⁴}, and a first test of (14.21) at P = 2²⁰⁰, below its threshold.
Script: `tools/bsd_1423_common_comparison.py`. PASS.

**Round 101, Sha §4 (the packing theorem, Thm 4.4 = BSD Thm 14.26), first part: Example 4.3, §4.1, Example 4.12,
Lemma 4.13.** The proof of Thm 4.4 had never been read (PROOF_MAP: "proof of Thm 4.4 unread"). It is shared by the
Sha and BSD papers, so it is worth the remaining night.
- *Checked* (`tools/sha_4_packing_center.py`), in the lattice of lines in the real plane, which is NOT classical
  (three or more flags have no common law), so these are real tests of the flag statements and not of scalars:
  - Example 4.3: R = (1 − x)D₀, F_i = xD_i has d(R, F_i) = 1 and d(F_i, F_j) = 2x = 2H/log N exactly
    (N = 2, 5, 50), the sharpness example.
  - Example 4.12 and (4.2)–(4.3) for scalar inputs: z = θx₀ + rθ log E_i e^{x_i/θ} minimizes, incoming weight =
    average outgoing weight = e^m, and −m′(θ) = E_iW_i log W_i − W₀ log W₀ by finite differences (200 cases).
  - Lemma 4.13 on the plane: the center built level by level as the largest minimizer of the submodular function
    D_z over the generated sublattice {0, input lines, plane} is at least as good as a brute-force search over all
    two-step flags on the input lines and on a line outside the sublattice (25 random configurations), and at that
    center the incoming weight equals the average outgoing weight, (4.2), in this non-classical lattice.
- Read: Lemma 4.7 (independence from the product-rank identity via lower sets of I × J), Def 4.8 (directed difference
  C, action A_b, the triangle inequality (4.1) with equality at the proportional point), Lemma 4.9 (projection and
  grading do not increase the action), Def 4.10 (exponential mass: Lipschitz, µ/a supermodular), Lemma 4.13's
  construction of the largest minimizing cuts. No gap.
Script: `tools/sha_4_packing_center.py`. PASS.

**Round 102, packing theorem §§4.2–4.4: discretization, (4.4)–(4.5), the secant bound Λ, grading at the center,
charges and limiting valuations (Defs 4.14–4.18), Lemma 4.21 and (4.9).**
- *Checked* (`tools/sha_4_packing_bookkeeping.py`, 24 checks):
  - Discretization: with P(|X| > x) ≤ 3e^{−x/P}, the mean squared clipping error beyond M/2 = P²/2 is exactly
    6P²e^{−P/2} (numerical integral), and the L2 error is below P^{−20000} from P ≈ 1.1·10⁶ on (part of "P
    sufficiently large", which the theorem states with an absolute threshold).
  - The reduction to P^{−106} ≤ θ ≤ 1 − P⁻¹: for larger θ the bound already exceeds 2(1 + P^{−10000}).
  - (4.4)'s lower bound: Taylor and variance errors summed with B ≤ P³⁰⁰⁰/2 stay below P⁻³; the upper bound applies
    (iii) to w/(1 − ε) with B changing by ≈ 2εB = P^{−2000}, inside B_max.
  - The secant bound for convex m and the resulting Λ = (H + 2P⁻³)/(θ(1 − P⁻¹)); the B bound from the second
    variation, B ≤ (2P + t⁴)P²⁰⁰⁰ ≪ P³⁰⁰⁰/2.
  - (4.9): Λ/log N = 1 − 2/P + O(P⁻²) uniformly for H ≥ P⁻¹ (checked at P = 10³, 10⁵), the entropy step
    H(b) ≤ h₂(a) + a log N for two independent draws (3000 random laws), and a ≤ P⁻² would force the mean entropy below
    P⁻¹ log N (N = 2 and 10⁶).
- Read: Lemma 4.13's monotonicity, convexity of m by the translate-and-interpolate argument and differentiability
  via a smooth upper support; the second variation (4.5); grading at the center with mesh t⁵ (g(U) ≥ 0 from the
  levelwise minimality), the ultrafilter limits, h = lim g/t submodular, the ν_l valuations on L ((4.8)), the probe
  lattices inside L, Lemma 4.21 (Jensen per interval, the mixed-term claim via sublevel cuts of the root). No gap.
- *My errors:* float overflow evaluating P-powers directly (redone in logs), and a first test of the clipping
  bound at P = 10⁶, just below its threshold.
Script: `tools/sha_4_packing_bookkeeping.py`. PASS.

## Round 103 — Ш packing theorem §§4.4–4.5: Lemma 4.22 (coupling), the deduction of Thm 4.4 from Lemma 4.19, the scalar identity and dithered rounding

- *Checked* (`tools/sha_4_packing_end.py`, 9 checks):
  - Lemma 4.22: for the coupled valuations on b_i b_j the marginals are ν_i/N, the off-diagonal terms are differences
    of convex tests, and refining the chain only increases the convex sums (Jensen), on 300 random chains.
  - Probe averaging: the standard deviation of the empirical mean of D² is at most 4M²/√n (0.3815 at n = 10,
    0.0378 at n = 1000).
  - The final arithmetic of Thm 4.4: min d_ij ≤ 2P^{−375}/√a + 2(1 − rλ) max d_i0 + 2P^{−20000} ≤ (2 + 10/P) H/log N
    for every admissible H/log N ≥ P^{−106} (P = 10³, 10⁵, 10⁸), including the extreme end H/log N = P^{−106}.
  - §4.5's identity (x−z)²/(2r) + (y−z)²/(2θ) = (x−y)²/2 + (z − θx − ry)²/(2rθ) with r + θ = 1 (2000 cases).
  - Dithered rounding: each score's mean error over the dither u is zero and the error is at most sδ.
  - The δ condition δ²/min(r, θ)² ≤ P^{−4000+212} < δ = P^{−2000}, using θ ≥ P^{−106}.
- Read: Defs 4.23–4.24 and Lemma 4.25 (the rounding is unbiased, so the cross terms vanish in expectation, and the
  squared error enters at order δ²/min(r, θ)²). No gap.
- *My errors:* the first version of the final-arithmetic block evaluated log(P^{−106}), which underflows to 0 at
  P = 10⁵ and 10⁸; redone with log x as the loop variable.
Script: `tools/sha_4_packing_end.py`. PASS.

## Round 104 — Ш packing theorem §§4.6–4.7: Lemma 4.27 (discrepancy), Lemma 4.28 (contractions) and the proof of Lemma 4.19

- *Checked* (`tools/sha_4_packing_lemma419.py`, 18 checks):
  - Lemma 4.27, E ≥ 0: the two layer-cake integrals, ∫(T − z)(1{S ≥ z} − 1{z ≤ 0})dz = ST − S²/2 and
    ∫((T − z)₊ − 1{z ≤ 0}(T − z))dz = T²/2, so the cut-wise bound integrates to E ≥ 0.
  - Lemma 4.27, the lattice steps, in the lattice of subspaces of F₂⁵ (modular but not distributive): V ∧ (U ∧ W) =
    U ∧ V for V ≤ W; the valuation increments on I = [U ∧ V, U ∧ W] and I′ = [V, V ∨ (U ∧ W)] agree; the
    increments on I summed along a chain give the mass of U (meet formula); Δ_I f ≥ Δ_I′ f for submodular f. Control:
    in the pentagon lattice the two increments differ, so modularity is what makes the comparison work.
  - Lemma 4.27, last claim: a concave function on the ray that vanishes at 0 and is nonnegative on the whole ray is
    nondecreasing (254 piecewise linear cases). Control: c(5 − c) decreases where it is still nonnegative, so "on the
    whole ray" is needed.
  - Lemma 4.28: the interpolation weights c′q/c and 1 − c′q/c lie in (0, 1) exactly when c ≤ c′ < c/q; the mean
    error identity E_i E(S, T_i(q)) = qE(S) + (1 − q)D₀² − q(1 − q)D² holds exactly in a model with random measures
    ν_i of mean ν₀ (this is where (4.8) enters); q = r turns it into 2rθ(Q − D²/2 − L), giving (4.16) and
    Q − D²/2 ≥ L; in the chain for (4.17) strong convexity with constant K/2 cancels the D₀² term exactly (control:
    with half the constant a multiple of D₀² survives).
  - Proof of Lemma 4.19, numbers: the scale ratio e^{θ/P} < 1/λ; excess ≤ 2δ + P^{−9000}/2 ≤ 3δ from (4.13); at most
    3P²¹² steps because log N ≤ P¹⁰⁵ and θ = (1 + 3/P)H/log N ≥ P^{−106} (control: log N up to P¹⁰⁷ breaks this);
    K ≥ 4 gives √(24δ/K) ≤ 5√δ and the chain of candidates moves at most 15P²¹²√δ ≤ P^{−780}; the first candidate's
    charge is at most c* = P^{−800}/N², so keeping one leg in (4.15) costs N and leaves γ_i ≤ Nθc* ≤ P^{−800}; the
    final bound 6rθδ + 2P^{−800} + 4MP^{−780} ≤ P^{−750} with M = P².
- Read: the proof of E ≤ d² via p(U, T) ≥ ⟨1_U, T⟩ along the chain of cuts of T; the Lipschitz constant 2D;
  concavity in T through the O(s²) comparison of the graded flags; the decomposition Q = L + D₀²/(2r) + E/(2θ); the
  midpoint argument between consecutive scales; the second contraction G″_i = θG₀ + rG′_i landing on G_i^{k,◦}. With
  round 101–103 this completes a C pass of the proof of Thm 4.4 (= BSD Thm 14.26). No gap.
- *My errors:* a float check of e^x < 1/(1 − x) at x = 10^{−200}, below float resolution (moved to x ≥ 10^{−6}, the
  rest is the series); log-domain underflow in the step count; a control for the ray claim that tested a leftover
  function from the loop (replaced by c(5 − c)); a "first scale" check that compared 3·10^{−2000} in floats (redone in
  logs).
Script: `tools/sha_4_packing_lemma419.py`. PASS.

## Round 105 — BSD Lemma 14.24 (collision of two actions): §14.6, the cost of the join and "returning to one word"

Round 73 read §14.5 and checked the call inequalities and near additivity lightly; it left §14.6 at "read". This
round does §14.6 and the end of Lemma 14.24's proof, and repeats the §14.5 inequalities only as controls.
- *Checked* (`tools/bsd_1424_collision.py`, 16 checks):
  - Second pass: the two call inequalities and the near-additivity polarization step; the Gaussian call increases
    with the variance.
  - The cost of the join: ∫e^s(u − as − b)₊ds = ae^{(u−b)/a}; with s₁ = (1 − γ)s − γ log N and s₂ = γs + γ log N the
    two Gaussian calls integrate to (1 − γ)exp(γ log N/(1 − γ) + (1 + ε)²L₀/(2(1 − γ)²)) and γ exp(ε²L₀/(2γ²)), and the
    shift γ log N in s₂ cancels the factor N (numerical integration in s, Gauss–Hermite in Z). With γ = P^{−6000},
    ε = P^{−12000}, L₀ ≤ P³⁰⁰⁰ and log N = P¹⁰⁰ log 2 the first exponent exceeds P/2 + L₀/2 by O(P^{−3000}) and the
    second is O(P^{−9000}). The e^{P/2} classes leave a factor e^{P/2} to spare against the hypothesis L₀/2 + P.
  - The moment bound for the scores. The extracted text was ambiguous, so I read printed page 857 from the PDF image:
    it is Ee^{|U|/P} ≤ 2e^{(√P+1)/(2P²)} < 3, as the variance bound √P + 1 gives. Control: the other reading
    (√P + 1)²/(2P) would give more than 3.
  - The conclusion (2 + 10/P)P/log N < P^{−6}/2.
  - Returning to one word, in R⁶ with commuting coordinate translations: each midpoint step lowers the maximum over
    subsets by at least d(V, h_jV)²/4, so Σd_j² ≤ 4 × (initial maximum) ≤ 36D₀²; the initial maximum is at most
    (D₀/2 + 2D₀ + D₀/2)² = 9D₀²; Σd_j² ≤ 36P^{−12}Σc_j² forces d_j ≤ 6P^{−6}c_j ≤ P^{−4}c_j for some j; the interchange
    bound d(s⁻¹gsX, X) ≤ 2d(sX, X) + d(gX, X) for isometries.
  - A proves-too-much check of how Thm 14.26 is used: in a Gaussian model with K classes at distance one from the
    root, sup_w[log Ee^{w max} − w²/2] ≈ log K (union bound), so H = P matches e^{P/2} classes; independent endpoints
    need H ≈ log N (control: 64 independent endpoints give 4.05 against log 64 = 4.16). So the theorem's bound
    P/log N is reachable only through the class structure, as the lemma intends.
- Read: passage to Gaussian pair laws by repetition and the common rank lattice built from countably many lattice
  expressions (ranks converge along a subsequence, quotient by rank distance zero, completion stays normalized,
  modular and strictly valued); the clip-and-quantize approximation of calls; the sector comparison through
  representatives. No gap.
- *My errors:* a Monte Carlo version of the integrated bound was too noisy at small γ (replaced by quadrature); the
  first interchange test conjugated by s instead of s⁻¹ (fixed); the Gaussian-model message first said ≤ log K for a
  Monte Carlo value 0.03 above it (reworded: the exact bound is the union bound).
Script: `tools/bsd_1424_collision.py`. PASS.

## Round 106 — BSD §§14.7–14.8: Prop 14.27 (low-cost translates) and Lemma 14.29 (detection by interpolation), with the marker comparison

- *Checked* (`tools/bsd_1429_detection.py`, 14 checks):
  - The Chinese remainder projectors of Lemma 14.29, built as the paper builds them: Lagrange interpolation in a′,
    the factor (1 + b′/b′([k]y))/2, then substitution into Σ_{i=m}^{2m} C(2m, i)xⁱ(1 − x)^{2m−i}. I computed them on
    b′² = a′³ + 2a′ + 3 over F₁₀₀₀₇ in the coordinate ring modulo Π_k(a′ − a′([k]y))^m. They are orthogonal
    idempotents, one per point ±[k]y, and they sum to 1, for (l₀, m) = (2, 3), (3, 2), (3, 4). Control: for m = 3 the
    bare Lagrange element is not idempotent, so the binomial substitution is doing real work.
  - The binomial polynomial (exact integer arithmetic, m ≤ 8): order ≥ m at 0, ≡ 1 mod (1 − x)^m, and the
    complementary sum is divisible by (1 − x)^{m+1}.
  - "A pole, a zero ordinate or a collision of abscissas forces y ∈ E[m₀], m₀ = (2l₀)!": every point of three
    curves over F₁₉₉, F₂₁₁ and F₂₂₇ (36 bad points for l₀ = 2, 3). Control: m₀ = l₀! would not suffice.
  - Degrees: with l₀ = ⌈f₀/h₀⌉ the jets have total length 2l₀Kh₀ > Kf₀, and the basis monomials have abscissa
    degree below l₀Kh₀, so the monic division gives a left inverse.
  - Rank bookkeeping: at most 32l₀²m₀²w/(ηh₀) points; adjoining −t raises the intersection by at most ηh₀|B|/8;
    the dimension inequality dim(∩B_k) − dim(∩A_k) ≤ Σ(dim B_k − dim A_k) behind it (300 random triples over F₂);
    ηh₀/4 − ηh₀/8 = ηh₀/8 gives (14.30).
  - The point ideal: (m + I)^{2n} = 0 when mⁿ = Iⁿ = 0 (already the (2n − 1)-th power); the (2n − 2)-th power is not
    zero.
  - The marker comparison at the end of §14.8: Q₀ − Q₂ ⪰ (w/4)(z² + E*²) + (A/2 − 3wm₀²d/4)I on 2000 random points.
    Control: with A/d not large the comparison fails.
  - b′ = m₀Pm Σe_j2^j ≠ 0 for every nonzero e ∈ {−1, 0, 1}^d (exhaustive, d ≤ 12), and min c_i²/R = WP^{17/10}.
- Read: Prop 14.27's proof (sector classes via v · r with at most D² ≤ e^{P/2} classes, the comparison for every
  array, eliminating auxiliary words with the wraparound bound, removing x · σ by Prop 14.12(1)); the support claim
  of Lemma 14.29 (clearing poles by θ_O([m₀]y)^{Kr₀}, P′_k annihilates the kernel of jet evaluation); lifting the jet
  condition with S(bkτ); the slope bound −s ≤ o(T)/(ηh₀/(8w) − o(1)). No gap.
- *My errors:* none found in this round's script; the fraction check is plain arithmetic and says no more than that.
Script: `tools/bsd_1429_detection.py`. PASS.

## Round 107 — BSD §§14.9–14.10: Lemma 14.30 (replacement), the two transfers, Lemma 14.31 and the completion of Thm 14.3

- *Checked* (`tools/bsd_1430_frobenius.py`, 29 checks, exact rational arithmetic since t = 10^{−300} and ℓ < 10^{−800}):
  - The cone's two inclusions: 2h′ + 0.0009999e^ℓ + 10^{−8} < 0.001 for h′ = h and 0.9999h; d₀ = 3·2^{−40} < 10^{−10};
    enumerating all pairs of the 2⁴⁰ labels of E[2²⁰] gives fewer than 2⁸⁰ < 10⁴⁰ inputs, within Lemma 14.30's
    allowance.
  - Lemma 14.30: the twenty auxiliary depths (1 − r)/20 lie in [t, 0.1]; 2h′ + e^ℓ(r + t²/2) < t; (14.33) with its
    deviation 10ℓ < t²/2; the two inverse images meet in (1 − r + s)t − 21t², and the distance
    2(2t − r(1 − s) − (1 − r + s)t + 21t²) equals 2(23 − s − t)t² ≤ 46t² exactly (the first-order terms cancel
    because r = t − t²); 10⁴⁰ · 100t²/r < 10^{−180}; 10^{−170} · 10⁸² = 10^{−88}.
  - Transfer at the origin: d₀ + 0.00100001 < 0.00100002, 0.00100002 + 10^{−8} < u₀, and the residual polarization stays
    positive.
  - Transfer to the Frobenius bracket: d₀ + 0.00100001 + ⌈ρK⌉/(nK) < 0.005; the identity
    G_j[U, H^q] = U_j[G, H^q] − H_j^q[G, U] (500 random pencils); every term of the 0.03nK-th power has 0.005nK factors
    of one bracket (control: 0.008nK would not), and 2·0.03·3 < 1; (y − a)^q = y^q − a^q over F_q, the Frobenius
    step that puts y^q − x into (x − a^q) + (y − a)^q.
  - Lemma 14.31 and §14.10: (14.34) gives su₀/w = 0.00100016 < 0.001001; s − h′ log p > D₁; e^ℓ − 1 < 2·10^{−800};
    10^{−40}R = 10^{−27}D₁; g ≤ (10^{−23} + 10^{−25})/(1 − w/D₁) = 1.01·10^{−19} ≤ 2·10^{−19}; (14.35) keeps
    0.0009999 − 10^{−27} − 10^{−24} − 2·10^{−19} ≥ 0.000999.
  - Completion: E ≤ 2D₁n|Y_n|; ρ log q ≥ 2·10^{−7}Rn is exactly the 10^{−6} loss bound; the high grid keeps
    0.9999·0.000999 − 10^{−6} ≥ 0.000997; the common part is 0.000995 and the relative gap 0.00599 < 0.02. Control:
    if (14.34) gave only 0.002 the two intersections need not overlap, so (14.34) is what carries the argument.
- Read: the two surjections Y ⊗ L₀ ← Δ → Y₀ ⊗ L and the direct-sum argument (packet completion and the rank rule);
  the Koszul and theorem-of-the-cube vanishing in the origin transfer; Lemma 14.31's excess bounds through
  Lemma I.6.55, Thm 13.6(5) and the intersection-excess inequality; cancelling the factor from J_n. No gap.
- *My errors:* none in the script; the constants were set to admissible values (ℓ = 10^{−801}, h = 10^{−900}), not
  scanned over their whole ranges, which only makes the inequalities easier.
Script: `tools/bsd_1430_frobenius.py`. PASS.

## Round 108 — Queue item 0: where cube exclusion in dimension k + 1 enters ATG's induction (§10.3, port graphs via Nov24 Lemma 11.3)

ATG Thm 5.8's induction step (§§9–15) is written for general k; the only place the missing (k + 1)-flat is used
directly is "restoring the degree" (§10.3), which borrows the port graphs of Nov24 Prop 11.2 and their Grassmannian
Lemma 11.3, re-justified for complete geodesic modular spaces. Earlier reads of §§6–15 (Astra and C, Dec 12–14) were
at d = 2. This round checks the Grassmannian step at every m it is used with.
- *Checked* (`tools/atg_port_grassmann.py`, 11 checks):
  - On G(2, 4) (35 planes) and G(3, 6) (1395 spaces) over F₂: the quadrilateral K + R_i + S_j has sides at Grassmann
    distances r and s and both diagonals at r + s; GL(4, F₂) has one orbit on ordered pairs at each distance, so
    averaging the quadrilateral inequality gives B_{r+s} ≤ B_r + B_s and B_r ≤ rB₁.
  - Random maps into weighted metric trees (CAT(0)) and into Hilbert space satisfy both inequalities.
    Control: the ℓ¹ map U ↦ 1_U gives B_m/B₁ = 2.25 > 2 and 3.06 > 3, so the CAT(0) quadrilateral inequality is
    exactly what the lemma needs.
  - The intersection numbers of the Grassmann graph reproduce the brute-force spectra; from them, the sharp Hilbert
    constants on G(m, 2m) for m = 2, 3, 4, 8 are max B_r/B₁ = 2 − 2^{1−r} (1, 1.5, 1.75, 1.875, …). So in Hilbert
    space B_m = mB₁ never happens and the uniform gap is large. The lemma's equality case is therefore never met in
    Hilbert space; the lemma only claims equality ⇒ cube, so this is consistent.
- Read: ATG's change of class (the proof of Nov24 Lemma 11.3 uses only the quadrilateral inequality (4.5), its
  equality case, and an ultralimit). ATG's version ends with "the forced cube contradicts uniform exclusion already
  along the sequence": the limit array contains an exact cube among finitely many image points, so for large n the
  modular spaces contain δ-approximate cubes after rescaling, against Prop 5.7's uniform exclusion at every scale.
  That argument needs no closure of the modular class under ultralimits, which is the right way round. The cube
  has ℓ = k + 1 < m vertices' worth of coordinate pairs, as the lemma requires (b a power of two above k + 1).
  The rest of §§9–15 uses k only through Θ_k constants (p/P ∈ [1/(128k), 1/(64k)], E = kpT, Cor 8.5's O_k(1)),
  all fixed before h → ∞. No gap.
- What this does not cover: the existence of the flat itself still rests on the whole contradiction of §§9–15 at
  general k, which has one reader above the plane. This round only confirms that the dimension enters where the
  paper says and nowhere silently.
- *My errors:* none; the tree test's worst ratio is 1.000, so random tree maps are a weak test of the upper bound
  (the ℓ¹ control and the sharp Hilbert constants are the informative checks).
Script: `tools/atg_port_grassmann.py`. PASS.

## Round 109 — Queue item 0, continued: ATG Thm 12.1 (distance changes forced by probes) at general k

The second place where the missing (k + 1)-flat enters the induction is Thm 12.1: its proof takes common
coordinates z_b ∈ R^k on paths and chains from Nov24 Lemma 9.5, which needs extension to complete geodesic CAT(0)
spaces and exclusion of a unit (k + 1)-cube even in a pointed limit (both from Prop 5.7, since rescaling preserves
modularity). The rest of the proof is a counting argument, checked here at general k.
- *Checked* (`tools/atg_121_probes.py`, 10 checks):
  - ‖Mα + u‖ − M = ⟨u, α⟩ + O(1/M), with error at most |u|²/(2M).
  - The squared length of a displacement is the sum of its squared positive components on the 2k signed axes, so
    its length is at most |v| + √(2k)η.
  - The mean data distance is at most η + N(T₀ + √(2k)η) when Σv_i² < nNT₀² (Cauchy–Schwarz, 300 random arrays),
    and with N = 18(1/t − 1) + 1, T₀ = t², η = T₀/(100k) this is about 18t < 1 for every k. The extracted text of this
    line read "η + N(T₀ + 2kη)" with a stray √ that looked like it belonged to N; I read printed page 56 from the
    PDF image, and it is N(T₀ + √(2k)η), as Cauchy–Schwarz gives.
  - The two small-s cases of the excess (s < t⁸ and s ≥ t⁸).
  - At least T₀²nN/(4k) tiles are marked; a chain of H₀ = ⌈32k/T₀⌉ marked tiles with no component halved would
    project at least H₀(T₀/(4√k) − η) > 1 + η.
  - The Bregman divergence of u ↦ (u − M)₊² dominates the squared change of (u − M)₊; one halved coordinate gives
    (s/2)D_f ≥ W^{−4}/(32knN).
  - That decrease beats twice the probe's padding t^{p₀}/n, and the core padding (1 + 2k)Nt^{p₀} ≤ 1, for all W
    beyond a threshold: W* ≈ 6000 for p₀ = 1.01 and W* ≈ 210 for p₀ = 1.2, growing slowly with k. That is the paper's
    "W sufficiently large". Control: p₀ = 1 would let the padding win.
- Read: the selection of probes by the sampler property (at most 4kH₀δC_W nN + o(n) unused marks, chosen below
  T₀²nN/(8k)); the requirement that all but o(n) chains admit the coordinate description (distinct starting
  centers). No gap. With round 108 this covers both places where cube exclusion enters §§9–15 directly; the other
  uses of k are Θ_k constants fixed before h → ∞.
- *My errors:* the first threshold test used W ≤ 100, far below the true threshold for p₀ = 1.01 (≈ 6000), and
  failed; replaced by computing the threshold and checking beyond it.
Script: `tools/atg_121_probes.py`. PASS.

**Correction to rounds 108–109 (overlap with Dec 14 work).** I did not grep `../HUNT.md` before these two rounds, as
the working rules say. HUNT round 26 and the T0 node had already enumerated G(2, 4) and G(3, 6), checked
B_{r+s} ≤ B_r + B_s on random maps into R⁵ and trees with an ℓ¹ control, and noted that Grassmann distance is not a
squared Euclidean distance. HUNT round 27 had checked that ATG's proof of Thm 12.1 uses only the three stated
properties of Nov24 Lemma 9.5, and the six-point motif inequality (J = 31/16, ATG §10.2) was scripted there too
(the Dec 14 review's `../tools/motif_cat0_check.py`, at the repo root). So round 108 is a second pass of the Grassmannian step and round 109 a second pass of
Thm 12.1's coordinate step. What is new in them: the sharp Hilbert constants 2 − 2^{1−r} on G(m, 2m) for m up to 8,
the counting inequalities of Thm 12.1 written out at general k with the actual W thresholds, and the PDF reading of
the mean-data-distance bound. Those earlier rounds were framed around the plane; their arguments are k-general, which
these two rounds confirm. The verdict (no gap) is unchanged.

## Round 110 — BSD Ch. 5: Prop 5.16 (Moreau envelope) and the proof of Thm 5.18 (variational criterion)

Ch. 5 had no round before this one. Thm 5.18 is how the BSD paper turns a family of points indexed by positive
definite forms into upper and lower bounds on the displacement of the main return.
- *Checked* (`tools/bsd_518_variational.py`, 16 checks):
  - Prop 5.16 in Hilbert space with exact proximal maps (soft thresholding and block soft thresholding, 500 convex
    J ≥ 0): the excess at a competitor is at least d(z, w)²/(2τ), H is convex, √(2τH) is 1-Lipschitz, and the
    minimizing map contracts. Control: a double-well J breaks the excess bound, so convexity of J is used.
  - The projection argument: τH(u) = τJ(w) + d²/2, the two variance inequalities at z = Πw and J(Πw) ≤ J(w) give
    D(u) − D(w) ≥ (d − e)²/2; |D(w′) − D(w)| ≤ √(2D(u))δ + δ²/2; −e²/2 + dq ≤ q²/2 + (d² − e²)/2.
  - The matrix step, with d² = ½Σ log²(generalized eigenvalues): two forms with the same first column are cleared by
    one change of basis and then diagonalized together, so they lie on a log-affine diagonal line with the first
    entry fixed; that line is a geodesic and the distance is congruence invariant; with blocks RI and the
    complementary coordinates divided by √R the distance between forms with different first columns tends to 0.
    So the envelope's standard part depends only on the first entry, as the paper says.
  - The combined test on y² = x³ + 3x + 7 over F₁₀₀₉ (k = 1, 2, 3): the chord formula; the function with divisor
    2k[−S] + [2kS] − (2k + 1)[O] (built by Miller's algorithm) lies in L((2k + 1)[O]) = span(Xⁱ, i ≤ k; XⁱY, i < k),
    vanishes at −S and its one remaining zero is 2kS; and (X(R + S) − X(2b))^k times it lies in the same space as a
    function of R. So the combined test is a quotient of polynomials of degree ≤ k in A with at most one Y(R), as
    claimed. The exclusions R ≠ −S, 2kS come from B ≠ 0 and (4k + 1)B ≠ 0 modulo grid torsion.
  - The leakage count: for W_j = V + AV + … + A^jV the increments are nonincreasing from j = 1, so each is at most
    the cut leakage of A (200 random cases over F₇).
- Read: the upper bound via contraction under Π; the pulse estimate surviving projection; removing the auxiliary
  direction (zero leakage of fixed Weierstrass data at Z from the torsion depth estimates; the ring localization
  that turns spectral identities into operator identities); the limits ξ → 0 then k → ∞; competitors at g through
  [34, §7.3]. No gap.
- *My errors:* the first Prop 5.16 test used a numerical minimizer of a nonsmooth J, too inexact for the 10^{−5}
  tolerance, and failed; replaced by exact proximal maps.
Script: `tools/bsd_518_variational.py`. PASS.

## Round 111 — BSD §5.4.1: Prop 5.20 (height and projection after insertion) and the scalar reduction behind (4.4)

- *Checked* (`tools/bsd_520_insertion.py`, 7 checks):
  - The pencil sequence 0 → V₋ → O ⊕ O → V₊ → 0 with maps (−c, a) and (a, c): for commuting a = f(T), c = g(T) with
    gcd(f, g) = 1 (the Bézout relation of §3.3.1) and a invertible, the plus cut aV + cV and the minus cut
    {v : cv, av ∈ V} have lengths adding to 2ℓ(V), and half their difference is the leakage ℓ(V + a⁻¹cV) − ℓ(V)
    (334 cases over F₁₁). Control: with a common factor the lengths need not add up, so the Bézout coefficients
    are what the construction uses.
  - Height bookkeeping: the expected increment (b/2s)[(ℓ + ε) − (ℓ − ε)] = (b/s)ε, and (b/s)·2η_h hC[e_i] ≤ hC[e_i]
    since s ≥ R and b = R/(2η_h); the midpoint error O(W^{−0.001}) from √(2D) = O(W^{0.979}) and displacement
    O(W^{−0.98}).
  - The law identity 2∫_K^∞ E[(T − t)₊ + (−T − t)₊]dt = E(|T| − K)₊², and T² ≤ 4(|T| − K)₊² on |T| > 2K.
  - The scalar reduction: lowering log C[l] by y costs squared distance at least y²/2 (Jensen and |l′Sl| ≤ |S|_F),
    attained by S = −y ll′; with x the drop in log v, x² + y²/2 = z²/3 + (3/2)(x − z/3)² for z = x + y, so the
    minimum is z²/3 and the penalty is z²/(6τ), the h_τ of Thm 5.18.
- Read: separation of the anchor lattice (change at most thickness·(2 log rd(K) + log 6)/s), integrality of the
  inverse column on the kernel through the two enlargements at 2 and 3, the four follow-up comparisons, the sign
  patterns (all-positive ≤ 2^{r_alg} × mean by nonnegativity), projection to the returns, the unsheared laws.
  No gap.
- *My errors:* none in the checks; a leftover placeholder line was removed before committing.
Script: `tools/bsd_520_insertion.py`. PASS.

## Round 112 — BSD Prop 5.21 (choice of the insertion data), §§5.4.2.1–5.4.2.4

- *Checked* (`tools/bsd_521_stage.py`, 7 checks):
  - The adjunction e(x, t)e(y, jπt) = e(x + jVy, t) with V the dual of π, in the model E[n] = (Z/n)² with the
    determinant pairing (V = adjugate, πV = deg π): it is the dual Frobenius that acts on the spectral coordinate.
  - j = nearest integer to θB√u with B√u = √(d_h/(Q₀d_v)) gives j²q d_v/d_h ≤ (|θ| + 1/(B√u))² q/Q₀ = O(1), so the
    second normalized degree is O(η_h).
  - Advancing the clock: the affine-invariant midpoint of the two sheared row forms [[h + vθ², ±vθ], [±vθ, v]] with
    vθ² = h(e^{2δ} − 1) is their arithmetic mean times e^{−δ}, namely diag(he^δ, ve^{−δ}) (1000 cases).
  - Decreasing the marker by rank-one steps: unit-diagonal matrices with off-diagonal ±√(1 − d²) have product d²I and
    geometric midpoint dI; after congruence by diag(1, d^{−1/2}) the endpoints keep the old entry and the midpoint is
    diag(d, 1).
  - The lift matrix: a rotation of the live space (determinant fixed in a spare direction) turns a₀ = C^{1/2} into a
    with aa^⊤ = C and a^⊤ι = ι√C_active; the pulled columns a^⊤κι with κ = K*e^{−s₀/2} are K*ι√(e^{−s₀}C_active).
    The extracted text of Def 5.22 lost the square root ("target K*ιZ"); the PDF (printed page 345) has K*ι√Z, which
    is what (5.7) needs.
  - The choice of prefix: T = O(W^{1.956}) and |t| + depth = O(W^{2.456}) ≤ W³; ⌊W^{0.0005}⌋ advances with error
    W^{−0.98} each move √T by O(W^{−0.9795}) and T by O(W^{−0.0015}); the penalty changes by W^{0.0005−0.5}; and
    W^{−0.98}·W^{0.978} = o(1) at the midpoint. Rounding to mesh 1/J = o(1/W) keeps C positive definite.
- Read: placing the horizontal markers (label change as a marker permutation), the two orders of shear and
  insertion and the splitting of the high gate through Lemma 3.24, the biextension coherence for the M-th power
  trivialization, the cost at the center (D = O(W^{0.978}) before squaring), the exceptional frames (orthogonal
  idempotents, g-negligible rank), the potential on prefixes and its monotonicity through Prop 5.14 Part 5, the
  initial flags and the horizontal and vertical leakage. No gap.
- *My errors:* none.
Script: `tools/bsd_521_stage.py`. PASS.

## Round 113 — BSD §5.1.1: Lemma 5.3 (mass of the common quotients) and its prime-number input

- *Checked* (`tools/bsd_53_prime_mass.py`, 6 checks):
  - The lens integral ∫_{PI} s⁻¹ d log s = (e^r − 1)/(Pb), and the ratio of lens to bridge length
    (1 + t/(Pw))(1 − w/t)⁻¹(e^r − 1)/r = 1 + O(ε) with ε = r/R′ + w/t + t/(Nw) + N^{−2/5}/r (worst |ratio − 1|/ε = 0.91
    over 2000 parameter sets).
  - The prime sum over s/b < q < s/u equals (s/u)(1 − e^{−r}) + O(N^{0.6}) on actual primes (sieve to 2·10⁷), and
    weighting by 1/s turns it into the constant r/u up to 1 + O(r + N^{−2/5}/r) across the band. That is the
    cancellation that converts horizontal length into ordinary length.
- *Dependency made explicit.* The proof cites [36, Lemma 3.20]: Σ_{p≤x} log p = x + O(x^{3/5}). An O(x^{3/5}) error
  for Chebyshev's θ is not known unconditionally (it would exclude zeta zeros with real part above 3/5). RH Lemma 3.20
  takes it from the ERH paper of the Dec 12 family ([ERH, Thm 1.1], with a Lean proof cited; Sutherland's build of
  the ERH family passed, per the Dec 18 check-up). So this step of the BSD paper rests on ERH for ζ itself. On real
  primes |θ(x) − x|/x^{0.6} stays below 0.7 up to 2·10⁷, which is only a consistency check. Ch. 7 uses the weaker
  O(x^{2/3}) (L21576), which follows.
- Read: the boundary strips (at most 2ltr of ordinary length), the subdivision into pieces of log length ≤ r with
  fixed contributing primes, the omission of at most N^{1/2} crossings. No gap.
- *My errors:* none.
Script: `tools/bsd_53_prime_mass.py`. PASS.

## Round 114 — BSD Prop 5.14 (minimization of the cost of a lift), parts (1)–(3)

Prop 5.14 is the tool rounds 111–112 lean on: when D is nearly constant along a motion, the midpoint gap forces Π
to preserve distances.
- *Checked* (`tools/bsd_514_lift_cost.py`, 7 checks), in Hilbert-space models where D is the Moreau envelope of a
  convex, nonnegative, positively 1-homogeneous g (weighted ℓ¹, Euclidean norm, one-sided linear; exact proximal
  maps; 60000 random pairs):
  - (1) D(x) = (|x|² − |Πx|²)/2 ≥ d(x, Πx)²/2 (this is the Euler identity ⟨x − Πx, Πx⟩ = g(Πx)), and the objective at
    any competitor is at least D(x) + d(Z, Πx)²/2.
  - (2) Π contracts. (3) D is convex, √(2D) is 1-Lipschitz, and the convexity gap at the midpoint is at least
    (d(x, y) − d(Πx, Πy))²/8 + d(Πm, mid(Πx, Πy))²/2 (minimum slack −2·10^{−15}, i.e. exact up to rounding).
  - The consequence used in §5.4: a midpoint gap ε forces |d(x, y) − d(Πx, Πy)| ≤ √(8ε).
  - Control: for the 2-homogeneous g(z) = c|z|² the identity in (1) fails. So (1) depends on the scaled height being
    positively 1-homogeneous in the scores, which it is (degrees integrate the scores linearly); that is the
    structural fact behind the formula.
- Read: (4) cheap automorphisms preserve affordability and D; (5) D at a pool minimizer is at most the mean of D on
  the inputs; (6) agreement with the remote return. These are statements about the paper's own categories and were
  read, not modelled. No gap.
- *My errors:* none.
Script: `tools/bsd_514_lift_cost.py`. PASS.

## Round 115 — RH §§6.10–6.11: the arithmetic inputs of the diagonal rank bound, on y² = x³ + 17

§§6.4–6.20 of the RH paper were on the not-checked list. This round takes the part of §§6.10–6.11 that is ordinary
arithmetic of points: the sequences P_i = Q + inV with nV → V at every place, which supply (6.32) and (6.40), and the
contact bookkeeping of the interpolation at one prime.
- *Checked* (`tools/rh_611_point_sequences.py`, 7 checks, exact rational arithmetic on the rank-2 curve
  y² = x³ + 17 with P₁ = (−2, 3), P₂ = (−1, 4)):
  - Canonical heights by Tate's limit (half-x normalization, as RH §6.6 uses): ĥ(2P) = 4ĥ(P), ĥ(3P) = 9ĥ(P), the
    parallelogram law (residuals ≤ 4·10^{−4} at depth 7), and |ĥ(P + R) − ĥ(P) − ĥ(R)| ≤ 2√(ĥ(P)ĥ(R)), which is the
    paper's "adding a fixed point gives height H + O(√H + 1)".
  - For P − Q = nV with x(nV) bounded at infinity, the finite contacts ½ log den x(nV) carry the height up to O(1) and
    the archimedean term stays bounded (27 values of n up to 39). That is why omitting a fixed finite set of places
    leaves (6.32) and (6.40) intact along the paper's sequences, whose limits at each fixed place are nonzero.
  - Formal multiplication by k with p ∤ k keeps the p-adic contact depth: v_p(den x(kW)) = v_p(den x(W)) for W in
    the formal group (p = 5, 7, 11, 13). Control: k = p raises it. So the pairwise contact depths among Q, P₁, …,
    P_{m₀} all equal L at a place above a prime p > m₀, as the interpolation needs.
  - The parameter choices 0 < e < C/3 with N(s − e) > cA + C, and m₀e > d₀.
- Read: Lemma 6.74's proof (filtration by depth, the excess-intersection inequality (6.34)–(6.35), the slope
  polygon), the finite set of centres (6.39) and the estimate (6.41)–(6.42), the compactness argument in the product
  of local groups (thinning so that index differences tend to infinity). No gap.
- *My errors:* the first height test used a 10^{−6} tolerance, below the accuracy of Tate's limit at depth 7
  (about 4·10^{−4}); the tolerance now matches the method.
Script: `tools/rh_611_point_sequences.py`. PASS.

## Round 116 — RH Def 6.61 / Lemma 6.62: the jet flag and its one gap

- *Checked* (`tools/rh_662_jet_flag.py`, 3 checks): over F₁₀₀₉ on five curves, I Taylor-expanded the basis xⁱ, xⁱy of
  L(n[O]) at R in the local parameter x − x(R) (Hensel-lifting y) and read off the realized vanishing orders by row
  reduction. When nR = O they are 0, …, n − 2, n (46 cases: points of order ≤ 15, n = order and twice the order);
  otherwise exactly 0, …, n − 1 (400 cases). This is Def 6.61's convention (the steps at n − 1 and n coincide, so the
  order-n coefficient replaces the order-(n − 1) one), and it matches Riemann–Roch: dim L(n[O] − j[R]) = n − j for
  j < n, and at j = n the space is nonzero exactly when nR = O.
- Read: Zhang's metric on Θ (doubling contracts log ratios by 1/4, so the iteration converges and the metric is
  Galois invariant); the regular representation of the Heisenberg-type lift and the character spaces used for bases
  at exceptional places; (6.18)'s shape nĥ(R) + C j log(en/j). The archimedean row bound itself was not modelled.
  No gap.
- *My errors:* the first run sampled points at random and found only 4 with nR = O, below the threshold I had set,
  so it reported FAIL with every case correct; replaced by all points of small order on five curves.
Script: `tools/rh_662_jet_flag.py`. PASS.

## Round 117 — RH §§6.4–6.5: the sharpness calculus (Lemma 6.55, Thm 6.58) and the slope transform in (6.15)

- *Checked* (`tools/rh_658_sharp_isogenies.py`, 5 checks), with Z_p-lattices (integer Smith normal form) and filtered
  vector spaces over F₂:
  - An inclusion U ⊆ V is sharp with depths [α, β] iff p^βV ⊆ U ⊆ p^αV, iff the elementary divisors lie in [α, β];
    the cokernel of U + p^βV has the full loss Σe_i exactly when p^βV ⊆ U (400 random lattices, p = 2, 3, 5).
  - Depths add under tensor product (elementary divisors e_i + e′_j) and the depth bounds add under composition, with
    losses adding; |ker(gf)| ≤ |ker f| + |ker g| on every interval, so equality with the total loss forces each factor
    to be sharp, as the proof of Lemma 6.55 says.
  - (6.15)'s slope transform: max over subspaces Y of d(Y) + w dim Y equals Σ(s_i + w)₊ for a filtered space with
    weights s_i (all subspaces of F₂⁴ and F₂⁵).
- Read: the affine dependence of the degree on the width (loss additive and nonnegative, hence linear; the pole affine
  and nonnegative on the line, hence constant); the two-prime integrality test; Thm 6.56's limits with uniformly
  integrable slopes; the lower bound (6.13) and (6.16) for the degree of the saturated kernel. No gap.
- *My errors:* my first Smith normal form scaled rows by the pivot, which changes the elementary divisors, and every
  lattice check failed; replaced by a unimodular SNF. A vacuous check(True) line was removed.
Script: `tools/rh_658_sharp_isogenies.py`. PASS.

## Round 118 — RH Thm 6.66 (local evaluations): the four-lattice inequality and why one sector is needed

Rounds 7 and 23 had checked the DVR case of Thm 6.66 (tail counts, the initial derivative (6.23)). This round takes
the two parts they did not: the second-moment inequality (6.25) that forces equality in (6.24), and the reason the
theorem passes from ordinary length to evaluations.
- *Checked* (`tools/rh_666_evaluations.py`, 5 checks):
  - (6.25) D(A₁, A₃) + D(A₂, A₄) ≤ Σ D(A_i, A_{i+1}) for Z_p-lattices, with D the sum of squared signed p-adic
    elementary divisors of the relative position (the squared distance in an apartment of the Bruhat–Tits building),
    3000 random quadruples (p = 2, 3; ranks 2–4), never violated. Control: the ℓ¹-type (Σ|e_i|)² violates it, so the
    second moment is the functional for which the short-diagonal inequality holds.
  - The flag identity in its proof: Σ D(F_i, F_{i+1}) − D(F₁, F₃) − D(F₂, F₄) = |U|² + |V|² − 2Σ⟨F_i, F_{i+1}⟩ =
    D(U, V) ≥ 0 for U = F₁ + F₃, V = F₂ + F₄.
  - At one place (an evaluation) h_{XY} = h_X h_Y and the displacement law of a tensor product is the convolution of
    the factors' laws. Control: ordinary length over a split prime, the average of two places, breaks both. That is
    exactly why Thm 6.66 builds a space of evaluations (extreme states) whose barycentre is ordinary length, and why
    each evaluation selects a single sector.
- Read: the sorting-network proof of superadditivity of the flag pairing; the passage from lattices to flags on the
  mesh 1/n with calls converging to (6.22); extremality forcing Δ = L′_Y − h_Y(0)L = 0. No gap.
- *My errors:* none.
Script: `tools/rh_666_evaluations.py`. PASS.

## Round 119 — RH §§6.8 and 6.20: Lemma 6.69 (completion from large widths), the cost rule (6.74), Lemma 6.112 and Example 6.113

- *Checked* (`tools/rh_6112_subspaces.py`, 6 checks):
  - (6.74) f(U) + f(Y) ≥ f(U ∩ A⁻¹Y) + f(Y + AU) for Arakelov costs (log covolume of saturated sublattices of Zⁿ),
    with A the identity (plain submodularity) or a coordinate projection (599 cases). The "control" in the script only
    illustrates that an expanding arrow scales an unsaturated image; it is not a test that (6.74) fails, and I record
    it as weak.
  - Lemma 6.112: for an integer matrix of rank k the image of (Z/p^D)ⁿ has length kD − Σ min(v_p(d_i), D) with
    Σ v_p(d_i) ≤ v_p(any nonzero k-minor), so the deficiency is bounded independently of D and length/D tends to the
    generic rank, which is the proof's mechanism.
  - Example 6.113 over F₇: with separate auxiliary variables, the intersection of the two projected solution spaces is
    the projection of the joint system (300 systems, by dimension count).
  - Lemma 6.69: the degree bounds 2e(w + a) − e(w + 2a) ≤ d(V) − wρ ≤ e(w + a) after subtracting wρ (exact algebra), and
    the model V(w, a) = ker(q^a, −p^a) = {(p^a z, q^a z)}: the first projection carries the kernel lengths of p^a at p,
    the second is a local isomorphism there.
- Read: the rest of Lemma 6.69 (radices at other primes act by local isomorphisms above a threshold; l_p(Ns) ≤ N l_p(s)
  and l_p(Ns) ≥ ρM_B(Ns − hP)₊ give l_p(s) = ρM_B s; the two-prime test for integrality; the period condition with
  h′ < h); the rest of Lemma 6.112 (age prefixes and grades). No gap.
- *My errors:* a "selection" arrow in the first version was the identity by construction (a probability-zero branch),
  so it was removed; the control's wording was made accurate.
Script: `tools/rh_6112_subspaces.py`. PASS.

## Round 120 — BSD §7.8 (proof of the rank inequality, Prop 3.1): the explicit numbers in (7.20)–(7.28)

Queue item 4 (BSD row and column estimates) had its deduction checked (round 10) and Lemma 7.13's leading term
(round 17), but not §7.8 itself. This round checks every explicit quantity in §7.8.
- *Checked* (`tools/bsd_78_rank_inequality.py`, 9 checks):
  - The insertion jitter (2v + 1)/n − 1 has mean 0 and second moment exactly (1 − n^{−2})/3 (standard part 1/3), so
    the mixed term in (7.21) vanishes as the paper says.
  - Displacement caps: 8C₀ᵢ ≤ 16Re^{0.05} ≈ 16.8R < B/4 = 2500R.
  - The clipping error τᵢ² ≤ e^{0.05}E[Z²1{|Z| > Re^{−0.025}}], Z ~ N(0, 2), R = L^{1/200}: log τ²/log L decreases
    without bound (0.028, 0.005, −0.004, −0.046 at L = 10^{10}, 10^{40}, 10^{100}, 10^{200}), so max τᵢ = O_A(L^{−A}).
    The decay only sets in for very large L, which is consistent with the paper taking L → ∞ last.
  - The error orders in (7.25): B²N²L^{1/20}/(αL) = 10⁸L^{−81/100} and B²/N = 10⁸L^{−1/200}, exactly the O(L^{−81/100})
    and O(L^{−1/200}) stated.
  - The label bound |numerator of aᵢ| ≤ C + η(C/η) + Cj/K ≤ 3C₀ᵢ, hence 0 ≤ mᵢ = Dᵢ − aᵢ ≤ 2Dᵢ (20000 random cases).
  - The interpolation identity w₊x² + w₋y² − w₊w₋(x − y)² = (w₊x + w₋y)².
  - The cancellation at the supersingular prime: on y² = x³ + 1 at P = 5, 11, 17, 23 (P ≡ 2 mod 3), a_P = 0 by point
    count, and the normalized Hecke coefficients satisfy λ(P^{k+2}) = −λ(P^k), which I read as the paper's
    U(s/P²) = −U(s) from (2.1). Control: at the ordinary prime 7 (a₇ = −4) the relation fails, so the trace-zero choice
    of P is what makes the two sides cancel.
- Read: one array for both estimates (S fixed before P; master level a power of two, auxiliary order with prime
  factors 5 and 7), the gains (7.22) and their finiteness, the sum (7.23)–(7.24) giving (3.1) with the f-masses 2 and
  2/P, the bin construction for Prop 7.51 with zero tolerance. §7.8.4 (from a common quotient to a prime coefficient)
  was read only to its start. No gap.
- *My errors:* none in the checks; the interpretation of (2.1) as the Hecke relation at a trace-zero prime is mine
  and is stated as such.
Script: `tools/bsd_78_rank_inequality.py`. PASS.

## Round 121 — BSD §§7.8.4–7.8.5: from a common quotient to a prime coefficient, the column bound, and r_alg ≤ r_an

- *Checked* (`tools/bsd_784_column_bound.py`, 10 checks):
  - Def 7.54 and Example 7.55: M(u, v) = ∫₀^v min(u, z)dz = (v² − (v − u)₊²)/2, M(u, v) + M(v, u) = uv, M(2, 3) = 4,
    M(3, 2) = 2; the offset average over v uniform on [0, 2D′] equals M(m, m′)/(2D′).
  - (7.29): gg′E[mm′/(DD′)] = gg′ + E(YY′) when m/D = 1 + Y/g − (centred layer) with independent layers, so the
    common jitter's covariance stays in the second term (Monte Carlo).
  - The lost direction at a first power: M(m_low, m_high)/(D_low D_high) ≤ 2D_high/D_low = 2p^{−1/2}; Σ_pΣ_{k≥3}
    (log p)p^{−k/2} converges (2.475 to 2·10⁶); Σ_{p≤e^L}(log p)/p = L + O(1) on real primes, giving the O(α) conflict
    loss; log p ≥ 2 log P − L > L makes the partner unique at first powers joining the intervals.
  - J₀/h² = O(L^{−7/8}) (with h ≫ L^{−3/200}) and B²α = O(L^{−9/100}), inside the stated O(L^{−2/25}).
  - The final deduction: 2Σ_{j=1}^N h_j = N + 5 for h_j = (j + 2)/N; A_λ = λ(e^{2/λ} − 1)/2 ≥ 1 tends to 1; and
    2r e^{−r/λ} ≤ ((N + 5)/N)(rA_λ + Q) for all large N and λ forces r ≤ Q, which tends to r_an. This is the paper's
    "lower bound 2r_alg − r_alg = r_alg", so r_alg ≤ r_an.
- Read: the priority rule for partners (active partner at s/p first, conflict probability ≤ 3hα), the discarded
  squares on the translated interval O((e^{L/2} + L)/(LP²)) and O(1/P) for squares joining I′ and I, H and V as
  h∫g e^{∓x/2}, and lim L = hN W_j. With rounds 10, 17 and 120 this gives one C pass of §7.8, the endgame of the
  "points ⇒ vanishing" direction. No gap.
- *My errors:* none.
Script: `tools/bsd_784_column_bound.py`. PASS.

## Round 122 — BSD Ch. 8: the determinant side of Theorem 8.21 (§8.1 setup, §8.14, (8.6))

- *Grep first:* no earlier pass on BSD Ch. 8 in ROUNDS or HUNT (earlier "Ch. 8" rounds 28, 53, 70 are RH Ch. 8).
- *Checked* (`tools/bsd_8_determinant_law.py`, 19 checks) on F(D) = [u₁⋯uₙ] det(I + diag(u)D)^r:
  - The germ: det_C(I + diag(u)D_C) = (Σ_S u^S Moore(D_S))², so "the fourth root of the real determinant on
    quaternionic columns" is the multilinear sum of Moore principal minors near the identity. F computed by subset
    convolution agrees with the sum over r-colourings Σ_c Π_blocks det D_block (complex and quaternionic).
  - F(diag(k/r)) = Π kᵢ and, on two vertices, k₁k₂ − r|D₁₂|² = r²D₁₁D₂₂ − r|D₁₂|², matching the chapter's opening
    example and §8.14. Scaling an index by s gives s²; F is affine in each kᵢ = rDᵢᵢ with slope F₋ᵢ, the upper end of
    the secant range in Theorem 8.21(ii).
  - (8.46) F(D[x, t]) = tF(D) − ∂_[x]F(D) at every probe width, with complex and quaternionic columns, r = 1, 2, 3.
  - On the PSD cone F ≥ 0 and is Loewner-monotone, and ∂_[x]F ≥ 0 is nondecreasing in D. Reason (mine): for integer r
    each colouring term is det(D ∘ E_c) with E_c a 0/1 block pattern, which is PSD, and mixed discriminants are
    monotone. So the polynomial has every monotonicity that (ii) asserts for V. ∂_[x]F/F₋S is unchanged when the block
    off S = supp x is scaled down, consistent with (8.4)'s R ≪ V₋S.
  - (8.45) holds with equality for F, and V₋ₓ(T)/(Tk_y) ∈ [0, 1] on the PSD cone. The matrix splittings in steps 1 and
    2 of §8.14 are exact (D − [q] isolates j with diagonal δ; [[A, c], [c*, u]] is a split matrix plus two-index
    rank-one forms).
  - (8.48) F_rep = r! u^r F(D − [p]/u), both elimination identities in its proof (random T, v), (r!)ⁿ det(A)^r for
    r-fold repetition, and the augmented volume 0 at probe width b = r p*A⁻¹p.
  - (8.6), the block limit: with lower block I/r + U(C₀ − I)U* the m → ∞ limit is det(C₀)^r F(D − BC₀⁻¹B*), complex
    with one block (r = 1 exact at every m; r = 2, 3 by extrapolation in 1/m) and quaternionic with two blocks (r = 2,
    extrapolated value equal to 10 digits). The compressed lower block is C₀ − (1 − 1/r)I. Control: lower diagonal 1
    in place of 1/r makes the value explode (26770 against 0.23).
  - Example 8.1, the Haar and circle-normalizer covariances I₄/4, the spreading profile (b + 4⟨γ, q⟩)1_I/L (nonnegative
    for b ≥ 8|q|, mixed degree q), the projection (z − izi − jzj − (ij)z(ij))/4 = Re z, and the 8C/m arithmetic.
- *Read:* §8.14's propagation argument. h = V − F ≥ 0 because g = −Δh ≥ 0 (induction gives slope of V ≤ F₋ₓ) and
  h → 0 as kₓ → ∞ ((8.3) plus (8.46)). (8.47) needs h = 0 on D₋ₓ[q₋ₓ, t], which has the current size; steps 1–3 supply
  it (index with one neighbour → split; two-index segments → the probe has one neighbour; general segment → large
  probe width t, uniform on compact sets). The Grönwall step g′ ≤ Cg with g(0) = 0 gives g ≡ 0. In size two (8.45)
  replaces (8.47). The logic closes. Not read: §§8.2–8.13 (the volume side: flags, graph rules, tensor limits,
  elimination at one vertex, masks) and §§8.15–8.16 (background, uniform estimates).
- What this shows: the determinant law, its block limit and the variation identities that §8.14 uses are mutually
  consistent and exactly true for the polynomial, so §8.14 only has to transport equality from split matrices. It
  does not check the volume-side inequalities (8.32), (8.45) for V, or (8.3).
- *My errors:* a first version of the (8.4) check compared means of different random matrices across scalings
  (noise, plus a step size too small for ε = 10⁻⁴); replaced by a fixed matrix per trial. One unused junk line removed.
Script: `tools/bsd_8_determinant_law.py`. PASS.

## Round 123 — BSD Ch. 9: the correction C(q), the matrices A and Π, and the interval of a matched pair (§§9.1, 9.16–9.18)

- *Grep first:* no earlier pass on BSD Ch. 9 in ROUNDS or HUNT.
- *Checked* (`tools/bsd_9_pair_interval.py`, 10 checks):
  - (9.1): C(q)(x, y) = q(x)q(y) − r⁻¹|x*Qy|² is exactly the Ch. 8 two-variable volume at the Gram matrix divided
    by r (brute-force volume, r = 1, 2, 3). The extracted text drops the "−1" exponent's position; the volume fixes it.
  - Π = (3I + A⁻¹)⁻¹ = (1/55)[[13, 2], [2, 13]] in exact rationals, matching the printed rΠ; its off-diagonal 2r/55 is
    nonzero, which §10's choice λ = (2|q₁₂|√R)^{−1/2} needs.
  - Real quadratic forms on Hⁿ invariant under right unit quaternions: dimension 2n² − n (n = 1, 2, 3), the
    dimension of quaternionic Hermitian matrices. Restriction of scalars keeps the whole correction.
  - (9.49) and (9.10)–(9.11) with E₀ = (1, 0), P = (0, 1/2): blocks 10I, 2I, 4(S − I); X − (I − PP*)⁻¹ is the
    printed margin matrix and is positive for |θ| ≤ 1/4 and small Z; Woodbury, X₋ > I, rank ratio det(I + P*XP) = det S.
  - (9.50): D₀ = (4I − A)⁻¹ > 0, Schur complement of D₀ in D_pair is A. (9.56): the pairing (S − I) − (S − I)S⁻¹(S − I)
    = I − S⁻¹, and eliminating the first block of D* gives D_pair.
  - (9.53)/(9.55), using Ch. 8's volume: with the active block A + S⁻¹ and the probe row of 2. in §9.17, the volume
    of the repeated matrix plus probe is (r!)⁴ det(block)^r (t + r x*(S + A⁻¹)⁻¹x). So the capacity is zero exactly
    at the proposed centre and linear above it (point mass at the centre in the limit). (9.54): t ≤ −r|x|² gives
    zero volume; the centre is ≤ (15/55) r|x|².
  - (9.57)–(9.58): det(D_sub, no spread index) = det D₀ det(A + S⁻¹); det S det(A + S⁻¹) = det A det(S + A⁻¹);
    spread pivots in (0, 1]; 1 + s(pivot − 1) > 0.
  - (9.59): the θ-averaged ratio tends to det(I + ΠZ)^r as the density shrinks (errors 1e-5, 7e-7, 3e-8 at widths
    0.2, 0.05, 0.01); (9.60) q = rΠ; (9.61): second diagonal derivatives equal C(q)(x, y), x = y included.
  - E|λ − c| = 2E(λ − c)₊ − (Eλ − c) and E(λ − c)² ≤ r E|λ − c| for laws on [0, r].
- *Read:* the description of T and K (Def 9.38), the box property for block-diagonal Z, (9.52) and the C¹ argument
  (trace continuous plus lower semicontinuity of each diagonal value gives continuity), the slope-support argument and
  the concentration step. Not read: §§9.2–9.15 (auxiliary coordinates, covariance rule, recovery of degrees, the two
  realizations, prefix comparison) and §§9.19–9.23 (common interval, averaged variation, endpoint contribution).
- What this shows: every number in the pair construction (10I, 2I, 1/2, 4I − A, 3I, 13/55, 2/55) is consistent with
  the determinant law of Ch. 8, and the limit q → rΠ and the second variation C(q) follow from it as written.
- *My errors:* two leftover lines (a no-op "or True" condition and an unused permutation) removed before commit.
Script: `tools/bsd_9_pair_interval.py`. PASS.

## Round 124 — BSD Ch. 10: the rank bound r ≤ 2r_an (end of §10.25) and Lemma 10.80, spectral concentration (§10.30)

- *Grep first:* no earlier pass on BSD Ch. 10 in ROUNDS or HUNT.
- *Checked* (`tools/bsd_10_spectral.py`, 7 checks):
  - E_ε[(εᵀGε)²] = (tr G)² + 2‖G‖²_F − 2ΣG²ᵢᵢ by exact enumeration of signs. The −2ΣG²ᵢᵢ/m² term moves to the right
    as O(1/m) using the uniform diagonal second-moment bound, which is the direction the proof needs.
  - With cross moments diag(r, r, r/2) in the order 11, 22, 12 and β = 1/r: EX = 2r + 1; with E det Tᵢ = 0,
    E[det(T)B(g)]/m² = r² + r/2. I built a Gaussian label model with exactly these moments and evaluated by Isserlis
    (exact), and a non-Gaussian model by simulation (4.87, 5.06, 5.01 → 5 at r = 2; E[τX] = 10.22, 10.08, 10.00 → 10).
  - r(2r + 1) − (r² + r/2) = r² + 2r²/d with d = 4r, and the pointwise identity that turns E[τ² + 2‖G/m‖²_F] ≤
    r² + 2r²/d + O(1/m) into the lemma, given Eτ = r. A missing eigenvalue costs 2(r/d)² = 1/8, so P(rank < d) ≤ 8C/m.
  - Proves-too-much test: Example 10.79's sign matrices give E[τ² + 2‖G/m‖²] = 3r², above the bound r² + r/2, so
    (10.81) must fail for them (it does: the lemma's quantity stays 1.5 at r = 1 for every m). An isotropic model with
    rows in R^d and E yyᵀ = (r/d)I has the quantity of order 1/m (m × E ≈ 3 at m = 8, 32, 128).
  - §10.25's end: Σ|G(uⱼ, u_k)|² = r on a G-orthonormal list, and 2r ≥ βr² iff r ≤ 2r_an.
  - The exponential bound (1 − p)^⌊m/d⌋ from independent disjoint groups, and A_l ⪰ 0 with E tr(PA_l) = 0 forcing
    A_l P = 0 (kernel can only grow on passing to the active restriction).
- *Read:* the conditional-mean claim E(hᵢ | L₁…Lₙ) = E(hᵢ | Lᵢ) by k disjoint embeddings agreeing on row i
  (average of the Vⱼ is EV + O(k^{−1/2}) in L²), the term count in E[τX] (j = k ≠ i gives r(2r + 1), the rest
  O(1/m)), the passage to Gₘ by lower semicontinuity, and the construction of bases (for q ≥ 2 all groups span the same
  d-space by the rank bound; a right multiple of a coordinate vector still uses one real direction per row, so the span
  is D-stable; q = 1 by adjoining an independent second group). Not read: Prop 10.78's proof (§§10.26–10.28, middle
  cohomology of a line bundle on a surface), which is the input (10.81).
- *My errors:* none.
Script: `tools/bsd_10_spectral.py`. PASS.

## Round 125 — BSD Ch. 13: the numbers in Thm 13.6, the cone of Def 13.3, and the mixed square of §13.5

- *Grep first:* no earlier BSD Ch. 13 round (round 32 discussed which direction Ch. 13 can translate in; round 48
  did Ch. 12's quaternion split).
- *Checked* (`tools/bsd_13_cone_algebra.py`, 7 checks):
  - Example 13.5: a₁c₁(e − Lu)₊/H₁(ν) = (e − Lu)₊(νa₁ + c₁)/ν, so the widths enter the cone's rank density linearly.
  - (13.2) gives e < Hᵢ(ν) for every ν ≥ ν₋ (each Hᵢ increases in ν), with a factor 4 to spare, as Def 13.4 needs.
  - (13.4) is equivalent to H(ν₋; g, c + δ) > H(ν₋; a, c), and then the same inequality holds at every ν ≥ ν₋.
  - Thm 13.6(5): when gᵢ/h′ᵢ and δᵢ/cᵢ are at most .3/d, each factor nᵢ(gᵢ + h′ᵢ)(cᵢ + δᵢ)/(aᵢcᵢ) is at most
    (1 + .3/d)², so the product is at most e^0.6 ≈ 1.82 < 2 for every nᵢ ≥ 2 (worst sampled 1.69). Control: ratios 1
    allow values near 4.
  - Def 13.8: any Q with marker block A > A₀ dominates a grid width diag(A₀ + ε, −M) for large M (Schur).
  - §13.5: J = h(p + v/h)² adds hp², v²/h and pvᵀ; in coordinates (p, v/h), P + V − 2J = h[[3, −2], [−2, 3]] > 0
    and P + V − J > 0; the σ and θ steps of 5 match P = 5hp² and V = 5v²/h.
  - Def 13.20's defect inequalities d(g) ≤ d(gf) ≤ d(f) + d(g) in a toy model I chose: filtered real vector spaces,
    filtration-preserving maps, call C_u = Σ(λ + u)₊ (400 random triples, 286 with positive defect).
- *Read:* the paper's proof of the two defect inequalities (call inequality applied to ker(gf) → ker g and to
  U ⊕ ker g → V), the reading of a pencil row's defect as a second difference of the call, the reduction of the mixed
  step to a composite of pure rows, and the H¹-vanishing argument for O(P + V − 2J). Not read: §§13.3–13.4 (Thm 13.12
  change of center, Thm 13.18 conservation) and §§13.6–13.10.
- *My errors:* a leftover stub for a pencil-row check (it tested nothing) was removed before commit.
Script: `tools/bsd_13_cone_algebra.py`. PASS.

## Round 126 — Ш §§21.2–21.3 (equality of squared norms, orthogonality on disjoint blocks, Lemma 21.9) and §23.1 (slots and the matrix G)

- *Grep first:* §§21.1–21.5 and §23 were on the Not-checked list; only Lemma 21.12 had a round (92).
- *Checked* (`tools/sha_21_23_orthogonality.py`, 6 checks):
  - (21.6) as an identity, given that G preserves norms; the completed square behind
    0 ≥ tΣ w_C⟨λ_D, λ_C⟩ − ½t²‖λ_D‖² (with Σ w_C = 1), hence Σ w_C⟨λ_D, λ_C⟩ ≤ 0 as t ↓ 0; and the final
    polarization: ‖λ_{C+D}‖² ≤ ‖λ_C + λ_D‖² and ⟨λ_{C+D}, λ_C + λ_D⟩ ≥ ‖λ_C + λ_D‖² force λ_{C+D} = λ_C + λ_D.
  - Lemma 21.9 on a non-flat CAT(0) cone, the Euclidean cone over a circle of length 3π: the ray at angle 0 and the
    geodesic line through the apex at ±π/2 are orthogonal, and addition (twice the midpoint) embeds their product
    isometrically (error 3e-14). Control: a ray at 2π/3 is not orthogonal and the map is off by 1.08.
  - §23.1 against Thm 7.2's conventions: the slot of band (s, se^{0.1}) and thickness s has ρ = 0.1 (inside Thm 7.2's
    range [.09, .11]), µ = 0.1s and ν = s(1/s − 1/(se^{0.1})) = 1 − e^{−0.1}, as printed. The probe size k ≥ nsL²
    is at least 2⌊ns⌋ once L ≥ 2, which is Thm 7.2's J ≥ 2k.
  - The array θ^j·binom(j, i) in exact rationals: row j computes [X^{k−1}](θ(1 + X))^j f(X) with column i the
    coefficient of degree k − 1 − i; the diagonal entries are the units θ^i; multiplying f by (θ(1 + X))^a moves
    row j to row j + a (why the extra blocks are needed); G⁻¹ is the signed Pascal matrix times diag(θ^{−j}).
  - C₀ for the clipping condition exists and grows like √(2 log k*) (5.36, 5.95, 6.68 at k* = 200, 7200, 10⁶).
- *Read:* the dilation argument in §21.2 (equality in the triangle inequality gives G(tx) = tGx), Lemma 21.7's
  induction along the enumeration, the two twists of §21.3 (at q by tλ_D for the sign, then at p by D), the
  extension to generated cones and to J_A by density, Lemma 21.9's proof (projections, Pythagorean inequality,
  four-point estimate), Lemma 21.10 (independence from the slice inequality) and Def 23.2–23.3. No gap.
- *My errors:* none.
Script: `tools/sha_21_23_orthogonality.py`. PASS.

**Full rerun (20 Dec, finished 16:40 UTC).** `tools/*.py` as of round 121: 110 pass and 6 stop at once because they
are audits that take paper or Lean paths as arguments (hlcites, imports, lean_closure_audit, rh_honest_register_audit,
rh_import_use_audit, xref386); each was run with its arguments in its own round. The 7 scripts the rerun did not
include (rounds 120–126) pass separately. So 117 of 117 self-contained scripts pass.

## Round 127 — BSD Ch. 8 volume side (§§8.8–8.10): Lemma 8.43, Lemma 8.45, Prop 8.47 against the determinant law

- *Idea:* in the wave limit the energy of a profile is r|q|² ((8.2) with δ → 0) and the volume on the PSD cone is the
  polynomial F of (8.5). So every inequality of §§8.8–8.10 must hold for F there; a failure would make Thm 8.21
  inconsistent. This tests the volume side without modelling the arithmetic category.
- *Checked* (`tools/bsd_8_volume_side.py`, 4 checks):
  - (8.25): for one edge, ut − V_P(u, t) = r|q|² for every u, so the energy is r|q|², the leading term of (8.2).
  - (8.26) (Lemma 8.43) holds for F on random 2–4 vertex positive definite systems, r = 1, 2, 3, whenever both
    matrices involved are positive semidefinite; (8.27) is then Cauchy–Schwarz. Control: with the energy taken as
    |q|² instead of r|q|², (8.26) fails (27 and 42 violations in 300 at r = 2, 3). So the factor r_an in the energy is
    exactly what the comparison of widths needs.
  - (8.32) (Lemma 8.45) holds with equality for F, since both sides are affine in the widths.
  - Prop 8.47 and (8.37): R(D, x) = ∂_[x]F is a nonnegative Hermitian form on the PSD cone, √R is a seminorm,
    Lipschitz in xᵢ with constant √(rF₋ᵢ) (the paper's constant, with p² = r|q|²), and R is nondecreasing in the
    diagonal entries; (8.37) holds for λ = 0.1, 1, 5.
- *Read:* Lemma 8.42's projection bound (8.24) and its proof via (8.17)–(8.19), the derivation of (8.25) from
  [36, (10.45)], and the proof of Prop 8.47 from (8.26) and Lemma 8.45. No gap. Not modelled: (8.24) and (8.33),
  which involve the arithmetic category's slope measures directly.
- *My errors:* the first run tested (8.26) also outside the PSD cone, where Thm 8.21 does not say V = F, and reported
  FAIL there. Restricting to the cone, where (8.5) applies, all cases pass. (Outside the cone V and F may differ; the
  paper's §8.16 handles that region with V's own variation laws.)
Script: `tools/bsd_8_volume_side.py`. PASS.

## Round 128 — BSD §§10.26–10.27: the algebra inside the proof of Prop 10.78 (moment comparison)

- *Checked* (`tools/bsd_10_moment_comparison.py`, 6 checks):
  - Completing the square θ_B(t) + P(t, ny) = θ_B(t + nB⁻¹y) − θ_{n²B⁻¹}(y), so after translation the bundle has
    type θ_{−B⁻¹}(y) and (10.83)'s score s = g − vB⁻¹.
  - For B = D_N + T with T in a finite set: det B < 0 for large N, and tr(AB⁻¹) = η/N + O(N⁻²),
    tr(B′B⁻¹) = −η/N + O(N⁻²) for the two tests of (10.84) (N² × error ≤ 4 at N up to 10⁵).
  - The average of the squares of (1, ±b) is diag(1, b²); for p = (∓b, 1), perpendicular to the probe (1, ±b),
    D_N(p) = N(b² − 1), so the sign is fixed before N is taken large; A = bB′ + cD₁ with b = (1 − η)/(1 + η);
    B′ − A ⪰ 0 has trace 2η.
  - (10.85)'s penalty −K dist(C, G) = 2K|C ∩ G| − K|C| − K|G| is supermodular on random subspaces; the image ranks of
    Cⱼ ∩ Gⱼ in (Cⱼ/Cⱼ₋₁) ⊕ (Gⱼ/Gⱼ₋₁) telescope to r on random filtrations.
  - (10.88): with √n + √p ≤ √(2(n + p)) the net loss is at most sup_z(4η√U₀ z − 0.3Kz²) = (40/3)η²U₀/K, below the
    printed 14η²U₀/K.
- *Read:* the surjection H⁰(L(Z)|_Z) ↠ H¹(L) for positive directions and the injection into H¹(L|_Z) for negative
  ones (vanishing of H¹ by making the matrix definite), the crossing argument for the scalar composites, the modified
  filtration of §10.27 (largest maximizer by supermodularity, slopes in [−K, K] on interior grades), (10.86) and
  the kernel/cokernel estimates. No gap. The cohomological identification itself (rank −det B for an index-one line
  bundle on an abelian surface) is classical (Mumford's index theorem) and was not recomputed.
- *My errors:* none. (The "adjoin" part of the supermodularity check is the identity dist = |C| + |G| − 2|C ∩ G|
  written out, so it is arithmetic, not a test.)
Script: `tools/bsd_10_moment_comparison.py`. PASS.

## Round 129 — BSD §9.2: spreading, the critical lengths (9.8) and Lemma 9.12, with the kernel calculation run on Ch. 8's volume

- *Checked* (`tools/bsd_9_critical_lengths.py`, 4 checks):
  - (9.8): for 0 < r ≤ 1 and large n the lengths lᵢ(r, n) lie in (0, 1] and increase with r; their product tends to
    r^{r_an}; |lᵢ − (p_{s+1/n}/p_s)^{r_an}| = O(n⁻²); for r_an = 1 the product telescopes exactly to r (Example 9.10).
  - Lemma 9.12's formulas: adjoining a spread column v to the positive definite base multiplies the rank by r^{r_an}
    with r = 1 − v*Xv, and the covariance becomes X + Xvv*X/r (Sherman–Morrison; X is the anchor block of the inverse).
  - (9.9) at c = r: the spread entry is p_s and the Schur complement on the individual index is 0 for every s; and
    lᵢ(r, N) ≤ 1 + r_an(c − 1)/N when r ≤ c, so the length fits inside the actual width.
  - The kernel calculation itself, with the volume F of Ch. 8 at finite numbers of copies: expand the index into n
    copies (block I/r_an + (c − 1)[u]), evaluate the copies in decreasing order and shorten copy i by lᵢ/r_an. The
    normalized kernel sum Σᵢ F(shortened)·Π_{j>i} lⱼ / F(full) tends to zero roughly like 1/n when r is the last pivot
    (0.0146 and 0.0001 at n = 12 for r_an = 2, c = 0.6 and 0.9; 0.0014 for an index coupled to a second expanded
    index), and stays at 0.19–0.41 when r is 0.85–0.9 times the pivot. So "it is the linear term in (9.8) that makes
    the diagonal vanish" is visible numerically, not only in the limit formula.
- *Read:* Def 9.7's two properties of the spread volume (zero off the positive definite cone of the spread block,
  local uniformity), Def 9.8's wave realization of (9.7), Def 9.9 (exits commute), Def 9.11 (full exits are monic),
  and the proof of Lemma 9.12 including the scaling of the last row by √n and the composition bound. No gap.
- *My errors:* a monotonicity check on the product error also ran at r_an = 1, where the error is exactly zero up to
  rounding and so not monotone; restricted it to r_an > 1.
Script: `tools/bsd_9_critical_lengths.py`. PASS.

## Round 130 — BSD §9.3 (Lemma 9.14, the covariance rule) and the linear algebra of §9.4 (Lemma 9.19)

- *Checked* (`tools/bsd_9_covariance_rule.py`, 5 checks):
  - Realizing a covariance: with L*L = I + Z₀*Z₀, the hidden columns (B; Z₀)L⁻¹ give displayed covariance
    (I − BB*)⁻¹; any X ⪰ I is realized by factoring I − X⁻¹ = BB*.
  - The rule itself: two realizations with the same displayed covariance (one and three extra anchors) give the same
    Schur complement D₀ − Q*XQ on individual groups queried on the displayed anchors, and so the same normalized
    volume (Ch. 8's F, r = 2).
  - Comparing realizations: B = B₊U* with U*U = I; the hidden block [[I, sU], [sU*, I]] has Schur complement
    (1 − s²)I, acts by 1 + s on (B, B₊)*, and eliminating it leaves I − 2BB*/(1 + s).
  - Lemma 9.19's step: the Sherman–Morrison change of the inverse vanishes on columns orthogonal to q under D⁻¹,
    and the determinant ratio is 1 + s q*Xq with X the displayed block, so the volume is multiplied by
    (1 + s q*Xq)^{r_an} and the Schur complement on the other groups is unchanged.
  - Nested realizations: appending columns that factor the difference of the two matrices I − X⁻¹ gives
    intermediate covariances between the two in the Loewner order.
- *Read:* the loss bound (codimensions add over variable objects, including existential ones), Def 9.15–9.16 and the
  monotonicity of template ranks in X, Def 9.17–9.18, the two halves of Lemma 9.19's proof (positive part from the
  capacity at t ↓ 0, negative part from the infinite-width loss bounded by a secant via Prop 8.47), and (9.13). No gap.
- *My errors:* two leftover no-op lines removed before commit.
Script: `tools/bsd_9_covariance_rule.py`. PASS.

## Round 131 — BSD Lemma 12.15 (slope law of a word) and the identification of the metric (§12.10)

- *Grep first:* round 48 did Ch. 12's quaternion split (§12.13); §12.10 had no round.
- *Checked* (`tools/bsd_12_slope_law.py`, 6 checks):
  - The cube expansion Σε_ℓθ(x_ℓ) = Σε_ℓθ(x_ℓ − x) + P(x, Σε_ℓx_ℓ) when Σε_ℓ = 0, for θ quadratic plus linear.
  - The lower Khintchine inequality with constant 1/√3, exactly over all signs for random coefficient vectors up to
    n = 12 (worst ratio 0.71), together with E Z⁴ ≤ 3(E Z²)² and the interpolation ‖Z‖₂ ≤ ‖Z‖₁^{1/3}‖Z‖₄^{2/3} the
    paper derives it from.
  - The chain 2E|Sₙ| ≥ E|ΣDₗ| ≥ √(n/3)·E|X − EX| on three simulated laws.
  - The choice n = ⌈1/δ⌉ in (12.15) gives E|Sₙ| ≤ 5C_w, hence E|X − EX| ≤ 10√3·C_w·√δ.
  - Detection: a spread law with Y = −X in law has E|Sₙ| ≈ 1.13√n, so (12.15) at small δ really does force
    concentration; the argument needs only first moments, as the paper notes.
  - The metric step: 2∫₀^∞(x − u)₊du = x², and with E[Z | Z₀] = Z₀ the calls of Z dominate those of Z₀ (Jensen),
    with equality only when Z = Z₀; so equal calls give E(Z − Z₀)² = 0.
- *Read:* the splitting of the cocycle R₁₂ = U₁⁻¹U₂ via Thm 12.6, the commutation of U with Y, the extension of the
  label to elliptic families by a fresh neutral factor, the passage to Borel events (closed conditions in rank), and
  the final polarization (U isometric, Y spanning). No gap.
- *My errors:* one check had an "or" escape clause; replaced by the exact inequality before commit.
Script: `tools/bsd_12_slope_law.py`. PASS.

## Round 132 — BSD Ch. 11: the elementary steps in the proof of Thm 11.16 (§§11.1–11.3)

- *Checked* (`tools/bsd_11_extension_algebra.py`, 6 checks):
  - The endpoint comparison: for B ⊆ A, B′ ⊆ A′ the maps A/B → (A + A′)/(B + B′) and A′/B′ → (A + A′)/(B + B′)
    have cokernel rank ≤ Δ(A, A′) and kernel rank ≤ Δ(B, B′) (random subspaces of R⁸).
  - µ(P_y) = µ(P) and ν(P_y) = R(y)ν(P) for right translation on R × G (numerical, G the circle).
  - Example 11.17: on P = h1_{(u,v)×G} the degree gains ρh(e^v − e^u) per unit elliptic width, and the squared norm
    (e^v − e^u)/(v − u) is the mean frequency on the band.
  - (11.3): the bracketing sums from the depth bounds (t ∓ h log p/n)₊R_∓, weighted by ranks on a refining
    subdivision, squeeze to tM(L) = t∫R dσ_L (band with a nonconstant density, 1024 pieces within 1%).
  - Lemma 11.22's summation by parts and its sign (decreasing slice means, nonpositive partial sums, total zero).
  - Def 11.18: |s|² = R(z) and the pairings of s = √R·γ with 1, i, j, ij are its four real coordinates.
- *Read:* the two rank ultraproducts and the Serre quotient, termwise specialization (Lipschitz with the duration),
  Def 11.19's refinement by max(P, min(Q, t1_{I×G})), the mask intertwining under crossings, Def 11.20 and the gain
  argument (sharpness of radices passes to saturated subquotients), and Lemma 11.22's proof (tilts by ±n, slicing by
  slope cuts, monotone convergence as n → ∞). No gap. Not read: §§11.4–11.9.
- *My errors:* none.
Script: `tools/bsd_11_extension_algebra.py`. PASS.

## Round 133 — RH §§3.10–3.11: the elementary parts of Lemma 3.150, Lemma 3.152 and the set-up of Prop 3.154

- *Grep first:* rounds 39–43 used Lemma 3.150 and Prop 3.154 as stated (lines 868 and 896 above). This round checks the
  parts of their proofs that can be checked without the exterior-power formula of [AR].
- *Checked* (`tools/rh_310_sector_volume.py`, 7 checks):
  - The direct-sum limit max_p(ΣpᵢPᵢ + wH(p)) = soft_w(Pᵢ), attained at p ∝ e^{Pᵢ/w}; and (1/n) log multinomial →
    H(p) with error O(log n / n), the Stirling step in Lemma 3.150's proof.
  - (3.26): from exp(P_J(Tᵢ)/w_J) = dᵢ(1 + (v(Tᵢ) − W log dᵢ)/w_J + o(1/w_J)) with w_J = J + W, summing, taking logs
    and subtracting J log d gives Σpᵢv(Tᵢ) + WH(p) with pᵢ = dᵢ/d (numerically at J = 10⁶).
  - An unscored identity wire to (0, t) has volume zero (√(J² + t²) − J → 0).
  - Prop 3.154's logistic facts: Pr(X < −a) = p for a = log((1 − p)/p), E max(X, −a) = log(1 + e^{−a}), µ = dp = 1/4.
  - (3.27) by Monte Carlo with a logistic X and a Y that depends on X: F_J(r) − JL = 0.1826 against
    µ(r + E_a f(Y)) = 0.1825, and 0.0943 against 0.0942; the control without conditioning on X < −a gives 0.1655 and
    0.1277. So the conditional expectation, not the plain one, is the right constant term.
  - Sharpness at d = 1, s = 0 (w log 2 against a Gaussian term of 0) and the w = 0 value (−s)₊ (arithmetic only).
- *Read:* Lemma 3.150's superadditivity, the comparison of statistics (refinement costs O(log(n + 1))), the product,
  local-matrix and minimum-weight rules; Lemma 3.152's proof (monotone in J, bounded below by moving legs to the
  origin, convexity forcing the row-score term to be the mean); Prop 3.154's exterior tensor (ordered partitions of
  colours, signs from concatenation) and the start of the block comparison. No gap. Still used as stated: the
  scored exterior-power formula [AR, Thm B.1] and the uniform error Cw of Prop 3.154.
- *My errors:* two, both mine and fixed: the wire check used J = 10⁴ with too tight a tolerance; and the first
  (3.27) estimate subtracted the exact J·L from a Monte Carlo average, which adds a sampling error of order J/√T
  (it reported −0.68 and 1.84); computing both terms on the same samples gives the agreement above.
Script: `tools/rh_310_sector_volume.py`. PASS.

## Round 134 — RH Prop 3.154 (two-wire estimate): the combinatorics and probability inside its proof

- *Checked* (`tools/rh_3154_two_wire.py`, 8 checks):
  - The block sign: for colours in consecutive blocks spread over three columns, the sign of the global concatenation
    equals the product of the block signs times (−1)^{Σ_{b<b′, i>i′} k_{bi}k_{b′i′}} (400 random configurations), so
    the destinations really can correct the sign after exchanging block cardinalities.
  - At most 2^{ℓ+m} lists of ℓ nonnegative integers summing to m (the wire cost ℓb + cK).
  - The halving step: the hypergeometric weights q_j, E_q j = kd₁/d, H(q) ≤ log(k + 1), and the same-block pair count
    k(k − 1)(d₁(d₁ − 1) + d₂(d₂ − 1))/(d(d − 1)) ≤ k(k − 1)/2, all in exact rationals for d ≤ 60.
  - The induction for (3.29), run as a worst-case recursion with error C₁wk per step: the ratio |D_k(d)|/(k(k − 1))
    stays at most 1.905 for d ≤ 64, so C₀ = 2C₁ suffices, as the "half the bound" argument says (and it is nearly
    tight).
  - The binomial weights e^{−L}binom(d, k)e^{−ak} = binom(d, k)p^k(1 − p)^{d−k}, mean µ = 1/4, second factorial moment
    ≤ µ², entropy ≤ (1 + µ) log 2; and d/dW[W log Σe^{x_k/W}] = entropy of the weights, which gives the w/2·H term.
  - The logistic law as a normal scale mixture √U·G with U = 2ΣE_j/j² (Kolmogorov distance 0.002 in 4·10⁵ samples),
    Π(1 + z²/j²)⁻¹ = πz/sinh(πz), and −u/2 − a²/(2u) + a = −(u − a)²/(2u).
- *Read:* (3.28) from the two restrictions with the error absorbed into r = ±c, v₁ = V₁(s) by the score bound, the
  averaging over selected colours, and the start of the transverse-coordinate estimate. No gap. With round 133 this
  covers the elementary content of Prop 3.154's proof; still used as stated: [AR, Thm B.1] and the final Gaussian
  comparison of E_a f(Y) (the step that produces E(w√(log d)G − s)₊).
- *My errors:* none (one unused variable removed).
Script: `tools/rh_3154_two_wire.py`. PASS.

## Round 135 — RH Prop 3.154, the transverse-coordinate step: E_a f(Y) = E(w√(log d)G − s)₊ + O(w)

- *Checked* (`tools/rh_3154_transverse.py`, 3 checks), with (X, Y) = √U(G₁, G₂), U = 2ΣE_j/j², a = log(4d − 1), and the
  conditioning on X < −a done exactly by weighting each sample of U by Φ(−a/√U) (3·10⁶ samples):
  - f(Y) = y₁Y + ((y₂ − y₁)Y − s)₊, and E_a Y = 0.
  - Pr(X < −a)·4d = 1.00 at d = 10, 10³, 10⁶; under the conditioning E_a(U − a)²/a = 3.25, 1.97, 1.57 and
    E_a|√U − √a| = 0.53, 0.47, 0.44, i.e. O(a) and O(1) as the proof says.
  - The final comparison: |E_a(wY − s)₊ − E(w√(log d)G − s)₊|/w ≤ 0.33 over d = 10 … 10⁶, w ∈ {0.1, 1, 5},
    s ∈ {−2, 0, 2}. So the error is O(w) with a constant that does not grow with d or s, which is what Prop 3.154
    claims and what rounds 39–43 used. Control: without the conditioning the error grows from 0.09 to 0.79 as d goes
    from 10 to 10⁶ (like √(log d)).
- *Read:* the density bound C min(1, √u/a) exp(−(u − a)²/(2u)) and its split at a/2 ≤ u ≤ 2a, and the symmetry of G₂
  at the end. No gap. With rounds 133–134 every step of Prop 3.154's proof except the scored exterior-power formula
  [AR, Thm B.1] and the block comparison's appeal to it has now been checked numerically.
- *My errors:* none.
Script: `tools/rh_3154_transverse.py`. PASS.
- *Note after round 135:* [AR] in the RH paper is ATG (Arithmetic tensor geometry, Dec 11). Its Thm B.1, the scored
  exterior-power formula that Prop 3.154 takes as given, is node T1d of the Dec 12 review and has two readers there
  (C and Astra, `nodes/T3B.md`, checked:2). So Prop 3.154 now rests only on checked material.

## Round 136 — RH Example 7.3 and the probabilistic steps of Lemma 7.38 (from a permutation to a gap)

- *Grep first:* round 35 did Lemma 7.12 and Thm 7.2's actual hypothesis; Lemma 7.38 had no round.
- *Checked* (`tools/rh_738_gap.py`, 4 checks):
  - Example 7.3: (1/ε)[(κ/ε + s)(ε + ε²r/κ) − κ]₊ = (s + r + εsr/κ)₊ → (s + r)₊, so on the boundary ab = κ the
    limiting rank depends only on s + r. In the model where the one-pair relative volume is (1 − κ/t)₊ (Example 7.3's
    proposed rank; my choice of model), the deficit t(1 − h(t)) is nondecreasing with supremum D* = κ, as Def 7.80
    says it must be.
  - For c(x, y) = R₀^{−1/2}Σεᵢxᵢy_{π(i)}: E‖c‖² = 1 for Gaussian inputs, and E‖c(x, v)‖² is the fraction of ones for
    a bit vector v (independence of the xᵢ), which is the fact the proof uses at each binary digit.
  - The binary expansion of the positive and negative parts of y reconstructs c(x, y) exactly, and
    Σ_h 2^h √P(bit h of |G| is one) = 1.65 is finite (geometric below, Gaussian tail above), giving EW(F, c_z) = O(b₀).
  - The average of n independent charges has mean squared norm 1/n, the source of the 2/√n Lipschitz constant.
- *Read:* the grading argument (Lemma 7.8: width can only decrease; the graded flag stays admissible and split by the
  signs), the 4b₀ bound for the row sign of a parity via the commutator of translation and a character, Lemma 7.10's
  step to a split flag within 4b₀, the measurable choice of grading lists, and Jensen's inequality for the fixed flag.
  No gap.
- *My errors:* none.
Script: `tools/rh_738_gap.py`. PASS.

## Round 137 — BSD Thm 13.12 (change of center and transfer): the quadratic-form algebra of its proof

- *Checked* (`tools/bsd_13_change_of_center.py`, 7 checks, exact rationals):
  - The mixed row: b(y − p)² + by² = 2b(y − p/2)² + (b/2)p². The extracted text prints the last term as "2b p2"; the
    identity, the next line of the proof (D(R, p) ≤ D(R + bp²/2, p/2)) and the page image (PDF p. 802) all say (b/2)p².
    With D affine in p,
    "D(R, p) ≤ D(R, p/2) at p and −p" holds exactly when the linear part is zero.
  - The map Sₙ: (b/2)(u² + v²) = b((u + v)/2)² + (b/4)(u − v)², so the midpoint exceeds either endpoint in degree by
    Nbℓ_F((u − v)²)/4; n equal steps give N a ℓ_F(δ²)/(4n) in total, which is (13.5).
  - The map Mₙ: q_uv + q_vu = u + v and q_uv − q_vu = n(u − v); D = bu² − b′q_uv² = bv² − b′q_vu² with marker width
    b(n − 1)/n, so the common summand has rank (n − 1)N/n; B_u = b′(u − ((n − 1)²/2)(u − v))² −
    b′n(n − 1)((n − 1)/2)²(u − v)², whose unrestricted correction is symmetric in u, v (so the complements differ only in
    their centers). The extracted text loses the superscript in (n − 1)²/2; the page image (p. 803) has it, matching mine.
  - The rank-distance step: under convexity, an increment above N/n would eventually push the cut past the ambient
    rank, so endpoint cuts are within 2N/n.
  - (13.6): adding aᵢ(yᵢ + pᵢ)² cancels the cross terms, giving doubled widths, zero centers and the twist Σ2aᵢpᵢ².
  - The Euler-polynomial step (vanishing at b = 0, affine along the square).
- *Read:* the rank and degree formulas (nonnegative slope along unrestricted squares by the pencil embedding, hence
  linear in R; rank independent of the center by nonnegativity), the monotonicity of calls on quotients along positive
  square steps (direct sum of the kernels of nonproportional pencil combinations, k infinite), and Def 13.13. No gap.
- *My errors:* a first version of the convexity check ended in a vacuous "or True"; replaced by a direct simulation.
Script: `tools/bsd_13_change_of_center.py`. PASS.

## Round 138 — Ш §25.1: a cross-section consistency check of the constants, and two structural facts

- *Checked* (`tools/sha_25_1_constants.py`, 3 checks):
  - With D ≍ P^B, h = .01L/g and y encoded by 2g log₂ D bits, Lemma 3.22 gives ‖f_y‖² = 2g log D/h = 200Bg²,
    independent of P (as §25.1 says, "stays bounded"), and this is exactly k* = 200Bg², the number of base-r digits
    in a symbol of Γ that §23.1 uses. The two sections were written separately; their constants agree.
  - Example 25.2: recodings compose additively, U_{−βz}U_{β(z+t)} = U_{βt}, independent of the position z.
  - Def 25.4: a lower-triangular invertible T in the degree basis maps each final interval of degrees into, hence onto,
    itself, so it preserves every nondecreasing offset.
- *Read:* (25.1) from (21.4) (equal marginal entropies), the controlled transfer S⁻¹VU⁻¹S, Def 25.3's two tests and the
  statement of Thm 25.5. No gap. The proof of Thm 25.5 (§§25.2–25.4) was covered in rounds 93–96 except §25.2's
  bounds on evaluation matrices, which stay read only.
- *My errors:* a bookkeeping "check" of the parameter chain tested nothing and was removed before commit.
Script: `tools/sha_25_1_constants.py`. PASS.

## Round 139 — Ш §26.6 (degree bound on branches fixing the ground field) and (26.10)

- *Grep first:* §26.6 was on the Not-checked list; (26.10) was read in round 96 but not scripted.
- *Checked* (`tools/sha_266_branches.py`, 4 checks):
  - The loss on a branch: for a flag Q with scores ≤ 0, the pairing ⟨Q, 1_M⟩ computed from the joint measure (cell
    masses r(M ∩ Cⱼ) − r(M ∩ Cⱼ₋₁)) equals minus the layer-cake sum Σ_gaps a(r(M) − r(M ∩ H)), which is how the paper
    sums the per-gap index losses (subspaces of R⁶, 200 random flags and cuts).
  - M ↦ ⟨F, 1_M⟩ is supermodular (nonnegative weights times r(M ∩ Cⱼ) plus a modular rank term), so if (26.9)
    holds on two cuts, nonpositivity forces it on their meet and join, as the proof argues.
  - m⟨V, 1_M⟩ ≤ √m‖V‖ for all m holds exactly when ⟨V, 1_M⟩ ≤ 0 (the disjoint-copies argument).
  - (26.10) in exact integers: substituting X + p commutes with truncation at X^k modulo p^{H_p} in degrees below
    k − H_p for products of series and probe polynomials; in the top H_p rows it fails in 184 of 300 random cases, so
    the relative-rank error st(H_p/k) is where the discrepancy really lives.
- *Read:* the two blocks' degree deficit O(sL⁴) (branch projectors integral after full separation, return to the
  canonical lattice at the other ramified places, nonnegative degree of quotients of the canonical bundle), the pairing
  ≥ 1/2 on active branches, (26.9) on suffixes (Prop 5.74) and coordinate masks, independence of f_x and F₊ by
  Lemma 3.22, and the final combination giving (26.1). No gap.
- *My errors:* a first draft of the supermodularity check had a garbled always-true condition; rewritten before any
  run was recorded.
Script: `tools/sha_266_branches.py`. PASS.

## Round 140 — BSD Thm 13.18 (conservation and amplification): the algebra of its proof, §§13.4–13.7

- *Grep first:* round 125 checked the numbers of Thm 13.6 and the mixed square J; round 137 checked Thm 13.12.
  Thm 13.18's proof was on the Not-checked list.
- *Checked* (`tools/bsd_13_conservation.py`, 8 checks, needs sympy):
  - (13.18) (A, B, −BᵀB/τ) ⪯ (A + τI, 0, 0) and the ε-trick of §13.4 (B ↦ B + D with A + εI, C + ε⁻¹DᵀD) are
    PSD increments: each difference is exactly τ⁻¹ (resp. ε⁻¹) times a column block times its transpose.
  - The cell comparison in the proof of (13.16): C − C′ ⪯ ξv′² + (1 + ξ⁻¹)(v − v′)² for C = ±v², C′ = ±v′², both
    signs and all ξ > 0 (4000 random cases). Control: without the factor 1 + ξ⁻¹ it fails in 4977 of 8000 tests.
  - Def 13.20's defect calculus (call inequality, d_u(g) ≤ d_u(gf) ≤ d_u(f) + d_u(g)) in a model of filtered vector
    spaces whose calls are computed exactly; 1470 cases with filtration-respecting maps. Control: maps that do not
    respect the filtrations give negative defects (140 cases), so the integrality hypothesis is doing work.
  - §13.5: the mixed triples (−2,18), (−1,19), (0,20) give second difference 2 for θσ, as the proof uses.
  - (13.22) symbolically: S = R + (a − b)y² − J = L(a, w, n) + n²C, bp = a, (w + δ′)p − δ′k₀ = w, and
    g(C) = a(p − 1)(ν − w(w + δ′)/δ′ · (1/b − 1/a)), positive exactly when (13.12) holds with δ′ (2000/2000).
  - (13.23): the classes match exactly when (r₀ + 1)β = a − b, and on a line the monomial row is onto with kernel of
    dimension r₀(deg − r₀), i.e. freely generated by the r₀ adjacent relations (r₀ = 1..5).
  - The summation identity (r₀+1)D₁ − D_{r₀+1} − r₀D₀ = −Σ(r₀+1−k)Δ²D_k (r₀ = 1..8), which is why the cost of a
    common lift depends only on second differences, hence only on the fixed marker blocks.
  - Removing the auxiliary sections: δz² + P − (j+2)J/l is positive definite for all stages j ≤ l − 1 once P passes
    an explicit threshold, given (1 + 1/l)δ′ < δ. Control: (1 + 1/l)δ′ > δ admits no P (500/500).
- *Read:* calls and puts (C_u − u|X| ↓ d), convexity and Lipschitz continuity along squares, rank independence of
  B and C, continuity from below, (13.16) by L²(R′) approximation and the double limit (refine, then ξ ↓ 0), the
  degree-≤2 argument (a top multi-affine monomial of degree ≥ 3 can be made negative and scaled to −∞ against the
  τ-bound), the flat-system kernel span (rank-one B together with v span the (B, v) space), the corank bound
  n²c₀·corank ≤ O(1), and the deficit argument with m′ → ∞. From the page image (p. 819): "at most 2^l products",
  "2^{l+1} sections", "O(2^l/n²)" (text extraction showed 2l). No gap.
- *My errors:* the first version had two checks that were true by construction (a composite-target sum and a
  limit of m′/(m′+1)) and an unused line; removed before logging.
Script: `tools/bsd_13_conservation.py`. PASS.

## Round 141 — BSD §§9.7–9.8: accumulated loss (Lemma 9.26) and decoupling (Prop 9.28), the matrix algebra

- *Grep first:* rounds 123, 129 and 130 did §§9.2–9.4 and the pair interval; §§9.7–9.8 had no round.
- *Checked* (`tools/bsd_9_restrictions.py`, 6 checks):
  - Example 9.27's installation: for K = [[X, C],[C*, cI − S]], S > 0, the installed matrix (9.24) satisfies
    K′⁻¹ = K⁻¹ − diag(0, I/c) exactly (300 random cases). So installation subtracts the same positive matrix from the
    inverse covariance and from the inverse floor, which is the paper's reason the strict margin persists.
  - (9.25) installs to (9.27) exactly: old block X + (δ/r)BYY*B*, old–individual cross block CU* − CU* = 0,
    individual block (D − 1/r_an)I + (1 − ε)UU*; and at r = 1 − ε the block without auxiliary anchors is (9.19).
  - (9.26): conditioning on the individuals leaves the pivot rε/(r + ε); the divisor ratio (ε/p)^{r_an d} − 1 is at
    most (1 − ε)^{−r_an d} − 1, about r_an d·ε for small ε (the O(ε) of the text, constant depending on r_an, d).
  - Equality for kernels: H − H(H + εI)⁻¹H = εH(H + εI)⁻¹ ⪯ εI, last pivots of principal submatrices are at most
    the diagonal entries, and the Woodbury form (9.11).
  - (p − 1)/(1 + s(p − 1)) ≤ p − 1 for p > 0, s ∈ [0, 1] (the smaller portions fit; control s = 2 fails).
  - Lemma 9.26's modularity step in a concrete model (W₀ = R^L with a rank-one head quotient, C a graph of the old
    output): join rank m + Lv − (v − b), image m, kernel (L − 1)v + b, losses b = 0, 1, 2 all occurring.
- *Read:* the joint exit equals the intersection of cylinders (successive projection to heads), excess length
  A₀/N giving penalty A₀/δ and product rank ≤ e^{dA₀}, (9.22) by submodularity and F_i(C) = 0, the two lower bounds
  (9.23) by u-Lipschitz truncation, the summation with τN = δ (finite and infinite g_i), the commuting square of
  Figure 7 giving T⁺(V) ⊆ P(V), (9.30) by the cancellation, and the step sizes: ε = δ² makes both O(ε)/δ and
  the δ/(1 − ε) → δ change O(δ³)/δ vanish, which is why ε is chosen that way. The extension of
  Σh_{xᵢ}(K) from the positive cone to a Hermitian form is the standard additive-functional argument. No gap.
- *My errors:* my first bound on the divisor ratio was linear in ε for ε up to 0.1, where (1 + ε/r)^{r_an d} is
  not close to linear; replaced by the exact worst case (1 − ε)^{−r_an d} − 1 and the small-ε constant.
Script: `tools/bsd_9_restrictions.py`. PASS.

## Round 142 — BSD §§9.9–9.10: derivative of an image, Prop 9.30 (quadratic recovery), Lemma 9.31

- *Grep first:* no earlier round on §§9.9–9.10.
- *Checked* (`tools/bsd_9_quadratic_recovery.py`, 7 checks):
  - (9.32): X′ = X + XRS⁻¹R*X equals (X⁻¹ − RR*)⁻¹, and under X ↦ X + BZB* it moves to first order by B′ZB′* with
    B′ = (I + XRS⁻¹R*)B (finite differences, 300 cases).
  - (9.33): the derivative of r_an·log det S in direction [x] is −b_x = −r_an x*B*RS⁻¹R*Bx, and the product rule
    gives ∂ρ(U) = −b_xρ(U) − e h′_x(K) once ρ′(C) has zero derivative.
  - (9.37): installing S₁ = sI − Z, C₁ = −FS₁ adds FS₁F* and makes the old block constant X₁(sI); S₁ ⪰ δ²I on the
    truncated segment, and the segment has length δ(1 − 1/M₀) + O(δ²), as (9.38) uses.
  - Restoring the stage: [[G, GR₀*],[R₀G, H]] − D₁D₁* with D₁ = √z*·[B; R₀B] factors exactly as the paper says, so
    the margin survives because G − z*BB* is the margin at zero. Control: other lower rows break positivity in
    269/300 cases, so the choice R₀√z*B matters.
  - (9.40): Xq = Bx gives X′q = B′x and M′_q − M_q = b_x.
  - (9.42): with |U| = |C| − |K| the possibly unbounded I_q terms cancel exactly (tested with |I_q| up to 10⁶),
    leaving only the slack of (I.5.3).
- *Read:* the first image U₁ and (9.35)–(9.36), holding the generator fixed, the mean-value choice of z* averaged
  over samples (so one z* serves the whole sample space), the split case position by position, the
  trace-to-every-direction sandwich (minorants equal to h on two bases have equal traces, forcing equality on
  each vector), and Lemma 9.31's restriction of the defining equations, (9.41), and the inner-limit comparison
  via simultaneous deletion. No gap.
- *My errors:* a first draft had a trace check that was true by construction and a tolerance term that did nothing;
  both removed before logging.
Script: `tools/bsd_9_quadratic_recovery.py`. PASS.

## Round 143 — BSD §§9.11–9.12: visible cuts, Example 9.33, Prop 9.35 (vertical stability)

- *Grep first:* no earlier round on §§9.11–9.12.
- *Checked* (`tools/bsd_9_visible_stability.py`, 4 checks; lattice steps by brute force over all 67 subspaces of
  F₂⁴):
  - Example 9.33: for every K ≤ T the preimage of the graph of the identity on T/K is {(a, b) ∈ T ⊕ T : a − b ∈ K},
    contains K ⊕ K, has dimension |T| + |K|, and is the diagonal modulo K ⊕ K.
  - Prop 9.35's loss identity |V : A| = |D : A| + |(V/D) : ((A + D)/D)| for D ≤ V (6156 triples), resting on the
    modular law V ∩ (A + D) = (V ∩ A) + D. Control: without D ≤ V it fails in 24131 triples.
  - An objective of the shape degree minus weighted losses is supermodular, and the two near-optimizer steps of the
    proof hold exactly: meet of a global optimizer with an optimizer below D is optimal below D; join with an
    optimizer above D is optimal above D (480 cases).
  - The v, h anchor block [[X, B, B],[B*, bI, 0],[B*, 0, bI]] is positive definite iff X − 2BB*/b > 0, so one b
    serves a compact set of samples (the "same b" of §9.11).
- *Read:* the ultrafilter order (selection, quadrature, n, w, then j innermost for the horizontal category), the
  weights (9.43) and why tensor powers agree with concatenation, the isometric embedding of the completed lattice,
  the vertical abelian category (Def 9.32), products of visible cuts, the two placements of the query with shift
  (9.44) and the two claimed properties, closedness of the degree chart (Def 9.34), and Prop 9.35's whole-object
  case (spectator adjoined to one position as a split extension), the restriction of the spectator by
  g₁′ ≤ r₁g′, g₂′ ≥ r₂g′ integrated from opposite ends (the boundary values are right: bottom optimal at very
  negative width, top at very positive width), and the final restriction of the left factor by (9.17). No gap.
- *My errors:* a first control in the loss-identity check compared against a garbled formula, and a check that
  integrated derivative inequalities I had built in by construction; the first was rewritten, the second removed.
Script: `tools/bsd_9_visible_stability.py`. PASS.

## Round 144 — BSD §§9.13–9.15: recovery on products and subquotients, (9.45), Lemma 9.36

- *Grep first:* no earlier round on §§9.13–9.15.
- *Checked* (`tools/bsd_9_return_parameter.py`, 4 checks):
  - Lemma 9.36: with covariance [[X₀ + BZB*, B],[B*, cI]] and R = U·diag(√(zᵢ/(1 + czᵢ))) on the new rows,
    S = I − R*XR = diag(1/(1 + czᵢ)) does not depend on Z or the sample, RS⁻¹R* = Z*, and (9.32) turns the upper
    block into X₀ + B(Z + Z*)B*; det S is the product of the exit pivots (300 complex Hermitian cases, 200
    quaternionic ones in 2×2 complex form; for the latter I diagonalized with a complex unitary, so this tests the
    identity, not the quaternionic structure of R, which the quaternionic spectral theorem supplies).
  - §9.13 centering: q₀(xr) = |r|²q₀(x) for quaternionic Hermitian q₀ (500 cases).
  - Rank distance |A| + |B| − 2|A ∩ B| = |A + B| − |A ∩ B| with the triangle inequality (all triples in F₂³, 20000
    in F₂⁴), the form used in (9.46) and to finish (9.45).
- *Read:* the diagonal choice of stages in §9.13 (one stage per outer index, independent of the query, so
  translation equivariance survives), lower semicontinuous derivatives approximated from below by continuous
  ones, centered intervals and boxes (meet/join to make endpoints nested), §9.14's auxiliary cut Z_l (penalty
  realized on the v anchors, compared with visible cuts through the h anchors, using the vanishing v–h cross
  block), (9.46) via the small-penalty formula, (9.47)–(9.48) by transport along the selection ultrafilter, the
  passage to arbitrary visible targets and to intervals, and the proof of (9.6). No gap.
- *My errors:* my first check expected S to be diagonal in the U basis; it is diagonal in the basis of R's
  columns, as the paper says. Fixed; I also removed a dead line.
Script: `tools/bsd_9_return_parameter.py`. PASS.

## Round 145 — BSD §§9.5–9.6: degree by self-penalty (Def 9.21), Lemma 9.22, the Gram construction

- *Grep first:* no earlier round on §§9.5–9.6.
- *Checked* (`tools/bsd_9_penalties.py`, 5 checks, brute force on subspace lattices of F₂³ and F₂⁴ with the model
  degree h(Y) = −Σcⱼ|Y : Fⱼ|, nonpositive and supermodular):
  - (9.16): F(U; t, s) = min_Y[−h(Y) + t|U : Y| + s|Y : U|] is nonnegative, nondecreasing in t and s, reaches
    −h(U) for large t, s, and is t-Lipschitz in U for the rank distance when t = s.
  - |U ∩ Y| is jointly supermodular in (U, Y) (all 65536 quadruples in F₂³), and F(·; t, s) is submodular in U
    (6000 pairs), which is how the paper gets supermodularity of the degree.
  - Lemma 9.22, (9.17): the restricted maximum over A ≤ U ≤ B equals the penalized unrestricted maximum once R is
    large; the replacement U ↦ (U + A) ∩ B loses at most φ(U ∩ A) − φ(A) + φ(U + B) − φ(B); the two endpoint
    distances add up to |A : U| + |U : B|; and |A : U| = |A| − |U| + |U : A| (20100 cases).
  - Lemma 9.22's first part: with a unique maximizer U, a penalty δ|· : S| lowers the maximum by exactly δ|U : S|
    for small δ (200 cases).
  - §9.6: new rows RV + W with WW* = H − RGR* give the Gram matrix [[G, GR*],[RG, H]] and leave earlier principal
    blocks unchanged (the triangular, continuous choice the directed system needs).
- *Read:* local Lipschitz continuity in Z (9.14), the regularity argument behind the limit in (9.15), direct-sum
  additivity with split targets, passage to relaxation and the convolution identity, the uniform version of
  (9.17) by Dini, the labels construction and Def 9.23 (split vs unrestricted), and Def 9.24 (completed lattice).
  No gap.
Script: `tools/bsd_9_penalties.py`. PASS.

## Round 146 — BSD §§9.19–9.23: the common interval, Prop 9.40 (averaged second variation), Thm 9.6's forms

- *Grep first:* rounds 123 and 129 did the pair interval (§§9.16–9.18); §§9.19–9.23 had no round.
- *Checked* (`tools/bsd_9_second_variation.py`, 6 checks):
  - (9.70): with b = y*v, v′ = v + r_an⁻¹Gx, c = y*v′, the field ẋ = yc, d(t − g(x))/du = −r_an|c|² equals
    (yb, −r_an|b|²) + D_y with D_y = (r_an⁻¹y(y*Gx), r_an⁻¹|y*Gx|²): the mixed terms cancel and the correction does
    not depend on the step or on v (1000 complex cases).
  - (9.71): with F*q₁ = v′ and (X₁(0)q₁)_old = B(x − Zv′), the old link is Bx at Z and B(x + uy(y*v′)) at Z + u[y],
    and r_an q₁*X₁q₁ grows by u·r_an|y*v′|², exactly the variation of the vector field.
  - The last combination of §9.22: (t − g(x))m₀g(y) + m₀(r_an⁻¹|y*Gx|² − g(y)t) = −m₀C(g)(x, y) with Def 9.1's
    C(q)(x, y) = q(x)q(y) − r_an⁻¹|x*Qy|²; the m₀tg(y) terms cancel, giving (9.65).
  - The endpoint facts behind (9.75) are compatible with §9.23's choice: for L > 2r_an|x|², t = L/2 and any
    g(x) ∈ [0, r_an|x|²], one has t − g(x) − L < −r_an|x|² (initial pressure zero) and t − g(x) > 0 (top optimal).
  - §9.23: an NSD Hermitian form with zero trace is zero (the step forcing F = 0), and (a + b)² ≤ 2(a² + b²).
  - (9.72): A + (I ∩ S) = (A + I) ∩ S for A ≤ S (3115 triples in F₂³ and F₂⁴).
- *Read:* the local objects and maps at a position (§9.19), the PP approximations of the passive diagonals with
  rank errors multiplied only by bounded ranks, (9.62)–(9.63), centering by g = μ̄ with slopes in [0, r_an|x|²],
  Def 9.39 and the integration-by-parts estimate O(1/λ), (9.67)–(9.68) and the meet/join reordering (sum of rank
  functions preserved, so each average tends to its own bound), Rademacher at the chosen point, Lemma 9.36
  applied to return to zero, (9.73) and the clamping estimate by supermodularity, the finite-sum approximation
  avoiding measurable choices, the order of limits (targets, then λ, then R, then finite sums), and §9.23's
  compactness argument for (9.76). No gap.
Script: `tools/bsd_9_second_variation.py`. PASS.

## Round 147 — BSD §§11.4–11.7: induced cuts on slots, (11.10), restriction sequences for a code interval

- *Grep first:* round 132 did §§11.1–11.3; §§11.4–11.7 had no round.
- *Checked* (`tools/bsd_11_restriction_sequences.py`, 6 checks; slope laws modeled as finite atomic measures with
  H(X, u) = ∫(λ + u)₊ and N(X, u) = H − d − u|X|):
  - (11.11): R₊t/(δD) ≤ e^δ(1 + 1/(δp))/(1 − δ) when R₊/R₋ ≤ e^δ, with D = R₋(1 − δ)hP, t = (δ + 1/p)hP; this is
    1 + O(δ) for p ≥ δ⁻² (worst (c − 1)/δ ≈ 4.5 on δ < 1/2); and the lower depth (t − δhP)pR₋ equals hPR₋ ≥ D.
  - (Y ⊗ F) ∩ (C ⊗ N) = Y ⊗ N for Y ≤ C, N ≤ F (300 random cases), the identity used on each piece in §11.5.
  - N(X, u) = ∫(−λ − u)₊; the two-prime codimension |Γ_W| − |Γ_{W−s}| − |Γ_{W−t}| + |Γ_b| vanishes exactly from
    (11.17) and W = b + s + t; the cokernel bound ρ(w|A| − H(A, W) + H(A, b)) = ρ(N(A, b) − N(A, W)) ≤ ρN(A, b);
    and (11.18) is the same identity with m in place of w.
  - (−λ − b − w)₊ ≤ |λ + b| for w ≥ 0 (control: w < 0 fails), which is why §11.6 restricts the sections to w ≥ 0;
    N is additive on split laws (the subadditivity N(A) ≤ N(B) + N(A/B) in general is the call inequality checked
    in round 140).
  - §11.7's quantile step: 0 ≤ Q_{j+1} − Q_j ≤ D gives (−Q₀)₊ ≤ D·#{j : Q_j < 0} (4908 sequences).
  - (11.15) and the degree bound for transferred stable cuts both come from (11.8)/(11.10) with
    d(S(W)) = d(S(w)) + bM(S): |A/B|d(S(w)) + (d(A/B) + b|A/B|)M(S), which tends to d(S(w)) under (11.13).
- *Read:* Def 11.23, (11.6)–(11.7), PP-compatibility of Y ↦ Ŷ, (11.8)–(11.9) by dominated convergence and the
  squeeze d₀ + lim sup g_W ≤ d(Ŷ) ≤ d₀, the crossing argument, §11.5's rank identity via crossings to a thin
  high band and the exactness of grading, the identification (11.16) with J₀ ⊗ S(w), p-local kernels summable over
  primes, evaluation on one period, the loss e_B and why it vanishes (0 ≤ d(S_B(w)) − e_B + d(K_w(B)) with the
  sum tending to zero), the restoration of phases and the transfer of morphisms. No gap.
- *My errors:* a sandwich check that only re-derived its own formula was removed, and the quantile check had an
  "or" escape for sequences that never turn nonnegative; those are now skipped and counted instead.
Script: `tools/bsd_11_restriction_sequences.py`. PASS.

## Round 148 — BSD §§11.8–11.9: recovering maps from graphs, pairings on successive quotients (end of Thm 11.16)

- *Grep first:* no earlier round on §§11.8–11.9.
- *Checked* (`tools/bsd_11_pairings.py`, 4 checks, sympy; checks 2 and 4 are bookkeeping):
  - (11.23): 4x² + 4y² = 2(x + y)² + 2(x − y)²; the surjection in a pencil along x + y has kernel −2(x + y)²; the
    injection in a pencil along x − y lands in 4x² + 4y²; the mixed term of −2(x + y)² is odd in y.
  - (11.24): the change of slot degree cM(S(w)) cancels the twist term exactly because ∫R dσ = M(S(w)).
  - The end of §11.9: with |x|² = M(S)/r, base degree r_y d(S) + r d_y, recovery on the left and (11.25) integrated
    on the right, every term cancels except −4rr_y a ≤ −4rr_y p̄; the swapped pencils give the reverse, so a = p̄.
    The cancellation is exact, so (11.2) for slots really is what the two kernel computations say.
  - §11.8: the composite relation keeps degree ≥ d(A), and the choice of M gives b + w ≥ c + M − n once n ≥ t − w.
- *Read:* recovery under direct sums, tensoring and composition, kernels and images of strict maps, the countable
  list of intervals, the common shift via (11.20) and [36, Lemma 10.21] (rank distance ≤ (1 − |J|)|A/B|), the
  elliptic families on slots and grades with all lines formed at width w + c, integrality via (11.22), exactness
  of pencils, the presentation of bundles on the one-variable tower by negative lines inside two trivial lines,
  the preimage description of U, U_z and their constant rank u, and the uniform limit (11.25). No gap.
- With rounds 132, 147 and 148, every section of Ch. 11 (Thm 11.16) now has a round.
Script: `tools/bsd_11_pairings.py`. PASS.

## Round 149 — BSD §§12.1–12.3: Thm 12.6 set-up, Lemma 12.7's polynomial evaluation (12.1), the expander

- *Grep first:* rounds 48 (§12.13) and 131 (Lemma 12.15, §12.10) covered other parts of Ch. 12; §§12.1–12.3 had
  no round.
- *Checked* (`tools/bsd_12_splitting_tools.py`, 4 checks):
  - (12.1) in exact rational linear algebra: polynomials of degree < b with coefficients in V^{⊗t}, V = Q^m, and t
    rows (evaluate at a distinct rational, then apply an epimorphism π : Q^m → Q^q on factor j only). The final
    kernel dimension is exactly m^t·E(b − Bin(t, q/m))₊ in all 22 cases tried ((m, q, t) up to (3, 2, 3), every
    b ≤ t + 1). This is the cylinder argument of "splitting an epimorphism" run on actual matrices.
  - The recursion k_b ↦ (1 − θ)k_b + θk_{b−1} gives E(b − Bin(t, θ))₊, which at b = ⌊θt⌋ is at most
    0.40·√(tθ(1 − θ)) for t up to 4000, the O(√t) of the text.
  - §12.3's union bound: H(1/10) = 0.325 < 1/3; C(n, k)e^{8k/3}(k/n)^{36k/5} ≤ exp{(11/3)k − (31/5)k log(n/k)};
    the total over 1 ≤ k ≤ n/2 is 1.6·10⁻¹¹ at n = 100 and falls further with n.
  - A graph from eight random permutations on 16 letters (loops dropped), checked exhaustively for the boundary
    condition (every k ≤ 8 vertices have ≥ k/10 leaving edges), satisfies the median inequality (12.2) with
    constant 10 for 2000 random functions.
- *Read:* Defs 12.2–12.5, Example 12.4, the Serre-quotient rank ultraproduct with grades and scales, Lemma
  12.7's order of limits (a countable dense list of events, one spectator per calculation), the right inverse
  E(πE)⁻¹ in the limit, Def 12.8 and the lifting of finite partitions with commutator ranks α_L = exp(−exp L),
  Defs 12.9–12.10 and (12.4). No gap.
Script: `tools/bsd_12_splitting_tools.py`. PASS.

## Round 150 — BSD §§12.3–12.8: edge induction, (12.9), Fitting decomposition, the spectral cocycle of §12.7

- *Grep first:* round 149 did §§12.1–12.3's polynomial evaluation and expander; the rest had no round.
- *Checked* (`tools/bsd_12_spectral_cocycle.py`, 4 checks):
  - §12.3's edge induction: 32L·(2L)⁴⁸·exp(−exp L) ≤ 1/2 from L = 5 on, so at least half the length survives each
    new edge; and the Jensen chain (e^L/2)E_Q N ≤ B + k log(1 + C₀α_L e^{e^L/2}) for likelihood ratio ≤ e^B
    (exact enumeration).
  - (12.9): with measurement values g_X⁻¹g_Y, the path T₁′ ← A₁ → H ← A₂ → T₂′ gives l₁⁻¹m₁m₂⁻¹l₂ = the direct
    value T₁′ → T₂′.
  - The Fitting decomposition of §12.6: ker uⁿ and im uⁿ are complementary and preserved by anything commuting
    with D.
  - §12.7 run on actual data: m = 40–80 vertices, U(d) frames with d = 1, 2, 3, unitary noisy pair values with no
    exact inverse law. Q_ij = R_ik R_jk* is a rank-d projector; ‖R − Q‖_HS ≤ e_m for the best k; with e_m ≤ 1/8 the
    rounding G = f(H) is a rank-d projector with ‖G − H‖ ≤ ‖Q − H‖; the RMS block distance of G from R is ≤ 3e_m;
    (12.11) holds with room; and (12.12) Z′_ij = G_ii^{−1/2}G_ij G_jj^{−1/2} is an exact unitary cocycle, within
    0.002 of the true frames on average. Controls: with e_m ≈ 2 the eigenvalue gap is lost; at e_m ≈ 0.33 it
    survives, so e_m ≤ 1/8 is a sufficient condition, as the paper uses it.
- *Read:* admissible sequences and the minimizer of (12.4), (12.5), simultaneous outcomes on finitely many
  vertices (rank in the quotient, rank on the product via disjoint cylinders), (12.6) via expansion and the
  uniform law of large numbers over a net of conjugators, §12.5's evaluation U with random link projectors
  (kernel ≤ t⁻¹E(b − Bin(t, θ))₊ → 0, round 149), commutation of two blocks, the prediction operator with
  relative rank ≤ ε + Lη, Def 12.11 and the encoding by powers of a large integer, the path formulas for G_ij
  avoiding the direct edge, the choice of the first good candidate, independence of reserves, and §12.8's descent
  from the single-object limit to the ensemble with [36, Thm 8.30(2)] and the compact-group case through unitary
  representations. No gap.
- *My errors:* my first noise model added non-unitary noise, so Q was not a projector; the tests take values in
  U(d), so I switched to unitary noise exp(iA). My first control noise was too small to break the gap; raised.
Script: `tools/bsd_12_spectral_cocycle.py`. PASS.

## Round 151 — BSD §§12.9, 12.11–12.12: nearest clear cuts (Lemma 12.12), Lemmas 12.17–12.18

- *Grep first:* rounds 48 (§12.13) and 131 (§12.10) are the only earlier Ch. 12 rounds besides 149–150.
- *Checked* (`tools/bsd_12_basis_and_curve.py`, 3 checks, sympy):
  - Lemma 12.12 on subspace lattices of F₂⁴ with degree −Σcⱼ|Y : Fⱼ| (clear = degree 0): L_n equals the
    displayed |X| − n·sup(d(Y) − |Y|/n + 2|X ∩ Y|/n), increases with n, and reaches the distance from X to the
    nearest clear cut (600 cases).
  - Lemma 12.17: (1 + ε⁻¹)(x − y)² + εy² − (x² − y²) = ε⁻¹(x − y − εy)², the dominating-width step of the
    semistability proof.
  - Lemma 12.18's widths, symbolically and as PSD matrices: D₀ + x² − u²/2 = (2x − u)²/2; W_t dominates the block
    width with test coefficients t/2 − c and c; with c = t/4 and U = t(x² + I), W_t ⪰ (t/4)I_all (cofinality); and
    for 0 < ε < t the difference from the semistable block width is (t − ε)(x − u)² + ε(2x − u)²/2.
- *Read:* §12.9's passage to the trimmed ultralimit and to the closure extension, the descent of a common HN
  prefix with Lemma 12.12 and the triangle inequality ρ(Y⁰, Y) ≤ 2ρ(X, Y); §12.11's division by [N] (projection
  formula, N^{2b} torsion lines of score zero, new Gram matrix of C/N, widths scaled by N² so W[C] is
  level-independent), conditioning at a spanning point with N = n!, and (12.16); Lemma 12.17's proof (constant
  rank, linear degree, splitting rule, common quaternionic space, semistability via W ⊕ (−W)); Lemma 12.18's rank
  and slope on the ray, the periodic-and-convex kernel argument, the conflation of cokernels, the extension to all
  widths and the two operations giving H(v, y) = qH(x, y). No gap.
- *My errors:* two checks in my first draft tested nothing (a Gram identity true by construction and a random
  search that never met its hypothesis); both removed before logging.
Script: `tools/bsd_12_basis_and_curve.py`. PASS.

## Round 152 — BSD Def 13.1 (dual jets) on actual curves, and §12.14

- *Grep first:* round 125 did Ch. 13's numbers; Def 13.1 and the introduction to Ch. 13 had no round. §12.14 was
  not covered.
- *Checked* (`tools/bsd_13_dual_jets.py`, 4 checks, exact arithmetic over F_p on y² = x³ + Ax + B for four
  curves with p ≈ 100; H⁰(O(bO)) spanned by xⁱyʲ with 2i + 3j ≤ b, jets in t = x − x_P):
  - The separation property of Def 13.1: for P ≠ Q and k + l < b the joint jet map has rank k + l (40320 cases),
    so dual jets of orders < k, < l at P, Q meet only in zero.
  - The boundary case k + l = b: the rank drops by exactly one precisely when kP + lQ = O in the group law (17280
    cases, 776 with the drop). The paper's example b = 2, L = O(P + Q), Q = −P is the case k = l = 1.
  - For 2k < b, dual k-jets at distinct points are independent, so any nonzero subspace determines its point.
  - §12.14: Re(s·ē_j) = s_j for the basis 1, i, j, ij, the pairing used to read off Frobenius coordinates.
- *Read:* §12.14's three limits, carrying the vertical diagrams into the inner system by the strong diagonal
  embedding, the horizontal reference graphs via middle HN intervals and the squeeze
  d(Γ) = lim lim b ≤ lim lim d ≤ d(Γ), and Ch. 13's overview (recurrence at one prime, Frobenius at another,
  fixing a point, the Σ log q/q divergence and the ideal-counting argument putting the points in E(Q)). No gap.
Script: `tools/bsd_13_dual_jets.py`. PASS.

## Round 153 — BSD §§13.8–13.10: the proof of Thm 13.6 (combining families, translating packets, costs)

- *Grep first:* round 125 checked Thm 13.6(5)'s product bound and the cone of Def 13.3; rounds 137 and 140 did
  Thms 13.12 and 13.18. §§13.8–13.10 themselves had no round.
- *Checked* (`tools/bsd_13_cones_costs.py`, 6 checks; 3 and the second half of 6 are bookkeeping):
  - (13.26): independent uniform depths on [0, Hᵢ], Hᵢ = (1/(νaᵢ) + 1/cᵢ)⁻¹, land in the simplex
    {Σdᵢ ≤ (e − Lu)₊} with probability (e − Lu)₊^j/(j!∏Hᵢ) (Monte Carlo within 3 standard errors); aᵢcᵢ/Hᵢ =
    aᵢ + cᵢ/ν, and dividing by νaᵢ + cᵢ leaves 1/ν, so the measure κ_U is independent of aᵢ, cᵢ as claimed.
  - (13.25)'s hypothesis D₀(1/aᵢ + ν/cᵢ) < 1 is exactly (e − Lu)₊ < Hᵢ(ν), i.e. (13.2).
  - §13.9: c(z − tμ)² has zero Schur complement (neutral of rank c).
  - §13.10: the kernel of B₁/A₁ → B₂/A₂ has rank |B₁ ∩ f⁻¹A₂| − |A₁| (computed independently on quotients).
  - §13.10's last step: with aᵢ = gᵢ + nᵢh′ᵢ (from (13.12) with b = gᵢ, β = h′ᵢ, r₀ = nᵢ − 1),
    nᵢ(gᵢ + h′ᵢ)(cᵢ + δᵢ)/(aᵢcᵢ) ≤ (1 + gᵢ/h′ᵢ)(1 + δᵢ/cᵢ) (20000 cases; sharp as nᵢ grows).
  - The cost identities: sup{d(Y) − j·dist(X, Y)} is a tilted call minus j|X|, and
    d(Z) ≤ C(Z) ≤ C(B) − d(X) = d(Z) + P(B) in the filtered model.
- *Read:* §13.8's single strong extension, transport of packets by the common neutral rank-one bundle,
  rationality of vanishing cuts, marker actions and profile grades (rank and degree proportional to ρ), the joint
  module V, the path-space limit s and ν₋ ≤ |s|² ≤ ν₊, the order of marks in the Frobenius pairing (13.24);
  §13.9's horizontal and vertical translations, the return S_N⁻¹ with Σaᵢtᵢ² ≤ 4Nε, invariance of cost under a
  neutral rank-one factor, the ambient call bound and part 4; §13.10's null exceptional set (countable union over
  E[2^∞]), flatness, the one-pair constraint, the passage from simple to regular profiles and to off-grid
  derivatives by interpolation. No gap.
- With rounds 125, 137, 140, 152 and 153, every section of BSD Ch. 13 now has a round.
Script: `tools/bsd_13_cones_costs.py`. PASS.

## Round 154 — BSD §§8.11–8.13: Lemma 8.48, (8.44), the left differential, (8.45), on the determinant law

- *Idea, as in round 127:* on the PSD cone Thm 8.21 says V = F (the determinant law), so each statement of
  §§8.11–8.13 must hold for F. This is Astra-queue item 9's "best single spot" (§8.13's (8.45)).
- *Checked* (`tools/bsd_8_two_probes.py`, 5 checks):
  - (8.39) for F: F(D + c[x]) − F(D) = ∫₀ᶜ R(D + s[x], x) ds by Simpson's rule (relative error 4·10⁻¹¹), R ≥ 0.
  - (8.44): with two probes and no edge between them, V₁₂ ≥ uV₁ + tV₂ − tuV on 431 PSD cases, r = 1, 2, 3.
    Control: an edge between the probes breaks it in 268 of 305 cases, so "no edge between them" is used.
  - §8.12: every PSD Hermitian matrix is a sum of forms [x] by the pivot construction (exact reconstruction, zero
    diagonal ⇒ zero row), and F is nondecreasing in the PSD order.
  - (8.45) holds for F in 728 PSD cases, with equality for every r, because F is affine in k_x with slope F(M₋ₓ);
    so this is a consistency check rather than a sharp test (as with Lemma 8.45 in round 127). The factor
    V₋ₓ(T)/(Tk_y) lies in [0, 1], as the paper says.
  - The capacity bound of §8.13: H(b + λ) ≤ ((b + λ)₊/b)H(b) + wλ₊ for capacities with slopes in [0, w].
- *Read:* Lemma 8.48's random step (layers from Lemma 8.42, the expected matrix change (8.42)–(8.43), where r_an in
  the energy cancels the divisor r_an on the diagonal), the iteration with stopping rule and the two Fatou
  arguments (the shift by −ηI for the upper bound); §8.12's two-probe modularity argument and the derivation of
  monotonicity from (8.44); linearity and continuity of the left derivative; §8.13's step-by-step kernel
  imposition, the supermodularity argument for an optimizer containing L, and the final limits. No gap.
- *My errors:* my first (8.45) control (shrink V₋ₓ by 0.8) only confirmed the equality; I replaced it with the
  identity that explains it.
Script: `tools/bsd_8_two_probes.py`. PASS.

## Round 155 — BSD §§8.5–8.6: Lemma 8.38 (comparison at one vertex), Prop 8.39 (integration of a section)

- *Grep first:* rounds 122 and 127 did §8.1, §8.14, (8.6) and §§8.8–8.10; §§8.5–8.6 had no round.
- *Checked* (`tools/bsd_8_elimination.py`, 3 checks; check 2 is bookkeeping):
  - Capacity H(X, u) = max over subcuts of d(Y) + u|Y| on subspace lattices of F₂⁴ with a supermodular degree
    d ≤ 0: H(B ∩ C) − H(A ∩ C) ≤ H(B) − H(A) for A ≤ B (4800 cases), the inequality the proof of Lemma 8.38 uses to
    change one profile at a time; and in u it vanishes for u ≤ 0 and is convex, nondecreasing and |X|-Lipschitz,
    as Prop 8.39 states for the capacity in w_i.
  - (8.18) for convolved atomic slope laws.
  - Prop 8.39's volume rules on the determinant law F: the slope of V in k_i is exactly V₋ᵢ (the secant bound
    holds with equality on F), V = 0 when a width vanishes, V ≤ ∏(k_i)₊, permutation invariance and
    multiplicativity on disjoint systems (r = 1, 2, 3).
- *Read:* Def 8.37 (focus sequences), Lemma 8.38's proof (the small quotient J with slopes concentrating at u, the
  lift through the diagonals with loss ≤ −w·d_R((A_j)_cyl), the converse by projection, removal of regularity by
  compact containment, (8.16)), the variant as R(z) → ∞, Prop 8.39's proof including the vanishing induction and
  V ≤ |B₀|∏(k_i)₊, the projection-rank limit, (8.19)'s rectangles and (8.20). No gap.
Script: `tools/bsd_8_elimination.py`. PASS.

## Round 156 — BSD §§8.15–8.16: Lemma 8.49 (repeated pivot), (8.50), Lemma 8.50, the one-column limit (8.52)

- *Grep first:* round 122 checked the block limit (8.6) to 10 digits; the proofs in §§8.15–8.16 had no round.
- *Checked* (`tools/bsd_8_repeated_pivot.py`, 5 checks, on the determinant law F, sympy for the series):
  - Lemma 8.49 with an arbitrary column on the old indices: F(diag(D, 0) + u[p]) = r_an!·u^{r_an}·F(D)
    (r_an = 1, 2, 3; relative error 3·10⁻¹²). The old entries of p really drop out, which is what Lemma 8.50 needs.
  - (8.50): F(X[p, t]) = (t − r_an/u)F(X) with the probe column p itself.
  - Lemma 8.50's construction: X_u = diag(D + (1 − 1/u)[p], 0) + u[(p/u; 1)] exactly, so
    F(X_u) = r!u^r F(D + (1 − 1/u)[p]); the probe −1 on the new indices at width t + r_an gives
    F(X₁[r, t + r_an]) = r!F(D[p, t]); hence R_{t+r}(X₁, r) = r!(r_an F(D) + R_t(D, p)), the identity in the proof.
  - (8.52): D_j(s + m) = D_j(s) − h_m[p] with h_m = m/(1 + κm/g) (symbolically), mt = (1 + κm/g)^{r_an} + O(m²) and
    (1 + κm/g)^{r_an}h_m = m + O(m²).
  - §8.16: 0 ≤ F ≤ M(D) = exp Σ(r_an D_ii − 1) and M(D + s[p]) = M(D)e^{r_an s‖p‖²}.
- *Read:* the proof of (8.50) with background (enlarging widths, projection on the probe, the injection
  P/(E ∩ H) ↪ K ⊗ (A/H)), the evaluation of u^{−r_an}V(X) as u ↓ 0, Lemma 8.50's use of (8.4) and convexity, the
  L¹(ds) comparison of losses with secants (only end intervals survive, O(m^{1/8})), the backward sum over entries
  with total error ω(η), the several-column Schur complements (pivot product det C₀) and the derivative bounds in
  the spreading limit. No gap.
Script: `tools/bsd_8_repeated_pivot.py`. PASS.

## Round 157 — BSD §8.7, penalties by vanishing conditions (Def 8.40, (8.22)–(8.23), the one-cell error)

- **Grep first:** no earlier round or script on §8.7 (grep of ROUNDS, PROOF_MAP and tools/ for "8.40", "8.22", "vanishing condition").
- **Checked:** (8.22) by brute force over all 2825 subspaces of F₂⁶ = Y ⊗ Q (Y = F₂³ with a weighted two-step flag, a penalty cell C and coefficient b; Q = F₂² of slope λ): the pressure on Y ⊗ Q is exactly |Q|·W(Y, t+λ) in all 60 cases, so no non-cylinder cut beats the cylinders. The one-cell bound |J|d(X) + (1−|J|)d(X∩C) + d(J)|X:C| ≥ d(X) − h|X:C| − (1+B*)h² under (8.23), d(X∩C) ≥ d(X)+d(C), −d(C) ≤ 1 and |X:C| ≤ B* (20000 random cases at the extremes). The L¹-to-pointwise step: an L¹ error Ch between B*-Lipschitz maxima gives a pointwise error (C+O(B*))√h after averaging over [w, w+√h]; a control spike that is not Lipschitz breaks it. One portion with zero target on a neutral object gives (w−b)₊.
- **Read:** the telescoping that sums the per-cell O(h²) errors to O(h) in L¹ (O(1/h) cells), and the choice of J in (8.23) via Prop 8.39's capacity rules (checked in round 155).
- **My errors:** the first draft's docstring promised a fourth check that the code did not run; added it (and a control for the third check) before committing.
- **Script:** tools/bsd_8_penalty_masks.py (log in logs/). No gap.

## Round 158 — BSD §§8.2–8.3, flag calculus, capacity and graph rules (Lemma 8.26, Def 8.27, Lemma 8.32)

- **Grep first:** round 127 used the capacity on the volume side and round 155 its domain rules; nothing had tested Lemma 8.26's supremum formula, (8.8) or the graph rules.
- **Checked (lattice of the 67 subspaces of F₂⁴, degrees Σ a_j dim(X∩F_j) + c dim X − b|X:C| with a_j, b ≥ 0):** Lemma 8.26's formula sup_F (d(F) − ½‖F‖²) = ½σ², with σ² = ∫λ² dλ_A, by brute force over all 696 chains with the optimal decreasing scores (pool-adjacent-violators) against the exact slope law read from the capacity's breakpoints, error 8e-15 in 40 degrees; a control with arbitrary non-supermodular degrees breaks it in 29 of 40. (8.10): mass n, first moment d(A), H(A,w) = ∫(λ+w)₊ dλ_A, exactly. (8.8) for flags within ε of the supremum against random flags; the √(2ε) term is needed (the ε = 0 bound is exceeded 3591 times). Grading weakly increases the degree of a cut, with equality on the grading chain. The modular law C ∧ (A ∨ (B∧S)) = A ∨ (C∧S), exhaustively. Joint score masses are nonnegative and total n; the four-point Cauchy inequality on 4000 random quadruples (worst ratio 0.985). Lemma 8.32 in a filtered chart over F₂: pole degrees are nonnegative and subadditive under composition and addition (300 triples), and integral maps send strict slope prefixes into strict prefixes (198 maps).
- **Read:** the reverse inequality in (8.9) by nested maximizers on a mesh; the grading-preservation of the supremum by splitting at a maximizer (consistent with the exact computation above, where the optimum chain is the prefix chain); the abelian-category part of Lemma 8.32.
- **My errors:** the first draft read the slope law from a numerical derivative of the capacity (error 0.08) and used a submodular control that never failed; replaced both by the exact breakpoints and an arbitrary-degree control.
- **Script:** tools/bsd_8_flag_calculus.py (log in logs/). No gap.

## Round 159 — BSD §8.4, tensor products in the limit (Def 8.33, (8.11), Lemma 8.36)

- **Grep first:** no earlier script on boxes, (8.11) or Lemma 8.36.
- **Checked (filtered vector spaces over F₂ with real weights, a closed scalar chart):** for P < Q in A and R < S in B the box [P⊗S + Q⊗R, Q⊗S] has rank |Q/P||S/R|, slope law the convolution of the two laws and degree (8.11) (300 random boxes); a control with the max of the weights in place of the sum breaks (8.11) in 95 of 300. Lemma 8.36(1): for random regular chains and a random linear extension of the product order, each interval of the product filtration has the rank and degree of its box (150 pairs). Lemma 8.36(2): the strict slope prefixes of A⊗B are the sums of F_s⊗F_u over s+u > t, by brute force over all 67 subspaces of F₂⁴ (360 thresholds). The pole formula p(f⊗id_C) = |C|p(f) (150 maps). The hinge bounds used for recovery, d(S) ≤ H(A,−T) + T|S| and d(S) − d(A) ≤ N(A,T) + T(|A| − |S|), with H and N the two hinge integrals; the tail bound ∫_{|λ|>2T}|λ| ≤ 2(H + N); and the uniform-integrability inequality for sums.
- **Read:** the rank-ultraproduct part (Defs 8.34–8.35 and the relaxation argument): exactness of the Serre quotient, nested recovery from supermodularity, capacity convergence on recovered intervals and weak convergence of laws. These are soft limit arguments that the finite models cannot test; the statement for arithmetic bundles is cited from [36, Thm 5.62]. The steps read correctly, with the order of limits (ultralimit first, then T → ∞ or the mesh → 0) as stated each time.
- **My errors:** removed a placeholder loop and an unused line from the first draft.
- **Script:** tools/bsd_8_tensor_boxes.py (log in logs/). No gap. With this round every section of BSD Ch. 8 has a round.

## Round 160 — Ш §23, the common model (Definition 23.2, Proposition 23.4)

- **Grep first:** earlier rounds read §22 (packing) and Theorem 7.2's statement; nothing had scripted the proof of Prop 23.4. *Correction after the fact:* my grep missed round 126, which had already checked the binomial array and C₀ (§23.1); those two checks below are repeats. The threshold inequalities and their controls are new.
- **Checked:** the binomial array of §23.1, exactly with symbolic θ: row j applied to the probe coefficients (column i ↔ degree k−1−i) is [X^{k−1}] (θ(1+X))^j f, multiplying f by (θ(1+X))^a advances the row index by a, and the diagonal entries of G are θ^i. The first threshold inequality l_{i′} − l_i ≤ (k₀Lr₀/k)(i′−i) + k₀(Lr₀+1)δ + 1 ≤ i′ − i + αk₀ in exact rationals at the paper's parameter sizes (k ∈ [nsL², 2nsL²], L ≥ r₀ = 64C₀, δ the largest reciprocal power of two with (Lr₀+1)δ ≤ α/2), 120 parameter sets with pairs straddling jumps of ξ; a control without the factor L² in k fails in 103 of 120. The second threshold inequality at x = −4C₀ and ξ_i ≥ 1/2 for i ≥ k/2; this uses that δ is a reciprocal power of two, and a mesh of 1/3 breaks it (control, 200 of 200). The constant C₀: about 5.4 for k* = 200, rising slowly with k*.
- **Read:** the application of Theorem 21.3 (us ≤ 21 on good leaves, so each term ≤ 21sL³ ≤ sL⁴) and of Theorem 22.2 for the difference (log|Γ| = O(L) ≤ P, P^99 ≤ m₀ ≤ P^101, W ≥ P^30000); both match the stated hypotheses.
- **My errors:** the first draft enumerated every column at k ≈ nsL² and did not finish; I sampled pairs of columns instead.
- **Script:** tools/sha_23_common_model.py (log in logs/). No gap.

## Round 161 — Ш §25.2, a frame common to all torsion centers and the bounds (25.5)

- **Grep first:** round 125 and rounds 84–96 covered §§24–26 elsewhere; §25.2 had been read in outline only.
- **PDF image:** p. 548 read from the page image because the text extraction scrambles the frame ratio; it is ([l]^*b_ref / b^{l²})^{J/l²}, with l = D/d and l² | J since D² | J.
- **Checked (g = 1, Jacobi θ₀₀):** the theorem of the cube for a symmetric theta function: θ(lz)/θ(z)^{l²} is doubly periodic for l = 2…5 (error 1e-13), the canonical metric |θ(z)|e^{−πy²/Im τ} is periodic, and its pullback by [l] is the l²-th power, so the rigidified isomorphism is an isometry. The change of frame [D]^*b_ref^{Jd²/D²} / [d]^*b^J = [d]^*(([l]^*b_ref/b^{l²})^{J/l²}) (an algebraic identity, checked numerically). Cauchy's estimate for the J/l²-th power of the unit germ at a 4-torsion point: the log size of the coefficients through degree K is at most N log sup|u| + K log(1/r), linear in N and K as (25.5) needs. Lower triangular multipliers whose blocks preserve the flag preserve the cuts of a repeated flag with a nondecreasing offset (1200 cases over F₂); controls with a decreasing offset (344 failures) or an upper triangular multiplier (341) break it, so the direction matters and the paper has it right. The "into, hence onto" step for an invertible multiplier.
- **Read:** the p-adic radii (c_v|d|_v in ξ keeps [d]^{-1}ψ(ξ) in the subgroup; the path radius tends to one, so no loss in m; d^{eJ} clears |d|_v^{−eJ} with log size eJ log d = O(JL), only at 2), the Tate iteration (discrepancy divided by 4 per doubling) and the column bounds from Lemma 24.5.
- **My errors:** a dead line in the first draft redefined b; I replaced it by a genuine second (meromorphic) section, which suffices because check 2 is an algebraic identity.
- **Script:** tools/sha_25_common_frame.py (log in logs/). No gap.

## Round 162 — Ш §21.1, Lemma 21.5 (an extremal choice of degree bounds)

- **Grep first:** §21.1 was in the "read in outline only" list; no earlier script.
- **Checked (finite models):** with B the upward closure of a finite set of realized budgets in [0,∞)^N (N = 2, 3), always containing three non-extremal budgets just above averages of two others, and b₀ one of these, the linear program maximizing ∫r, r(b) = Σ 2^{−j}e^{−b_j}, under coordinate means ≤ b₀ puts all its mass on extremal budgets (80 families, checked against all pairs and a grid of t); a control with a concave decreasing objective keeps non-extremal support points in 14 of 80, so the strict convexity of r is what forces extremality. The closing steps (taking the same budget twice; slicing with positive weights) and the Fatou step.
- **Read:** the transfinite construction of the witness set (countable ordinals suffice since an instance has countably many inputs), the closedness of B via ultralimits of budgets and Theorem 6.5, weak compactness on the closure in [0,∞]^N, and the lifting of π to the compact tuple set. The order-of-minimization paragraph (Def 21.6 and the interleaving of distance minimizations before sums) reads correctly: each sum's summands are minimized first, at finite depth.
- **My errors:** the first control (a linear objective) never failed, because the random sets had no non-extremal points in reach; I added non-extremal budgets to every family and used a concave objective as control.
- **Script:** tools/sha_21_extremal_budget.py (log in logs/; needs scipy, installed with pip). No gap.

## Round 163 — Ш §21.5, the mean flag by averaging over scales (Definition 21.11)

- **Grep first:** round 126 covered §§21.2–21.3 and read Lemma 21.10 (§21.4); §21.5 had no script.
- **Checked (Euclidean cone over a circle of length 3π, a non-flat CAT(0) space, as in round 126):** Busemann convexity of geodesic midpoints, d(m(x,y), m(x′,y′)) ≤ ½(d(x,x′) + d(y,y′)), which carries the distance bound from leaves to the root of a common tree (20000 quadruples); on the unit sphere it fails 10066 times (control). Barycenters of weighted point lists are unique (eight starts agree to 5e-8), satisfy the variance inequality Σw_i d(z,p_i)² ≥ Σw_i d(b,p_i)² + d(z,b)², and stay in a convex sector containing the points. Barycenters contract matched lists, d(b(P), b(Q)) ≤ Σw_i d(p_i,q_i). The homogeneity bound d(Z_s, Z_t) ≤ 2R(1 − s/t) for R-Lipschitz flags from the apex. Translation invariance of the grid means (m² points spaced 1/m in log s): the error falls like 1/m (0.26, 0.072, 0.017 at m = 10, 40, 160). The bad-scale weight ≤ 2/21 < 1/10.
- **Read:** h(Φ(C)) = 0 by convexity and lower semicontinuity of height on the closed convex hull of small-scale points; the extra real coordinate 1{u_s > 21} interpolates linearly, so the root value is the total weight of bad leaves; Φ(C) ∈ H_A for chamber tuples on A; additivity on disjoint blocks through the isometric product embedding; Φ(aC) = aΦ(C) by translation invariance.
- **My errors:** none.
- **Script:** tools/sha_21_mean_flag.py (log in logs/). No gap. With rounds 92, 126, 162 and 163 every subsection of Ш §21 now has a round.

## Round 164 — RH Ch. 8: brackets, Prop 8.35's (8.13)–(8.14), §8.7 frames and Prop 8.37's test paths

- **Grep first:** Thm 8.2 (§§8.6–8.9) was on the read-only list. *Correction after the fact:* my grep was wrong; round 70 (tools/rh_ch8_brackets.py) had already checked (8.3) for det, (8.13), and (8.14) with the same conjugation-average control. Those checks below are repeats. New here: (8.3) for principal-minor combinations with the tr W² control, conjugation invariance and the real-width value of χ, the monotonicity of §8.7 and Prop 8.37's test paths.
- **Checked (exact polynomial calculus, sympy):** the polarization identity (8.3), e(x,y)e(z,t) + e(x,z)e(y,t) + e(x,t)e(y,z) = 0, for det and nonnegative combinations of principal minors of a symbolic 4×4 Hermitian width with random complex forms (24 cases); a polynomial that is not affine along rank-one directions (tr W²) breaks it in 12 of 12, so the rank-one affinity is what (8.3) uses. (8.13): e(x_j,x_l)e(y_j,y_l) det(A+B) = −2 at diagonal widths with A+B = I. (8.14): the average χ = ½(det(A+B) + det(A+B̄)) of the two realizations gives 0 in the imaginary directions and keeps −2 in the real ones, is invariant under conjugating B alone and equals det(A+B) at real symmetric widths; det(A+B) alone gives −2 in the imaginary directions too (control), which is why the proof averages two realizations related by conjugation of the second block. Monotonicity P(W) ≤ P(W+D) for D ≥ 0 (the bound on lengths at a larger diagonal width in §8.7). Prop 8.37's test paths: from the default width I/2 to any positive definite w through positive definite widths by ±v v^T steps, and for small w (0 < w < I/2) by downward steps only, ending at w.
- **Read:** the limit functor of §8.7 (trimmed ultrapower then Theorem 8.21's map back; λ^ℵ₀ = λ by cofinality; k-linearity since End(unit) is commutative), the frame construction by symmetrizing over n! permutations and rescaling by 1/n!, and the joint-law part of Prop 8.37's proof.
- **My errors:** the first run of (8.14) failed because my sympy symbols were not declared real, so conj(s) stayed symbolic; with real symbols the identity holds. A junk line was removed.
- **Script:** tools/rh_8_euler_averages.py (log in logs/). No gap.

## Round 165 — RH Prop 8.39: lengths on diagonal widths of positive sum ((8.26), (8.27))

- **Grep first:** no earlier script on Prop 8.39.
- **Checked:** (8.26), J = det(X+Y) on two symmetric 2×2 blocks, has exactly the properties the proof uses to pin it down: rank-one affine in each block, degree 2 when the marks of one copy are scaled, coefficients −1, −1, −2 on X₁₂², Y₁₂², X₁₂Y₁₂, and it splits as (A₁+B₁)(A₂+B₂) on diagonal widths. The arithmetic of (8.27): det(X₀ + tI + Nvv^T) = t² − r² + 2Nt for v = (1,1) and (1,−1), positive trace, lim det(2tI + 2Nvv^T)/N = 8t, and four steps of size t/2 give 16t². With the conclusion L = A + B the split product increases by 4t² = det(X₀ + Y₀ + 2tI), inside (8.27). The paper's remark that convexity and monotonicity alone allow max(A,0) + max(B,0): that function's product increase is 2rt + t² > 16t² for t < 2r/15, so (8.27) excludes it. For 3000 random convex nondecreasing extensions equal to A+B on the positive quadrant, the factor bounds hold (increase ≥ tL(r,−r)/r if L(r,−r) > 0, else ≥ 2t), and the 679 with L(r,−r) > 0 give product increases at least linear in t (664 already violate (8.27) at t = 10⁻³).
- **Read:** the path construction (8.25) with the multiaffine limit after rescaling by n^{1−ℓ}, and the computation that both diagonal coefficients of the limit are one. I tried a toy model with products of edge polynomials and dropped it: products over separate copies are not affine along the coupling squares, so the toy does not model the frame polynomial.
- **My errors:** the dropped toy model above (not committed).
- **Script:** tools/rh_8_positive_sum.py (log in logs/). No gap.

## Round 166 — RH §8.8, traces of loops and recovery of quaternionic coordinates (Def 8.38, (8.22)–(8.24))

- **Grep first:** no earlier script on §8.8.
- **Checked (unit-quaternion model, t = 2 Re of the ordered product):** (8.22) t(U)t(V) = t(UV) + t(UV^{−1}), |t| ≤ 2, backtracks have trace 2 and cancel (2000 random words). (8.23): t(B^{−1}IBI^{−1}) < 2 exactly when B ∉ C, with 1 − 2⟨h,h⟩ = ⟨IBI^{−1}, B⟩ = ½t(B^{−1}IBI^{−1}). The recovery, using traces only: with ⟨x,y⟩ = t(xy*)/2, i = I and j = h/√⟨h,h⟩, every color gets coordinates ⟨w,1⟩, ⟨w,i⟩, ⟨w,j⟩, ⟨w,ij⟩; for 60 random tuples of four colors the recovered quaternions are units, B lands in C + R_{>0} j, the traces of 300 random words are reproduced, and the true colors are the conjugate of the recovered ones by a complex unit (uniqueness up to the U(1) factor of G at M). Control: B ∈ C gives ⟨h,h⟩ = 0 and no second direction, which is why the proof conditions on (8.23).
- **Read:** the derivation of |t| ≤ 2 from nonnegativity on the ray Σ(y_ν ± x_{ν+1})², the radical argument that the quotient algebra is H (anticommuting with i and j forces commuting with ij), the Borel normalization, the cocycle g_ij = s_i s_j^{−1} from Theorem 8.30 and the shrinking-rectangle limit that makes X = 1 and B = β deterministic.
- **My errors:** removed a junk conditional from the first draft.
- **Script:** tools/rh_8_quaternion_traces.py (log in logs/). No gap.

## Round 167 — RH Ch. 12: Gaussian clipping in prime sums (Def 12.1, Thm 12.3, Cors 12.4–12.5, Example 12.6)

- **Grep first:** PROOF_MAP listed Ch. 12 as outline; grep of ROUNDS and tools/ for "12.3", "12.4", "12.5" and "clip" in the RH context found nothing (the clipping rounds 31–44 are §4.48 and Ш §25).
- **Checked:** the Gaussian facts in Thm 12.3's proof: for g ~ N(0, 2I₄), |g|²/4 has density xe^{−x}, and E[|g|²1{|g|>R}] = 4(u²+2u+2)e^{−u} with u = R²/4 (quadrature to 1e-6 and Monte Carlo), within a factor 15 of both e^{−R²/8} and (1+R⁴)e^{−R²/4} at R ≤ 5. For unit quaternions, ⟨γ, γh^j⟩ = Re h^j = cos jθ, so the projections of g have variance 2 and covariance 2cos jθ (Monte Carlo); C_id,id = 2cos θ exactly; clipping is invisible when |g| ≤ R and clipped functions are odd; and the pointwise clip error |C_ψ,φ − 2cos θ| stays below the two-dimensional tail 4(u+1)e^{−u}. Cor 12.4's prime facts: Σ_j jL_p w_{p,j} = (log p)²√p/(√p−1)² (max 3.96 over p), summable against 1/p, and the correction Δ has bounded total variation (partial sums to 10⁶). The second-primitive step: with F = (r/2)x₊² + cx₊, the four endpoint differences equal r·area{y > x} + c|I∩J| exactly (5000 interval pairs). Cor 12.5's two inequalities and Example 12.6. Control: the sum of the prime weights up to log-lag d grows like 2e^{d/2} (38 at d = 6, 1982 at d = 13.8), which is why the proof realizes all prime powers as projections of one Gaussian vector instead of bounding each tail separately.
- **Read:** the reduction to Lemma 11.15 for each fixed g (the clip Y_c/|g| has radius c/|g|), the extension from P to G via (11.10), and §12.1's proof of Thm 11.4 (averaging over right translations by 1, i, j, ij gives Re(h^j) and the factor 2b(p^j); the added wave Q with b ≥ 8|q(P)| and L → ∞, µ(Q) = O(1/L), δ(Q) = O(L^{−1/2})).
- **My errors:** none.
- **Script:** tools/rh_12_gaussian_clipping.py (log in logs/). No gap.

## Round 168 — Ш §§7.5.3–7.5.4 (imported by BSD as [34, §7.5]): poles, Harder–Narasimhan cuts, the flag pairing and clipping

- **Grep first:** PROOF_MAP listed Ш §§7.3, 7.5, 13–18 as untouched although BSD cites [34, §7.5] 27 times and [34, §7.3] about 50 times; only the four-point estimate (Ш Lemma 3.12, round 17) had been checked. No earlier script on Defs 7.47–7.51.
- **Checked (filtered vector spaces over F₂, a closed scalar chart, as in round 159):** poles: p ≥ 0, p(f⁻¹) − p(f) = d(B) − d(A), d(S) − p ≤ d(Γ_f|S) ≤ d(S), and the cut inequality d(S) ≤ p + d(S ∩ ker f) + d(fS) (300 maps). (s − t) rank f ≤ p(f) across a slope gap (400 maps; taking the extremes the wrong way round fails 73 times). Def 7.49's optimality criterion (a cut is optimal at t iff its subbundle has slopes ≥ t and its quotient slopes ≤ t) and the nesting by sums with later optimizers, by brute force over all 67 subspaces of F₂⁴. The flag-pairing bound: for the threshold flag of nested optimizers on a mesh, E(S) = ⟨1_S, Y⟩ − d(S) ≥ 0 for every subspace and E ≤ mesh·length on the cuts of Y. Clipping (Defs 7.50–7.51): Δ is a pseudometric, b is M-Lipschitz, b(0) = P_M(A), b(A) = d(A) + N_M(A), the tail sandwich max(N_M(X), P_M(A/X)) ≤ b(X) − d(X) ≤ N_M(X) + P_M(A/X), the perturbation sandwich φ(Y) ≤ b_φ(X) − b(X) ≤ φ(Y_φ), clipping does not increase poles, and the clipped degree is additive on direct sums (600 cases). Exploratory: the clipped degree was supermodular on one object in all 6000 random pairs tried (the paper gets this from separation on direct sums).
- **Read:** §§7.5.1–7.5.2 (extended legal families, the axioms of an internal weak curve), the strictification by the quotient by objects of length zero, and the concavity of flag degree on an apartment via §7.3.6.
- **My errors:** removed four junk lines from the first draft (an unused kernel helper, a dead loop, two dead assignments).
- **Script:** tools/sha_7_5_bundles_clipping.py (log in logs/). No gap.

## Round 169 — Ш §7.3.7 (imported by BSD as [34, §7.3.7], 8 times): leakage, squares, grading, truncated distance, clipping

- **Grep first:** no earlier script on Defs 7.24–7.30 (see round 168: Ш §7.3 was untouched apart from Lemma 3.12).
- **Checked (exact linear algebra over F₂, dimension ≤ 4):** Def 7.24's two formulas for each leakage, the bounds ρ(fA,B) + e_f ≤ D_f ≤ ρ(fA,B) + 2e_f, and invariance under (f^T, B^⊥, A^⊥) (1500 cases); joint submodularity of both leakages; the approximately commutative square D_g(uA,vB) ≤ D_f(A,B) + 2s + 2e_g and its dual (1500 squares, 18 tight, so the constants are sharp; dropping the 2s term fails twice, control). Def 7.25's grading keeps lengths, does not increase either leakage for componentwise maps, and satisfies ρ(A, gr A) ≤ 2Σ_j r(E_jA | A) with bit-labelled summands. Integrated leakage (Def 7.26) is independent of the interval, 1-Lipschitz in each flag for d₁, and L_f(X,X) = d₁(fX, X)/2 for automorphisms; truncated leakage (Def 7.27) is at most c·rank f and subadditive under composition. The truncated distance (Def 7.29) equals the sum of the two truncated leakages of the identity, computed independently from the pair law by inclusion–exclusion; it satisfies the triangle inequality; clipping around a flag (Def 7.30) contracts d₁ to d₁,c.
- **Read:** convexity of the integrals under interpolation (the inclusion f[X₀,X₁]_θ[t] + [Y₀,Y₁]_θ[t] ⊆ [Z₀,Z₁]_θ[t] by the rectangle formula), the layer-cake formula L_f(X,X) = −½⟨X⊕X, B_f⟩, and the persistence-module argument (kernel and cokernel lengths integrate equally).
- **My errors:** the first draft counted the kernel twice in e_f and e_g, which loosened the square bound; with e = k + coker the bound still holds and is attained 18 times. Removed an unused helper.
- **Script:** tools/sha_7_3_leakage.py (log in logs/). No gap.

## Round 170 — Ш §7.3.8 (imported by BSD as [34, §7.3.8], 5 times): hinges, squared excess and Lemma 7.35

- **Grep first:** no earlier script on Defs 7.31–7.34 or Lemma 7.35.
- **Checked (non-distributive lattice of subspaces of F₂ⁿ, n ≤ 4; pair laws by inclusion–exclusion, normalized):** H(X,Y;b) = ∫(x−y−b)₊dµ = ∫ r(X[t+b] | Y[t]) dt; the hinge triangle inequality, and the directed triangle inequality behind it exhaustively over all triples of subspaces of F₂³. S_b = 2∫₀^∞(H(X,Y;b+s) + H(Y,X;b+s)) ds and √S_{b+b′}(X,Y) ≤ √S_b(X,Z) + √S_{b′}(Z,Y). Duality (annihilators, negated scores) reflects the pair law. The quantile formula ∫₀^t q_D = min_b(E(D−b)₊ + tb). Lemma 7.35 on 400 random sequences of 2–5 links with random durations, using only the pairwise laws as the lemma does: ∫₀^t Q ≤ Σa_i∫₀^t q_i at 21 values of t with equality at t = 1, and the energy inequality Σa_i∫(q_i − Q)² ≤ Σd(X_{i−1},X_i)²/a_i − d(X₀,X_n)² (smallest slack 0.31). Control: ascending quantiles in place of descending ones break the first inequality in 7517 of 8400 checks.
- **Read:** the Lipschitz-test argument by summation by parts over upper tails, the contraction of hinges under adding a fixed flag, under the pair map (X ∧ (Y+c), (X−c) ∨ Y), and under meets and joins with a fixed flag for b ≥ 0, and the mixture versions.
- **My errors:** none in the mathematics; a needlessly fine integration grid was coarsened.
- **Script:** tools/sha_7_3_8_chain_quantiles.py (log in logs/). No gap.

## Round 171 — Ш §7.3.6 (imported by BSD as [34, §7.3.6] and within [34, §7.3]): apartments, flag degree, the CAT(0) comparison, specialization

- **Grep first:** round 158 checked the four-point inequality on random flags in F₂⁴ (BSD Lemma 8.26's version); Lemma 7.18, Defs 7.20–7.22, Example 7.23 and the CAT(0) comparison with a third flag had no script.
- **Checked (subspaces of F₂³ and F₂⁴):** Lemma 7.18 for 36 pairs of flags and all upper sets of each index rectangle: the sum Σ_{U} X_i ∩ Y_j equals the intersection ∩_i(X_{i+1} + Y_{j_i}), A preserves unions and intersections, and coordinate upper sets give X and Y. Def 7.20: cell masses equal the cell lengths (X_i∩Y_j)/((X_{i+1}∩Y_j) + (X_i∩Y_{j+1})), are nonnegative and total |V|. Def 7.21: flag degree is homogeneous and superadditive on an apartment for supermodular h (isotone score functions that are not just sums), a submodular h breaks superadditivity in 68 of 150 cases (control), and the tail function of Y gives deg_h X = ⟨X,Y⟩. The CAT(0) comparison d(Z,[X,Y]_t)² ≤ (1−t)d(Z,X)² + t d(Z,Y)² − t(1−t)d(X,Y)² with Z in general position (400 triples) and the interpolation Lipschitz bound. Def 7.22: specialization keeps marginals, contracts d, and the interpolation defect is at most t(1−t)(d(X,Y)² − d(SX,SY)²). Example 7.23 exactly. The indicator estimate d(X + cP, Y)² = c²‖P‖² + 2c⟨P, X−Y⟩ + e with 0 ≤ e ≤ d(X,Y)².
- **Read:** the proof of Lemma 7.18 by successive decompositions z = a_i + b_i, and the passage to the completion as a CAT(0) space.
- **My errors:** removed three junk expressions (an unused h, a "+ 0·dim" term, a zero-variance noise term) and made the isotone score functions non-additive.
- **Script:** tools/sha_7_3_6_apartments.py (log in logs/). No gap.

## Round 172 — Ш §16.3 (imported by BSD as [34, §16.3], 5 times): valuation lengths in the Witt ring

- **Grep first:** no earlier script on §16.
- **Model and its limits:** A_inf = W(O_{C_p♭}) cannot be computed with directly, so I used the discrete analogue A = Z_p[[T]] with Θ_u = T^u for integer u, a station factor x = p − T^g and the digit factor p. Here A/(p, T^u) has length u, so Def 16.14's valuation length is log_p of the order, which I computed exactly as a lattice index (Hermite normal form) after truncating by (p^d, T^H) far enough not to matter. The perfectoid features (non-discrete value group, Frobenius twists φ^j) are not modelled.
- **Checked:** A/(x, Θ_H) has length H and A/(p^i, Θ_H) length iH. Node lengths: A/(x^i, x′^k) has length ik·min(g, g′) for two stations and A/(p^i, x^k) has length ikg (25 cases); for equal shifts the length grows with the truncation (control), which is why the paper needs distinct tags. (Θ_m) ⊆ (x, x′) and A/(x, x′) has the length m of A/(p, Θ_m). The digit bound: the station quotient A/(x^a, Θ_c) is killed by p^d once d ≥ a + c/g, as the paper says; the least such d is at least 0.25 below the bound in all 40 cases.
- **Read:** coherence of the rectangle rings B_{d,H} by pivoting on minimal valuations, well-definedness of the length by Schreier refinement, the fiber-product description of the truncated product bar and the two factorizations by depth, and §16.3.3's branch generators β = π − [π_σ].
- **My errors:** a guessed exact formula for the least d (a − 1 + ⌈c/g⌉) held in only 31 of 40 cases; I replaced it by the paper's sufficiency claim, which is all the proof uses, and report the guess as information.
- **Script:** tools/sha_16_3_witt_lengths.py (log in logs/). No gap.

## Round 173 — Ш §17.2, Lemma 17.11 (one diagonal layer; BSD imports §§17.1–17.4)

- **Grep first:** no earlier script on §17. §17.1 (registers, packing, Theorem 17.5) is framework (Unroll, legality, the mod-n argument that replaces an external induction) and was read, not scripted.
- **Checked:** step (1) of the proof exactly: the remainder of a·c modulo the monic node polynomial Π(r − z^i) has coefficients in Z[z], and at z = 0 it is the product truncated to n coefficients (n = 2…6). The wire-width step: from w_i = (x_{i+1} − r x_i)y with deg y < b, the formulas [r^j]v₀ = −[r^{b+j}]Σ r^{b−1−i}w_i and v_{i+1} = w_i + r v_i recover every x_i y (500 cases); with deg y = b the same formulas fail in 474 of 500 (control), so the degree bound is used. The growth inequality (b+1)⌊w/b⌋ − B ≥ (1 + 1/b)(w − B), exhaustively for b ≤ 40, w ≤ 4000. The parameters up to t = 10⁴: the wires reach e^t from width t⁵ in k steps; 2k log((1 + 1/(2b))(1 + 1/H)) − t is about 0.25 log t; log κ₀ is about 10t², so the lemma's hypothesis log κ ≥ Ct² needs C of about 10; and log(dim/(mκ₀)) is about 11 log t, polynomial as claimed.
- **Read:** steps (2)–(3) (the z-weights that separate the two pencils), the extraction of one Laurent coefficient for the whole tensor, and the realization by signed partial permutations.
- **My errors:** a garbled control block in the first draft was replaced by the degree-b control; removed an unused check.
- **Script:** tools/sha_17_2_diagonal_layer.py (log in logs/). No gap.

## Round 174 — BSD §10.28, from (10.89) to the moment comparison (10.81) of Prop 10.78

- **Grep first:** round 128 checked the algebra of §§10.26–10.27; §10.28 was read only (SUMMARY listed "§10.28's cohomology" as not checked).
- **Checked (exact, sympy):** with B = D_N + T and R = −det B: R = N² + N(T₁₁ − T₂₂) − det T; s = g − vB⁻¹ = g + v adj(B)/R; B(adj B) = −R + (1 − β)B₁₂²; and R·B(s) = R·B(g) + v⟨g,B⟩_β − v² + (1 − β)v²B₁₂²/R for both signs of D_N. The first moment: the coefficient of N in µ₁₁ = E[Rg₁₁ + v adj(B)₁₁] is (T₁₁ − T₂₂)g₁₁ − v, as the paper says. Averaging R·B(s) − N²B(g) over the two signs cancels every term linear in N and leaves exactly v⟨g,T⟩_β − det(T)B(g) − v² plus (1 − β)v²T₁₂²·½(1/R₊ + 1/R₋), which tends to zero as N grows; with E R = r = N² this is (10.81). One sign alone keeps a term linear in N (control). Writing the second sign as −D_N in the original coordinates gives the same average, since B(·) and ⟨·,·⟩_β are invariant under interchanging the axes. The completed square of (10.83), θ_B(t) + P(t,ny) = θ_B(t + nB⁻¹y) − θ_{n²B⁻¹}(y), and the contractions of (10.84), tr(AB⁻¹) = η/N + O(N⁻²) and tr(B′B⁻¹) = −η/N + O(N⁻²) (error times N² at most 9.4 for |T_ij| ≤ 5).
- **Read:** the limit in K along the product filter, the identification of X_∞ with Y (τ ⪯ 0 with tr(Aτ) ≥ 0 forces τ = 0, then µ = 0), the charged energy E(t) and the escape function, and the step E v = r_an|J| from (10.41).
- **My errors:** my first control (−D_N without interchanging the axes) was not a control, because the two writings agree; I replaced it by the single-sign control.
- **Script:** tools/bsd_10_28_moment_limit.py (log in logs/). No gap.

## Round 175 — BSD §10.29, the Gram matrices under restriction: the checkable steps

- **Grep first:** no earlier script on §10.29 (round 124 covered §10.30's spectral concentration).
- **Checked:** the rank bound d = 4r_an: restricting a PSD Hermitian form of complex rank k to one real direction per row gives real rank at most 2k, and the real Gram representation is exactly the real and imaginary parts of the complex one (500 cases); the bound is attained for generic directions in all 500, so 4r_an cannot be lowered to 2r_an this way. The conditional-mean identity E|V − U|² = EV² − EU², so second moments increase along inclusions (a non-conditional U breaks it, 2000 of 2000). The recovery estimate: a piece of rank δ carries trace at most √(δ·E s²) (worst pieces of heavy-tailed samples). The grade trick: the pencils for 2L and 3L have grades ±2L ± 3L, which include L. A consistency check of (10.90)'s shape (unit invariance, nonnegativity, diagonal h_i|z_i|², mixed terms vanishing with a zero coordinate) on forms built with that shape; this one is close to circular and is recorded as a consistency check only.
- **Read:** the derivation of (10.90) from transverse vanishing, the cylinder projectors and their commutation with event projectors, (10.91) by interval presentations, the block construction of Figure 8 with the rank ultraproduct, and the recovery of degrees through the ±2L ± 3L filtration leading to (10.92).
- **My errors:** none.
- **Script:** tools/bsd_10_29_gram_restriction.py (log in logs/). No gap.

## Round 176 — RH §7.11, the volume determinant (Def 7.80, Lemma 7.81's convexity step, Prop 7.82)

- **Grep first:** Thm 7.2 beyond Lemma 7.12 and Lemma 7.38 was on the read-only list; nothing on (7.86)–(7.90).
- **Checked:** p(t) = (t − κ)₊ satisfies the functional equation (7.89), (p(s) − 2p(s−δ) + p(s−2δ))·p(s−40δ) = 0, for all s > 40δ (20000 cases), and then t(1 − h(t)) = min(t, κ) is nondecreasing with D* = κ. Controls: a continuous nondecreasing p with 0 ≤ p ≤ t and p/t → 1 but a second kink, and a smooth convex p, both violate (7.89), so the equation really forces the shape. The pencil numbers 5(4/5)² = 3.2 > 2 and 40(3/5)² = 14.4 > 2·5, with the rotation rational orthogonal. (7.87): Δ of the block matrix [[A, √κP], [√κP^T, B]] (det on the positive definite cone, 0 off it) equals Π(a_ib_i − κ)₊ at diagonal widths, is invariant under the dual changes of basis A → UAU^T, B → U^{−T}BU^{−1}, equals det(B − κI) for A = I when B ≻ κI, and with padding equals det(padding block) times Δ of the Schur complement. Lemma 7.81's convexity step (equality only for constant factors) and the κ > 0 inequality.
- **Read:** the conditioning on the first pencil (the quotient grid of mass c, the surjection onto compatible sections of the quotient), the cohomology vanishing via an isogeny to an external product of positive lines (genus-one Riemann–Roch and Künneth), the two-step rotation through (4x+3y)/5, and Lemma 7.81's maximization of (7.85).
- **My errors:** removed two junk lines from the first draft.
- **Script:** tools/rh_7_11_volume_determinant.py (log in logs/). No gap.

## Round 177 — RH Lemma 7.71 (bounds for the score, (7.77)–(7.78)): algebra and the interpolation step

- **Grep first:** no earlier script on Lemma 7.71; round 176's κ > 0 step uses (7.77).
- **Checked:** exactly, the tensor product value b′h + i₀c + aj₀ − i₀j₀ = ac + b′h − (a − i₀)(c − j₀) and the final chain h(a + b′ − i₀) + i₀(c + h − j₀) + aj₀ − |AH| = ac + b′h − (a − i₀)(c − j₀) + ah − |AH|, which gives (7.77) after subtracting the tensor value. a + b′ − i₀ in the two eigenvalues is λ₁ + λ₂ − λ₁λ₂ with corner values 0 and 1. The interpolation step: a function separately convex in two variables lies below the bilinear interpolation of its corner values (400 random maxima of bilinear pieces plus convex terms); a function concave in one variable exceeds it (control, 400 of 400). For normalized lengths the product bound is below both trivial bounds.
- **Read:** the identification of the intersection with compatible sections on full faces, the joint monicity of wall pencils on the quotient, the three subobjects in the kernel defining s₀, and the map to H/AH.
- **My errors:** the first draft's interpolation test used functions built to satisfy the bound (circular); replaced by generic separately convex functions compared with their own corner interpolation.
- **Script:** tools/rh_7_71_score_bound.py (log in logs/). No gap.

## Round 178 — RH Lemma 7.32 (charges and the Gaussian estimate (7.19)): the identities in its proof

- **Grep first:** no earlier script on Lemma 7.32.
- **Checked:** the midpoint identity N = M² + δ² that the proof calls Euclidean holds exactly for two flags, computed in their common apartment on subspaces of F₂³ and F₂⁴ (500 pairs), because the apex and both flags lie in one flat apartment; for a third flag outside it only the CAT(0) inequality holds, and it is strict in 324 of 500 cases (control), so the proof needs the two-flag setting it uses. The charge matrices A[[1, −εu], [−εu, u²]] with A = 1/(2κ), u = κ/h are rank-one positive semidefinite. N − δ²/2 − Mp − (N − p²)/2 = (M − p)²/2. The limit (Au²/2)((1+h²)² − 1) → κ/2, the coefficient algebra (1 + A) − (A − κ/2) = 1 + κ/2, and the rearrangement to (7.19), E‖P_x‖² ≤ (1 + 2/κ)E⟨P_x, P_T⟩ − (2/κ)e(T,T). The change of e per unit mass κγ².
- **Read:** the separate formal copies for the mixed degree, the integral version by L¹ approximation and the gap inequality, the grading refinement with X + εI, the bound ‖B‖ ≤ ‖P_x‖ + AM, and the change of variables that handles singular covariance.
- **My errors:** none.
- **Script:** tools/rh_7_32_gaussian_estimate.py (log in logs/). No gap.

## Round 179 — Ш Def 3.20, Lemma 3.22, Example 3.23 (Gaussian family, reading flags) and Def 13.3 (ray certificate)

- **Grep first:** the Def 13.3 in rounds 125 and 137 is the BSD paper's cone; no earlier script on Ш §3.6 or Ш §13.1.
- **PDF image:** the extracted text of Def 13.3 reads "c = log 2" with a stray √; the page image (p. 350) shows c = √(log 2). This matches Def 3.20 (norm scaled by √(log 2)), line 366 (variance d log 2) and the proof's own "√(log 2) times the norm" in the score tests.
- **Checked:** reading flags modeled by entropies (pairing I(x;y), squared distance H(x|y) + H(y|x), natural logs). Lemma 3.22's three formulas hold exactly on 20 random recodings; on one recoded apartment the Gram of readings is log 2 times the Euclidean Gram of block indicators. Example 3.23: the stated pairing and distances hold, and the Gram of z, b, t = z + b, (z, b) has a negative eigenvalue (−0.21), so these flags have no common Gaussian realization, as the example says; without t it is positive semidefinite (control). The same over Z/4 with log 4. The constant: c = √(log 2) gives ‖F‖² = H for indicators; c = log 2 would not. A Gaussian process X_v = c⟨v, G⟩ meets the score, distance and permutation tests of Def 13.3. Proof steps: W₂² of a mixture against a fixed Gaussian is at most the average W₂² (30 cases, strict each time); (x − y)² ≤ 2f²|x − y| on [−f², f²]; the quantile coupling's E|X − Y| equals ∫|F − G|.
- **Read:** the Lindeberg replacement with Σ|aᵢ|^q ≲ f^{q+1}J^{1−q/2}, smoothing the half-line indicator, and the description-length condition on packet permutations (Example 13.4).
- **My errors:** used np.trapz, removed in this numpy; switched to np.trapezoid.
- **Script:** tools/sha_3_13_gaussian_flags.py (log in logs/). No gap.

## Round 180 — RH Def 7.34 (Lorentz product, future cone), the direction-independence of B(p), and Thm 7.37's moment bound

- **Grep first:** the "Def 7.34" of rounds 169–170 is the Ш paper's; no earlier script on RH Def 7.34, (7.24)–(7.25) or Thm 7.37.
- **Checked (5000 random cases each, 0 < κ ≤ 1):** m²/2 = m_a m_b − κm_z², the parenthesis of (7.23). A unit future vector has p_a p_b = ½ + κp_z² > κp_z² ≥ κ²p_z², so p·c is a positive definite test. p·h ≥ 0 on the closed future cone (control: the past cone gives p·h < 0 every time), and q·p > 0 for unit future q, p. The key step of the independence proof: r − sp with s = q·r/q·p is Lorentz-orthogonal to q and has square ≤ 0, hence r²/2 ≤ s p·r − s²/2; with the z-sign flipped (signature (2,1)) the complement is not negative and the step fails (control, 1173 of 2000). q = (1, 1, 0)/√2 is a unit future vector with 2V(q) = V[x]+Y. A charge translates means along p and leaves m² − (p·m)² unchanged. (m_x, m_Y, m_xy) from a PSD matrix lies in the closed future cone for κ ≤ 1 (control κ > 1 leaves it). Thm 7.37's ‖c(xᵢ, y′ᵢ)‖_{L^j} ≤ 5j: degree-2 Gaussian chaos with unit L² norm has L^j norm ≤ j − 1 (exact for g₁g₂, Monte Carlo for random bilinear forms at most 0.08 of 5j), so the stated constant has room.
- **Read:** the refinement by slope windows that makes V(q) small, the timelike-charge step (superadditivity on the common grid and the ½t²‖F′‖² term), the limit to null charges, the optimizer degree bound as t ↓ 0, and Def 7.36's three hypotheses with Theorem 7.37's statement. The rest of Thm 7.37's proof (the coupling of samples with independent and equal coefficients) is read only.
- **My errors:** none.
- **Script:** tools/rh_7_37_lorentz.py (log in logs/). No gap.

## Round 181 — Tate paper §13.2 (Lemmas 13.7 and 13.12, identity (13.1)): the leading-coefficient bookkeeping

- **Grep first:** PROOF_MAP listed Tate §13 as untouched; no earlier script.
- **Checked:** the three degrees of Lemma 13.7's Euler characteristic on integer models. Degree 0: for finite-order γ on Z^n (cyclotomic blocks conjugated by random unimodular matrices, 30 cases), M^γ ∩ (1 − γ)M = 0 and [M : M^γ + (1 − γ)M] = |det′(1 − γ)| = |det′(1 − γ⁻¹)| > 0, so R is the index and is unchanged on replacing Φ by γ; the full det(1 − γ) vanishes (control). Finite groups: invariants and coinvariants of an automorphism of (Z/m)² have equal order (36 cases). Divisible part: the kernel of 1 − γ on (Z/l^k)² stabilizes at l^{v_l det(1−γ)} (34 cases). Degree 2: #E(F_p) = det(1 − F). Lemma 13.12 and (13.1) on a constant curve E₀ × F_p(t) for p = 5, 7, 11: the Euler product over the places of P¹ equals 1/(P₀(t)P₀(pt)) exactly to degree 8, so M = 0, N = 1, h = 0 and d = b − χ − h = 0, and L(A, 1) = q/#E₀(F_q)², which is q^{χ+d}R#D^γ/#T(k₀)².
- **Read:** Prop 13.2 (closed immersion into a Jacobian via Koszul vanishing; Ш(J/K) ≃ Br(Y) by Artin–Grothendieck), the duality over the good-reduction locus, the Weil-étale integral duality, §13.3 deformations of torsors and §13.4's correspondence on the surface. The identity d = b − χ − h is the paper's own derivation from (13.4); the published route (Lai–Longhi–Suzuki–Tan–Trihan, assuming finiteness, now supplied by Prop 13.2) gives the same identity.
- **My errors:** the first draft multiplied the Euler factors one place at a time (millions of places at degree 8) and never finished; replaced by binary powering. Removed junk lines from that draft and made the divisible-group test check the exact order.
- **Script:** tools/tate_13_leading_coefficient.py (log in logs/). No gap.

## Round 182 — Tate Lemma 13.12 and (13.1) on a nonconstant curve: the Legendre curve over F_p(t)

- **Grep first:** round 181 tested only a constant curve, where most terms vanish for trivial reasons.
- **Checked:** for y² = x(x − 1)(x − t) over F_p(t), p = 3, 5, 7, the Euler product over every place of P¹ (good places by point counts in F_{p^n}, implemented from scratch; split or nonsplit multiplicative factors at t = 0, 1 read from the node; factor 1 at the additive place ∞) equals 1 exactly to degree 4 (p = 3, 5) and 3 (p = 7). So L = 1 and Lemma 13.12 holds with M = 0, T = 0, N = 1, h = 0. The wrong sign at t = 0 breaks this (control). The discriminant valuations are 2, 2, 8 (the model at ∞, Y² = X(X − s)(X − s²), is minimal since 8 < 12), so deg ω = 1, χ(B, Lie A) = 0, and (13.1) and d = b − χ − h give d = 0 and #D^γ = 1, consistent with L(A, 1) = 1.
- **Read:** nothing new beyond round 181.
- **My errors:** removed two junk expressions from the first draft.
- **Script:** tools/tate_13_legendre.py (log in logs/). No gap.

## Round 183 — Tate Cor 14.1: the Artin–Tate formula as printed at the end of §14, on products of elliptic curves

- **Grep first:** round 37 read Cor 14.1's reductions (Morrow, Ambrosi, Kummer); the printed Artin–Tate display had no test.
- **Checked:** for Y = E₁ × E₂ over F_p (p ≤ 23, all 717 pairs of distinct Frobenius traces a ≠ b, from point counts): ρ = 2 with fiber intersection matrix [[0, 1], [1, 0]] of determinant −1 = (−1)^{ρ−1}, as the proof's index-theorem sign says; χ(O_Y) = 0, dim Pic⁰ = 2, so the display gives #Br(Y) = q·∏(1 − αᵢβⱼ/q), which equals (a − b)² exactly, an integer square every time. Controls: with exponent 0 in place of χ − 1 + dim Pic⁰ the value is not an integer unless p | a − b; with exponent 2 it is never a square. For E × E, assuming End = Z[π] (rank ρ = 4, |det| = |disc Z[π]| = 4q − a²), the formula gives #Br = 1.
- **Read:** Morrow's reduction to surfaces (Lefschetz pencil choice, Katz–Messing multiplicities, the lifting criterion), the descent over finitely generated fields, the one-cycle case by hard Lefschetz, semisimplicity at roots of unity, and the appeal to Milne's Theorem 6.1 (with Illusie for characteristic 2).
- **My errors:** the first exponent-0 control counted the 12 pairs with p | a − b as failures; those give integers, so the control now says so.
- **Script:** tools/tate_14_artin_tate.py (log in logs/). No gap.

## Round 184 — Ш §§16.1.3–16.1.4 (Defs 16.3–16.6, Example 16.7): slot slopes and shell integrals

- **Grep first:** round 172 covered §16.3 (valuation lengths, node length in a discrete Witt model); §16.1's shell integrals had no script.
- **Checked (numerical integration over the shell 1 < r < p, 40 random bands, p ∈ {2, 3, 5, 7, 11}):** Def 16.3's slope ν = t∫_I d log s/s = t(1/a − 1/b). Def 16.4: with the band cap λ ≤ .58 < log 2 ≤ log p at most one shift j has p^j r ∈ I (a band wider than log p has two shifts somewhere, control 40 of 40). Def 16.5: the module length ND·nt·nhρ integrated against dr/r² and normalized gives hµ on the station. Example 16.7: for I′ = p^d I the node length ∫tt′min(g_j, g_{j+d})dr/r², summed over shell pieces, equals tt′p^{−d}log p ∫_I d log s/s. The prefix identity of §16.1.3 (weights = products of the preceding bases) is a bijection onto [0, ∏b) and the widths add.
- **Read:** Def 16.1's hypotheses, the matrix width bounds of Def 16.2, the canonical bundle S[w] with deg S[w] = wν + Δ and −µν ≤ Δ ≤ Ctν log(2/λ), Def 16.6's product tower and long bars, and Def 16.8's realization requirements.
- **My errors:** none.
- **Script:** tools/sha_16_1_shell_integrals.py (log in logs/). No gap.

## Round 185 — Ш §17.1 (Thm 17.5's distance identity, Def 17.9 grading, Example 17.10, meets, graded costs)

- **Grep first:** round 173 covered §17.2 (Lemma 17.11); §17.1 had no script. Round 158 checked pair masses by inclusion–exclusion in BSD's own flag calculus, not this grading.
- **Checked (subspaces of F₂^{2k} = A ⊕ B, k = 2, 3; 600 random triples):** the packing distance d = |U + V| − |U ∩ V| is additive on direct sums, so the normalized distance at a parent is the lane-weighted mean of the children's (the telescoping step of Thm 17.5's uniqueness). Def 17.9: |U| = |pr_A U| + |U ∩ B|; the children of U ∩ V lie in the intersections of the children, so |U ∩ V| ≤ |pr_A U ∩ pr_A V| + |U ∩ V ∩ B| and grading contracts |U| + |V| − 2|U ∩ V| (strictly in 103 of 600). Example 17.10 exactly (diagonal and first summand meet in 0, both grade to (A, 0)). The binary-meet deficit bounds max ≤ deficit ≤ sum. For two flags (400 pairs): grading at one splitting keeps inclusions, the leaf tables keep the root's marginals and have joint upper tails at least the root's, and both the squared and the absolute cost of the leaves add to at most the root's; with oppositely ordered weights the comparison reverses in 233 of 400 (control), so the monotone-weights hypothesis is used.
- **Read:** the binary-splitting construction, independence of the bit order by adjacent exchanges, equivariance by the Beneš decomposition into O(k) swap layers, padding to dyadic sizes, exactness on PP operations (Def 17.7, Example 17.8), and §17.1.7's change of scale.
- **My errors:** removed two dead lines from the random-flag generator.
- **Script:** tools/sha_17_1_grading.py (log in logs/). No gap.

## Round 186 — Ш Thm 17.5 (existence): equivariance by the Beneš decomposition, and bit-order independence

- **Grep first:** no earlier script on §17.1.4.
- **Checked:** the proof's construction implemented as written (pair inputs and outputs along one bit, colour the edges of the degree-two bipartite multigraph alternately around each cycle, one swap layer on each side, recurse on k − 1 bits) reproduces every permutation of 2^k lanes: exhaustively for k = 1, 2, 3 (40320 permutations at k = 3) and 200 random ones each for k = 4–7, always with exactly 2k − 1 layers, each a set of swaps along a single bit, so O(k) as stated. Packing by binary splitting along the bits in any order gives the same root (the length formula's lane-weighted mean), and a one-bit swap layer preserves it. Control by breadth-first search: 2k − 2 layers reach only 20 of 24 permutations at k = 2 and 38016 of 40320 at k = 3, so the layer count is not slack.
- **Read:** the adjacent-exchange argument for bit order (at most k² exchanges, a moderate number), the distance telescoping that turns each step into equality of root cuts, padding by zeros to a dyadic size and projecting back.
- **My errors:** the first control (counting one-layer permutations) was only arithmetic; replaced by the breadth-first search.
- **Script:** tools/sha_17_5_benes.py (log in logs/). No gap.

## Round 187 — Ш Thm 17.15 (matrix invariance): the leakage estimates in the proof

- **Grep first:** no earlier script on §17.3; round 169's leakage is Ш §7.3.7's (Def 7.24), a different quantity.
- **Checked (cuts = subspaces of F₁₀₁ⁿ, scalars = linear maps, L(f) = dim((fC + C)/C)):** leakage is subadditive under sums and composites (60 cases with leakage 0–2 built in). The block lower-triangular map with diagonal D = q!p(x) and subdiagonal E has leakage at least qL(D) on C^{⊕q}, the telescoped |I_j| − |I_{j−1}| ≥ L(D) bound (q = 2–4); q(L(D) + 1) fails as a lower bound in 56 of 60 (control). Symbolically, in Taylor coordinates about x the degree-j coefficient of p(z)Y(z) is p(x)Y_j + p′(x)Y_{j−1} (q ≤ 5). The scaled Lagrange basis q!ℓᵢ = (−1)^{q−i}C(q, i)∏_{j≠i}(z − j) is integral and interpolates q!f for deg f ≤ q (q ≤ 8). The replacement factor ((q + 1)/q)^q < e, so q replacements cost a bounded factor, a polynomial in q as claimed.
- **Read:** the modular matrix action at width a (lifts, radix compatibility, composition), the generator tests (1)–(2) and their necessity, small integers acting with zero leakage and invertibly (odd part a unit mod R^a, power of two through the radix shift), and the remark that 2^{ab} is not an external iteration of doublings.
- **My errors:** cleaned two confused sentences from the docstring.
- **Script:** tools/sha_17_15_leakage.py (log in logs/). No gap.

## Round 188 — Ш Prop 15.21 (optimization over nested cuts): the leakage part of the score B

- **Grep first:** no earlier script on Ш §15 (the only other "15.21" in this file is SA's Cor 15.21, in an earlier citation audit).
- **Checked (subspace lattices over F₂; h and D not modelled):** the leakage term X ↦ Σ_f |(X + fX)/X| is submodular, so −e²¹ times it is supermodular as the proposition needs, nonnegative and zero at 0 and on the whole object (exhaustive over all 67 subspaces of F₂⁴ for 15 endomorphism lists); it is additive on external direct sums. Splitting a cut into its projection onto a subword and its kernel on the complement never increases the leakage when f acts tape by tape (600 cases in F₂⁴ and F₂⁶), so each split score is at least the original; a block-mixing map increases it in 300 of 600 (control). The shear by the identity between two copies of the same tape preserves the score; when the two copies carry different endomorphisms the shear changes it in 60 of 300 (control), which is why the proposition requires the arrows to intertwine the lists.
- **Read:** the transport of cuts to critical sections by regrouping kr radix digits into r blocks of k, the score D through evaluation at critical width, monotonicity of W + kh, and §15.4.1's descent of the degree calculus (the rebate with coefficient one once h(X) is Middle-moderate).
- **My errors:** the draft's fifth check only confirmed that a finite maximum exists, which says nothing; removed. Fixed a duplicated line and a wrong comment on the shear's direction.
- **Script:** tools/sha_15_21_scores.py (log in logs/). No gap.

## Round 189 — Ш Thm 14.1 (activation cost): bin separation, Example 14.2, window bookkeeping

- **Grep first:** no earlier script on Ш §14.
- **Checked:** the bin-separating scores (x: 2cz, y: 2c′z − c′², probe: 2cz − c²) with momentum addition give slot scores minus probe score = (z_y − c)² − (z_y − c′)² exactly, positive across bins whenever z_y is nearest c′ and identically zero within a bin (2000 random layouts). Example 14.2's six pairs for (U, V) = (3, 2), and in general each input index occurs V times and each output index U times, with overlapping subintervals (U, V ≤ 8). The shrink loss 1 − (1 − σ)^{p+1} ≤ (p + 1)σ, and with σ = e₁₀⁻¹ + 2E/t the multiplier width ca(1 − σ)(t + ξ) lies in (0, cat] for |ξ| ≤ E < t; without the 2E/t correction it can exceed cat (2735 of 5000, control). The separable convex piecewise-affine X-scores: on each box interior its own piece strictly dominates every other (300 random functions, up to 3 axes). The group sizes give M/L = (m/l)(V/U)^k = 1 + t rows per column for k = g + 1, as the Wishart condition with B/A = 1/t needs (bookkeeping only).
- **Read:** the box localization of the vertical share δ, the Wishart penalty comparison (log Q ≥ .9e⁸ against the volume ratio), the gradient distribution over [1, H′]^k with each row–column pair used once, and the final loss estimate (1 − U/H′)^k.
- **My errors:** none.
- **Script:** tools/sha_14_1_activation.py (log in logs/). No gap.

## Round 190 — Ш §13.2.5, "Overlap forced by the Fano plane"

- **Grep first:** no earlier script on §13.2.
- **Checked:** the step's final contradiction is the classical fact that the Fano plane has no linear realization when 2 is invertible. Exhaustive search over P²(F_p) with the coordinate vectors fixed to the standard basis: a realization with all seven Fano lines collinear exists over F₂ (exactly one) and none exists over F₃, F₅ or F₇, so the invertibility of two that the proof uses is exactly what is needed (F₂ is the control). The paper's diagonal argument symbolically: x + y − z kills the 101 and 011 diagonals and doubles the 110 diagonal, and the 110 diagonal lies in the sum of the other two over F₂ but not over Q. The additivity C_{U+V} = C_U ⊕ C_V for independent U, V holds for the span assignment (129 pairs).
- **Read:** the choice of a threshold θ ∈ (.3, .7) with no atom in standard part, basis independence of C_U up to infinitesimal lattice distance, the reading rectangle and quadrilateral gap, the Serre quotient by infinitesimal length, and the sector construction (Def 13.13) with the L^q bound O(j^{3/4}).
- **My errors:** removed a duplicated line and a dead expression from the draft.
- **Script:** tools/sha_13_fano_overlap.py (log in logs/). No gap.

## Round 191 — RH Lemma 6.62, first bullet: h⁰(Θ_A) = det A on E²

- **Grep first:** round 116 (tools/rh_662_jet_flag.py) checked Def 6.61's jet flag and Lemma 6.62's jet orders; the first bullet's section count had no script.
- **Checked:** the intersection number (v*O)·(w*O) equals the degree det(v, w)² of the isogeny (v, w): E² → E², counted as the kernel of M ⊗ I₂ on (Z/N)⁴ (40 random pairs). Riemann–Roch on an abelian surface then gives χ(L_A) = L_A²/2 = Σ_{i<j} det(vᵢ, vⱼ)², which equals det(Σ vᵢvᵢᵀ) = det A by Cauchy–Binet (500 random integral expansions); the value does not change when the expansion is reordered or re-signed, and a single rank-one piece gives det A = 0 (no ample line). This is classical and confirms the statement's normalization, nothing deeper.
- **Read:** the diagonalizing isogeny, vanishing of higher cohomology by pullback along [m], the Hermitian case over Q(i) with the degree |z|², and the remaining bullets of Lemma 6.62 ((6.18)–(6.21)).
- **My errors:** none; the expansion-independence check is weak (reordering and signs only), and I say so here.
- **Script:** tools/rh_6_62_section_count.py (log in logs/). No gap.

## Round 192 — Ш Thm 18.5 (simultaneous intervals): the minimax step

- **Grep first:** no earlier script on Ш §18.
- **Checked:** for any distribution q on m slots, aⱼ = ⌈Qqⱼ/2⌉ has Σaⱼ/Q ≤ ½ + m/Q < 1 when Q > 2m, and completing it and averaging with the uniform vector gives a menu row with ρᵢⱼ ≥ qⱼ/4 (2000 cases); with Q ≤ 2m there can be no room (825 of 2000, control). In the paper Q ≍ e_{.5} while m is polynomial in B₀ ≍ e_{.48}, so Q > 2m holds with room. Hence Σqⱼuᵢⱼ ≤ 4·3000 = 12000, and 4·3250 = 13000 internally. On 60 random instances built from the full menu (all denominator-Q vectors averaged with uniform, rows scaled so Σρᵢⱼuᵢⱼ ≤ 3000), the LP minimax value is at most 12000 (largest 1734); a basic optimal π has at most m + 1 nonzero weights (Carathéodory), discarding weights below 1/(2(m + 1)) removes at most half the mass, and after renormalizing every column is at most twice the optimum.
- **Read:** the weighted product of diagrams (weights cᵢ = πᵢ/Lᵢ, sums with both universal properties, faithful local length), and §18.4's preservation of the joint flag laws under the product.
- **My errors:** none.
- **Script:** tools/sha_18_5_minimax.py (log in logs/). No gap.

## Round 193 — Audit: which of BSD's citations of the Ш paper land in scripted sections

- **Checked:** tools/bsd_sha_import_coverage.py reads BSD's 258 bracketed citations of [34] (hyphenation undone) and classifies each by a hand-kept table of the Ш sections scripted in rounds 84–192. 123 (48%) land in scripted sections, 61 (24%) name all of §7.3 or §7.5, of which §§7.3.6–7.3.8 and 7.5.3–7.5.4 are scripted, and 74 (29%) land only in read sections. Tonight's rounds 179–192 moved §§13.1/13.3, 14, 16.1, 17.1, 17.3/17.5/17.15 and 18.1/18.5 from read to scripted; 69 of the 258 citations land there and in no earlier-scripted section. The most-cited read-only locations are §7.3.4 (5), §7.5.5 (5), §7.5.6 (5), §§15.2–15.3 (8), §17.4 (3), §§7.3.1, 7.3.3 (6) and §10.2 (3).
- **Read:** nothing new.
- **My errors:** the first version did not undo line-break hyphenation ("Sec- tion") and missed nested locations; fixed by normalizing the text and matching section-number prefixes.
- **Script:** tools/bsd_sha_import_coverage.py (takes the BSD text path; log in logs/). An audit, not a gap test.

## Round 194 — Ш §7.3.4 (linear systems on direct sums; BSD cites it 5 times, the most-cited read-only spot of round 193)

- **Grep first:** round 168 noted §7.3 was untouched apart from Lemma 3.12 before rounds 168–171, which covered §§7.3.6–7.3.8; §7.3.4 had no script.
- **Checked:** the triangular rank bounds rank T_{≤i} − rank T_{≤i−1} ≥ rank Tᵢᵢ and rank T ≥ Σ rank Tᵢᵢ for block lower-triangular matrices over F₇ with rank-deficient diagonal blocks (300 cases); an upper-triangular matrix with zero diagonal blocks has positive rank in 295 of 300, so the bound only speaks about the diagonal (control). The partial-product system p₀ = id, pᵢ − fᵢpᵢ₋₁ = 0 has identity diagonal, is invertible, and its unique solution is the list of products, with split lists agreeing. The Horner action of integers and the carry argument for additivity: Eᵢ = Wᵢ − Uᵢ − Vᵢ − cᵢ·id has E₀ = 0 and Eᵢ = 2Eᵢ₋₁ with carries in {0, 1}, so all Eᵢ vanish (300 integer pairs acting on random integer matrices). Directed loss and discrepancy: ρ(A, B) = r(A | B) + r(B | A) on all pairs of subspaces of F₂⁴, and the directed triangle inequality on 20000 random triples.
- **Read:** matrices between legal sums via the two universal properties, the direct-sum functor as left and right adjoint to repetition, PP formulas on a common epimorphic cover (Def 7.11), and the extension of the action to short rationals on objects where integers act invertibly.
- **My errors:** none.
- **Script:** tools/sha_7_3_4_linear_systems.py (log in logs/). No gap.

## Round 195 — Ш §7.5.5 (reduction at places, separation with rebate; cited by BSD 5 times)

- **Grep first:** rounds 168–171 covered §§7.5.3–7.5.4 and §7.3; §7.5.5 had no script.
- **Model:** an honest arithmetic one. Subspaces X ⊂ Qⁿ with lattices X ∩ Zⁿ, reduction modulo p with bars of duration 1, degree d(X) = −log covol(X ∩ Zⁿ), A the first a coordinates and f the projection to the rest (60 random lattices, with diagonal scalings so that f(X ∩ Zⁿ) is often imprimitive).
- **Checked:** the defect δ_p = dim red_p(fX) − dim f(red_p X) is ≥ 0 and equals the excess of the local kernel over the reduced global kernel, the identity the text uses to feed the rebate into supermodularity. Separation with rebate, d(X) + Σ_p δ_p log p ≤ d(X ∩ A) + d(fX): δ_p is the number of invariant factors of f(X ∩ Zⁿ) divisible by p, so Σδ_p log p ≤ log I with I the saturation index, and d(X) ≤ d(X ∩ A) + d(fX) − log I because the projection is norm-decreasing on X/(X ∩ A). The rebate is positive in 49 of 60 cases, so the axiom has content here. Strictification: red(X ∩ Y) ⊆ red X ∩ red Y, so Δ contracts under reduction (100 pairs, p = 2, 3, 5).
- **Read:** Def 7.52's weighted tests and shift action, the tower axioms on bars, Def 7.53's mixture of local categories, and the specialization of integral maps through the graph's source projection.
- **My errors:** my first version asserted that the gap equals log I exactly; that holds only when the kernel and the projection are orthogonal, which the coordinate projection is not on X. The correct statement, gap ≥ log I ≥ rebate, is what the axiom needs and what now passes. Removed two dead lines.
- **Script:** tools/sha_7_5_5_rebate.py (log in logs/). No gap.

## Round 196 — Ш §7.5.6 (degree change under simultaneous lattice modifications; cited by BSD 5 times)

- **Grep first:** no earlier script on §7.5.6.
- **Model:** as in round 195 (X ⊂ Qⁿ = A ⊕ B, degree −log covol), with the old lattice Zⁿ replaced by M·Zⁿ for M block diagonal in GL(Z[1/p]), a modification at one place that respects the direct sum as Def 7.55 requires. The index of a subobject Y is i_Y = v_p(covol(Y ∩ Zⁿ)/covol(Y ∩ MZⁿ)), so d_new(Y) = d(Y) + i_Y log p; K = X ∩ A, Q = pr_B X, and the projection defect is the index I of f(X ∩ L) in Q ∩ L_B.
- **Checked (exact rationals, 44 modifications with nonzero indices, p = 2, 3):** v_p(I_new) + i_X − i_K − i_Q = v_p(I_old), and the prime-to-p parts of I_new and I_old agree. This is the paper's δ_new + i_X − i_K − i_Q ≤ δ_old, with equality when both defects are measured on the full p-adic bar (there k = δ_old in the proof's rank–nullity count). Separation with rebate therefore survives the modification. Flipping the sign of i_X breaks the identity in 38 of 44 (control). A suffix shift by t changes the index by −t·dim, as the text's "−tℓ(X)" says.
- **Read:** Def 7.54's windows and modified towers, commutation of modification with intervals, successive modifications telescoping, poles of the identity as the integral of the source lattice modulo the intersection, and modification in the mixture of Def 7.53.
- **My errors:** the draft crashed on one-dimensional blocks (no unimodular shears exist there); fixed, and raised the sample count so that 44 cases survive the filter on degenerate X.
- **Script:** tools/sha_7_5_6_modification.py (log in logs/). No gap.

## Round 197 — Ш §15.2 (proof of the interpolation theorem): the change-of-basis bound and signed residues

- **Grep first:** round 188 covered Prop 15.21 only; §15.2 had no script.
- **Checked:** ‖C ⊗ I_N‖_∞ = ‖C‖_∞ for N = 1–6, so the number of lanes does not enter; for rectangular operators T on D·N₁ × D·N₂ lanes and T′ = (C⁻¹ ⊗ I)T(C ⊗ I), the log of the largest row norm clipped below at one moves by at most log⁺‖C‖_∞ + log⁺‖C⁻¹‖_∞ (400 cases, scales 10⁻³ to 30). The same bound fails for the smallest row norm in 3 of 400 cases (control), so it is a statement about the largest row, as used. Residues modulo m > 2B determine the signed outputs in [−B, B], and modulo 2B they do not (control), which is the paper's reason that cyclic residues determine signed outputs once the modulus bits exceed the output size.
- **Read:** the normalization of entropy and height by nSWV and n²SWV, the transfer of bounded-type assertions about the pressure construction, §15.2.1's local equations by branch, and §15.2.2's probes on digits.
- **My errors:** removed an unused line; reworded the control's description to say what it shows.
- **Script:** tools/sha_15_2_basis_change.py (log in logs/). No gap.

## Round 198 — RH Lemma 6.62, third bullet: the join of packets at distinct labels

- **Grep first:** round 116 checked the jet orders at one point and round 191 the section count; joins over several points had no script. The script reuses round 116's Taylor-expansion code.
- **Checked:** over F₁₀₀₉ on y² = x³ + 2x + 5, for 2 or 3 distinct points and depths cᵢ, the span of the first cᵢ Taylor functionals at each point on L(n[O]) has rank min(n, m), m = Σcᵢ, except that at m = n it is n − 1 exactly when Σcᵢ Rᵢ = O, as Riemann–Roch predicts (300 random joins, all as predicted). Choosing the second point so that c₁R₁ + c₂R₂ = O with c₁ + c₂ = n forces the drop to n − 1 every time (25 cases, control). After normalization (n = wK, depths cK, K → ∞) the one-dimensional exception is negligible, which is the paper's min(w, c).
- **Read:** the reduction of packets at good places to the image of the transposed model Taylor map, and the archimedean change of coordinates behind (6.20)–(6.21).
- **My errors:** none.
- **Script:** tools/rh_6_62_packet_join.py (log in logs/). No gap.

## Round 199 — BSD's restatements of the Ш ray certificate (Defs 3.63, 4.41) against Ш Defs 13.2–13.3 (by hand, page images)

- **Grep first:** round 179 checked Ш Def 13.3 itself; BSD's four uses of [34, Def 13.3] had not been compared with it.
- **Checked (BSD p. 87 read from the page image, since the extracted text again drops the root):** BSD Def 3.63 puts f = Q(4) and c = √(log 2), the same constant as Ш Def 13.3 and Def 3.20; Def 4.41 states the Gaussian test with standard deviation √(log 2)‖v‖₂. The other parameters agree: working packets of ⌈Q(1.17)⌉ blocks of ⌈Q(1.16)⌉ bits, Ω of lists of ⌈d^{.000003}⌉ = ⌈d^{3α}⌉ packets with α = .000001 and one inert bit each, the mesh 2^{−⌈20 log₂ f⌉} on [−f, f] and [−f², f²], the tolerance f⁻⁸, the permutation test on bit positions, and the description-length bound f with complementary bits for negative indicators. Ш certifies the tests through e₅ (Thm 18.5(2)); BSD reads them "through Deep", with Deep = e₂, and BSD p. 89 notes that errors negligible at e₅ are negligible at Deep, which is the right direction (e₅ ≫ e₂). Its side claims also check: b = ⌈n/log 2⌉ exceeds every Deep-moderate number since log n ≥ (log d)^{99} ≫ (log d)², and a radix digit has width b log 2/n ∈ [1, 1 + log 2/n].
- **My errors:** none.
- **Script:** none (a reading round). No gap, no mismatch.

## Round 200 — BSD's restatement of the Ш slot bounds (Def 3.30, (3.12)) and its short-band rounding step (p. 106)

- **Grep first:** round 184 checked Ш's own slot formulas; BSD's restatement and its rounding argument had no check.
- **Restatement:** BSD Def 3.30 and (3.12) match Ш Def 16.3 and Thm 18.10(1): cap in [.54, .58] (0.54 in Thm 3.80(1), so wrappers stay below .56), µ = tλ, ν = t∫_I s⁻¹ d log s = t(1/a − 1/b), deg S[w] = wν + Δ with −µν ≤ Δ ≤ Ctν log(2/λ), and the mixed-radix prefix identity.
- **Page image:** the extracted text of p. 106 says the rounding changes x = √λ "by at most δ"; the page says √δ, which is the correct bound (with "δ" it would be false for small δ, control: 2033 of 5000 random cases).
- **Checked:** the derivative of (1 − e^{−x²})log(2/x²) is 2xe^{−x²}log(2/x²) − 2(1 − e^{−x²})/x (symbolic), tends to 0 at 0 and is at most 1.15 in absolute value on (0, √.58], so the upper bound is uniformly continuous in √λ; ν = t(1 − e^{−λ})/a; √(λ + δ) − √λ ≤ √δ; the twist by 2^h with h nearest nz/log 2 is within log 2/(2n) of z; and the bound function moves by O(√δ) even for very short bands.
- **My errors:** none.
- **Script:** tools/bsd_3_short_band_rounding.py (log in logs/). No gap.

## Round 201 — BSD's uses of Ш Thm 17.5 and Thm 17.15 (by hand)

- **Grep first:** rounds 185–187 checked Thm 17.5 and Thm 17.15 in the Ш paper; their seven uses in BSD had not been compared with the statements.
- **Checked:** BSD's restatement that a pack's length is the mean of the one-lane lengths, with children of lengths x, y in units v, w giving (vx + wy)/(v + w) in the parent unit, is Ш Example 17.6's rule and the length formula of Thm 17.5; round 186's script already confirms that any splitting order gives the lane-weighted mean. BSD's "packing first within each block and then across blocks, by rectangular associativity and equivariance" is Ш's grafting remark after Example 17.6 together with the Beneš equivariance (round 186). The "merges" of signed partial permutations are Ш Example 17.8. For Thm 17.15 BSD says outright that deducing naturality from it would need a larger ambient budget (Ш's hypothesis that the original cut contain the square of every element of the smaller cut) and uses its own Theorem 3.50 instead, so BSD does not lean on 17.15's budget at that point.
- **My errors:** none.
- **Script:** none (a reading round). No gap, no mismatch.

## Round 202 — BSD Lemma 3.27 (cost comparisons on a feasible system): its numbers and the Brouwer step

- **Grep first:** found while auditing BSD's uses of Ш Def 7.5 (which Lemma 3.27 restates correctly: compact convex domain, closed convex constraints, continuous affine queries); no earlier round on Lemma 3.27 (the "(3.27)" of round 133 is an RH display, and round 21's is RH Thm 3.27).
- **Checked:** the margin behind (3.10): with costs in [1, M] and a uniform choice among the (i, xᵢ) mixed in with probability ε/(8M), the separated inequality keeps the factor 1 + ε/2 (20000 random cases, smallest margin 0.46ε). With δ = ε/(100M) and 1 ≤ u ≤ M, (1 + ε/2)(u − Mδ) ≥ (1 + ε/3)u, and T = ⌈10 log(2M)/ε⌉ gives T log(1 + ε/3) ≥ Tε/4 > log M, so the iteration reaches u₀ > M. On 30 random finite instances, the map P ↦ (Pᵢ − (AP)ᵢ + (BP)ᵢ)ᵢ sends the product of simplices to itself (A is dominated by P and A, B give each task the same mass), and a fixed point with AP = BP exists (residual ≤ 7·10⁻¹⁵).
- **Read:** the construction of the random measures µ₀, …, µ_T with E‖µⱼ‖₁² ≤ 2 and E‖Bµⱼ − Aµⱼ₊₁‖₁ ≤ δ by independent groups of copies, the normalization Uᵢ = νᵢ/qᵢ with qᵢ ≥ p, and the support bound (rnM/ε)^{O(T)} that the hypothesis log R ≥ CT log(rnM/ε) pays for.
- **My errors:** removed an unused line.
- **Script:** tools/bsd_3_27_cost_comparison.py (log in logs/). No gap.

## Round 203 — BSD Lemma 3.19 (translations and two sections): the explicit identities

- **Grep first:** no earlier round names Lemma 3.19.
- **Checked:** the addition formula the proof uses for the ordinate, (Y(p − b) − Y(2b))² = A²(X(p + b) + X(p − b) + X(2b)) with A = X(p − b) − X(2b), on 999 cases over F₁₀₁, F₁₀₀₉ and exactly on rational points of y² = x³ + 17. X(u) − X(v) vanishes exactly at u = ±v, the divisor fact behind a_{2b}/a₀ = X(p − b + w) − X(2b) up to a constant. The reduction argument for test units: on y² = x³ + 17 modulo every prime q ≤ 43 (q ≠ 2, 3, 17) the order of every point divides #E(F_q) ≤ q + 1 + 2√q, which is why an auxiliary torsion component of prime-power order above #E(F_q) cannot be cancelled. These are classical facts; the round confirms that the lemma uses them with the right signs.
- **Read:** the height bookkeeping (constant line height h(z), pencil height h(2w)/2), the Bézout coefficients with loss 2H placed above 2 or 3, and the leading-coefficient comparison at p − b + w = 0.
- **My errors:** none.
- **Script:** tools/bsd_3_19_translation_tests.py (log in logs/). No gap.

## Round 204 — BSD Lemma 3.21 (evaluation on division points): the group theory of the proof

- **Grep first:** no earlier round names Lemma 3.21.
- **Checked (torus model E = R²/Z², ψ the quotient by ⟨(½, 0)⟩, φ = ψ ∘ [m/2]):** for m = 4, 8, 16, ker φ has order d = m²/2, lies in E[m] with index 2 (the two halves of each fiber), contains E[2], and its elements sum to zero, which is what makes Θ′(φt) = dΘ(t) isometric. For m = 6 (m/2 odd) it does not contain E[2] (control), so the lemma's power-of-two m matters. The m² solutions of ms = b map under ψ in pairs to d distinct points, as the proof's count of the αs needs. Fourier inversion on ker φ: its d characters form a d × d matrix with inverse (1/d) times the conjugate transpose, the factor 1/d the proof absorbs since log d = O(log L).
- **Read:** injectivity of evaluation at d slots by Riemann–Roch and the point-sum argument, the translation correction by H(r), the sections s_α and the line identification Θ′ + P′(α, u) + P′(ψp, u) = H(t) + P(p, ψ̂u), and the cardinal-section bounds.
- **My errors:** cleaned the docstring and comments of the draft.
- **Script:** tools/bsd_3_21_division_points.py (log in logs/). No gap.

## Round 205 — BSD Lemma 3.23 (collision depth): the ultrametric inequality and torsion separation

- **Grep first:** no earlier round names Lemma 3.23.
- **Model:** at a good prime p the depth of t_j − t_i behaves like the formal-group level k of the difference (v_p(x) = −2k, v_p(z) = k for z = −x/y). Points a R₁ + b R₂ (|a|, |b| ≤ 2) on y² = x³ + 17 at p = 5, 7, 11, 13, and on y² = x³ − 25x (rank 1, torsion T = (5, 0)) at p = 3, 7, 11.
- **Checked:** the ultrametric inequality δ_ik ≥ min(δ_ij, δ_jk) on all 48576 ordered triples (addition in the formal group, as the proof says), with v_p(x) = −2k and v_p(z) = k whenever the depth is k > 0; and torsion separation: no point is within positive depth of both Q and Q + T (1194 tests, 138 pairs with positive depth, so the test is not vacuous), because E₁(Q_p) has no torsion of order prime to p.
- **Read:** the adelic sum (3.8) Σ n_v δ_ij,v = h(t_j − t_i) + O((1 + log L)^C), the row transport with multiplier T, and the approximation of T through translation factors at kp.
- **My errors:** the first torsion test used y² = x³ − 4x, which has rank 0, so it tested nothing (0 tests, caught by the FAIL); switched to y² = x³ − 25x and added a non-vacuity check. Removed two dead lines.
- **Script:** tools/bsd_3_23_collision_depth.py (log in logs/). No gap.

## Round 206 — RH Def 6.59 (Zhang's metric on the origin line): the canonical height's normalization

- **Grep first:** round 116 read Zhang's metric without a numerical check; rounds 68–69 used heights on y² = x³ + 17 but not this normalization.
- **Checked (exact rationals on y² = x³ + 17, generators R₁ = (−2, 3), R₂ = (−1, 4)):** with ĥ the limit of h(x(2ⁿP))/(2·4ⁿ), the steps satisfy |h_{n+1} − h_n| ≤ C/4ⁿ with C < 0.4 (the 1/4 contraction applied to a bounded difference of metrics); ĥ(2P) = 4ĥ(P) and the parallelogram law hold to the accuracy of the limit (ĥ(R₁) ≈ 0.2274, ĥ(R₂) ≈ 0.7124 in this half-naive normalization); and |ĥ(P) − h(x(P))/2| ≤ 0.72 over all 24 points aR₁ + bR₂ with |a|, |b| ≤ 2, the "bounded amount" of the definition. With 2ĥ in place of ĥ the difference reaches 5.8 and grows with the height (control), so the paper's factor 1/2 is the consistent one.
- **My errors:** my first test asked for a difference ratio near 1/4 at every step, which the O(1) error term does not give; the right statement is the 4ⁿ-scaled bound now tested. The first run also took too long at |a|, |b| ≤ 3 with seven doublings; reduced.
- **Script:** tools/rh_6_59_canonical_height.py (log in logs/). No gap.

## Round 207 — BSD Lemma 3.24 (comparison by coordinate polynomials): the choice of shifts in step (2)

- **Grep first:** Lemma 3.24 appears in an earlier round only as a cited step; its shift choice had no check.
- **Checked (cyclic model of the q-power torsion, q = 5, 7, exponents 1 and 2):** with the first shift ab and the sum s₁ + s₂ = −db − z′ prescribed, full order of the first shift excludes exactly a ≡ 0 mod q and full order of the second excludes exactly one residue class, so for every d and z′ some a mod 35 works for both primes at once (exhaustive), as the proof's Chinese-remainder argument says. For q = 2 both classes can be excluded (control), which is why the auxiliary primes are 5 and 7.
- **Read:** the cancellation of mixed terms by theta factors with arguments uᵢpᵢ − uⱼpⱼ − b, the third line's class 2Θ(p) + P(p, ψ̂α + τ) via ker ψ = {0, τ}, and the coefficient and degree bounds (2)–(3).
- **My errors:** dropped a tautological "degree bookkeeping" check from the draft.
- **Script:** tools/bsd_3_24_shift_choice.py (log in logs/). No gap.

## Round 208 — RH Lemma 11.11 (short intervals; ASTRA_QUEUE item 3): subadditivity from submodularity, and positivity for (11.5)

- **Grep first:** round 14 settled Lemma 11.11's position uniformity (the translation rule) and checked the rest of the proof by hand; this round scripts the sorting and positivity steps, so it is partly a second pass.
- **Checked:** sorting the 2N values u/j, v/j decreasingly, the k-th value satisfies (u + v)/(k + 1) ≤ W_k ≤ (u + v)/k for k ≤ N and the count of entries ≥ x is min(N, ⌊u/x⌋) + min(N, ⌊v/x⌋) (5000 cases), exactly as the proof states. Sorting by pointwise max/min never increases the total cost for submodular functionals (max, and Σ√(KU) with K ≥ 0), which is the step that turns submodularity into subadditivity through the harmonic-sum limit; the supermodular (ΣU)² is increased every time (control, 300 of 300). For (11.5): if c ≤ H ≤ C and ‖T⁻¹ − 1‖ < c/(2C) in sup norm then T⁻¹H ≥ c/2, so f = M⁻¹T⁻¹H is positive and bounded, as used.
- **Read:** nonnegativity of A from ξ(P) ≥ −µ(P)ν(P) and Cauchy–Schwarz on a band of length < ℓ, the averaging operator T preserving restricted polynomials of degree ≤ n, the integral representation of R⁻¹H by translates of U, and (11.6).
- **My errors:** my first control (a sum of squares) is modular, not supermodular, so it could not fail; replaced by (ΣU)². Removed a dead expression.
- **Script:** tools/rh_11_11_short_intervals.py (log in logs/). No gap.

## Round 209 — RH Lemma 9.39 (invariant part of the phase; the remainder of ASTRA_QUEUE item 2): the frame-independence step

- **Grep first:** rounds 24 and 54 covered Props 9.29–9.30, 9.40 and Lemma 9.37; Lemma 9.39 had no check.
- **Checked:** the lattice step that makes the projections independent of the frame. If X₁ + X₁′ = T and (X₁ + X₂) ∩ X₁′ = 0, then by the modular law X₁ + X₂ = X₁ + ((X₁ + X₂) ∩ X₁′) = X₁, so X₂ ⊆ X₁: exhaustive over all subspaces of F₂⁴ (5028 triples meeting the hypotheses), with the modular law itself on 10260 triples. In the pentagon N₅, a non-modular lattice, the hypotheses hold with X₂ not below X₁ (control), so the proof relies on modularity, which subobject lattices of an abelian category have. The band count N = ⌈w/(lh)⌉ gives total mass Nlh ≥ w.
- **Read:** the approximation of the three profiles by continuous ones on a compact cover F, F′, the prime number theorem limit D_P(Y, g) → ∫P(t, g)dt uniformly in g, vanishing on distant bands by Lemma 9.37, the rank-loss bound N·o(h) + O(Σe^{−Y_k}), and integrality via the separating profiles of Lemma 9.35 and (9.33)–(9.34).
- **My errors:** none.
- **Script:** tools/rh_9_39_modular_step.py (log in logs/). No gap.

## Round 210 — BSD Thm 3.26 with Lemma 3.27: do the chosen parameters fit together?

- **Grep first:** round 202 checked Lemma 3.27's own numbers and its Brouwer step; the "(3.9)" of round 62 is an RH display. No earlier round put the BSD Ch. 3 parameter choices (S = exp(d^.0007), N = exp(d^.00057), 1/ε = log M = exp((log d)^.9)) into the lemma's hypothesis.
- **Checked (in log-log coordinates, L = log d):** Thm 3.26's hypotheses hold, since .00057 < .9 · .0007, and log M and 1/ε are below any fixed power of log S once L is large (with δ = 10⁻³, from L ≈ 3·10⁶¹ on). Lemma 3.27's requirement log R ≥ C·T·log(rnM/ε), with T = ⌈10 log(2M)/ε⌉, r = n = N and R = S, holds once .00013·L > 2L^.9 + log(10C), about L > 7.4·10⁴¹ for C = 10⁶, so for the paper's infinite d; it fails at L = 10⁴⁰, which shows the threshold is real. Raising N's exponent to .0007 leaves no room at any L (control).
- **My errors:** my first test of the subpower claim used L = 10⁴⁵, below where it starts for δ = 10⁻³ (it needs L^.1 > 1/(.0007δ)); moved to L ≥ 10⁶⁵. The claim is asymptotic, as the paper uses it.
- **Script:** tools/bsd_3_26_parameters.py (log in logs/). No gap.

## Round 211 — Ш §7.3.5, Def 7.13 and Lemma 7.16: coarsening the length scale and strictifying

- **Grep first:** "strictification" in round 195 is a different step (reduction mod p contracting Δ in §7.5.5); §7.3.5 itself was on the not-checked list (read in passing).
- **Checked (representations V₁ → V₂ → V₃ of the A₃ quiver over F₂, dimensions ≤ 2, length Σ wᵢ dim Vᵢ with weights ≥ 0 and some zero, as after coarsening):** objects of length zero are closed under subobjects and quotients (164 subobjects of null objects); an arrow with null kernel and null cokernel always joins objects of equal length (215 such arrows), which is why length is well defined on the quotient; the image of a subobject under such an arrow is a subobject of the same length (2576 cases), the "image of the numerator" step in the lifting claim; and Example 7.14's sum, where G = g^{k+1} summands of 1/G give 1 though each is below g^{−k}. Controls: with a negative weight a null object has a non-null subobject, so closure needs the length to be nonnegative; an arrow with null kernel but non-null cokernel changes length, so both halves of the denominator condition are used.
- **Read:** the Gabriel–Serre quotient theorem as cited, faithfulness of the induced functor into the product of strictified categories (it reflects zero objects), and the descent of direct sums, repetition and the adjunction triangle identities to the quotient.
- **My errors:** my first draft tested additivity on short exact sequences, but in this model the quotient's dimensions are differences, so that test could not fail; I removed it. Extension closure follows from additivity, so it is not tested separately.
- **Script:** tools/sha_7_3_5_strictification.py (log in logs/). No gap.

## Round 212 — Ш §7.3.9 (Def 7.36 pooling, comparison at a coarser scale, grid rounding, Example 7.37)

- **Grep first:** §7.3.9 was on the not-checked list (read in passing); no earlier round scripts it.
- **Checked (apartment model: scores sᵢ on basis lines of mass mᵢ, d the mass-weighted L² distance, d₁ the L¹ one):** d₁ ≤ √|V| · d and d² ≤ 2B·d₁ for scores bounded by B (2000 random flags), so the two distances identify the same flags at the coarser scale; the aggregate distance of a pool obeys the triangle inequality and bounds the aggregate d₁ by √(total length) times itself; rounding to a grid of mesh δ moves a flag by at most δ√|V| (in fact by at most half that). The nested-lift step: over F₂³ (exhaustive) and F₂⁴ (sampled) with a one-dimensional null subspace, raw lifts of a decreasing chain of cuts fail to be nested in 7231 of 8643 cases, while replacing each lift by the join of the lifts at its level and above is always nested with the same images, as the text says. Example 7.37's two flags at distance 1/G with cuts zero and whole at 1/(2G). Controls: scores up to 3B break d² ≤ 2B·d₁, and the number of lines in place of |V| breaks d₁ ≤ √|V| · d once masses exceed one.
- **Read:** the family axioms for the pool, the descent of the Lipschitz operations of §§7.3.6–7.3.8 to the metric quotient, and the completion by countable saturation (the 2g^{−j} bounds, finite subsets satisfied by a late representative).
- **My errors:** my first draft checked the mixture formula for the pooled pair law, which is an identity by construction; removed and listed as read.
- **Script:** tools/sha_7_3_9_pooling.py (log in logs/). No gap.

## Round 213 — Ш Thm 7.6 (simultaneous selection) and Example 7.7, which BSD Thm 3.26 restates

- **Grep first:** no earlier round mentions Helly's theorem or Thm 7.6; round 202 checked BSD's restatement of Def 7.5 and round 210 checked BSD's parameters (the same S and N as Ш (7.1)) against Lemma 3.27.
- **Checked (finite model: D the probability simplex in R⁷, S = 6, constraints xᵢ = 0 plus up to three xᵢ ≤ tᵢ, feasibility through S verified by LP on every subsystem):** Example 7.7 as stated (feasible through S but not S + 1; each coordinate answer is forced to 0, the sum answers 1, and no point realizes all answers). The Helly step of the proof: for N = 1 and N = 2 queries and R′ = ⌊S/(N+1)⌋, one LP with a point for every subsystem of at most R′ constraints finds a single answer vector that all of them realize, on 40 random instances, so prescribing it keeps feasibility through R′. The recursion R_{j+1} = ⌊√R_j⌋ with log N = (log S)^{.814}: (N+1)R_{j+1} ≤ R_j and R_{j+1} > N + 1 hold for j ≤ 20 once log S ≥ 10⁴⁰ and fail at 10⁸, so the proof's "for every standard j" with infinite log S is what makes it work. Controls: with R′ = S the common answer vector does not exist (each subsystem omits one vertex and the query separates the vertices), and with log N = log S the recursion fails at once.
- **Read:** locality as a first-order condition, compactness for the elementary diagram over countable substructures, agreement of prescriptions on common queries, and countable saturation by a nonprincipal ultrapower with Łoś's theorem.
- **My errors:** my first test of the recursion started at log S = 10⁸, where twenty halvings already outrun the margin; moved the test to 10⁴⁰ and kept 10⁸ as the finite-scale failure.
- **Script:** tools/sha_7_6_simultaneous_selection.py (log in logs/). No gap.

## Round 214 — Ш §7.3.3 (Defs 7.8, 7.10, Example 7.9): legal families and the family axioms (reading round)

- **Grep first:** §7.3.3 was on the not-checked list; round 211 used its axioms for the strictified category.
- **Read:** the uniform-moderation argument for legal scalar families (an unbounded internal family would exceed G^G; a positive internal supremum is moderate because some term exceeds half of it), and the closure list that follows from it; Example 7.9 (u_i = 2^{i−m}: the set of indices of class zero cannot be internal, since a first term of nonzero class would be twice a term of class zero); the bound on total size of an internal family of allowed fibers by the maximum fiber; axioms (i)–(iii), where the Kronecker rule and both universal properties of the sum are required jointly in the summand index and the parameters; and the equivalence with the pseudofunctor formulation through named evaluations (I, V, i). Each step is a standard argument stated with the right quantifiers; nothing here is numerical, so there is no script.
- **My errors:** none.
- **Script:** none (reading round). No gap.

## Round 215 — dependency audit across BSD, RH, Sym^m, Ш and the trunk imports (Jimmy's 20 Dec morning ask)

- **Grep first:** round 20 classified RH's citations of its sibling papers and round 193 measured how much of BSD's use of the Ш paper lands in scripted sections. No round had audited the Ш paper's use of the RH paper, or measured coverage section by section in all three papers.
- **Checked:** two new tools. `tools/dependency_audit.py` lists every citation of one paper by another, grouped by the cited location and split into use and compare; `tools/coverage_map.py` lists, for each section of a paper, the citations it receives from the others and the rounds that name it. Outputs are in `logs/dep_*.txt`; the hand-reviewed result is `DEPENDENCIES.md`.
- **Found:** the Ш paper cites the RH paper 180 times (152 use), and 151 of the cited locations are in RH §3.4 (pressure, projections and height), part of the proof of RH Thm 3.24 (localized packet estimate, §§3.4–3.9, about 150 pages). No round had examined it. By chapter, about half the pages of each long paper have no round: RH Ch. 2, §§3.4–3.9, most of Chs. 4–5, §§10.3–10.11; Ш Chs. 2, 5, 8–12, 19–20 and most of Ch. 6; BSD most of Chs. 3, 4, 6, 7, 10. BSD's introductory citations of the Selmer-converse and low-Selmer BSD preprints are history, not used in the proof; Ш's citations of the Tate paper are the function-field analogy.
- **Consequences:** SUMMARY.md's "Not checked" list was incomplete and is rewritten from DEPENDENCIES.md; the three as-written odds rows are lowered by three to four points (no new problem was found; the coverage was smaller than the summaries said). ASTRA_QUEUE.md gets RH Thm 3.24 as a new top item.
- **My errors:** the coverage summaries I wrote overnight listed what rounds touched, not what they missed, and so overstated coverage. The automatic map also undercounts (a range such as "§§9.2–9.15" names only its endpoints, and the Ш paper is written "Sha" in older rounds), so I reviewed the chapter table by hand.
- **Script:** tools/dependency_audit.py, tools/coverage_map.py (outputs in logs/). No gap; a coverage correction.

## Round 216 — RH Thm 3.24 (localized packet estimate): the leading term Q_I and the explicit formula, against 1500 zeros of ζ

- **Grep first:** round 215 found that no round had examined Thm 3.24 or its proof (§§3.4–3.9). This round takes the arithmetic heart of the reduction paragraph after the statement (p. 122); the pressure machinery of §§3.4–3.9 is still unexamined.
- **Checked (K = Q, zeros from mpmath, `tools/zeta_zeros.py 1500`):** with g(u) = e^{−u/2} on [log a, log b′], F(t) = ∫ r^{−1/2−it} dr/r and h = |F|², Plancherel gives k(0) = (1/2π)∫h = 1/a − 1/b′, so the discriminant term of the explicit formula for ζ_K is exactly ½·m·M·R_K, the stated main term. The Riemann–Weil explicit formula with no prime terms matches the sum over the first 1500 zeros (plus a density tail) to relative error 10⁻⁴ for four bands with l < log 2. Control: for b′/a = 2.5 the formula without primes is off by 0.139, and adding the n = 2 term closes it to 10⁻⁵, which is why the band cap .61 (and .62 after enlargement) sits below log 2 = .693. The archimedean remainder (poles at 0 and 1, the log π term and the digamma integral) is at most 0.73·(1/a − 1/b′)·log(2/l) over a ∈ (0.55, 5.9) and l ∈ [.001, .61], while without the log(2/l) the ratio reaches 5.5 and keeps growing as l → 0; so the error term O(mM log(2/l)) is right and the log is needed. The sector step's constants: (e^{δ⁹} − 1)/(1 − e^{−l}) ≤ 2δ⁸ and the enlarged band stays below .62 once δ = e^{−L*} ≤ e^{−3}.
- **Read:** the reduction to the half-space estimate of §3.6 (dilation of (1, b′/a), coefficient µ = M), the conjugated basis for the branch tag, the slab tree of depth O(b) with exp(O(L*)) children, the Hall's-theorem injections for the rotations, and aperture by outward copies. Not checked: general K numerically (no Dedekind zeros at hand; the K-dependence enters only through log|disc K| and the D archimedean factors, which the formula displays), and §§3.4–3.9 themselves.
- **My errors:** my first sector-constant test used δ = l = .61, outside the paper's regime δ ≤ e^{−C₀}; restricted to δ ≤ e^{−3}. My first Plancherel check used mpmath quadrature on an oscillating integrand and was inaccurate; replaced with Simpson's rule plus the analytic tail.
- **Script:** tools/rh_3_24_leading_term.py (needs the zeros file from tools/zeta_zeros.py; log in logs/). No gap.

## Round 217 — RH Lemma 2.15 (layer cost), cited by BSD twice and by the Ш paper three times

- **Grep first:** RH Ch. 2 had no round (round 215). Round 208 checked the same submodular-to-subadditive mechanism inside Lemma 11.11, on numbers rather than on a lattice of subobjects.
- **Checked (P = subspaces of F₂⁴, a modular lattice that is not distributive; flags with integer thresholds, layer cost g(F) = ∫₀^∞ g(F(t)) dt, sum flag (F + G)(t) = Σ_s F(s) ∧ G(t − s)):** the sublattice generated by the levels of two flags is distributive in 200 random cases, while P is not, so the "grid of the two flags" that the proof orders by w_F + w_G exists, as Birkhoff's theorem for modular lattices says. For three submodular g with g(0) = 0 (dim(X + A) − dim A, min(dim X, 2), dim X − dim(X ∧ A)), g(F + G) ≤ g(F) + g(G) in all 9000 random pairs. Control: the supermodular g(X) = dim(X ∧ A) violates the inequality in 1328 of 3000 pairs.
- **Read:** the proof's down-set coefficients a_k = g(I_k) − g(I_{k−1}), the telescoping bound Σ_{k∈I} a_k ≤ g(I) for every down set with equality on initial sets, and integration over superlevel sets.
- **My errors:** my equality check g(F + F) = 2g(F) holds for any g, so it only tests the construction of the sum flag; relabelled as a sanity check.
- **Script:** tools/rh_2_15_layer_cost.py (log in logs/). No gap.

## Round 218 — RH Lemma 5.24 (loss of degree on reduction), (5.8), cited by BSD five times

- **Grep first:** RH Ch. 5 had no round on §§5.1, 5.3–5.9 (round 215). Round 195 checked the Ш paper's version of the same inequality (separation with rebate, §7.5.5) in the same lattice model, so this round is partly a second pass on the mechanism, now in RH's own form with intersections and deeper intervals.
- **Checked (Q³ and Q⁴ with the lattice Zⁿ and the Euclidean metric, d(X) = −log covol(X ∩ Zⁿ), the interval at p of depth k is reduction mod p^k, ℓ is log of cardinality):** Σ_v n_v ℓ_v((X[I_v] ∩ Y[I_v])/(X ∩ Y)[I_v]) ≤ d(X + Y) + d(X ∩ Y) − d(X) − d(Y) for 383 place checks over 60 random pairs (p = 2, 3, 5, 7, depths 1 and 2), also summed over the four places with the worst depth at each; the loss is positive in 60 of them, so the inequality has content; and the right side is at least log [L_{X+Y} : L_X + L_Y], the covolume inequality behind it. Control: counting one place twice exceeds the right side in 6 cases, so the lemma's "pairwise coprime places" is needed.
- **Read:** the generically invertible case (the cokernel is torsion of degree d(B) − d(A), shifted on each interval) and the reduction of the general case to it through the image.
- **My errors:** my first saturation routine was a brute-force search that failed on sympy's domains; replaced by the Smith decomposition from round 195. My first sum over places used depth 1 only; it now takes the worst depth at each place.
- **Script:** tools/rh_5_24_loss_on_reduction.py (log in logs/). No gap.

## Round 219 — RH §§3.4.1–3.4.2 (pressure rules and the copying bound), the first steps of Thm 3.24's proof

- **Grep first:** no earlier round touches RH §3.4 (round 215); the Lagrange-interpolation checks of rounds 154–159 (BSD Lemma 14.29) and of the Dec 12 HUNT are different steps.
- **Checked:** the polynomial identity behind the copying bound (p. 176): on a grid of size (1 + |T|)D, Σ_y L_y(u + λx)·∏_{S∖s₀}(y − λx)^{e_s}·∏_{T∖S}(y/λ)^{f_t} = u^{Σe}(x + u/λ)^{Σf} exactly (sympy, 15 cases), because the degree in y is at most (|T| − 1)(D − 1), below the grid size; its constant term in 1/λ is u^{Σe}x^{Σf}, the copies at the new points with a diagonal left on S. The limit (w(T) log((1 + |T|)Mⁿ) − w(S) log Mⁿ)/n → (w(T) − w(S)) log M. The sum estimate (p. 175): max over multiplicities of Σk_ic_i + w log(multinomial) ≤ Nw log Σ exp(c_i/w), on 200 random cases (the Gibbs bound). The pressure rules of §3.4.1.1 in the honest planar model where a diagonal symbol of size M on a point set S has value w(S) log M (w = half the hull perimeter, matched to √(2π)E max⟨G, x⟩ by Monte Carlo): value zero at one point, translation invariance, homogeneity, joint convexity under affine motions, monotone copying, the move bound δ log M, and Def 3.53's residue functional as the right derivative. The activation bound α ≤ 1/a − 1/b of §3.4.1.2: the tent integral ∫(s min(r − a, b − r))₊ dr/r² grows at rate exactly s(1/a − 1/b) under symmetric expansion of the band.
- **Read:** the extension of local functionals to C_p by the sum estimate, stripping and lex limits (Defs 3.51–3.52), the local deficit D_v = C − C_v and the increment rule D_v^new − D_v^old ≥ de − Q_v(d).
- **My errors:** a control in my draft compared the sum estimate with N·max c_i, which is always smaller and so tested nothing; removed.
- **Script:** tools/rh_3_4_copying_bound.py (log in logs/). No gap.

## Round 220 — RH §3.4.26 (entropy under successive observations), cited 13 times by the Ш paper

- **Grep first:** no earlier round on RH §3.4; round 217 checked the lattice analogue of subadditivity (Lemma 2.15).
- **Checked (classical model: Shannon entropy of a random symbol; the copying increment of a tuple of signals copied to distances dᵢ is the layer cake F(d) = ∫₀^∞ H(Aᵢ : dᵢ ≥ t) dt; 400 random joint laws per check):** Def 3.89's monotonicity, subadditivity and log-alphabet bound; Def 3.92's residual entropy e(X) − e(f) = H(X | f); Example 3.93 (log n left after revealing one coordinate of a full m × n alphabet, and no change on revealing it again); the subgradient inequality F(d) ≥ Σ dᵢeᵢ with eᵢ the entropy just before Aᵢ is revealed, for every order and every d ≥ 0; H(X + Y) ≥ max(H(X), H(Y)) for independent summands; and e(A + B) + e(C) ≤ e(A + C) + e(B − C) when (A, B) is independent of C. Controls: the four-term comparison fails in 193 of 400 cases when C depends on (A, B); H(X + Y) < H(X) in 376 of 400 when Y = −X; the subgradient inequality fails for the supermodular H² in 148 of 400. So each hypothesis the text states (independence, submodularity of entropy) is used.
- **Read:** aligned entropy (Def 3.91) and its independence of interleaving, merging of ready stocks, simultaneous readiness of successive reveals, and the sensor observation that loses at most log(b/a) of entropy (not modelled: it needs the archimedean sensors).
- **My errors:** none. The model is classical, so it tests the rules' consistency and the hypotheses they need, not the paper's pressure-based entropy itself.
- **Script:** tools/rh_3_4_26_entropy_rules.py (log in logs/). No gap.

## Round 221 — RH §3.4.34 (flow theorem: Defs 3.104–3.106, Rules 1–3, product desks), the RH location the Ш paper cites most (27 times)

- **Grep first:** rounds 219–220 began RH §3.4; nothing earlier.
- **Checked (classical model on one axis: independent input desks with ports at real starts, readiness modelled by a witness copy of each input far behind its port, pressure = the cut integral ∫ I(signals left of t; signals right of t) dt, which for one symbol is (max S − min S)·H, the one-dimensional width times the entropy; Q = pressure with the observations minus pressure of the inputs; 300 random worlds per check):** Rule 1 (Q ≥ 0, zero on the empty list, invariant under reordering and common translation, homogeneous of degree one, jointly convex in starts and depths, and one read at depth one from start zero equals the entropy, as the text says); Rule 2 (adjoining observations never lowers Q, and a read at depth d of a signal determined by signals held at depths ≥ d is free); Rule 3 (moving a ready input X earlier by s and reading X at its old start adds exactly s·H(X)); Def 3.106 (grouping inputs with a common start into their product desk preserves Q). Convexity holds because the cut function S ↦ I(S; Sᶜ) is submodular, so the cut integral is its Lovász extension. Controls: without the witnesses (inputs not ready) Rule 3 fails, which is why the text keeps saying "ready"; with a non-submodular cut function convexity fails in 68 of 300 cases.
- **Read:** the local version (Q_v ≤ Q by convexity bounded above, and Σ n_v(Q − Q_v) ≤ Σ h(X_i)), shell probes at the origin (§3.4.33), independence of interleaving through §3.4.19, and the grading by a function at the end of the section, which needs the splitting of §§3.4.18.2 and 3.4.21. These need the arithmetic places, which a classical model does not have.
- **My errors:** my first Rule 2 test excused cases with reads before the starts; removing the excuse changed nothing, since the witnesses make ready inputs available at every depth.
- **Script:** tools/rh_3_4_34_flow_rules.py (log in logs/). No gap.

## Round 222 — RH §§3.4.30–3.4.32 (successive digits, surviving digit conditions, entropy of the port)

- **Grep first:** nothing earlier on RH §3.4 before rounds 219–221.
- **Checked (V = Z_(3) standing for the valuation ring R/(p) of the tilt; R = V[π]/(π^k) with π standing for p):** Defs 3.98–3.99: the pivot cuts of a full-rank submodule M ⊂ Vⁿ sum to the colength v(det M) in every coordinate order (200 random M, up to four orders each), which is the independence of the filtration that the text derives from Schreier refinement; Example 3.100 gives cuts 0, v(b). At depth k the pivot cuts over the positions (depth, coordinate) sum to the V-length of (R/π^k)ⁿ/M computed independently from the Smith form of the nk × nk coefficient matrix, in both coordinate orders (160 cases). The entropy bound with constant row divisibilities: for U ∈ GL_n(Z_p), the residues mod p^k with (Uz)_i divisible by p^{h_i} number exactly p^{Σ(k − h_i)}, which is e ≤ knL − Σh_iL with ∫_a^{pa} d log r = L. The shell translates partition the axis: Σ_j ∫_a^{pa} D(p^j r) d log r = ∫₀^∞ D d log r. The collision step: 1 − p^{p^m − 1} is a p-adic unit, so (p − T, p − T^{p^m}) contains p and T and the quotient is V/(T), of length v(T) = Lp^{−max(i,j)}. Control: over Z the same element is not a unit, and 3 is not in (3 − T, 3 − T³) (its image under T ↦ 3 is (24)), so the step uses p-adic completeness, as the text says.
- **Read:** the lower bound for the gain (integrating colength against dr/r² minus sΔ), the short-displacement probe argument of §3.4.32, the passage from tags to row divisibilities at unramified primes (h_i = min{k, s_i}), and the aperture factor α with e_i ≤ αL.
- **My errors:** none; check 5 by itself is a one-line fact, and its content is in the control.
- **Script:** tools/rh_3_4_30_digit_counts.py (log in logs/). No gap.

## Round 223 — RH §3.6.11 (the excess from Dedekind zeta zeros): the two-profile explicit formula, Example 3.134 and the diagonal term, on 1500 zeros of ζ

- **Grep first:** round 216 checked the single-band explicit formula behind Thm 3.24's leading term; the two-profile version and its cross terms had no round.
- **Checked (A = Q, the first 1500 zeros):** the identity B(D, E) − P(D, E) = Arch(D, E) + Arch(E, D) − Σ_n Λ(n)[J(D, E; 1/n) + J(E, D; 1/n)] that the residue computation of §3.6.11 gives, with M, B, P, J exactly as in Defs 3.131–3.133, for three pairs of tent profiles: bands related by the ratio 2 (the n = 2 term), by 4 (a prime power, Λ(4) = log 2), and by 1.6 (no Euler term). The two sides agree to better than 2·10⁻⁴ in all three (for example −0.03221 against −0.03221), and without the Euler term the first two pairs fail by 0.024 and 0.008 (control): the off-diagonal sum does measure coincidences of frequencies in the ratio p^j, as the text says. Example 3.134: J(D, E; 1/3) = 1/9 exactly, so the p = 3 term is −(log 3)/9 as stated. The bands also meet under dilation by 4, so a p = 2, j = 2 term −(log 2)/36 is present as well. The example says only "the corresponding term" for p = 3, so this is a remark on the exposition, not an error. Separated frequencies (E at least twice D): J(D, E; x) = 0 for x > 1/2, J(E, D; x) = 0 for x ≤ 1, and ∫J(D, E; x) dx/x = ℓ_Dµ_E. The diagonal term: J(D, D; x)/x = (u − v/x)₊ on (0, 1] and ∫₀¹ (µ − J/x)/(1 − x) dx = f(u) − f(v) − f(µ) with f(z) = z log z, on three bands.
- **Read:** the contour shift (Mellin transforms O(1/|t|), zero counts per unit height, horizontal sides at distance ≫ 1/log|t| from zeros), the archimedean factor per degree with the digamma and duplication integrals, a_A(p^j) at unramified primes, and the use at unramified primes of revealing digits of the difference of two packets. Not checked: general K (no Dedekind zeros at hand).
- **My errors:** my first quadrature of the diagonal integral divided by zero at x = 0; the integrand has finite limits µ and v at the ends, now used there.
- **Script:** tools/rh_3_6_11_two_profiles.py (needs the zeros file; log in logs/). No gap; one exposition remark (Example 3.134 has a second term).

## Round 224 — RH §3.4.14 (the tilt and its Witt algebra): the conventions behind the Witt projections

- **Grep first:** round 172 used a discrete Witt model for Ш §16.3, not these conventions; nothing on RH §3.4.14.
- **Checked (sympy, universal polynomial rings):** Dwork's lemma as the text states it: solving g_n(S) = g_n(X) + g_n(Y) and g_n(P) = g_n(X)g_n(Y) with g_n(X) = Σ pⁱX_i^{p^{n−i}} gives integral polynomials (p = 2, 3, components 0–2); in characteristic p, the Witt sum of p copies of (z₀, z₁, z₂) is (0, z₀^p, z₁^p) mod p, the "shift right and raise to the p-th power" the text uses for completeness and regularity of p; W(F_p) = Z_p with unique Teichmüller-digit expansions and multiplicative lifts (p = 2, 3, 5, 7, mod p⁶); and multiplication by [a] multiplies each digit by a (Def 3.76(1)). Control: with non-p-typical exponents the solutions are not integral, so the p-typical choice matters.
- **Read:** the tilt as the inverse limit under p-th powers and continuity of sharp, θ(Σpⁱ[xᵢ]) = Σpⁱxᵢ^♯ as a ring map, the ghosts θ_j = θφ^j determined by the strictly negative ones, ker θ = (ξ) with ξ = p − [p^♭] (Def 3.76(3)), convergence through ghosts, and the maps W(z) for held Z_p-valued functions. These are standard (Fontaine; Bhatt–Morrow–Scholze) and stated with the right conventions.
- **My errors:** none.
- **Script:** tools/rh_3_4_14_witt_conventions.py (log in logs/). No gap.

## Round 225 — RH §§3.4.18–3.4.24 (dividing a height budget; entropy loss on installing a sensor; the lower bound for height): the arithmetic of the probe estimate

- **Grep first:** nothing earlier on these sections.
- **Checked:** §3.4.24's place count, with real primes in (10⁶, 3·10⁶): for K the splitting field of x³ − 2 (Gal = S₃, d = 6) and each class (identity, a transposition, a 3-cycle), Σ n_v log p over the places v | p whose Frobenius is σ⁻¹, with n_v = local degree/d, comes to 0.1669, 0.1668 and 0.1663 of the interval, i.e. (Y − X)/d, the class size cancelling as the text says ("retaining just the specified element cancels the factor given by the size of the class"); for Q(i), 0.4995 and 0.5003. Control: summing over the whole transposition class gives 0.5003, three times too much, so the normalization rests on keeping one element. Also: v(p − p^p) = log p, the tail bound √M·∫_{MT}^∞ T dr/r² = M^{−1/2}, the envelope ∫_{a′}^{b′} r dr/r² = log(b′/a′), the convexity step s(C(0) − C(−b′/s)) ≤ b′C′₊(0), and Def 3.78's sensor term α(w + β) + e^{−β}/a, minimized at β = log(1/(aα)) > 0 because α ≤ 1/a − 1/b < 1/a.
- **Read:** stocks, recipes and expense (Defs 3.78–3.79), terminal contracts and extractors (Defs 3.80–3.81, minimality gives an extractor for every tolerance), motion of bare legs and simultaneous readiness (Defs 3.82–3.83), the division of the budget among replicas, §3.4.22's division among angular sectors, §3.4.23's entropy loss e − e′ ≤ min{b′α, log(b′/a′)} and gain D_v^new − D_v^old ≥ αZ, and §3.4.24's telescoping to the harvest inequality. These are order and limit arguments; I found nothing that a model could test beyond the arithmetic above.
- **My errors:** none.
- **Script:** tools/rh_3_4_24_chebotarev_weights.py (log in logs/). No gap.

## Round 226 — RH §§3.7–3.8 (the completed zeta function; prime ideals in a fixed field), on actual fields

- **Grep first:** r110–114 used Lemma 3.20's conclusion (θ(x) = x + O(x^{3/5})) for BSD Ch. 5, but nobody had checked the deduction in §§3.7–3.8.
- **Checked on Q, Q(i), Q(√−3), Q(√5), Q(√2)** (ζ_F = ζ·L(χ_D)): the functional equation Ξ_F(s) = Ξ_F(1 − s) with the paper's normalization s(s−1)Δ^{s/2}Γ-factors (relative error 1e−30; a wrong discriminant breaks it by 22%); Γ_R(s)Γ_R(s+1) = 2(2π)^{−s}Γ(s), so Sernau's completion is 2^{r₂}Ξ_F as stated; Ξ_F(1) = Ξ_F(0) = 2^{r₁}hR/w ≠ 0 (1, 1/4, 1/6, 2 log φ, 2 log(1+√2)); 3 + 4cos y + cos 2y = 2(1 + cos y)² and the de la Vallée Poussin product ≥ 1 (minimum 1.95 over 72 points).
- **Zero sums, on 1500 zeros of ζ:** Re 1/(z − ρ) = (3/2)|z − ρ|^{−2} at z = 2 + it; Σ_ρ |z − ρ|^{−2} stays between 0.26 and 0.39 times log(t/2π), mean 1/3 as the zero density predicts, so ≪ log(2 + |t|) holds; at most 0.37 log(2+t) zeros in a unit interval.
- **Constants:** |s − ρ| ≥ |z − ρ|/30 on 11/20 ≤ Re s ≤ 2 at the same height. The constant 30 is sharp (it is (2 − 1/2)/(11/20 − 1/2) in the limit), and the difference of simple fractions is at most 45|z − ρ|^{−2}. The smoothing weight is 1 up to x, decreases, and vanishes past x e^{1/x}; the residue at 1 is x²(e^{1/x} − 1) = x + 1/2 + O(1/x); (log y)₊ has Mellin transform 1/s²; x|e^{s/x} − 1| ≤ 2.05 min(|s|, x) on Re s = 11/20.
- **Real primes to 10⁷ for Q(i), Q(√5), Q(∛2):** ψ_F(x) − x is at most 0.01·x^{11/20} log² x (and within 0.02·√x log² x, as GRH predicts), the higher powers and higher residue degrees contribute 0.13–0.22·√x log x, and the degree-one sum obeys the same estimate. a_n ≤ [F:Q] log n, with equality at split primes. Control: a wrong splitting law gives 2x.
- **My errors:** two of my first tests were wrong, not the paper. I first asked the zero sum to converge to (1/3) log(t/2π), but it only fluctuates around it, and the paper claims only ≪. My first check of the inverse Mellin transform used an oscillatory contour quadrature that did not converge, so I checked the forward transform instead.
- **Script:** tools/rh_3_7_3_8_completed_zeta.py (log in logs/). No gap.

## Round 227 — RH §3.4.33 (shell probes): projections, mesh bounds, the implications (1), (2), (5), convexity

- **Grep first:** no earlier round on §3.4.33. Round 222 covered §§3.4.30–3.4.32 and round 221 the flow theorem that uses these probes.
- **Item (5), exact:** if two idempotents have complements with the same range (ker e = ker e′), then ee′ = e and e′e = e′, and e restricted to the range of e′ is a bijection onto the range of e with inverse e′. This holds in 500 random cases; with the same range but different kernels the identity fails every time. That is the step the paper uses to show the probe does not depend on the apartment.
- **Mesh bounds, in a cost model** (the pressure of a list is m ∫ max_i (required depth)₊ dΛ, on a shell 1 < r < 7 with a non-uniform Λ): probing to cellwise suprema costs at most m d₊∫_supp r dΛ + mε|d|Λ(shell). A condition that already holds costs only the mesh term. Two approximations satisfy Δ(B after A) ≤ Δ(A) + error(B) both ways, so the limit in Def 3.103 is well defined.
- **Item (1), in a DVR model** (depth = valuation, capped at the precision): probing x through m digits is the same as probing p^k x through m + k digits, once the requirement is shifted by k. Without the shift, 1323 of 4000 cases differ. For a Teichmüller scalar of valuation h, the conditions rd′ ≥ rd − h and rd′ ≤ rd − h give the two implications, as stated.
- **Item (2):** inf_U(rd) ≤ inf_U(r(d − s)) + sup_U(rs), in both directions, and the transport loss falls linearly with the mesh (2.1, 0.21, 0.021), which is the "arbitrarily fine subdivisions" equivalence.
- **Convexity and continuity:** the joint increment, exact and on a mesh, is convex when d and the centers move affinely; a non-affine motion breaks it. Rows that agree off E have increments within m d₊∫_E r dΛ.
- **Read only:** item (3), which reduces probes of integer rows to the copying of §3.4.17, and the passage to planes through zero. These are reductions to earlier sections, not new arithmetic.
- **My errors:** I first required the transport loss to fall below 0.01 at mesh 0.005. It is 0.021 and linear in the mesh, which is what the paper needs.
- **Script:** tools/rh_3_4_33_shell_probes.py (log in logs/). No gap.

## Round 228 — RH §3.6.4 (the power lemma, Lemma 3.118): inclusion–exclusion and the slope test

- **Grep first:** no earlier round on §3.6.4.
- **Inclusion–exclusion, exact:** take the two rules for K(S): a low mark in S gives zero, and a high mark i in S can be removed. Under those rules U = Σ_{S⊊[k]} (−1)^{k−1−|S|} K(S) equals the prescribed value whenever some mark is high, for every pattern with k ≤ 6. Pairing S with S ∪ {i} leaves exactly the complement of the high mark, as the text says. When every mark is low, U = (−1)^{k+1}·(raw product), which is not zero. That is why the paper needs the slope test to choose between U and zero, and the text says so. Example 3.119 (P = 2): outside the tolerance, exactly one subtraction applies.
- **Slope test, sampled adversarially** (fractions near a = 1/P with one mark off by more than h_k/4, true slopes binned to relative precision h_{k−1} = h_k/H, remainder slopes over five decades): whenever s ≤ 3L, s ≥ θ forces a mark above a + h_{k−1}, and s ≤ θ forces one below a − h_{k−1}. This holds for P = 2, 3, 5 and every k < P once H ≥ 16, and for 300,000 further samples at P = 5, k = 4, H = 128. At H = 2 the dichotomy fails in every case and at H = 4–8 in some, so "H sufficiently large depending only on P" is needed and means something. The two bounds Σb_i ≤ 3(L+t)/a and ≤ 6(L+t)/a hold with room (worst 1.57).
- **Read only:** the level identity level(S) = P·level(x) for the test rings of Def 3.117 (reduced quotient by T), and the one formula for a batch.
- **My errors:** my first version of the second bound's check was vacuous. It now tests the bound under the paper's own hypothesis that no mark is low.
- **Script:** tools/rh_3_6_4_power_lemma_slope_test.py (log in logs/). No gap.

## Round 229 — RH §3.6.5 (token lemma, Lemmas 3.121–3.122): the combinatorics behind the bound uniform in the order

- **Grep first:** no earlier round on §3.6.5.
- **Bit identity, exact:** if the outputs in each arity sum to K = raw − Σ_i M_i(.9), then b² = b³ = b gives 3K₂ − 2K₃ = 3b − 2b − (3·2 − 2·3)M = b for every selector value. That is the paper's reason for the coefficients 3 and −2. Other coefficients leave a selector term.
- **Two-slot telescoping:** put raw − M₂(.9) at t = .1 and M₁(t) at the other mesh points. The differences sum to K and each sits within 2h of its interval, even when the selectors take arbitrary values inside the tolerance gap.
- **Compatibility estimate:** for zero-sum c and three points whose sup-distance to the hull of the other two is at least sep, max|c_i|·sep ≤ |Σc_i u_i|_∞ (3000 cases in 2–6 dimensions, ratio at most 1.0001). So two compatible vectors differ by at most 2·mesh/sep, as claimed.
- **Token counts (k from 2 to 10⁶, arities 2 and 3, entries ≤ .95):** the counts sum to k, l ≤ k − 1, the largest coordinate gains at most 2 tokens, l_max/k ≤ .95 + 2/k, and every positive count has l/(kρ) in [0.5, 15.6].
- **Slot fractions:** I followed paths from the root, with actual fractions adversarially within ce^{−g}/k² of ρ and masses rounded in log to step ce^{−g}/l. For Exact and High roots, m from 3 to 10⁶, the slot fraction matched u/m to relative error about 8.3·c·e^{−g}. So c = .01 gives the claimed e^{−g} with room. v/k stays in [0.012, 3.04] whatever m is, so v ≍ k and the slot indices u are bounded above and away from zero, as the lemma states.
- **Whole trees:** every internal vertex has at least two children of positive count. A tree has at most 1.94m vertices, and Σ log k ≤ 1.44m.
- **High version, exact:** y = Σ_{j<m}(−1)^j[t^j]A(1+t) equals A(0) on degree < m. On degree i in [m, 2m] the multiplier is (−1)^{m−1}C(i−1, m−1), at most 4^m, which is the paper's exp(O(m)).
- **Read only:** the three-slot splitting on six axes, the reduction to bits in the Single and Global cases, and the width recursion iw + Cm(g + B).
- **My errors:** a float endpoint (0.9 from np.arange) broke my telescoping test. I also first bounded v/k by 1, but transfers push it to about 3. The paper claims only that it stays bounded, and it does, uniformly in m.
- **Script:** tools/rh_3_6_5_token_lemma.py (log in logs/). No gap.

## Round 230 — RH §3.6.10 (Lemma 3.130, packets at high frequencies): the parameter bookkeeping

- **Grep first:** no earlier round on §3.6.10.
- **The iteration:** the proof applies its claim (aX ≤ A + C{mg + g²(H* + g)}, deficit ≤ me^{−g}) three times, with a fixed large g₀, then √t (read from the page image, p. 264; the text layer drops the root sign), then 3t. Starting from aX, H* ≤ Cmt, the final excess stays at about g₀²·Cmt for t from 40 to 5000 and for m at both ends of t³ ≤ m ≤ 2e^{t/2}, and the final deficit is far below e^{−t}.
- **Each step is needed:** without the first application the excess grows like t·mt. Without the middle one it grows like 9t e^{−g₀}·mt, which shows only once t is near e^{g₀} (422 at t = 10⁹, 18,954 at t = 10¹², for g₀ = 20). Without m ≥ t³ the last step's 27t³ term is not O(mt). The last g must be at least 1.5t + log 2, so g = t fails and 3t has room. The range for m contains a power of two once t ≥ 16.7.
- **Inside the claim:** b = O(mg) columns make the prefix bound 2^{mn}e^{Cmg} ≤ β·2^{mn+b} with β = e^{−10g}. Also g²(b + m)β = O(mg), the deficit O((b + m)β) stays below me^{−g}, and the marker count db = O(mg) with the loss bound gives the stated increment. The marker step needs A′ ≥ 10C + 12, so "A′ sufficiently large" is a real condition: A′ = 5 fails.
- **Read only:** Steps 1–4 as constructions (prefix, token markers, specialization at 2, coupon protocol).
- **My errors:** at first I asked for an absolute bound on the excess; it is about g₀², a fixed constant, so the right test is that it does not grow with t. My first test of the middle application looked at t ≤ 1600, where its effect is invisible. Floats overflowed until I worked in logarithms.
- **Script:** tools/rh_3_6_10_three_applications.py (log in logs/). No gap.

## Round 231 — RH §§3.6.12–3.6.13 (oscillators; estimates (S), (H), (O) and their deduction): the arithmetic

- **Grep first:** no earlier round on §§3.6.12–3.6.13. Round 223 covered §3.6.11, which feeds the calibration used here.
- **Definitions:** with E and δ as in Def 3.136, the identity aX + s(u − e/d) = m(E + sδ) + aQ_D + s(ν + ℓ)/d holds exactly, with X = h − µe/d (symbolic check).
- **Sharp estimate from (H):** s = Aε^{−2} with A = 8 already makes F(s)/s < ε/2 for every ε ≤ 1, taking C = 1. On the band range, aµ/λ = (1/x − 1/y)/log(y/x) lies in [0.167, 2.0], so aµ ≍ λ as used. λ log(2/λ) ≤ 0.73, and log(2/λ) > 1.17, which absorbs the O(1) height error. |L^{1−ρ}|² = L on the critical line.
- **Order one:** the calibration identity gives E ≤ aµ_low e^{−g}. With discrete Gaussians, the entropy rises by at most d log(1 + 2/A) when the rms goes from A e^v to (A+2)e^v, and e^{.62} = 1.86 < 2.
- **Soft deduction:** (s − ρ²)∆ ≤ sρ/m + ρ² gives ∆ ≤ 2.11ρ whenever s ≥ ρ. Summing over dyadic slopes gives (S) with constant 2C. The inequalities for adding a tuple (u − b ≤ w − g, e^w + e^{u−b} ≤ e^{w+ρ}, b ≤ C₀mg in Soft) and the slope-change identity hold exactly.
- **(H), middle range:** for g = 24 log(A₁/λ), tρ ≤ (λ/A₁)⁴ ≤ λ throughout 1 ≤ t ≤ (A₁/λ)²⁰.
- **(H), large t (Hard: s = t^{.8}, g = 3 log t, η = t^{−.6}, ρ = t^{−3}):** the coefficient s − Cg²/η is at least s/2, and ∆ ≤ t^{−1.2} once t ≥ (A₁/λ)²⁰, with A₁ = 10 for C = 1 and A₁ = 32 for C = 10. Iterating t → t^{.8} gives F(t) ≤ C′λ(log(2/λ) + log t/m) with C′ ≤ 289 for λ from 10⁻⁶ to .62, m up to 10⁶ and log t up to 10⁴. C′ does not grow at the extremes (130 at λ = 10⁻¹², log t = 10⁶, m = 10⁹).
- **Control:** Soft alone at large t keeps a log t term without the 1/m (16,656 against 186), which is the paper's stated reason for the Hard case.
- **Read only:** the integration-lemma argument that almost every expansion is good (Fatou), and Lemma 3.138's proof in §§3.6.14–3.6.16.
- **My errors:** I first asked for C′ < 200. The constant is 289 at λ near .62 (5·24·log(A₁/λ) against log(2/λ)), and (H) asserts only that it is absolute.
- **Script:** tools/rh_3_6_12_oscillator_estimates.py (log in logs/). No gap.

## Round 232 — RH §§3.6.14–3.6.15 (encoding perturbations; recovering entropy by specialization): the arithmetic

- **Grep first:** no earlier round on §§3.6.14–3.6.16.
- **Width choice:** the paper takes exp w = NR₀2^J with N = P^{nL}, picks the largest n with nL log P + log R₀ + J₀ log 2 ≤ w*, and then raises J. That gives w* − 1 ≤ w ≤ w* and at most ⌈L log P/log 2⌉ extra positions (20,000 random cases).
- **Error budget:** with t = 10g + c₀j/m, the bound 2^{−j}e^{Cmt} ≤ 2^{−j/2}e^{C′mg} holds exactly when c₀ ≤ log 2/(2C), so "c₀ sufficiently small" is a real condition (twice that fails). The Soft geometric sum is 2.41·e^{C′mg}, which is the Amg width allowance. In Hard the tail from C₁mg is exponentially small once C₁ log 2/2 > C′. The Top slot error is at most e^{−A₂g/2} once A₂g ≥ 4.
- **Decoding:** take a bridge datum in [U+1, R₀−U−1], |Y₀| ≤ UN and o(N) errors. Then each coordinate of S lies in [0, e^w), and ⌊S/(NR₀)⌋ returns the J binary digits. A bridge interval reaching below U breaks this.
- **Entropy bookkeeping (symbolic):** d log R₀ − ν + dJ log 2 = d(w − log N) − ν, and the final sum is dw − ν − Lℓ_low because L(v − v₀) = log N. Lℓ_low = ℓ + O(mc), with constant at most 3.9 on the band range. The Far list losses add up to at most mρ⁷.
- **Fibers:** I counted lattice points exactly in Z², the hexagonal lattice and Z³. Each fiber over a residue mod P^n has log count at most dv₀ − ν + O(de^{−v₀}): the excess is 0.089 at v₀ = 3 and 0.008 at v₀ = 5 for Z².
- **Read only:** the quietness argument in §3.6.15 (steps (1)–(3)) and §3.6.16's height bound, which reuses §3.6.10's loss bookkeeping (round 230).
- **My errors:** my first tail test asked for decay faster than the true e^{−(log 2/2)mg}. My first control for the bridge interval was too gentle to fail reliably.
- **Script:** tools/rh_3_6_14_encoding_perturbations.py (log in logs/). No gap.

## Round 233 — RH §§3.5.2–3.5.3 (the two Gaussian estimates; alphabets and baseline certificates)

- **Grep first:** no earlier round on §3.5. Round 226 used Q(i) and Q(√5) for other purposes.
- **Constants:** b(τ) + ν = (d/2) log(2πeτ²/r) holds symbolically. ν equals the log covolume of O in real and imaginary coordinates for Q, Q(i), Q(√−3), Q(√5), Q(√2) and the cubic field of discriminant 49, computed from integral bases. For exponential s of mean i, E[s log s] = i(log i + 1 − γ).
- **The two gauges, exact:** in the complex case, ½(|z|² + |w|² + µ|y/τ|²) minus the real part of the gauged exponent equals |z − w̄ − d_u ȳ|²/2. In the real case it equals (α Re z + β Re w − √(µ/2) y/τ)² + (β Im z − α Im w)². Both hold to 1e−14 at random points, and a d_v off by 10% breaks the real identity.
- **From the gauges to G(τ), exact:** E g_u + E g_v + µ/2, with g_i = ±(s log s − s)/2 − s log|d_i|, reproduces the displayed G(τ) in both cases (3000 random bands). The real case's extra f((u+v)/2) − (f(u)+f(v))/2 comes out of α, β exactly as the text says. G scales linearly in (u, v). In the Cauchy/Stirling step, the two half-weights ±(s log s − s)/2 combine to the coefficient of exp(tzw) up to O(log m).
- **Alphabet size:** the per-lane log-volume of the RMS region is at most b + ν for every k and tends to it (Q, Q(i), real quadratic). Lattice counts in Z^k approach b(τ) from below (3.16 at k = 48 against 3.21).
- **Marker:** B_j/B ≤ 2e^{−2g}; z₀ lies within (1 + Cgε)R₀ of bB on the circle R₀ = τ/ε_g; |x_j − (B_j/B)z₀ − y_j| ≤ 4τε_g (checked at 60 digits); the log R₀ terms cancel in expectation; (1/(2p)) log B + Σ_{j>0} G_j(τ) = V − G₀(τ/B) in both cases; the Newton polynomial is monic of degree m.
- **Read only:** §3.5.1's certificate framework, §3.5.4's pressure comparison for terminal bits and §§3.5.5–3.5.7.
- **My errors:** in my first marker test, doubles lost the difference to cancellation at g = 20 (x_j ≈ τe^g while the difference is ≈ τe^{−g}). The model also had z₀ on a circle around bB instead of z₀ = x₀ + w₀. Both are fixed.
- **Script:** tools/rh_3_5_gaussian_estimates.py (log in logs/). No gap.

## Round 234 — RH §3.6.1 (Definition 3.112, the sharp estimate): the sum over zeros Q_D on actual zeros of three Dedekind zeta functions

- **Grep first:** round 216 used 1500 zeros of ζ for Thm 3.24's leading term, and round 223 the two-profile formula. Neither checked the size claim Q_D = ½mµR + O(mµ log(2/λ)) or its dependence on the field.
- **Reduction, exact:** for D = m·1_{maI}, Q_D = (m/(2ax))·T_K(λ) with T_K(λ) = (1/d)Σ_ρ |1 − e^{−λρ}|²/|ρ|². So the claim is T_K = R(1 − e^{−λ}) + O((1 − e^{−λ}) log(2/λ)).
- **Where ½mµR comes from, exact:** ∫(1 + q² − 2q cos λγ)/(1/4 + γ²) dγ = 2π(1 − e^{−λ}) with q = e^{−λ/2}. So the log|disc| part of the zero density contributes exactly R(1 − e^{−λ}), which is exactly ½mµR, with no error term.
- **Actual zeros:** I used 1500 zeros of ζ and computed all zeros of L(s, χ₋₄) and L(s, χ₅) up to height 300 (new tool tools/dirichlet_l_zeros.py; data in bsd/data/). That gives 203 and 214 zeros, matching Riemann–von Mangoldt, with first zeros 6.0209 and 6.6485. With the density tail added (cutting at 300 or 1980 changes the ζ sums by 0.08%), the normalized error (T_K − R(1 − e^{−λ}))/((1 − e^{−λ}) log(2/λ)) for Q, Q(i) and Q(√5) stays between −0.39 and 0.61 for λ from .62 down to .01. The three fields agree within 0.033 for λ ≤ .1, so the constant is absolute, as claimed. The smooth-density model gives 0.602 at λ = .01 (actual zeros: 0.606), and the error rises slowly toward 1, so the error term is sharp in form.
- **Field dependence:** (T_K − T_Q)/(1 − e^{−λ}) tends to R: 0.684 against log 2 = 0.693 for Q(i), and 0.795 against log 5/2 = 0.805 for Q(√5), at λ = .01. That is the coefficient ½ of mµR, measured.
- **Basis-box conversion:** log(16/ε + 3) ≤ log(16/ε) + ε/2 on (0, 1].
- **My errors:** my first boundedness test assumed the error decreases as λ → 0, but it increases slowly to its limit 1. My first control compared quantities that are not comparable, so I dropped it; test 4 is the real control on the coefficient.
- **Script:** tools/rh_3_6_1_sum_over_zeros.py DATA_DIR (log in logs/). No gap.

## Round 235 — RH §§3.4.3–3.4.4 (arrays of polynomial coefficients; the measure for linear signals)

- **Grep first:** no earlier round on §§3.4.3–3.4.4. They import [ERH, §7.4], which the Dec 12 review read, but the RH paper restates the measure and the basis formula itself.
- **The measure, exact:** U = √(2E)·G projects to the Laplace law, with density e^{−|r|}/2 and characteristic function 1/(1 + u²) (sampled and by quadrature of the mixture). ν_t has projected density (1/t²)Σ_n n e^{−n|r|/t} = 1/(2t sinh(|r|/2t))², which is at most 1/r² and tends to Λ's density 1/r².
- **One row and one tap:** ∫A₊ dν_t = |x| log 1/(1 − e^{−a/(t|x|)}) in one to three dimensions (quadrature). The wire count max_d [log C(N+d−1, d) + d log z]/N stays below log 1/(1 − z) and tends to it (within 0.001 at N = 10⁴). That is the Markov step that turns the sum into its largest term.
- **The universal increment's substitution:** [Z^n] f(Z + z) = Σ_j C(n+j, j) z^j [Z^{n+j}] f (exact, 20 random polynomials).
- **Basis formula ingredients, on random matroids of integer vectors:** greedy attains the brute-force maximum basis weight and the rank at every threshold at once (Edmonds). Inserting a form at weight A raises the maximum basis weight by (A − g)₊, where g is the largest threshold whose old forms span the new one. Using the largest old weight in place of g fails in 82 of 138 cases. Extrusion by A raises the maximum basis weight by rank·A₊, and min(u, v) + (u − v)₊ = u.
- **Read only:** the Hahn–Banach representation of one-row profiles, the reduction of several rows to one by extruding both lists, and the free tap operations (1)–(4).
- **My errors:** none.
- **Script:** tools/rh_3_4_4_linear_signals.py (log in logs/). No gap.

## Round 236 — RH §§3.4.5–3.4.8 (mask comparison; the uniform height bound; ordered limits; equidistributed residues)

- **Grep first:** no earlier round on §§3.4.5–3.4.8. Round 219's planar width model used the envelope bound that these sections prove, without checking the proof.
- **Mask comparison, by graphs (400 random reads):** the paper makes the read a family of terminal-to-terminal paths, with parallel edges for the pairs of each summand, and adds the mask as a new path of k + 1 clauses. At each threshold θ, rank(old + new path) − rank(old) − rank(isolated cycle) equals 1 exactly when g < θ ≤ f, where g is the bottleneck. So the increment bound is ∫(f − g)₊, as claimed. A maximum spanning tree's terminal path has minimum intercept g, and every non-tree edge lies below every edge on its tree path, which is the strictness the proof needs.
- **Example 3.62:** the substitution z₁ = −w gives the sign (−1)^j.
- **§3.4.6:** raising both tent intercepts by η changes the positive part only on (a − η/s, b + η/s). The ν_t-integral of the change is at most η(1/(a − η/s) − 1/(b + η/s)), and the secant tends to 1/a − 1/b (ratio 1.002 at t = 10⁴). min(A + η, B) + (A + η − B)₊ = A + η, and ∫_a^∞ dr/r² = 1/a gives the bound I/(Nt) ≤ 1/a.
- **§3.4.8:** in F_q, x^q = x turns a read to g(r) into one to q·g(r/q), so d·r on [a, qa] spreads to every [q^j a, q^{j+1}a]. Also d log q = ∫_a^{qa} d·r dr/r², the second-mask bound leaves exactly ∫ f₊ dr/r², the Vandermonde matrices over F_q (q = 2, 3, 5, 7) are invertible, and the entropy term is log(b/a).
- **Read only:** §3.4.7's stripping of scales (convex, bounded, nonincreasing remainders) and the secant argument for the refined cap.
- **My errors:** a crude Riemann sum for ∫_a^∞ dr/r² (now done by quadrature).
- **Script:** tools/rh_3_4_5_mask_comparison.py (log in logs/). No gap.

## Round 237 — RH §§3.4.10, 3.4.15–3.4.17 (the algebra of signals, Witt lifts, branches over a number field, copying digits)

- **Grep first:** round 224 checked §3.4.14's Witt conventions (Teichmüller digits, Dwork integrality), so that is not repeated here.
- **Order of composition in §3.4.16:** in K = Q(∛2, ω), with Galois group S₃, take the residue embedding u. Then Frob(u(σa)) = u(τσa) for every σ and every basis monomial at p = 5, 7 and 31. Here τ is the Frobenius of the prime u selects: a transposition at 5, a 3-cycle at 7, the identity at 31. That is the paper's φ(e_U W(z))_σ = (e_{pU} W(z))_{τσ}. The other order, u(στa), fails 16 times at p = 5 and 12 times at p = 7, so the order the paper wrote is the one that is right, and it matters because S₃ is not abelian.
- **Physical recovery (§3.4.17):** for alphabets of m p-adic integers with distinct residues (p = 3, 5, 7, 11), the Lagrange indicators are p-integral and ∏_{a≠b}(b − a) is a unit. The w-degree-i coefficient of ∏_a (X − a)^i·H_{b′}(X) at X = b + w is H_{b′}(b)∏_{a≠b}(b − a)^i, as stated. The hinge comparison bounds the loss by (m − 1)hs/c ≤ smh/c.
- **Bits good through all digits:** if B ≡ b mod p with b idempotent, then B^{p^m} ≡ b mod p^{m+1}. A residue that is not idempotent does not have this property. The lowest digit is Σ_c c·[z ≡ c], and subtracting it leaves a multiple of p.
- **§3.4.10:** the tap rule's remainder loss is at most (m − 1)(b − a)/t, and v(x^m) = m·v(x).
- **Probe sandwich (§3.4.17's last step):** sufficient minus necessary probe increments are at most k·s·mesh·Λ(shell), and both tend to the copy increment.
- **Read only:** the construction of the algebra by deductions (§§3.4.10–3.4.11), transport on bounded bands (§3.4.12), reading a signal from its projections (§3.4.13), and the claim that E([t]) is a unit times ξ (perfectoid; not modelled).
- **My errors:** none in the paper checks. I cleaned up a muddled first draft of the recovery test before running it.
- **Script:** tools/rh_3_4_16_branches_and_digits.py (log in logs/). No gap.

## Round 238 — RH §§3.9.2.1–3.9.2.6 (sector mass and type; merging consecutive slabs; fitting rotated cells into a sector)

- **Grep first:** no earlier round on §3.9. Round 216 checked Thm 3.24's sector-step constants only from the statement.
- **Sector mass:** ω(S) = √(2π)∫_S r dγ gives mass 1 to the half-space and 1/2 to each side of a transverse cut (Example 3.142), in dimensions 2–4. In the plane a sector of angles [t₁, t₂] has mass (sin t₂ − sin t₁)/2, and masses add over subdivisions.
- **Entropy bound of a type:** √(2π)E[(r − max(0, T max_i⟨n_i, x⟩))₊] decreases to ω(S) as T → ∞, for random polyhedral cones. That is the dominated-convergence step giving entropy ≤ ω log A.
- **Polars:** (S₁ ∩ S₂)° = S₁° + S₂° for polyhedral cones, by LP on 3000 vectors. The paper uses this to intersect two types.
- **Rescaling (§3.9.2.4):** ν_{t/g}(U/g) = g·ν_t(U) holds exactly. So do the score and baseline identities, and the axis-change enclosure r ∈ (r′/L, r′/l).
- **Merging slabs (§3.9.2.5):** m₀ = ⌈100Je^u/τ⌉ gives (J − 1) log(1 + 2e^u/m₀) ≤ τ/50. With v ≥ u + 10 log(2J/τ), 2m₀e^{−v} ≤ τ/2, so C₀ = 10 works, for J up to 1000 and τ down to 10⁻⁴. The deficit bookkeeping closes. The residual cut at ⟨n, x′⟩ = ηa₀/2 leaves one pairing ≥ ηa₀/2 on each side, and Example 3.146's pieces sum to x.
- **Fitting cells (§3.9.2.6):** a nonnegative affine function on a convex body in R^b has maximum at most (b + 1) times its average, with equality for a simplex with one facet at zero, as the homothety argument says. On the hemisphere, E[r] ≥ E[r²] = 1/(b + 1). The gnomonic chart's area element (1 + |x|²)^{−(b+1)/2} integrates to half the sphere. For a lower-triangular D with singular values within ε of 1, the strictly lower entries and |diag − 1| are bounded by ‖D − D^{−T}‖ ≤ 2ε/(1 − ε), which is the step that keeps the rotation from moving long sides into short ones. The fractional-linear identity holds symbolically.
- **Read only:** aperture and its preservation under mergers, the two-ultrafilter remark, John's ellipsoid step, §3.9.2.7's common average and §3.9.2.8's simultaneous digit conditions.
- **My errors:** my polytope sampler did not handle b = 1 (an interval) at first.
- **Script:** tools/rh_3_9_2_sectors.py (log in logs/). No gap.

## Round 239 — RH §§3.9.2.7–3.9.2.8 (the common finite average; Witt digit conditions on one cell): Hall matching and lengths

- **Grep first:** no earlier round on §§3.9.2.7–3.9.2.8.
- **Hall matching of frames:** I split the circle group into random arcs and gave each arc ⌊K·|arc|⌋ source copies and ⌈K·|arc|⌉ target copies. Source arc i joins target arc j when some pair of frames has A_t^{−1}A_s = R₀. In all 60 cases a source-saturating injection exists, which is the paper's Hall argument (right multiplication preserves Haar measure). A finite-group version (S₄ with random blocks) gives perfect matchings. Rounding the other way breaks Hall's condition every time, so the floor-at-source, ceil-at-target choice is what makes it work. The length ratio approaches 1 only as K grows (1.01 at the largest K here), which matches "the multiplier large enough".
- **Scales:** unit shifts by a generator are injective from the source exponent box into the target box extended by one, and the length ratio tends to 1 as the box grows.
- **Final bookkeeping:** with L and δ = e^{−L} as defined (C₁ = 20 here), R + (u + B)/m ≤ δ^{−1}, b ≤ δ^{−1} and U/m = O(δ^{−2}). The deficit error divided by dm is far below δ⁷ ≤ ε, over 20,000 random parameter sets. λ ≥ δ and λ + δ⁹ < .62. Enlarging the band changes M by a relative O(δ⁹/λ), and the band transfer comes out as (a e^{−δ⁹}, b) exactly.
- **§3.9.2.8, in finite abelian p-groups** (the setting of Lemma 4.83): the digit filtration of a submodule U, with lower p-orders first, has steps of length 0 or 1 that add to log_p|U|. In Example 3.148 the diagonal has the length of one rectangle. A new row on V₀ costs exactly length(V₀/V₁). Flatness: Tor₁^{Z/p^M}(Z/p, free) = 0, while Tor₁(Z/p, Z/p) ≠ 0 as a control.
- **Read only:** the source estimates' disintegration over the source partition, and the flatness of the spectral extension (Section 3.4.14's torsion-freeness).
- **My errors:** none.
- **Script:** tools/rh_3_9_2_7_hall_and_lengths.py (log in logs/). No gap. With rounds 238–239 every subsection of §3.9.2 has a round.

## Round 240 — RH §§5.1–5.2 (coherent arithmetic categories; slopes and filtrations) in subspace lattices

- **Grep first:** RH Ch. 5 had only round 218 (Lemma 5.24). Round 217 checked Lemma 2.15's layer cost on F₂⁴ flags, which is related but not the same.
- **Model:** the subobject lattices of F₂⁴ and F₂⁵ (67 and 374 subspaces), with length the dimension. The degree is a positive combination of Definition 5.14's scored-flag pairings plus a multiple of the length, which makes it supermodular with D(0) = 0, exactly as the paper's tilts are.
- **Exact checks:**
  - The path distance on the lattice (by BFS) is |X + Y| − |X ∩ Y|.
  - The pairing (5.6) does not depend on the enclosing interval, is supermodular, and has increments between l and u times the rank increment.
  - Lemma 5.9: H(x) = ∫(s − x)₊ dσ with σ of mass |B| and first moment D(B). The largest and smallest maximizers contain, and are contained in, every maximizer, decrease in x, and have lengths σ([x, ∞)) and σ((x, ∞)).
  - Subdividing at a maximizer gives the prefix the upper part of σ and the quotient the lower part.
  - (5.5)'s containment holds when the increments of D′ − D lie in [l, u]. An E outside those bounds breaks it 266 times.
  - Lemma 5.11's two-sided bound holds, and the second difference integrates to c²|B|.
  - Semistability (σ a point mass) holds exactly when D(X) ≤ µ|X|: true for D = µ|X|, false after a small tilt.
  - Direct sums add slope measures.
  - Definition 5.7's product grid, over Q with Kronecker products: lower-set dimensions are sums of graded products, unions go to sums and intersections to intersections.
  - Definition 5.15's tensor flag has slope measure equal to the convolution (F₂² ⊗ F₂²).
- **Read only:** Lemma 5.4's saturation formulas (5.2)–(5.3) in an abelian category, pole degrees, the semistable subcategory's abelianness, and tensor compatibility in general.
- **My errors:** my first slope-measure extraction counted float-duplicate breakpoints separately. My first semistability test had no semistable example, so it now includes one.
- **Script:** tools/rh_5_2_slope_measures.py (log in logs/). No gap.

## Round 241 — RH §5.3 (interval quotients, changes of lattice, Def 5.26, Prop 5.27) with actual primes

- **Grep first:** round 218 checked Lemma 5.24's (5.8) in a lattice model. This round is about the lattice changes that follow it and the mechanism of Prop 5.27, which Thm 5.29 relies on.
- **Model:** the classical one. Bundles are lattices in Qⁿ, the place p has weight log p, A[t] = p^{−t}Zⁿ, a lattice's degree is the log of its index over Zⁿ, and a rational cut X has saturated representative X ∩ L. Exact integer arithmetic (column Hermite reduction).
- **(5.10) and J:** d_L(X) = d_A(X) + (log p)·J_p(X, L) for random lattices between p^{−l}Zⁿ and p^{−u}Zⁿ. J doesn't depend on the bounds, J(X, L[t]) = J + t|X|, and the increments of J along X ⊆ Y lie between l and u times the rank increment.
- **Prop 5.27's mechanism, on 12 random scored flags in Q³ and Q⁴ and every prime below 60:** J_p(X, L_p(F)) ≥ ⟨X, F⟩, with equality except at 0–2 primes per case. Each exceptional prime divides the index of (X ∩ Zⁿ) + (F_s ∩ Zⁿ) in its saturation. These are the primes where reduction creates excess intersection, which Lemma 5.24's (5.8) bounds and which "g(X) → 0 as v leaves finite sets" says disappear. That is exactly what one sees.
- **Def 5.26 and tensor products:** L_p(F ⊗ G) = L_p(F) ⊗ L_p(G) as lattices (Z² ⊗ Z² and Z² ⊗ Z³, p = 2, 3, 5). The lower-set sums of saturated tensor pieces are saturated, which is the product-grid fact the paper uses.
- **Read only:** local objects and reduction (Defs 5.17–5.23) in the abstract, extended specialization, and the N-step limit and weak convergence in Prop 5.27.
- **My errors:** NumPy integers raised to negative powers turned into floats and broke the exact lattice arithmetic. My first index computation used a square root of Gram determinants. Both are fixed.
- **Script:** tools/rh_5_3_lattices_of_flags.py (log in logs/). No gap.

## Round 242 — RH §5.5 ((5.13), tensor-flag cells) and §5.8 (divisors at scale K, admissible matrices, Prop 5.53) with arithmetic in Z[√2]

- **Grep first:** no earlier round on §§5.5 or 5.8.
- **Arithmetic in Z[√2]:** valuations at split primes (generators by the Euclidean algorithm from √2 mod p), inert primes and √2. The product formula Σ_v n_v log|a|_v = 0, with n_v = local degree/2, holds for 300 random elements at all their places.
- **Admissible matrices (Def 5.52) over Z[√2]:** deg m(A) ≥ 0, and the positive part of m(A) bounds the negative part in weighted norm, as the product formula argument says. Budgets work as stated: m(AB) ≤ m(A) + m(B) + [∞] log n and m(A + B) ≤ max + [∞] log 2. The archimedean corrections are the ones that vanish after dividing by K.
- **Prop 5.53's degree-zero step:** take random degree-zero targets, with integer exponents at three split primes and arbitrary archimedean values. Then z = ∏π^e·ε^k hits the finite part exactly and the archimedean part within log(1 + √2)/2 = 0.441. That bound is attained, so it is half the regulator, as Dirichlet's theorem predicts. Normalized by K, the error tends to zero. m(Q_h) = h[∞] − h[q] up to (log q)/K.
- **(5.13) and Def 5.15's cells:** in the F₂ model of round 240 (F₂² ⊗ F₂³), every rectangle X ⊗ Y satisfies ⟨X ⊗ Y, F ⊗ G⟩ = |Y|⟨X, F⟩ + |X|⟨Y, G⟩. So the tensor flag meets a rectangle in the tensor of the induced flags, which is what the paper calls the two flags agreeing on each cell, and the degree rule (5.1) holds.
- **Read only:** §5.4's abelian envelope, §5.5's relaxed degrees and conditioning by trials (ultraproduct arguments), Lemma 5.54's integral-graph data.
- **My errors:** a brute-force search for generators of large split primes ran too long, so I replaced it with the Euclidean algorithm.
- **Script:** tools/rh_5_8_divisors_and_matrices.py (log in logs/). No gap.

## Round 243 — RH §5.9 ((5.22), Example 5.60) and §5.10.1 (the permutation criterion for diffuseness)

- **Grep first:** no earlier round on §§5.9–5.10.
- **(5.22), in the F₂⁴ model:** sup_X (d(X) − mδ(X, Y)) decreases to d(Y) as m grows. It equals the tilted transform at m, for the flag with score 2m on Y and 0 on the quotient, minus m|Y|. That is how the paper shows strong extensions preserve every cut's degree.
- **Example 5.60:** the measures (1 − 1/t)δ₀ + (1/t)δ_t converge weakly to δ₀ while their first moment stays 1 and ∫(|s| − a)₊ tends to 1. This is the reason for the uniform integrability condition (5.23) in Thm 5.62.
- **Gradings and rescaling:** a grade t multiplies masses and degrees by t, and rescaling degrees by c multiplies slopes by c.
- **§5.10.1, for vector spaces:** the normalized permutation character is τ(π) = d^{cyc(π) − n}. For A the average of l transpositions (i j), τ(A*A) = 1/l + (1 − 1/l)·b/d³ exactly in the group algebra, with b = trace of (1 2 3) on X^{⊗3} = dim X. That is the Okounkov–Olshanski identity the paper uses to show b ≥ 0. Since b = dim X > 0, no nonzero vector space is diffuse, as one expects (diffuse objects need the extension). Q[S_n] splits: the squared hook-length dimensions sum to n! for n ≤ 7.
- **Read only:** Thm 5.62's ultraproduct construction, §§5.10.2–5.10.4 (exchanges of asymptotically full rank, removing the auxiliary factor), §5.4, §5.6 and §5.7.
- **My errors:** I dropped one check of mine that was a tautology.
- **Script:** tools/rh_5_9_limits_and_diffuse.py (log in logs/). No gap. With rounds 240–243, every section of RH Ch. 5 that has arithmetic or finite combinatorics has a round. What is left is the ultraproduct and extension machinery (§§5.4–5.7, Thm 5.62's proof, §§5.10.2–5.10.4).

## Round 244 — RH Thm 10.19(iii)–(iv) (reversal, effective widths, volumes) in the classical curve model

Rounds 8 and 14 had read the reversal identity and energy ≥ 0; this round tests the volume statements in a model where
everything is computable. Factors are affine lines with polynomials of degree ≤ w_i; a profile between factors i and j
is a set of curves x_i = x_j^k with vanishing orders m_k.

- **Reversal and effective widths:** seen from j the same curves have frequency 1/k, so µ(P_ji) = Σ k·m_k = ν(P_ij),
  and the two formulas u_i = w_i − Σ_j µ(P_ji) = w_i − Σ_j ν(P_ij) agree.
- **Volumes:** the space of sections vanishing to the given orders (exact integer linear algebra, rank mod a large
  prime, on 6 cases with 2 and 3 factors, k up to 3, m up to 2) has dimension Π(u_i + 1) exactly. So the normalized
  volume is Π(u_i)₊, which meets the bounds 0 ≤ V ≤ Π(u_i)₊ of (10.19) with equality and is nondecreasing and convex in
  each u_i, with Lipschitz constant the volume with factor i removed.
- **Control:** charging the target factor µ = Σ m instead of ν = Σ k·m gives the wrong count (54 against 42) once some
  k > 1, so the frequency R(z) in the degree scaling is needed.
- **Scaling:** multiplying a frequency and the matching width by c multiplies the normalized volume by c, as in
  R(z)V = H(K[P_z], R(z)w).
- **(10.11):** splitting a test of mass b into N equal tests reduces Σ b_i² from b² to b²/N.
- **Limit of the model:** it is the classical, split case, where volume equals the product; it checks the bookkeeping,
  not the paper's inequality V ≤ Π(u_i)₊ in its non-split generality. Cor 10.20 and Lemma 10.21 are read only.
- **Script:** tools/rh_10_19_volumes_curve_model.py (log in logs/). No gap.

## Round 245 — Ш Thm 8.19 (simultaneous divisibility), Def 8.20 (digit bars and probes), Example 8.21

First round on Ш Ch. 8 (the grep found no earlier pass; DEPENDENCIES listed Chs. 8–9 as unexamined). Exact Witt
arithmetic: W(F_3) as Z/3^N and W(F_4) as Z_2[ζ₃] mod 2^N, with [α] = ζ₃.

- **Def 8.20, annihilators:** p^m c = 0 in R_k exactly when c ∈ p^{(k−m)₊}R_k, for Z_3 to k = 5 and Z_2[ζ₃] to k = 4.
  Control: in Z_3 × F_3, where p is a zero divisor, (0, 1) is killed by p but not divisible, so "p regular in R_0" is
  needed.
- **Def 8.20, lifts:** the probe equation Σ c_i x_i = 0 in R_k/(Θ^{tρ}) is unchanged by shifting a lift by p^{m_i} or by
  Θ^{b′_i}. Control: with probe depth t > b′_i the second shift changes it, so the bound t ≤ b′_i is needed.
- **Example 8.21, first part:** m layers of length (b′ − a)ρ against ω dr/r on [1, p] give (b′ − a)ωm log p, and the
  dilated shells [p^j, p^{j+1}) partition a band, so each record contributes its full log length.
- **Example 8.21, second part (p = 2):** the row (−[α], 1) kills the graph of multiplication by [α]; no nonzero integer
  row mod 2^k does, and its value at (1, [α]) is 2^j times a unit with j < k (all rows, k ≤ 5). Frobenius ζ ↦ ζ² moves
  the graph to a complement (intersection 0, sum everything), since ζ − ζ² is a unit at 2. This is the paper's reason
  for allowing Witt scalars even for cyclic digits.
- **Thm 8.19's errors:** ε* = exp(−n^{.25}) ≤ n^{−.6} ≤ n^{−.5} holds for every n ≥ 2 (smallest log margin 0.30).
- **Read only:** the mesh condition (automatic for rational positions), the entropy estimate of §8.2.6 and the image
  and kernel estimate of §8.2.5. I dropped two checks of mine that were tautologies.
- **Script:** tools/sha_8_19_digit_probes.py (log in logs/). No gap.

## Round 246 — Ш Thm 8.40 (successive tests), parts (1) and (3), in the Shannon depth model

The test value of reads at depths d_i is modelled by R(d) = ∫₀^∞ H(X_{i : d_i ≥ t}) dt, the Lovász extension of the
entropy set function, on random joint laws (alphabets 2–4, four or five symbols). Rounds 219–221 used a similar model
for RH §§3.4.26 and 3.4.34; this round tests Ш's own list of rules.

- **Part (1):** R is jointly convex, homogeneous and zero at depth 0; monotone under appending a request and deepening a
  read; Lipschitz in each depth with constant log|alphabet|. A request whose signal is a function of signals read at
  least as deep is free, and two generators of one partition give the same values.
- **Part (3):** values add on independent products, are invariant under permuting inputs, and an all-zero arena stays
  initial.
- **Control:** with H² in place of H (not submodular) joint convexity fails, so submodularity is what part (1) rests on.
- **Read only:** part (2) (global minus local, savings) and the realization statement.
- **Script:** tools/sha_8_40_successive_tests.py. No gap.

## Round 247 — Ш Thm 8.45, the Wishart estimate (read from the page image, p. 204)

- **Claim:** for J ≤ l, m ≥ l and (m − l)B ≥ (1 − η)lA, E tr(XX* − Y*Y)₊ ≤ lJA(η + √(J/l) + (B/A)√(Jm)/l). Monte
  Carlo (4000 samples, 4σ) on 36 settings at the boundary of the hypothesis, l up to 8: holds everywhere, with
  margin at least 0.75·lJA, so the bound is far from sharp there.
- **Controls:** m = l with small B, and (m − l)B far below (1 − η)lA, both break the bound, so each hypothesis is needed.
- **l = m = 1:** E(Σ|x_j|² − |y|²)₊ = M − B + B∏(1 + A_j/B)⁻¹ exactly (matched by Monte Carlo), and this is at most
  M²/B, which gives the paper's cost ≥ hM(1 − M/B) for arbitrary X-masses.
- **Read only:** the cost rules for pure tasks and the reduction of §8.6 from digits to the Wishart bound.
- **Script:** tools/sha_8_45_wishart.py. No gap.

## Round 248 — Ш Thm 8.64 (translation of depths), Example 8.54 and §8.7.4's arithmetic (page image, p. 223)

With e_j = exp((log d)^j):

- **Example 8.54:** (L, B, U, G) = (e₁₄, e₁₅, e₁₆, e₁₈) has each log dominating ten times the previous one exactly when
  log d ≥ 10, so "large d" means d ≥ e¹⁰; m ~ d is o(L).
- **Thm 8.64's example:** e₁₄ − 2(log d)¹⁰⁰ ≥ d²⁰⁰ holds from log d ≥ 1.5035 (d ≥ 4.5) and fails just below, so with
  |a|, |t|, |f| ≤ e₁₀₀² the error per unit mass is at most exp(−d²⁰⁰), as stated.
- **§8.7.4 multiplier share:** w/v = 1 + O(e^{−B}) when the signs agree and ve^L = o(ε); with opposite signs the ratio
  is near −1 (control), so the sign agreement is used.
- **§8.7.4 masses:** the log-gradient of (1 + |s|²)^{−(m+2)/2} is −(m + 2)s/(1 + |s|²), of norm at most (m + 2)/2, so a
  translation with (m + 2)εe^B small changes sector masses by less than a factor 2 (exact integrals in m = 1, 2).
- **Read only:** Lemma 8.63 and the linearity and reverse-translation arguments.
- **Script:** tools/sha_8_64_translation_parameters.py. No gap.

## Round 249 — Ш Thm 9.6 (tensorization of optimal scores), Defs 9.2–9.4, Examples 9.5 and 9.13, Thm 9.27's units

First round on Ш Ch. 9. Linear model over F₂: an input is uniform on a subspace V, e(x) = log|V|, a test output Mx has
e = log|MV|, and the score of Def 9.4 is Le(x) − 2LE e(Mx) at height 0.

- **Tensorization (Thm 9.6's joint upper bound):** over all 67 subspaces of F₂⁴ and 2825 of F₂⁶ (shapes 2+2, 2+4, 3+3),
  the best joint score with block-diagonal tests, block choices coupled or independent, never exceeds the sum of the two
  optimal scores, and independent products attain the sum. The reason is the chain rule: conditioning on the first
  block leaves a valid input for the second. Control: a test that reads x₁ + x₂ breaks tensorization (the antidiagonal
  scores n₁ log 2 > 0), so the block structure of the tests is what the theorem uses.
- **Rules:** the triangle inequality e(A, B + C) ≥ e(A) + e(C) holds whenever C's inputs are separate (300 random cases);
  with shared inputs (A = C = I, B = 0) it fails. Capacity bounds every output.
- **Examples:** 9.5's padding test has score −h, maximum 0 at the zero input; 9.13's e(u₁ − u₂) for independent copies
  is the full entropy of a wire.
- **Thm 9.27 / Def 9.28:** the raw entropy rωk log 2 divided by nrW is the capacity (ω/W)k log 2/n for every r. Across
  chapters, Thm 9.27's k = ⌈n/log 2⌉2^{⌈log₂ e₂₅⌉} with n ≤ e₁₀₁ satisfies Def 8.55's k ≤ exp L with L = e₁₄
  (Example 8.54) once log d ≥ 1.25, well inside Example 8.54's own log d ≥ 10. For the record, M = exp(d^{.001})
  overtakes e₁₀₁ only for log d ≥ about 1.4 × 10⁶; "sufficiently large d" there is very large, as the paper allows.
- **Read only:** Thm 9.9 (simultaneous feasibility of Q1–Q7, H1–H5) and the realization argument of Thm 9.27.
- **Script:** tools/sha_9_6_9_27_tensorization.py. No gap.

## Round 250 — Ш §8.2.5 (local cost of simultaneous Witt equations) and §8.2.6 (entropy under divisibility conditions)

The proofs behind Thm 8.19, which rounds 245–248 had only read.

- **§8.2.5, powering:** a ≡ b mod p gives a^{p^N} ≡ b^{p^N} mod p^{N+1}, and x^{p^{K−1}} is the Teichmüller lift mod p^K
  (p = 2, 3, 5, 7): the step "successive powering improves the congruence modulo p to one modulo p^{N+1}".
- **§8.2.5, flatness:** R₁ over R_M has the periodic resolution by p and p^{M−1} (ker p = im p^{M−1}, ker p^{M−1} =
  im p) over Z_p and the unramified Z₂[ζ₃]. Control: over Z₃ × F₃, where p is a zero divisor, exactness fails, so
  "regularity before truncation" is used.
- **§8.2.5, killing digits:** for random submodules U of sums of Z/p^{k_i}, the successive digit layers sum to length U,
  and image and kernel lengths of a row map add to the source length; these are the two facts behind "the two lengths
  add up to the total length of the input rectangles".
- **§8.2.6, revealing:** the residual entropy is H(X) − H(f(X)).
- **§8.2.6, an unramified prime in (n, 2n]:** a ramified prime contributes at least (e − 1)/e·log p ≥ (log p)/2 to the
  log root discriminant (exact cyclotomic discriminants, m ≤ 400). With real prime counts to 2·10⁶, the primes in
  (n, 2n] outnumber the possible ramified ones as long as R < about n/2; Thm 9.27's R ≤ d^{.0001} is far below
  e₉₉ ≤ n, so the step holds with room to spare.
- **Read only:** the shell construction and filtration argument imported from RH §§3.4.33 and 3.9.2.8, the moving of
  starts, and the fiber-size count in §8.2.6.
- **Script:** tools/sha_8_2_5_witt_cost_and_primes.py. No gap.

## Round 251 — Ш §8.6.1 (the proof of Prop 8.43: replacing a factor, separating digits by depth, fresh inputs)

Mostly deductions, checked symbolically; the digit gate exactly.

- **Digit depths:** with a_i = (k − i)/(1 − b) and D_i = 1 + (1 − b)a_i, the identity (1 − b)a_{i−1} = D_i holds
  identically and (1 − b)a_j − D_i = i − 1 − j ≥ 0 for j < i, which is why the lower digits' products are free at D_i.
  Control: a_i = k − i (without the division by 1 − b) breaks the overlap.
- **Depth rule:** moving digit i up to a_i gives the output residue free at (1 − b)a_i; moving back costs at most
  (1 − a)a_i; the final depths are 1 − (b − a)a_i, least at i = 1, so the factor is (1 − (b − a)a₁)₊. When (b − a)a₁ ≥ 1
  the factor is 0 and the comparison gives only nonnegativity, as the paper says. Control: a share above b breaks the
  free read. Cross-check with Lemma 8.63's shares v(1 ± e^{−B/2}): (b − a)a₁ ≤ 4e^{L−B/2}, so the factor is essentially 1
  where the paper uses it.
- **Digit gate:** subtracting the lower-digit products leaves p^{i−1}x_i y mod p^i, and multiplication by p^{i−1} is
  injective on Z/p (exact, p = 2, 3, 5, k ≤ 4); the k digit records encode one p^k-valued record bijectively.
- **Fresh inputs:** A* − A_p ≤ (C_y − e(y))/a = L/a follows from the two evaluations of the shifted test.
- **Read only:** the leakage upper bound by tangent and secant comparisons back to the initial arena.
- **Script:** tools/sha_8_6_1_digit_depths.py. No gap.

## Round 252 — Ш Lemma 8.63 (output of a single hop), the steps of its proof

- **Keeping one product per probe:** the tangent l_c(t) = 2ct − c² is affine, and t² − l_c(t) = (t − c)², so on a trimmed
  bin its own tangent is strictly the largest. Deduction: the slot scores satisfy (1 − v)l_{c₁}(t) + v·l_{c₂}(s) ≥
  (1 − v)l_c(t) + v·l_c(s) = l_c((1 − v)t + vs), the probe score, with equality only when both factors come from the
  probe's bin. So the Jensen rule of Thm 8.45 deletes exactly the cross-bin products. Checked on 2000 random bin grids.
  Control: on an untrimmed bin boundary two tangents tie, so the trims of η∆ are needed for strictness.
- **Shares:** w = vs/((1 − v)t + vs) = v(1 + O(∆)) for t, s in one bin; with w within v(1 ± e^{−B/2}) the normalized
  coordinates are within O(e^{−B/2}) of r.
- **Angular mass:** c_m = Γ((m + 2)/2)/π^{m/2} normalizes c_m(1 + |s|²)^{−(m+2)/2} (m = 1–4), and a small far cube has
  mass c_m h^m R^{−(m+2)}, the formula behind log mass = −G + o(G).
- **A/M ≤ e^{−30L}:** needs G/4 ≥ 31L with (L, G) = (e₁₄, e₁₈), true from log d ≥ 1.15, so the scalar Wishart bound
  hA(1 − A/M) is within e^{−30L} of hA.
- **Read only:** the summation of subslot masses against probe depths (the 1 − e^{−20L} claim) and §§8.6.2–8.6.3.
- **Script:** tools/sha_8_63_single_hop.py. No gap.

## Round 253 — RH §§3.4.9, 3.4.11–3.4.13 (the algebra of signals): a step-by-step proof check

These sections are deductions, so this round checks the argument step by step; the write-up is
nodes/rh_3_4_9_13_algebra_of_signals.md. Each step is also tested in a classical model: Laurent polynomials with the
3-adic Gauss norm, frequency = exponent, e_U = truncation.

- **§3.4.11:** cut-mask clauses, uniqueness of summands, idempotence, refinement without boundary terms, product rule
  and agreement across apartments all follow as written. Example 3.73's excess integral is exactly (t^{1/3} − b)²/t.
- **§3.4.12:** the LP step works, and its "for large t" means t ≥ Σ c_i. Off U, Σ c_i g_i ≤ (Σ c_i)·max g, so
  t·max g − d ≥ −C once t ≥ Σ c_i (checked on 209 random polygons; an unbounded direction has no certificate). The
  slab estimates and transport follow.
- **§3.4.9.2:** θ_i e_U = e_{p^i U} θ_i follows from θ intertwining projections and φe_V = e_{pV}φ. On Z_p[√p],
  ξ = (T − [t])(T + [t]), so ξ_σ = T − [t] divides ξ.
- **§3.4.9.3, §3.4.13:** (sr − v)₊ dr/r² is invariant under r ↦ pr, v ↦ pv, so each Frobenius shell contributes the
  same, which is why one interval suffices. The mask bound only decreases under refinement, and the order of two probes
  doesn't matter.
- **Cited, not re-derived:** Fontaine's ker θ = (ξ), and RH §3.4.3's infimal-convolution read.
- **Script:** tools/rh_3_4_9_13_algebra_of_signals.py. No gap.

## Round 254 — RH §§3.4.27–3.4.29 (operations on the observed tuple, vanishing of entropy, splitting): proof check

Grep found no earlier pass. Deductions checked step by step in nodes/rh_3_4_27_29_operations_splitting.md (11 steps);
explicit constants and controls in the script.

- **§3.4.27:** subadditivity and the recipe comparison are both sublinearity. The reveal step uses a lemma the text
  states in one sentence: a sublinear function that is linear on two spanning lines is linear. I wrote out its
  two-line proof. It needs linearity on whole lines, which the paper's motions give. Controls: one line only, or rays
  only, is not enough. The Ruzsa-type inequality e(A + C) + e(B − C) ≥ e(A + B, A + C) ≥ e(A + B) + e(C) holds on
  random laws over Z/m, and dependent C (C = A) breaks it.
- **§3.4.28:** the vanishing criterion and the micro argument follow; π^e = p·unit in Eisenstein components.
- **§3.4.29:** min{h, b}₊ ≤ h₊1_{b>0}, and the √(2π) normalization makes a copy along H cost at most log M. The slope
  density is ½(1 + t²)^{−3/2}. In splitting, the weights total at most 1 + ε, and with the paper's m and ε the loss is at
  most δ/5 + δ/4 (worst 0.23δ over a grid). Compactification tails are 1 − T/√(1 + T²) ≤ 1/(2T²), and the paper's T
  gives loss ≤ δ/(2T).
- **Script:** tools/rh_3_4_27_29_operations_splitting.py. No gap.

## Round 255 — RH §§3.5.4–3.5.5 (pressure comparison for terminal bits; recovering the bits and the wires): proof check

Round 237's note listed §3.5.4 and §§3.5.5–3.5.7 as read only; this round checks §§3.5.4–3.5.5 step by step
(nodes/rh_3_5_4_5_terminal_bits.md, 11 steps).

- **§3.5.4:** the scale coefficient α equals the sum of the terminal entropies. The text says "by sublinearity", which
  gives only ≤. Equality uses round 254's lemma on m axes: sublinear and linear on each coordinate line implies
  linear. Control: max(x₁, …, x_m, 0) has diagonal slope 1, not m. The concavity bound
  (z_{l′} − z_l)₊ ≤ (l − l′)/(l″ − l′)(|z_{l′}| + |z_{l″}|) holds, and a convex control fails. The wire value is the
  Gibbs identity H − (s/T)E[deg] = log Z_s, exact. The tent integral is exactly l log(9/8) for every p,
  Z₁Z₂/Z_{3/2}² → 9/8, Z₁/Z₂ = 1 + e^{−1/T} ≤ 2, and the η-strips cost (5/4)lη².
- **§3.5.5:** (b + w)(b + w − 1) = (2b − 1)w + w² for b ∈ {0, 1}, and [z(z − 1)]^h P_i(z) is triangular in w with
  diagonal P_i(b) = [i = b] (h ≤ 6). At b = ½ this fails, so b² = b is used. The scores match the paper: diagonal
  −(4h + 1)l/T against wire −4hl/T, and the second sensor is exact.
- **Script:** tools/rh_3_5_4_5_terminal_bits.py. No gap.

## Round 256 — RH §§3.5.6–3.5.7 (archimedean norm of the retained tensor; simultaneous approximation at infinity)

Grep: only round 237's "read only" note. Checked step by step in nodes/rh_3_5_6_7_norm_and_approximation.md (9 steps).

- **§3.5.6:** the move count (NT/η)(H_l + 4δ + m/T) follows from the cutoff and round 255's final group score. The
  binomial bound C(n, k) ≤ e^{gk}(1 + ε_g)^n is (1 + x)^n ≥ C(n, k)x^k at x = ε_g = e^{−g}; a smaller ε fails. The
  histograms tend to exponential laws with means ½ and 1, and unused wires cost log(1 + 10gT)/t → 0.
- **§3.5.7:** the error on orthogonal blocks is E(Σ|c_ι|²)^{1/2}, and aligned errors exceed it (control). Rounding a
  value prescribed at one archimedean place in 2^{−h}O_F has error ≤ 1.09·2^{−h} in Z[√2], Z[(1+√5)/2] and Z[√3]. The
  margins z_l − 2δl and the final split with constant C + 1 hold, and the G₀ terms cancel since Σ n_σ = 1.
- **Read only:** the Cauchy bound for the inverse Gaussian change of basis.
- **Script:** tools/rh_3_5_6_7_norm_and_approximation.py. No gap. All of §3.5 is now checked.
