# Distillation: broader structures (secondary to verification)

Each entry names the nodes it summarizes. Mark an entry "(unverified)" until its nodes are checked.

## D1. A product formula for tensors (T2, E2) (unverified)
For a scalar the product formula says Σ n_v log|c|_v = 0. AC replaces |c|_v by a tensor measurement P_v at each place and the "global" value by a geometric functional H (for a matrix at two unit-distance points, log rank). The theorem: each P_v ≤ H + λ log(local coefficient norm), and on average the local measurements are at least H. So the total local deficit is at most λ × height. E2 makes H independent of the number field by compactness, as absolute heights are made independent of the field.

## D2. Stepanov-Bombieri over Z, with tensors in place of one auxiliary integer (E1-E4, E7) (unverified)
Curve over F_Q: a function vanishing to order r at the N rational points has pole degree ≥ rN. Over Z: an integer divisible by p^r for all p ≤ M has log size ≥ r Σ log p. A single integer cannot give each prime high multiplicity cheaply. The ERH paper replaces it by a tensor, measures it with the functionals of D1, and gets an upper bound on "gain" from the prime excess (E3) that the geometric construction (E4) beats. The analogue of Bombieri's Frobenius graph trick is the Frobenius pressure section.

## D3. Schanuel as independence of the forms dz − d(e^z)/e^z (S1) (unverified)
Schanuel for z ⇔ the Kähler differentials w(z_j) = dz_j − d(e^{z_j})/e^{z_j} span a space of dimension rk_Q z. This is the Ax-Kirby differential picture made absolute over C. The hard part is producing, from a deficit, an integral vector in the image of derivations (residue argument) and showing the group germ lies in the local image (mean order of vanishing).

## D4. Orbit bound = lower half of Grothendieck's period conjecture via 2-adic monodromy (M4) (unverified)
Every Q̄-polynomial relation among periods is invariant under the connected 2-adic monodromy group G, so trdeg ≥ dim G. For non-CM elliptic curves this gives algebraic independence of ω1, ω2, η1, η2 (Chudnovsky had two of four). Mumford-Tate and odd zeta values are then specializations with G identified.

## D5. Mean order of vanishing as the universal zero estimate (M2, S5, S6) (unverified)
Bounded mean order of vanishing (independent of truncation) vs a lower bound forced by a missing group germ. This is the engine in Schanuel, the fixed line test and the orbit bound, playing the role that zero estimates (Philippon, Masser-Wüstholz) play in classical transcendence.
