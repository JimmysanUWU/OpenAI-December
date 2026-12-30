# The Lean statement of full BSD against the paper

Files: `lean/ComparatorChallenges/NumberFieldBSD.lean` (636 lines) and `StrongBSD.lean` (179 lines) at `0364b3e`. Read in full.
Paper: Theorem 1.1 of the general BSD paper with its definitions of Ω_K, R_K and c_v.

**Verdict.** Both statements say what the paper says. No hypothesis is hidden and no definition makes the statement empty.
Only statements were compared. The Lean proofs were not read or built here.

## NumberFieldBSD, field by field
| Ingredient | Lean | Paper | Match |
|---|---|---|---|
| Abelian variety | proper, smooth, geometrically integral commutative group scheme over K, given by its points on K-algebras | A/K | yes. K and algebras live in `Type`, which loses nothing |
| Euler factor | reverse characteristic polynomial of geometric Frobenius on inertia invariants of Hom(T_ℓ A, C), for every ℓ prime to v, every embedding Q_ℓ → C and every choice of Frobenius | det(1 − q^{−s}F_v on H¹ invariants) | yes, bad primes included. Asking it for every ℓ includes independence of ℓ |
| L-function | equals the Euler product for Re s > 3/2, analytic on Re s > 1 and at 1 | same | yes. These determine the germ at 1. The theorem covers every such L and says one exists |
| Order and value | order at 1 is the rank; r-th derivative over r! equals c > 0 | eq. (1.1) | yes, sign included |
| Ш | locally constant cocycles split at every completion, modulo coboundaries | Ш(A/K) | yes. Finiteness is a conclusion |
| Dual | group classifying extensions of A by G_m, with Baer sum | A^∨(K) by Barsotti–Weil | yes |
| Height | minus the sum of local logs of a lift to the extension, weighted by local degree, no division by [K:Q] | Poincaré height summed over K | yes. The sign is lost in the absolute determinant |
| Regulator | absolute determinant on bases of A(K) and A^∨(K) modulo torsion | R_K | yes |
| Torsion | #A(K)_tors · #A^∨(K)_tors | same | yes, not the square |
| Tamagawa | Galois-fixed points of the geometric component group of the Néron special fibre | residue-field points of the component group | yes |
| Finite period factor | normalized absolute value of det M, where M writes the Néron Lie basis in the global basis b | \|ω/ω_v\|_v with ω(b) = 1 | yes: ω evaluated on the Néron basis is det M |
| Infinite period factor | covolume by the trace form, times the index of the image of exp | integral over all of A(K_v), with 2 dx dy at complex places | yes: the trace form has matrix diag(2, −2) on C |
| Discriminant | \|D_K\|^{−g/2} | same | yes |

**Can it be empty?** Several definitions quantify over all local data, so missing data would make them trivially true. The theorem rules this out. It asserts that arithmetic
data exist and that *all* choices give the same constant c, and c is tied to every L-function as defined.

**Difference in wording.** The paper also says that L(s)/(s − 1)^r has no zeros on Re s > 1. In Lean that is a separate statement,
AbelianVarietyLFunctionNonvanishing, which was not compared here.

## StrongBSD (elliptic curves over Q)
The period is the integral of |dx/(2y + a₁x + a₃)| over all real points of a globally minimal equation. The pairing is the limit of h(x(2^j P))/4^j.
The Tamagawa number is the index of the points of nonsingular reduction. A point with nonintegral coordinates counts as nonsingular, which is right.
The formula holds for every minimal equation, basis and L-function, and existence and uniqueness of each are part of the conclusion.

## Numeric test of the normalizations
`tools/bsd_normalization.py` computes both sides from these definitions. This tests factors of 2 and [K:Q], not BSD.

| Case | L side | Formula |
|---|---|---|
| 11a1 over Q | 0.253841861 | Ω·5/5² |
| 37a1 over Q, rank 1 | 0.305999774 | Ω·R with the x-height |
| 11a1 over Q(i) | 0.370308725 | ½ · 2·covolume · 5/5² |
| 11a1 over Q(√5) | 0.720412919 | Ω²/√5 · 25/5² |
| 37a1 over Q(i), rank 1 | 0.750124596 | ½ · 2·covolume · 2R |

All agree to better than 1e-5. With Lebesgue measure at complex places, or heights divided by [K:Q], the last line is off by 2.

## The outside build
Andrew Sutherland's page (math.mit.edu/~drew/full-bsd/, last updated 2026-12-29 06:46 UTC, read on 2026-12-31) reports all 88 checks passed for 11 challenges, this one and StrongBSD
included. For nine of the 11, two author patches to six solution files were needed, since the kernel ran out of memory on the published commit. No challenge file changed, and only the three standard
axioms are used. The page says it does not verify that statements match the papers. This note covers that for these two.
