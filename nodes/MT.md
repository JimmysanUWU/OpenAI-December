# MT: Mumford–Tate conjecture for abelian varieties (and 1-motives)

- **Paper / location:** The-Mumford-Tate-conjecture-for-abelian-varieties-December-11-2026, `thm:mt`, `thm:mixed`, `cor:finitegen`; key steps `prop:normalizer`, `prop:curves`, `cor:jets`
- **Lean counterpart:** none (no Mumford–Tate statement in `lean/ComparatorChallenges`)
- **Tag:** NEW (normalizer criterion by an interpolation determinant), ADAPT (reduction, 1-motives)
- **Owner:** C
- **Status:** **checked:C** first pass of the whole paper (§§1–6), no gap; conditional on Monodromy M3 (`thm:Norbit`, used as [Estimates, Thm 6.1]) and M4 (`thm:period-orbit`, only for the period corollary), plus cited published results. Second reader pending.

## Exact statement
`thm:mt`: for every abelian variety A over a number field F ⊂ C and every prime ℓ, G_ℓ = MT(A)_{Q_ℓ} inside GL(W_{Q_ℓ}), where G_ℓ is the identity component of the Zariski closure of Galois.
`thm:mixed`: the same for a finite sum of 1-motives over a number field. `cor:finitegen`: the same over any finitely generated subfield of C.

## Uses
- Monodromy M3 (`thm:Norbit`, cited as [Estimates, Thm 6.1], number field case) with the Hodge filtration comparison [Estimates, Thm 5.5] (part of M1) and the fixed lattice comparison [Estimates, §8.4].
- Monodromy M4 (`thm:period-orbit`, [Estimates, Thm 7.3]) for the period corollary trdeg Q̄(P_A) = dim MT(A) only.
- Published: Deligne (absolute Hodge cycles), Faltings (semisimplicity, isogeny, Lemma 5 on heights), Larsen–Pink Thm 4.3, Bogomolov, Serre/Zywina connectedness, Pazuki (theta height vs Faltings height), Pink and Faltings–Chai (toroidal and minimal compactifications, Fourier expansion principle), Kneser–Platonov strong approximation, Bosch–Güntzer–Remmert, Jossen (1-motives), Deligne Hodge III, Cadoret–Moonen, Barbieri-Viale–Srinivas.

## Check log
- 2026-12-13 C, §2 reduction to the normalizer criterion. Orbit estimate hypotheses: U = End(W)^{⊕r}, U^∨(−1) ≅ r copies of H^1(A)^{⊗2} with Hodge indices 0..2, presented inside H^2(V×V) for V = C − p affine (Gysin at p is an isomorphism, so H^1(C) = H^1(V)). Applied to the tuple of matrix units = id_E. S is a unital algebra descending to Q; R = {g ∈ M : c_g ∈ S}° is a group by Cayley–Hamilton; R_{Q_2} = D by the inner derivation and commutant argument (Faltings commutant). Complementary ideal is zero; Larsen–Pink Thm 4.3 passes to every ℓ. No gap.
- 2026-12-13 C, §3.1 level structures. (eq:norm-action) via the isogeny C°×H' → N°, which is locally open. Hecke point conjugation bρ(e)ρ(t) = ρ(et)b, b centralizes C_H so it descends to X_n (X_n is the quotient by C_H mod ℓ^n, line 505). No gap.
- 2026-12-13 C, §3.2 separation. If dΨ vanishes on the tangent to H(R)x then Z_x normalizes Lie H_R, so the Hodge circle and weight scalars normalize H, so M does (contradiction). Strong approximation omitting only the isotropic place w gives density in H'(R). No gap.
- 2026-12-13 C, §3.3 word length. Solovay–Kitaev: precision ε → Cε^{3/2} at length ×C, so O(log log m) rounds, length O((log m)^C), hence k ≤ C(log m)^C. No gap.
- 2026-12-13 C, §4.1 area and Levi form. df(v) = −E_v, Hess f = 2‖R_v‖², E_{Jv} = −2⟨R_v, Z_z u⟩ give (eq:norm-levi) D_f(v) ≥ c(|df(v)|² + |df(Jv)|²) and ‖dΨ‖ + ‖D_Ψ‖ ≤ C√D_f. No gap.
- 2026-12-13 C, §4.2 truncation. λ² ≥ c/y_g from the period norm (s ≠ 0: second term ≥ c; s = 0: first term ≥ c/y_g). u_B ≤ C − c·y_g from positive definite Fourier indices (boundary sections kill singular indices). Cutoff energy: φ∘u_B with φ convex, φ'' ≥ ce^{−βn} on the transition, ∫Δ = 0 gives ∫|dχ_n|² ≤ Ce^{−βn} deg. No gap.
- 2026-12-13 C, §4.3 energy decay. Injectivity: τ and γ^{-1}τ integral, congruent mod ℓ^n (Γ_n fixes τ mod ℓ^n), norms ≤ e^{2εn}; λ ≥ ce^{−βn/2} so a nonzero integral tensor has norm ≥ ce^{−Cβn}; contradiction for ε, β small against log ℓ. R_T chain rule: R'' = −ηR' absorbed by (eq:norm-levi) below T, transition costs −Ce^{−ηT}. Cauchy–Schwarz gives |∫χ_nΔr_n| ≤ Ce^{−βn/2} deg. Hence (eq:norm-energy) with c = min(β/2, ηε). No gap.
- 2026-12-13 C, §4.4 multiplicity bound. Test function Σ_y log‖z−y‖ · spatial cutoff · Ψ-cutoff of width c_0/(4m) (disjoint since centers are c_0/m apart in Ψ). Levi form ≥ −C − Cm^C D_f off the centers; point masses 2π·mult (generic linear form order on each branch); ∫Δ = 0 gives Σ mult ≤ C(1 + m^C e^{−cn}) deg, bounded for n ≥ c_1 log m. c_2 is independent of m. No gap.
- 2026-12-13 C, §4.5 `cor:jets`. With c_2 ≥ 3: b*L_n − 2E is nef (strict transforms: deg − 2Σmult ≥ 0; exceptional curves positive), b*L_n − tE ample for small t, so b*L_n − E is ample (convex combination). Serre vanishing gives H^1(L_n^D ⊗ I_S^D) = 0 for D large. No gap.
- 2026-12-13 C, §5.1 heights. Faltings isogeny bound ½ log deg φ ≤ 2kg log ℓ (kernel killed by ℓ^{2k}); Pazuki theta height comparison; theta constants of even level r ≥ 4 have no common zero including the boundary (lower genus thetanulls, 1 in genus zero), so e·h_L = M·h_Θ + O(1). Gives h_L(p_i) ≤ C(k+1). No gap.
- 2026-12-13 C, §5.2–5.3 determinant and local bounds. R_D = m·d_D rows, nonzero a_D by `cor:jets`. Product formula on B_iv gives Σ_v w_v log B_iv ≤ C(k+1). Level only affects places over ℓ: O(n) cyclic ℓ-steps, Kummer roots of units of the Tate algebra (trivial Picard), radius ×ℓ^{−3} per step at p = ℓ so the binomial series converges, total ℓ^{−O(n)}, giving the n·1_{v|ℓ} term in (eq:norm-entry). No gap.
- 2026-12-13 C, §5.4 common chart. Good embeddings of weight ≥ 1/(2[K:Q]) by averaging. Number of level maps ≤ C(k+1)^C independent of n: δτ is integral with coordinates ≤ C(k+1)^C and, with a_ℓ mod ℓ^a, determines a_ℓ mod C_H (stabilizer of τ is exactly H). Pigeonhole gives q ≥ cm/(k+1)^C centers in one fixed polydisc. No gap.
- 2026-12-13 C, §5.5 product formula. Truncation degree P = ⌊αq^{1/N}D⌋ gives ≤ q·d_D/2 monomials for α^N ≤ 1/2; the jet matrix factors through the (Ω−Ω_*)^β columns, so rank ≤ q·d_D/2; multilinear expansion forces ≥ q·d_D/2 error rows, each with extra e^{−cP}. Saving per DR_D is c(q/m)(P/D) = cα q^{1+1/N}/m ≥ c m^{1/N}/(k+1)^C. Parameter discs lift after dividing radii by C(k+1) (Cayley transform plus Schwarz, Y_0 ≤ C(k+1)). Hadamard and 2^{q d_D} terms are o(DR_D). Sum: 0 ≤ C(k+1+n) − c m^{1/N}/(k+1)^C, contradiction since k, n are polylog in m. No gap.
- 2026-12-13 C, §5.6 isotropy. F_0 totally real of prime degree q > [L_0:Q], [P_0:Q_ℓ], Eisenstein elsewhere, P_0 factor at ℓ by Krasner; coprime degrees give linear disjointness; Res_{F_0/Q}(H_{F_0}) on W⊗F_0 is almost Q-simple and isotropic at a place over ℓ; projecting to one factor recovers the claim. No gap.
- 2026-12-13 C, §6 consequences and 1-motives. Lie algebra argument: ad(e) acts by −j on weight lowering by j, invertible on U_H; [d−h, e] ∈ U_H forces d−h ∈ U_H, so D ⊆ H. Proper inclusion test: simple quotients of L_H/L_D embed in H_1(B) or Q_ℓ(1) (unipotent radical acts trivially on simples; polarization); pullback to C_H is Hodge by the Tate theorem for 1-motives (Kummer injectivity via Mordell–Weil, Lang–Néron and freeness of F^×/K_0^×), so the map is H-equivariant and kills [U_H, e] = U_H, contradiction. `cor:finitegen`: MT(B_b) ⊆ G_ℓ(B) at algebraic fibers, J generated by them, Hodge morphism lands in J_R at a dense set hence at x. No gap.

## Verdict
Airtight on a first single read, conditional on M3 (and M4 for the period corollary) and the cited published results.

## Points for the second reader
1. The count of level maps being independent of n (§5.4) uses that X_n is the quotient by C_H mod ℓ^n and that τ has stabilizer exactly H.
2. The saving (q/m)(P/D) and the requirement α^N ≤ 1/2 (§5.5).
3. The radius ℓ^{−3} per Kummer step at p = ℓ (§5.3), which is where n enters the final inequality.
4. Uniform-in-m constant c_2 in `prop:curves`, via n ≥ c_1 log m absorbing m^C e^{−cn} (§4.4).

## Second reader
<A appends here>

## Distillation hook
Transcendence-style interpolation determinant run on a Shimura variety: Hecke points as interpolation nodes, a Seshadri-type multiplicity bound with constant independent of the number of nodes (from exponential energy decay at level ℓ^n), and a product formula saving from many conjugates sharing a chart. The Galois hypothesis enters only through counting level markings.
